const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));
const norm = (s) => String(s || '').toLowerCase().replace(/[\s\-_/]+/g, '');

export function init() {
  const grid = $('[data-module-grid]');
  if (!grid) return;
  const cards = $$('[data-module-card]', grid);
  const chips = $$('[data-module-cat]');
  const search = $('[data-module-search]');
  const conn = $('[data-module-connector]');
  const brand = $('[data-module-brand]');
  const count = $('[data-module-count]');
  const empty = $('[data-module-empty]');
  const state = { q: '', cats: new Set(), conn: '', brand: '' };
  const params = new URLSearchParams(location.search);
  state.q = params.get('q') || '';
  if (params.get('cat')) params.get('cat').split(',').filter(Boolean).forEach((x) => state.cats.add(x));
  state.conn = params.get('conn') || '';
  state.brand = params.get('brand') || '';
  if (search) search.value = state.q;
  if (conn) conn.value = state.conn;
  if (brand) brand.value = state.brand;

  function apply() {
    const q = norm(state.q);
    let n = 0;
    for (const card of cards) {
      const okQ = !q || card.dataset.q.includes(q);
      const cats = (card.dataset.cat || '').split(/\s+/).filter(Boolean);
      const okCat = state.cats.size === 0 || cats.some((x) => state.cats.has(x));
      const okConn = !state.conn || card.dataset.connector === state.conn;
      const okBrand = !state.brand || card.dataset.brand === state.brand;
      const ok = okQ && okCat && okConn && okBrand;
      card.hidden = !ok;
      if (ok) n++;
    }
    if (count) count.textContent = String(n);
    if (empty) empty.hidden = n > 0;
    for (const c of chips) {
      const cat = c.dataset.moduleCat;
      const on = cat === '' ? state.cats.size === 0 : state.cats.has(cat);
      c.setAttribute('aria-pressed', on ? 'true' : 'false');
    }
    const p = new URLSearchParams();
    if (state.q) p.set('q', state.q);
    if (state.cats.size) p.set('cat', [...state.cats].join(','));
    if (state.conn) p.set('conn', state.conn);
    if (state.brand) p.set('brand', state.brand);
    history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p.toString() : ''));
  }

  if (search) search.addEventListener('input', () => { state.q = search.value.trim(); apply(); });
  if (conn) conn.addEventListener('change', () => { state.conn = conn.value; apply(); });
  if (brand) brand.addEventListener('change', () => { state.brand = brand.value; apply(); });
  for (const c of chips) c.addEventListener('click', () => {
    const cat = c.dataset.moduleCat;
    if (!cat) state.cats.clear();
    else if (state.cats.has(cat)) state.cats.delete(cat);
    else state.cats.add(cat);
    apply();
  });
  $('[data-module-reset]')?.addEventListener('click', () => {
    state.q = ''; state.cats.clear(); state.conn = ''; state.brand = '';
    if (search) search.value = '';
    if (conn) conn.value = '';
    if (brand) brand.value = '';
    apply();
  });
  apply();
}
