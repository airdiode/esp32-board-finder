import { loadI18n, t } from './i18n.js';
import { $, $$, setBoardNames, showToast, debounce, copyText, escapeHtml, icon } from './ui.js';
import { stateWithModules } from './modules.js';

const SORTS = ['recommended', 'price_asc', 'price_desc', 'features', 'gpio', 'flash', 'year', 'brand'];
const SHAPES = ['rect', 'square', 'circle'];
const DTYPES = ['oled', 'tft', 'eink', 'lcd', 'none'];
const normalize = (s) => String(s || '').toLowerCase().replace(/[\s\-_/]+/g, '');
const dtypeLabel = (s) => (s === 'none' ? t('enum.dtype_none') : t('enum.' + s));

export async function init() {
  await loadI18n();
  const raw = $('#app-index')?.textContent;
  if (!raw) return;
  const index = JSON.parse(raw);
  const keys = index.keys;
  const boards = index.boards;
  for (const b of boards) {
    const raw = atob(b.on);
    b.on = [];
    for (let i = 0; i < keys.length; i++) {
      const byte = raw.charCodeAt(i >> 2);
      const v = (byte >> (6 - 2 * (i & 3))) & 3;
      b.on.push(v === 2 ? -1 : v);
    }
  }
  const brandNames = index.brands || {};
  const byId = new Map(boards.map((b) => [b.id, b]));
  const grid = $('[data-card-grid]');
  const cards = $$('.card', grid);
  const cardById = new Map(cards.map((c) => [c.dataset.id, c]));
  setBoardNames(new Map(cards.map((c) => [c.dataset.id, $('.card-title a', c)?.textContent || c.dataset.id])));

  const el = {
    count: $('[data-result-count]'), sub: $('[data-result-sub]'),
    active: $('[data-active-filters]'), empty: $('[data-empty]'),
    suggestion: $('[data-empty-suggestion]'), emptyRemove: $('[data-empty-remove]'),
    unknown: $('[data-unknown-group]'), unknownList: $('[data-unknown-list]'),
    unknownCount: $('[data-unknown-count]'), unknownHead: $('[data-unknown-toggle]'),
    modsHint: $('[data-mods-hint]'), search: $('[data-search-input]'),
    sort: $('[data-sort]'), mods: $('[data-mods-toggle]'),
  };

  const state = {
    f: new Set(), mods: false, brand: new Set(), soc: new Set(), shape: new Set(), dtype: new Set(),
    price: null, size: null, temp: false, active: false, fresh: false, modules: false,
    strict: false, q: '', sort: 'recommended', scenario: '',
  };

  let invalid = false;
  const params = new URLSearchParams(location.search);
  if (params.has('f')) {
    for (const k of params.get('f').split(',').filter(Boolean)) {
      if (keys.includes(k)) state.f.add(k); else invalid = true;
    }
  }
  state.mods = params.get('mods') === '1';
  if (params.has('brand')) params.get('brand').split(',').forEach((x) => x && state.brand.add(x));
  if (params.has('soc')) params.get('soc').split(',').forEach((x) => x && state.soc.add(x));
  if (params.has('shape')) params.get('shape').split(',').forEach((x) => {
    if (SHAPES.includes(x)) state.shape.add(x); else invalid = true;
  });
  if (params.has('dtype')) params.get('dtype').split(',').forEach((x) => {
    if (DTYPES.includes(x)) state.dtype.add(x); else invalid = true;
  });
  if (params.has('scenario') && (index.scenarios || []).some((x) => x.id === params.get('scenario'))) state.scenario = params.get('scenario');
  if (params.get('price')) state.price = Number(params.get('price')) || null;
  if (params.get('size')) state.size = Number(params.get('size')) || null;
  state.temp = params.get('temp') === 'industrial';
  state.active = params.get('active') === '1';
  state.fresh = params.get('new') === '1';
  state.modules = params.get('type') === 'module';
  state.strict = params.get('strict') === '1';
  state.q = params.get('q') || '';
  if (SORTS.includes(params.get('sort'))) state.sort = params.get('sort');

  function stateOf(b, key) {
    const on = b.on[keys.indexOf(key)];
    if (on === 1) return 1;
    if ((b.m || []).includes(key)) return 2;
    return on;
  }

  function hydrateFeatureIcons() {
    const icons = index.icons || [];
    for (const card of cards) {
      const b = byId.get(card.dataset.id);
      const box = $('.ficons', card);
      if (!b || !box) continue;
      box.innerHTML = icons.map((k) => {
        const st = stateOf(b, k);
        const cls = { 1: 'on', 2: 'mod', 0: 'off', '-1': 'unknown' }[st];
        const word = t({ 1: 'a11y.onboard', 2: 'a11y.module', 0: 'a11y.none', '-1': 'a11y.unknown' }[st]);
        return `<button class="fbtn ${cls}" data-f="${k}" aria-label="${escapeHtml(t('features.' + k + '.name') + ' ' + word)}">${icon(k)}</button>`;
      }).join('');
    }
  }

  function otherMatch(b) {
    if (state.brand.size && !state.brand.has(b.b)) return false;
    if (state.soc.size && !state.soc.has(b.s)) return false;
    if (state.shape.size && !state.shape.has(b.sh)) return false;
    if (state.dtype.size && !state.dtype.has(b.dt)) return false;
    if (state.price != null && (b.p == null || b.p > state.price)) return false;
    if (state.size != null && (b.z == null || b.z > state.size)) return false;
    if (state.temp && !(b.temp && (b.temp[0] <= -20 || b.temp[1] >= 70))) return false;
    if (state.active && b.st !== 'active') return false;
    if (state.fresh && !b.nw) return false;
    if (!state.modules && b.t === 'module') return false;
    if (state.q && !b.q.includes(normalize(state.q))) return false;
    return true;
  }

  function featureMatch(b, skip) {
    const unknown = [];
    for (const k of state.f) {
      if (k === skip) continue;
      const st = stateOf(b, k);
      if (st === 1) continue;
      if (st === 2 && state.mods) continue;
      if (st === -1) { unknown.push(k); continue; }
      return { ok: false, unknown: [] };
    }
    return { ok: true, unknown };
  }

  function verdict(b) {
    if (!otherMatch(b)) return 'no';
    const r = featureMatch(b);
    if (!r.ok) return 'no';
    if (r.unknown.length) return state.strict ? 'no' : 'unknown';
    return 'yes';
  }

  function counts() {
    const yes = [], unknown = [];
    for (const b of boards) {
      const v = verdict(b);
      if (v === 'yes') yes.push(b);
      else if (v === 'unknown') unknown.push(b);
    }
    return { yes: sortBoards(yes), unknown: sortBoards(unknown) };
  }

  function scenarioScore(b) {
    const sc = (index.scenarios || []).find((x) => x.id === state.scenario);
    if (!sc) return 0;
    let n = 0;
    for (const tok of sc.prefer || []) {
      const [kind, val] = tok.split(':');
      if (kind === 'feature') {
        const st = stateOf(b, val);
        if (st === 1 || (st === 2 && state.mods)) n++;
      } else if (kind === 'not') {
        if (stateOf(b, val) === 0) n++;
      } else if (kind === 'max-price') {
        if (b.p != null && b.p <= Number(val)) n++;
      } else if (kind === 'min-gpio') {
        if (b.g != null && b.g >= Number(val)) n++;
      } else if (kind === 'min-psram') {
        if (b.r != null && b.r >= Number(val)) n++;
      } else if (kind === 'soc') {
        if (b.s === val) n++;
      }
    }
    return n;
  }

  function sortBoards(list) {
    const arr = list.slice();
    const priceKey = (b, dir) => (b.p == null ? (dir > 0 ? 1e9 : -1) : b.p);
    switch (state.sort) {
      case 'price_asc': arr.sort((a, b) => priceKey(a, 1) - priceKey(b, 1)); break;
      case 'price_desc': arr.sort((a, b) => priceKey(b, -1) - priceKey(a, -1)); break;
      case 'features': arr.sort((a, b) => b.on.filter((x) => x === 1).length - a.on.filter((x) => x === 1).length); break;
      case 'gpio': arr.sort((a, b) => (b.g || -1) - (a.g || -1)); break;
      case 'flash': arr.sort((a, b) => (b.f || -1) - (a.f || -1)); break;
      case 'year': arr.sort((a, b) => (b.y || 0) - (a.y || 0)); break;
      case 'brand': arr.sort((a, b) => String(brandNames[a.b] || a.b).localeCompare(String(brandNames[b.b] || b.b))); break;
      default:
        arr.sort((a, b) => {
          const st = (x) => (x.st === 'active' ? 0 : x.st === 'legacy' ? 1 : 2);
          const comp = (x) => x.on.filter((v) => v !== -1).length;
          const onboard = (x) => [...state.f].reduce((n, k) => n + (stateOf(x, k) === 1 ? 1 : 0), 0);
          const sc = (x) => state.scenario ? scenarioScore(x) : 0;
          return sc(b) - sc(a) || onboard(b) - onboard(a) || st(a) - st(b) || b.d - a.d || comp(b) - comp(a) || priceKey(a, 1) - priceKey(b, 1);
        });
    }
    return arr;
  }

  function facet(key) {
    let n = 0, modn = 0;
    for (const b of boards) {
      if (!otherMatch(b)) continue;
      if (!featureMatch(b, key).ok) continue;
      const st = stateOf(b, key);
      if (st === 1 || (state.mods && st === 2)) n++;
      else if (st === 2) modn++;
    }
    return { n, modn };
  }

  function render() {
    const { yes, unknown } = counts();
    el.count.textContent = String(yes.length);
    let sub = t('home.count_line', { shown: yes.length, total: boards.length });
    if (state.mods && state.f.size) {
      const onBoard = yes.filter((b) => [...state.f].every((k) => stateOf(b, k) === 1)).length;
      sub += ' · ' + t('home.onboard_line', { n: onBoard });
    }
    el.sub.textContent = sub;
    const yesIds = new Set(yes.map((b) => b.id));
    yes.forEach((b) => {
      const c = cardById.get(b.id);
      if (c) { c.hidden = false; grid.appendChild(c); }
    });
    cards.forEach((c) => { if (!yesIds.has(c.dataset.id)) c.hidden = true; });
    cards.forEach((c) => highlight(c, state.q));

    el.unknown.hidden = unknown.length === 0;
    el.unknownList.hidden = el.unknown.dataset.open !== '1';
    el.unknownCount.textContent = String(unknown.length);
    el.unknownList.innerHTML = '';
    for (const b of unknown) {
      const c = cardById.get(b.id);
      if (!c) continue;
      const clone = c.cloneNode(true);
      clone.hidden = false;
      clone.querySelectorAll('[id]').forEach((n) => n.removeAttribute('id'));
      el.unknownList.appendChild(clone);
    }

    el.empty.hidden = yes.length > 0;
    if (yes.length === 0) {
      const best = bestRemoval();
      el.suggestion.textContent = best ? t('home.empty_widest', { name: best.label, count: best.count }) : '';
      el.emptyRemove.hidden = !best;
      el.emptyRemove.textContent = t('home.empty_remove');
      el.emptyRemove.dataset.kind = best ? best.kind : '';
      el.emptyRemove.dataset.value = best ? best.value : '';
      const sug = suggest(state.q);
      if (sug.length) el.suggestion.textContent += ' · ' + sug.join(' / ');
    }

    const chips = $$('.chip', $('[data-feature-groups]'));
    chips.forEach((chip) => {
      const k = chip.dataset.feature;
      const c = facet(k);
      $('.chip-count', chip).textContent = String(c.n);
      chip.setAttribute('aria-pressed', state.f.has(k) ? 'true' : 'false');
      chip.dataset.mod = c.modn > 0 ? '1' : '0';
      chip.dataset.zero = c.n === 0 && c.modn === 0 ? '1' : '0';
      const name = t('features.' + k + '.name');
      chip.setAttribute('aria-label', t('a11y.facet', { feature: name, count: c.n }) + (c.modn ? ' · ' + t('home.mods_available', { count: c.modn }) : ''));
    });

    renderActive();
    renderModsHint(yes.length, unknown.length);
    writeURL();
  }

  function renderActive() {
    const items = [];
    for (const k of state.f) items.push(['feature', k, t('features.' + k + '.name')]);
    for (const b of state.brand) items.push(['brand', b, brandLabel(b)]);
    for (const s of state.soc) items.push(['soc', s, t('enum.' + s)]);
    for (const s of state.shape) items.push(['shape', s, t('enum.shape_' + s)]);
    for (const s of state.dtype) items.push(['dtype', s, dtypeLabel(s)]);
    if (state.price != null) items.push(['price', String(state.price), '≤ ¥' + state.price]);
    if (state.size != null) items.push(['size', String(state.size), '≤ ' + state.size + ' mm']);
    if (state.temp) items.push(['temp', 'industrial', t('more.temp_industrial')]);
    if (state.active) items.push(['active', '1', t('more.only_active')]);
    if (state.fresh) items.push(['fresh', '1', t('more.only_new')]);
    if (state.modules) items.push(['modules', '1', t('more.include_modules')]);
    if (state.mods) items.push(['mods', '1', t('home.mods')]);
    if (state.strict) items.push(['strict', '1', t('home.strict')]);
    if (state.q) items.push(['q', state.q, '“' + state.q + '”']);
    el.active.hidden = items.length === 0;
    el.active.innerHTML = items.map(([kind, value, label]) =>
      `<span class="active-filter">${escapeHtml(label)}<button type="button" data-remove-kind="${kind}" data-remove-value="${escapeHtml(value)}" aria-label="×">×</button></span>`
    ).join('');
  }

  function renderModsHint(shown, unknownCount) {
    if (state.mods || state.f.size === 0) { el.modsHint.hidden = true; return; }
    let extra = 0;
    for (const b of boards) {
      if (!otherMatch(b)) continue;
      let all = true;
      for (const k of state.f) {
        const st = stateOf(b, k);
        if (st !== 1 && st !== 2) { all = false; break; }
      }
      if (all) extra++;
    }
    if (extra > shown) {
      el.modsHint.hidden = false;
      el.modsHint.textContent = t('home.mods_available', { count: extra - shown });
    } else {
      el.modsHint.hidden = true;
    }
  }

  function brandLabel(id) {
    const card = [...cardById.values()].find((c) => c.dataset.brand === id);
    return card ? $('.card-brand', card)?.textContent || id : id;
  }

  function bestRemoval() {
    let best = null;
    const candidates = [];
    for (const k of state.f) candidates.push(['feature', k, t('features.' + k + '.name')]);
    for (const b of state.brand) candidates.push(['brand', b, brandLabel(b)]);
    for (const s of state.soc) candidates.push(['soc', s, t('enum.' + s)]);
    for (const s of state.shape) candidates.push(['shape', s, t('enum.shape_' + s)]);
    for (const s of state.dtype) candidates.push(['dtype', s, dtypeLabel(s)]);
    if (state.price != null) candidates.push(['price', String(state.price), '≤ ¥' + state.price]);
    if (state.size != null) candidates.push(['size', String(state.size), '≤ ' + state.size + ' mm']);
    if (state.temp) candidates.push(['temp', 'industrial', t('more.temp_industrial')]);
    if (state.active) candidates.push(['active', '1', t('more.only_active')]);
    if (state.fresh) candidates.push(['fresh', '1', t('more.only_new')]);
    if (state.modules) candidates.push(['modules', '1', t('more.include_modules')]);
    if (state.strict) candidates.push(['strict', '1', t('home.strict')]);
    if (state.q) candidates.push(['q', state.q, '“' + state.q + '”']);
    for (const [kind, value, label] of candidates) {
      const clone = cloneState(); removeFilter(clone, kind, value);
      const n = boards.filter((b) => verdictWith(clone, b) === 'yes').length;
      if (!best || n > best.count) best = { kind, value, label, count: n };
    }
    return best && best.count > 0 ? best : null;
  }

  function cloneState() {
    return {
      ...state, f: new Set(state.f), brand: new Set(state.brand), soc: new Set(state.soc), shape: new Set(state.shape), dtype: new Set(state.dtype),
    };
  }

  function verdictWith(st, b) {
    if (st.brand.size && !st.brand.has(b.b)) return 'no';
    if (st.soc.size && !st.soc.has(b.s)) return 'no';
    if (st.shape.size && !st.shape.has(b.sh)) return 'no';
    if (st.dtype.size && !st.dtype.has(b.dt)) return 'no';
    if (st.price != null && (b.p == null || b.p > st.price)) return 'no';
    if (st.size != null && (b.z == null || b.z > st.size)) return 'no';
    if (st.temp && !(b.temp && (b.temp[0] <= -20 || b.temp[1] >= 70))) return 'no';
    if (st.active && b.st !== 'active') return 'no';
    if (st.fresh && !b.nw) return 'no';
    if (!st.modules && b.t === 'module') return 'no';
    if (st.q && !b.q.includes(normalize(st.q))) return 'no';
    let unknown = false;
    for (const k of st.f) {
      const on = b.on[keys.indexOf(k)];
      const stt = on === 1 ? 1 : ((b.m || []).includes(k) ? 2 : on);
      if (stt === 1 || (stt === 2 && st.mods)) continue;
      if (stt === -1) { unknown = true; continue; }
      return 'no';
    }
    return unknown ? (st.strict ? 'no' : 'unknown') : 'yes';
  }

  function removeFilter(st, kind, value) {
    if (kind === 'feature') st.f.delete(value);
    else if (kind === 'brand') st.brand.delete(value);
    else if (kind === 'soc') st.soc.delete(value);
    else if (kind === 'shape') st.shape.delete(value);
    else if (kind === 'dtype') st.dtype.delete(value);
    else if (kind === 'price') st.price = null;
    else if (kind === 'size') st.size = null;
    else if (kind === 'temp') st.temp = false;
    else if (kind === 'active') st.active = false;
    else if (kind === 'fresh') st.fresh = false;
    else if (kind === 'modules') st.modules = false;
    else if (kind === 'mods') st.mods = false;
    else if (kind === 'strict') st.strict = false;
    else if (kind === 'q') { st.q = ''; }
  }

  function applyRemoval(kind, value) {
    removeFilter(state, kind, value);
    if (kind === 'q') el.search.value = '';
    syncControls();
    render();
  }

  function suggest(q) {
    const needle = normalize(q);
    if (!needle) return [];
    const dist = (a, b) => {
      a = normalize(a); b = normalize(b);
      const m = a.length, n = b.length;
      const d = Array.from({ length: m + 1 }, (_, i) => [i]);
      for (let j = 1; j <= n; j++) d[0][j] = j;
      for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) {
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      }
      return d[m][n];
    };
    const prefix = needle.slice(0, Math.min(4, needle.length));
    return boards.filter((b) => state.modules || b.t !== 'module')
      .map((b) => [b, dist(needle, b.n)])
      .filter(([b, d]) => d <= 3 || normalize(b.n).startsWith(prefix) || normalize(b.n).includes(needle))
      .sort((a, b) => a[1] - b[1]).slice(0, 3).map(([b]) => b.n);
  }

  function highlight(card, q) {
    const a = $('.card-title a', card);
    if (!a) return;
    if (!a.dataset.original) a.dataset.original = a.textContent;
    const text = a.dataset.original;
    if (!q) { a.textContent = text; return; }
    const idx = text.toLowerCase().indexOf(q.toLowerCase());
    if (idx < 0) { a.textContent = text; return; }
    a.innerHTML = escapeHtml(text.slice(0, idx)) + '<mark>' + escapeHtml(text.slice(idx, idx + q.length)) + '</mark>' + escapeHtml(text.slice(idx + q.length));
  }

  function writeURL() {
    const p = new URLSearchParams();
    if (state.f.size) p.set('f', [...state.f].join(','));
    if (state.mods) p.set('mods', '1');
    if (state.brand.size) p.set('brand', [...state.brand].join(','));
    if (state.soc.size) p.set('soc', [...state.soc].join(','));
    if (state.shape.size) p.set('shape', [...state.shape].join(','));
    if (state.dtype.size) p.set('dtype', [...state.dtype].join(','));
    if (state.scenario) p.set('scenario', state.scenario);
    if (state.price != null) p.set('price', String(state.price));
    if (state.size != null) p.set('size', String(state.size));
    if (state.temp) p.set('temp', 'industrial');
    if (state.active) p.set('active', '1');
    if (state.fresh) p.set('new', '1');
    if (state.modules) p.set('type', 'module');
    if (state.strict) p.set('strict', '1');
    if (state.q) p.set('q', state.q);
    if (state.sort !== 'recommended') p.set('sort', state.sort);
    const qs = p.toString();
    history.replaceState(null, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
  }

  function syncControls() {
    el.mods.checked = state.mods;
    $$('[data-brand]').forEach((c) => { c.checked = state.brand.has(c.value); });
    $$('[data-soc]').forEach((c) => { c.checked = state.soc.has(c.value); });
    $$('[data-shape]').forEach((c) => { c.checked = state.shape.has(c.value); });
    $$('[data-dtype]').forEach((c) => { c.checked = state.dtype.has(c.value); });
    $$('[data-scenario]').forEach((s) => { s.value = state.scenario; });
    $$('[data-price]').forEach((s) => { s.value = state.price != null ? String(state.price) : ''; });
    $$('[data-size]').forEach((s) => { s.value = state.size != null ? String(state.size) : ''; });
    $$('[data-temp]').forEach((c) => { c.checked = state.temp; });
    $$('[data-active-only]').forEach((c) => { c.checked = state.active; });
    $$('[data-new-only]').forEach((c) => { c.checked = state.fresh; });
    $$('[data-include-modules]').forEach((c) => { c.checked = state.modules; });
    $$('[data-strict]').forEach((c) => { c.checked = state.strict; });
    el.search.value = state.q;
    el.sort.value = state.sort;
    $$('.chip').forEach((c) => c.setAttribute('aria-pressed', state.f.has(c.dataset.feature) ? 'true' : 'false'));
  }

  // events
  $('[data-feature-groups]').addEventListener('click', (e) => {
    const chip = e.target.closest('.chip');
    if (!chip) return;
    const k = chip.dataset.feature;
    if (state.f.has(k)) state.f.delete(k); else state.f.add(k);
    render();
  });
  grid.addEventListener('click', (e) => {
    const btn = e.target.closest('.fbtn[data-f]');
    if (!btn) return;
    const k = btn.dataset.f;
    if (state.f.has(k)) state.f.delete(k); else state.f.add(k);
    render();
  });
  el.mods.addEventListener('change', () => { state.mods = el.mods.checked; render(); });
  el.search.addEventListener('input', debounce(() => { state.q = el.search.value.trim(); render(); }, 200));
  el.sort.addEventListener('change', () => { state.sort = el.sort.value; render(); });
  $$('[data-brand]').forEach((c) => c.addEventListener('change', () => {
    if (c.checked) state.brand.add(c.value); else state.brand.delete(c.value); render();
  }));
  $$('[data-soc]').forEach((c) => c.addEventListener('change', () => {
    if (c.checked) state.soc.add(c.value); else state.soc.delete(c.value); render();
  }));
  $$('[data-shape]').forEach((c) => c.addEventListener('change', () => {
    if (c.checked) state.shape.add(c.value); else state.shape.delete(c.value); render();
  }));
  $$('[data-dtype]').forEach((c) => c.addEventListener('change', () => {
    if (c.checked) state.dtype.add(c.value); else state.dtype.delete(c.value); render();
  }));
  $$('[data-scenario]').forEach((s) => s.addEventListener('change', () => {
    state.scenario = s.value;
    if (s.value) state.sort = 'recommended';
    syncControls();
    render();
  }));
  $$('[data-price]').forEach((s) => s.addEventListener('change', () => { state.price = s.value ? Number(s.value) : null; render(); }));
  $$('[data-size]').forEach((s) => s.addEventListener('change', () => { state.size = s.value ? Number(s.value) : null; render(); }));
  $$('[data-temp]').forEach((c) => c.addEventListener('change', () => { state.temp = c.checked; render(); }));
  $$('[data-active-only]').forEach((c) => c.addEventListener('change', () => { state.active = c.checked; render(); }));
  $$('[data-new-only]').forEach((c) => c.addEventListener('change', () => { state.fresh = c.checked; render(); }));
  $$('[data-include-modules]').forEach((c) => c.addEventListener('change', () => { state.modules = c.checked; render(); }));
  $$('[data-strict]').forEach((c) => c.addEventListener('change', () => { state.strict = c.checked; render(); }));
  $('[data-reset]').addEventListener('click', () => {
    state.f.clear(); state.brand.clear(); state.soc.clear(); state.shape.clear(); state.dtype.clear(); state.scenario = '';
    Object.assign(state, { mods: false, price: null, size: null, temp: false, active: false, fresh: false, modules: false, strict: false, q: '', sort: 'recommended' });
    syncControls(); render();
  });
  $('[data-share]').addEventListener('click', async () => {
    const ok = await copyText(location.href);
    showToast(ok ? t('home.shared') : t('home.share'));
  });
  el.active.addEventListener('click', (e) => {
    const b = e.target.closest('[data-remove-kind]');
    if (b) applyRemoval(b.dataset.removeKind, b.dataset.removeValue);
  });
  el.emptyRemove.addEventListener('click', () => {
    if (el.emptyRemove.dataset.kind) applyRemoval(el.emptyRemove.dataset.kind, el.emptyRemove.dataset.value);
  });
  el.unknownHead?.addEventListener('click', () => {
    const open = el.unknown.dataset.open === '1';
    el.unknown.dataset.open = open ? '0' : '1';
    el.unknownHead.setAttribute('aria-expanded', open ? 'false' : 'true');
    el.unknownList.hidden = open;
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === '/' && !/input|textarea|select/i.test(document.activeElement.tagName)) {
      e.preventDefault(); el.search.focus();
    }
  });

  if (invalid) showToast(t('home.empty_hint'));

  hydrateFeatureIcons();
  syncControls();
  render();
}
