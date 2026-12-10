/* PRO SEO Cork — site behaviour (no dependencies) */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var fmt = function (n) { return Math.round(n).toLocaleString('en-IE'); };

  /* ---------- Intro (home only, once per session) ---------- */
  function ready() { root.classList.add('is-ready'); }

  function runIntro() {
    var intro = $('#intro');
    if (!intro || !root.classList.contains('intro-on')) { ready(); return; }
    var q = $('#intro-q'), rows = $$('.serp-row', intro), you = $('.serp-row.you', intro);
    var text = 'best seo company in cork', timers = [], done = false;
    var at = function (ms, fn) { timers.push(setTimeout(fn, ms)); };

    function finish() {
      if (done) return; done = true;
      timers.forEach(clearTimeout);
      try { sessionStorage.setItem('psc-intro', '1'); } catch (e) {}
      intro.classList.add('out');
      root.classList.add('intro-reveal');
      var lens = $('.intro-lens'), w = innerWidth, h = innerHeight, cx = w / 2, cy = h / 2;
      var max = Math.hypot(w, h) / 2 + 40, t0 = null, dur = 1000;
      var canClip = window.CSS && CSS.supports && CSS.supports('clip-path', 'path(evenodd, "M0 0H1V1H0Z")');
      if (lens) { lens.style.width = lens.style.height = (max * 2) + 'px'; lens.style.opacity = 1; }
      ready();
      function end() {
        root.classList.remove('intro-on', 'intro-reveal'); intro.remove(); if (lens) lens.remove();
      }
      if (!canClip) { intro.style.transition = 'opacity .5s'; intro.style.opacity = 0; if (lens) lens.remove(); setTimeout(end, 520); return; }
      function step(t) {
        if (!t0) t0 = t;
        var p = Math.min(1, (t - t0) / dur), e = p * p * p, r = Math.max(.01, e * max); // lens swells, then rushes past
        // punch a growing circular hole in the overlay; the ring itself only changes transform
        intro.style.clipPath = 'path(evenodd, "M0 0H' + w + 'V' + h + 'H0Z M' + (cx + r) + ' ' + cy + 'A' + r + ' ' + r + ' 0 1 0 ' + (cx - r) + ' ' + cy + 'A' + r + ' ' + r + ' 0 1 0 ' + (cx + r) + ' ' + cy + 'Z")';
        if (lens) lens.style.transform = 'translate(-50%, -50%) scale(' + e.toFixed(4) + ')';
        if (p < 1) requestAnimationFrame(step); else end();
      }
      setTimeout(function () { requestAnimationFrame(step); }, 120);
    }

    at(80, function () { intro.classList.add('s1'); });
    for (var i = 0; i < text.length; i++) (function (i) { at(520 + i * 42, function () { q.textContent = text.slice(0, i + 1); }); })(i);
    var typed = 520 + text.length * 42;
    at(typed + 150, function () { intro.classList.add('s2'); });
    // climb 4 -> 1
    [3, 2, 1].forEach(function (_, k) {
      at(typed + 800 + k * 330, function () {
        var cur = +you.style.getPropertyValue('--i'), target = cur - 1;
        rows.forEach(function (r) { if (r !== you && +r.style.getPropertyValue('--i') === target) { r.style.setProperty('--i', cur); $('.pos', r).textContent = cur + 1; } });
        you.style.setProperty('--i', target); $('.pos', you).textContent = target + 1;
        if (target === 0) you.classList.add('top');
      });
    });
    at(typed + 800 + 3 * 330 + 750, finish);
    $('.intro-skip', intro).addEventListener('click', finish);
    addEventListener('keydown', function (e) { if (e.key === 'Escape' || e.key === 'Enter') finish(); }, { once: true });
  }

  /* ---------- Header / scroll ---------- */
  var ticking = false;
  function onScroll() { if (ticking) return; ticking = true; requestAnimationFrame(function () { ticking = false; applyScroll(); }); }
  function applyScroll() {
    var y = scrollY;
    root.classList.toggle('scrolled', y > 30);
    var h = document.documentElement.scrollHeight - innerHeight;
    root.style.setProperty('--scroll', h > 0 ? (y / h).toFixed(4) : 0);
    litStatement();
  }

  function nav() {
    var b = $('.burger'); if (!b) return;
    function set(open) { root.classList.toggle('nav-open', open); b.setAttribute('aria-expanded', open); b.setAttribute('aria-label', open ? 'Close menu' : 'Menu'); }
    b.addEventListener('click', function () { set(!root.classList.contains('nav-open')); });
    $$('.mnav a').forEach(function (a) { a.addEventListener('click', function () { set(false); }); });
    addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
    addEventListener('resize', function () { if (innerWidth > 940) set(false); });
    addEventListener('pageshow', function () { set(false); });
  }

  /* ---------- Reveal on scroll ---------- */
  function reveal() {
    var els = $$('[data-reveal]');
    if (!('IntersectionObserver' in window) || reduce) { els.forEach(function (e) { e.classList.add('in'); }); $$('.steps').forEach(function (s) { s.style.setProperty('--prog', '100%'); }); return; }
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add('in'); io.unobserve(en.target);
        if (en.target.classList.contains('steps')) en.target.style.setProperty('--prog', '100%');
        $$('[data-count]', en.target).concat(en.target.hasAttribute('data-count') ? [en.target] : []).forEach(countUp);
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: .12 });
    els.forEach(function (e) { io.observe(e); });
  }

  function countUp(el) {
    var to = +el.getAttribute('data-count'), t0 = null, dur = 1600;
    if (reduce) { el.textContent = to; return; }
    (function step(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur);
      el.textContent = Math.round(to * (1 - Math.pow(1 - p, 4)));
      if (p < 1) requestAnimationFrame(step);
    })(performance.now());
  }

  /* ---------- Statement: words light up with scroll ---------- */
  var stmt, words, litN = -1;
  function initStatement() {
    stmt = $('.statement'); if (!stmt) return;
    stmt.innerHTML = stmt.textContent.trim().split(/\s+/).map(function (w) { return '<span class="w">' + w + '</span>'; }).join(' ');
    words = $$('.w', stmt);
  }
  function litStatement() {
    if (!stmt) return;
    var r = stmt.getBoundingClientRect();
    var p = (innerHeight * .85 - r.top) / (r.height + innerHeight * .35);
    var n = Math.round(Math.max(0, Math.min(1, p)) * words.length);
    if (n === litN) return; litN = n;
    words.forEach(function (w, i) { w.classList.toggle('lit', i < n); });
  }

  /* ---------- Pointer effects ---------- */
  function pointer() {
    if (reduce || !matchMedia('(hover: hover)').matches) return;
    var hero = $('.hero') || $('.page-hero'), serp = $('.hero .serp');
    if (hero) hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect();
      hero.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      hero.style.setProperty('--my', (e.clientY - r.top) + 'px');
      if (serp) {
        serp.style.setProperty('--ry', (-7 + ((e.clientX - r.left) / r.width - .5) * 8).toFixed(2));
        serp.style.setProperty('--rx', (3 - ((e.clientY - r.top) / r.height - .5) * 6).toFixed(2));
      }
    });
    $$('.svc').forEach(function (c) {
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect();
        c.style.setProperty('--px', (e.clientX - r.left) + 'px');
        c.style.setProperty('--py', (e.clientY - r.top) + 'px');
      });
    });
  }

  /* ---------- Hero SERP loop ---------- */
  function heroSerp() {
    var box = $('.hero .serp'); if (!box) return;
    var q = $('.q', box), rows = $$('.serp-row', box), you = $('.serp-row.you', box), meta = $('.serp-meta b', box);
    var queries = ['plumber cork', 'solicitors in cork city', 'best cafe near me', 'cork wedding venues', 'emergency electrician cork'];
    var qi = 0;
    function setPos(row, i) { row.style.setProperty('--i', i); $('.pos', row).textContent = i + 1; }
    function reset() {
      you.classList.remove('top');
      var others = rows.filter(function (r) { return r !== you; });
      others.forEach(function (r, i) { setPos(r, i); });
      setPos(you, rows.length - 1);
    }
    function climb(cb) {
      var cur = +you.style.getPropertyValue('--i');
      if (cur === 0) { you.classList.add('top'); return cb(); }
      rows.forEach(function (r) { if (r !== you && +r.style.getPropertyValue('--i') === cur - 1) setPos(r, cur); });
      setPos(you, cur - 1);
      setTimeout(function () { climb(cb); }, 700);
    }
    function type(text, cb) {
      var i = 0; q.textContent = '';
      (function tick() { q.textContent = text.slice(0, ++i); if (i < text.length) setTimeout(tick, 55); else cb(); })();
    }
    function cycle() {
      reset();
      type(queries[qi++ % queries.length], function () {
        if (meta) meta.textContent = 'About ' + fmt(40000 + Math.random() * 900000) + ' results';
        setTimeout(function () { climb(function () { setTimeout(cycle, 2600); }); }, 600);
      });
    }
    if (reduce) { q.textContent = queries[0]; setPos(you, 0); you.classList.add('top'); rows.filter(function (r) { return r !== you; }).forEach(function (r, i) { setPos(r, i + 1); }); return; }
    setTimeout(cycle, root.classList.contains('intro-on') ? 4200 : 700);
  }

  /* ---------- Range fill helper ---------- */
  function fill(r) { r.style.setProperty('--fill', ((r.value - r.min) / (r.max - r.min) * 100) + '%'); }

  /* ---------- Page-one estimator ---------- */
  // Typical organic click-through rate by Google position (industry averages; real figures vary by query).
  var CTR = [0.28, 0.155, 0.11, 0.08, 0.065, 0.05, 0.04, 0.032, 0.027, 0.024];
  function ctrAt(pos) { return pos <= 10 ? CTR[pos - 1] : pos <= 20 ? 0.01 : 0.003; }
  function estimator() {
    var el = $('#estimator'); if (!el) return;
    var s = $('#est-searches', el), p = $('#est-pos', el), bars = $$('.ctr-chart i', el);
    function upd() {
      fill(s); fill(p);
      var searches = Math.round(Math.pow(10, +s.value) / 10) * 10, pos = +p.value;
      var now = searches * ctrAt(pos), top = searches * CTR[0];
      $('#est-searches-out', el).textContent = fmt(searches);
      $('#est-pos-out', el).textContent = pos > 20 ? 'Page 3+' : pos > 10 ? '#' + pos + ' (page 2)' : '#' + pos;
      $('#est-gain', el).textContent = '+' + fmt(Math.max(0, top - now));
      $('#est-now', el).textContent = fmt(now);
      $('#est-top', el).textContent = fmt(top);
      $('#est-x', el).textContent = now > 0 && pos > 1 ? (top / now).toFixed(1) + '×' : '—';
      bars.forEach(function (b, i) { b.classList.toggle('me', i + 1 === pos); });
    }
    [s, p].forEach(function (r) { r.addEventListener('input', upd); });
    upd();
  }

  /* ---------- PPC calculator ---------- */
  function ppc() {
    var el = $('#ppc-calc'); if (!el) return;
    var ids = ['budget', 'cpc', 'cr', 'sale'], inp = {};
    ids.forEach(function (k) { inp[k] = $('#ppc-' + k, el); inp[k].addEventListener('input', upd); });
    function upd() {
      ids.forEach(function (k) { fill(inp[k]); });
      var budget = +inp.budget.value, cpc = +inp.cpc.value, cr = +inp.cr.value, sale = +inp.sale.value;
      var clicks = budget / cpc, conv = clicks * cr / 100, rev = conv * sale;
      $('#ppc-budget-out', el).textContent = '€' + fmt(budget);
      $('#ppc-cpc-out', el).textContent = '€' + cpc.toFixed(2);
      $('#ppc-cr-out', el).textContent = cr.toFixed(1) + '%';
      $('#ppc-sale-out', el).textContent = '€' + fmt(sale);
      $('#ppc-rev', el).textContent = '€' + fmt(rev);
      $('#ppc-clicks', el).textContent = fmt(clicks);
      $('#ppc-conv', el).textContent = fmt(conv);
      $('#ppc-cpa', el).textContent = conv >= 1 ? '€' + fmt(budget / conv) : '—';
      $('#ppc-roas', el).textContent = (rev / budget).toFixed(1) + '×';
    }
    upd();
  }

  /* ---------- Before / after ---------- */
  function beforeAfter() {
    $$('.ba').forEach(function (ba) {
      var r = $('input', ba);
      var set = function () { ba.style.setProperty('--p', r.value + '%'); };
      r.addEventListener('input', set); set();
      if (reduce) return;
      // gentle nudge the first time it scrolls into view
      var io = new IntersectionObserver(function (en) {
        if (!en[0].isIntersecting) return; io.disconnect();
        var t0 = performance.now();
        (function step(t) {
          var p = (t - t0) / 1800; if (p > 1 || ba.dataset.touched) return;
          r.value = 50 + Math.sin(p * Math.PI * 2) * 28; set(); requestAnimationFrame(step);
        })(t0);
      }, { threshold: .6 });
      io.observe(ba);
      r.addEventListener('pointerdown', function () { ba.dataset.touched = 1; });
    });
  }

  /* ---------- Contact form: opens the visitor's email app with the enquiry filled in ---------- */
  function form() {
    var f = $('#enquiry'); if (!f) return;
    try { var dq = new URLSearchParams(location.search).get('domain'); if (dq) { f.elements.domain.value = dq.slice(0, 120); f.elements.message.value = 'Please send me a free SEO analysis of ' + dq.slice(0, 120) + '.'; f.elements.name.focus({ preventScroll: true }); } } catch (e) {}
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!f.reportValidity()) return;
      var d = new FormData(f), lines = [];
      ['Name', 'Email', 'Phone', 'Domain', 'Message'].forEach(function (k) { var v = (d.get(k.toLowerCase()) || '').trim(); if (v) lines.push(k + ': ' + v); });
      location.href = 'mailto:' + f.dataset.to + '?subject=' + encodeURIComponent('Free consultation request — ' + d.get('name')) + '&body=' + encodeURIComponent(lines.join('\n'));
      $('.form-msg', f).textContent = 'Your email app should now be open with your enquiry ready to send.';
    });
  }

  function replay() {
    var b = $('#replay-intro'); if (!b) return;
    b.addEventListener('click', function () {
      try { sessionStorage.removeItem('psc-intro'); } catch (e) {}
      location.href = b.dataset.home + '?intro=1';
    });
  }

  function preview() {
    $$('.preview').forEach(function (pv) {
      var sc = $('.pv-screen', pv);
      var size = function () { pv.style.setProperty('--pv-h', sc.clientHeight + 'px'); };
      size(); addEventListener('resize', size);
      if (reduce || matchMedia('(hover: hover)').matches || !('IntersectionObserver' in window)) return;
      new IntersectionObserver(function (en) { pv.classList.toggle('pan', en[0].isIntersecting); }, { threshold: .6 }).observe(pv);
    });
  }

  function init() {
    preview();
    runIntro(); nav(); initStatement(); reveal(); pointer(); heroSerp(); estimator(); ppc(); beforeAfter(); form(); replay();
    $$('input[type=range]').forEach(fill);
    addEventListener('scroll', onScroll, { passive: true }); applyScroll();
    var y = $('#year'); if (y) y.textContent = new Date().getFullYear();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
