// In-page per-frame sampler. Evaluate once, then:
//   __mvSampler.start([{ sel: "css selector", props: ["tx","ty","scale","rot","opacity","x","y","w","h","text", "css:--var", "css:clip-path", "attr:class"] , all?: true }])
//   ... trigger the interaction ...
//   __mvSampler.stop()  -> { frames: n, series: { "<sel>|<prop>": [[tVirtualMs, value], ...] } }
// Values are recorded only when they change (plus the first frame), on every animation frame.
// tVirtual uses __mv.vnow() when timewarp is installed, so slowed runs report page time.
(() => {
  const now = () => (window.__mv && window.__mv.vnow ? window.__mv.vnow() : performance.now());
  const raf = window.__mvRealRAF || window.requestAnimationFrame.bind(window);
  const decompose = (m) => {
    if (!m || m === "none") return { tx: 0, ty: 0, scale: 1, sx: 1, sy: 1, rot: 0 };
    const M = new DOMMatrixReadOnly(m);
    const sx = Math.hypot(M.a, M.b), sy = Math.hypot(M.c, M.d);
    return { tx: M.e, ty: M.f, sx, sy, scale: sx, rot: Math.atan2(M.b, M.a) * 180 / Math.PI };
  };
  const read = (el, prop) => {
    if (!el) return null;
    if (prop === "text") return (el.textContent || "").trim().replace(/\s+/g, " ").slice(0, 60);
    if (prop.startsWith("attr:")) return el.getAttribute(prop.slice(5));
    if (prop.startsWith("css:")) return getComputedStyle(el).getPropertyValue(prop.slice(4)).trim();
    if (["x", "y", "w", "h"].includes(prop)) {
      const r = el.getBoundingClientRect();
      return +({ x: r.left, y: r.top, w: r.width, h: r.height }[prop]).toFixed(2);
    }
    const cs = getComputedStyle(el);
    if (prop === "opacity") return +(+cs.opacity).toFixed(4);
    const d = decompose(cs.transform);
    return +(d[prop] ?? 0).toFixed(prop === "rot" ? 2 : 4);
  };
  let running = false, series = {}, last = {}, lastT = {}, prevT = 0, frames = 0, t0 = 0, specs = [];
  const tick = () => {
    if (!running) return;
    frames++;
    const t = +(now() - t0).toFixed(2);
    for (const s of specs) {
      const els = s.all ? [...document.querySelectorAll(s.sel)].slice(0, 12) : [document.querySelector(s.sel)];
      els.forEach((el, i) => {
        for (const p of s.props) {
          const k = `${s.sel}${s.all ? "#" + i : ""}|${p}`;
          const v = read(el, p);
          const a = (series[k] = series[k] || []);
          if (last[k] !== v || frames === 1) {
            // keep the rest point: the frame just before a change starts
            if (frames > 1 && lastT[k] < prevT) a.push([prevT, last[k]]);
            a.push([t, v]); last[k] = v; lastT[k] = t;
          }
        }
      });
    }
    prevT = t;
    if (frames < 20000) raf(tick);
  };
  window.__mvSampler = {
    start(sp) { specs = sp; series = {}; last = {}; lastT = {}; prevT = 0; frames = 0; t0 = now(); running = true; raf(tick); return true; },
    stop() {
      running = false;
      const t = +(now() - t0).toFixed(2);
      for (const k in last) { const a = series[k]; if (a && a[a.length - 1][0] !== t) a.push([t, last[k]]); }
      return { frames, durationMs: t, series };
    },
  };
})();
