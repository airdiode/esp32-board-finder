import { initCommon, updateCompareUI, applyTheme } from './ui.js';
import { loadI18n } from './i18n.js';

const page = document.body.dataset.page || '';
const forcedTheme = new URLSearchParams(location.search).get('theme');
if (forcedTheme === 'dark' || forcedTheme === 'light') applyTheme(forcedTheme);
const showError = (msg) => {
  console.error(msg);
  const el = document.getElementById('toast');
  if (el) { el.textContent = 'JS: ' + msg; el.classList.add('show'); }
};
window.addEventListener('error', (e) => showError(e.message));
window.addEventListener('unhandledrejection', (e) => showError(String(e.reason && e.reason.message || e.reason)));
initCommon();

loadI18n()
  .then(() => {
    updateCompareUI();
    applyTheme(document.documentElement.dataset.themeMode || 'system');
    if (page === 'home') {
      import('./filter.js').then((m) => m.init());
      import('./thumbs.js');
    } else if (page === 'brand' || page === 'board') {
      import('./thumbs.js');
    } else if (page === 'modules') {
      import('./modules-page.js').then((m) => m.init());
    } else if (page === 'compare') {
      import('./compare.js').then((m) => m.init());
    }
  })
  .catch(() => {
    const note = document.querySelector('[data-nojs]');
    if (note) {
      note.textContent = '界面文案加载失败。若你是用 file:// 直接打开页面，请运行 python3 tools/serve.py 预览。';
      note.classList.add('show');
    }
    updateCompareUI();
  });
