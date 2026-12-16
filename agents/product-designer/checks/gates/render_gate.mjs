#!/usr/bin/env node
// Render gate. Opens each state in a headless browser and measures it.
//
// Usage:
//   node render_gate.mjs FOLDER [--min-font 13] [--min-hit 24] [--widths 1440,1180]
//
// FOLDER holds states/*.html. Writes FOLDER/render.json and one screenshot
// per state and width into FOLDER/renders/. Exit 0 on pass, 1 on findings.
//
// Codes:
//   V1  rendered text smaller than the minimum
//   V2  interactive element smaller than the minimum hit area
//   V3  rendered text below WCAG AA contrast against its background
//   V4  page scrolls sideways
//   V5  text cut off by its container
//   V6  form control under 40px tall, or form label under 14px (R-119)
//   V7  visible text set in a monospace family (R-121)
//
// V3 is skipped, and reported as unmeasured, where the background is an
// image or a gradient: the color behind the text cannot be read from CSS.
//
// Needs: npm install (in this folder), then npx playwright install chromium.
import { chromium } from "playwright";
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const args = process.argv.slice(2);
const opt = (name, fallback) => {
  const i = args.indexOf(name);
  if (i < 0) return fallback;
  const v = args[i + 1];
  args.splice(i, 2);
  return v;
};
const minFont = Number(opt("--min-font", "13"));
const minHit = Number(opt("--min-hit", "24"));
const widths = opt("--widths", "1440,1180").split(",").map(Number);
const folder = args[0];
if (!folder) {
  console.log("usage: node render_gate.mjs FOLDER [--min-font 13] [--min-hit 24] [--widths 1440,1180]");
  process.exit(2);
}

// Runs inside the page.
function measure({ minFont, minHit }) {
  const out = [];
  const unmeasured = [];
  const visible = (el) => {
    const s = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return s.visibility !== "hidden" && s.display !== "none" && Number(s.opacity) > 0 && r.width > 0 && r.height > 0;
  };
  const parse = (c) => {
    const m = c.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const p = m[1].split(/[,\s/]+/).filter(Boolean).map(Number);
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  };
  const over = (top, under) => ({
    r: top.r * top.a + under.r * (1 - top.a),
    g: top.g * top.a + under.g * (1 - top.a),
    b: top.b * top.a + under.b * (1 - top.a),
    a: 1,
  });
  const lum = ({ r, g, b }) => {
    const f = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
  };
  const background = (el) => {
    const layers = [];
    for (let n = el; n; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage && s.backgroundImage !== "none") return null;
      const c = parse(s.backgroundColor);
      if (c && c.a > 0) { layers.push(c); if (c.a === 1) break; }
    }
    let base = { r: 255, g: 255, b: 255, a: 1 };
    for (const c of layers.reverse()) base = over(c, base);
    return base;
  };
  const label = (el) => (el.innerText || el.getAttribute("aria-label") || el.tagName).trim().slice(0, 40);

  const seen = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    const el = node.parentElement;
    if (!node.nodeValue.trim() || !el || seen.has(el) || !visible(el)) continue;
    if (["SCRIPT", "STYLE", "NOSCRIPT"].includes(el.tagName)) continue;
    seen.add(el);
    const s = getComputedStyle(el);
    const size = parseFloat(s.fontSize);
    const text = node.nodeValue.trim().slice(0, 40);
    if (size < minFont) out.push({ code: "V1", detail: `"${text}" at ${size}px, minimum ${minFont}px` });
    const fg = parse(s.color);
    const bg = background(el);
    if (!bg) { unmeasured.push(`"${text}" sits on an image or gradient`); }
    else if (fg) {
      const c = over(fg, bg);
      const [hi, lo] = [lum(c), lum(bg)].sort((a, b) => b - a);
      const ratio = (hi + 0.05) / (lo + 0.05);
      const large = size >= 24 || (size >= 18.66 && Number(s.fontWeight) >= 700);
      const need = large ? 3 : 4.5;
      if (ratio < need) out.push({ code: "V3", detail: `"${text}" ${ratio.toFixed(2)}:1, needs ${need}:1` });
    }
    const family = s.fontFamily.split(",")[0].replace(/["']/g, "").trim();
    if (/mono|monospace|courier|consolas|menlo/i.test(family)) out.push({ code: "V7", detail: `"${text}" set in ${family}` });
    if (el.scrollWidth > el.clientWidth + 1 && ["hidden", "clip"].includes(s.overflowX) && s.textOverflow !== "ellipsis") {
      out.push({ code: "V5", detail: `"${text}" is cut off` });
    }
  }
  const controls = document.querySelectorAll("button, a[href], input:not([type=hidden]), select, textarea, [role=button], [role=link], [tabindex='0']");
  for (const el of controls) {
    if (!visible(el)) continue;
    const r = el.getBoundingClientRect();
    if (r.width < minHit || r.height < minHit) {
      out.push({ code: "V2", detail: `${label(el)}: ${Math.round(r.width)} by ${Math.round(r.height)}, minimum ${minHit}` });
    }
  }
  const formScope = "form, fieldset, [role=dialog], [role=form], dialog";
  for (const el of document.querySelectorAll(`:is(${formScope}) :is(input:not([type=hidden]):not([type=checkbox]):not([type=radio]), select, textarea, button)`)) {
    if (!visible(el)) continue;
    const h = Math.round(el.getBoundingClientRect().height);
    if (h < 40) out.push({ code: "V6", detail: `${label(el)}: ${h}px tall, floor 40px (aim 44px)` });
  }
  for (const el of document.querySelectorAll(`:is(${formScope}) label`)) {
    if (!visible(el)) continue;
    const size = parseFloat(getComputedStyle(el).fontSize);
    if (size < 14) out.push({ code: "V6", detail: `label "${label(el)}" at ${size}px, floor 14px (aim 15px)` });
  }
  const scroller = document.scrollingElement ?? document.documentElement;
  if (scroller.scrollWidth > scroller.clientWidth + 1) {
    out.push({ code: "V4", detail: `content is ${scroller.scrollWidth}px wide in a ${scroller.clientWidth}px window` });
  }
  return { findings: out, unmeasured };
}

const statesDir = path.join(folder, "states");
const states = fs.existsSync(statesDir) ? fs.readdirSync(statesDir).filter((f) => f.endsWith(".html")).sort() : [];
if (!states.length) {
  console.log("no state files in " + statesDir);
  process.exit(2);
}
fs.mkdirSync(path.join(folder, "renders"), { recursive: true });
const browser = await chromium.launch();
const findings = [];
const unmeasured = [];
for (const width of widths) {
  const page = await browser.newPage({ viewport: { width, height: 900 } });
  for (const state of states) {
    await page.goto(pathToFileURL(path.resolve(statesDir, state)).href);
    const result = await page.evaluate(measure, { minFont, minHit });
    for (const f of result.findings) findings.push({ ...f, state, width });
    for (const u of result.unmeasured) unmeasured.push({ state, width, detail: u });
    await page.screenshot({ path: path.join(folder, "renders", `${state.replace(/\.html$/, "")}-${width}.png`), fullPage: true });
  }
  await page.close();
}
await browser.close();

const titles = { V1: "text below minimum size", V2: "hit area too small", V3: "text below contrast", V4: "page scrolls sideways", V5: "text cut off", V6: "form control or label too small", V7: "monospace text" };
fs.writeFileSync(path.join(folder, "render.json"), JSON.stringify({ states, widths, minFont, minHit, findings, unmeasured }, null, 1));
for (const f of findings) console.log(`${f.state} @${f.width}: ${f.code} ${titles[f.code]}: ${f.detail}`);
for (const u of unmeasured) console.log(`${u.state} @${u.width}: unmeasured contrast: ${u.detail}`);
console.log(findings.length ? `fail: ${findings.length} finding(s)` : "pass");
process.exit(findings.length ? 1 : 0);
