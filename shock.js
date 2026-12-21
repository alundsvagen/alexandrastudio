/* "Ad Spend Hurts." — an electric piece of type on the homepage.
   Idle: the letters hum. Every few seconds: a shock (sparks, colour split, flash).
   Touch, click or press Enter/Space: a bigger shock. Respects reduced motion. */
(function () {
  var stage = document.getElementById('shock');
  if (!stage) return;
  var text = stage.querySelector('.shock-text');
  var canvas = stage.querySelector('.shock-bolts');
  var ctx = canvas.getContext('2d');
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Split into letters so each one can jolt on its own.
  var label = text.getAttribute('data-text');
  var inner = text.querySelector('.shock-word');
  inner.textContent = '';
  var letters = [];
  label.split(' ').forEach(function (word, wi, all) {
    var w = document.createElement('span');
    w.className = 'shock-w';
    word.split('').forEach(function (ch) {
      var s = document.createElement('span');
      s.className = 'shock-l';
      s.textContent = ch;
      s.style.setProperty('--d', (Math.random() * -1.2).toFixed(2) + 's');
      s.setAttribute('aria-hidden', 'true');
      w.appendChild(s);
      letters.push(s);
    });
    inner.appendChild(w);
    if (wi < all.length - 1) inner.appendChild(document.createTextNode(' '));
  });

  if (calm) return; // still type, no motion

  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  function size() {
    var r = stage.getBoundingClientRect();
    canvas.width = r.width * dpr; canvas.height = r.height * dpr;
    canvas.style.width = r.width + 'px'; canvas.style.height = r.height + 'px';
  }
  size();
  window.addEventListener('resize', size);

  var bolts = [];
  function bolt(x1, y1, x2, y2, width) {
    var pts = [[x1, y1]], segs = 9 + (Math.random() * 6 | 0);
    var dx = x2 - x1, dy = y2 - y1, len = Math.hypot(dx, dy), nx = -dy / len, ny = dx / len;
    for (var i = 1; i < segs; i++) {
      var t = i / segs, off = (Math.random() - .5) * len * .22;
      pts.push([x1 + dx * t + nx * off, y1 + dy * t + ny * off]);
    }
    pts.push([x2, y2]);
    bolts.push({ pts: pts, w: width, born: performance.now(), life: 260 + Math.random() * 160 });
    // A small fork
    if (Math.random() < .7) {
      var k = 2 + (Math.random() * (segs - 3) | 0), p = pts[k];
      var fx = p[0] + (Math.random() - .5) * len * .5, fy = p[1] + (Math.random() - .3) * len * .4;
      var fpts = [p];
      for (var j = 1; j <= 4; j++) fpts.push([p[0] + (fx - p[0]) * j / 4 + (Math.random() - .5) * 18, p[1] + (fy - p[1]) * j / 4 + (Math.random() - .5) * 18]);
      bolts.push({ pts: fpts, w: width * .55, born: performance.now(), life: 200 });
    }
  }
  function letterPoint(s) {
    var r = s.getBoundingClientRect(), o = stage.getBoundingClientRect();
    return [r.left - o.left + r.width * (.2 + Math.random() * .6), r.top - o.top + r.height * (.25 + Math.random() * .5)];
  }
  function edgePoint() {
    var w = canvas.width / dpr, h = canvas.height / dpr, e = Math.random() * 4 | 0;
    return e === 0 ? [Math.random() * w, 0] : e === 1 ? [w, Math.random() * h] : e === 2 ? [Math.random() * w, h] : [0, Math.random() * h];
  }

  var raf = 0;
  function draw(now) {
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    bolts = bolts.filter(function (b) { return now - b.born < b.life; });
    bolts.forEach(function (b) {
      var a = 1 - (now - b.born) / b.life;
      var flick = Math.random() < .25 ? .35 : 1;
      ctx.lineJoin = 'round'; ctx.lineCap = 'round';
      [[b.w * 5, 'rgba(67,139,255,' + (.25 * a * flick) + ')', 24], [b.w * 2, 'rgba(67,139,255,' + (.9 * a * flick) + ')', 12], [b.w * .7, 'rgba(255,255,255,' + (a * flick) + ')', 0]].forEach(function (L) {
        ctx.beginPath();
        b.pts.forEach(function (p, i) { i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); });
        ctx.lineWidth = L[0]; ctx.strokeStyle = L[1]; ctx.shadowColor = '#438BFF'; ctx.shadowBlur = L[2];
        ctx.stroke();
      });
    });
    raf = bolts.length ? requestAnimationFrame(draw) : 0;
  }
  function kick() { if (!raf) raf = requestAnimationFrame(draw); }

  var busy = false;
  function shock(big, at) {
    if (busy) return;
    busy = true;
    stage.classList.remove('is-zap', 'is-zap-big');
    void stage.offsetWidth; // restart the animation
    stage.classList.add(big ? 'is-zap-big' : 'is-zap');
    letters.forEach(function (s) {
      var a = big ? 26 : 12;
      s.style.setProperty('--jx', ((Math.random() - .5) * a).toFixed(1) + 'px');
      s.style.setProperty('--jy', ((Math.random() - .5) * a * .8).toFixed(1) + 'px');
      s.style.setProperty('--jr', ((Math.random() - .5) * (big ? 14 : 6)).toFixed(1) + 'deg');
    });
    var n = big ? 6 : 3;
    for (var i = 0; i < n; i++) {
      var target = letterPoint(letters[Math.random() * letters.length | 0]);
      var from = at && i < 3 ? at : edgePoint();
      bolt(from[0], from[1], target[0], target[1], big ? 2.6 : 1.8);
    }
    if (big && navigator.vibrate) { try { navigator.vibrate([40, 30, 70]); } catch (e) {} }
    kick();
    setTimeout(function () { stage.classList.remove('is-zap', 'is-zap-big'); busy = false; }, big ? 620 : 420);
  }

  // Automatic shocks while visible, never faster than one every 2.4 s.
  var timer = 0, visible = false;
  function loop() {
    clearTimeout(timer);
    if (!visible || document.hidden) return;
    timer = setTimeout(function () { shock(false); loop(); }, 2400 + Math.random() * 2600);
  }
  new IntersectionObserver(function (es) {
    visible = es[0].isIntersecting;
    if (visible) { setTimeout(function () { shock(false); }, 350); loop(); } else clearTimeout(timer);
  }, { threshold: .35 }).observe(stage);
  document.addEventListener('visibilitychange', loop);

  // Interaction: the nearer the pointer, the harder it buzzes.
  stage.addEventListener('pointermove', function (e) {
    var r = text.getBoundingClientRect();
    var cx = Math.max(r.left, Math.min(e.clientX, r.right)), cy = Math.max(r.top, Math.min(e.clientY, r.bottom));
    var d = Math.hypot(e.clientX - cx, e.clientY - cy);
    stage.style.setProperty('--amp', Math.max(1, 4 - d / 60).toFixed(2));
  });
  stage.addEventListener('pointerleave', function () { stage.style.setProperty('--amp', 1); });
  var lastEnter = 0;
  stage.addEventListener('pointerenter', function (e) {
    if (e.pointerType === 'mouse' && performance.now() - lastEnter > 2500) { lastEnter = performance.now(); shock(false); }
  });
  stage.addEventListener('click', function (e) {
    var o = stage.getBoundingClientRect();
    busy = false;
    shock(true, [e.clientX - o.left, e.clientY - o.top]);
  });
  stage.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); busy = false; shock(true); }
  });
})();
