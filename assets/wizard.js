import { loadI18n, t } from './i18n.js';
import { $, $$, escapeHtml, showToast } from './ui.js';
import { stateWithModules, moduleForFeature } from './modules.js';

const ROOT = document.documentElement.dataset.root || './';
let ctx = null;
let data = null;
let loading = false;
let step = 1;
const state = { f: new Set(), mods: false, scenario: null, env: new Set(), budget: null };

export function initWizard(context) {
  ctx = context;
  const dlg = $('#wizard');
  if (!dlg) return;
  dlg.addEventListener('click', (e) => { if (e.target === dlg) close(); });
  dlg.addEventListener('close', () => {
    document.body.style.overflow = '';
    if (location.hash === '#wizard') history.replaceState(null, '', location.pathname + location.search);
  });
  $('[data-wizard-close]', dlg)?.addEventListener('click', close);
  $('[data-wizard-back]', dlg)?.addEventListener('click', () => { if (step > 1) { step--; render(); } });
  $('[data-wizard-skip]', dlg)?.addEventListener('click', () => { if (step < 5) { step++; render(); } });
  $('[data-wizard-next]', dlg)?.addEventListener('click', () => {
    if (step < 5) { step++; render(); } else { close(); }
  });
}

export async function openWizard() {
  const dlg = $('#wizard');
  if (!dlg) {
    location.href = `${ROOT}#wizard`;
    return;
  }
  await loadI18n();
  if (!data) {
    if (loading) return;
    loading = true;
    try {
      const [bd, md] = await Promise.all([
        fetch(`${ROOT}data/boards.json`).then((r) => r.json()),
        fetch(`${ROOT}data/modules.json`).then((r) => r.json()),
      ]);
      data = { boards: bd.boards, modules: md.modules };
    } catch (e) {
      showToast(t('common.error_data'));
      loading = false;
      return;
    }
    loading = false;
  }
  step = 1;
  state.f = new Set();
  state.mods = false;
  state.scenario = null;
  state.env = new Set();
  state.budget = null;
  if (!dlg.open) dlg.showModal();
  document.body.style.overflow = 'hidden';
  render();
}

function close() {
  const dlg = $('#wizard');
  if (dlg?.open) dlg.close();
  document.body.style.overflow = '';
  if (location.hash === '#wizard') history.replaceState(null, '', location.pathname + location.search);
}

function scenarioById(id) {
  return (ctx?.index?.scenarios || []).find((s) => s.id === id);
}

function setHeader(title) {
  const h = $('#wizard-title');
  if (h) h.textContent = title;
}

function render() {
  const dlg = $('#wizard');
  if (!dlg) return;
  const body = $('[data-wizard-body]', dlg);
  const bar = $('[data-wizard-bar]', dlg);
  const stepLabel = $('[data-wizard-step]', dlg);
  if (bar) bar.style.width = `${(step / 5) * 100}%`;
  if (stepLabel) stepLabel.textContent = `${t('wizard.step', { n: step })} · ${t('wizard.of')}`;
  const back = $('[data-wizard-back]', dlg);
  if (back) back.hidden = step === 1;
  const skip = $('[data-wizard-skip]', dlg);
  if (skip) skip.hidden = step >= 5;
  const next = $('[data-wizard-next]', dlg);
  if (next) next.textContent = step === 5 ? t('wizard.close') : t('wizard.next');
  body.innerHTML = '';
  if (step === 1) renderStep1(body);
  else if (step === 2) renderStep2(body);
  else if (step === 3) renderStep3(body);
  else if (step === 4) renderStep4(body);
  else renderResults(body);
}

function renderStep1(body) {
  setHeader(t('wizard.q1'));
  const wrap = document.createElement('div');
  wrap.innerHTML = `<p class="wizard-intro">${escapeHtml(t('wizard.q1_hint'))}</p>`;
  const modLabel = document.createElement('label');
  modLabel.className = 'check';
  modLabel.style.margin = '0 0 .8rem';
  modLabel.innerHTML = `<input type="checkbox" ${state.mods ? 'checked' : ''}><span>${escapeHtml(t('home.mods'))}</span>`;
  modLabel.querySelector('input').addEventListener('change', (e) => { state.mods = e.target.checked; });
  wrap.appendChild(modLabel);
  const groups = [
    ['display', ['display', 'touch', 'camera', 'buttons2', 'haptic']],
    ['wireless', ['wifi', 'ble', 'thread', 'lora', 'ethernet', 'gps', 'nfc', 'ir']],
    ['sensing', ['imu', 'rtc', 'env', 'light']],
    ['audio', ['mic', 'speaker']],
    ['storage', ['sd', 'psram', 'can', 'rs485', 'usb_native', 'grove', 'headers']],
    ['power', ['battery', 'charger', 'usbc', 'widevin']],
  ];
  for (const [gid, keys] of groups) {
    const h = document.createElement('h3');
    h.className = 'mono';
    h.style.cssText = 'font-size:.64rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:.8rem 0 .35rem';
    h.textContent = t('groups.' + gid);
    wrap.appendChild(h);
    const grid = document.createElement('div');
    grid.className = 'wizard-feature-grid';
    for (const k of keys) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'wizard-option';
      b.setAttribute('aria-pressed', state.f.has(k) ? 'true' : 'false');
      b.innerHTML = `<span class="wizard-opt-mark" aria-hidden="true"></span><span>${escapeHtml(t('features.' + k + '.name'))}</span>`;
      b.addEventListener('click', () => {
        if (state.f.has(k)) state.f.delete(k); else state.f.add(k);
        b.setAttribute('aria-pressed', state.f.has(k) ? 'true' : 'false');
      });
      grid.appendChild(b);
    }
    wrap.appendChild(grid);
  }
  body.appendChild(wrap);
}

function renderStep2(body) {
  setHeader(t('wizard.q2'));
  const wrap = document.createElement('div');
  wrap.innerHTML = `<p class="wizard-intro">${escapeHtml(t('wizard.q2_hint'))}</p>`;
  const grid = document.createElement('div');
  grid.className = 'wizard-scenarios';
  for (const s of (ctx?.index?.scenarios || [])) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'wizard-scenario';
    b.setAttribute('aria-pressed', state.scenario === s.id ? 'true' : 'false');
    b.innerHTML = `<strong>${escapeHtml(t(s.title_i18n))}</strong><span>${escapeHtml(t(s.description_i18n))}</span>`;
    b.addEventListener('click', () => {
      state.scenario = state.scenario === s.id ? null : s.id;
      $$('.wizard-scenario', grid).forEach((x) => x.setAttribute('aria-pressed', 'false'));
      if (state.scenario) b.setAttribute('aria-pressed', 'true');
    });
    grid.appendChild(b);
  }
  wrap.appendChild(grid);
  body.appendChild(wrap);
}

function renderStep3(body) {
  setHeader(t('wizard.q3'));
  const wrap = document.createElement('div');
  wrap.innerHTML = `<p class="wizard-intro">${escapeHtml(t('wizard.q3_hint'))}</p>`;
  const grid = document.createElement('div');
  grid.className = 'wizard-env';
  for (const e of ['usb-power', 'battery', 'always-on', 'outdoor']) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'wizard-option';
    b.setAttribute('aria-pressed', state.env.has(e) ? 'true' : 'false');
    b.innerHTML = `<span class="wizard-opt-mark" aria-hidden="true"></span><span>${escapeHtml(t('wizard.env.' + e))}</span>`;
    b.addEventListener('click', () => {
      if (state.env.has(e)) state.env.delete(e); else state.env.add(e);
      b.setAttribute('aria-pressed', state.env.has(e) ? 'true' : 'false');
    });
    grid.appendChild(b);
  }
  wrap.appendChild(grid);
  body.appendChild(wrap);
}

function renderStep4(body) {
  setHeader(t('wizard.q4'));
  const wrap = document.createElement('div');
  wrap.innerHTML = `<p class="wizard-intro">${escapeHtml(t('wizard.q4_hint'))}</p>`;
  const grid = document.createElement('div');
  grid.className = 'wizard-budget';
  const opts = [[50, 'wizard.budget_50'], [150, 'wizard.budget_150'], [400, 'wizard.budget_400'], [null, 'wizard.budget_any']];
  for (const [v, key] of opts) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'wizard-option';
    b.setAttribute('aria-pressed', state.budget === v ? 'true' : 'false');
    b.innerHTML = `<span class="wizard-opt-mark" aria-hidden="true"></span><span>${escapeHtml(t(key))}</span>`;
    b.addEventListener('click', () => {
      state.budget = v;
      $$('.wizard-option', grid).forEach((x) => x.setAttribute('aria-pressed', 'false'));
      b.setAttribute('aria-pressed', 'true');
    });
    grid.appendChild(b);
  }
  wrap.appendChild(grid);
  body.appendChild(wrap);
}

function score(b) {
  const s = ctx?.index?.scenarios?.find((x) => x.id === state.scenario);
  if (!s) return 0;
  let n = 0;
  for (const tok of s.prefer || []) {
    const [kind, val] = tok.split(':');
    if (kind === 'tag' && (b.tags || []).includes(val)) n++;
    else if (kind === 'feature') {
      const st = stateWithModules(b, val, data.modules);
      if (st === 1 || (st === 2 && state.mods)) n++;
    } else if (kind === 'max-price' && b.price && b.price.min <= Number(val)) n++;
    else if (kind === 'min-gpio' && b.gpio != null && b.gpio >= Number(val)) n++;
    else if (kind === 'min-adc' && b.adc_channels != null && b.adc_channels >= Number(val)) n++;
    else if (kind === 'min-psram' && b.psram_mb != null && b.psram_mb >= Number(val)) n++;
    else if (kind === 'soc' && b.soc === val) n++;
    else if (kind === 'not') {
      const st = stateWithModules(b, val, data.modules);
      if (st === 0) n++;
    } else if (kind === 'antenna' && b.antenna === val) n++;
  }
  return n;
}

function hardMatch(b, relaxFeatures) {
  if (state.budget != null) {
    if (!b.price || b.price.min > state.budget) return false;
  }
  for (const k of state.f) {
    const st = stateWithModules(b, k, data.modules);
    if (st === 1) continue;
    if (st === 2 && state.mods) continue;
    if (st === -1 && relaxFeatures) continue;
    return false;
  }
  return true;
}

function reasons(b) {
  const out = [];
  for (const k of state.f) {
    const name = t('features.' + k + '.name');
    const st = stateWithModules(b, k, data.modules);
    if (st === 1) out.push(t('wizard.hard_feature', { feature: name }));
    else if (st === 2) {
      const m = moduleForFeature(b, k, data.modules);
      out.push(t('wizard.hard_feature_module', { feature: name, module: m ? m.name : '' }));
    }
  }
  if (state.budget != null && b.price) out.push(t('wizard.budget_reason', { price: `¥${b.price.min}` }));
  if (state.scenario) {
    const s = ctx.index.scenarios.find((x) => x.id === state.scenario);
    if (s) out.push(t('wizard.why_scenario', { why: t(s.why_i18n) }));
  }
  return out.slice(0, 3);
}

function noteFor(b) {
  const ed = (b.editorial && b.editorial[document.documentElement.lang]) || {};
  if (ed.note) return ed.note;
  const missing = [];
  for (const k of state.f) {
    if (stateWithModules(b, k, data.modules) === -1) missing.push(t('features.' + k + '.name'));
  }
  return missing.length ? t('wizard.unknown_note', { fields: missing.join('、') }) : '';
}

function recommend() {
  const relaxed = [];
  let useScenario = !!state.scenario;
  let list = data.boards.filter((b) => hardMatch(b, false));
  if (list.length < 3 && useScenario) {
    useScenario = false;
    relaxed.push(t('wizard.relax_scenario'));
  }
  if (list.length < 3) {
    const more = data.boards.filter((b) => hardMatch(b, true) && !list.includes(b));
    if (more.length) relaxed.push(t('wizard.relax_feature'));
    for (const b of more) list.push(b);
  }
  const scored = list.map((b) => [b, useScenario ? score(b) : 0]);
  scored.sort((a, b) => b[1] - a[1]
    || (a[0].status === 'active' ? 0 : 1) - (b[0].status === 'active' ? 0 : 1)
    || (a[0].price ? a[0].price.min : 1e9) - (b[0].price ? b[0].price.min : 1e9));
  return { list: scored.slice(0, 5).map(([b]) => b), relaxed };
}

function renderResults(body) {
  setHeader(t('wizard.q5'));
  const { list, relaxed } = recommend();
  const intro = document.createElement('p');
  intro.className = 'wizard-intro';
  intro.textContent = t('wizard.result_lede');
  body.appendChild(intro);
  if (!list.length) {
    const empty = document.createElement('div');
    empty.className = 'wizard-empty';
    empty.textContent = t('wizard.no_match');
    body.appendChild(empty);
    return;
  }
  const count = document.createElement('p');
  count.className = 'mono';
  count.style.cssText = 'font-size:.68rem;color:var(--muted);margin-bottom:.4rem';
  count.textContent = t('wizard.result_count', { count: list.length });
  body.appendChild(count);
  if (list.length < 3) {
    const nm = document.createElement('p');
    nm.className = 'wizard-note';
    nm.textContent = t('wizard.no_match');
    body.appendChild(nm);
  }
  if (relaxed.length) {
    const r = document.createElement('p');
    r.className = 'wizard-note';
    r.textContent = t('wizard.relaxed', { items: relaxed.join('、') });
    body.appendChild(r);
  }
  for (const b of list) {
    const el = document.createElement('article');
    el.className = 'wizard-result';
    const r = reasons(b);
    const note = noteFor(b);
    el.innerHTML = `<div>
      <h3>${escapeHtml(b.name)}</h3>
      <p class="meta">${escapeHtml(b.brand_id)} · ${escapeHtml(t('enum.' + b.soc))} · ${b.price ? '¥' + b.price.min : escapeHtml(t('card.no_price'))}</p>
      <ul>${r.map((x) => `<li>${escapeHtml(x)}</li>`).join('')}${note ? `<li>${escapeHtml(note)}</li>` : ''}</ul>
    </div>
    <div class="result-actions">
      <button class="btn btn-small" type="button" data-compare-id="${b.id}">${escapeHtml(t('wizard.add_compare'))}</button>
      <a class="card-link" href="${ROOT}boards/${b.id}/">${escapeHtml(t('home.detail'))} →</a>
    </div>`;
    body.appendChild(el);
  }
  const refine = document.createElement('button');
  refine.type = 'button';
  refine.className = 'btn btn-quiet';
  refine.style.marginTop = '1rem';
  refine.textContent = t('wizard.refine');
  refine.addEventListener('click', () => {
    if (ctx?.onRefine) ctx.onRefine({ f: [...state.f], mods: state.mods });
    close();
  });
  body.appendChild(refine);
}
