import { t, loadI18n } from './i18n.js';

const ROOT = document.documentElement.dataset.root || './';
const STORE_KEY = 'ebf.compare';
const POOL_KEY = 'ebf.compare.pool';
const MAX_SELECTED = 4;
const THEME_KEY = 'ebf.theme';
const MODES = ['system', 'light', 'dark'];
let boardNames = new Map();
let toastTimer = 0;

export const $ = (sel, el = document) => el.querySelector(sel);
export const $$ = (sel, el = document) => Array.from(el.querySelectorAll(sel));

export function escapeHtml(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

export function icon(key, cls = 'icon') {
  return `<svg class="${cls}" aria-hidden="true" focusable="false"><use href="#i-${key}"/></svg>`;
}

export function setBoardNames(map) {
  boardNames = map instanceof Map ? map : new Map(Object.entries(map || {}));
  updateCompareUI();
}

export function showToast(message) {
  const el = $('#toast');
  if (!el) return;
  el.textContent = message;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 2600);
}

export function debounce(fn, ms = 200) {
  let timer = 0;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
}

export async function copyText(text) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch (e) {
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.left = '-9999px';
    document.body.appendChild(ta);
    ta.select();
    let ok = false;
    try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
    ta.remove();
    return ok;
  }
}

function readIds(key) {
  try {
    const v = JSON.parse(localStorage.getItem(key) || '[]');
    return Array.isArray(v) ? v.filter((x) => typeof x === 'string') : [];
  } catch (e) {
    return [];
  }
}

export function readPool() {
  const selected = readIds(STORE_KEY);
  const pool = readIds(POOL_KEY);
  const merged = pool.length ? pool : selected;
  return [...new Set(merged)];
}

export function readCompare() {
  const pool = readPool();
  return [...new Set(readIds(STORE_KEY))].filter((id) => pool.includes(id)).slice(0, MAX_SELECTED);
}

function persist(pool, selected) {
  const cleanPool = [...new Set(pool.filter((x) => typeof x === 'string'))];
  const cleanSelected = [...new Set(selected)]
    .filter((id) => cleanPool.includes(id)).slice(0, MAX_SELECTED);
  try {
    localStorage.setItem(POOL_KEY, JSON.stringify(cleanPool));
    localStorage.setItem(STORE_KEY, JSON.stringify(cleanSelected));
  } catch (e) { /* ignore */ }
  updateCompareUI();
  window.dispatchEvent(new CustomEvent('ebf:compare'));
  return cleanSelected;
}

export function writePool(ids) {
  return persist(ids, readCompare());
}

export function writeCompare(ids) {
  return persist([...readPool(), ...ids], ids);
}

export function addCompare(id) {
  const pool = readPool();
  const selected = readCompare();
  if (!pool.includes(id)) pool.push(id);
  if (!selected.includes(id)) {
    if (selected.length < MAX_SELECTED) {
      selected.push(id);
      showToast(t('card.added'));
    } else {
      showToast(t('compare.pool_added_full'));
    }
  } else {
    showToast(t('card.added'));
  }
  persist(pool, selected);
  return true;
}

export function toggleCompare(id) {
  const pool = readPool();
  const selected = readCompare();
  if (!pool.includes(id)) pool.push(id);
  if (selected.includes(id)) {
    persist(pool, selected.filter((x) => x !== id));
    showToast(t('compare.deselected'));
  } else if (selected.length < MAX_SELECTED) {
    persist(pool, [...selected, id]);
    showToast(t('compare.selected_toast'));
  } else {
    showToast(t('compare.limit_title'));
    return false;
  }
  return true;
}

export function removeCompare(id) {
  persist(readPool(), readCompare().filter((x) => x !== id));
}

export function removeFromPool(id) {
  persist(readPool().filter((x) => x !== id), readCompare().filter((x) => x !== id));
  showToast(t('compare.pool_removed_toast'));
}

export function clearCompare() {
  persist(readPool(), []);
}

export function clearPool() {
  persist([], []);
}

export function updateCompareUI() {
  const pool = readPool();
  const ids = readCompare();
  const selected = new Set(ids);
  $$('[data-compare-count]').forEach((el) => {
    el.textContent = String(pool.length);
    if (pool.length) el.setAttribute('data-has', '1');
    else el.removeAttribute('data-has');
  });
  $$('[data-compare-count-text]').forEach((el) => {
    el.textContent = t('home.compare_count', { count: ids.length });
  });
  const dock = $('#compare-dock');
  if (dock) {
    dock.hidden = pool.length === 0;
    const items = $('[data-compare-items]', dock);
    if (items) {
      items.innerHTML = pool.map((id) => {
        const name = boardNames.get(id) || id;
        const on = selected.has(id);
        return `<span class="dock-item${on ? ' is-selected' : ''}">` +
          `<button type="button" class="dock-pick" data-pool-toggle="${escapeHtml(id)}" aria-pressed="${on}" title="${escapeHtml(name)}">${escapeHtml(name)}</button>` +
          `<button type="button" class="dock-remove" data-pool-remove="${escapeHtml(id)}" aria-label="${escapeHtml(t('compare.pool_remove'))}">×</button>` +
          `</span>`;
      }).join('');
    }
    const link = $('[data-compare-go]', dock);
    if (link) {
      const ready = ids.length >= 2;
      link.href = ready ? `${ROOT}compare/?ids=${encodeURIComponent(ids.join(','))}` : `${ROOT}compare/`;
      link.setAttribute('aria-disabled', ready ? 'false' : 'true');
      link.classList.toggle('is-disabled', !ready);
    }
  }
  $$('a.nav-compare').forEach((a) => {
    a.href = `${ROOT}compare/` + (ids.length ? `?ids=${encodeURIComponent(ids.join(','))}` : '');
  });
  $$('[data-compare-id]').forEach((btn) => {
    const id = btn.dataset.compareId;
    const inPool = pool.includes(id);
    const on = selected.has(id);
    btn.setAttribute('aria-pressed', inPool ? 'true' : 'false');
    if (btn.dataset.keepLabel !== '1') {
      btn.textContent = on ? t('home.compare_added') : inPool ? t('home.compare_pooled') : t('home.compare_add');
    }
  });
}
function applyTheme(mode) {
  const dark = mode === 'dark' || (mode === 'system' && window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  document.documentElement.dataset.themeMode = mode;
  try { localStorage.setItem(THEME_KEY, mode); } catch (e) { /* ignore */ }
  const btn = $('[data-theme-toggle]');
  if (btn) {
    const label = t('nav.theme') + ' · ' + t('nav.theme_' + mode);
    btn.setAttribute('aria-label', label);
    btn.setAttribute('title', label);
  }
}

export function initCommon() {
  const saved = document.documentElement.dataset.themeMode || 'system';
  applyTheme(saved);
  const btn = $('[data-theme-toggle]');
  if (btn) {
    btn.addEventListener('click', () => {
      const cur = document.documentElement.dataset.themeMode || 'system';
      const next = MODES[(MODES.indexOf(cur) + 1) % MODES.length];
      applyTheme(next);
    });
  }
  window.matchMedia?.('(prefers-color-scheme: dark)').addEventListener?.('change', () => {
    if ((document.documentElement.dataset.themeMode || 'system') === 'system') applyTheme('system');
  });

  document.addEventListener('click', (e) => {
    const compareBtn = e.target.closest('[data-compare-id]');
    if (compareBtn) {
      e.preventDefault();
      addCompare(compareBtn.dataset.compareId);
      return;
    }
    const poolToggle = e.target.closest('[data-pool-toggle]');
    if (poolToggle) {
      e.preventDefault();
      toggleCompare(poolToggle.dataset.poolToggle);
      return;
    }
    const poolRemove = e.target.closest('[data-pool-remove]');
    if (poolRemove) {
      e.preventDefault();
      removeFromPool(poolRemove.dataset.poolRemove);
      return;
    }
    const go = e.target.closest('[data-compare-go]');
    if (go && readCompare().length < 2) {
      e.preventDefault();
      showToast(t('compare.need_two'));
      return;
    }
    const clear = e.target.closest('[data-compare-clear]');
    if (clear) {
      clearPool();
      showToast(t('home.compare_clear'));
      return;
    }
    const clearLocal = e.target.closest('[data-clear-local]');
    if (clearLocal) {
      try {
        localStorage.removeItem('ebf.theme');
        localStorage.removeItem('ebf.lang');
        localStorage.removeItem(STORE_KEY);
        localStorage.removeItem(POOL_KEY);
      } catch (err) { /* ignore */ }
      applyTheme('system');
      updateCompareUI();
      showToast(t('about.cleared'));
    }
    const langMenu = e.target.closest('.lang-menu');
    $$('.lang-menu[open]').forEach((d) => { if (d !== langMenu) d.removeAttribute('open'); });
  });

  updateCompareUI();
}

export { applyTheme };
