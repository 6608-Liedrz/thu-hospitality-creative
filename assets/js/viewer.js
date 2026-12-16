(() => {
const HEART = window.HEART_MODEL;
const MMPX = 3.7795;
const root = document.getElementById('vw'), stage = document.getElementById('vw-stage'), cam = document.getElementById('vw-cam');
const q = s => root.querySelector(s), qa = s => [...root.querySelectorAll(s)];
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), c01 = v => clamp(v, 0, 1);
const easeIO = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;

/* ---------- models ---------- */
const pocketEl = q('.vw-model[data-model="pocket"]');
const part = (el, n) => el.querySelector(`[data-part="${n}"]`);
const POCKET = {
  el: pocketEl, name: '三摺口袋酬勞袋', p: 1,
  steps: [['攤平', 0], ['摺成口袋', 1 / 3], ['放入鈔票', 2 / 3], ['蓋上封面', 1], ['攤開看尺寸', 0, 'dims']],
  apply(p) {
    const p3r = c01(p * 3), fl = c01(p3r / .4), p3 = c01((p3r - .4) / .6), bill = c01(p * 3 - 1), p1 = c01(p * 3 - 2);
    part(pocketEl, 'flap').style.transform = `rotateX(${-180 * fl}deg) translateZ(.3mm)`;
    part(pocketEl, 'p3').style.transform = `translateZ(.6mm) rotateY(${-180 * (1 - p3)}deg)`;
    part(pocketEl, 'p1').style.transform = `translateZ(1.2mm) rotateY(${180 * (1 - p1)}deg)`;
    const b = part(pocketEl, 'bills');
    b.style.transform = `translateZ(.3mm) translateY(${-90 * (1 - bill)}mm)`; b.style.opacity = c01(bill * 4);
  },
  extent(p) {
    const p3r = c01(p * 3), fl = c01(p3r / .4), p3 = c01((p3r - .4) / .6), p1 = c01(p * 3 - 2);
    return { x0: -118 * (1 - p3), x1: 120 + 118 * (1 - p1), y0: 0, y1: 220 + 14 * (1 - fl) };
  }
};
part(pocketEl, 'p3').style.transformOrigin = '0mm 110mm';
part(pocketEl, 'p1').style.transformOrigin = '120mm 110mm';

const heartEl = q('.vw-model[data-model="heart"]');
function mk(cls, w, h, x, y, origin) {
  const d = document.createElement('div'); d.className = 'piece ' + cls;
  Object.assign(d.style, { width: w + 'mm', height: h + 'mm', left: x + 'mm', top: y + 'mm', transformOrigin: origin });
  d.innerHTML = '<div class="face out"><div class="shade"></div></div><div class="face in"><div class="shade"></div></div>';
  heartEl.appendChild(d); return d;
}
const HP = {
  front: mk('front', 120, 220, 0, 0, '50% 50%'), back: mk('back', 117.8, 220, -117.8, 0, '100% 50%'),
  tab: mk('tab', 20, 220, 120, 0, '0% 50%'), bot: mk('flap bot', 120, 20, 0, 220, '50% 0%'), top: mk('flap topf', 120, 20, 0, -20, '50% 100%')
};
HP.top.style.clipPath = 'polygon(5.83% 0,94.75% 0,100% 100%,0 100%)';
HP.bot.style.clipPath = 'polygon(0 0,100% 0,94.75% 100%,5.83% 100%)';
HP.tab.querySelector('.face.out').style.backgroundImage = `url(${HEART.tab})`;
const HSTEPS = [[0, .22], [.22, .55], [.55, .77], [.77, 1]];
const HEARTM = {
  el: heartEl, name: '心形酬勞袋', p: 1, skin: 'V4',
  steps: [['攤平', 0], ['黏貼條摺入', .22], ['背面翻過來', .55], ['封底', .77], ['封口', 1], ['攤開看尺寸', 0, 'dims']],
  apply(p) {
    const s = HSTEPS.map(([a, b]) => easeIO(c01((p - a) / (b - a)))), e = .35;
    const set = (el, tf, deg) => { el.style.transform = tf; const c = Math.cos(deg * Math.PI / 180); el.querySelectorAll('.shade').forEach(x => x.style.opacity = (.28 * (1 - Math.abs(c))).toFixed(3)); };
    set(HP.tab, `rotateY(${180 * s[0]}deg) translateZ(${e}mm)`, 180 * s[0]);
    set(HP.back, `rotateY(${-180 * s[1]}deg) translateZ(${e * 2.2}mm)`, 180 * s[1]);
    set(HP.bot, `rotateX(${-180 * s[2]}deg) translateZ(${e * 3.2}mm)`, 180 * s[2]);
    set(HP.top, `rotateX(${180 * s[3]}deg) translateZ(${e * 4.2}mm)`, 180 * s[3]);
  },
  extent(p) {
    const s = HSTEPS.map(([a, b]) => c01((p - a) / (b - a)));
    return { x0: -117.8 * (1 - s[1]), x1: 120 + 20 * (1 - s[0]), y0: -20 * (1 - s[3]), y1: 220 + 20 * (1 - s[2]) };
  },
  setSkin(k) {
    const sk = HEART.skins[k]; this.skin = k;
    HP.front.querySelector('.face.out').style.backgroundImage = `url(${sk.front})`;
    HP.back.querySelector('.face.out').style.backgroundImage = `url(${sk.back})`;
    Object.values(HP).forEach(d => d.querySelector('.face.out').style.backgroundColor = sk.ground);
    qa('.vw-sw').forEach(b => b.setAttribute('aria-pressed', b.dataset.skin === k));
    q('#vw-skinname').textContent = sk.name.replace('（v22）', '');
  }
};
const MODELS = { pocket: POCKET, heart: HEARTM };

/* ---------- 尺寸標示（第 5 步）：攤平後疊一層尺寸線，單位 mm ---------- */
function dimLayer(el, box, hs, vs, note) {
  const [x0, y0, w, h] = box, NS = 'http://www.w3.org/2000/svg';
  const g = [];
  const line = (a, b, c, d) => g.push(`<path d="M${a},${b} L${c},${d}"/>`);
  hs.forEach(([a, b, y, label]) => { line(a, y, b, y); line(a, y - 2, a, y + 2); line(b, y - 2, b, y + 2); g.push(`<text x="${(a + b) / 2}" y="${y - 2.2}">${label}</text>`); });
  vs.forEach(([a, b, x, label]) => { line(x, a, x, b); line(x - 2, a, x + 2, a); line(x - 2, b, x + 2, b); g.push(`<text x="${x + 2.6}" y="${(a + b) / 2}" transform="rotate(90 ${x + 2.6} ${(a + b) / 2})">${label}</text>`); });
  g.push(`<text class="note" x="${x0 + w / 2}" y="${y0 + h - 4}">${note}</text>`);
  const svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('class', 'vw-dims'); svg.setAttribute('viewBox', box.join(' ')); svg.setAttribute('aria-hidden', 'true');
  Object.assign(svg.style, { left: x0 + 'mm', top: y0 + 'mm', width: w + 'mm', height: h + 'mm' });
  svg.innerHTML = g.join('');
  el.appendChild(svg);
}
dimLayer(pocketEl, [-140, -32, 410, 292],
  [[-118, 238, -18, '攤平寬 356 mm'], [-118, 0, -7, '118'], [0, 120, -7, '120'], [120, 238, -7, '118']],
  [[0, 220, 247, '220'], [0, 234, 257, '含黏貼片 234']],
  '闔起 120 × 220 mm｜攤平 356 × 234 mm｜四周出血 3 mm');
dimLayer(heartEl, [-140, -52, 312, 312],
  [[-117.8, 140, -36, '攤平寬 257.8 mm'], [-117.8, 0, -26, '背面 117.8'], [0, 120, -26, '正面 120'], [120, 140, -26, '黏貼條 20']],
  [[-20, 240, 156, '攤平高 260 mm'], [0, 220, -126, '220']],
  '闔起 120 × 220 mm｜封口蓋、底蓋各 20 mm｜四周出血 3 mm');
let dimsOn = false;
const DIM_PAD = { x0: -26, x1: 30, y0: -42, y1: 22 };
const extOf = p => { const e = M.extent(p); return dimsOn ? { x0: e.x0 + DIM_PAD.x0, x1: e.x1 + DIM_PAD.x1, y0: e.y0 + DIM_PAD.y0, y1: e.y1 + DIM_PAD.y1 } : e; };
function setDims(on) { dimsOn = on; Object.values(MODELS).forEach(m => m.el.classList.toggle('show-dims', on && m === M)); extT = extOf(M.p); kick(); }
let M = POCKET;

/* ---------- camera state: current (C) eases toward target (T) ---------- */
const HOME = { yaw: -26, pitch: 14, roll: 0, zoom: 1, px: 0, py: 0 };
const VIEWS = { front: { yaw: 0, pitch: 0, roll: 0 }, back: { yaw: 180, pitch: 0, roll: 0 }, angle: { yaw: -30, pitch: 18, roll: 0 } };
const C = { ...HOME }, T = { ...HOME };
let ext = M.extent(M.p), extT = { ...ext };
let mode = 'orbit', spinning = false, inertia = null, fold = null, playing = false, raf = 0, last = 0, interacted = false;

const wrapTo = (cur, target) => cur + ((((target - cur) % 360) + 540) % 360 - 180);
function fitScale() {
  const W = stage.clientWidth, H = stage.clientHeight, w = (ext.x1 - ext.x0) * MMPX, h = (ext.y1 - ext.y0) * MMPX;
  return Math.min(W / (w * 1.18), (H - 90) / (h * 1.16));
}
function draw() {
  const s = fitScale() * C.zoom, cx = (ext.x0 + ext.x1) / 2, cy = (ext.y0 + ext.y1) / 2;
  cam.style.transform = `translate(${C.px}px,${C.py}px) scale(${s}) rotateZ(${C.roll}deg) rotateX(${C.pitch}deg) rotateY(${C.yaw}deg) translate(${-cx}mm,${-cy}mm)`;
  const z = Math.round(C.zoom * 100) + '%';
  q('#vw-zoomval').textContent = z;
}
function kick() { if (!raf) { last = performance.now(); raf = requestAnimationFrame(loop); } }
function loop(now) {
  const dt = Math.min(64, now - last); last = now; let busy = false;
  if (spinning) {
    if (reduce.matches) { spinning.acc = (spinning.acc || 0) + dt; if (spinning.acc > 1400) { spinning.acc = 0; T.yaw += 45; } }
    else T.yaw += dt * 360 / 16000;
    busy = true;
  }
  if (inertia) {
    T.yaw += inertia.vy * dt; T.pitch += inertia.vp * dt;
    const k = Math.exp(-dt / 320); inertia.vy *= k; inertia.vp *= k;
    if (Math.abs(inertia.vy) + Math.abs(inertia.vp) < .004) inertia = null; else busy = true;
  }
  if (fold) {
    const t = c01((now - fold.t0) / fold.dur); M.p = fold.from + (fold.to - fold.from) * easeIO(t); M.apply(M.p); extT = extOf(M.p);
    if (t >= 1) { const done = fold.done; fold = null; done && done(); } else busy = true;
  }
  // ease current toward target (critically damped feel, no overshoot)
  const a = reduce.matches || dragging ? 1 : 1 - Math.exp(-dt / 110);
  for (const k in T) { const d = T[k] - C[k]; if (Math.abs(d) > 1e-3) { C[k] += d * a; busy = true; } else C[k] = T[k]; }
  for (const k in extT) { const d = extT[k] - ext[k]; if (Math.abs(d) > .01) { ext[k] += d * (reduce.matches ? 1 : 1 - Math.exp(-dt / 140)); busy = true; } else ext[k] = extT[k]; }
  draw(); updateViewPressed();
  raf = busy ? requestAnimationFrame(loop) : 0;
}
function updateViewPressed() {
  const n = v => ((v % 360) + 360) % 360;
  qa('[data-view]').forEach(b => { const v = VIEWS[b.dataset.view];
    b.setAttribute('aria-pressed', Math.abs(n(T.yaw) - n(v.yaw)) < .5 && Math.abs(n(T.pitch) - n(v.pitch)) < .5 && Math.abs(n(T.roll) - n(v.roll)) < .5 && !spinning); });
}

/* ---------- actions ---------- */
function stopMotion() { inertia = null; if (spinning) setSpin(false); }
function setSpin(on) { spinning = on ? { acc: 0 } : false; q('[data-act="spin"]').setAttribute('aria-pressed', !!on); kick(); }
function zoomAt(f, sx, sy) {
  const r = stage.getBoundingClientRect(), ox = r.width / 2, oy = r.height * .46;
  const z1 = T.zoom, z2 = clamp(z1 * f, .6, 5);
  if (sx === undefined) { sx = ox; sy = oy; }
  T.px = (sx - ox) - z2 * ((sx - ox) - T.px) / z1; T.py = (sy - oy) - z2 * ((sy - oy) - T.py) / z1;
  if (z2 <= 1.001) { T.px *= z2; T.py *= z2; }
  T.zoom = z2; kick();
}
function view(name) { stopMotion(); const v = VIEWS[name]; T.yaw = wrapTo(C.yaw, v.yaw); T.pitch = wrapTo(C.pitch, v.pitch); T.roll = wrapTo(C.roll, v.roll); kick(); }
function reset() { stopMotion(); T.yaw = wrapTo(C.yaw, HOME.yaw); T.pitch = wrapTo(C.pitch, HOME.pitch); T.roll = wrapTo(C.roll, HOME.roll); T.zoom = 1; T.px = 0; T.py = 0; kick(); }
const ACT = {
  ccw: () => { stopMotion(); T.roll -= 30; }, cw: () => { stopMotion(); T.roll += 30; },
  fwd: () => { stopMotion(); T.pitch -= 30; }, back: () => { stopMotion(); T.pitch += 30; },
  spin: () => setSpin(!spinning), zin: () => zoomAt(1.35), zout: () => zoomAt(1 / 1.35), reset
};
qa('[data-act]').forEach(b => b.addEventListener('click', () => { hideHint(); ACT[b.dataset.act](); kick(); }));
qa('[data-view]').forEach(b => b.addEventListener('click', () => { hideHint(); view(b.dataset.view); }));
qa('[data-mode]').forEach(b => b.addEventListener('click', () => { mode = b.dataset.mode; qa('[data-mode]').forEach(x => x.setAttribute('aria-pressed', x === b)); }));

/* ---------- fold steps ---------- */
function goFold(to, done, idx) {
  markStep(idx === undefined ? M.steps.findIndex(s => !s[2] && Math.abs(s[1] - to) < 1e-3) : idx);
  const from = M.p; if (Math.abs(to - from) < 1e-4) { done && done(); return; }
  const dur = reduce.matches ? 1 : 420 + 900 * Math.abs(to - from);
  fold = { from, to, t0: performance.now(), dur, done }; kick();
}
function markStep(i) {
  qa('.vw-step').forEach((b, j) => b.setAttribute('aria-pressed', j === i));
  if (i >= 0) q('#vw-now').textContent = `${M.name}｜${M.steps[i][0]}`;
}
function buildSteps() {
  const box = q('#vw-steps'); box.innerHTML = '';
  M.steps.forEach(([t, p], i) => {
    const b = document.createElement('button'); b.className = 'vw-step'; b.innerHTML = `<b>${i + 1}</b>${t}`;
    b.addEventListener('click', () => {
      stopPlay(); hideHint();
      const dims = M.steps[i][2] === 'dims';
      setDims(dims);
      if (dims) { stopMotion(); T.zoom = 1; T.px = 0; T.py = 0; view('front'); }
      goFold(p, null, i);
    });
    box.appendChild(b);
  });
  markStep(M.steps.findIndex(s => !s[2] && Math.abs(s[1] - M.p) < 1e-3));
}
function stopPlay() { playing = false; q('#vw-play span').textContent = '播放摺疊'; q('#vw-play svg').innerHTML = '<path d="M4 2.5v11l9-5.5z"/>'; }
q('#vw-play').addEventListener('click', () => {
  hideHint();
  if (playing) { stopPlay(); fold = null; return; }
  playing = true; q('#vw-play span').textContent = '暫停'; q('#vw-play svg').innerHTML = '<path d="M4 3h3v10H4zM9 3h3v10H9z"/>';
  setDims(false);
  const seq = M.steps.filter(st => !st[2]);
  let i = 0;
  const next = () => {
    if (!playing) return;
    if (i >= seq.length) { stopPlay(); return; }
    const p = seq[i++][1];
    goFold(p, () => setTimeout(next, reduce.matches ? 1100 : 450));
  };
  if (M.p > 0) goFold(0, () => setTimeout(next, 350)); else next();
});

/* ---------- product switch ---------- */
function setModel(key, focusTab) {
  if (MODELS[key] === M) return; stopPlay(); fold = null;
  const old = M; M = MODELS[key];
  old.el.hidden = true; setTimeout(() => { if (old !== M) old.el.classList.add('is-gone'); }, reduce.matches ? 0 : 330);
  M.el.classList.remove('is-gone'); requestAnimationFrame(() => { M.el.hidden = false; });
  M.apply(M.p); setDims(false); extT = extOf(M.p);
  qa('.vw-tab').forEach(t => { const on = t.dataset.model === key; t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; if (on && focusTab) t.focus(); });
  q('#vw-skins').hidden = key !== 'heart';
  moveInd(); buildSteps(); kick();
}
function moveInd() {
  const t = q('.vw-tab[aria-selected="true"]'), ind = q('.vw-ind');
  ind.style.transform = `translateX(${t.offsetLeft}px) scaleX(${t.offsetWidth})`;
}
qa('.vw-tab').forEach(t => {
  t.addEventListener('click', () => setModel(t.dataset.model));
  t.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); setModel(t.dataset.model === 'pocket' ? 'heart' : 'pocket', true); } });
});
const swl = q('#vw-skins-list');
Object.entries(HEART.skins).forEach(([k, s]) => {
  const b = document.createElement('button'); b.className = 'vw-sw'; b.dataset.skin = k; b.style.background = s.ground;
  b.setAttribute('aria-label', s.name); b.title = s.name; b.addEventListener('click', () => HEARTM.setSkin(k)); swl.appendChild(b);
});
HEARTM.setSkin('V4');

/* ---------- pointer gestures ---------- */
const pts = new Map(); let dragging = false, gesture = null, hist = [];
function hideHint() { if (!interacted) { interacted = true; q('#vw-hint').classList.add('off'); } }
function rotDelta(dx, dy) { // drag direction follows the screen, even after the model is rolled
  const r = -C.roll * Math.PI / 180, x = dx * Math.cos(r) - dy * Math.sin(r), y = dx * Math.sin(r) + dy * Math.cos(r);
  const flip = Math.cos(C.pitch * Math.PI / 180) < 0 ? -1 : 1;
  return [x * .42 * flip, -y * .42];
}
stage.addEventListener('contextmenu', e => e.preventDefault());
stage.addEventListener('pointerdown', e => {
  if (e.target.closest('.vw-dock')) return;
  stage.setPointerCapture(e.pointerId); hideHint(); stopMotion();
  pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
  dragging = true; hist = [];
  const pan = mode === 'pan' || e.shiftKey || e.button === 2 || e.button === 1;
  gesture = pts.size === 1 ? { kind: pan ? 'pan' : 'orbit' } : twoStart();
  stage.classList.add(gesture.kind === 'pan' ? 'is-pan' : 'is-drag');
});
function twoStart() {
  const [a, b] = [...pts.values()];
  return { kind: 'pinch', d: Math.hypot(b.x - a.x, b.y - a.y), ang: Math.atan2(b.y - a.y, b.x - a.x), mx: (a.x + b.x) / 2, my: (a.y + b.y) / 2 };
}
stage.addEventListener('pointermove', e => {
  if (!pts.has(e.pointerId)) return;
  const p = pts.get(e.pointerId), dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY;
  if (gesture.kind === 'orbit') {
    const [dy_, dp] = rotDelta(dx, dy); T.yaw += dy_; T.pitch += dp;
    hist.push({ t: performance.now(), y: T.yaw, p: T.pitch }); if (hist.length > 8) hist.shift();
  } else if (gesture.kind === 'pan') { T.px += dx; T.py += dy; }
  else if (pts.size === 2) {
    const [a, b] = [...pts.values()], d = Math.hypot(b.x - a.x, b.y - a.y), ang = Math.atan2(b.y - a.y, b.x - a.x), mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
    const r = stage.getBoundingClientRect();
    zoomAt(d / gesture.d, mx - r.left, my - r.top);
    T.roll += (ang - gesture.ang) * 180 / Math.PI; T.px += mx - gesture.mx; T.py += my - gesture.my;
    Object.assign(gesture, { d, ang, mx, my });
  }
  Object.assign(C, T); kick();
});
function endPointer(e) {
  if (!pts.has(e.pointerId)) return; pts.delete(e.pointerId);
  if (pts.size === 1) { gesture = { kind: 'orbit' }; hist = []; return; }
  if (pts.size) return;
  dragging = false; stage.classList.remove('is-drag', 'is-pan');
  if (gesture && gesture.kind === 'orbit' && hist.length > 2 && !reduce.matches) {
    const a = hist[0], b = hist[hist.length - 1], dt = b.t - a.t;
    if (dt > 0 && performance.now() - b.t < 90) { const vy = (b.y - a.y) / dt, vp = (b.p - a.p) / dt; if (Math.abs(vy) + Math.abs(vp) > .03) inertia = { vy: clamp(vy, -1.6, 1.6), vp: clamp(vp, -1.6, 1.6) }; }
  }
  gesture = null; kick();
}
stage.addEventListener('pointerup', endPointer); stage.addEventListener('pointercancel', endPointer);
stage.addEventListener('dblclick', e => {
  if (e.target.closest('.vw-dock')) return; hideHint();
  const r = stage.getBoundingClientRect();
  if (T.zoom < 1.6) zoomAt(2.6 / T.zoom, e.clientX - r.left, e.clientY - r.top); else { T.zoom = 1; T.px = 0; T.py = 0; kick(); }
});
let toast = 0;
stage.addEventListener('wheel', e => {
  if (!(e.ctrlKey || e.metaKey)) { // let the page scroll; explain how to zoom
    const h = q('#vw-hint'); if (!toast) { h.textContent = '按住 Ctrl（Mac：⌘）再滾動可縮放'; h.classList.remove('off'); }
    clearTimeout(toast); toast = setTimeout(() => { h.classList.add('off'); toast = 0; }, 1400); return;
  }
  e.preventDefault(); hideHint(); const r = stage.getBoundingClientRect();
  zoomAt(Math.exp(-e.deltaY * .0025), e.clientX - r.left, e.clientY - r.top);
}, { passive: false });

/* ---------- keyboard (instant, never animated) ---------- */
stage.addEventListener('keydown', e => {
  const k = e.key, map = { ArrowLeft: ['yaw', -15], ArrowRight: ['yaw', 15], ArrowUp: ['pitch', 15], ArrowDown: ['pitch', -15], q: ['roll', -15], Q: ['roll', -15], e: ['roll', 15], E: ['roll', 15] };
  let hit = true; hideHint();
  if (map[k]) { stopMotion(); T[map[k][0]] += map[k][1]; }
  else if (k === '+' || k === '=') zoomAt(1.25); else if (k === '-' || k === '_') zoomAt(.8);
  else if (k === '0') reset(); else if (k === ' ') setSpin(!spinning);
  else hit = false;
  if (hit) { e.preventDefault(); Object.assign(C, T); kick(); }
});

addEventListener('resize', () => { moveInd(); kick(); });
reduce.addEventListener?.('change', kick);
if (matchMedia('(pointer: coarse)').matches) q('#vw-hint').textContent = '單指旋轉・雙指縮放與轉動・點兩下放大';
POCKET.apply(POCKET.p); HEARTM.apply(HEARTM.p); buildSteps(); moveInd(); draw(); kick();
// stop spinning when the viewer leaves the screen
new IntersectionObserver(es => es.forEach(en => { if (!en.isIntersecting && spinning) setSpin(false); })).observe(stage);
})();
