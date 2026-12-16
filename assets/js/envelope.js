/* 酬勞袋頁：捲動摺疊、鈔票遮蔽、明細卡近照 */
(() => {
  const $ = id => document.getElementById(id), MM = 3.7795;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const box = { p2: [0, 0, 120, 220], p3: [0, 0, 118, 220], p1: [0, 0, 120, 220], bills: [4, 59, 74, 160] };
  for (const k in box) { const [x, y, w, h] = box[k]; Object.assign($(k).style, { left: x + 'mm', top: y + 'mm', width: w + 'mm', height: h + 'mm' }); }

  /* 從摺疊模型複製單一面的 SVG */
  const face = sel => { const n = document.querySelector(sel).cloneNode(true); n.querySelectorAll('.num').forEach(e => e.remove()); n.removeAttribute('width'); n.removeAttribute('height'); n.setAttribute('aria-hidden', 'true'); return n; };
  const cov = face('#p1 .front svg'); $('cover').append(cov);
  const card = face('#p3 .front svg'); card.setAttribute('viewBox', '10 60 106 162'); $('detail').append(card);
  const pk = face('#p3 .front svg'); $('pocket').append(pk);
  const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
  g.innerHTML = '<rect x="4" y="59" width="70" height="160" fill="#8DBF9A" fill-opacity=".82" stroke="#1f5c34" stroke-width=".7"/><text x="39" y="140" font-size="7" font-weight="700" fill="#153f24" text-anchor="middle">NT$1000</text>';
  pk.append(g);
  $('slide').addEventListener('input', e => g.setAttribute('transform', `translate(${e.target.value} 0)`));
  $('xray').addEventListener('click', () => { const on = g.style.display === 'none'; g.style.display = on ? '' : 'none'; $('xray').setAttribute('aria-pressed', on); });

  /* 捲動摺疊：四個步驟 */
  const steps = [
    ['一張紙，三頁', '攤平看內側：左頁是口袋頁的背面（下緣是封底黏貼片），中間是底板，右頁是封面內側的謝詞。', 0],
    ['摺：變成口袋', '左頁底邊的黏貼片先摺進去，再把左頁摺向中間黏好，口袋底就封住了，斜邊是口袋口。這一步由印刷廠完成。', .34],
    ['收：放入鈔票', '鈔票直放不對摺，從口袋口滑進去，整張藏在明細卡後面。這也是貴賓打開時看到的跨頁。', .47],
    ['遞：蓋上封面', '三道斜帶露在正面，金額完全收在裡面。', 1]];
  const fold = $('fold');
  const go = s => scrollTo({ top: fold.offsetTop + (fold.offsetHeight - innerHeight) * s[2] + 1, behavior: reduce.matches ? 'auto' : 'smooth' });
  steps.forEach((s, i) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = ['攤平', '摺', '收', '遞'][i]; b.addEventListener('click', () => go(s)); $('dots').append(b); });
  const ease = (t, a, b) => { const k = Math.max(0, Math.min(1, (t - a) / (b - a))); return k * k * (3 - 2 * k); };
  let now = -1, raf = 0;
  function render() {
    raf = 0;
    const t = Math.max(0, Math.min(1, (scrollY - fold.offsetTop) / (fold.offsetHeight - innerHeight)));
    const p3r = ease(t, .08, .32), fl = Math.min(1, p3r / .4), p3 = Math.max(0, (p3r - .4) / .6), bill = ease(t, .38, .6), p1 = ease(t, .68, .92);
    const s = $('stage'), W = s.clientWidth, H = s.clientHeight;
    const wide = 384 - 134 * p3 - 90 * p1;
    const sc = Math.min(W / (wide * MM), H / (252 * MM)) * .94;
    $('world').style.transform = `scale(${sc}) rotateX(${14 - 6 * p1}deg) translate(-60mm,-110mm)`;
    $('p3').style.transformOrigin = '0mm 110mm'; $('p3').style.transform = `translateZ(.6mm) rotateY(${-180 * (1 - p3)}deg)`;
    $('flap').style.transform = `rotateX(${-180 * fl}deg) translateZ(.3mm)`;
    $('p1').style.transformOrigin = '120mm 110mm'; $('p1').style.transform = `translateZ(1.2mm) rotateY(${180 * (1 - p1)}deg)`;
    $('bills').style.transform = `translateZ(.3mm) translateY(${-70 * (1 - bill)}mm)`; $('bills').style.opacity = Math.min(1, bill * 4);
    const i = t < .08 ? 0 : t < .36 ? 1 : t < .66 ? 2 : 3;
    if (i !== now) { now = i; $('title').textContent = steps[i][0]; $('cap').textContent = steps[i][1]; [...$('dots').children].forEach((b, j) => b.setAttribute('aria-pressed', i === j)); }
  }
  const req = () => { if (!raf) raf = requestAnimationFrame(render); };
  addEventListener('scroll', req, { passive: true }); addEventListener('resize', req); render();
})();
