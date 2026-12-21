/* The Healthy Growth Equation: plays when it scrolls into view, holds the
   finished equation for 5 seconds, then starts over. Pauses off screen.
   Without JavaScript, or with reduced motion, the finished equation shows. */
(function () {
  var eq = document.getElementById('heq');
  if (!eq) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) {
    eq.classList.add('is-done');
    return;
  }
  var PLAY = 10800;  // the full sequence, title to plant
  var HOLD = 5000;   // time the finished equation stays before starting over
  var timer = 0, visible = false;

  eq.classList.add('is-ready');

  function play() {
    clearTimeout(timer);
    eq.classList.remove('is-on');
    void eq.offsetWidth;          // reset instantly so it can play again
    eq.classList.add('is-on');
    timer = setTimeout(function () { if (visible && !document.hidden) play(); }, PLAY + HOLD);
  }

  new IntersectionObserver(function (es) {
    var was = visible;
    visible = es[0].isIntersecting;
    if (visible && !was) play();
    if (!visible) clearTimeout(timer);
  }, { threshold: 0.35 }).observe(eq);

  document.addEventListener('visibilitychange', function () {
    if (!document.hidden && visible) play();
  });
})();
