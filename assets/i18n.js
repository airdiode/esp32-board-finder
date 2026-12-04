const ROOT = document.documentElement.dataset.root || './';
const LANG = document.documentElement.lang || 'zh-Hans';
let table = null;
let loading = null;

export async function loadI18n() {
  if (table) return table;
  if (!loading) {
    loading = fetch(`${ROOT}assets/i18n/${LANG}.json`)
      .then((r) => {
        if (!r.ok) throw new Error(`i18n ${r.status}`);
        return r.json();
      })
      .then((d) => {
        table = d;
        return d;
      });
  }
  return loading;
}

export function setI18n(d) {
  table = d;
}

export function t(key, vars) {
  if (!table) return key;
  if (key.startsWith('enum.')) {
    const v = table.enum && table.enum[key.slice(5)];
    if (typeof v === 'string') {
      if (!vars) return v;
      return v.replace(/\{(\w+)\}/g, (_, k) => (k in vars ? String(vars[k]) : `{${k}}`));
    }
  }
  let node = table;
  for (const part of key.split('.')) {
    if (node && typeof node === 'object' && part in node) node = node[part];
    else return key;
  }
  if (typeof node !== 'string') return key;
  if (!vars) return node;
  return node.replace(/\{(\w+)\}/g, (_, k) => (k in vars ? String(vars[k]) : `{${k}}`));
}

export function currentLang() {
  return LANG;
}

export function rootPrefix() {
  return ROOT;
}
