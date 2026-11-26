// In-page: every readable CSS rule whose selector matches a regex and that sets motion
// (transition, animation, transform, opacity, filter, will-change). Evaluate as
//   page.evaluate(src.split("RE_PLACEHOLDER").join("hero|btn"))   (empty string matches all)
(() => {
  const re = new RegExp("RE_PLACEHOLDER");
  const out = [];
  const walk = (rules, cond) => {
    for (const r of rules) {
      if (r.cssRules && !r.selectorText) walk(r.cssRules, r.conditionText || r.media?.mediaText || cond);
      else if (r.selectorText && re.test(r.selectorText) && /transition|animation|transform|opacity|filter|will-change/.test(r.cssText))
        out.push((cond ? "@media " + cond + " :: " : "") + r.cssText);
    }
  };
  for (const s of document.styleSheets) { try { walk(s.cssRules, ""); } catch {} }
  return out.join("\n");
})()
