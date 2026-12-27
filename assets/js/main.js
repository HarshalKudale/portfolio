/* Harshal Kudale · portfolio. Small, dependency-free progressive enhancement. */
(function () {
  'use strict';

  var doc = document.documentElement;
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ---------- Toast ---------- */
  var toastTimer;
  function toast(msg) {
    var el = $('#toast');
    if (!el) return;
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.classList.remove('show'); }, 2600);
  }

  /* ---------- Header: scrolled state, progress bar, mobile menu ---------- */
  function initHeader() {
    var header = $('#site-header');
    var ticking = false;
    function onScroll() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        if (header) header.classList.toggle('is-scrolled', window.scrollY > 40);
        ticking = false;
      });
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();

    var toggle = $('[data-menu-toggle]');
    var menu = $('#mobile-menu');
    if (!toggle || !menu) return;
    function close(focusToggle) {
      menu.hidden = true;
      toggle.setAttribute('aria-expanded', 'false');
      header.classList.remove('menu-open');
      if (focusToggle) toggle.focus();
    }
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      if (open) { close(false); return; }
      menu.hidden = false;
      toggle.setAttribute('aria-expanded', 'true');
      header.classList.add('menu-open');
      var first = $('a', menu);
      if (first) first.focus();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') close(true);
    });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { close(false); }); });
    window.matchMedia('(min-width: 821px)').addEventListener('change', function (e) { if (e.matches) close(false); });
  }

  /* ---------- Current section in the nav ---------- */
  function initNavSpy() {
    if (!('IntersectionObserver' in window)) return;
    var links = $$('.nav-link[href^="/#"]');
    if (!links.length || !$('#work')) return;
    var map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(2)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var a = map[en.target.id];
        if (!a) return;
        if (en.isIntersecting) {
          links.forEach(function (l) { l.removeAttribute('aria-current'); });
          a.setAttribute('aria-current', 'true');
        } else {
          a.removeAttribute('aria-current');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) io.observe(s); });
  }

  /* ---------- Reveal on scroll + run visuals only while visible ---------- */
  function initReveal() {
    var revealEls = $$('.reveal, .bench');
    var liveEls = $$('.visual-frame, .card-visual');
    if (!('IntersectionObserver' in window)) {
      revealEls.forEach(function (el) { el.classList.add('is-in'); });
      liveEls.forEach(function (el) { el.classList.add('is-live'); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealEls.forEach(function (el) { io.observe(el); });

    var live = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { en.target.classList.toggle('is-live', en.isIntersecting); });
    }, { threshold: 0.15 });
    liveEls.forEach(function (el) { live.observe(el); });
  }

  /* ---------- Depth: layers move against each other with the scroll and, a little, with the mouse ---------- */
  function initParallax() {
    if (reduceMotion.matches) return;
    var layers = $$('[data-parallax]').map(function (el) {
      return {
        el: el, speed: parseFloat(el.getAttribute('data-parallax')) || 0, depth: parseFloat(el.getAttribute('data-depth')) || 0,
        host: el.closest('section, header') || el.parentNode, frame: el.classList.contains('visual-frame')
      };
    });
    var drifts = $$('[data-drift]').map(function (el) { return { el: el, speed: parseFloat(el.getAttribute('data-drift')) || 0 }; });
    if (!layers.length && !drifts.length) return;
    var REACH = 18;  // how far the nearest layer follows the mouse, in pixels
    var vh = window.innerHeight, ticking = false;
    var mouse = { x: 0, y: 0, toX: 0, toY: 0 };
    function update() {
      ticking = false;
      mouse.x += (mouse.toX - mouse.x) * 0.09;
      mouse.y += (mouse.toY - mouse.y) * 0.09;
      layers.forEach(function (l) {
        var r = l.host.getBoundingClientRect();
        if (r.bottom < -200 || r.top > vh + 200) return;
        // The hero moves with the page; other layers move around the middle of the screen.
        var y = l.host.classList.contains('hero') ? -r.top * l.speed : (r.top + r.height / 2 - vh / 2) * l.speed;
        var x = -mouse.x * l.depth * REACH;
        y -= mouse.y * l.depth * REACH * 0.6;
        l.el.style.transform = 'translate3d(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px,0)' + (l.frame ? ' rotate(var(--tilt))' : '');
      });
      drifts.forEach(function (d) {
        var r = d.el.parentNode.getBoundingClientRect();
        if (r.bottom < -200 || r.top > vh + 200) return;
        d.el.style.transform = 'translate3d(' + ((r.top - vh / 2) * d.speed).toFixed(1) + 'px,0,0)';
      });
      if (Math.abs(mouse.toX - mouse.x) + Math.abs(mouse.toY - mouse.y) > 0.004) ask();
    }
    function ask() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
    window.addEventListener('scroll', ask, { passive: true });
    window.addEventListener('resize', function () { vh = window.innerHeight; ask(); });
    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      var hero = $('.hero:not(.hero-404)');
      window.addEventListener('pointermove', function (e) {
        if (hero) hero.classList.add('is-deep');
        mouse.toX = e.clientX / window.innerWidth * 2 - 1;
        mouse.toY = e.clientY / vh * 2 - 1;
        ask();
      }, { passive: true });
      doc.addEventListener('pointerleave', function () { mouse.toX = mouse.toY = 0; ask(); });
    }
    update();
  }

  /* ---------- A statement that lights up word by word as you scroll ---------- */
  function initWordReveal() {
    if (reduceMotion.matches) return;
    $$('.reveal-words').forEach(function (p) {
      var walker = document.createTreeWalker(p, NodeFilter.SHOW_TEXT);
      var texts = [];
      while (walker.nextNode()) texts.push(walker.currentNode);
      texts.forEach(function (t) {
        var frag = document.createDocumentFragment();
        t.textContent.split(/(\s+)/).forEach(function (part) {
          if (!part) return;
          if (!part.trim()) { frag.appendChild(document.createTextNode(part)); return; }
          var w = document.createElement('span');
          w.className = 'w';
          w.textContent = part;
          frag.appendChild(w);
        });
        t.parentNode.replaceChild(frag, t);
      });
      var words = $$('.w', p), ticking = false;
      function update() {
        ticking = false;
        var r = p.getBoundingClientRect(), vh = window.innerHeight;
        var progress = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.3)));
        var n = Math.round(progress * words.length);
        words.forEach(function (w, i) { w.classList.toggle('is-on', i < n); });
      }
      window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
      update();
    });
  }

  /* ---------- Live GitHub numbers (shown only when the API answers) ---------- */
  function fmt(n) { return n >= 1000 ? (n / 1000).toFixed(1).replace(/\.0$/, '') + 'K' : String(n); }
  function initGitHubStats() {
    var nodes = $$('[data-gh]');
    if (!nodes.length || !window.fetch) return;
    var byRepo = {};
    nodes.forEach(function (n) { (byRepo[n.getAttribute('data-gh')] = byRepo[n.getAttribute('data-gh')] || []).push(n); });
    var cacheKey = 'gh-stats-v1';
    var cache = {};
    try { cache = JSON.parse(sessionStorage.getItem(cacheKey) || '{}'); } catch (e) { cache = {}; }

    function paint(repo, data) {
      (byRepo[repo] || []).forEach(function (n) {
        var any = false;
        var s = $('[data-gh-stars]', n), d = $('[data-gh-downloads]', n);
        if (s && data.stars > 0) { $('.gh-num', s).textContent = fmt(data.stars); s.hidden = false; any = true; }
        if (d && data.downloads > 0) { $('.gh-num', d).textContent = fmt(data.downloads); d.hidden = false; any = true; }
        if (any) n.hidden = false;
      });
    }
    function load(repo) {
      if (cache[repo]) { paint(repo, cache[repo]); return; }
      var base = 'https://api.github.com/repos/' + repo;
      Promise.all([
        fetch(base).then(function (r) { return r.ok ? r.json() : null; }),
        fetch(base + '/releases?per_page=100').then(function (r) { return r.ok ? r.json() : []; })
      ]).then(function (res) {
        if (!res[0]) return;
        var downloads = 0;
        (res[1] || []).forEach(function (rel) { (rel.assets || []).forEach(function (a) { downloads += a.download_count || 0; }); });
        var data = { stars: res[0].stargazers_count || 0, downloads: downloads };
        cache[repo] = data;
        try { sessionStorage.setItem(cacheKey, JSON.stringify(cache)); } catch (e) { /* ignore */ }
        paint(repo, data);
      }).catch(function () { /* offline or rate limited: show nothing */ });
    }
    var run = function () { Object.keys(byRepo).forEach(load); };
    if ('requestIdleCallback' in window) requestIdleCallback(run, { timeout: 3000 }); else setTimeout(run, 1200);
  }

  /* ---------- Copy buttons ---------- */
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy') ? resolve() : reject(); } catch (e) { reject(e); }
      document.body.removeChild(ta);
    });
  }
  function initCopy() {
    $$('[data-copy]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        copyText(btn.getAttribute('data-copy')).then(function () { toast('Email address copied'); }, function () { toast('Could not copy. Select the address instead.'); });
      });
    });
    $$('.code-copy-btn').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var code = btn.closest('.code-block-wrapper');
        code = code ? $('code', code) : null;
        copyText(code ? code.textContent : '').then(function () {
          var c = $('.copy-icon', btn), k = $('.check-icon', btn);
          if (c && k) { c.style.display = 'none'; k.style.display = 'block'; }
          toast('Code copied');
          setTimeout(function () { if (c && k) { c.style.display = ''; k.style.display = 'none'; } }, 2000);
        });
      });
    });
    $$('.anchor-link').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        var hash = a.getAttribute('href');
        history.replaceState(null, '', hash);
        copyText(location.origin + location.pathname + hash).then(function () { toast('Link to this section copied'); });
      });
    });
  }

  /* ---------- Article search + tag filter ---------- */
  function initPostFilter() {
    var list = $('#post-list');
    if (!list) return;
    var input = $('#post-search');
    var buttons = $$('.tag-filter [data-tag]');
    var empty = $('#no-results');
    var count = $('#post-count');
    var items = $$('#post-list > li');
    var active = 'all';
    function apply() {
      var q = input ? input.value.trim().toLowerCase() : '';
      var shown = 0;
      items.forEach(function (li) {
        var card = $('.post-card', li);
        var tags = (card.getAttribute('data-tags') || '').split(',');
        var ok = (!q || li.textContent.toLowerCase().indexOf(q) !== -1) && (active === 'all' || tags.indexOf(active) !== -1);
        li.hidden = !ok;
        if (ok) shown++;
      });
      if (empty) empty.hidden = shown !== 0;
      if (count) count.textContent = shown + (shown === 1 ? ' article' : ' articles') + ' shown';
    }
    if (input) input.addEventListener('input', apply);
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        buttons.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
        b.setAttribute('aria-pressed', 'true');
        active = b.getAttribute('data-tag');
        apply();
      });
    });
  }

  /* ---------- Contact form ---------- */
  function initContactForm() {
    var form = $('#contact-form');
    if (!form) return;
    var status = $('#contact-form-status');
    var button = $('button[type="submit"]', form);
    function setStatus(msg, kind) { status.textContent = msg; status.className = 'form-status' + (kind ? ' is-' + kind : ''); }
    $$('input, textarea', form).forEach(function (f) {
      f.addEventListener('input', function () { if (f.checkValidity()) f.removeAttribute('aria-invalid'); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var invalid = $$('input, textarea', form).filter(function (f) {
        var bad = !f.checkValidity();
        if (bad) f.setAttribute('aria-invalid', 'true'); else f.removeAttribute('aria-invalid');
        return bad;
      });
      if (invalid.length) {
        setStatus('Please fill in your name, a valid email and a message.', 'error');
        invalid[0].focus();
        return;
      }
      button.disabled = true;
      setStatus('Sending…', '');
      fetch('https://inbox.harshalkudale.com/v1/send/5ce80281-2aab-416f-8912-bc68d9e527db', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(Object.fromEntries(new FormData(form)))
      }).then(function (res) { return res.json(); }).then(function (data) {
        if (data && data.ok) {
          form.reset();
          setStatus('Thanks! Your message was sent.', 'success');
          toast('Message sent');
        } else {
          setStatus((data && data.error && data.error.message) || 'Something went wrong. Please try again.', 'error');
        }
      }).catch(function () {
        setStatus("Couldn't send your message. Please try again, or email me directly.", 'error');
      }).then(function () { button.disabled = false; });
    });
  }

  /* ---------- GoatCounter view counts on articles ---------- */
  function initViewCounts() {
    var el = $('.view-count[data-goatcounter-path]');
    if (!el || !window.fetch) return;
    fetch('https://hkudale.goatcounter.com/counter/' + encodeURIComponent(el.getAttribute('data-goatcounter-path')) + '.json')
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) { if (d && d.count) { el.textContent = d.count + ' views'; el.hidden = false; } })
      .catch(function () { /* hide on failure */ });
  }

  function init() {
    initHeader();
    initNavSpy();
    initReveal();
    initParallax();
    initWordReveal();
    initGitHubStats();
    initCopy();
    initPostFilter();
    initContactForm();
    initViewCounts();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
