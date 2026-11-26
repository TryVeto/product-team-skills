#!/usr/bin/env node
// motion-vision capture runner. Drives ego-browser (never Playwright) from a JSON plan.
//   node capture.mjs plan.json            run the plan, then build contact sheets per shot
//   node capture.mjs plan.json --no-sheets
// Plan format: see ../SKILL.md "Plan file". Writes into plan.out:
//   dump-<name>.json            dump-motion.js output
//   <shot>/f0000.jpg ...        frames;  <shot>/frames.json  [{n, realMs, virtMs}]
//   <shot>/samples.json         per-frame element values (sampler.js), when shot.sample is set
//   <shot>/sheet-*.jpg, <shot>/keyframes.json   (sheet.py)
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const planPath = process.argv[2];
if (!planPath) { console.error("usage: node capture.mjs plan.json [--no-sheets]"); process.exit(2); }
const plan = JSON.parse(readFileSync(planPath, "utf8"));
if (!plan.out || !plan.out.startsWith("/")) { console.error("plan.out must be an absolute path"); process.exit(2); }
mkdirSync(plan.out, { recursive: true });

const runtime = String.raw`
const plan = __PLAN__;
const HERE = __HERE__;
const fs = await import("node:fs/promises");
const src = async (f) => fs.readFile(HERE + "/" + f, "utf8");
const [WARP, SAMPLER, DUMP] = await Promise.all([src("timewarp.js"), src("sampler.js"), src("dump-motion.js")]);

let task;
if (plan.space != null) {
  const entry = (await listTaskSpaces()).find((s) => s.id === plan.space);
  task = !entry ? await taskSpace(plan.name || "motion-vision capture")
    : entry.ownership === "user" ? await claimTaskSpace(plan.space)
    : entry.ownership === "agentDelegatedToUser" ? await takeOverTaskSpace(plan.space)
    : await taskSpace(plan.space);
} else task = await taskSpace(plan.name || "motion-vision capture");
const page = (await task.pages())[0] ?? (await task.adopt((await task.tabs())[0].page));
console.log(JSON.stringify({ taskSpaceId: task.spaceId, page: page.label }));

const [vw, vh] = plan.viewport || [1440, 900];
await page.cdp("Emulation.setDeviceMetricsOverride", { width: vw, height: vh, deviceScaleFactor: plan.dpr || 1, mobile: !!plan.mobile });
await page.cdp("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: plan.reducedMotion ? "reduce" : "no-preference" }, { name: "prefers-color-scheme", value: "dark" }] });
await page.cdp("Animation.enable");
if (plan.warp !== false) await page.cdp("Page.addScriptToEvaluateOnNewDocument", { source: WARP });

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const setRate = async (r) => {
  await page.cdp("Animation.setPlaybackRate", { playbackRate: r });
  await page.evaluate("window.__mv && window.__mv.setRate ? window.__mv.setRate(" + r + ") : null");
};
const load = async () => {
  await setRate(1);
  await page.goto(plan.url, { timeout: 45000 });
  await page.waitForLoadState("load").catch(() => {});
  await page.evaluate(SAMPLER);
};
const center = async (sel) => {
  const c = await page.evaluate("(()=>{const e=document.querySelector(" + JSON.stringify(sel) + ");if(!e)return null;const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]})()");
  if (!c) throw new Error("no element for " + sel);
  return c;
};
const cdpMouse = (type, [x, y]) => page.cdp("Input.dispatchMouseEvent", { type, x, y, button: type === "mouseMoved" ? "none" : "left", buttons: type === "mousePressed" ? 1 : 0, clickCount: type === "mouseMoved" ? 0 : 1 });
const step = async (s) => {
  if (s.click) { const c = await center(s.click); await cdpMouse("mouseMoved", c); await cdpMouse("mousePressed", c); await sleep(s.holdMs || 60); await cdpMouse("mouseReleased", c); }
  else if (s.hover) { const c = await center(s.hover); await cdpMouse("mouseMoved", c); }
  else if (s.unhover) await cdpMouse("mouseMoved", [5, 5]);
  else if (s.egoClick) await page.click(s.egoClick, { label: s.label || "click target" });
  else if (s.egoHover) await page.hover(s.egoHover, { label: s.label || "hover target" });
  else if (s.mouse) await page.mouse.move(s.mouse[0], s.mouse[1], { label: s.label || "move pointer" });
  else if (s.mouseClick) await page.mouse.click(s.mouseClick[0], s.mouseClick[1], { label: s.label || "click point" });
  else if (s.press) await page.keyboard.press(s.press);
  else if (s.wait) await sleep(s.wait);
  else if (s.scroll != null) await page.evaluate("window.scrollTo(0," + s.scroll + ")");
  else if (s.scrollTo) await page.evaluate("document.querySelector(" + JSON.stringify(s.scrollTo) + ")?.scrollIntoView({block:'center'})");
  else if (s.eval) console.log("eval:", JSON.stringify(await page.evaluate(s.eval)).slice(0, 2000));
  else if (s.dump) await fs.writeFile(plan.out + "/dump-" + s.dump + ".json", JSON.stringify(await page.evaluate(DUMP), null, 1));
  else if (s.rate) await setRate(s.rate);
};
const clipOf = async (clip, scale) => {
  if (!clip) return undefined;
  let r = clip;
  if (typeof clip === "string") r = await page.evaluate("(()=>{const e=document.querySelector(" + JSON.stringify(clip) + ");if(!e)return null;const b=e.getBoundingClientRect();return [b.left+scrollX,b.top+scrollY,b.width,b.height]})()");
  else r = await page.evaluate("[" + clip[0] + "+scrollX," + clip[1] + "+scrollY," + clip[2] + "," + clip[3] + "]");
  if (!r) return undefined;
  return { x: Math.max(0, r[0]), y: Math.max(0, r[1]), width: r[2], height: r[3], scale: scale || 1 };
};

await load();
for (const shot of plan.shots || []) {
  const dir = plan.out + "/" + shot.label;
  await fs.mkdir(dir, { recursive: true });
  if (shot.reload) await load();
  for (const s of shot.before || []) await step(s);
  if (shot.settleMs) await sleep(shot.settleMs);
  const rate = shot.rate || 1;
  const clip = await clipOf(shot.clip, shot.scale || plan.scale || 0.6);
  if (shot.sample) await page.evaluate("__mvSampler.start(" + JSON.stringify(shot.sample) + ")");
  await setRate(rate);
  const frames = [];
  const t0 = Date.now();
  let done = false;
  const minGap = 1000 / (shot.fpsCap || 30);
  const loop = (async () => {
    let n = 0;
    while (!done && shot.frames !== false) {
      const a = Date.now();
      try {
        const r = await page.cdp("Page.captureScreenshot", { format: "jpeg", quality: 72, optimizeForSpeed: true, ...(clip ? { clip, captureBeyondViewport: false } : {}) }, { timeout: 8000 });
        const b = Date.now();
        const realMs = (a + b) / 2 - t0;
        const name = "f" + String(n).padStart(4, "0") + ".jpg";
        await fs.writeFile(dir + "/" + name, Buffer.from(r.data, "base64"));
        frames.push({ n, file: name, realMs: Math.round(realMs), virtMs: Math.round(realMs * rate) });
        n++;
      } catch (e) { frames.push({ n: -1, error: String(e).slice(0, 200) }); }
      const wait = minGap - (Date.now() - a);
      if (wait > 0) await sleep(wait);
    }
  })();
  await sleep(shot.leadMs ?? 250);
  const tAct = Date.now() - t0;
  for (const s of shot.steps || []) await step(s);
  const remain = (shot.captureMs || 3000) - (Date.now() - t0);
  if (remain > 0) await sleep(remain);
  done = true;
  await loop;
  await setRate(1);
  const meta = { label: shot.label, rate, clip, actionAtRealMs: tAct, actionAtVirtMs: Math.round(tAct * rate), frames };
  await fs.writeFile(dir + "/frames.json", JSON.stringify(meta, null, 1));
  if (shot.sample) {
    const res = await page.evaluate("__mvSampler.stop()");
    res.actionAtVirtMs = Math.round(tAct * rate);
    await fs.writeFile(dir + "/samples.json", JSON.stringify(res));
  }
  for (const s of shot.after || []) await step(s);
  const good = frames.filter((f) => f.n >= 0);
  console.log(JSON.stringify({ shot: shot.label, frames: good.length, effFpsVirtual: +(good.length / ((shot.captureMs || 3000) * rate / 1000)).toFixed(1), errors: frames.length - good.length }));
}
if (plan.dumpAtEnd !== false) await fs.writeFile(plan.out + "/dump-end.json", JSON.stringify(await page.evaluate(DUMP), null, 1));
console.log(JSON.stringify({ done: true, taskSpaceId: task.spaceId }));
`
  .replace("__PLAN__", JSON.stringify(plan))
  .replace("__HERE__", JSON.stringify(here));

const scriptFile = join(plan.out, ".capture-script.mjs");
writeFileSync(scriptFile, runtime);
const r = spawnSync("ego-browser", ["nodejs"], { input: runtime, stdio: ["pipe", "inherit", "inherit"], maxBuffer: 1 << 26, timeout: (plan.timeoutMs || 600000) });
if (r.status !== 0) { console.error("ego-browser exited", r.status, r.error || ""); process.exit(r.status || 1); }
if (!process.argv.includes("--no-sheets")) {
  for (const shot of (plan.shots || []).filter((x) => x.frames !== false)) {
    spawnSync("python3", ["-I", join(here, "sheet.py"), join(plan.out, shot.label)], { stdio: "inherit" });
  }
}
