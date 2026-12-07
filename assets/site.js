// Dilmah rebrand concept v3 – small, purposeful interactions. Nothing is tracked or stored.
document.addEventListener('DOMContentLoaded', () => {
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  // Desktop hero: moment picker drives the pack stage and the copy panel
  $$('[data-picker]').forEach(p => {
    const set = k => {
      p.dataset.active = k;
      $$('[role=tab]', p).forEach(b => b.setAttribute('aria-selected', b.dataset.pick === k));
      $$('[data-panel]', p).forEach(d => d.hidden = d.dataset.panel !== k);
      const slots = $$('.slot', p), ai = slots.findIndex(s => s.dataset.pick === k);
      slots.forEach((s, i) => { const pos = ((i - ai + slots.length + 1) % slots.length) - 1; s.dataset.pos = pos; s.classList.toggle('on', pos === 0); });
    };
    $$('[role=tab]', p).forEach(b => b.addEventListener('click', () => set(b.dataset.pick)));
    // clicking a side pack brings it forward; clicking the front pack opens its page
    $$('.slot', p).forEach(s => s.addEventListener('click', e => { if (!s.classList.contains('on')) { e.preventDefault(); set(s.dataset.pick); } }));
    // arrow keys move between tabs
    p.querySelector('[role=tablist]').addEventListener('keydown', e => {
      const tabs = $$('[role=tab]', p), i = tabs.findIndex(t => t.getAttribute('aria-selected') === 'true');
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
        const n = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
        n.focus(); set(n.dataset.pick);
      }
    });
    set(p.dataset.active);
  });

  // Mobile hero: tabs scroll the card track; swiping updates the tabs
  $$('[data-carousel]').forEach(c => {
    const track = c.querySelector('.mtrack'), tabs = $$('[data-go]', c), cards = $$('[data-card]', c);
    const mark = k => tabs.forEach(t => t.setAttribute('aria-pressed', t.dataset.go === k));
    tabs.forEach(t => t.addEventListener('click', () => {
      const card = c.querySelector(`[data-card="${t.dataset.go}"]`);
      track.scrollTo({ left: card.offsetLeft - 20, behavior: 'smooth' }); mark(t.dataset.go);
    }));
    let raf;
    track.addEventListener('scroll', () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        let best = cards[0], d = Infinity;
        cards.forEach(cd => { const x = Math.abs(cd.offsetLeft - 20 - track.scrollLeft); if (x < d) { d = x; best = cd; } });
        mark(best.dataset.card);
      });
    }, { passive: true });
  });

  // Flavour chips: show the note for the chosen flavour
  $$('[data-flavours]').forEach(g => {
    const out = g.nextElementSibling;
    $$('button', g).forEach(b => b.addEventListener('click', () => {
      $$('button', g).forEach(x => x.setAttribute('aria-pressed', x === b));
      if (out) out.textContent = b.dataset.note;
    }));
  });

  // Brew timer (brewing guide)
  $$('[data-brew]').forEach(w => {
    const fg = w.querySelector('.fg'), time = w.querySelector('[data-time]'), temp = w.querySelector('[data-temp]'), go = w.querySelector('[data-start]');
    const C = 754; let secs = 240, left = 240, timer = null;
    const fmt = s => Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
    const draw = () => { time.textContent = left === 0 ? 'Ready' : fmt(left); fg.style.strokeDashoffset = C * (1 - left / secs); };
    const stop = () => { clearInterval(timer); timer = null; go.textContent = 'Start timer'; };
    $$('[data-secs]', w).forEach(b => b.addEventListener('click', () => {
      $$('[data-secs]', w).forEach(x => x.setAttribute('aria-pressed', x === b));
      stop(); secs = left = +b.dataset.secs; temp.textContent = b.dataset.temp; draw();
    }));
    go.addEventListener('click', () => {
      if (timer) { stop(); return; }
      if (left === 0) left = secs;
      go.textContent = 'Pause';
      timer = setInterval(() => { left = Math.max(0, left - 1); draw(); if (!left) stop(); }, 1000);
    });
    draw();
  });

  // Demo form
  $$('[data-demo]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    f.querySelector('.note').textContent = 'Thanks! This is a demo, so nothing was sent or stored.';
  }));
});
