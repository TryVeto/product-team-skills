#!/usr/bin/env node
// Scan a page's JS/CSS bundles for motion constants: springs, beziers, durations, motion libraries.
//   node scan-bundles.mjs <dump-*.json>            uses dump.scripts + dump.unreadable (stylesheets)
//   node scan-bundles.mjs <url> [<url> ...]        scan given asset URLs
// Follows same-origin chunk references one level deep (max 60 files). Output: JSON on stdout with
// per-pattern counts and up to 6 context snippets each. Public assets only; sends no cookies.
import { readFileSync } from "node:fs";

let urls = process.argv.slice(2);
if (urls.length === 1 && urls[0].endsWith(".json")) {
  const d = JSON.parse(readFileSync(urls[0], "utf8"));
  urls = [...(d.scripts || []), ...(d.unreadable || []).filter(Boolean)];
  if (!urls.length && d.url) urls = [d.url];
}
const PATTERNS = {
  spring_obj: /type\s*:\s*["']spring["'][^}]{0,160}/g,
  stiffness: /stiffness\s*:\s*[\d.e]+/g,
  damping: /damping\s*:\s*[\d.e]+/g,
  mass: /\bmass\s*:\s*[\d.e]+/g,
  bounce: /\bbounce\s*:\s*[\d.e]+/g,
  visualDuration: /visualDuration\s*:\s*[\d.e]+/g,
  tension_friction: /(tension|friction)\s*:\s*[\d.e]+/g,
  cubic_bezier: /cubic-bezier\([^)]{4,60}\)/g,
  ease_array: /ease\s*:\s*\[\s*-?[\d.]+\s*,\s*-?[\d.]+\s*,\s*-?[\d.]+\s*,\s*-?[\d.]+\s*\]/g,
  css_linear_easing: /linear\((?:[^()]|\([^)]*\)){20,600}\)/g,
  duration_kv: /\bduration\s*:\s*[\d.]+(?:e\d)?/g,
  delay_kv: /\b(?:delay|staggerChildren|delayChildren|stagger)\s*:\s*[\d.]+/g,
  ms_literals: /\b(?:transition|animation)[^;"'`]{0,40}\b\d{2,4}ms\b[^;"'`]{0,40}/g,
  keyframes_css: /@keyframes\s+[\w-]+/g,
  reduced_motion: /prefers-reduced-motion[^{;]{0,40}/g,
  libs: /framer-motion|motion\/react|motion-dom|react-spring|@react-spring|gsap|ScrollTrigger|lottie|@rive-app|number-flow|@number-flow|anime\.js|popmotion|auto-animate|view-transition|startViewTransition|requestAnimationFrame/g,
};
const seen = new Set(); const queue = [...urls]; const files = []; const agg = {};
const ctx = (s, i, len) => s.slice(Math.max(0, i - 70), Math.min(s.length, i + len + 70)).replace(/\s+/g, " ");
while (queue.length && files.length < 60) {
  const u = queue.shift();
  if (!u || seen.has(u)) continue;
  seen.add(u);
  let body = "";
  try {
    const r = await fetch(u, { headers: { "user-agent": "Mozilla/5.0 motion-vision" } });
    if (!r.ok) { files.push({ url: u, status: r.status }); continue; }
    body = await r.text();
  } catch (e) { files.push({ url: u, error: String(e).slice(0, 120) }); continue; }
  files.push({ url: u, bytes: body.length });
  const origin = new URL(u).origin;
  if (/text\/html|<html/i.test(body.slice(0, 400))) {
    for (const m of body.matchAll(/(?:src|href)=["']([^"']+\.(?:js|mjs|css)(?:\?[^"']*)?)["']/g)) queue.push(new URL(m[1], u).href);
  }
  for (const m of body.matchAll(/["'`(]((?:\.{0,2}\/)?(?:[\w@.-]+\/)*[\w.-]+\.(?:js|mjs|css))["'`)]/g)) {
    try { const n = new URL(m[1], u); if (n.origin === origin && !seen.has(n.href)) queue.push(n.href); } catch {}
  }
  for (const [name, re] of Object.entries(PATTERNS)) {
    for (const m of body.matchAll(re)) {
      const key = m[0].replace(/\s+/g, " ").slice(0, 140);
      const a = (agg[name] ||= {});
      const e = (a[key] ||= { n: 0, files: new Set(), ctx: [] });
      e.n++; e.files.add(u.split("/").pop());
      if (e.ctx.length < 2 && name !== "libs") e.ctx.push(ctx(body, m.index, m[0].length));
    }
  }
}
const out = { files, patterns: {} };
for (const [name, a] of Object.entries(agg)) {
  out.patterns[name] = Object.entries(a).sort((x, y) => y[1].n - x[1].n).slice(0, name === "duration_kv" || name === "libs" ? 25 : 40)
    .map(([k, v]) => ({ match: k, n: v.n, files: [...v.files].slice(0, 3), ctx: name === "libs" ? undefined : v.ctx }));
}
console.log(JSON.stringify(out, null, 1));
