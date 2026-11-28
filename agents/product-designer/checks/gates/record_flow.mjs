#!/usr/bin/env node
// Flow recorder. Operates a prototype against the deterministic test service,
// one scenario per flow, and keeps video, trace, a GIF cut from that video,
// a poster frame and a result per step.
//
// An oracle file maps flow_id to checks: {"state": "<js on S>"} on the service's stored data at the end,
// {"never": {"when": "<js on S>", "text": "<regex>"}} on the page text after every step, {"seen": "<regex>"},
// {"end_text"} and {"end_no_text"}. A check on a flow that halted is "unknown" unless it says even_if_halted.
//
//   node record_flow.mjs --sample calendar --root PROTOTYPE_DIR --flows flows.json --out OUT_DIR
//        [--oracle oracle.json] [--port 4100] [--only FLOW_ID] [--no-video]
//
// flows.json: [{ "flow_id": "CAL-2", "title": "...", "scenario": "default", "as": "dana",
//                "viewport": {"width":1280,"height":800}, "timezone": "America/Los_Angeles",
//                "reduced_motion": false, "steps": [ ... ] }]
// Steps. A target is one of {role,name} {label} {text} {testid} {css}; add "exact": true to match the whole name.
//   {"do":"goto","path":"/"}                {"do":"click", ...target}       {"do":"fill", ...target, "value":"x"}
//   {"do":"select", ...target, "value":"x"} {"do":"press","key":"Tab"}      {"do":"hover", ...target}
//   {"do":"reload"}                         {"do":"wait","ms":400}
//   {"do":"expect_text","text":"x"}         {"do":"expect_no_text","text":"x"}
//   {"do":"expect_focus", ...target}        {"do":"expect_disabled", ...target}   {"do":"expect_visible", ...target}
// expect_* steps wait up to "timeout" ms (default 8000) for the condition.
//
// What it does not do: it does not judge the design, measure animation, or stand in
// for a person. A step that cannot find its target is "not_found"; later steps are "not_run".
// The clock is fixed to the fixture's time. Exit 0 only when every step and every oracle check passed.
import { chromium } from "playwright";
import { spawn, execFileSync } from "node:child_process";
import crypto from "node:crypto"; import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const a = process.argv.slice(2);
const opt = (n, d) => { const i = a.indexOf(n); return i < 0 ? d : a[i + 1]; };
const has = (n) => a.includes(n);
const sample = opt("--sample"), root = path.resolve(opt("--root", ".")), out = path.resolve(opt("--out", "evidence"));
const port = Number(opt("--port", String(21000 + Math.floor(Math.random() * 18000)))), only = opt("--only", null);
const flows = JSON.parse(fs.readFileSync(opt("--flows"), "utf8")).filter((f) => !only || f.flow_id === only);
const oracle = opt("--oracle", null) ? JSON.parse(fs.readFileSync(opt("--oracle"), "utf8")) : {};
fs.mkdirSync(out, { recursive: true });
const base = `http://127.0.0.1:${port}`;

function hashDir(dir) {
  const h = crypto.createHash("sha256"); const walk = (d) => fs.readdirSync(d).sort().forEach((n) => {
    if (n === "node_modules" || n.startsWith(".") || n === "evidence") return; const p = path.join(d, n);
    if (fs.statSync(p).isDirectory()) walk(p); else { h.update(path.relative(dir, p) + "\0"); h.update(fs.readFileSync(p)); h.update("\0"); } });
  walk(dir); return h.digest("hex");
}
const loc = (page, s) => {
  if (s.role) return page.getByRole(s.role, s.name != null ? { name: s.name, exact: !!s.exact } : {}).first();
  if (s.label) return page.getByLabel(s.label, { exact: !!s.exact }).first();
  if (s.testid) return page.getByTestId(s.testid).first();
  if (s.css) return page.locator(s.css).first();
  if (s.text) return page.getByText(s.text, { exact: !!s.exact }).first();
  return null;
};
async function runStep(page, s) {
  const t = s.timeout || 8000, l = loc(page, s);
  const need = async () => { try { await l.waitFor({ state: "visible", timeout: Math.min(t, 5000) }); return true; } catch { return false; } };
  switch (s.do) {
    case "goto": await page.goto(base + (s.path || "/"), { waitUntil: "networkidle" }); return "ok";
    case "reload": await page.reload({ waitUntil: "networkidle" }); return "ok";
    case "wait": await page.waitForTimeout(s.ms || 300); return "ok";
    case "press": await page.keyboard.press(s.key); return "ok";
    case "click": if (!(await need())) return "not_found"; await l.click({ timeout: t }); return "ok";
    case "hover": if (!(await need())) return "not_found"; await l.hover(); return "ok";
    case "fill": if (!(await need())) return "not_found"; await l.fill(String(s.value), { timeout: t }); return "ok";
    case "select": if (!(await need())) return "not_found"; await l.selectOption(String(s.value), { timeout: t }); return "ok";
    case "expect_visible": return (await need()) ? "ok" : "fail";
    case "expect_text": try { await page.getByText(s.text, { exact: !!s.exact }).filter({ visible: true }).first().waitFor({ state: "visible", timeout: t }); return "ok"; } catch { return "fail"; }
    case "expect_no_text": await page.waitForTimeout(s.settle || 250); return (await page.getByText(s.text, { exact: !!s.exact }).filter({ visible: true }).count()) === 0 ? "ok" : "fail";
    case "expect_disabled": if (!(await need())) return "not_found"; return (await l.isDisabled()) || (await l.getAttribute("aria-disabled")) === "true" ? "ok" : "fail";
    case "expect_focus": { const end = Date.now() + Math.min(t, 3000); while (Date.now() < end) { if (await l.evaluate((el) => el === document.activeElement || el.contains(document.activeElement)).catch(() => false)) return "ok"; await page.waitForTimeout(100); } return "fail"; }
    default: return "error";
  }
}
const service = spawn("node", [path.join(HERE, "serve.mjs"), "--sample", sample, "--root", root, "--port", String(port)], { stdio: "ignore" });
const stopService = () => { try { service.kill(); } catch {} };
process.on("exit", stopService);
await new Promise((r) => setTimeout(r, 600));
const browser = await chromium.launch();
const build = hashDir(root), results = [], seen = new Set();
for (const f of flows) {
  await fetch(`${base}/__reset?scenario=${encodeURIComponent(f.scenario || "default")}`);
  let now = null; try { now = (await (await fetch(`${base}/api/now`)).json()).now; } catch {}
  const viewport = f.viewport || { width: 1280, height: 800 };
  const vdir = path.join(out, "_video_" + f.flow_id);
  const ctx = await browser.newContext({ viewport, timezoneId: f.timezone || "America/Los_Angeles", locale: "en-US", reducedMotion: f.reduced_motion ? "reduce" : "no-preference",
    extraHTTPHeaders: f.as ? { "x-user": f.as } : {}, ...(has("--no-video") ? {} : { recordVideo: { dir: vdir, size: viewport } }) });
  await ctx.tracing.start({ screenshots: true, snapshots: true });
  const page = await ctx.newPage(); const errors = [];
  page.on("pageerror", (e) => errors.push(String(e).slice(0, 200)));
  if (now) await page.clock.setFixedTime(new Date(now));
  const steps = []; let halted = false; const snaps = [];
  const snap = async () => { try { snaps.push({ text: (await page.evaluate(() => document.body.innerText)).toLowerCase(), S: await (await fetch(`${base}/__state`)).json() }); } catch {} };
  for (const [i, s] of (f.steps || []).entries()) {
    if (halted) { steps.push({ i: i + 1, do: s.do, result: "not_run" }); continue; }
    let result; const t0 = Date.now();
    try { result = await runStep(page, s); } catch (e) { result = "error"; steps.push({ i: i + 1, ...s, result, message: String(e).split("\n")[0].slice(0, 200) }); halted = true; continue; }
    steps.push({ i: i + 1, ...s, result, ms: Date.now() - t0 }); if (result !== "ok") halted = true;
    await snap();
  }
  for (const x of snaps) for (const line of x.text.split("\n")) if (line.trim()) seen.add(line.trim());
  await page.waitForTimeout(700);
  await page.screenshot({ path: path.join(out, f.flow_id + ".png") });
  const text = await page.evaluate(() => document.body.innerText).catch(() => "");
  const state = await (await fetch(`${base}/__state`)).json();
  const checks = [];
  for (const c of (oracle[f.flow_id] || [])) {
    let ok = false, note = "";
    try { if (c.state) ok = !!new Function("S", "return (" + c.state + ")")(state);
      else if (c.never) { const hit = snaps.find((x) => new Function("S", "return (" + c.never.when + ")")(x.S) && new RegExp(c.never.text, "m").test(x.text)); ok = !hit; if (hit) note = "seen: " + (hit.text.match(new RegExp(".{0,40}(" + c.never.text + ").{0,40}", "m")) || [""])[0].replace(/\n/g, " / "); }
      else if (c.seen) { ok = snaps.some((x) => new RegExp(c.seen, "m").test(x.text)); }
      else if (c.end_text) ok = text.toLowerCase().includes(c.end_text.toLowerCase());
      else if (c.end_no_text) ok = !text.toLowerCase().includes(c.end_no_text.toLowerCase()); } catch (e) { note = String(e).slice(0, 120); }
    checks.push({ check: c.name, result: halted && !c.even_if_halted ? "unknown" : ok ? "pass" : "fail", ...(note ? { note } : {}) });
  }
  await ctx.tracing.stop({ path: path.join(out, f.flow_id + ".trace.zip") });
  const video = has("--no-video") ? null : page.video();
  await ctx.close();
  let gif = null;
  if (video) {
    const webm = path.join(out, f.flow_id + ".webm"); fs.renameSync(await video.path(), webm); fs.rmSync(vdir, { recursive: true, force: true });
    try { execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", webm, "-vf", `fps=6,scale=${Math.min(viewport.width, 800)}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none`, path.join(out, f.flow_id + ".gif")]); gif = f.flow_id + ".gif"; } catch (e) { gif = null; }
  }
  const stepsOk = steps.length > 0 && steps.every((s) => s.result === "ok");
  results.push({ flow_id: f.flow_id, title: f.title || "", scenario: f.scenario || "default", as: f.as || null, viewport, timezone: f.timezone || "America/Los_Angeles", fixed_clock: now,
    reduced_motion: !!f.reduced_motion, steps_result: stepsOk ? "pass" : "fail", steps, oracle: checks, page_errors: errors,
    requests: state.log.map((l) => `${l.method} ${l.path} ${l.status}`), video: video ? f.flow_id + ".webm" : null, gif, poster: f.flow_id + ".png", trace: f.flow_id + ".trace.zip" });
  console.log(`${f.flow_id}  steps ${stepsOk ? "pass" : "FAIL"}${checks.length ? "  oracle " + checks.map((c) => c.result).join(",") : ""}` + (stepsOk ? "" : "  at step " + (steps.find((s) => s.result !== "ok") || {}).i + " (" + (steps.find((s) => s.result !== "ok") || {}).result + ")"));
}
await browser.close(); stopService();
fs.writeFileSync(path.join(out, "visible_text.txt"), [...seen].join("\n") + "\n");
const pw = JSON.parse(fs.readFileSync(path.join(HERE, "node_modules/playwright/package.json"), "utf8")).version;
fs.writeFileSync(path.join(out, "results.json"), JSON.stringify({ tool: "record_flow.mjs", playwright: pw, browser: "chromium headless", sample, build_sha256: build, recorded_at: new Date().toISOString(), input_mode: "scripted pointer and keyboard", flows: results }, null, 1));
const bad = results.some((r) => r.steps_result !== "pass" || r.oracle.some((c) => c.result !== "pass"));
process.exit(bad ? 1 : 0);
