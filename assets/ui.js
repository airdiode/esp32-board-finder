import { t, loadI18n } from './i18n.js';

const ROOT = document.documentElement.dataset.root || './';
const STORE_KEY = 'ebf.compare';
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

export function readCompare() {
  try {
    const v = JSON.parse(localStorage.getItem(STORE_KEY) || '[]');
    return Array.isArray(v) ? v.filter((x) => typeof x === 'string').slice(0, 4) : [];
  } catch (e) {
    return [];
  }
}

export function writeCompare(ids) {
  try { localStorage.setItem(STORE_KEY, JSON.stringify(ids.slice(0, 4))); } catch (e) { /* ignore */ }
  updateCompareUI();
  window.dispatchEvent(new CustomEvent('ebf:compare'));
}

export function addCompare(id) {
  const ids = readCompare();
  if (ids.includes(id)) {
    showToast(t('card.added'));
    return false;
  }
  if (ids.length >= 4) {
    showToast(t('compare.limit_title'));
    return false;
  }
  ids.push(id);
  writeCompare(ids);
  showToast(t('card.added'));
  return true;
}

export function removeCompare(id) {
  writeCompare(readCompare().filter((x) => x !== id));
}

export function clearCompare() {
  writeCompare([]);
}

export function updateCompareUI() {
  const ids = readCompare();
  $$('[data-compare-count]').forEach((el) => {
    el.textContent = String(ids.length);
    if (ids.length) el.setAttribute('data-has', '1');
    else el.removeAttribute('data-has');
  });
  $$('[data-compare-count-text]').forEach((el) => { el.textContent = `${ids.length} / 4`; });
  const dock = $('#compare-dock');
  if (dock) {
    dock.hidden = ids.length === 0;
    const items = $('[data-compare-items]', dock);
    if (items) {
      items.innerHTML = ids.map((id) => {
        const name = boardNames.get(id) || id;
        return `<span class="dock-item" title="${escapeHtml(name)}">${escapeHtml(name)}</span>`;
      }).join('');
    }
    const link = $('[data-compare-go]', dock);
    if (link) link.href = `${ROOT}compare/?ids=${encodeURIComponent(ids.join(','))}`;
  }
  $$('a.nav-compare').forEach((a) => {
    a.href = `${ROOT}compare/` + (ids.length ? `?ids=${encodeURIComponent(ids.join(','))}` : '');
  });
  $$('[data-compare-id]').forEach((btn) => {
    const on = ids.includes(btn.dataset.compareId);
    btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    if (btn.dataset.keepLabel !== '1') {
      btn.textContent = on ? t('home.compare_added') : t('home.compare_add');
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
    const clear = e.target.closest('[data-compare-clear]');
    if (clear) {
      clearCompare();
      showToast(t('home.compare_clear'));
      return;
    }
    const clearLocal = e.target.closest('[data-clear-local]');
    if (clearLocal) {
      try {
        localStorage.removeItem('ebf.theme');
        localStorage.removeItem('ebf.lang');
        localStorage.removeItem(STORE_KEY);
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
