/* The Healthy Growth Equation: plays once when it scrolls into view.
   Without JavaScript, or with reduced motion, the finished equation shows. */
(function () {
  var eq = document.getElementById('heq');
  if (!eq) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) {
    eq.classList.add('is-done');
    return;
  }
  eq.classList.add('is-ready');
  var io = new IntersectionObserver(function (es) {
    if (!es[0].isIntersecting) return;
    io.disconnect();
    eq.classList.add('is-on');
  }, { threshold: 0.35 });
  io.observe(eq);
})();
