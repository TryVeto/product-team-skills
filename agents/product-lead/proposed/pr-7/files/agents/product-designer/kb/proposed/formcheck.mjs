import { chromium } from "/usr/local/lib/node_modules/playwright/index.mjs";
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
for (const s of process.argv.slice(2)) {
  await p.goto("file://" + s);
  const r = await p.evaluate(() => [...document.querySelectorAll('[role=dialog] input:not([type=checkbox]),[role=dialog] select,[role=dialog] label,[role=dialog] button')].map(e => { const b = e.getBoundingClientRect(); const cs = getComputedStyle(e); return [e.tagName, (e.innerText || e.id || '').trim().slice(0, 24), Math.round(b.height), parseFloat(cs.fontSize), cs.fontFamily.split(',')[0]]; }));
  const bad = r.filter(([t, , h, f]) => ((t === 'INPUT' || t === 'SELECT' || t === 'BUTTON') && h < 40) || f < 14);
  console.log(s.split('/').pop(), r.length, 'controls;', bad.length ? 'FAIL ' + JSON.stringify(bad) : 'pass', '| fonts:', [...new Set(r.map(x => x[4]))].join(','));
}
await b.close();
