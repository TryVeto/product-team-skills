// In-page clock warp. Injected before page scripts (Page.addScriptToEvaluateOnNewDocument)
// or evaluated late (then only code that reads the clock afterwards is slowed).
// window.__mv.setRate(r): r < 1 slows JS-driven motion (rAF springs, setTimeout timelines,
// Date/performance clocks). CSS/WAAPI motion is slowed separately with CDP
// Animation.setPlaybackRate. Virtual time stays continuous across rate changes.
(() => {
  if (window.__mv && window.__mv.timewarp) return;
  const realPerf = performance.now.bind(performance);
  const realDate = Date.now.bind(Date);
  const realRAF = window.requestAnimationFrame.bind(window);
  const realST = window.setTimeout.bind(window);
  const realSI = window.setInterval.bind(window);
  let rate = 1, anchorReal = realPerf(), anchorVirt = anchorReal;
  const vnow = () => anchorVirt + (realPerf() - anchorReal) * rate;
  const dateOffset = realDate() - realPerf();
  performance.now = () => vnow();
  Date.now = () => Math.round(vnow() + dateOffset);
  window.requestAnimationFrame = (cb) => realRAF(() => cb(vnow()));
  window.setTimeout = (fn, ms = 0, ...a) => realST(fn, (Number(ms) || 0) / rate, ...a);
  window.setInterval = (fn, ms = 0, ...a) => realSI(fn, (Number(ms) || 0) / rate, ...a);
  window.__mv = Object.assign(window.__mv || {}, {
    timewarp: true,
    setRate(r) { anchorVirt = vnow(); anchorReal = realPerf(); rate = r; return rate; },
    rate: () => rate,
    vnow,
    realNow: realPerf,
  });
})();
