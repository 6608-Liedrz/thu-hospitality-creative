(() => {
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
  el: pocketEl, name: '三摺口袋酬勞袋', p: 1, tear: 0, hang: 0, cur: 3,
  apply(p) {
    const p3r = c01(p * 3), fl = c01(p3r / .4), p3 = c01((p3r - .4) / .6), bill = c01(p * 3 - 1), p1 = c01(p * 3 - 2);
    part(pocketEl, 'flap').style.transform = `translateZ(.3mm) rotateX(${180 * fl}deg)`;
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
/* 心形款：和三摺口袋同一種三摺結構，但封面鉸鏈在左（心形跨在封面與背面之間的摺線上）、口袋鉸鏈在右 */
const HSKIN = {
  V4: { name: '款待酒紅', ground: '#7C2032', line: '#FDDB5D', mark: '#7C2032', on: '#F5F1E8' },
  V5: { name: '墨炭灰', ground: '#444343', line: '#FDDB5D', mark: '#444343', on: '#F5F1E8' },
  V0: { name: '原版黃', ground: '#FDDB5D', line: '#595757', mark: '#595757', on: '#595757' }
};
const HEARTM = {
  el: heartEl, name: '心形酬勞袋', p: 1, tear: 0, cut2: 0, hang: 0, cur: 3, skin: 'V4',
  apply(p) {
    const p3r = c01(p * 3), fl = c01(p3r / .4), p3 = c01((p3r - .4) / .6), bill = c01(p * 3 - 1), p1 = c01(p * 3 - 2);
    part(heartEl, 'flap').style.transform = `translateZ(.3mm) rotateX(${180 * fl}deg)`;
    part(heartEl, 'p3').style.transform = `translateZ(.6mm) rotateY(${180 * (1 - p3)}deg)`;
    part(heartEl, 'p1').style.transform = `translateZ(1.2mm) rotateY(${-180 * (1 - p1)}deg)`;
    const b = part(heartEl, 'bills');
    const out = c01(this.cut2 / .4);   // 剪掉明細葉之前，鈔票先被客人抽出來
    b.style.transform = `translateZ(.3mm) translateY(${-90 * (1 - bill) - 150 * out}mm)`; b.style.opacity = c01(bill * 4) * (1 - out);
    // 剪下心形：先把兩層心形往左滑出口袋（a），再往前移、把背面那半張攤開成一整顆心（b）
    const torn = this.tear > .001, a = easeIO(c01(this.tear / .45)), bb = easeIO(c01((this.tear - .45) / .55));
    if (torn !== this._torn) { this._torn = torn; setHole(torn); }
    HC.card.style.transform = `translate3d(${-TEAR_X * a}mm,${-4 * bb}mm,${18 * bb}mm)`;
    HC.left.style.transform = `translateZ(-.15mm) rotateY(${180 * bb}deg)`;
    // 剪掉明細：口袋面（第 5 面）上心形與明細框的聯集被剪掉，那一塊往下掉、淡出
    const c2 = easeIO(c01((this.cut2 - .3) / .7)), on2 = this.cut2 > .001;
    if (on2 !== this._cut2) { this._cut2 = on2; setHole2(on2); }
    HC.dcard.style.transform = `translate3d(0,${46 * c2}mm,${22 * c2}mm) rotateX(${-14 * c2}deg)`;
    HC.dcard.style.opacity = 1 - c01((c2 - .55) / .45);
    // 掛上衣櫃桿：桿子沿 z 軸穿過心形缺口，停在缺口最高點
    const h = easeIO(this.hang);
    HC.rod.style.transform = `translate3d(${ROD.x}mm,${ROD.y}mm,${160 * (1 - h)}mm)`;
    HC.rodParts.forEach(e => { e.style.opacity = c01(this.hang * 3); });
    HC.rod.style.visibility = this.hang > .001 ? 'visible' : 'hidden';
  },
  extent(p) {
    const p3r = c01(p * 3), p3 = c01((p3r - .4) / .6), fl = c01(p3r / .4), p1 = c01(p * 3 - 2);
    const a = easeIO(c01(this.tear / .45)), bb = easeIO(c01((this.tear - .45) / .55));
    const x0 = -120 * (1 - p1), cx = -TEAR_X * a + Math.min(0, 94 * Math.cos(Math.PI * bb));
    return { x0: this.tear > .001 ? Math.min(x0, cx - 4) : x0, x1: 120 + 118 * (1 - p3), y0: -52 * easeIO(this.hang), y1: 220 + 14 * (1 - fl) + 36 * easeIO(c01((this.cut2 - .3) / .7)) };
  },
  setSkin(k) {
    const sk = HSKIN[k]; this.skin = k;
    [['--cz-ground', sk.ground], ['--cz-line', sk.line], ['--cz-mark', sk.mark], ['--cz-on-ground', sk.on]].forEach(([n, v]) => heartEl.style.setProperty(n, v));
    qa('.vw-sw').forEach(b => b.setAttribute('aria-pressed', b.dataset.skin === k));
    q('#vw-skinname').textContent = sk.name;
  }
};
part(heartEl, 'p3').style.transformOrigin = '118mm 98.5mm';
part(heartEl, 'p1').style.transformOrigin = '0mm 110mm';

/* ---------- 心形剪裁：剪下的卡片、封面與背面的缺口、衣櫃桿 ---------- */
const TEAR_X = 104;
const HPTS = (() => { const n = (document.getElementById('h3-heart').getAttribute('d').match(/-?\d+(?:\.\d+)?/g) || []).map(Number), o = [];
  for (let i = 0; i + 1 < n.length; i += 2) o.push([n[i], n[i + 1]]); return o; })();
// 衣櫃桿停在缺口最高點（右半邊心形的頂端）
const ROD = (() => { let t = [52, 23]; HPTS.forEach(([x, y]) => { if (x > 0 && y < t[1]) t = [x, y]; }); return { x: t[0], y: t[1] + 4 }; })();
const hpath = mirror => 'M' + HPTS.map(([x, y]) => `${((mirror ? 120 - x : x) * MMPX).toFixed(1)},${(y * MMPX).toFixed(1)}`).join('L') + 'Z';
const H_IN = hpath(false), H_MI = hpath(true), RECT = `M0,0H${(120 * MMPX).toFixed(1)}V${(220 * MMPX).toFixed(1)}H0Z`;
// 正面那一面用心形原座標；背面那一面是鏡射（面板背面在本地座標裡左右相反）
const faceOf = (el, side) => el.querySelector(`.face.${side}`);
const HOLES = [['p1', 'front', H_IN], ['p1', 'back', H_MI], ['p2', 'front', H_IN], ['p2', 'back', H_MI]].map(([pt, sd, d]) => [faceOf(part(heartEl, pt), sd), d]);
function setHole(on) {
  HOLES.forEach(([f, d]) => { f.style.clipPath = on ? `path(evenodd,'${RECT}${d}')` : ''; });
  HC.card.style.visibility = on ? 'visible' : 'hidden';
}
const P3 = part(heartEl, 'p3'), HOLE_F = P3.dataset.holeF, HOLE_B = P3.dataset.holeB, RECT3 = `M0,0H${(118 * MMPX).toFixed(1)}V${(197 * MMPX).toFixed(1)}H0Z`;
function setHole2(on) {
  [['front', HOLE_F], ['back', HOLE_B]].forEach(([sd, d]) => { faceOf(P3, sd).style.clipPath = on ? `path(evenodd,'${RECT3}${d}')` : ''; });
  HC.dcard.style.visibility = on ? 'visible' : 'hidden';
}
const HC = (() => {
  const card = document.createElement('div'); card.className = 'piece'; card.dataset.part = 'hcard';
  card.style.cssText = 'left:0;top:0;width:0;height:0;visibility:hidden';
  const clone = (pt, tag) => {
    const c = part(heartEl, pt).cloneNode(true); c.dataset.part = tag; c.style.left = '0mm'; c.style.top = '0mm';
    c.querySelectorAll('clipPath[id]').forEach(cp => { const id = cp.id, nid = id + '-' + tag; cp.id = nid;
      c.querySelectorAll(`[clip-path="url(#${id})"]`).forEach(g => g.setAttribute('clip-path', `url(#${nid})`)); });
    faceOf(c, 'front').style.clipPath = `path('${H_IN}')`; faceOf(c, 'back').style.clipPath = `path('${H_MI}')`;
    return c;
  };
  const right = clone('p1', 'hcard-r'), left = clone('p2', 'hcard-l');
  right.style.transformOrigin = '0mm 110mm'; right.style.transform = 'translateZ(1.35mm)';
  left.style.transformOrigin = '0mm 110mm';
  card.append(left, right); heartEl.appendChild(card);
  const rod = document.createElement('div'); rod.className = 'piece vw-rod'; rod.dataset.part = 'rod'; rod.setAttribute('aria-hidden', 'true');
  rod.style.cssText = 'left:0;top:0;width:0;height:0;visibility:hidden';
  rod.innerHTML = '<i class="r1"></i><i class="r2"></i><i class="cap"></i>';
  heartEl.appendChild(rod);
  const dcard = P3.cloneNode(true); dcard.dataset.part = 'dcard'; dcard.style.visibility = 'hidden'; dcard.style.transform = '';
  faceOf(dcard, 'front').style.clipPath = `path('${HOLE_F}')`; faceOf(dcard, 'back').style.clipPath = `path('${HOLE_B}')`;
  heartEl.appendChild(dcard);
  return { card, right, left, rod, rodParts: [...rod.children], dcard };
})();
const MODELS = { pocket: POCKET, heart: HEARTM };

/* ---------- 尺寸標示（尺寸開關）：攤平後疊一層尺寸線，單位 mm ---------- */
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
dimLayer(heartEl, [-140, -32, 410, 292],
  [[-120, 238, -18, '攤平寬 358 mm'], [-120, 0, -7, '120'], [0, 120, -7, '120'], [120, 238, -7, '118']],
  [[0, 220, 247, '220'], [0, 234, 257, '含黏貼片 234'], [23, 220, 228, '口袋 197']],
  '闔起 120 × 220 mm｜攤平 358 × 234 mm｜四周出血 3 mm');
let dimsOn = false;
const DIM_PAD = { x0: -26, x1: 30, y0: -42, y1: 22 };
const extOf = p => { const e = M.extent(p); return dimsOn ? { x0: e.x0 + DIM_PAD.x0, x1: e.x1 + DIM_PAD.x1, y0: e.y0 + DIM_PAD.y0, y1: e.y1 + DIM_PAD.y1 } : e; };
function setDims(on) { dimsOn = on; Object.values(MODELS).forEach(m => m.el.classList.toggle('show-dims', on && m === M)); const b = q('#vw-dims'); if (b) b.setAttribute('aria-pressed', on); extT = extOf(M.p); kick(); }
let M = POCKET;

/* ---------- camera state: current (C) eases toward target (T) ---------- */
const HOME = { yaw: -26, pitch: 14, roll: 0, zoom: 1, px: 0, py: 0 };
const VIEWS = { front: { yaw: 0, pitch: 0, roll: 0 }, back: { yaw: 180, pitch: 0, roll: 0 }, angle: { yaw: -30, pitch: 18, roll: 0 }, hang: { yaw: -52, pitch: 10, roll: 0 } };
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
    const t = c01((now - fold.t0) / fold.dur); M[fold.key] = fold.from + (fold.to - fold.from) * (fold.key === 'p' ? easeIO(t) : t); M.apply(M.p); extT = extOf(M.p); syncRestore();
    if (t >= 1) { const done = fold.done; fold = null; done && done(); if (fold) busy = true; } else busy = true;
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

/* ---------- 使用步驟：系辦準備（1–4）→ 貴賓收到後（5–6）；尺寸是另外的開關 ---------- */
const GROUPS = ['系辦準備', '貴賓收到後'];
function animTo(key, to, done, ms) {
  const from = M[key]; if (Math.abs(to - from) < 1e-4) { done && done(); return; }
  const dur = reduce.matches ? 1 : (ms || 420 + 900 * Math.abs(to - from));
  fold = { key, from, to, t0: performance.now(), dur, done }; kick();
}
// 復原：先拿掉衣櫃桿，再放回心形，最後放回明細葉
function restore(done) {
  if (M.hang > 1e-3) animTo('hang', 0, () => restore(done), 700);
  else if (M.tear > 1e-3) animTo('tear', 0, () => restore(done), 1300);
  else if (M.cut2 > 1e-3) animTo('cut2', 0, done, 1000);
  else done && done();
}
const foldTo = p => done => restore(() => animTo('p', p, done));
// 第一刀：打開封面、抽出鈔票，把整張明細葉剪掉（只剪口袋面）
function cutOut(done) {
  const go = () => animTo('p', 2 / 3, () => { view('front'); animTo('cut2', 1, done, 1500); });
  if (M.hang > 1e-3) animTo('hang', 0, () => cutOut(done), 700);
  else if (M.tear > 1e-3) animTo('tear', 0, () => cutOut(done), 1300);
  else go();
}
// 第二刀：闔上封面，沿心形剪下
function tearOut(done) {
  if (M.hang > 1e-3) { animTo('hang', 0, () => tearOut(done), 700); return; }
  const go = () => animTo('p', 1, () => animTo('tear', 1, done, 1900));
  if (M.cut2 < 1 - 1e-3) cutOut(go); else go();
}
function hangUp(done) { tearOut(() => { view('hang'); animTo('hang', 1, done, 1200); }); }
const PREP = [['攤平', foldTo(0)], ['摺成口袋', foldTo(1 / 3)], ['放入鈔票', foldTo(2 / 3)], ['蓋上封面', foldTo(1)]].map(([t, run]) => ({ t, g: 0, run }));
POCKET.steps = [...PREP, { t: '打開封面', g: 1, run: foldTo(2 / 3) }];
HEARTM.steps = [...PREP, { t: '剪掉明細葉', g: 1, run: cutOut }, { t: '剪下心形', g: 1, run: tearOut }, { t: '掛上衣櫃桿', g: 1, run: hangUp }];

function markStep(i) {
  M.cur = i;
  qa('.vw-step').forEach((b, j) => b.setAttribute('aria-pressed', j === i));
  if (i >= 0) { const st = M.steps[i]; q('#vw-now').textContent = `${M.name}｜${GROUPS[st.g]}：${st.t}`; }
}
function syncRestore() {
  const b = q('#vw-restore'); if (!b) return;
  const show = M === HEARTM && (HEARTM.tear > 1e-3 || HEARTM.cut2 > 1e-3);
  if (b.hidden === show) b.hidden = !show;
}
function runStep(i, done) { markStep(i); M.steps[i].run(done); }
function buildSteps() {
  const box = q('#vw-steps'); box.innerHTML = '';
  GROUPS.forEach((name, g) => {
    if (g) box.insertAdjacentHTML('beforeend', '<span class="vw-gsep" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M6 3.5 10.5 8 6 12.5"/></svg></span>');
    const grp = document.createElement('div'); grp.className = 'vw-group'; grp.setAttribute('role', 'group'); grp.setAttribute('aria-label', name);
    grp.innerHTML = `<span class="vw-gcap">${name}</span><div class="vw-grow"></div>`;
    const row = grp.lastChild;
    M.steps.forEach((st, i) => {
      if (st.g !== g) return;
      const b = document.createElement('button'); b.className = 'vw-step'; b.innerHTML = `<b>${i + 1}</b>${st.t}`;
      b.addEventListener('click', () => { stopPlay(); hideHint(); setDims(false); runStep(i); });
      row.appendChild(b);
    });
    box.appendChild(grp);
  });
  markStep(M.cur); syncRestore();
}
q('#vw-restore').addEventListener('click', () => { stopPlay(); hideHint(); setDims(false); markStep(3); restore(); });
q('#vw-dims').addEventListener('click', () => {
  stopPlay(); hideHint();
  if (dimsOn) { setDims(false); return; }
  setDims(true); stopMotion(); T.zoom = 1; T.px = 0; T.py = 0; view('front'); markStep(0); q('#vw-now').textContent = `${M.name}｜攤開看尺寸`;
  restore(() => animTo('p', 0));
});
function stopPlay() { playing = false; q('#vw-play span').textContent = '播放全程'; q('#vw-play svg').innerHTML = '<path d="M4 2.5v11l9-5.5z"/>'; }
q('#vw-play').addEventListener('click', () => {
  hideHint();
  if (playing) { stopPlay(); fold = null; return; }
  playing = true; q('#vw-play span').textContent = '暫停'; q('#vw-play svg').innerHTML = '<path d="M4 3h3v10H4zM9 3h3v10H9z"/>';
  setDims(false);
  let i = 0;
  const pause = () => reduce.matches ? 1100 : 500;
  const next = () => {
    if (!playing) return;
    if (i >= M.steps.length) { stopPlay(); return; }
    runStep(i++, () => setTimeout(next, pause()));
  };
  markStep(0);
  restore(() => { if (M.p > 1e-3) animTo('p', 0, () => setTimeout(next, 350)); else next(); });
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
Object.entries(HSKIN).forEach(([k, s]) => {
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
  if (e.target.closest('.vw-dock, .vw-restore')) return;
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
