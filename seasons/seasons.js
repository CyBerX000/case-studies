/* Playful seasons: spring garden, summer pool, autumn leaves, winter snow
   <script src="seasons.js" data-season="spring" data-on=".chat-box" defer></script>
   data-season  spring | summer | autumn | winter
   data-on      CSS selector of the elements the season lives on
   data-in      optional: keep the effect inside one element, e.g. ".hero"
   data-count   how many petals / bubbles / leaves / snowflakes are in the air
   data-colors  your own colors, separated by commas
   data-water   summer water color
   data-sound   add it to turn sounds on: "on", or "muted" to begin silent
   data-volume  0 to 1, how loud (0.8)
   data-ambience  0 to 1, where the background bar starts (0.45)
   data-effects   0 to 1, where the effects bar starts (1)
   data-sound-hover  CSS selector of the elements that sound on hover ("a, button")
   Your own speaker button (press: volume bars, press again: mute):  <button data-season-mute></button>   From code:  Seasons.mute(true)
   Switch from code:  Seasons.set('autumn')   Stop:  Seasons.set('') */
(() => {
  const o = document.currentScript?.dataset || {};
  const num = (v, d) => (v !== undefined && v !== '' && isFinite(v) ? Number(v) : d);
  const on = o.on || '[data-season-box]', TAU = Math.PI * 2;
  const rnd = (a, b) => a + Math.random() * (b - a), pick = a => a[Math.floor(Math.random() * a.length)];
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const colors = d => (o.colors ? o.colors.split(',').map(s => s.trim()) : d);

  let scene = null, wanted = o.season || '', ready = false;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;   // visitor turned motion off
  let W = 0;
  /* ================= SOUND: every sound is made in the browser, no audio files =================
     Browsers keep a page silent until the first click or key press, so sound begins there. */
  const sound = (() => {
    const off = { play() {}, scene() {}, mute() {}, get muted() { return true; } };
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!('sound' in o) || o.sound === 'off' || !AC) return off;
    const KEY = 'seasons-muted', ar = (document.documentElement.lang || '').startsWith('ar');
    let ac, master, white, bed = null, name = '', tried = -1e9, visible = true, btn;
    let muted = o.sound === 'muted';
    try { const v = localStorage.getItem(KEY); if (v) muted = v === '1'; } catch {}
    const loud = clamp(num(o.volume, 0.8), 0, 1) * 2.4, gaps = {};
    const mix = { ambience: clamp(num(o.ambience, 0.45), 0, 1), effects: clamp(num(o.effects, 1), 0, 1) }, bus = {};
    for (const k in mix) try { const v = localStorage.getItem('seasons-' + k); if (v !== null && isFinite(v)) mix[k] = clamp(Number(v), 0, 1); } catch {}
    const level = (k, v) => { mix[k] = v; try { localStorage.setItem('seasons-' + k, v); } catch {} if (ac) bus[k].gain.setTargetAtTime(v, ac.currentTime, 0.03); };
    const running = () => !!ac && ac.state === 'running';
    const live = () => !muted && !!ac && (running() || performance.now() - tried < 300);

    /* two building blocks: a note, and a puff of filtered noise */
    const out = (at, dur, vol, rise, pan, to) => {
      const g = ac.createGain(), p = ac.createStereoPanner ? ac.createStereoPanner() : ac.createGain();
      g.gain.setValueAtTime(0.0001, at); g.gain.linearRampToValueAtTime(vol, at + rise); g.gain.exponentialRampToValueAtTime(0.0001, at + dur);
      if (p.pan) p.pan.value = clamp(pan, -0.8, 0.8);
      g.connect(p); p.connect(to || bus.effects); return g;
    };
    const note = (f, { to = f, dur = 0.2, vol = 0.1, type = 'sine', wait = 0, rise = 0.006, pan = 0, dest } = {}) => {
      const at = ac.currentTime + wait, n = ac.createOscillator();
      n.type = type; n.frequency.setValueAtTime(f, at); n.frequency.exponentialRampToValueAtTime(to, at + dur);
      n.connect(out(at, dur, vol, rise, pan, dest)); n.start(at); n.stop(at + dur + 0.02);
    };
    const hiss = (f, { to = f, q = 0.8, dur = 0.15, vol = 0.1, type = 'bandpass', wait = 0, rise = 0.01, pan = 0, dest } = {}) => {
      const at = ac.currentTime + wait, n = ac.createBufferSource(), b = ac.createBiquadFilter();
      n.buffer = white; b.type = type; b.Q.value = q; b.frequency.setValueAtTime(f, at); b.frequency.exponentialRampToValueAtTime(to, at + dur);
      n.connect(b); b.connect(out(at, dur, vol, rise, pan, dest)); n.start(at, rnd(0, 3)); n.stop(at + dur + 0.02);
    };
    const grains = (k, span, f) => { for (let i = 0; i < k; i++) f(rnd(0, span)); };
    const scale = [523, 587, 659, 784, 880, 1047, 1175, 1319];         // any order of these sounds in tune

    /* effects: p = strength 0..1, pan = left -1 .. right 1 */
    const fx = {
      grass: [55, (p, pan) => hiss(rnd(2600, 4200), { to: 1800, dur: 0.13, vol: 0.05 + p * 0.1, q: 0.7, rise: 0.03, pan })],
      flower: [70, (p, pan) => { const f = scale[Math.round((pan + 1) / 2 * 7)]; note(f, { dur: 0.7, vol: 0.075, pan }); note(f * 2, { dur: 0.3, vol: 0.02, pan }); }],
      petals: [120, (p, pan) => { hiss(1400, { to: 4200, dur: 0.35, vol: 0.12, rise: 0.08, pan }); note(1319, { to: 1760, dur: 0.25, vol: 0.03, pan }); }],
      plant: [60, (p, pan) => { note(180, { to: 420, dur: 0.12, vol: 0.2, pan }); [0, 2, 4].forEach((k, i) => note(scale[k], { wait: 0.08 + i * 0.07, dur: 0.5, vol: 0.07, pan })); }],
      water: [70, (p, pan) => { hiss(500 + p * 500, { to: 300, dur: 0.26, vol: 0.08 + p * 0.16, q: 1.1, rise: 0.06, pan }); if (Math.random() < 0.4) note(rnd(380, 620), { to: rnd(800, 1100), dur: 0.08, vol: 0.05, pan }); }],
      splash: [90, (p, pan) => { hiss(2400, { to: 500, dur: 0.3 + p * 0.3, vol: 0.12 + p * 0.2, q: 0.5, pan }); grains(4, 0.35, w => note(rnd(400, 900), { to: rnd(900, 1500), dur: 0.06, vol: 0.05, wait: 0.05 + w, pan })); }],
      ball: [130, (p, pan) => { note(290, { to: 150, dur: 0.18, vol: 0.18 + p * 0.2, pan }); note(610, { to: 420, dur: 0.07, vol: 0.06, type: 'triangle', pan }); }],
      bubble: [40, (p, pan) => note(rnd(620, 900), { to: 1900, dur: 0.075, vol: 0.13, pan })],
      leaves: [55, (p, pan) => grains(2 + Math.round(p * 5), 0.12, w => hiss(rnd(1800, 5200), { dur: rnd(0.02, 0.06), vol: 0.16 + p * 0.2, q: 1.6, rise: 0.003, wait: w, pan }))],
      armful: [80, (p, pan) => { hiss(900, { to: 2600, dur: 0.3, vol: 0.1, rise: 0.1, pan }); grains(16, 0.6, w => hiss(rnd(1500, 5000), { dur: rnd(0.02, 0.07), vol: 0.2, q: 1.6, rise: 0.003, wait: w, pan })); }],
      snow: [65, (p, pan) => grains(3 + Math.round(p * 3), 0.09, w => hiss(rnd(700, 1700), { dur: rnd(0.025, 0.05), vol: 0.24 + p * 0.24, q: 1.8, rise: 0.004, wait: w, pan }))],
      toss: [200, (p, pan) => hiss(500, { to: 1900, dur: 0.28, vol: 0.2, q: 1.2, rise: 0.09, pan })],
      thud: [70, (p, pan) => { note(130, { to: 55, dur: 0.16, vol: 0.2 + p * 0.25, pan }); hiss(1100, { to: 400, dur: 0.14, vol: 0.12 + p * 0.12, pan }); }],
      drop: [60, (p, pan) => note(520, { to: 240, dur: 0.16, vol: 0.11, pan })],
      hover: [45, (p, pan) => ({
        spring: () => note(pick(scale) * 1.5, { dur: 0.22, vol: 0.06, pan }),
        summer: () => note(rnd(480, 620), { to: 1150, dur: 0.07, vol: 0.1, pan }),
        autumn: () => { note(rnd(340, 400), { to: 250, dur: 0.07, vol: 0.13, type: 'triangle', pan }); hiss(3200, { dur: 0.04, vol: 0.06, pan }); },
        winter: () => { const f = pick(scale) * 3; note(f, { dur: 0.45, vol: 0.035, pan }); note(f * 1.5, { dur: 0.25, vol: 0.014, pan }); }
      }[name] || (() => note(700, { dur: 0.08, vol: 0.07, pan })))()],
      press: [60, (p, pan) => { note(330, { to: 520, dur: 0.09, vol: 0.15, type: 'triangle', pan }); note(784, { wait: 0.06, dur: 0.2, vol: 0.07, pan }); }]
    };

    /* background of each season: steady layers that swell slowly, plus small events now and then */
    const layer = (dest, type, f, q, vol, sway = 0, rate = 0.1) => {
      const n = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain(), l = ac.createOscillator(), a = ac.createGain(), d = ac.createGain();
      n.buffer = white; n.loop = true; b.type = type; b.frequency.value = f; b.Q.value = q; g.gain.value = vol;
      l.frequency.value = rate; a.gain.value = vol * sway; d.gain.value = f * sway * 0.35;
      l.connect(a); a.connect(g.gain); l.connect(d); d.connect(b.frequency); n.connect(b); b.connect(g); g.connect(dest);
      n.start(0, rnd(0, 3)); l.start(); return [n, l];
    };
    const beds = {
      spring: { make: d => [...layer(d, 'bandpass', 700, 0.5, 0.075, 0.6, 0.09), ...layer(d, 'highpass', 5200, 0.5, 0.006, 0.5, 0.13)],
        every: [1.2, 3.6], event(dest) {                                // a bird answers from somewhere
          const pan = rnd(-0.8, 0.8), f = rnd(2300, 3700), k = Math.floor(rnd(2, 6)), up = Math.random() < 0.5, vol = rnd(0.025, 0.06), gap = rnd(0.09, 0.17);
          for (let i = 0; i < k; i++) note(f * rnd(0.95, 1.05), { to: f * (up ? 1.3 : 0.76), dur: gap * 0.85, rise: 0.015, vol, wait: i * gap, pan, dest });
        } },
      summer: { make: d => [...layer(d, 'lowpass', 520, 0.4, 0.17, 0.75, 0.11), ...layer(d, 'bandpass', 1900, 0.4, 0.03, 0.9, 0.11), ...layer(d, 'lowpass', 300, 0.5, 0.1, 0.7, 0.17)],
        every: [0.7, 2.4], event(dest) {                                // water laps against the edge
          const pan = rnd(-0.7, 0.7), k = Math.floor(rnd(1, 4));
          for (let i = 0; i < k; i++) { const f = rnd(300, 560); note(f, { to: f * 1.8, dur: 0.09, vol: rnd(0.02, 0.055), wait: i * rnd(0.08, 0.2), pan, dest }); }
        } },
      autumn: { make: d => [...layer(d, 'bandpass', 420, 0.7, 0.1, 0.8, 0.07), ...layer(d, 'bandpass', 2600, 0.6, 0.018, 0.9, 0.1)],
        every: [0.8, 2.2], event(dest) {
          const pan = rnd(-0.8, 0.8);
          if (Math.random() < 0.5) grains(9, 0.7, w => hiss(rnd(2000, 5000), { dur: 0.04, vol: 0.045, q: 1.5, rise: 0.004, wait: w, pan, dest }));   // dry leaves skitter
          else for (let i = 0; i < 6; i++) note(4150, { dur: 0.045, rise: 0.012, vol: 0.016, wait: i * 0.062 + (i > 2 ? 0.22 : 0), pan, dest });       // a cricket
        } },
      winter: { make: d => [...layer(d, 'bandpass', 480, 5, 0.19, 0.75, 0.06), ...layer(d, 'bandpass', 860, 9, 0.08, 0.9, 0.09), ...layer(d, 'lowpass', 220, 0.5, 0.08, 0.5, 0.05)],
        every: [2.5, 6], event(dest) {                                  // far away chimes
          const pan = rnd(-0.7, 0.7);
          for (let i = 0; i < Math.floor(rnd(1, 4)); i++) { const f = pick(scale) * 2; note(f, { dur: 1.8, vol: 0.022, wait: i * rnd(0.15, 0.35), pan, dest }); note(f * 2.76, { dur: 0.6, vol: 0.006, wait: i * 0.2, pan, dest }); }
        } }
    };
    const swap = () => {                                                // cross-fade to the season on screen
      if (!ac || bed?.name === name) return;
      const now = ac.currentTime;
      if (bed) { const old = bed; old.g.gain.cancelScheduledValues(now); old.g.gain.setTargetAtTime(0, now, 0.35); old.nodes.forEach(n => n.stop(now + 2.5)); setTimeout(() => old.g.disconnect(), 3500); }
      bed = null; const b = beds[name]; if (!b) return;
      const g = ac.createGain(); g.gain.value = 0; g.connect(bus.ambience); g.gain.setTargetAtTime(visible ? 1 : 0, now, 0.6);
      bed = { name, g, nodes: b.make(g), next: now + 1 };
    };
    const tick = () => {
      if (!running() || muted || !bed) return;
      const v = !o.in || (R => !R || (R.bottom > 60 && R.top < innerHeight - 60))(document.querySelector(o.in)?.getBoundingClientRect());
      if (v !== visible) { visible = v; bed.g.gain.setTargetAtTime(v ? 1 : 0, ac.currentTime, 0.4); }        // quiet once the scene is scrolled away
      if (visible && ac.currentTime > bed.next) { const b = beds[bed.name]; b.event(bed.g); bed.next = ac.currentTime + rnd(...b.every); }
    };

    const wake = () => {                                                // only works inside a click or key press
      if (muted) return;
      if (!ac) {
        ac = new AC(); master = ac.createGain(); master.gain.value = loud;
        const lim = ac.createDynamicsCompressor(); lim.threshold.value = -14; lim.ratio.value = 6; master.connect(lim); lim.connect(ac.destination);
        for (const k in mix) { bus[k] = ac.createGain(); bus[k].gain.value = mix[k]; bus[k].connect(master); }
        white = ac.createBuffer(1, ac.sampleRate * 4, ac.sampleRate); const w = white.getChannelData(0); for (let i = 0; i < w.length; i++) w[i] = Math.random() * 2 - 1;
        ac.onstatechange = label; swap(); setInterval(tick, 200);
      }
      if (!running()) { tried = performance.now(); ac.resume().then(label, () => {}); }
    };
    const mute = v => {
      muted = !!v; try { localStorage.setItem(KEY, muted ? '1' : '0'); } catch {}
      if (!muted) wake();
      if (ac) {
        master.gain.cancelScheduledValues(ac.currentTime); master.gain.setTargetAtTime(muted ? 0 : loud, ac.currentTime, 0.04);
        if (muted) setTimeout(() => muted && ac.suspend(), 300);
      }
      label();
    };
    const play = (k, p = 0.5, X, wide) => {
      const f = fx[k], now = performance.now(); if (!f || !live() || now - (gaps[k] || -1e9) < f[0]) return;
      gaps[k] = now; f[1](clamp(p, 0, 1), wide ? clamp(X / wide * 2 - 1, -1, 1) : 0);
    };

    /* the speaker button: one press opens two volume bars, a second press mutes.
       Use your own button with data-season-mute, or one is added in the corner. */
    const words = ar ? { on: 'شغل الصوت', open: 'تحكم بالصوت', mute: 'اكتم الصوت', close: 'إغلاق', amb: 'البيئة', eff: 'التأثيرات والحركات', again: 'اضغط السبيكر مرة ثانية للكتم' }
      : { on: 'Turn sound on', open: 'Sound controls', mute: 'Mute sound', close: 'Close', amb: 'Ambience', eff: 'Effects and motion', again: 'Press the speaker again to mute' };
    let mixer, used = false;
    const label = () => {
      if (!btn) return; const on = !muted && running(), open = !!mixer && !mixer.hidden;
      btn.dataset.sound = on ? 'on' : 'off'; btn.setAttribute('aria-expanded', open);
      const t = open ? (used ? words.close : words.mute) : on ? words.open : words.on;
      if (btn.lastElementChild?.matches('span')) btn.lastElementChild.textContent = t; else btn.setAttribute('aria-label', t);
    };
    const place = () => {                                               // under the button, or above it when there is no room
      if (mixer.hidden) return; const r = btn.getBoundingClientRect(), w = mixer.offsetWidth, h = mixer.offsetHeight;
      if (r.bottom < 0 || r.top > innerHeight) return show(false);
      mixer.style.left = clamp(r.left + r.width / 2 - w / 2, 12, Math.max(12, document.documentElement.clientWidth - w - 12)) + 'px';
      mixer.style.top = (r.bottom + 10 + h > innerHeight ? r.top - h - 10 : r.bottom + 10) + 'px';
    };
    const show = v => { mixer.hidden = !v; used = false; if (v) { mixer.lastElementChild.style.visibility = ''; place(); } label(); };
    const bar = (k, text) => {
      const l = document.createElement('label'), i = document.createElement('input'), n = document.createElement('output'), t = document.createElement('span');
      t.textContent = text; i.type = 'range'; i.min = 0; i.max = 100; i.value = Math.round(mix[k] * 100); i.dataset.mix = k;
      const paint = () => { n.textContent = i.value + '%'; i.style.setProperty('--v', i.value + '%'); };
      i.addEventListener('input', () => {
        used = true; mixer.lastElementChild.style.visibility = 'hidden'; level(k, i.value / 100); paint(); label();
        if (k === 'effects') play('hover');                             // hear the new level right away
      });
      paint(); l.append(t, n, i); return l;
    };
    const setup = () => {
      const track = 'height:6px;border-radius:9px;background:linear-gradient(to var(--to),currentColor var(--v),transparent 0),color-mix(in srgb,currentColor 25%,transparent)';
      const thumb = 'box-sizing:border-box;width:20px;height:20px;border:0;border-radius:50%;background:currentColor';
      const css = document.createElement('style');
      css.textContent = ':where(.season-sound){position:fixed;bottom:16px;inset-inline-end:16px;z-index:10000;display:flex;align-items:center;gap:8px;min-height:44px;padding:6px 16px;border:0;border-radius:99px;background:#fff;color:#222;font:inherit;cursor:pointer;box-shadow:0 2px 10px #0003}.season-sound[data-sound=on] .x,.season-sound[data-sound=off] .w{display:none}'
        + ':where(.season-mixer){position:fixed;z-index:10001;box-sizing:border-box;width:min(270px,calc(100vw - 24px));padding:16px 18px 12px;border-radius:20px;background:#fff;color:#222;box-shadow:0 8px 28px #0004;font-size:15px;line-height:1.5}.season-mixer[hidden]{display:none}'
        + '.season-mixer label{display:flex;flex-wrap:wrap;justify-content:space-between}.season-mixer output{direction:ltr;font-variant-numeric:tabular-nums}.season-mixer p{margin:0;font-size:13px;text-align:center}'
        + '.season-mixer input{--to:right;appearance:none;-webkit-appearance:none;flex:0 0 100%;width:100%;height:36px;margin:0;background:none;color:inherit;cursor:pointer}[dir=rtl] .season-mixer input{--to:left}'
        + `.season-mixer input::-webkit-slider-runnable-track{${track}}.season-mixer input::-moz-range-track{${track}}.season-mixer input::-webkit-slider-thumb{-webkit-appearance:none;margin-top:-7px;${thumb}}.season-mixer input::-moz-range-thumb{${thumb}}`;
      document.head.prepend(css);
      btn = document.querySelector('[data-season-mute]');
      if (!btn) {
        btn = document.createElement('button'); btn.type = 'button'; btn.className = 'season-sound';
        btn.innerHTML = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9Z" fill="currentColor"/><path class="w" d="M16.5 9a4 4 0 0 1 0 6M19 6.5a8 8 0 0 1 0 11"/><path class="x" d="m17 9.5 5 5m0-5-5 5"/></svg><span></span>';
        document.body.appendChild(btn);
      }
      mixer = document.createElement('div'); mixer.className = 'season-mixer'; mixer.hidden = true;
      mixer.setAttribute('role', 'group'); mixer.setAttribute('aria-label', words.open);
      const hint = document.createElement('p'); hint.textContent = words.again;
      mixer.append(bar('ambience', words.amb), bar('effects', words.eff), hint); btn.after(mixer);
      btn.addEventListener('click', () => {
        if (!mixer.hidden) { const quiet = !used; show(false); if (quiet) mute(true); return; }   // bars were touched: only close
        if (muted || !running()) { mute(false); play('press'); }
        show(true);
      });
      addEventListener('pointerdown', e => { if (!mixer.hidden && !mixer.contains(e.target) && !btn.contains(e.target)) show(false); }, { passive: true });
      addEventListener('keydown', e => { if (e.key === 'Escape' && !mixer.hidden) { show(false); btn.focus(); } });
      addEventListener('scroll', place, { passive: true }); addEventListener('resize', place);
      label();
      const mine = e => btn.contains(e.target);
      for (const k of ['pointerdown', 'click', 'keydown']) addEventListener(k, e => { if (!mine(e)) wake(); }, { capture: true, passive: true });
      const things = o.soundHover || 'a, button, [data-hover-sound]';
      const near = e => e.target.closest?.(things), pan = el => { const r = el.getBoundingClientRect(); return r.left + r.width / 2; };
      addEventListener('pointerover', e => { const el = near(e); if (el && e.pointerType !== 'touch' && !el.contains(e.relatedTarget)) play('hover', 0.5, pan(el), innerWidth); }, { passive: true });
      addEventListener('focusin', e => { const el = near(e); if (el?.matches(':focus-visible')) play('hover', 0.5, pan(el), innerWidth); });
      addEventListener('click', e => { const el = near(e); if (el && !mine(e)) play('press', 0.5, pan(el), innerWidth); });
      document.addEventListener('visibilitychange', () => { if (ac && !muted) document.hidden ? ac.suspend() : ac.resume().catch(() => {}); });
    };
    document.body ? setup() : addEventListener('DOMContentLoaded', setup);
    return { play, mute, scene(n) { name = n; swap(); }, get muted() { return muted; } };
  })();
  const sfx = (k, p, X) => sound.play(k, p, X, W);

  window.Seasons = { set(name) { wanted = name; sound.scene(name); if (ready) change(); }, mute(v = true) { sound.mute(v); }, get muted() { return sound.muted; } };
  sound.scene(wanted);
  if (still) return;

  let c, x, H = 0, R = { left: 0, top: 0 }, last = 0, scan = 0;
  const surfaces = new Map();
  const m = { x: -999, y: -999, vx: 0, vy: 0, t: 0 };

  /* ---------- surfaces: the elements the season lives on ---------- */
  const find = () => {
    for (const [el, s] of surfaces) if (!el.isConnected) { s.gone = true; surfaces.delete(el); }
    document.querySelectorAll(on).forEach(el => {
      if (surfaces.has(el)) return;
      const s = { rad: parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0 };
      surfaces.set(el, s); measure(el, s); scene?.enter(s);
    });
  };
  const measure = (el, s) => {
    const r = el.getBoundingClientRect(), w = s.w;
    s.x = r.left - R.left; s.y = r.top - R.top; s.w = r.width;
    if (w && Math.abs(w - s.w) > 1) scene?.enter(s);
  };
  const edge = (s, u) => {                            // top edge, following rounded corners
    const r = Math.min(s.rad, s.w / 2), d = clamp(Math.min(u, s.w - u), 0, 1e4);
    return s.y + (d >= r ? 0 : r - Math.sqrt(Math.max(0, r * r - (r - d) ** 2)));
  };
  const each = f => { for (const s of surfaces.values()) f(s); };
  const oval = (X, Y, a, b, rot = 0) => { x.beginPath(); x.ellipse(X, Y, a, b, rot, 0, TAU); x.fill(); };

  /* ================= SPRING: grass and flowers grow, bend and lose petals ================= */
  const spring = () => {
    const pal = colors(['#e8507a', '#ffffff', '#f7a6bd', '#f4b52e', '#8f6bd1']);
    const greens = ['#3f8f4f', '#2f7742', '#5aa85a'];
    const n = num(o.count, 26);
    let petals = [], flies = [];
    const flower = (u, grow = 0) => ({ u, flower: true, len: rnd(30, 62), size: rnd(6, 10), col: pick(pal), g: pick(greens),
      k: pick([5, 6, 8]), grow, bloom: grow, bend: 0, v: 0, p: rnd(0, TAU), wait: 0 });
    const petal = (X, Y, vx = 0, vy = 0, col = pick(pal)) => ({ x: X, y: Y, vx, vy, col, r: rnd(3, 5.5), a: rnd(0, TAU), p: rnd(0, TAU), fall: rnd(22, 48) });
    return {
      start() {
        petals = Array.from({ length: n }, () => petal(rnd(0, W), rnd(0, H)));
        flies = [0, 1, 2].map(i => ({ x: rnd(0, W), y: rnd(0, H / 2), vx: 0, vy: 0, t: 0, tx: W / 2, ty: H / 3, p: i, col: pal[i % pal.length] }));
      },
      enter(s) {
        s.plants = [];
        for (let u = 5; u < s.w - 4; u += rnd(3.5, 7))
          s.plants.push({ u, len: rnd(9, 24), g: pick(greens), grow: rnd(-0.5, 0), bend: 0, v: 0, p: rnd(0, TAU), w: rnd(1.4, 2.6) });
        for (let u = rnd(18, 34); u < s.w - 16; u += rnd(24, 52)) s.plants.push(flower(u, rnd(-0.8, 0)));
      },
      move(px, py, X, Y) {
        const a = Math.min(px, X), b = Math.max(px, X), fast = Math.hypot(m.vx, m.vy);
        each(s => {
          if (Y < s.y - 78 || Y > s.y + 14) return;
          for (const q of s.plants) {
            const qx = s.x + q.u, L = q.len * Math.max(0, q.grow);
            if (qx < a - 16 || qx > b + 16 || Y < s.y - L - 14) continue;
            q.v += clamp(m.vx, -900, 900) * 0.011;
            if (Math.abs(m.vx) > 40) sfx(q.flower && q.bloom > 0.6 ? 'flower' : 'grass', fast / 1200, qx);
            if (q.flower && q.bloom > 0.6 && fast > 650) {          // a quick swipe blows the petals off
              for (let i = 0; i < q.k; i++) petals.push(petal(qx + q.bend * L, s.y - L, m.vx * rnd(0.1, 0.4), m.vy * 0.2 - rnd(20, 160), q.col));
              sfx('petals', 1, qx); q.bloom = 0; q.wait = rnd(1.5, 3);
            }
          }
        });
      },
      down(X, Y) {                                    // click above the box plants a flower
        each(s => {
          if (X < s.x + 8 || X > s.x + s.w - 8 || Y < s.y - 80 || Y > s.y + 16) return;
          sfx('plant', 1, X);
          if (s.plants.length < 420) s.plants.push(flower(X - s.x));
          for (let i = 0; i < 5; i++) petals.push(petal(X, s.y - 6, rnd(-90, 90), rnd(-160, -60)));
        });
      },
      step(dt, t) {
        each(s => {
          for (const q of s.plants) {
            q.grow = Math.min(1, q.grow + dt * (q.flower ? 0.7 : 0.9));
            if (q.flower) { if (q.wait > 0) q.wait -= dt; else if (q.grow > 0.75) q.bloom = Math.min(1, q.bloom + dt * 0.8); }
            q.v += (-q.bend * 70 - q.v * 4.5 + Math.sin(t * 0.0014 + q.u * 0.02 + q.p * 0.3) * 4) * dt;
            q.bend = clamp(q.bend + q.v * dt, -1.1, 1.1);
            if (q.grow <= 0) continue;
            const L = q.len * (1 - (1 - q.grow) ** 2), X = s.x + q.u, Y = edge(s, q.u) + 1;
            const tx = X + Math.sin(q.bend) * L, ty = Y - Math.cos(q.bend) * L, my = Y - L * 0.55;
            if (!q.flower) {
              x.fillStyle = q.g; x.beginPath(); x.moveTo(X - q.w, Y);
              x.quadraticCurveTo(X - q.w * 0.5, my, tx, ty); x.quadraticCurveTo(X + q.w, my, X + q.w, Y); x.fill();
              continue;
            }
            x.strokeStyle = q.g; x.lineWidth = 2; x.lineCap = 'round';
            x.beginPath(); x.moveTo(X, Y); x.quadraticCurveTo(X, my, tx, ty); x.stroke();
            x.fillStyle = q.g; oval(X + 5 + q.bend * L * 0.15, Y - L * 0.38, 5.5 * q.grow, 2.2, -0.6);
            const z = q.size * q.bloom;
            x.fillStyle = q.col;
            for (let i = 0; i < q.k && z > 0.5; i++) {
              const a = i / q.k * TAU + q.bend + q.p;
              oval(tx + Math.cos(a) * z * 0.75, ty + Math.sin(a) * z * 0.75, z * 0.72, z * (q.k > 6 ? 0.3 : 0.46), a);
            }
            x.fillStyle = q.col === '#f4b52e' ? '#8a4b1c' : '#f4b52e'; oval(tx, ty, 2 + z * 0.22, 2 + z * 0.22);
          }
        });
        petals = petals.filter((p, i) => {
          const d = Math.hypot(p.x - m.x, p.y - m.y);
          if (d < 100) { const k = (1 - d / 100) * 5 * dt; p.vx += m.vx * k; p.vy += m.vy * k; }
          p.vx *= Math.exp(-1.6 * dt); p.vy *= Math.exp(-1.6 * dt); p.p += dt * 1.6; p.a += (0.7 + p.vx * 0.012) * dt;
          p.x += (p.vx + Math.sin(p.p) * 22 + 10) * dt; p.y += (p.vy + p.fall) * dt;
          if (p.x > W + 8) p.x = -8; else if (p.x < -8) p.x = W + 8;
          if (p.y > H + 8) { if (petals.length > n && i >= n) return false; p.y = -8; p.x = rnd(0, W); }
          x.fillStyle = p.col; oval(p.x, p.y, p.r, p.r * (0.35 + 0.25 * Math.sin(p.p * 1.3)), p.a);
          return true;
        });
        for (const f of flies) {                      // butterflies visit flowers and dodge the pointer
          if ((f.t -= dt) < 0) {
            const s = pick([...surfaces.values()]), q = s && pick(s.plants.filter(q => q.flower));
            f.t = rnd(2.5, 5);
            if (q && Math.random() < 0.65) { f.tx = s.x + q.u; f.ty = s.y - q.len - 6; } else { f.tx = rnd(0, W); f.ty = rnd(H * 0.1, H * 0.6); }
          }
          const dx = f.x - m.x, dy = f.y - m.y, d = Math.hypot(dx, dy) || 1;
          if (d < 80) { f.vx += dx / d * 900 * dt; f.vy += dy / d * 900 * dt; f.t = Math.min(f.t, 0.6); }
          f.vx += clamp(f.tx - f.x, -90, 90) * 2 * dt; f.vy += clamp(f.ty - f.y, -90, 90) * 2 * dt;
          f.vx *= Math.exp(-1.7 * dt); f.vy *= Math.exp(-1.7 * dt); f.p += dt;
          f.x += f.vx * dt; f.y += (f.vy + Math.sin(f.p * 6) * 16) * dt;
          const near = Math.hypot(f.tx - f.x, f.ty - f.y) < 14, flap = 0.25 + 0.75 * Math.abs(Math.sin(f.p * (near ? 3 : 11)));
          x.save(); x.translate(f.x, f.y); x.rotate(clamp(f.vx * 0.006, -0.6, 0.6)); x.fillStyle = f.col;
          for (const k of [-1, 1]) { oval(k * 5.5 * flap, -3, 6 * flap, 5.5, k * 0.5); oval(k * 4 * flap, 4, 4 * flap, 3.8, 0); }
          x.fillStyle = '#3a2430'; oval(0, 0, 1.3, 6); x.restore();
        }
      }
    };
  };

  /* ================= SUMMER: a strip of water with waves, splashes and beach balls ================= */
  const summer = () => {
    const pal = colors(['#f0513c', '#ffffff', '#ffc52e', '#ffffff', '#2458c5', '#ffffff']);
    const water = o.water || '#12a5b8', LEVEL = 24, COL = 6, n = num(o.count, 14);
    let drops = [], balls = [], bubbles = [];
    const idx = (s, X) => clamp(Math.round((X - s.x) / COL), 0, s.h.length - 1);
    const top = (s, X) => s.y - LEVEL - s.h[idx(s, X)];
    const splash = (X, Y, k, vx = 0, p = 1) => {
      for (let i = 0; i < k && drops.length < 240; i++) drops.push({ x: X + rnd(-6, 6), y: Y, vx: vx * rnd(0.1, 0.45) + rnd(-90, 90) * p, vy: -rnd(90, 330) * p, r: rnd(1.4, 3.8) });
    };
    const push = (s, X, amount, w = 3) => { const i = idx(s, X); for (let k = -w; k <= w; k++) if (s.v[i + k] !== undefined) s.v[i + k] += amount * (1 - Math.abs(k) / (w + 1)); };
    const ball = (X, Y) => ({ x: X, y: Y, vx: rnd(-40, 40), vy: 0, r: 19, a: rnd(0, TAU), va: 0, wet: true });
    const bubble = Y => ({ x: rnd(0, W), y: Y ?? H + 20, r: rnd(5, 17), v: rnd(16, 38), p: rnd(0, TAU), vx: 0 });
    return {
      start() { bubbles = Array.from({ length: n }, () => bubble(rnd(0, H))); each(s => balls.push(ball(s.x + s.w * 0.3, s.y - 170))); balls = balls.slice(0, 3); },
      enter(s) { const k = Math.max(4, Math.ceil(s.w / COL) + 1); s.h = new Float32Array(k); s.v = new Float32Array(k); },
      move(px, py, X, Y) {
        each(s => {
          if (X < s.x || X > s.x + s.w) return;
          const t = top(s, X), inside = Y > t - 6 && Y < s.y + 10, was = py > t - 6 && py < s.y + 10;
          if (inside) {
            push(s, X + Math.sign(m.vx) * 14, clamp(Math.abs(m.vx) * 0.09, 0, 60)); push(s, X - Math.sign(m.vx) * 14, -clamp(Math.abs(m.vx) * 0.07, 0, 50));
            push(s, X, clamp(-m.vy * 0.1, -70, 70));
            if (Math.hypot(m.vx, m.vy) > 90) sfx('water', Math.hypot(m.vx, m.vy) / 1200, X);
            if (Math.abs(m.vx) > 380 && Math.random() < 0.6) splash(X, t, 3, m.vx, 0.8);
          }
          if (inside !== was && Math.abs(m.vy) > 220) { splash(X, t, 9, m.vx, clamp(Math.abs(m.vy) / 700, 0.5, 1.3)); sfx('splash', Math.abs(m.vy) / 1200, X); }
        });
        for (const b of balls) if (Math.hypot(b.x - X, b.y - Y) < b.r + 10) {
          sfx('ball', Math.hypot(m.vx, m.vy) / 1200, b.x);
          const dx = b.x - X || 0.1, dy = b.y - Y, d = Math.hypot(dx, dy);
          b.vx = clamp(m.vx * 0.55 + dx / d * 90, -750, 750); b.vy = clamp(m.vy * 0.6 + dy / d * 60 - 120, -760, 500); b.va = b.vx / b.r;
        }
        for (const b of bubbles) if (Math.hypot(b.x - X, b.y - Y) < b.r + 5) {          // pop
          sfx('bubble', 1, b.x);
          for (let i = 0; i < 6; i++) drops.push({ x: b.x, y: b.y, vx: Math.cos(i) * 80, vy: Math.sin(i) * 80, r: 1.3 });
          Object.assign(b, bubble());
        }
      },
      down(X, Y) {                                    // click above the box drops another ball
        each(s => { if (X > s.x && X < s.x + s.w && Y > s.y - 220 && Y < s.y + 16) { sfx('drop', 1, X); balls.push(ball(X, Math.min(Y, s.y - 90))); if (balls.length > 6) balls.shift(); } });
      },
      step(dt, t) {
        for (const b of bubbles) {
          b.p += dt; const d = Math.hypot(b.x - m.x, b.y - m.y);
          if (d < 110) b.vx += m.vx * dt * 1.5; b.vx *= Math.exp(-1.5 * dt);
          b.x += (Math.sin(b.p) * 12 + b.vx) * dt; b.y -= b.v * dt; if (b.y < -20) Object.assign(b, bubble());
          x.strokeStyle = 'rgba(255,255,255,.85)'; x.lineWidth = 1.4; x.fillStyle = 'rgba(255,255,255,.16)';
          x.beginPath(); x.arc(b.x, b.y, b.r, 0, TAU); x.fill(); x.stroke();
          x.beginPath(); x.arc(b.x, b.y, b.r * 0.66, 3.5, 4.5); x.stroke();
        }
        for (const b of balls) {
          b.vy += 900 * dt; let floating = false;
          each(s => {
            if (b.x < s.x - 4 || b.x > s.x + s.w + 4) return;
            const w = top(s, b.x), deep = clamp((b.y + b.r - w) / (b.r * 2), 0, 1);
            if (deep <= 0 || b.y > s.y + 10) { if (b.y < w) b.wet = false; return; }
            floating = true;
            if (!b.wet && b.vy > 130) { sfx('splash', b.vy / 700, b.x); splash(b.x, w, clamp(b.vy / 26, 5, 20), b.vx, clamp(b.vy / 480, 0.5, 1.2)); push(s, b.x, -clamp(b.vy * 0.32, 0, 150), 4); }
            b.wet = true;
            b.vy -= deep * 3400 * dt; b.vy *= Math.exp(-5 * dt); b.vx *= Math.exp(-0.7 * dt);
            b.vx += (top(s, b.x + 12) - top(s, b.x - 12)) * 14 * dt;                      // slide down the wave
            if (b.y + b.r > s.y) { b.y = s.y - b.r; b.vy = -Math.abs(b.vy) * 0.3; }
            b.va += (b.vx / b.r * 0.6 - b.va) * 3 * dt;
          });
          if (!floating) b.vx *= Math.exp(-0.25 * dt);
          b.x += b.vx * dt; b.y += b.vy * dt; b.a += b.va * dt;
          if (b.x < b.r) { b.x = b.r; b.vx = Math.abs(b.vx) * 0.7; } if (b.x > W - b.r) { b.x = W - b.r; b.vx = -Math.abs(b.vx) * 0.7; }
          if (b.y > H + 60) {                         // fell off the edge: comes back from above
            const s = pick([...surfaces.values()]); if (s) Object.assign(b, ball(rnd(s.x + 30, s.x + s.w - 30), -40));
          }
        }
        for (let i = 0; i < balls.length; i++) for (let j = i + 1; j < balls.length; j++) {
          const p = balls[i], q = balls[j], dx = q.x - p.x, dy = q.y - p.y, d = Math.hypot(dx, dy) || 1, k = p.r + q.r - d;
          if (k > 0) { const ux = dx / d, uy = dy / d; p.x -= ux * k / 2; q.x += ux * k / 2; p.y -= uy * k / 2; q.y += uy * k / 2;
            const v = (p.vx - q.vx) * ux + (p.vy - q.vy) * uy; if (v > 0) { p.vx -= v * ux * 0.9; q.vx += v * ux * 0.9; p.vy -= v * uy * 0.9; q.vy += v * uy * 0.9; } }
        }
        for (const b of balls) {
          x.save(); x.translate(b.x, b.y); x.rotate(b.a);
          pal.forEach((col, i) => { x.fillStyle = col; x.beginPath(); x.moveTo(0, 0); x.arc(0, 0, b.r, i / pal.length * TAU, (i + 1) / pal.length * TAU + 0.02); x.fill(); });
          x.fillStyle = '#fff'; oval(0, 0, b.r * 0.2, b.r * 0.2); x.rotate(-b.a);
          x.fillStyle = 'rgba(20,40,80,.16)'; x.beginPath(); x.arc(0, 0, b.r, 0.1, 2.6); x.arc(-b.r * 0.25, -b.r * 0.3, b.r * 1.02, 2, 0.6, true); x.fill();
          x.restore();
        }
        each(s => {
          const h = s.h, v = s.v, k = h.length;
          for (let z = 0; z < 2; z++) {
            for (let i = 0; i < k; i++) { const l = h[i ? i - 1 : 0], r = h[i < k - 1 ? i + 1 : k - 1]; v[i] += ((l + r - 2 * h[i]) * 900 - h[i] * 26) * dt / 2; v[i] *= Math.exp(-1.5 * dt / 2); }
            for (let i = 0; i < k; i++) h[i] = clamp(h[i] + v[i] * dt / 2, -LEVEL + 5, 34);
          }
          v[Math.floor(rnd(0, k))] += rnd(-9, 9);     // never perfectly still
          if (h[1] > 9 && Math.random() < 0.3) drops.push({ x: s.x, y: s.y - LEVEL, vx: -rnd(20, 90), vy: -30, r: rnd(1.5, 3) });
          if (h[k - 2] > 9 && Math.random() < 0.3) drops.push({ x: s.x + s.w, y: s.y - LEVEL, vx: rnd(20, 90), vy: -30, r: rnd(1.5, 3) });
          const path = off => {
            for (let i = 0; i < k; i++) {
              const u = Math.min(s.w, i * COL), e = clamp(Math.min(u, s.w - u) / 16, 0, 1), rise = (LEVEL + h[i]) * Math.sqrt(e * (2 - e));
              const Y = edge(s, u) - rise + off * e; i ? x.lineTo(s.x + u, Y) : x.moveTo(s.x + u, Y);
            }
          };
          const body = (off, alpha) => { x.globalAlpha = alpha; x.fillStyle = water; x.beginPath(); path(off); for (let i = k - 1; i >= 0; i--) { const u = Math.min(s.w, i * COL); x.lineTo(s.x + u, edge(s, u) + 1); } x.fill(); };
          body(0, 0.62); body(9, 0.55); x.globalAlpha = 1;
          x.strokeStyle = '#fff'; x.lineWidth = 2.5; x.lineJoin = 'round'; x.beginPath(); path(0); x.stroke();
        });
        x.fillStyle = water;
        drops = drops.filter(d => {
          d.vy += 900 * dt; d.x += d.vx * dt; d.y += d.vy * dt;
          let hit = d.y > H + 5;
          each(s => { if (!hit && d.vy > 0 && d.x > s.x && d.x < s.x + s.w && d.y > top(s, d.x) + 3 && d.y < s.y + 20) { hit = true; push(s, d.x, -d.r * 3, 1); } });
          if (!hit) oval(d.x, d.y, d.r, d.r);
          return !hit;
        });
      }
    };
  };

  /* ================= AUTUMN: real leaves that pile up, slide and scatter ================= */
  const autumn = () => {
    const pal = colors(['#e2632a', '#f0a22e', '#c23b2a', '#f3c552', '#a9502b']);
    const COL = 8, n = num(o.count, 34), MAX = 38;
    const shapes = (() => {
      const maple = new Path2D(), pts = [[0, -10], [2.2, -5.5], [5.5, -7], [5, -3.4], [10, -3], [7, 0.2], [8, 3.4], [3.2, 3], [0.8, 5]];
      maple.moveTo(...pts[0]); pts.slice(1).forEach(p => maple.lineTo(...p)); pts.slice(1).reverse().forEach(([a, b]) => maple.lineTo(-a, b)); maple.closePath();
      return [maple, new Path2D('M0-10C7-6 7 3 0 7C-7 3-7-6 0-10Z'), new Path2D('M0 6C-3 2-9 0-10-4C-7-9-2-9 0-5C2-9 7-9 10-4C9 0 3 2 0 6Z')];
    })();
    const stem = new Path2D('M0-6L0 11');
    let air = [], rest = [];
    const leaf = (X, Y) => ({ x: X, y: Y, vx: 0, vy: 0, z: rnd(0.72, 1.25), sh: pick(shapes), col: pick(pal), a: rnd(0, TAU), va: rnd(-1.5, 1.5), p: rnd(0, TAU), fall: rnd(38, 74), lay: 0 });
    const idx = (s, u) => clamp(Math.round(u / COL), 0, s.pile.length - 1);
    const heap = (s, u, d) => { const i = idx(s, u); for (let k = -1; k <= 1; k++) if (s.pile[i + k] !== undefined) s.pile[i + k] = Math.max(0, s.pile[i + k] + d * (k ? 0.5 : 1)); };
    const settle = (f, s, u) => { f.s = s; f.u = u; f.h = s.pile[idx(s, u)]; f.vx = f.vy = 0; f.sq = f.sq ?? 1; heap(s, u, 1.9 * f.z); rest.push(f); };
    const lift = f => { heap(f.s, f.u, -1.9 * f.z); f.x = f.s.x + f.u; f.y = edge(f.s, f.u) - f.h - 4; f.s = null; air.push(f); };
    const draw = (f, X, Y, sq) => {
      x.save(); x.translate(X, Y); x.rotate(f.a); x.scale(f.z, f.z * sq); x.fillStyle = f.col; x.fill(f.sh);
      x.strokeStyle = 'rgba(70,20,10,.42)'; x.lineWidth = 1; x.stroke(stem); x.restore();
    };
    return {
      start() { air = Array.from({ length: n }, () => leaf(rnd(0, W), rnd(-H * 0.2, H))); },
      enter(s) {
        rest = rest.filter(f => f.s !== s);
        s.pile = new Float32Array(Math.max(3, Math.ceil(s.w / COL) + 1));
        for (let i = 0; i < s.w / 4.2; i++) settle(leaf(0, 0), s, rnd(6, s.w - 6));
      },
      move(px, py, X, Y) {
        const a = Math.min(px, X) - 15, b = Math.max(px, X) + 15, dir = Math.sign(m.vx), sp = Math.hypot(m.vx, m.vy);
        let moved = 0;
        rest = rest.filter(f => {
          const fx = f.s.x + f.u, fy = edge(f.s, f.u) - f.h;
          if (fx < a || fx > b || Math.abs(fy - Y) > 24 || sp < 25) return true;
          lift(f); moved++;
          f.vx = clamp(m.vx * rnd(0.35, 0.8), -620, 620) + rnd(-20, 20);
          f.vy = clamp(m.vy * 0.45 - Math.abs(m.vx) * rnd(0.08, 0.38) - 25, -480, 200);
          f.va = rnd(-1, 1) * 4 + dir * sp * 0.006; f.lay = 0.12;
          return false;
        });
        if (moved) sfx('leaves', moved / 14 + sp / 2500, X);
      },
      down(X, Y) {                                    // click drops an armful of leaves
        sfx('armful', 1, X);
        for (let i = 0; i < 22; i++) { const f = leaf(X + rnd(-26, 26), Y + rnd(-26, 14)); f.vx = rnd(-150, 150); f.vy = rnd(-260, -40); air.push(f); }
      },
      step(dt) {
        rest = rest.filter(f => {
          if (f.s.gone) return false;
          const s = f.s, i = idx(s, f.u), here = s.pile[i], l = s.pile[i - 1] ?? 0, r = s.pile[i + 1] ?? 0;
          if (f.h > here) f.h += (here - f.h) * Math.min(1, 9 * dt);
          if (here - Math.min(l, r) > 5 && f.h > here * 0.5 && Math.random() < 5 * dt) {   // steep heaps slide
            heap(s, f.u, -1.9 * f.z); f.u += (l < r ? -1 : 1) * COL; f.a += (l < r ? -0.5 : 0.5);
            if (f.u < 2 || f.u > s.w - 2) { heap(s, f.u, 1.9 * f.z); lift(f); f.vx = f.u < 9 ? -45 : 45; f.lay = 0.3; return false; }
            heap(s, f.u, 1.9 * f.z);
          }
          draw(f, s.x + f.u, edge(s, f.u) - f.h - 2, 0.72);
          return true;
        });
        const born = [];
        air = air.filter(f => {
          const d = Math.hypot(f.x - m.x, f.y - m.y);
          if (d < 110) { const k = (1 - d / 110) * 5 * dt; f.vx += m.vx * k; f.vy += m.vy * k; }
          f.vx *= Math.exp(-1.7 * dt); f.vy *= Math.exp(-1.9 * dt); f.p += dt * 1.9; f.lay -= dt;
          f.a += (f.va + Math.cos(f.p) * 0.9) * dt; f.va *= Math.exp(-0.5 * dt);
          const vy = f.vy + f.fall * (1 + 0.45 * Math.cos(f.p * 2)), py = f.y;
          f.x += (f.vx + Math.sin(f.p) * 46 + 9) * dt; f.y += vy * dt;
          let landed = false;
          if (f.lay <= 0 && vy > 0) each(s => {
            const u = f.x - s.x; if (landed || u < 3 || u > s.w - 3) return;
            const h = s.pile[idx(s, u)], Y = edge(s, u) - h - 3;
            if (py <= Y + 5 && f.y >= Y && h < MAX && rest.length < 900) { landed = true; settle(f, s, u); }
          });
          if (landed) { if (air.length + born.length <= n) born.push(leaf(rnd(0, W), -14)); return false; }
          if (f.y > H + 16) { if (air.length > n) return false; Object.assign(f, leaf(rnd(0, W), -14)); }
          if (f.x > W + 14) f.x = -14; else if (f.x < -14) f.x = W + 14;
          draw(f, f.x, f.y, 0.3 + 0.7 * Math.abs(Math.cos(f.p * 1.1)));
          return true;
        });
        air.push(...born);
      }
    };
  };

  /* ================= WINTER: snow piles up and gets swept into rolling snowballs ================= */
  const winter = () => {
    const pal = colors(['#efede8']), color = pal[0], COL = 3, MAX = 24, MAXR = 24, n = num(o.count, 90);
    let flakes = [], balls = [], dust = [];
    const tile = document.createElement('canvas'); tile.width = tile.height = 160;    // paper grain
    const g = tile.getContext('2d'); g.fillStyle = color; g.fillRect(0, 0, 160, 160);
    for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(60,64,72,${rnd(0, 0.13)})`; g.fillRect(rnd(0, 160), rnd(0, 160), 1, 1); }
    const grain = x.createPattern(tile, 'repeat');
    const idx = (s, X) => clamp(Math.round((X - s.x) / COL), 0, s.snow.length - 1);
    const top = (s, X) => edge(s, clamp(X - s.x, 0, s.w)) - s.snow[idx(s, X)];
    const add = (s, X, area) => { const i = idx(s, X); for (let k = -3; k <= 3; k++) if (s.snow[i + k] !== undefined) s.snow[i + k] = Math.min(MAX, s.snow[i + k] + area / COL * (4 - Math.abs(k)) / 16); };
    const take = (s, a, b, part) => { let got = 0; for (let i = idx(s, a); i <= idx(s, b); i++) { const d = s.snow[i] * part; s.snow[i] -= d; got += d * COL; } return got; };
    const puff = (X, Y, k, vx = 0) => { for (let i = 0; i < k && dust.length < 260; i++) dust.push({ x: X, y: Y, r: rnd(0.8, 2.6), life: 1, vx: vx * 0.3 + rnd(-65, 65), vy: -rnd(0, 110) }); };
    const grow = (b, area) => { b.r = Math.min(MAXR, Math.sqrt(b.r * b.r + area / Math.PI)); };
    const flake = () => { const d = Math.random(); return { x: rnd(0, W), y: rnd(0, H), r: 0.8 + d * 1.1, v: 25 + d * 55, al: 0.4 + d * 0.55, p: rnd(0, TAU), s: rnd(8, 22), kx: 0, ky: 0 }; };
    return {
      start() { flakes = Array.from({ length: Math.round(W < 640 ? n / 2 : n) }, flake); },
      enter(s) {
        const old = s.snow, k = Math.max(4, Math.ceil(s.w / COL) + 1);
        s.snow = Float32Array.from({ length: k }, (_, i) => old ? old[Math.round(i / (k - 1) * (old.length - 1))] : 12 * (0.75 + 0.25 * Math.sin(i * 0.09) + 0.12 * Math.sin(i * 0.31)));
      },
      move(px, py, X, Y) {
        const dx = X - px, dy = Y - py, dir = Math.sign(dx), a = Math.min(px, X), b = Math.max(px, X);
        if (!dx && !dy) return;
        each(s => {
          if (Y < s.y - MAX - 16 || Y > s.y + 18 || b < s.x || a > s.x + s.w) return;
          if (Math.abs(dx) < Math.abs(dy) * 0.5) { if (take(s, X - 7, X + 7, 0.35) > 12) { puff(X, top(s, X), 3); sfx('snow', 0.2, X); } return; }   // a poke only dents it
          const got = take(s, a - 5, b + 5, 0.85);
          if (got > 6) sfx('snow', got / 160, X);
          let q = balls.find(q => q.s === s && (q.x - px) * dir > -q.r - 6 && (q.x - X) * dir < q.r + 16);
          if (!q && got > 14) { q = { x: X, y: 0, r: 2.5, vx: 0, vy: 0, a: 0, p: rnd(0, TAU), s, sx: s.x }; balls.push(q); if (balls.length > 24) balls.shift(); }
          if (q) {
            if (q.r < MAXR) grow(q, got); else add(s, X + dir * (q.r + 14), got);
            const nx = X + dir * (q.r + 3); if ((nx - q.x) * dir > 0) { q.a += (nx - q.x) / q.r; q.x = nx; }
            q.vx = m.vx * 0.55; if (m.vy < -350) { q.s = null; q.vy = m.vy * 0.6; sfx('toss', 1, X); }          // flick up to throw
          }
          if (got > 25) puff(X, top(s, X) - 3, 2, m.vx);
        });
        for (const q of balls) if (!q.s && Math.hypot(q.x - X, q.y - Y) < q.r + 14) { q.vx = m.vx * 0.7; q.vy = m.vy * 0.7; }
      },
      down(X, Y) { sfx('drop', 1, X); balls.push({ x: X, y: Y, r: rnd(9, 17), vx: rnd(-40, 40), vy: -120, a: 0, p: rnd(0, TAU), s: null }); if (balls.length > 24) balls.shift(); },   // click drops a snowball
      step(dt) {
        each(s => {
          const h = s.snow, k = h.length;
          for (let z = 0; z < 2; z++) for (let i = 0; i < k - 1; i++) { const d = h[i] - h[i + 1], q = d * 0.02 + (Math.abs(d) > 1.3 ? (d - Math.sign(d) * 1.3) * 0.25 : 0); h[i] -= q; h[i + 1] += q; }
          h[0] *= 0.96; h[k - 1] *= 0.96;
        });
        x.fillStyle = color;
        for (const f of flakes) {
          const d = Math.hypot(f.x - m.x, f.y - m.y);
          if (d < 90) { const k = (1 - d / 90) * 5 * dt; f.kx += m.vx * k; f.ky += m.vy * k; }
          f.kx *= Math.exp(-2 * dt); f.ky *= Math.exp(-2 * dt); f.p += dt;
          const py = f.y; f.y += (f.v + f.ky) * dt; f.x += (Math.sin(f.p) * f.s + 0.3 * f.v + f.kx) * dt;
          each(s => { if (f.x < s.x || f.x > s.x + s.w) return; const Y = top(s, f.x); if (py <= Y + 2 && f.y >= Y) { add(s, f.x, f.r * f.r * 36); f.y = H + 99; } });
          if (f.y > H + 5) { f.y = -5; f.x = rnd(0, W); f.kx = f.ky = 0; }
          if (f.x > W + 5) f.x = -5; else if (f.x < -5) f.x = W + 5;
          x.globalAlpha = f.al; oval(f.x, f.y, f.r * 1.5, f.r * 0.85, f.s + f.p * 0.4);
        }
        x.globalAlpha = 1;
        each(s => {
          const h = s.snow, k = h.length, U = i => Math.min(s.w, i * COL);
          x.save(); x.translate(s.x, s.y); x.fillStyle = grain; x.beginPath();
          for (let i = 0; i < k; i++) x.lineTo(U(i), edge(s, U(i)) - s.y - h[i]);
          for (let i = k - 1; i >= 0; i--) x.lineTo(U(i), edge(s, U(i)) - s.y + (3 + 1.6 * Math.sin(i * 0.055 + 1) + 0.9 * Math.sin(i * 0.13)) * Math.min(1, h[i] / 5));
          x.fill(); x.restore();
        });
        balls = balls.filter(b => {
          if (b.s?.gone) b.s = null;
          if (b.s) {                                  // rolling
            const s = b.s; b.x += b.vx * dt + s.x - b.sx; b.sx = s.x; b.a += b.vx * dt / b.r; b.vx *= Math.exp(-1.5 * dt);
            if (Math.abs(b.vx) > 12 && b.r < MAXR) grow(b, take(s, b.x - b.r * 0.5, b.x + b.r * 0.5, 0.3));
            if (b.x < s.x || b.x > s.x + s.w) { b.vx += b.x < s.x ? -25 : 25; b.vy = 0; b.s = null; }
            else b.y = top(s, b.x) - b.r + Math.min(2, b.r * 0.2);
            return true;
          }
          const py = b.y; b.vy += 1300 * dt; b.x += b.vx * dt; b.y += b.vy * dt; b.a += b.vx * dt / b.r;
          each(s => {
            if (b.s || b.vy <= 0 || b.x < s.x || b.x > s.x + s.w) return;
            const Y = top(s, b.x); if (py + b.r > Y + 6 || b.y + b.r < Y) return;
            sfx('thud', b.vy / 1100, b.x); puff(b.x, Y, 6, b.vx); if (b.vy > 260) { b.y = Y - b.r; b.vy *= -0.25; } else { b.s = s; b.sx = s.x; b.vy = 0; }
          });
          if (b.y + b.r > H) { sfx('thud', b.r / 24, b.x); puff(b.x, H - 4, 10 + b.r, b.vx); return false; }
          return b.x > -60 && b.x < W + 60;
        });
        for (let i = 0; i < balls.length; i++) for (let j = i + 1; j < balls.length; j++) {
          const p = balls[i], q = balls[j]; if (!p.s || p.s !== q.s) continue;
          const d = q.x - p.x, min = (p.r + q.r) * 0.96;
          if (Math.abs(d) < min) { const k = (min - Math.abs(d)) / 2 * (d < 0 ? -1 : 1); p.x -= k; q.x += k; p.vx = q.vx = (p.vx + q.vx) / 2; }
        }
        for (const b of balls) {                      // slightly lumpy, so you can see it roll
          x.save(); x.translate(b.x, b.y); x.rotate(b.a); x.fillStyle = grain; x.beginPath();
          for (let i = 0; i < 40; i++) { const a = i / 40 * TAU, r = b.r * (1 + 0.045 * Math.sin(2 * a + b.p) + 0.03 * Math.sin(3 * a + b.p * 2)); x.lineTo(Math.cos(a) * r, Math.sin(a) * r); }
          x.fill(); x.restore();
        }
        x.fillStyle = color;
        dust = dust.filter(p => { p.life -= dt * 1.6; if (p.life <= 0) return false; p.vy += 420 * dt; p.x += p.vx * dt; p.y += p.vy * dt; x.globalAlpha = p.life; oval(p.x, p.y, p.r, p.r); return true; });
        x.globalAlpha = 1;
      }
    };
  };

  /* ---------- engine ---------- */
  const all = { spring, summer, autumn, winter };
  const region = () => { const el = o.in && document.querySelector(o.in); return el ? el.getBoundingClientRect() : { left: 0, top: 0, width: innerWidth, height: innerHeight }; };
  const change = () => {
    R = region(); W = R.width; H = R.height;
    surfaces.clear(); scene = all[wanted]?.() || null;
    x.clearRect(0, 0, innerWidth, innerHeight);
    if (scene) { find(); scene.start(); }
  };
  const size = () => { const d = Math.min(devicePixelRatio || 1, 2); c.width = innerWidth * d; c.height = innerHeight * d; x.setTransform(d, 0, 0, d, 0, 0); };
  const frame = t => {
    requestAnimationFrame(frame);
    const dt = Math.min((t - last) / 1000, 0.033); last = t;
    if (!scene || dt <= 0) return;
    R = region(); W = R.width; H = R.height;
    x.clearRect(0, 0, innerWidth, innerHeight);
    if (R.top > innerHeight || R.top + H < 0) return;  // off screen: rest
    if (t - scan > 1000) { scan = t; find(); }
    for (const [el, s] of surfaces) measure(el, s);
    const k = Math.exp(-7 * dt); m.vx *= k; m.vy *= k;
    x.save(); x.beginPath(); x.rect(R.left, R.top, W, H); x.clip(); x.translate(R.left, R.top);
    scene.step(dt, t); x.restore(); x.globalAlpha = 1;
  };
  const start = () => {
    c = document.createElement('canvas'); c.setAttribute('aria-hidden', 'true');
    c.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:9999';
    document.body.appendChild(c); x = c.getContext('2d');
    size(); ready = true; change();
    addEventListener('resize', size);
    addEventListener('pointermove', e => {
      const X = e.clientX - R.left, Y = e.clientY - R.top, now = performance.now(), gap = now - m.t, fresh = gap > 150;
      const px = fresh ? X : m.x, py = fresh ? Y : m.y, dt = Math.max(0.008, gap / 1000);
      m.vx = fresh ? 0 : clamp((X - px) / dt, -1400, 1400); m.vy = fresh ? 0 : clamp((Y - py) / dt, -1400, 1400);
      m.x = X; m.y = Y; m.t = now;
      if (!fresh && Y < H && !e.target.closest?.('.season-mixer')) scene?.move(px, py, X, Y);
    }, { passive: true });
    /* touch: a finger that starts on the strip above a box plays with it, so flicks up work; anywhere else the page scrolls */
    let hold = false;
    addEventListener('touchstart', e => {
      const q = e.touches[0], X = q.clientX - R.left, Y = q.clientY - R.top; hold = false;
      if (e.touches.length === 1 && !e.target.closest?.('a,button,input,textarea,select,label,.season-mixer')) each(s => { if (X > s.x - 10 && X < s.x + s.w + 10 && Y > s.y - 70 && Y < s.y + 16) hold = true; });
    }, { passive: true });
    addEventListener('touchmove', e => { if (hold && e.cancelable) e.preventDefault(); }, { passive: false });
    addEventListener('pointerdown', e => {
      if (e.target.closest('a,button,input,textarea,select,label,.season-mixer')) return;   // never steal real clicks
      const Y = e.clientY - R.top; if (Y > 0 && Y < H) scene?.down(e.clientX - R.left, Y);
    }, { passive: true });
    requestAnimationFrame(frame);
  };
  document.body ? start() : addEventListener('DOMContentLoaded', start);
})();
