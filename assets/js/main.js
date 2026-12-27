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
      window.addEventListener('pointermove', function (e) {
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
      // messages land in my PostSink inbox
      fetch('https://in.postsink.com/v1/in/b578bc1b-f423-40e0-8824-dbfc014a9944', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(Object.fromEntries(new FormData(form)))
      }).then(function (res) {
        // any 2xx counts as sent; read a JSON error message when there is one
        return res.json().catch(function () { return {}; }).then(function (data) { data.ok = res.ok && data.ok !== false; return data; });
      }).then(function (data) {
        if (data.ok) {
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

  /* ---------- The live call graph behind the name ----------
     Each featured project is a coloured hub, its functions are the small dots around it, and calls link them, a few
     of them across projects. Requests start at a hub, run a short call chain and write a line to the log under the
     name. Plain 2D canvas with a small 3D projection: it turns slowly and leans toward the mouse. Stops when off
     screen or in a background tab; under reduced motion it is drawn once and holds still. */
  var LOG = {
    bifurc: ['GET api.localhost/users 200', 'captured https://app.localhost', 'mock POST /payments 201', 'rewrite staging → localhost'],
    storelit: ['mockup pixel-9 1080×2400', 'store image 3 of 8', 'film frame 120/240', 'screenshot → mockup'],
    postsink: ['POST /in/contact 202', 'relay → discord ok', 'webhook stripe.charge 202', 'relay → ntfy ok'],
    nervedeck: ['key 3 → obs scene "Code"', 'phone deck connected', 'dial 1 → volume 42%', 'overlay opened'],
    graphwine: ['trace POST /orders 14 calls', 'who calls chargeCard? 3', 'entry GET /users mapped', 'impact of retry() 9 fns']
  };
  function initSystem() {
    var box = $('.hero-system'), canvas = $('.hero-graph'), log = $('.hero-log');
    if (!box || !canvas || !canvas.getContext) return;
    var ctx = canvas.getContext('2d');
    var hubsEl = $$('.hero-hubs li');
    if (!hubsEl.length) return;
    var ink = getComputedStyle(box).color;   // the hero's own text colour, so the graph follows a dark or light first screen
    var mono = getComputedStyle(document.body).getPropertyValue('--mono');
    var inkRGB = (ink.match(/\d+/g) || [20, 20, 20]).slice(0, 3).join(',');

    // seeded random, so the graph has the same shape on every visit
    var seed = 7;
    function rnd() { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }

    var nodes = [], edges = [], out = [];
    function add(n) { n.i = nodes.length; nodes.push(n); out.push([]); return n; }
    function link(a, b, cross) { edges.push([a.i, b.i, cross]); out[a.i].push(b.i); }
    var hubs = hubsEl.map(function (li, k) {
      var a = k / hubsEl.length * Math.PI * 2 + 0.4;
      return add({
        x: Math.cos(a) * 0.9, y: [-0.5, 0.42, -0.08, 0.58, -0.36, 0.2, -0.6][k % 7], z: Math.sin(a) * 0.9,
        hub: true, name: li.getAttribute('data-name'), color: getComputedStyle(li).getPropertyValue('--cord').trim() || ink, pulse: 0
      });
    });
    hubs.forEach(function (h) {
      var prev = h, fns = [];
      for (var j = 0; j < 8; j++) {
        // functions sit on a small shell around their hub, a little flattened
        var u = rnd() * Math.PI * 2, v = Math.acos(rnd() * 2 - 1), r = 0.17 + rnd() * 0.19;
        var f = add({ x: h.x + Math.sin(v) * Math.cos(u) * r, y: h.y + Math.cos(v) * r * 0.75, z: h.z + Math.sin(v) * Math.sin(u) * r, owner: h });
        // a call chain from the entry point, with a few branches
        link(rnd() < 0.62 ? prev : (fns.length ? fns[Math.floor(rnd() * fns.length)] : h), f);
        fns.push(f); prev = f;
      }
      h.fns = fns;
    });
    // a few calls between projects
    hubs.forEach(function (h, k) {
      link(h.fns[3 + Math.floor(rnd() * 5)], hubs[(k + 1) % hubs.length], true);
      if (k % 2 === 0) link(h.fns[Math.floor(rnd() * 8)], hubs[(k + 2) % hubs.length].fns[Math.floor(rnd() * 8)], true);
    });

    var W = 0, H = 0, dpr = 1, cx = 0, cy = 0, scale = 0;
    function size() {
      var r = box.getBoundingClientRect();
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = r.width; H = r.height;
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      var tall = window.matchMedia('(max-aspect-ratio: 1/1)').matches;
      cx = W * (tall ? 0.5 : 0.63); cy = H * (tall ? 0.5 : 0.43);
      scale = Math.min(W * (tall ? 0.3 : 0.28), H * (tall ? 0.36 : 0.4));
    }

    var yaw = 0.3, pitch = -0.42, mx = 0, my = 0, tmx = 0, tmy = 0;
    var P = nodes.map(function () { return { x: 0, y: 0, s: 1, z: 0, a: 1 }; });
    function project() {
      var Y = yaw + mx * 0.55, X = pitch + my * 0.3;
      var cyw = Math.cos(Y), syw = Math.sin(Y), cp = Math.cos(X), sp = Math.sin(X);
      nodes.forEach(function (n, i) {
        var x = n.x * cyw - n.z * syw, z = n.x * syw + n.z * cyw;
        var y = n.y * cp - z * sp; z = n.y * sp + z * cp;
        var s = 5 / (5 + z);
        var p = P[i];
        p.x = cx + x * scale * s; p.y = cy + y * scale * s; p.s = s; p.z = z;
        p.a = 0.28 + 0.72 * Math.max(0, Math.min(1, (1.5 - z) / 3));   // farther is fainter
      });
    }

    var packets = [];
    function spawn() {
      var h = hubs[Math.floor(Math.random() * hubs.length)], path = [h.i], at = h.i;
      for (var k = 0; k < 4 && out[at].length; k++) { at = out[at][Math.floor(Math.random() * out[at].length)]; path.push(at); }
      if (path.length > 1) packets.push({ hub: h, path: path, leg: 0, t: 0, speed: 1.4 + Math.random() * 0.8 });
    }
    function clock() {
      var d = new Date();
      return [d.getHours(), d.getMinutes(), d.getSeconds()].map(function (v) { return (v < 10 ? '0' : '') + v; }).join(':');
    }
    var used = {};
    function write(h) {
      if (!log) return;
      var lines = LOG[h.name] || ['request ok'];
      used[h.name] = ((used[h.name] || 0) + 1) % lines.length;
      var li = document.createElement('li');
      li.className = hubsEl[hubs.indexOf(h)].className;
      var t = document.createElement('time'); t.textContent = clock();
      var b = document.createElement('b'); b.textContent = h.name;
      li.appendChild(t); li.appendChild(b); li.appendChild(document.createTextNode(' ' + lines[used[h.name]]));
      log.appendChild(li);
      while (log.children.length > 4) log.removeChild(log.firstChild);
    }

    function draw() {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W, H);
      project();
      ctx.lineWidth = 1.2;
      edges.forEach(function (e) {
        var a = P[e[0]], b = P[e[1]], cross = e[2], from = nodes[e[0]];
        // calls inside a project take its colour; calls between projects are dashed ink
        ctx.globalAlpha = (a.a + b.a) / 2 * (cross ? 0.3 : 0.5);
        ctx.strokeStyle = cross ? 'rgb(' + inkRGB + ')' : (from.hub ? from : from.owner).color;
        ctx.setLineDash(cross ? [3, 5] : []);
        ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
      });
      ctx.setLineDash([]); ctx.globalAlpha = 1;
      // far to near, so near dots cover far ones
      var order = nodes.map(function (n, i) { return i; }).sort(function (i, j) { return P[j].z - P[i].z; });
      order.forEach(function (i) {
        var n = nodes[i], p = P[i];
        ctx.globalAlpha = p.a;
        if (n.hub) {
          if (n.pulse > 0) {
            ctx.strokeStyle = n.color; ctx.lineWidth = 1.5; ctx.globalAlpha = p.a * n.pulse;
            ctx.beginPath(); ctx.arc(p.x, p.y, (7 + (1 - n.pulse) * 16) * p.s, 0, Math.PI * 2); ctx.stroke();
            ctx.globalAlpha = p.a;
          }
          ctx.fillStyle = n.color;
          ctx.globalAlpha = p.a * 0.14;
          ctx.beginPath(); ctx.arc(p.x, p.y, 15 * p.s, 0, Math.PI * 2); ctx.fill();
          ctx.globalAlpha = p.a;
          ctx.beginPath(); ctx.arc(p.x, p.y, 7.5 * p.s, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = 'rgba(' + inkRGB + ',1)';
          ctx.font = '600 ' + Math.round(13.5 * p.s) + 'px ' + mono;
          // labels point away from the middle, so they stay inside the picture
          var right = p.x < cx;
          ctx.textAlign = right ? 'left' : 'right';
          ctx.fillText(n.name, p.x + (right ? 19 : -19) * p.s, p.y + 4 * p.s);
        } else {
          ctx.fillStyle = 'rgba(' + inkRGB + ',1)';
          ctx.beginPath(); ctx.arc(p.x, p.y, 2.8 * p.s, 0, Math.PI * 2); ctx.fill();
        }
      });
      ctx.globalAlpha = 1;
      packets.forEach(function (k) {
        var a = P[k.path[k.leg]], b = P[k.path[k.leg + 1]];
        var t = k.t, t0 = Math.max(0, t - 0.35);
        ctx.strokeStyle = k.hub.color; ctx.lineWidth = 2.2 * b.s; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(a.x + (b.x - a.x) * t0, a.y + (b.y - a.y) * t0); ctx.lineTo(a.x + (b.x - a.x) * t, a.y + (b.y - a.y) * t); ctx.stroke();
        ctx.fillStyle = k.hub.color;
        ctx.beginPath(); ctx.arc(a.x + (b.x - a.x) * t, a.y + (b.y - a.y) * t, 3.2 * b.s, 0, Math.PI * 2); ctx.fill();
      });
    }

    function step(dt) {
      yaw += dt * 0.07;
      mx += (tmx - mx) * Math.min(1, dt * 3); my += (tmy - my) * Math.min(1, dt * 3);
      hubs.forEach(function (h) { h.pulse = Math.max(0, h.pulse - dt * 1.4); });
      packets = packets.filter(function (k) {
        k.t += dt * k.speed;
        if (k.t < 1) return true;
        k.t = 0; k.leg++;
        if (k.leg === 1) { k.hub.pulse = 1; write(k.hub); }
        return k.leg < k.path.length - 1;
      });
      spawnIn -= dt;
      if (spawnIn <= 0 && packets.length < 6) { spawn(); spawnIn = 0.9 + Math.random() * 1.1; }
    }

    size();
    window.addEventListener('resize', function () { size(); if (!running) draw(); });
    if (reduceMotion.matches) {
      draw();
      hubs.slice(0, 3).forEach(write);
      box.classList.add('is-on');
      return;
    }
    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      window.addEventListener('pointermove', function (e) {
        tmx = e.clientX / window.innerWidth * 2 - 1;
        tmy = e.clientY / window.innerHeight * 2 - 1;
      }, { passive: true });
    }
    var running = false, visible = true, last = 0, spawnIn = 0.4;
    function frame(now) {
      if (!running) return;
      var dt = Math.min(0.05, (now - (last || now)) / 1000); last = now;
      step(dt); draw();
      requestAnimationFrame(frame);
    }
    function sync() {
      var go = visible && !document.hidden;
      if (go && !running) { running = true; last = 0; requestAnimationFrame(frame); }
      if (!go) running = false;
    }
    new IntersectionObserver(function (en) { visible = en[0].isIntersecting; sync(); }).observe(box);
    document.addEventListener('visibilitychange', sync);
    draw();
    requestAnimationFrame(function () { box.classList.add('is-on'); });
    sync();
  }

  function init() {
    initHeader();
    initNavSpy();
    initReveal();
    initParallax();
    initSystem();
    initWordReveal();
    initGitHubStats();
    initCopy();
    initPostFilter();
    initContactForm();
    initViewCounts();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
