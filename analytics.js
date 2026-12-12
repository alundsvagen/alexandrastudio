/* Google Analytics 4 (G-SYCJNCLLMW) with Consent Mode: nothing is stored and no
   cookies are set until the visitor accepts. The choice is remembered on this device. */
(function () {
  var ID = 'G-SYCJNCLLMW', KEY = 'as_consent';
  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = gtag;
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  gtag('consent', 'default', {
    analytics_storage: saved === 'granted' ? 'granted' : 'denied',
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'
  });
  gtag('js', new Date());
  gtag('config', ID, { anonymize_ip: true });
  var s = document.createElement('script');
  s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
  document.head.appendChild(s);

  function choose(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
    gtag('consent', 'update', { analytics_storage: v });
    var b = document.getElementById('as-consent'); if (b) b.remove();
  }
  function banner() {
    if (saved) return;
    var st = document.createElement('style');
    st.textContent = '#as-consent{position:fixed;left:16px;right:16px;bottom:16px;max-width:560px;margin:0 auto;z-index:99;background:#fff;color:#000;border:1px solid rgba(0,0,0,.14);border-radius:24px;padding:20px 22px;box-shadow:0 12px 40px rgba(0,0,0,.14);font:15px/1.5 "DM Sans",system-ui,sans-serif}#as-consent p{margin:0 0 14px}#as-consent div{display:flex;gap:10px}#as-consent button{font:600 14px "DM Sans",system-ui,sans-serif;border-radius:999px;padding:10px 20px;cursor:pointer;border:1px solid #000;background:#fff;color:#000}#as-consent button.y{background:#000;color:#fff}';
    document.head.appendChild(st);
    var d = document.createElement('div');
    d.id = 'as-consent'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Cookies');
    d.innerHTML = '<p>We use Google Analytics to see which pages help visitors. It only runs if you accept.</p><div><button class="y" type="button">Accept</button><button type="button">Decline</button></div>';
    d.querySelector('.y').onclick = function () { choose('granted'); };
    d.querySelectorAll('button')[1].onclick = function () { choose('denied'); };
    document.body.appendChild(d);
  }
  if (document.body) banner(); else document.addEventListener('DOMContentLoaded', banner);
})();
