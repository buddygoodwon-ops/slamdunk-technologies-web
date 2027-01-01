/* Floating pill footer bar — shared behavior (Glenn 9/3)
   Active-state toggle, home-aware highlight, Share via Web Share API with clipboard fallback. */
(function () {
  function clearActive() {
    document.querySelectorAll('.footer-btn').forEach(function (b) { b.classList.remove('active'); });
  }
  document.querySelectorAll('.footer-btn').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      var isHome = btn.getAttribute('data-home') === '1';
      var isShare = btn.getAttribute('data-share') === '1';

      if (isShare) {
        e.preventDefault();
        clearActive();
        btn.classList.add('active');
        if (navigator.share) {
          navigator.share({ title: document.title, url: location.href }).catch(function () {});
        } else if (navigator.clipboard) {
          navigator.clipboard.writeText(location.href).catch(function () {});
        }
        return;
      }

      // Home icon on the home page = smooth-scroll to top instead of reloading
      if (isHome) {
        var p = location.pathname.split('/').pop() || 'index.html';
        if (p === 'index.html' || p === '') {
          e.preventDefault();
          clearActive();
          btn.classList.add('active');
          window.scrollTo({ top: 0, behavior: 'smooth' });
          return;
        }
      }

      clearActive();
      btn.classList.add('active');
    });
  });

  // Home active on home page
  (function () {
    var p = location.pathname.split('/').pop() || 'index.html';
    if (p === 'index.html' || p === '' || p === '/') {
      var h = document.querySelector('.footer-btn[data-home="1"]');
      if (h) h.classList.add('active');
    }
  })();
})();

/* Legal footer links (Terms of Service + Privacy Policy) — added to every page that loads this script. */
(function () {
  if (document.querySelector('.legal-links')) return;
  var d = document.createElement('div');
  d.className = 'legal-links';
  d.setAttribute('role', 'contentinfo');
  d.style.cssText = 'text-align:center;font:12px/1.6 Inter,ui-sans-serif,system-ui,sans-serif;color:#7b83a8;padding:18px 16px 96px;';
  var y = new Date().getFullYear();
  d.innerHTML = '&copy; ' + y + ' SlamDunk Technologies &middot; ' +
    '<a href="mismo-plugin.html" style="color:#aab1d1;text-decoration:underline;text-underline-offset:3px">Latest Products</a> &middot; ' +
    '<a href="web-design.html" style="color:#aab1d1;text-decoration:underline;text-underline-offset:3px">Web Design</a> &middot; ' +
    '<a href="terms.html" style="color:#aab1d1;text-decoration:underline;text-underline-offset:3px">Terms of Service</a> &middot; ' +
    '<a href="privacy.html" style="color:#aab1d1;text-decoration:underline;text-underline-offset:3px">Privacy Policy</a> &middot; ' +
    '<a href="https://daky4xweau.zite.so" target="_blank" rel="noopener" style="color:#aab1d1;text-decoration:underline;text-underline-offset:3px">Client Discovery Questionnaire</a>';
  document.body.appendChild(d);
})();
