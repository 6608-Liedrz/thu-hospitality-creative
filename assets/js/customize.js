/* 訂製配色：換色、對比檢查、規格單。配色只存在網址的 # 後面，不用 Cookie、不存進瀏覽器。 */
(() => {
  const CREAM = '#F5F1E8', INK = '#1D2B4A', LOGO_Y = '#FDDB5D';
  const MODELS = {
    1: {
      name: '版本一・三摺口袋',
      views: [['a', '正面'], ['b', '打開']],
      parts: [
        { key: 'body', name: '外層', hint: '封面與內頁的滿版底色', custom: true, def: '0066A1',
          options: [['東海藍', '0066A1'], ['款待酒紅', '7C2032'], ['墨炭灰', '444343'], ['相思綠', '3E5B45'], ['夜幕藍', '1D2B4A'], ['大地棕', '6B4A33']] },
        { key: 'card', name: '明細卡', hint: '寫金額的那張卡', def: 'F5F1E8',
          options: [['奶油', 'F5F1E8'], ['純白', 'FFFFFF'], ['米黃', 'EFE4CC'], ['淺灰', 'E9E7E3']] },
        { key: 'tex', name: '底紋', hint: '外層上的細格紋', def: '1', kind: 'text',
          options: [['細格紋', '1'], ['素面', '0']] },
      ],
    },
    2: {
      name: '版本二・心形',
      views: [['a', '正面'], ['b', '背面']],
      parts: [
        { key: 'ground', name: '底色', hint: '信封的滿版顏色，大肚山會跟著變', custom: true, def: '7C2032',
          options: [['款待酒紅', '7C2032'], ['墨炭灰', '444343'], ['原版黃', 'FDDB5D'], ['東海藍', '0066A1'], ['相思綠', '3E5B45'], ['夜幕藍', '1D2B4A']] },
        { key: 'line', name: '線稿色', hint: '相思手、路思義教堂與直式文字', def: 'FDDB5D',
          options: [['系徽黃', 'FDDB5D'], ['奶油', 'F5F1E8'], ['系徽深灰', '595757'], ['純白', 'FFFFFF']] },
      ],
    },
  };

  /* ---------- 顏色計算 ---------- */
  const rgb = h => [0, 2, 4].map(i => parseInt(h.replace('#', '').slice(i, i + 2), 16));
  const hex = a => '#' + a.map(v => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('').toUpperCase();
  const lum = h => { const c = rgb(h).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  const mix = (a, b, t) => hex(rgb(a).map((v, i) => v + (rgb(b)[i] - v) * t));
  const fmt = r => (Math.floor(r * 10) / 10).toFixed(1);
  /* 兩色太像：明度接近，色相也接近（只看明度會誤判粉紅和黃色） */
  const near = (a, b) => ratio(a, b) < 1.4 && Math.hypot(...rgb(a).map((v, i) => v - rgb(b)[i])) < 110;
  const isHex = s => /^[0-9a-f]{6}$/i.test(s || '');

  /* ---------- 狀態：網址 # 後面 ---------- */
  const $ = s => document.querySelector(s);
  const form = $('#cz-form'), partsBox = $('#cz-parts'), page = document.body;
  let state = { v: '1' }, view = 'a';

  function defaults(v) { const s = { v }; MODELS[v].parts.forEach(p => { s[p.key] = p.def; }); return s; }
  function readHash() {
    const q = new URLSearchParams(location.hash.slice(1));
    const v = MODELS[q.get('v')] ? q.get('v') : '1';
    const s = defaults(v);
    MODELS[v].parts.forEach(p => {
      const val = q.get(p.key);
      if (p.kind === 'text' ? p.options.some(o => o[1] === val) : isHex(val)) s[p.key] = val.toUpperCase();
    });
    return s;
  }
  function writeHash() {
    const q = new URLSearchParams();
    Object.entries(state).forEach(([k, val]) => q.set(k, val));
    history.replaceState(null, '', '#' + q.toString());
  }

  /* ---------- 選項介面 ---------- */
  function nameOf(p, val) { const o = p.options.find(o => o[1] === val); return o ? o[0] : '自訂'; }
  function renderParts() {
    const m = MODELS[state.v];
    partsBox.innerHTML = '';
    m.parts.forEach(p => {
      const fs = document.createElement('fieldset');
      fs.className = 'cz-part' + (p.kind === 'text' ? ' is-text' : '');
      fs.innerHTML = `<legend>${p.name}<small>${p.hint}</small><output data-name="${p.key}"></output></legend><div class="cz-swatches"></div>`;
      const box = fs.querySelector('.cz-swatches');
      p.options.forEach(([label, val]) => {
        const id = `o-${p.key}-${val}`;
        box.insertAdjacentHTML('beforeend', p.kind === 'text'
          ? `<label class="cz-pill"><input type="radio" name="${p.key}" value="${val}" id="${id}"><span>${label}</span></label>`
          : `<label class="cz-sw" title="${label}"><input type="radio" name="${p.key}" value="${val}" id="${id}"><span class="dot" style="--c:#${val}"></span><span class="vh">${label}</span></label>`);
      });
      if (p.custom) {
        box.insertAdjacentHTML('beforeend', `<label class="cz-sw cz-custom" title="自訂顏色"><input type="radio" name="${p.key}" value="custom"><span class="dot"></span><span class="vh">自訂顏色</span></label><label class="cz-picker"><span>自訂</span><input type="color" data-for="${p.key}" aria-label="${p.name}的自訂顏色"></label>`);
      }
      partsBox.appendChild(fs);
    });
    syncInputs();
  }
  function syncInputs() {
    const m = MODELS[state.v];
    form.querySelector(`input[name="v"][value="${state.v}"]`).checked = true;
    m.parts.forEach(p => {
      const val = state[p.key];
      const hit = form.querySelector(`input[name="${p.key}"][value="${val}"]`);
      if (hit) hit.checked = true;
      else form.querySelector(`input[name="${p.key}"][value="custom"]`).checked = true;
      const picker = form.querySelector(`input[type="color"][data-for="${p.key}"]`);
      if (picker) { picker.value = '#' + (p.kind === 'text' ? '000000' : val).toLowerCase(); picker.closest('.cz-picker').previousElementSibling.querySelector('.dot').style.setProperty('--c', '#' + val); }
      form.querySelector(`output[data-name="${p.key}"]`).textContent = nameOf(p, val);
    });
  }

  /* ---------- 套用顏色與檢查 ---------- */
  function apply() {
    const st = page.style, notes = [];
    if (state.v === '1') {
      const body = '#' + state.body, card = '#' + state.card;
      const rc = ratio(CREAM, body), ri = ratio(INK, body);
      const onBody = rc >= 4.5 || rc >= ri ? CREAM : INK;
      const rOn = Math.max(rc, ri);
      const light = lum(body) > .35;
      st.setProperty('--cz-body', body);
      st.setProperty('--cz-on-body', onBody);
      st.setProperty('--cz-grid', state.tex === '0' ? body : light ? mix(body, '#000000', .08) : mix(body, '#FFFFFF', .16));
      st.setProperty('--cz-card', card);
      st.setProperty('--cz-accent', ratio(body, card) >= 4.5 ? body : INK);
      if (rOn < 4.5) notes.push(['warn', `封面文字對外層只有 ${fmt(rOn)}:1，不容易閱讀。建議換深一點或淺一點的外層顏色。`]);
      else if (onBody === INK) notes.push(['info', `外層偏淺，封面文字自動改成深藍色，對比 ${fmt(ri)}:1，印出來看得清楚。`]);
      else notes.push(['ok', `封面文字對外層 ${fmt(rOn)}:1，印出來看得清楚。`]);
      if (near(body, LOGO_Y)) notes.push(['warn', '外層和系徽黃太接近，封面上的黃圓會看不出來。']);
      if (near(body, card)) notes.push(['warn', '明細卡和外層顏色太接近，卡片的邊界會不明顯。']);
    } else {
      const g = '#' + state.ground, l = '#' + state.line;
      st.setProperty('--cz-ground', g);
      st.setProperty('--cz-line', l);
      st.setProperty('--cz-mark', ratio(g, CREAM) >= 3 ? g : (ratio(l, CREAM) >= 3 ? l : '#595757'));
      const r = ratio(g, l);
      if (r >= 7) notes.push(['ok', `線稿對底色 ${fmt(r)}:1，0.6 mm 的細線也清楚。`]);
      else if (r >= 4.5) notes.push(['info', `線稿對底色 ${fmt(r)}:1，看得到，但細線建議 7:1 以上。`]);
      else {
        const best = MODELS[2].parts[1].options.map(o => [o, ratio(g, '#' + o[1])]).sort((a, b) => b[1] - a[1])[0];
        notes.push(['warn', `線稿對底色只有 ${fmt(r)}:1，細線會糊掉。`, best[0]]);
      }
      if (near(g, CREAM)) notes.push(['warn', '底色太淺，奶油色的心形會和底色混在一起。']);
    }
    renderCheck(notes);
    renderSheet();
  }
  function renderCheck(notes) {
    const box = $('#cz-check');
    box.innerHTML = '';
    notes.forEach(([kind, text, fix]) => {
      const p = document.createElement('p');
      p.className = 'cz-note is-' + kind;
      p.textContent = text;
      if (fix) {
        const b = document.createElement('button');
        b.type = 'button'; b.className = 'cz-fix'; b.textContent = `改用${fix[0]}`;
        b.addEventListener('click', () => { state.line = fix[1]; syncInputs(); update(); });
        p.append(' ', b);
      }
      box.appendChild(p);
    });
  }
  function renderSheet() {
    const m = MODELS[state.v];
    const rows = [`<tr><th scope="row">款式</th><td colspan="2">${m.name}</td></tr>`];
    m.parts.forEach(p => {
      const val = state[p.key];
      rows.push(p.kind === 'text'
        ? `<tr><th scope="row">${p.name}</th><td colspan="2">${nameOf(p, val)}</td></tr>`
        : `<tr><th scope="row">${p.name}</th><td><span class="chip" style="--c:#${val}"></span>${nameOf(p, val)}</td><td class="num-tab">#${val}</td></tr>`);
    });
    if (state.v === '1') rows.push(`<tr><th scope="row">封面文字</th><td colspan="2">${getComputedStyle(page).getPropertyValue('--cz-on-body').trim().toUpperCase() === CREAM ? '奶油色' : '深藍色（自動）'}</td></tr>`);
    $('#cz-rows').innerHTML = rows.join('');
  }

  /* ---------- 預覽角度 ---------- */
  function showView() {
    const m = MODELS[state.v];
    document.querySelectorAll('.cz-views button').forEach((b, i) => {
      b.textContent = m.views[i][1];
      b.setAttribute('aria-pressed', String(b.dataset.view === view));
    });
    document.querySelectorAll('.cz-art-wrap').forEach(w => { w.hidden = w.dataset.for !== state.v + view; });
  }

  function update() { writeHash(); apply(); showView(); }

  /* ---------- 事件 ---------- */
  form.addEventListener('change', e => {
    const t = e.target;
    if (t.name === 'v') { state = defaults(t.value); view = 'a'; renderParts(); update(); return; }
    if (t.type === 'radio') {
      if (t.value === 'custom') { form.querySelector(`input[type="color"][data-for="${t.name}"]`).click(); return; }
      state[t.name] = t.value; syncInputs(); update();
    }
  });
  form.addEventListener('input', e => {
    const t = e.target;
    if (t.type === 'color') { state[t.dataset.for] = t.value.slice(1).toUpperCase(); syncInputs(); update(); }
  });
  document.querySelectorAll('.cz-views button').forEach(b => b.addEventListener('click', () => { view = b.dataset.view; showView(); }));
  const status = $('#cz-status');
  $('#cz-copy').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(location.href); status.textContent = '已複製連結。傳給系辦，對方打開就是同一組配色。'; }
    catch { status.textContent = '沒辦法自動複製，請直接複製網址列的網址。'; }
  });
  $('#cz-print').addEventListener('click', () => window.print());
  $('#cz-reset').addEventListener('click', () => { state = defaults(state.v); syncInputs(); update(); status.textContent = '已恢復原版配色。'; });
  window.addEventListener('hashchange', () => { const s = readHash(); if (s.v !== state.v) { state = s; renderParts(); } else { state = s; syncInputs(); } apply(); showView(); });

  state = readHash();
  renderParts();
  update();
})();
