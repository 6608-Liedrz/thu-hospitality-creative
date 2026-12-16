/* 首頁故事版：細側欄標出目前章節、手機進度線、hospes 主客互換 */
(() => {
  const links = [...document.querySelectorAll('.rail a')];
  const rail = document.querySelector('.rail');
  const chapters = links.map(a => document.querySelector(a.getAttribute('href')));
  const tone = el => el.classList.contains('ch-night') ? 'on-night' : el.classList.contains('ch-yellow') ? 'on-yellow'
    : el.classList.contains('ch-paper') ? 'on-paper' : el.classList.contains('ch-dawn') ? 'on-dawn' : '';
  let current = -1;
  const setCurrent = i => {
    if (i === current) return; current = i;
    links.forEach((a, j) => { a.setAttribute('aria-current', i === j ? 'true' : 'false'); a.parentElement.classList.toggle('is-past', j < i); });
    rail.className = 'rail ' + tone(chapters[i]);
  };
  const bar = document.querySelector('.progress span');
  let raf = 0;
  const onScroll = () => {
    raf = 0;
    const mid = innerHeight * 0.4;
    let i = 0;
    chapters.forEach((c, j) => { if (c.getBoundingClientRect().top <= mid) i = j; });
    setCurrent(i);
    if (bar) { const h = document.documentElement; bar.style.transform = `scaleX(${h.scrollTop / Math.max(1, h.scrollHeight - innerHeight)})`; }
  };
  addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(onScroll); }, { passive: true });
  addEventListener('resize', onScroll); onScroll();

  /* 主人＝客人：兩個詞交換位置，同一個字的兩個意思 */
  const swap = document.querySelector('.swap');
  if (swap) {
    const a = swap.querySelector('.a'), b = swap.querySelector('.b');
    const measure = () => swap.style.setProperty('--d', (b.offsetLeft - a.offsetLeft) + 'px');
    measure(); addEventListener('resize', measure);
    new IntersectionObserver(es => es.forEach(e => swap.classList.toggle('is-on', e.isIntersecting)), { threshold: .6 }).observe(swap);
  }
})();
