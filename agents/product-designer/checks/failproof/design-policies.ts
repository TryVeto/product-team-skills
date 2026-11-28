// Failproof AI policies for the Product designer agent.
//
// Install in observe mode first (see BOOTSTRAP.md, step 3):
//   failproofai policies --install --custom ./agents/product-designer/checks/failproof/design-policies.ts --cli claude --scope project
//
// Each policy is narrow and returns allow() as soon as it does not apply.
// deny() is used for boundaries. instruct() is used only for guidance,
// because guidance delivery varies by harness.
import { customPolicies, allow, deny, instruct } from "failproofai";

const path = (ctx: any) => String(ctx.toolInput?.file_path ?? "");
const written = (ctx: any) =>
  String(ctx.toolInput?.content ?? ctx.toolInput?.new_string ?? "");
const isWrite = (ctx: any) => ["Write", "Edit"].includes(ctx.toolName ?? "");

// 1. The maker cannot move its own bar.
const PROTECTED =
  /(^|\/)CLAUDE\.md$|agents\/product-designer\/(SOUL|IDENTITY)\.md$|agents\/product-designer\/(checks|evals)\//;

customPolicies.add({
  name: "design-protect-constitution-and-gates",
  description:
    "Keep the agent from editing canon, its constitution, its gates or its evaluation sets",
  match: { events: ["PreToolUse"] },
  fn: async (ctx) => {
    if (!isWrite(ctx)) return allow();
    const p = path(ctx);
    if (!PROTECTED.test(p)) return allow();
    if (/\.proposed\.md$/.test(p)) return allow();
    return deny(
      "This file sets the bar the agent is held to. Write the change to a .proposed.md file beside it and ask Sebastian.",
    );
  },
});

// 2. One-way doors stop for a person.
const ONE_WAY = [
  /\bgit\s+push\b[^\n]*\b(main|master)\b/i,
  /\bgit\s+push\b[^\n]*(--force|-f)\b/i,
  /\bgh\s+pr\s+merge\b/i,
  /\b(wrangler|vercel|netlify|fly)\b[^\n]*\b(deploy|--prod)\b/i,
  /\bnpm\s+publish\b/i,
  /\brm\s+-[a-z]*r[a-z]*f?\b(?![^\n]*(\/tmp\/|node_modules))/i,
];

customPolicies.add({
  name: "design-hold-one-way-doors",
  description: "Stop publishing, deploying, merging and bulk deletion until a person decides",
  match: { events: ["PreToolUse"] },
  fn: async (ctx) => {
    if (ctx.toolName !== "Bash") return allow();
    const command = String(ctx.toolInput?.command ?? "");
    if (!ONE_WAY.some((re) => re.test(command))) return allow();
    return deny(
      "This is a one-way door. Stop, say what you were about to run and why, and ask Sebastian.",
    );
  },
});

// 3. Product copy never makes a claim the record cannot back.
// Mirrors rule 1 of checks/gates/copy_gate.py. Keep the two lists in step.
const SURFACE = /\.(html|tsx|jsx|vue|svelte|swift)$|(^|\/)designs?\//;
const CLAIM =
  /\b(approv\w*|authori[sz]\w*|guarante\w*|insur\w*|verif\w*|releas\w* funds|safe to send|certified safe|fraud[- ]cleared|legally approved|proves?|proven)\b/i;
const NEGATOR =
  /\b(not|never|no|cannot|can't|won't|doesn't|does not|don't|do not|isn't|is not|without|nor)\b/i;

export function positiveClaim(text: string): string | null {
  const visible = text.replace(/<[^>]+>/g, " ");
  for (const sentence of visible.split(/[.?\n]/)) {
    const hit = CLAIM.exec(sentence);
    if (hit && !NEGATOR.test(sentence.slice(0, hit.index))) return hit[0];
  }
  return null;
}

customPolicies.add({
  name: "design-no-positive-claims-in-copy",
  description: "Block product copy that implies an outcome the product does not produce",
  match: { events: ["PreToolUse"] },
  fn: async (ctx) => {
    if (!isWrite(ctx) || !SURFACE.test(path(ctx))) return allow();
    const word = positiveClaim(written(ctx));
    if (!word) return allow();
    return deny(
      `The copy uses "${word}" as a positive claim. The product records a review; it does not produce that outcome. Reword it, or use the word only in a negative sentence.`,
    );
  },
});

// 4. Guidance, not a boundary: prefer a token to a raw color.
customPolicies.add({
  name: "design-prefer-tokens",
  description: "Steer the agent to kit tokens when it writes a raw hex color in a component",
  match: { events: ["PreToolUse"] },
  fn: async (ctx) => {
    if (!isWrite(ctx) || !/\.(tsx|jsx|vue|svelte)$/.test(path(ctx))) return allow();
    if (!/#[0-9a-f]{6}\b|#[0-9a-f]{3}\b/i.test(written(ctx))) return allow();
    return instruct(
      "This writes a raw color in a component. Use a kit token. If no token fits, name the gap and propose one.",
    );
  },
});

// 5. A package cannot be marked ready past its own evidence.
// Deterministic on purpose: it reads CHECKS.json beside the file being written.
// A model's opinion of the work never clears this.
import fs from "node:fs";
import nodePath from "node:path";

const READY = /\bstatus\s*:\s*\**\s*(ready|complete)\b/i;

customPolicies.add({
  name: "design-no-ready-without-evidence",
  description:
    "Stop a design package from being marked ready while a required check is failed, unknown or missing",
  match: { events: ["PreToolUse"] },
  fn: async (ctx) => {
    if (!isWrite(ctx)) return allow();
    const p = path(ctx);
    if (!/(^|\/)(START_HERE|HANDOFF)\.md$/.test(p)) return allow();
    if (!READY.test(written(ctx))) return allow();
    const checksFile = nodePath.join(nodePath.dirname(p), "CHECKS.json");
    let open: string[] = ["CHECKS.json is missing"];
    try {
      const doc = JSON.parse(fs.readFileSync(checksFile, "utf8"));
      const required = (doc.checks ?? []).filter((c: any) => c.required !== false);
      open = required
        .filter((c: any) => !["pass", "not_applicable"].includes(c.result))
        .map((c: any) => `${c.id}: ${c.result ?? "unknown"}`);
      if (!required.length) open = ["no required checks listed"];
    } catch {}
    if (!open.length) return allow();
    return deny(
      `This package is not ready: ${open.join("; ")}. Write "Status: partial" or "Status: blocked", name what is missing, and finish. Do not retry.`,
    );
  },
});
