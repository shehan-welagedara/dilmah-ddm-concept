// Dilmah rebrand concept – interactions (vanilla JS, no tracking, nothing stored but the theme)
(() => {
  const d = document, root = d.documentElement;
  const store = { get(k){ try { return localStorage.getItem(k); } catch(e){ return null; } }, set(k,v){ try { localStorage.setItem(k,v); } catch(e){} } };
  const saved = store.get('dilmah-theme');
  if (saved) root.dataset.theme = saved;

  d.addEventListener('DOMContentLoaded', () => {
    // theme toggle
    const tg = d.querySelector('[data-theme-toggle]');
    const paint = () => tg && (tg.textContent = root.dataset.theme === 'dark' ? '☀' : '☾');
    paint();
    tg && tg.addEventListener('click', () => { root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark'; store.set('dilmah-theme', root.dataset.theme); paint(); });

    // mobile nav
    const nav = d.querySelector('.nav'), burger = d.querySelector('.burger');
    burger && burger.addEventListener('click', () => { nav.classList.toggle('open'); burger.setAttribute('aria-expanded', nav.classList.contains('open')); });

    // scroll progress
    const bar = d.querySelector('.progress');
    const dock = d.querySelector('.dock');
    const onScroll = () => { dock && dock.classList.toggle('show', scrollY > innerHeight * .8); const h = d.documentElement.scrollHeight - innerHeight; bar && (bar.style.transform = `scaleX(${h > 0 ? scrollY / h : 0})`); };
    addEventListener('scroll', onScroll, { passive: true }); onScroll();

    // split hero headline into words for a staggered reveal
    d.querySelectorAll('[data-split]').forEach(h => {
      const walk = n => [...n.childNodes].forEach(c => {
        if (c.nodeType === 3) {
          const frag = d.createDocumentFragment();
          c.textContent.split(/(\s+)/).forEach(t => { if (/^\s+$/.test(t) || !t) frag.append(t); else { const s = d.createElement('span'); s.className = 'w'; s.textContent = t; frag.append(s); } });
          c.replaceWith(frag);
        } else if (c.nodeType === 1) walk(c);
      });
      walk(h);
      h.querySelectorAll('.w').forEach((w, i) => w.style.animationDelay = (0.15 + i * 0.07) + 's');
    });

    // reveal on scroll
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
    d.querySelectorAll('.rv').forEach(el => io.observe(el));

    // spotlight + tilt on tiles
    d.querySelectorAll('.tile').forEach(t => {
      t.addEventListener('pointermove', e => {
        const r = t.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
        t.style.setProperty('--x', x + 'px'); t.style.setProperty('--y', y + 'px');
        if (matchMedia('(hover:hover)').matches && !matchMedia('(prefers-reduced-motion: reduce)').matches)
          t.style.transform = `perspective(900px) rotateX(${(y / r.height - .5) * -4}deg) rotateY(${(x / r.width - .5) * 4}deg)`;
      });
      t.addEventListener('pointerleave', () => t.style.transform = '');
    });

    // counters
    const cio = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return; cio.unobserve(e.target);
      const el = e.target, end = +el.dataset.count, dur = 1400, t0 = performance.now();
      const tick = now => { const p = Math.min(1, (now - t0) / dur); const v = Math.round(end * (1 - Math.pow(1 - p, 3))); el.textContent = (end >= 10000 ? v.toLocaleString() : v) + (el.dataset.suffix || ''); if (p < 1) requestAnimationFrame(tick); };
      requestAnimationFrame(tick);
    }), { threshold: .6 });
    d.querySelectorAll('[data-count]').forEach(el => cio.observe(el));

    // tea finder quiz
    const f = d.querySelector('[data-finder]');
    if (f) {
      const qs = [...f.querySelectorAll('.q')], dots = [...f.querySelectorAll('.steps-dots i')], score = { everyday: 0, exceptional: 0, green: 0 };
      let i = 0;
      const show = n => { qs.forEach((q, k) => q.classList.toggle('on', k === n)); dots.forEach((dt, k) => dt.classList.toggle('on', k <= n)); };
      f.querySelectorAll('.opt').forEach(o => o.addEventListener('click', () => {
        o.dataset.score.split(',').forEach(s => score[s]++);
        i++;
        if (i < qs.length) show(i);
        else {
          qs.forEach(q => q.classList.remove('on'));
          const best = Object.entries(score).sort((a, b) => b[1] - a[1])[0][0];
          f.querySelector(`.result[data-r=${best}]`).classList.add('on');
          dots.forEach(dt => dt.classList.add('on'));
        }
      }));
      f.querySelectorAll('[data-restart]').forEach(b => b.addEventListener('click', () => { i = 0; Object.keys(score).forEach(k => score[k] = 0); f.querySelectorAll('.result').forEach(r => r.classList.remove('on')); show(0); }));
      show(0);
    }

    // brew timer
    const bt = d.querySelector('[data-brew]');
    if (bt) {
      const fg = bt.querySelector('.fg'), out = bt.querySelector('.time b'), msg = bt.querySelector('.time span'), go = bt.querySelector('[data-go]');
      const temp = bt.querySelector('[data-temp]'), mins = bt.querySelector('[data-mins]');
      const C = 2 * Math.PI * 120; fg.style.strokeDasharray = C; fg.style.strokeDashoffset = 0;
      let total = 240, left = 240, timer = null;
      const fmt = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
      const draw = () => { out.textContent = fmt(left); fg.style.strokeDashoffset = C * (1 - left / total); };
      bt.querySelectorAll('.seg button').forEach(b => b.addEventListener('click', () => {
        bt.querySelectorAll('.seg button').forEach(x => x.setAttribute('aria-pressed', x === b));
        clearInterval(timer); timer = null; go.textContent = 'Start brewing';
        total = left = +b.dataset.secs; temp.textContent = b.dataset.temp; mins.textContent = b.dataset.label; msg.textContent = 'ready when you are'; draw();
      }));
      go.addEventListener('click', () => {
        if (timer) { clearInterval(timer); timer = null; go.textContent = 'Resume'; return; }
        if (left <= 0) left = total;
        go.textContent = 'Pause'; msg.textContent = 'brewing…';
        timer = setInterval(() => { left--; draw(); if (left <= 0) { clearInterval(timer); timer = null; go.textContent = 'Brew again'; msg.textContent = 'your cup is ready ✦'; } }, 1000);
      });
      draw();
    }

    // flavour picker
    d.querySelectorAll('[data-flavours]').forEach(g => {
      const note = g.parentElement.querySelector('.flav-note');
      g.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
        g.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
        note.innerHTML = `<b style="font-family:Fraunces;font-size:1.2rem">${b.querySelector('b').textContent}</b> – ${b.dataset.note}`;
      }));
    });

    // demo form
    d.querySelectorAll('form[data-demo]').forEach(fm => fm.addEventListener('submit', e => { e.preventDefault(); fm.querySelector('.note').textContent = 'Demo only: this concept form does not send or store anything.'; }));
  });
})();
