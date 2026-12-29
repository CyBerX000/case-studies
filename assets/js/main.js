/* Case Studies — shared behaviour (no libraries) */
(() => {
  document.documentElement.classList.remove('no-js');
  // smooth in-page scrolling, enabled only after load so arriving on a #section jumps straight there
  window.addEventListener('load', () => { document.documentElement.style.scrollBehavior = 'smooth'; });

  /* 1. Reveal elements as they scroll into view */
  const items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach((el) => io.observe(el));
  } else {
    items.forEach((el) => el.classList.add('is-in'));
  }

  /* 2. Dashed journey path that links the screens in [data-journey]
        Re-drawn on resize so it fits every screen size. */
  const journeys = document.querySelectorAll('[data-journey]');
  const NS = 'http://www.w3.org/2000/svg';
  const drawJourney = (box) => {
    let svg = box.querySelector(':scope > svg.journey');
    if (!svg) {
      svg = document.createElementNS(NS, 'svg');
      svg.classList.add('journey');
      svg.setAttribute('aria-hidden', 'true');
      svg.appendChild(document.createElementNS(NS, 'path'));
      box.prepend(svg);
    }
    const r = box.getBoundingClientRect();
    svg.setAttribute('viewBox', `0 0 ${r.width} ${r.height}`);
    svg.setAttribute('width', r.width);
    svg.setAttribute('height', r.height);
    const pts = [...box.querySelectorAll('[data-journey-point]')].map((el) => {
      const b = el.getBoundingClientRect();
      return [b.left - r.left + b.width / 2, b.top - r.top + b.height / 2];
    });
    if (pts.length < 2) return;
    let d = `M ${pts[0][0]} ${Math.max(0, pts[0][1] - 260)} L ${pts[0][0]} ${pts[0][1]}`;
    for (let i = 1; i < pts.length; i++) {
      const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], my = (y0 + y1) / 2;
      d += ` C ${x0} ${my}, ${x1} ${my}, ${x1} ${y1}`;
    }
    svg.firstChild.setAttribute('d', d);
  };
  const redraw = () => journeys.forEach(drawJourney);
  if (journeys.length) {
    redraw();
    window.addEventListener('load', redraw);
    let t; window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(redraw, 120); });
    if ('ResizeObserver' in window) journeys.forEach((j) => new ResizeObserver(redraw).observe(j));
  }

  /* 3. Load an embedded prototype only when asked (keeps the page fast) */
  document.querySelectorAll('[data-embed]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const holder = document.getElementById(btn.dataset.embed);
      if (!holder) return;
      const f = document.createElement('iframe');
      f.src = holder.dataset.src;
      f.title = holder.dataset.title || 'Interactive prototype';
      f.allowFullscreen = true;
            holder.innerHTML = '';
      holder.appendChild(f);
      holder.classList.add('is-loaded');
      holder.scrollIntoView({ behavior: 'smooth', block: 'center' });
      btn.textContent = btn.dataset.loaded || 'Prototype loaded ✓';
      btn.disabled = true;
    });
  });

  /* 4. Language toggle: slide the thumb, keep the reader's place, then switch */
  const supportsVT = 'CSSViewTransitionRule' in window;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.lang-toggle a:not(.is-active)').forEach((link) => {
    link.addEventListener('click', (ev) => {
      if (ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
      ev.preventDefault();
      // remember which section is on screen (ids are the same in both languages)
      const heads = [...document.querySelectorAll('main h2[id]')];
      let current = '';
      heads.forEach((h) => { if (h.getBoundingClientRect().top < innerHeight * 0.45) current = h.id; });
      const url = new URL(link.getAttribute('href'), location.href);
      if (current && window.scrollY > 200) url.hash = current;
      const toggle = link.closest('.lang-toggle');
      toggle.dataset.pos = toggle.dataset.pos === '1' ? '0' : '1';
      toggle.querySelectorAll('a').forEach((a) => a.classList.toggle('is-active', a === link));
      const go = () => { location.href = url.href; };
      if (reduce) return go();
      if (supportsVT) return setTimeout(go, 220);
      setTimeout(() => document.body.classList.add('is-leaving'), 140);
      setTimeout(go, 420);
    });
  });
  // coming back with the browser's back button: undo the fade
  window.addEventListener('pageshow', () => document.body.classList.remove('is-leaving'));

  /* 5. Before / after comparison sliders */
  document.querySelectorAll('.compare').forEach((box) => {
    const range = box.querySelector('input[type=range]');
    if (!range) return;
    const set = (v) => box.style.setProperty('--pos', v + '%');
    set(range.value);
    range.addEventListener('input', () => set(range.value));
  });

  /* 6. Titles that type and erase themselves: data-roles="one|two|three" */
  document.querySelectorAll('[data-roles]').forEach((el) => {
    const roles = el.dataset.roles.split('|');
    if (reduce || roles.length < 2) return;            // motion off: the first title stays
    let r = 0, n = roles[0].length, erase = true;
    el.classList.add('is-on');
    const tick = () => {
      n += erase ? -1 : 1;
      el.textContent = roles[r].slice(0, n);
      let wait = erase ? 38 : 75;
      if (erase && n === 0) { erase = false; r = (r + 1) % roles.length; wait = 350; }
      else if (!erase && n === roles[r].length) { erase = true; wait = 2200; }
      setTimeout(tick, wait);
    };
    setTimeout(tick, 2200);
  });

  /* 7. Current year in footers */
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });
})();
