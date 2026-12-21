/* Nordic GTM Sprint: the two buckets fill with water when they scroll into view. */
(function () {
  var b = document.getElementById('buckets');
  if (!b || window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
  b.classList.add('is-ready');
  var io = new IntersectionObserver(function (es) {
    if (!es[0].isIntersecting) return;
    io.disconnect();
    b.classList.add('is-on');
  }, { threshold: 0.4 });
  io.observe(b);
})();
