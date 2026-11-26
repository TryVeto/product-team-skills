// Landing page scorer: renders the page in ego-browser (never Playwright), watches the demo end to end,
// measures the automatic rubric checks and saves every frame the judge needs.
// Run through scripts/score.sh, which fills CONFIG_PATH and pipes this file into `ego-browser nodejs`.
const fs = await import('node:fs/promises');
const CFG = JSON.parse(await fs.readFile('__CONFIG_PATH__', 'utf8'));
const OUT = CFG.out, URL0 = CFG.url, SCRAWL = 'https://scrawl.kitlangton.com';
await fs.mkdir(OUT + '/frames', { recursive: true });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const M = { url: URL0, at: new Date().toISOString(), errors: [], notes: [] };
const q = (u, p) => u + (u.includes('?') ? '&' : '?') + p;

const task = await taskSpace(CFG.space || 'landing-page-score');
const page = task.page('p1');
const COLLECT = `window.__errs=[];addEventListener('error',e=>__errs.push(String(e.message||e)));addEventListener('unhandledrejection',e=>__errs.push('rejection: '+String(e.reason)));const _ce=console.error;console.error=function(...a){__errs.push('console.error: '+a.map(String).join(' '));_ce.apply(console,a)};`;
await page.cdp('Page.enable');
await page.cdp('Page.addScriptToEvaluateOnNewDocument', { source: COLLECT });

async function viewport(w, h, mobile) {
  await page.cdp('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: mobile ? 2 : 1, mobile: !!mobile });
  await page.cdp('Emulation.setTouchEmulationEnabled', { enabled: !!mobile, maxTouchPoints: mobile ? 5 : 1 });
}
async function load(u, wait = 1500) { await page.goto(u, { timeout: 45000 }); await sleep(wait); }
async function errs(label) { const e = await page.evaluate(() => window.__errs || []); e.forEach(x => M.errors.push(label + ': ' + x)); }
async function shot(name, opts = {}) { try { return await page.screenshot({ path: `${OUT}/${name}.png`, ...opts }); } catch (e) { M.notes.push(`screenshot ${name} failed: ${e.message}`); } }
async function stageClip() {
  return page.evaluate(() => { const w = document.querySelector('#wrap'); w.scrollIntoView({ block: 'center' }); const r = w.getBoundingClientRect();
    return { x: Math.max(0, r.left + scrollX), y: Math.max(0, r.top + scrollY), width: r.width, height: r.height }; });
}

// ---------- 1. Desktop 1440: first viewport, copy, structure ----------
await viewport(1440, 900, false);
await load(URL0, 3200);
await shot('ours-1440');
await page.evaluate(() => { const w = document.querySelector('#wrap'); w && w.scrollIntoView({ block: 'center' }); }); await sleep(1500);
M.beforeGesture = await page.evaluate(() => ({ audioCreated: window.__audioCreated, sounds: (window.__soundLog || []).length, autoplaying: !!(window.__stage && window.__stage.playing) }));
await page.evaluate(() => window.scrollTo(0, 0)); await sleep(300);
M.desktop = await page.evaluate(() => {
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.opacity !== '0'; };
  const words = s => (s || '').trim().split(/\s+/).filter(Boolean).length;
  const h1 = document.querySelector('h1'), lede = document.querySelector('.lede');
  const lh = lede ? parseFloat(getComputedStyle(lede).lineHeight) : 1;
  const lum = c => { const m = c.match(/[\d.]+/g); if (!m) return 0; const [r, g, b, a = 1] = m.map(Number); return a < .9 ? 0 : (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255; };
  const bright = [...document.querySelectorAll('a,button')].filter(el => { const r = el.getBoundingClientRect(); return vis(el) && r.top < 900 && r.bottom > 0 && !el.closest('#stage') && lum(getComputedStyle(el).backgroundColor) > .85 && r.width > 60; }).map(el => el.textContent.trim());
  const outside = document.body.cloneNode(true); outside.querySelectorAll('#stage,script,style,.sr').forEach(n => n.remove());
  const text = outside.innerText || outside.textContent;
  const banned = ['powerful', 'seamless', 'seamlessly', 'effortless', 'effortlessly', 'revolutionary', 'cutting-edge', 'blazing', 'supercharge', 'unlock', 'empower', 'leverage', 'ai-powered', 'next-generation', 'game-changing', 'world-class', 'robust', 'streamline', 'elevate', 'learn more', 'click here', '!'];
  const low = text.toLowerCase();
  const wrap = document.querySelector('#wrap'), wr = wrap && wrap.getBoundingClientRect();
  const st = window.__stage || null;
  return {
    title: document.title,
    headline: h1 && h1.textContent.trim(), headlineWords: words(h1 && h1.textContent), headlineEndsWithStop: !!(h1 && /\.$/.test(h1.textContent.trim())),
    headlineLines: h1 ? Math.round(h1.getBoundingClientRect().height / parseFloat(getComputedStyle(h1).lineHeight)) : 0,
    lede: lede && lede.textContent.trim().replace(/\s+/g, ' '), ledeWords: words(lede && lede.textContent), ledeLines: lede ? Math.round(lede.getBoundingClientRect().height / lh) : 0,
    brightButtonsInFirstViewport: bright,
    cmdPillInFirstViewport: [...document.querySelectorAll('.cmd-pill')].some(el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.top < 900 && r.bottom > 0; }),
    stageTopInFirstViewport: wr ? Math.round(wr.top) : null,
    bannedFound: banned.filter(b => b === '!' ? /\w!(\s|$)/.test(text) : new RegExp('\\b' + b.replace('-', '\\-') + '\\b').test(low)),
    leftoverSlots: /SLOT:|REPLACE|lorem|ipsum|TODO/i.test(text),
    sectionTitles: [...document.querySelectorAll('.section h2, section h2')].map(h => h.textContent.trim()),
    howCards: document.querySelectorAll('#how .card').length,
    howSeekButtons: [...document.querySelectorAll('#how [data-seek]')].map(b => +b.dataset.seek),
    hasInstall: !!document.querySelector('#install [data-copy]'),
    pageNumbers: (text.match(/\b\d[\d,.]*\s?(%|x|×|h|m|min|ms|s|hrs|hours|minutes|k)?\b/g) || []).length,
    pageNumberSamples: (text.match(/[^\n.]{0,24}\b\d[\d,.:]*\s?(%|×|x|h|m|min|ms|hrs|hours|minutes)?[^\n.]{0,16}/g) || []).slice(0, 12),
    stage: st && { END: st.END, chapters: st.chapters.map(c => ({ label: c.label, start: c.start, caption: c.caption })), cues: st.cues, worlds: st.worlds, payoffT: st.payoffT },
    scrollWidth: document.documentElement.scrollWidth, innerWidth,
  };
});
await shot('ours-1440-full', { fullPage: true });
await errs('load-1440');

// ---------- 2. Frames: every chapter of every world, at mid-chapter, via __stageAt ----------
const ST = M.desktop.stage;
if (!ST) { M.notes.push('window.__stage missing: the engine did not run'); }
else {
  const clip = await stageClip();
  const mids = ST.chapters.map((c, i) => { const b = ST.chapters[i + 1] ? ST.chapters[i + 1].start : ST.END; return +(c.start + (b - c.start) * .62).toFixed(2); });
  M.frameTimes = mids;
  M.frameNumbers = {};
  for (const w of ST.worlds) {
    for (let i = 0; i < mids.length; i++) {
      await page.evaluate(([x, w]) => window.__stageAt(x, w), [mids[i], w]); await sleep(650);
      await shot(`frames/d-${w}-ch${i}`, { clip });
      M.frameNumbers[`${w}-ch${i}`] = await page.evaluate(() => {
        const st = document.querySelector('#stage .world.on'); if (!st) return [];
        const out = []; const walk = document.createTreeWalker(st, NodeFilter.SHOW_TEXT);
        while (walk.nextNode()) { const n = walk.currentNode, el = n.parentElement, s = getComputedStyle(el), r = el.getBoundingClientRect();
          if (/\d/.test(n.textContent) && r.width && s.opacity !== '0' && s.visibility !== 'hidden' && !el.closest('[style*="opacity: 0"]')) out.push(n.textContent.trim()); }
        return out.slice(0, 40);
      });
    }
    await page.evaluate(([x, w]) => window.__stageAt(x, w), [ST.payoffT, w]); await sleep(650);
    await shot(`frames/d-${w}-payoff`, { clip });
    // cue sync: the stage must visibly change around each cue
    for (const [k, c] of ST.cues.entries()) {
      if (c.world && c.world !== w) continue;
      await page.evaluate(([x, w]) => window.__stageAt(x, w), [Math.max(0, c.t - .3), w]); await sleep(600);
      await shot(`frames/cue-${w}-${k}-a`, { clip });
      await page.evaluate(([x, w]) => window.__stageAt(x, w), [c.t + .45, w]); await sleep(600);
      await shot(`frames/cue-${w}-${k}-b`, { clip });
    }
  }
  // seek exactness: chapter button jumps to the chapter start
  await page.evaluate(() => window.__stageAt(0, window.__stage.worlds[0]));
  const last = ST.chapters.length - 1;
  M.seek = await page.evaluate(async (i) => { const b = document.querySelectorAll('#chapters .chap')[i]; b.click(); const t0 = window.__stage.t; return { clicked: i, tAfterClick: t0, want: window.__stage.chapters[i].start, playing: window.__stage.playing }; }, last);
  // device toggle
  if (ST.worlds.length > 1) {
    M.toggle = [];
    for (const w of ST.worlds) {
      const r = await page.evaluate((w) => { const b = document.querySelector(`#devices [data-world="${w}"]`); if (!b) return { w, ok: false, why: 'no tab' }; b.click();
        const on = document.querySelector('#stage .world.on'); return { w, ok: !!on && on.dataset.world === w && window.__stage.world === w, tabVisible: b.getBoundingClientRect().width > 0 }; }, w);
      M.toggle.push(r);
    }
  }
}
await errs('frames-1440');

// ---------- 3. Hero object: press, drag, release; it must spring back with overshoot and make a small sound ----------
await page.evaluate(() => window.scrollTo(0, 0)); await sleep(300);
const mr = await page.evaluate(() => { const m = document.querySelector('#mark'); if (!m) return null; const r = m.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; });
if (!mr) M.hero = { ok: false, why: 'no #mark' };
else {
  const mouse = (type, x, y) => page.cdp('Input.dispatchMouseEvent', { type, x, y, button: 'left', buttons: type === 'mouseReleased' ? 0 : 1, clickCount: 1 });
  const before = (await page.evaluate(() => window.__soundLog.length));
  await mouse('mousePressed', mr.x, mr.y);
  for (let i = 1; i <= 8; i++) { await mouse('mouseMoved', mr.x + i * 10, mr.y + i * 4); await sleep(16); }
  const during = await page.evaluate(() => new DOMMatrix(getComputedStyle(document.querySelector('#mark')).transform).m41);
  await page.evaluate(() => { window.__heroS = []; const t0 = performance.now(); (function f() { const m = new DOMMatrix(getComputedStyle(document.querySelector('#mark')).transform); window.__heroS.push([Math.round(performance.now() - t0), +m.m41.toFixed(2)]); if (performance.now() - t0 < 1600) requestAnimationFrame(f); })(); });
  await mouse('mouseReleased', mr.x + 80, mr.y + 32);
  await sleep(1800);
  const s = await page.evaluate(() => window.__heroS);
  const xs = s.map(p => p[1]); const minX = Math.min(...xs), end = xs[xs.length - 1];
  const settle = (s.find((p, i) => s.slice(i).every(q => Math.abs(q[1]) < .5)) || [9999])[0];
  const after = await page.evaluate(() => window.__soundLog.filter(x => x.hero).length);
  M.hero = { dragOffsetPx: +during.toFixed(1), overshootPx: +Math.min(0, minX).toFixed(1), endPx: end, settleMs: settle, heroSound: after > 0 && (await page.evaluate(() => window.__soundLog.length)) > before };
  M.hero.ok = Math.abs(M.hero.dragOffsetPx) > 20 && M.hero.overshootPx < -1 && Math.abs(end) < .5 && settle < 1500 && M.hero.heroSound;
}
await errs('hero');

// ---------- 4. Real-time play-through with sound: cues fire on time, end card appears ----------
await load(URL0, 1200);
await page.evaluate(() => document.querySelector('#wrap').scrollIntoView({ block: 'center' })); await sleep(400);
await page.click('#playPill', { label: 'play demo with sound' });
const runMs = Math.round(((ST && ST.END) || 30) * 1000 + 1800);
await sleep(runMs);
M.playthrough = await page.evaluate(() => ({ soundLog: window.__soundLog, ended: document.querySelector('#endcard').classList.contains('on'), t: window.__stage.t, soundOn: window.__stage.soundOn, audioCreatedAfterGesture: window.__audioCreated != null && window.__firstGesture != null && window.__audioCreated >= window.__firstGesture }));
await errs('playthrough');
// end card second button works
M.endNext = await page.evaluate(() => { const b = document.querySelector('#endNext'); if (!b) return null; const w0 = window.__stage.world; b.click(); return { label: b.textContent.trim(), worldBefore: w0, worldAfter: window.__stage.world, hash: location.hash }; });

// ---------- 5. How it works cards seek the stage ----------
M.cardSeek = await page.evaluate(() => [...document.querySelectorAll('#how [data-seek]')].map(b => { b.click(); const i = +b.dataset.seek; return { i, ok: Math.abs(window.__stage.t - window.__stage.chapters[i].start) < .2 }; }));

// ---------- 6. Reduced motion: no autoplay, holds the payoff ----------
await page.cdp('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });
await load(URL0, 2500);
M.reduced = await page.evaluate(() => ({ playing: window.__stage.playing, t: window.__stage.t, payoffT: window.__stage.payoffT }));
M.reduced.ok = !M.reduced.playing && Math.abs(M.reduced.t - M.reduced.payoffT) < .05;
await page.evaluate(() => document.querySelector('#wrap').scrollIntoView({ block: 'center' })); await sleep(300);
await shot('ours-1440-reduced');
await page.cdp('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'no-preference' }] });

// ---------- 7. Phone 390 ----------
await viewport(390, 844, true);
await page.cdp('Network.enable'); await page.cdp('Network.setCacheDisabled', { cacheDisabled: true });
await load(URL0, 2500);
await shot('ours-390');
M.phone = await page.evaluate(() => {
  const small = [...document.querySelectorAll('a,button,[role=tab],input,summary')].filter(el => { if (el.closest('#stage')) return false; const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    if (!r.width || s.visibility === 'hidden' || s.display === 'none' || el.closest('[hidden]')) return false; if (el.closest('p') && el.tagName === 'A') return false; return r.width < 44 || r.height < 44; })
    .map(el => `${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''}${el.className ? '.' + String(el.className).split(' ')[0] : ''} "${el.textContent.trim().slice(0, 24)}" ${Math.round(el.getBoundingClientRect().width)}x${Math.round(el.getBoundingClientRect().height)}`);
  const h1 = document.querySelector('h1');
  return { overflowX: document.documentElement.scrollWidth - innerWidth, smallTargets: small, h1Lines: h1 ? Math.round(h1.getBoundingClientRect().height / parseFloat(getComputedStyle(h1).lineHeight)) : 0,
    minStageText: (() => { const s = parseFloat(getComputedStyle(document.querySelector('#stage')).getPropertyValue('--s')) || 0; return +(13 * s).toFixed(1); })() };
});
await shot('ours-390-full', { fullPage: true });
if (ST) {
  const clip = await stageClip();
  for (const w of ST.worlds) for (let i = 0; i < M.frameTimes.length; i++) {
    await page.evaluate(([x, w]) => window.__stageAt(x, w), [M.frameTimes[i], w]); await sleep(900);
    await shot(`frames/m-${w}-ch${i}`, { clip });
  }
}
await errs('phone-390');

// ---------- 8. Scrawl, same sizes (cached per day) ----------
const day = new Date().toISOString().slice(0, 10), cache = `${CFG.cache}/${day}`;
await fs.mkdir(cache, { recursive: true });
const have = async f => fs.access(f).then(() => true, () => false);
if (!(await have(`${cache}/scrawl-1440.png`))) {
  await viewport(1440, 900, false); await load(SCRAWL, 2500); await page.screenshot({ path: `${cache}/scrawl-1440.png` });
  await page.screenshot({ path: `${cache}/scrawl-1440-full.png`, fullPage: true });
  await viewport(390, 844, true); await load(SCRAWL, 2500); await page.screenshot({ path: `${cache}/scrawl-390.png` });
}
for (const f of ['scrawl-1440.png', 'scrawl-1440-full.png', 'scrawl-390.png']) await fs.copyFile(`${cache}/${f}`, `${OUT}/${f}`).catch(() => {});

await page.cdp('Emulation.clearDeviceMetricsOverride');
await page.goto('about:blank');
await fs.writeFile(`${OUT}/measure.json`, JSON.stringify(M, null, 2));
await task.finish({ keep: [] });
console.log(JSON.stringify({ ok: true, out: OUT, errors: M.errors.length }));
