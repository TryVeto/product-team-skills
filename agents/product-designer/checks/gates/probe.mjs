#!/usr/bin/env node
// Access and layout probe. Read-only observations of one page at several widths.
//   node probe.mjs --sample S --root DIR --out DIR [--path /] [--widths 1280,640,390] [--as user] [--scenario default]
// Reports: horizontal overflow per width, interactive controls without an accessible name,
// how many controls Tab reaches, whether focus is visibly marked, small hit areas, and low-contrast text.
// It is a targeted check, not an accessibility audit.
import { chromium } from "playwright"; import { spawn } from "node:child_process"; import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const HERE = path.dirname(fileURLToPath(import.meta.url)); const a = process.argv.slice(2); const opt = (n, d) => { const i = a.indexOf(n); return i < 0 ? d : a[i + 1]; };
const sample = opt("--sample"), root = path.resolve(opt("--root")), out = path.resolve(opt("--out")), port = Number(opt("--port", String(41000 + Math.floor(Math.random() * 9000))));
const widths = opt("--widths", "1280,640,390").split(",").map(Number), pth = opt("--path", "/"), as = opt("--as", null);
fs.mkdirSync(out, { recursive: true });
const svc = spawn("node", [path.join(HERE, "serve.mjs"), "--sample", sample, "--root", root, "--port", String(port)], { stdio: "ignore" }); process.on("exit", () => { try { svc.kill(); } catch {} });
await new Promise((r) => setTimeout(r, 600)); const base = `http://127.0.0.1:${port}`;
await fetch(`${base}/__reset?scenario=${opt("--scenario", "default")}`); let now = null; try { now = (await (await fetch(`${base}/api/now`)).json()).now; } catch {}
const browser = await chromium.launch(); const report = { tool: "probe.mjs", path: pth, widths: [] };
for (const w of widths) {
  const ctx = await browser.newContext({ viewport: { width: w, height: w < 500 ? 844 : 800 }, timezoneId: "America/Los_Angeles", extraHTTPHeaders: as ? { "x-user": as } : {} });
  const page = await ctx.newPage(); if (now) await page.clock.setFixedTime(new Date(now));
  await page.goto(base + pth, { waitUntil: "networkidle" }); await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(out, `page-${w}.png`), fullPage: true });
  const m = await page.evaluate(() => {
    const vis = (e) => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none"; };
    const ctl = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,[role=button],[role=link],[role=tab],[role=checkbox],[role=radio],[role=option],[role=menuitem],[tabindex]:not([tabindex="-1"])')].filter(vis);
    const name = (e) => (e.getAttribute("aria-label") || (e.getAttribute("aria-labelledby") && document.getElementById(e.getAttribute("aria-labelledby").split(" ")[0])?.innerText) || (e.labels && e.labels[0] && e.labels[0].innerText) || e.innerText || e.getAttribute("title") || e.getAttribute("alt") || e.getAttribute("placeholder") || "").trim();
    const lum = (c) => { const [r, g, b] = c.map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
    const rgb = (s) => { const m = s.match(/[\d.]+/g); return m ? m.map(Number) : null; };
    const bgOf = (e) => { for (let n = e; n; n = n.parentElement) { const c = rgb(getComputedStyle(n).backgroundColor); if (c && (c[3] === undefined || c[3] > 0.95)) return c; } return [255, 255, 255]; };
    const low = []; const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n; (n = walker.nextNode());) { const t = n.textContent.trim(); const e = n.parentElement; if (!t || !e || !vis(e)) continue; const s = getComputedStyle(e); const fg = rgb(s.color); if (!fg || (fg[3] !== undefined && fg[3] < 0.95)) continue; const bg = bgOf(e);
      const L1 = lum(fg), L2 = lum(bg), ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05), size = parseFloat(s.fontSize), big = size >= 24 || (size >= 18.66 && parseInt(s.fontWeight) >= 700);
      if (ratio < (big ? 3 : 4.5)) low.push({ text: t.slice(0, 40), ratio: +ratio.toFixed(2), size }); }
    return { overflow_px: Math.max(0, document.documentElement.scrollWidth - innerWidth), controls: ctl.length, unnamed: ctl.filter((e) => !name(e)).map((e) => e.outerHTML.slice(0, 90)),
      small_targets: ctl.filter((e) => { const r = e.getBoundingClientRect(); return r.width < 24 || r.height < 24; }).map((e) => (name(e) || e.tagName).slice(0, 40)), low_contrast: low.slice(0, 12), low_contrast_count: low.length,
      min_font_px: Math.min(...[...document.querySelectorAll("body *")].filter((e) => vis(e) && e.childNodes.length && [...e.childNodes].some((c) => c.nodeType === 3 && c.textContent.trim())).map((e) => parseFloat(getComputedStyle(e).fontSize))) };
  });
  let reached = new Set(), marked = 0, tabs = 0;
  if (w === widths[0]) { for (let i = 0; i < Math.min(m.controls + 5, 60); i++) { await page.keyboard.press("Tab"); tabs++; const f = await page.evaluate(() => { const e = document.activeElement; if (!e || e === document.body) return null; const s = getComputedStyle(e); const ring = (s.outlineStyle !== "none" && parseFloat(s.outlineWidth) > 0) || s.boxShadow !== "none"; return { key: e.outerHTML.slice(0, 120), ring }; }); if (f) { if (!reached.has(f.key) && f.ring) marked++; reached.add(f.key); } } }
  report.widths.push({ width: w, ...m, ...(w === widths[0] ? { tab_presses: tabs, controls_reached_by_tab: reached.size, reached_with_visible_focus_mark: marked } : {}) });
  await ctx.close();
}
await browser.close(); try { svc.kill(); } catch {}
fs.writeFileSync(path.join(out, "probe.json"), JSON.stringify(report, null, 1));
for (const w of report.widths) console.log(`${w.width}px  overflow ${w.overflow_px}px  controls ${w.controls}  unnamed ${w.unnamed.length}  small ${w.small_targets.length}  low-contrast ${w.low_contrast_count}  min font ${w.min_font_px}px` + (w.tab_presses ? `  tab reached ${w.controls_reached_by_tab}, ${w.reached_with_visible_focus_mark} with focus mark` : ""));
