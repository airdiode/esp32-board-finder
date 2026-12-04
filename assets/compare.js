import { loadI18n, t } from './i18n.js';
import { $, $$, setBoardNames, readCompare, readPool, writeCompare, clearCompare, removeCompare, showToast, copyText, escapeHtml, icon } from './ui.js';
import { stateWithModules, modulesFor, moduleForFeature, provideOnboard } from './modules.js';

const ROOT = document.documentElement.dataset.root || './';
const GROUPS = [
  ['display', ['display', 'touch', 'camera', 'buttons2', 'haptic']],
  ['wireless', ['wifi', 'ble', 'thread', 'lora', 'ethernet', 'gps', 'nfc', 'ir']],
  ['sensing', ['imu', 'rtc', 'env', 'light']],
  ['audio', ['mic', 'speaker']],
  ['storage', ['sd', 'psram', 'can', 'rs485', 'usb_native', 'grove', 'headers']],
  ['power', ['battery', 'charger', 'usbc', 'widevin']],
];
const FIELDS = [
  ['identity', ['brand', 'type', 'status', 'released_year', 'price']],
  ['chip', ['soc', 'cores', 'clock_mhz', 'flash_mb', 'psram_mb']],
  ['wireless', ['wifi', 'ble', 'thread', 'zigbee', 'lora', 'lora_band', 'ethernet']],
  ['usb', ['usb_ports', 'usb_types', 'usb_native', 'usb_bridge']],
  ['power', ['battery_connector', 'battery_charger', 'vin_range', 'usb_pd', 'solar', 'poe']],
  ['io', ['gpio', 'adc_channels', 'dac', 'touch_pads', 'i2c', 'spi', 'uart', 'can', 'rs485', 'sd_card', 'camera', 'i2s']],
  ['display', ['display_type', 'display_shape', 'display_size', 'display_res', 'display_touch', 'display_if']],
  ['sensor', ['imu', 'rtc', 'environment_sensor', 'light_sensor', 'gps', 'nfc', 'ir', 'haptic']],
  ['audio', ['mic', 'speaker', 'audio_codec']],
  ['physical', ['dimensions', 'antenna', 'operating_temp', 'mounting_holes']],
  ['ecosystem', ['ecosystem', 'tags']],
];
let DATA = null;
let current = [];
let bound = false;

export async function init() {
  await loadI18n();
  try {
    const [bd, md, br] = await Promise.all([
      fetch(`${ROOT}data/boards.json`).then((r) => r.json()),
      fetch(`${ROOT}data/modules.json`).then((r) => r.json()),
      fetch(`${ROOT}data/brands.json`).then((r) => r.json()),
    ]);
    DATA = { boards: bd.boards, modules: md.modules, brands: br.brands };
  } catch (e) {
    showToast(t('common.error_data'));
    return;
  }
  DATA.byId = new Map(DATA.boards.map((b) => [b.id, b]));
  DATA.brandById = new Map(DATA.brands.map((b) => [b.id, b]));
  setBoardNames(new Map(DATA.boards.map((b) => [b.id, b.name])));
  let ids = idsFromURL();
  if (ids.length) writeCompare(ids);
  window.addEventListener('ebf:compare', () => render(readCompare()));
  render(readCompare());
}

function idsFromURL() {
  const p = new URLSearchParams(location.search);
  const raw = p.get('ids') || '';
  return raw.split(',').map((s) => s.trim()).filter((id) => id && DATA.byId.has(id)).slice(0, 4);
}

function setURL(ids) {
  const url = ids.length ? `${location.pathname}?ids=${encodeURIComponent(ids.join(','))}` : location.pathname;
  history.replaceState(null, '', url);
}

function render(ids) {
  ids = ids.filter((id) => DATA.byId.has(id)).slice(0, 4);
  setURL(ids);
  renderPool();
  const empty = $('[data-compare-empty]');
  const tools = $('[data-compare-tools]');
  const content = $('[data-compare-content]');
  if (ids.length < 2) {
    empty.hidden = false;
    tools.hidden = true;
    content.hidden = true;
    return;
  }
  empty.hidden = true;
  tools.hidden = false;
  content.hidden = false;
  const boards = ids.map((id) => DATA.byId.get(id));
  current = boards;
  renderCards(boards);
  renderMatrix(boards);
  renderSpecs(boards);
  renderStack(boards);
  bindToolbar();
  applyStack();
}

function renderPool() {
  const box = $('[data-compare-pool]');
  if (!box) return;
  const pool = readPool();
  const selected = new Set(readCompare());
  box.hidden = pool.length === 0;
  if (!pool.length) return;
  const summary = $('[data-pool-summary]', box);
  if (summary) summary.textContent = t('compare.pool_count', { total: pool.length, selected: selected.size });
  const items = $('[data-pool-items]', box);
  if (!items) return;
  items.innerHTML = pool.map((id) => {
    const b = DATA.byId.get(id);
    const name = b ? b.name : id;
    const on = selected.has(id);
    return `<span class="pool-chip${on ? ' is-selected' : ''}">` +
      `<button type="button" class="pool-pick" data-pool-toggle="${escapeHtml(id)}" aria-pressed="${on}" title="${escapeHtml(name)}">${escapeHtml(name)}</button>` +
      `<button type="button" class="pool-remove" data-pool-remove="${escapeHtml(id)}" aria-label="${escapeHtml(t('compare.pool_remove'))}">×</button>` +
      `</span>`;
  }).join('');
}

function brandName(b) {
  const br = DATA.brandById.get(b.brand_id);
  return br ? (document.documentElement.lang === 'en' ? br.name : (br.name_zh || br.name)) : b.brand_id;
}

function price(b) {
  if (!b.price) return t('card.no_price');
  return b.price.min === b.price.max ? `¥${b.price.min}` : `¥${b.price.min}–${b.price.max}`;
}

function renderCards(boards) {
  const box = $('[data-compare-cards]');
  box.style.setProperty('--n', String(boards.length));
  box.innerHTML = boards.map((b) => `<article class="compare-card">
    <button class="remove" type="button" data-remove-id="${b.id}" aria-label="${escapeHtml(t('compare.remove'))}">✕</button>
    <span class="card-brand">${escapeHtml(brandName(b))}</span>
    <h3><a href="${ROOT}boards/${b.id}/">${escapeHtml(b.name)}</a></h3>
    <p class="meta">${escapeHtml(t('enum.' + b.soc))} · ${escapeHtml(price(b))}</p>
  </article>`).join('');
  $$('[data-remove-id]', box).forEach((btn) => btn.addEventListener('click', () => {
    removeCompare(btn.dataset.removeId);
  }));
}

function matrixCell(b, key) {
  const st = stateWithModules(b, key, DATA.modules);
  const cls = { 1: 'on', 2: 'mod', 0: 'off', '-1': 'unknown' }[st];
  const label = { 1: 'state.onboard', 2: 'state.module_short', 0: 'state.none_short', '-1': 'state.unknown' }[st];
  const full = { 1: 'a11y.onboard', 2: 'a11y.module', 0: 'a11y.none', '-1': 'a11y.unknown' }[st];
  const m = st === 2 ? moduleForFeature(b, key, DATA.modules) : null;
  const title = t(full) + (m ? ` · ${m.name}` : '');
  return `<span class="matrix-cell" title="${escapeHtml(title)}"><span class="matrix-icon ${cls}">${icon(key)}</span><span class="matrix-label">${escapeHtml(t(label))}</span></span>`;
}

function renderMatrix(boards) {
  const thead = $('[data-compare-thead]');
  const tbody = $('[data-compare-tbody]');
  thead.innerHTML = `<tr><th scope="col">${escapeHtml(t('compare.matrix'))}</th>${boards.map((b) => `<th scope="col">${escapeHtml(b.name)}</th>`).join('')}</tr>`;
  let html = '';
  for (const [gid, keys] of GROUPS) {
    html += `<tr class="group-row"><th scope="row">${escapeHtml(t('groups.' + gid))}</th>${boards.map(() => '<td></td>').join('')}</tr>`;
    for (const k of keys) {
      const states = boards.map((b) => stateWithModules(b, k, DATA.modules));
      const same = states.every((x) => x === states[0]);
      html += `<tr data-same="${same ? 1 : 0}" data-diff="${same ? 0 : 1}"><th scope="row">${escapeHtml(t('features.' + k + '.name'))}</th>${boards.map((b) => `<td>${matrixCell(b, k)}</td>`).join('')}</tr>`;
    }
  }
  tbody.innerHTML = html;
}

function enumLabel(v) {
  return v == null ? t('common.no_data') : t('enum.' + v);
}

function bool(v) {
  return v == null ? t('common.no_data') : (v ? t('common.yes') : t('common.no'));
}

function fmt(b, f) {
  const d = b.display || {};
  switch (f) {
    case 'brand': return brandName(b);
    case 'type': return t('type.' + b.type);
    case 'status': return t('status.' + b.status);
    case 'released_year': return b.released_year || t('common.no_data');
    case 'price': return price(b);
    case 'soc': return enumLabel(b.soc);
    case 'cores': return b.cores == null ? t('common.no_data') : String(b.cores);
    case 'clock_mhz': return b.clock_mhz == null ? t('common.no_data') : `${b.clock_mhz} MHz`;
    case 'flash_mb': case 'psram_mb': return b[f] == null ? t('common.no_data') : `${b[f]} MB`;
    case 'wifi': return b.wifi == null ? t('common.no_data') : (b.wifi.length ? b.wifi.join(', ') : t('common.no'));
    case 'ble': return b.ble || t('common.no');
    case 'thread': return bool(!!(b.thread || b.zigbee));
    case 'zigbee': return bool(b.zigbee);
    case 'lora': return bool(b.lora);
    case 'lora_band': return b.lora_band || t('common.no');
    case 'ethernet': return bool(b.ethernet);
    case 'usb_ports': return b.usb_ports == null ? t('common.no_data') : String(b.usb_ports);
    case 'usb_types': return (b.usb_types || []).length ? b.usb_types.map(enumLabel).join(', ') : t('common.no');
    case 'usb_native': return bool(b.usb_native);
    case 'usb_bridge': return b.usb_bridge || t('common.no');
    case 'battery_connector': return enumLabel(b.battery_connector);
    case 'battery_charger': return bool(b.battery_charger);
    case 'poe': return bool(b.poe);
    case 'vin_range': return b.vin_range || t('common.no_data');
    case 'usb_pd': return bool(b.usb_pd);
    case 'solar': return bool(b.solar);
    case 'gpio': case 'adc_channels': case 'touch_pads': case 'i2c': case 'spi': case 'uart': case 'buttons':
      return b[f] == null ? t('common.no_data') : String(b[f]);
    case 'dac': return bool(b.dac);
    case 'can': return bool(b.can);
    case 'rs485': return bool(b.rs485);
    case 'sd_card': return bool(b.sd_card);
    case 'camera': return bool(b.camera);
    case 'i2s': return bool(b.i2s);
    case 'display_type': return b.type === 'module' ? t('common.not_applicable') : enumLabel(d.type);
    case 'display_shape': return b.type === 'module' ? t('common.not_applicable') : (d.shape ? t('enum.shape_' + d.shape) : t('common.no_data'));
    case 'display_size': return d.size_in ? `${d.size_in} ${t('unit.inch')}` : t('common.no_data');
    case 'display_res': return d.resolution || t('common.no_data');
    case 'display_touch': return bool(d.touch);
    case 'display_if': return d.interface ? enumLabel(d.interface) : t('common.no_data');
    case 'mic': return bool(b.mic);
    case 'speaker': return bool(b.speaker);
    case 'audio_codec': return b.audio_codec || t('common.no');
    case 'imu': return b.imu == null ? t('common.no_data') : (b.imu === 'none' ? t('common.no') : enumLabel(b.imu));
    case 'rtc': return bool(b.rtc);
    case 'environment_sensor': return bool(b.environment_sensor);
    case 'light_sensor': return bool(b.light_sensor);
    case 'gps': return bool(b.gps);
    case 'nfc': return bool(b.nfc);
    case 'ir': return bool(b.ir);
    case 'haptic': return bool(b.haptic);
    case 'dimensions': {
      const dm = b.dimensions_mm || {};
      if (dm.l == null && dm.w == null && dm.h == null) return t('common.no_data');
      return `${dm.l ?? '—'} × ${dm.w ?? '—'} × ${dm.h ?? '—'} mm`;
    }
    case 'antenna': return enumLabel(b.antenna);
    case 'operating_temp': {
      const x = b.operating_temp_c;
      return x && x.min != null ? `${x.min}–${x.max} °C` : t('common.no_data');
    }
    case 'mounting_holes': return bool(b.mounting_holes);
    case 'ecosystem': return (b.ecosystem || []).length ? b.ecosystem.map(enumLabel).join(', ') : t('common.no');
    case 'tags': return (b.tags || []).length ? b.tags.map(enumLabel).join(', ') : t('common.no');
    default: return t('common.no_data');
  }
}

function renderSpecs(boards) {
  const tbody = $('[data-compare-tbody]');
  let html = '';
  for (const [gid, fields] of FIELDS) {
    html += `<tr class="group-row"><th scope="row">${escapeHtml(t('board.spec_group.' + gid))}</th>${boards.map(() => '<td></td>').join('')}</tr>`;
    for (const f of fields) {
      const vals = boards.map((b) => String(fmt(b, f)));
      const same = vals.every((v) => v === vals[0]);
      html += `<tr data-same="${same ? 1 : 0}" data-diff="${same ? 0 : 1}"><th scope="row">${escapeHtml(t('board.field.' + f))}</th>${vals.map((v) => `<td>${escapeHtml(v)}</td>`).join('')}</tr>`;
    }
  }
  tbody.innerHTML += html;
  applyRowVisibility();
  const modulesExist = boards.some((b) => modulesFor(b, DATA.modules).length);
  if (modulesExist) {
    const extra = boards.map((b) => {
      const used = modulesFor(b, DATA.modules)
        .filter((m) => m.provides.some((p) => provideOnboard(b, p) !== true));
      const names = [...new Set(used.map((m) => m.name))];
      const shown = names.length > 4 ? names.slice(0, 4).join(', ') + ` +${names.length - 4}` : names.join(', ');
      return `<td>${escapeHtml(names.length ? shown : t('compare.module_none'))}</td>`;
    }).join('');
    tbody.innerHTML += `<tr><th scope="row">${escapeHtml(t('compare.modules_used'))}</th>${extra}</tr>`;
  }
}

function applyRowVisibility() {
  const diffOnly = $('[data-diff-only]')?.checked;
  const showSame = $('[data-same-toggle]')?.checked ?? true;
  $$('[data-compare-tbody] tr').forEach((tr) => {
    const same = tr.dataset.same === '1';
    const hide = (diffOnly && same) || (!showSame && same);
    tr.hidden = hide;
  });
}

function renderStack(boards) {
  const wrap = $('[data-stack-view]');
  wrap.innerHTML = boards.map((b) => {
    const rows = FIELDS.flatMap(([, fs]) => fs).map((f) =>
      `<div><dt>${escapeHtml(t('board.field.' + f))}</dt><dd>${escapeHtml(String(fmt(b, f)))}</dd></div>`).join('');
    return `<article class="stacked-card"><h3>${escapeHtml(b.name)}</h3><p class="meta mono">${escapeHtml(brandName(b))} · ${escapeHtml(price(b))}</p><dl>${rows}</dl></article>`;
  }).join('');
}

function applyStack() {
  const stack = $('[data-stack-toggle]');
  const stacked = !!stack?.checked;
  const table = $('[data-table-view]');
  const stackView = $('[data-stack-view]');
  if (table) table.hidden = stacked;
  if (stackView) stackView.hidden = !stacked;
}

function bindToolbar() {
  if (bound) return;
  bound = true;
  $('[data-diff-only]')?.addEventListener('change', applyRowVisibility);
  $('[data-same-toggle]')?.addEventListener('change', applyRowVisibility);
  $('[data-stack-toggle]')?.addEventListener('change', applyStack);
  $('[data-copy-md]')?.addEventListener('click', async () => {
    const ok = await copyText(toMarkdown(current));
    showToast(ok ? t('compare.copied') : t('compare.copy_md'));
  });
  $('[data-share-compare]')?.addEventListener('click', async () => {
    const ok = await copyText(location.href);
    showToast(ok ? t('home.shared') : t('compare.share'));
  });
  $('[data-clear-compare]')?.addEventListener('click', () => {
    clearCompare();
  });
}

function toMarkdown(boards) {
  const head = `| ${t('compare.matrix')} | ${boards.map((b) => b.name).join(' | ')} |\n|${'---|'.repeat(boards.length + 1)}\n`;
  let body = '';
  for (const [gid, keys] of GROUPS) {
    body += `| **${t('groups.' + gid)}** |${' |'.repeat(boards.length)}\n`;
    for (const k of keys) {
      const cells = boards.map((b) => {
        const st = stateWithModules(b, k, DATA.modules);
        return t({ 1: 'state.onboard', 2: 'state.module', 0: 'state.none', '-1': 'state.unknown' }[st]);
      });
      body += `| ${t('features.' + k + '.name')} | ${cells.join(' | ')} |\n`;
    }
  }
  let specs = '';
  for (const [gid, fields] of FIELDS) {
    specs += `| **${t('board.spec_group.' + gid)}** |${' |'.repeat(boards.length)}\n`;
    for (const f of fields) {
      specs += `| ${t('board.field.' + f)} | ${boards.map((b) => String(fmt(b, f)).replace(/\|/g, '\\|')).join(' | ')} |\n`;
    }
  }
  return head + body + '\n' + specs;
}
