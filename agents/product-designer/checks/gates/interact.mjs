#!/usr/bin/env node
// Interaction check. Operates a page and records each action and the
// state change it caused. The unit of evidence is one action and its result.
//
// Usage:
//   node interact.mjs PAGE --steps steps.json --out DIR [--width 1280] [--reduced-motion]
//
// PAGE is a file path or URL. steps.json is a list of steps:
//   {"do":"click","role":"button","name":"Rename"}
//   {"do":"fill","label":"Name","value":"New name"}
//   {"do":"press","key":"Enter"}
//   {"do":"expect_text","text":"Not saved"}
//   {"do":"expect_focus","role":"button","name":"Try again"}
//   {"do":"expect_no_text","text":"Saved"}
//   {"do":"wait","ms":600}
//
// Writes DIR/observation.json and a screenshot after every step.
//
// What it records honestly:
//   - A step whose target is missing is "not_found". Later steps are "not_run".
//   - A step that throws is "error" with the message.
//   - Durations are wall-clock tool time. They are not animation timings,
//     so "animation_ms" is always null.
//   - If the graphics renderer is unavailable, that is recorded as an
//     environment limit, not as a fault in the page.
//
// Exit 0 when every step is "ok". Exit 1 otherwise.
import { chromium } from "playwright";
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const args = process.argv.slice(2);
const flag = (name) => { const i = args.indexOf(name); if (i < 0) return false; args.splice(i, 1); return true; };
const opt = (name, fallback) => { const i = args.indexOf(name); if (i < 0) return fallback; const v = args[i + 1]; args.splice(i, 2); return v; };
const reduced = flag("--reduced-motion");
const width = Number(opt("--width", "1280"));
const stepsPath = opt("--steps", null);
const out = opt("--out", null);
const target = args[0];
if (!target || !stepsPath || !out) {
  console.log("usage: node interact.mjs PAGE --steps steps.json --out DIR [--width 1280] [--reduced-motion]");
  process.exit(2);
}
const steps = JSON.parse(fs.readFileSync(stepsPath, "utf8"));
fs.mkdirSync(out, { recursive: true });
const url = /^https?:/.test(target) ? target : pathToFileURL(path.resolve(target)).href;

const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width, height: 900 }, reducedMotion: reduced ? "reduce" : "no-preference" });
const page = await context.newPage();
const consoleErrors = [];
const failedRequests = [];
page.on("console", (m) => { if (m.type() === "error") consoleErrors.push(m.text().slice(0, 200)); });
page.on("pageerror", (e) => consoleErrors.push(String(e).slice(0, 200)));
page.on("requestfailed", (r) => failedRequests.push(r.url().slice(0, 200)));
await page.goto(url);

const preflight = await page.evaluate(async () => {
  await document.fonts.ready;
  let webgl = false;
  try { webgl = !!document.createElement("canvas").getContext("webgl"); } catch { webgl = false; }
  return {
    fonts_loaded: [...document.fonts].filter((f) => f.status === "loaded").map((f) => f.family),
    fonts_declared: document.fonts.size,
    webgl_available: webgl,
    reduced_motion: matchMedia("(prefers-reduced-motion: reduce)").matches,
    user_agent: navigator.userAgent,
  };
});

const snapshot = () => page.evaluate(() => {
  const a = document.activeElement;
  const name = a ? (a.getAttribute("aria-label") || a.innerText || a.value || "").trim().slice(0, 60) : "";
  return {
    focus: a && a !== document.body ? { tag: a.tagName.toLowerCase(), role: a.getAttribute("role") || "", name } : null,
    text: document.body.innerText.replace(/\s+/g, " ").trim(),
    live: [...document.querySelectorAll("[role=status],[role=alert],[aria-live]")].map((n) => n.innerText.trim()).filter(Boolean),
    expanded: [...document.querySelectorAll("[aria-expanded]")].map((n) => n.getAttribute("aria-expanded")),
    busy: [...document.querySelectorAll("[disabled],[aria-busy=true]")].length,
  };
});
const locate = (s) => {
  if (s.role) return page.getByRole(s.role, s.name ? { name: s.name, exact: false } : {});
  if (s.label) return page.getByLabel(s.label);
  if (s.selector) return page.locator(s.selector);
  return null;
};

const results = [];
let halted = false;
let before = await snapshot();
await page.screenshot({ path: path.join(out, "00-start.png") });
for (let i = 0; i < steps.length; i++) {
  const s = steps[i];
  const rec = { n: i + 1, step: s, result: "ok", detail: "", animation_ms: null };
  if (halted) { rec.result = "not_run"; results.push(rec); continue; }
  const t0 = Date.now();
  try {
    if (["click", "fill", "hover", "expect_focus"].includes(s.do)) {
      const loc = locate(s);
      if (!loc || (await loc.count()) === 0) { rec.result = "not_found"; rec.detail = "no element matched"; }
      else if (s.do === "click") await loc.first().click({ timeout: 3000 });
      else if (s.do === "hover") await loc.first().hover({ timeout: 3000 });
      else if (s.do === "fill") await loc.first().fill(s.value ?? "", { timeout: 3000 });
      else if (s.do === "expect_focus") {
        const focused = await loc.first().evaluate((n) => n === document.activeElement);
        if (!focused) { rec.result = "fail"; rec.detail = "focus is elsewhere"; }
      }
    } else if (s.do === "press") await page.keyboard.press(s.key);
    else if (s.do === "wait") await page.waitForTimeout(s.ms ?? 300);
    else if (s.do === "expect_text" || s.do === "expect_no_text") {
      const want = s.do === "expect_text";
      let seen = false;
      const visibleText = page.getByText(s.text, { exact: false }).and(page.locator(":visible"));
      try { await visibleText.first().waitFor({ state: "visible", timeout: want ? 3000 : 300 }); seen = true; } catch { seen = false; }
      if (seen !== want) { rec.result = "fail"; rec.detail = want ? "text did not appear" : "text is present"; }
    } else { rec.result = "error"; rec.detail = "unknown step"; }
  } catch (e) { rec.result = "error"; rec.detail = String(e.message || e).split("\n")[0].slice(0, 200); }
  rec.tool_ms = Date.now() - t0;
  const after = await snapshot();
  rec.changed = { text: after.text !== before.text, focus: JSON.stringify(after.focus) !== JSON.stringify(before.focus) };
  rec.focus_after = after.focus;
  rec.live_after = after.live;
  rec.screenshot = `${String(i + 1).padStart(2, "0")}-${s.do}.png`;
  await page.screenshot({ path: path.join(out, rec.screenshot) });
  before = after;
  if (rec.result !== "ok") halted = true;
  results.push(rec);
}
await browser.close();

const observation = {
  source: url.startsWith("file:") ? path.basename(target) : url,
  observed_at: new Date().toISOString(),
  mode: "operated by script in headless Chromium",
  environment: { viewport_width: width, input: "synthetic pointer and keyboard", ...preflight },
  console_errors: consoleErrors,
  failed_requests: failedRequests,
  steps: results,
  limits: [
    "Timings are tool time, not animation time.",
    "One browser, one width, one path. Other inputs and assistive technology were not tried.",
    preflight.webgl_available ? null : "No graphics renderer here: anything drawn with WebGL was not observed.",
  ].filter(Boolean),
};
fs.writeFileSync(path.join(out, "observation.json"), JSON.stringify(observation, null, 1));
for (const r of results) console.log(`${String(r.n).padStart(2)} ${r.result.padEnd(9)} ${r.step.do} ${r.step.name || r.step.label || r.step.text || r.step.key || ""}${r.detail ? "  [" + r.detail + "]" : ""}`);
const ok = results.every((r) => r.result === "ok");
console.log(ok ? "pass" : "fail");
process.exit(ok ? 0 : 1);
