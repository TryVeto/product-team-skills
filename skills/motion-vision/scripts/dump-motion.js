// In-page motion dump. Evaluate as a string with page.evaluate(src); it returns JSON.
// Reports: running Web Animations (CSS animations, CSS transitions, WAAPI), computed
// transition/animation on elements that have them, @keyframes, every easing literal in
// readable stylesheets, prefers-reduced-motion rules, unreadable (cross-origin) sheets,
// script URLs for scan-bundles.mjs, and motion-library fingerprints in the DOM.
(async () => {
  const path = (el) => {
    if (!el || el.nodeType !== 1) return String(el);
    const parts = [];
    let n = el;
    for (let i = 0; n && n.nodeType === 1 && i < 4; i++) {
      let s = n.tagName.toLowerCase();
      if (n.id) { parts.unshift(s + "#" + n.id); break; }
      const cls = [...n.classList].filter((c) => c.length < 40).slice(0, 3);
      if (cls.length) s += "." + cls.join(".");
      const aria = n.getAttribute("aria-label") || n.getAttribute("data-state") || "";
      if (aria && i === 0) s += `[${n.getAttribute("aria-label") ? "aria-label" : "data-state"}="${aria.slice(0, 30)}"]`;
      parts.unshift(s);
      n = n.parentElement;
    }
    return parts.join(" > ");
  };
  const trunc = (s, n = 400) => (s && s.length > n ? s.slice(0, n) + "…" : s);

  // 1. Running animations
  const animations = document.getAnimations().slice(0, 300).map((a) => {
    const e = a.effect;
    const t = e && e.getTiming ? e.getTiming() : {};
    let kf = [];
    try { kf = e.getKeyframes().slice(0, 8).map((k) => { const o = { ...k }; delete o.computedOffset; return o; }); } catch {}
    return {
      kind: a.constructor.name,
      name: a.animationName || a.transitionProperty || a.id || "",
      target: path(e && e.target) + (e && e.pseudoElement ? e.pseudoElement : ""),
      playState: a.playState,
      duration: t.duration, delay: t.delay, endDelay: t.endDelay,
      easing: t.easing, iterations: t.iterations, direction: t.direction, fill: t.fill,
      currentTime: a.currentTime == null ? null : Math.round(a.currentTime),
      playbackRate: a.playbackRate,
      keyframes: kf,
    };
  });

  // 2. Computed transition / animation on elements
  const groups = new Map();
  const els = [...document.querySelectorAll("body *")].slice(0, 6000);
  for (const el of els) {
    const cs = getComputedStyle(el);
    const tDur = cs.transitionDuration;
    const hasT = tDur && tDur.split(",").some((d) => parseFloat(d) > 0);
    const hasA = cs.animationName && cs.animationName !== "none";
    if (!hasT && !hasA) continue;
    const key = [
      hasT ? `transition: ${cs.transitionProperty} | ${tDur} | ${cs.transitionTimingFunction} | delay ${cs.transitionDelay}` : "",
      hasA ? `animation: ${cs.animationName} | ${cs.animationDuration} | ${cs.animationTimingFunction} | delay ${cs.animationDelay} | iter ${cs.animationIterationCount} | ${cs.animationDirection}` : "",
    ].filter(Boolean).join(" ;; ");
    const g = groups.get(key) || { style: key, count: 0, examples: [] };
    g.count++;
    if (g.examples.length < 3) g.examples.push(path(el));
    groups.set(key, g);
  }
  const computed = [...groups.values()].sort((a, b) => b.count - a.count).slice(0, 120);

  // 3. Stylesheets: keyframes, easing literals, reduced-motion rules
  const keyframes = [], reducedMotion = [], unreadable = [], easingCounts = {};
  const easingRe = /cubic-bezier\([^)]*\)|linear\([^)]{12,}\)|steps\([^)]*\)/g;
  const walk = (rules, media) => {
    for (const r of rules) {
      if (r.type === CSSRule.KEYFRAMES_RULE) keyframes.push({ name: r.name, media, css: trunc(r.cssText, 700) });
      else if (r.cssRules && r.conditionText !== undefined) {
        const cond = r.conditionText || r.media?.mediaText || "";
        if (/prefers-reduced-motion/.test(cond)) reducedMotion.push(trunc(r.cssText, 1200));
        walk(r.cssRules, cond);
      } else if (r.cssRules) walk(r.cssRules, media);
      const txt = r.cssText || "";
      for (const m of txt.match(easingRe) || []) easingCounts[m] = (easingCounts[m] || 0) + 1;
    }
  };
  for (const sh of document.styleSheets) {
    try { walk(sh.cssRules, ""); } catch { unreadable.push(sh.href); }
  }
  // Inline style attributes and custom properties that carry motion
  const rootCS = getComputedStyle(document.documentElement);
  const motionVars = {};
  for (const sh of document.styleSheets) {
    try {
      for (const r of sh.cssRules) {
        if (!r.style) continue;
        for (const p of r.style) if (p.startsWith("--") && /ease|dur|spring|motion|anim|transition|bezier|speed/i.test(p))
          motionVars[p] = rootCS.getPropertyValue(p).trim() || r.style.getPropertyValue(p).trim();
      }
    } catch {}
  }

  // 4. Scripts and library fingerprints
  const scripts = [...document.querySelectorAll("script[src], link[rel=modulepreload][href]")].map((s) => s.src || s.href);
  const html = document.documentElement.outerHTML;
  const fingerprints = {
    framerMotionStyleAttrs: document.querySelectorAll("[style*='will-change']").length,
    dataFramer: document.querySelectorAll("[data-framer-name],[data-framer-component-type]").length,
    numberFlow: document.querySelectorAll("number-flow, number-flow-react").length,
    lottie: /lottie/i.test(html), rive: /rive\.wasm|@rive-app/i.test(html), gsap: !!window.gsap,
    svgSmil: document.querySelectorAll("animate, animateTransform, animateMotion").length,
    videos: [...document.querySelectorAll("video")].map((v) => ({ src: v.currentSrc, autoplay: v.autoplay, loop: v.loop, dur: v.duration })),
    canvases: document.querySelectorAll("canvas").length,
  };

  return {
    url: location.href, at: new Date().toISOString(),
    viewport: { w: innerWidth, h: innerHeight, dpr: devicePixelRatio },
    prefersReducedMotion: matchMedia("(prefers-reduced-motion: reduce)").matches,
    animations, computed, keyframes, easings: easingCounts, motionVars, reducedMotion, unreadable, scripts, fingerprints,
  };
})()
