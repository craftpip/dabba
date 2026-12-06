'use strict';

const THEME = '../Pixel2000';
const TAB_ICONS = {
  all: 'places/folder.svg',
  folders: 'places/folder-documents.svg',
  files: 'mimetypes/application-vnd.openxmlformats-officedocument.wordprocessingml.document.svg',
  apps: 'apps/start-here-kde.svg',
  drives: 'devices/drive-harddisk.svg',
  toolbar: 'actions/view-list-icons.svg',
  emblems: 'emblems/emblem-checked.svg',
  settings: 'preferences/preferences-desktop-color.svg',
  tray: 'status/network-wireless.svg',
  widgets: 'applets/org.kde.plasma.analogclock.svg',
  emoji: 'emotes/face-angel.svg',
  symbolic: 'symbolic/akregator-symbolic.svg',
  animations: 'status/network-wireless.svg',
};
const TYPE_NAMES = {
  folders: 'Folder icon', files: 'File type icon', apps: 'Application icon',
  drives: 'Drive icon', toolbar: 'Toolbar icon', tray: 'Panel tray indicator (follows the panel colour)',
  emblems: 'Icon emblem', settings: 'System Settings page',
  widgets: 'Plasma widget', emoji: 'Emoji', symbolic: 'Symbolic (one-colour) icon',
  animations: 'Animation frames',
};

const $ = (id) => document.getElementById(id);
// ?preview draws a fixed screen for the Global Theme's preview pictures
// (tools/build-packages.py): plain desktop, no saved layout, nothing saved.
const PREVIEW = new URLSearchParams(location.search).has('preview');
const store = {
  get(k, d) { if (PREVIEW) return k === 'scheme' ? new URLSearchParams(location.search).get('preview') || 'light' : d; try { return localStorage.getItem('p2k.' + k) ?? d; } catch { return d; } },
  set(k, v) { if (PREVIEW) return; try { localStorage.setItem('p2k.' + k, v); } catch { /* private mode */ } },
};

const state = {
  icons: [], categories: [], folders: {},
  collapsed: new Set(JSON.parse(store.get('collapsed', '[]'))),
  // Review test bench: null on the public site (no api/review there).
  review: null, reviewing: false,
};
const rkey = (icon) => `${state.folders[icon.c]}/${icon.n}`;
const marked = (icon) => state.review && state.review[rkey(icon)];

const isDark = (icon) => icon.c === 'tray' || icon.n.endsWith('.tray');
// ?v= is the file's saved time: a redrawn icon gets a new URL, so it shows at once.
const src = (icon) => (icon.f ? `${THEME}/${icon.f}` : `${THEME}/scalable/${state.folders[icon.c]}/${icon.n}.svg`) +
  (icon.v ? `?v=${icon.v}` : '');
const smallSrc = (icon, s) => `${THEME}/${s}x${s}/${state.folders[icon.c]}/${icon.n}.svg`;
const findIcon = (c, n) => state.icons.find((i) => i.c === c && i.n === n);
// One-colour glyphs (tray indicators, -symbolic) take the text colour of
// whatever they sit on, as Plasma recolours them: drawn as a mask filled with
// currentColor. Everything else is a plain image.
function iconEl(icon, size, url = src(icon), attrs = '') {
  return icon.m
    ? `<span class="mono${icon.tone === 'negative' ? ' mono-negative' : icon.tone === 'positive' ? ' mono-positive' : ''}" style="--src:url('${url}');width:${size}px;height:${size}px"${attrs}></span>`
    : `<img src="${url}" alt="" width="${size}" height="${size}"${attrs}>`;
}
// The icon in a window's title bar, for its task button and the minimize zoom.
function winIcon(win, size) {
  const m = win.querySelector('.titlebar .mono');
  if (m) return `<span class="mono" style="--src:${m.style.getPropertyValue('--src')};width:${size}px;height:${size}px"></span>`;
  return `<img src="${win.querySelector('.titlebar img').getAttribute('src')}" alt="" width="${size}" height="${size}">`;
}

// ---------- Icon Explorer windows ----------
// Each All icons window is its own explorer with its own tab, search, size,
// view, sort and grouping. The last choices become the default for new ones.
const explorers = new Map(); // window id -> explorer
const exDefaults = () => ({
  cat: 'all', q: '', size: +store.get('size', 48), view: store.get('view', 'icons'),
  sort: store.get('sort', 'updated'), groups: store.get('groups', '1') === '1',
});
const exSettings = (ex) => ({ cat: ex.cat, q: ex.q, size: ex.size, view: ex.view, sort: ex.sort, groups: ex.groups });
const isExplorer = (id) => /^browser(-\d+)?$/.test(id);

function visible(ex) {
  const q = ex.q.trim().toLowerCase();
  const list = state.icons.filter((i) =>
    (ex.cat === 'all' || i.c === ex.cat) &&
    (!ex.reviewOnly || marked(i)) &&
    (!q || i.n.toLowerCase().includes(q) || i.label?.toLowerCase().includes(q) ||
      i.al?.some((a) => a.toLowerCase().includes(q))));
  const by = {
    updated: (a, b) => (b.u || 0) - (a.u || 0) || a.rank - b.rank,
    added: (a, b) => (b.a || 0) - (a.a || 0) || a.n.localeCompare(b.n),
    oldest: (a, b) => (a.a || 0) - (b.a || 0) || a.n.localeCompare(b.n),
    name: (a, b) => a.n.localeCompare(b.n),
  }[ex.sort] || ((a, b) => a.rank - b.rank);
  return list.sort(by);
}

// ---------- Review test bench ----------
async function loadReview() {
  // The published site is built without the bench, so it never asks for it.
  const bench = [document, ...[...document.querySelectorAll('template')].map((t) => t.content)]
    .some((root) => root.querySelector('.review-bar'));
  if (PREVIEW || !bench) return;
  try {
    const res = await fetch('../api/review', { cache: 'no-store' });
    if (!res.ok || !(res.headers.get('content-type') || '').includes('json')) return;
    state.review = await res.json();
  } catch { return; }
  for (const bar of DESK.querySelectorAll('.review-bar')) bar.hidden = false;
}

async function saveReview(icon, redo, note) {
  const old = marked(icon);
  try {
    const res = await fetch('../api/review', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ folder: state.folders[icon.c], name: icon.n, redo, note: note ?? (old ? old.note : '') }),
    });
    if (res.ok) state.review = await res.json();
  } catch { /* keep the old marks */ }
  updateReviewCount();
  for (const el of DESK.querySelectorAll(`.item[data-name="${CSS.escape(icon.n)}"][data-cat="${icon.c}"]`)) {
    el.classList.toggle('redo', !!marked(icon));
    el.classList.toggle('has-note', !!(marked(icon) && marked(icon).note));
  }
  const win = wm.props.get(`${icon.c}/${icon.n}`);
  if (win) win.querySelector('.p-redo').checked = !!marked(icon);
}

function updateReviewCount() {
  if (!state.review) return;
  for (const b of DESK.querySelectorAll('.x-review-count')) b.textContent = Object.keys(state.review).length;
}

function renderTabs(ex) {
  const counts = { all: 0 };
  for (const i of state.icons) {
    counts.all++; counts[i.c] = (counts[i.c] || 0) + 1;
  }
  const tabs = [{ id: 'all', label: 'All' }, ...state.categories];
  ex.el.tabs.innerHTML = tabs.map((t) => `
    <button class="tab" role="tab" data-cat="${t.id}" aria-selected="${t.id === ex.cat}">
      ${iconEl({ m: ['tray', 'symbolic', 'animations'].includes(t.id) }, 16, `${THEME}/scalable/${TAB_ICONS[t.id]}`)}
      ${t.label} <span class="count">${counts[t.id] || 0}</span>
    </button>`).join('');
  // The title names the tab, so minimized explorers can be told apart.
  const tab = tabs.find((t) => t.id === ex.cat)?.label || 'All';
  ex.el.title.textContent = tab === 'All' ? 'Icons — Pixel2000' : `${tab} — Icons`;
  ex.win.dataset.short = tab === 'All' ? 'All icons' : tab;
}

function renderGrid(ex) {
  const list = visible(ex);
  const grid = ex.el.grid;
  const details = ex.view === 'details';
  grid.className = 'grid x-grid' + (details ? ' details' : '');
  grid.style.setProperty('--size', ex.size + 'px');
  grid.style.setProperty('--cell', Math.max(96, ex.size + 48) + 'px');
  const label = Object.fromEntries(state.categories.map((c) => [c.id, c.label]));
  const item = (i) => {
    const s = details ? Math.min(ex.size, 32) : ex.size;
    const img = `<span class="well">${i.m ? iconEl(i, s)
      : `<img src="${src(i)}" alt="" width="${s}" height="${s}" loading="lazy" decoding="async"${details ? ` style="width:${s}px;height:${s}px"` : ''}>`}</span>`;
    const qq = ex.q.trim().toLowerCase();
    const hit = qq && !i.n.toLowerCase().includes(qq) && i.al ? i.al.find((a) => a.toLowerCase().includes(qq)) : null;
    const labelText = i.label?.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
    const name = `<span class="name">${labelText ?? (hit ? `${hit} <i>→ ${i.n}</i>` : i.n)}</span>`;
    const meta = details
      ? `<span class="meta">${label[i.c]}</span><span class="meta path">${state.folders[i.c]}/</span>`
      : '';
    const m = marked(i);
    const rv = m ? ' redo' + (m.note ? ' has-note' : '') : '';
    return `<button class="item${isDark(i) ? ' tray' : ''}${rv}" role="listitem" data-name="${i.n}" data-cat="${i.c}" title="${i.n}">${img}${name}${meta}</button>`;
  };
  let rows;
  if (ex.groups) {
    // Show in Groups: by tab, then by the group order from icons.json.
    const buckets = new Map();
    for (const c of state.categories) for (const g of c.groups || ['Other']) buckets.set(`${c.id}|${g}`, []);
    for (const i of list) {
      const k = `${i.c}|${i.g || 'Other'}`;
      if (!buckets.has(k)) buckets.set(k, []);
      buckets.get(k).push(i);
    }
    rows = [];
    // Sorting by date also orders the groups: the group with the newest
    // (or, for "Oldest first", the oldest) icon comes first.
    let entries = [...buckets];
    if (ex.sort !== 'name') {
      const pos = new Map(list.map((i, k) => [i, k]));
      const first = ([, items]) => (items.length ? pos.get(items[0]) : Infinity);
      entries = entries.sort((a, b) => first(a) - first(b));
    }
    for (const [k, items] of entries) {
      if (!items.length) continue;
      const [c, g] = k.split('|');
      const title = ex.cat === 'all' ? `${label[c]} › ${g}` : g;
      const shut = state.collapsed.has(k);
      rows.push(`<button class="group-head" data-group="${k}" aria-expanded="${!shut}"><span class="twisty">${shut ? '+' : '−'}</span>${title} <span class="count">${items.length}</span></button>`);
      if (!shut) rows.push(...items.map(item));
    }
  } else {
    rows = list.map(item);
  }
  grid.innerHTML = details && list.length
    ? '<div class="head"><span></span><span>Name</span><span>Type</span><span class="path">Notes</span></div>'
    : '';
  ex.rows = rows;
  ex.shown = 0;
  moreRows(ex);
  ex.el.empty.hidden = list.length > 0 || !state.icons.length;
  ex.el.emptyQ.textContent = ex.q;
  ex.el.count.textContent = `${list.length} item${list.length === 1 ? '' : 's'}`;
  for (const b of ex.win.querySelectorAll('[data-size]')) b.setAttribute('aria-pressed', +b.dataset.size === ex.size);
  for (const b of ex.win.querySelectorAll('[data-view]')) b.setAttribute('aria-pressed', b.dataset.view === ex.view);
}

// The grid is drawn in batches: the first screenful at once, the rest as the
// pane scrolls near its end. Thousands of icons never sit in the page at once
// unless someone scrolls through them all.
const BATCH = 180;
function moreRows(ex, n = BATCH) {
  const grid = ex.el.grid;
  grid.querySelector('.load-more')?.remove();
  const html = ex.rows.slice(ex.shown, ex.shown + n).join('');
  ex.shown = Math.min(ex.rows.length, ex.shown + n);
  grid.insertAdjacentHTML('beforeend', html);
  if (ex.shown < ex.rows.length) {
    const s = document.createElement('div');
    s.className = 'load-more';
    grid.append(s);
    ex.io ||= new IntersectionObserver((seen) => {
      if (seen.some((e) => e.isIntersecting)) moreRows(ex);
    }, { root: ex.win.querySelector('.pane'), rootMargin: '0px 0px 900px 0px' });
    ex.io.observe(s);
  }
}
// Draw enough rows to scroll to `top` (a saved scroll position).
function fillTo(ex, top) {
  const pane = ex.win.querySelector('.pane');
  while (ex.rows && ex.shown < ex.rows.length && pane.scrollHeight < top + pane.clientHeight + 400) moreRows(ex, BATCH * 3);
}

function render(ex) { renderTabs(ex); renderGrid(ex); }
function renderAll() { for (const ex of explorers.values()) render(ex); }

// A new explorer window (hidden until shown). `id` comes from a saved layout.
function createExplorer(settings = {}, id = null) {
  if (!id) {
    let n = 1;
    while (explorers.has(n === 1 ? 'browser' : `browser-${n}`)) n++;
    id = n === 1 ? 'browser' : `browser-${n}`;
  }
  const win = $('explorer-tpl').content.firstElementChild.cloneNode(true);
  win.hidden = true;
  win.classList.add('dynamic'); // closing removes it
  const q = (c) => win.querySelector(c);
  const ex = {
    id, win, ...exDefaults(), ...settings, reviewOnly: false,
    el: {
      tabs: q('.x-tabs'), grid: q('.x-grid'), title: q('.x-title'), search: q('.x-search'),
      sort: q('.x-sort'), groups: q('.x-groups'), empty: q('.x-empty'), emptyQ: q('.x-empty-q'),
      count: q('.x-count'), sel: q('.x-sel'),
    },
  };
  if (ex.cat !== 'all' && state.icons.length && !state.folders[ex.cat]) ex.cat = 'all'; // tab gone
  explorers.set(id, ex);
  DESK.append(win);
  makeWin(win, id);
  bindExplorer(ex);
  if (state.review) q('.review-bar').hidden = false;
  updateReviewCount();
  render(ex);
  return win;
}

function bindExplorer(ex) {
  const { win, el } = ex;
  const keep = () => save(); // the window's settings are part of the saved layout
  let t;
  el.search.value = ex.q;
  el.search.addEventListener('input', (e) => {
    clearTimeout(t); t = setTimeout(() => { ex.q = e.target.value; renderGrid(ex); ex.win.querySelector('.pane').scrollTop = 0; keep(); }, 150);
  });
  el.tabs.addEventListener('click', (e) => {
    const b = e.target.closest('[data-cat]'); if (!b) return;
    ex.cat = b.dataset.cat; render(ex); keep();
  });
  for (const b of win.querySelectorAll('[data-size]')) b.addEventListener('click', () => {
    ex.size = +b.dataset.size; store.set('size', ex.size); renderGrid(ex); keep();
  });
  for (const b of win.querySelectorAll('[data-view]')) b.addEventListener('click', () => {
    ex.view = b.dataset.view; store.set('view', ex.view); renderGrid(ex); keep();
  });
  el.sort.value = ex.sort;
  el.sort.addEventListener('change', (e) => { ex.sort = e.target.value; store.set('sort', ex.sort); renderGrid(ex); keep(); });
  el.groups.setAttribute('aria-pressed', ex.groups);
  el.groups.addEventListener('click', (e) => {
    ex.groups = !ex.groups; store.set('groups', ex.groups ? '1' : '0');
    e.currentTarget.setAttribute('aria-pressed', ex.groups); renderGrid(ex); keep();
  });
  win.querySelector('.x-review-mode')?.addEventListener('click', () => {
    state.reviewing = !state.reviewing;
    for (const b of DESK.querySelectorAll('.x-review-mode')) {
      b.setAttribute('aria-pressed', state.reviewing);
      b.textContent = state.reviewing ? 'Review: ON (click marks)' : 'Review: off';
    }
    document.body.classList.toggle('reviewing', state.reviewing);
  });
  win.querySelector('.x-review-only')?.addEventListener('click', (e) => {
    ex.reviewOnly = !ex.reviewOnly;
    e.currentTarget.setAttribute('aria-pressed', ex.reviewOnly);
    renderGrid(ex);
  });
  el.grid.addEventListener('click', (e) => {
    const h = e.target.closest('.group-head');
    if (h) {
      const k = h.dataset.group;
      if (!state.collapsed.delete(k)) state.collapsed.add(k);
      store.set('collapsed', JSON.stringify([...state.collapsed]));
      return renderGrid(ex);
    }
    const b = e.target.closest('.item'); if (!b) return;
    const icon = findIcon(b.dataset.cat, b.dataset.name);
    if (state.reviewing && state.review) { saveReview(icon, !marked(icon)); return; }
    for (const s of el.grid.querySelectorAll('.item.selected')) s.classList.remove('selected');
    b.classList.add('selected');
    el.sel.textContent = icon.n;
    openProps(icon);
  });
}

// ---------- Window manager ----------
// The page is a desktop. Every window floats on it: drag by the title bar,
// resize from the corner, minimize into its button on the panel, maximize,
// restore and close. The layout is saved after each change and comes back on
// reload.
const DESK = $('desk');
const DEFAULTS = { // default width (and height) per window kind
  welcome: { w: 860 }, browser: { w: 1100, h: 760 }, install: { w: 760, h: 760 },
  about: { w: 620 }, display: { w: 480 }, props: { w: 440 },
  plasma: { w: 780, h: 720 }, decoration: { w: 720, h: 700 },
};
const wm = {
  z: 10, cascade: 0, restoring: false, saveTimer: 0,
  small: matchMedia('(max-width: 860px)'),
  props: new Map(), // "cat/name" -> Properties window
  pending: [], // saved Properties windows waiting for the icon list
  scroll: new Map(), // id -> saved scroll, until the window's content is there
  seq: 0, // opening order, for the panel's task buttons
  peeked: [], // windows minimized by "Show desktop", restored by a second click
};
const winId = (win) => win.dataset.win;
// The part of a window that scrolls: the icon pane, or the window body.
const scroller = (win) => win.querySelector('.pane') || win.querySelector('.window-body');
const winKind = (id) => (id.startsWith('props:') ? 'props' : isExplorer(id) ? 'browser' : id);
const findWin = (id) => DESK.querySelector(`.win[data-win="${CSS.escape(id)}"]`);
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const deskSize = () => ({ w: DESK.clientWidth, h: DESK.clientHeight });
// Height of the floating panel plus its gaps: windows may go under it, but
// open above it and keep their title bar out from under it.
const barH = () => parseInt(getComputedStyle(document.documentElement).getPropertyValue('--bar-h'), 10) || 60;
const leftEdge = () => (wm.small.matches ? 8 : $('shortcuts').offsetWidth + 20);

// Title-bar glyphs: the Pixel2000 decoration's 3 x 3 cell patterns, drawn as
// 4 px cells in a 20 px key ('#' = ink).
const glyph = (rows) => `<svg viewBox="0 0 3 3" width="12" height="12" shape-rendering="crispEdges" fill="currentColor" aria-hidden="true">${
  rows.flatMap((r, y) => [...r].map((c, x) => (c === '#' ? `<rect x="${x}" y="${y}" width="1" height="1"/>` : ''))).join('')}</svg>`;
const DECO = {
  minimize: ['...', '...', '###'], maximize: ['###', '#.#', '###'], restore: ['.##', '##.', '#..'],
  close: ['#.#', '.#.', '#.#'], keepabove: ['.#.', '###', '...'], keepbelow: ['...', '###', '.#.'],
  alldesktops: ['#.#', '...', '#.#'], shade: ['###', '...', '...'], help: ['##.', '.#.', '...'],
};
const GLYPH = { min: glyph(DECO.minimize), max: glyph(DECO.maximize), restore: glyph(DECO.restore), close: glyph(DECO.close) };
// Resize from any edge or corner of the frame, as KWin does.
const EDGES = ['n', 's', 'e', 'w', 'ne', 'nw', 'se', 'sw'];

function rect(win) {
  return { x: win.offsetLeft, y: win.offsetTop, w: win.offsetWidth, h: win.offsetHeight };
}
function setRect(win, r) {
  for (const [k, prop] of [['x', 'left'], ['y', 'top'], ['w', 'width'], ['h', 'height']]) {
    if (r[k] != null) win.style[prop] = Math.round(r[k]) + 'px';
  }
}

// Give a window its title buttons, grip and drag handling.
function makeWin(win, id) {
  win.dataset.win = id;
  win.classList.add('win');
  const sizable = !win.classList.contains('dialog');
  // The contents sit in a clipping box, so nothing spills past the frame when
  // the window is made small. The resize grips stay outside it.
  const clip = document.createElement('div');
  clip.className = 'win-clip';
  clip.append(...win.childNodes);
  win.append(clip);
  const bar = win.querySelector('.titlebar');
  let tb = bar.querySelector('.title-buttons');
  if (!tb) { tb = document.createElement('span'); tb.className = 'title-buttons'; bar.append(tb); }
  tb.innerHTML =
    `<button class="tb-min" data-min aria-label="Minimize" title="Minimize">${GLYPH.min}</button>` +
    `<button class="tb-max" data-max aria-label="Maximize" title="Maximize"${sizable ? '' : ' disabled'}>${GLYPH.max}</button>` +
    `<button class="close" data-close aria-label="Close" title="Close">${GLYPH.close}</button>`;
  if (sizable) {
    for (const dir of EDGES) {
      const grip = document.createElement('span');
      grip.className = `grip grip-${dir}`;
      grip.addEventListener('pointerdown', (e) => startDrag(e, win, dir));
      win.append(grip);
    }
    bar.addEventListener('dblclick', (e) => { if (!e.target.closest('button')) toggleMax(win); });
  }
  bar.addEventListener('pointerdown', (e) => { if (!e.target.closest('button')) startDrag(e, win, 'move'); });
  win.addEventListener('pointerdown', () => focusWin(win));
  return win;
}

function startDrag(e, win, mode) {
  if (e.button !== 0 || wm.small.matches || win.classList.contains('max')) return;
  e.preventDefault();
  focusWin(win);
  const el = e.currentTarget;
  const r = rect(win), d = deskSize(), x0 = e.clientX, y0 = e.clientY;
  try { el.setPointerCapture(e.pointerId); } catch { /* synthetic event */ }
  const move = (ev) => {
    const dx = ev.clientX - x0, dy = ev.clientY - y0;
    if (mode === 'move') setRect(win, { x: clamp(r.x + dx, 80 - r.w, d.w - 80), y: clamp(r.y + dy, 0, d.h - barH() - 30) });
    else {
      // mode is the edge being dragged: any mix of n, s, e and w.
      const n = {};
      if (mode.includes('e')) n.w = clamp(r.w + dx, 300, d.w - r.x);
      if (mode.includes('s')) n.h = clamp(r.h + dy, 160, d.h - r.y);
      if (mode.includes('w')) { n.w = clamp(r.w - dx, 300, r.x + r.w); n.x = r.x + r.w - n.w; }
      if (mode.includes('n')) { n.h = clamp(r.h - dy, 160, r.y + r.h); n.y = r.y + r.h - n.h; }
      setRect(win, n);
    }
  };
  const up = () => {
    el.removeEventListener('pointermove', move);
    el.removeEventListener('pointerup', up);
    el.removeEventListener('pointercancel', up);
    save();
  };
  el.addEventListener('pointermove', move);
  el.addEventListener('pointerup', up);
  el.addEventListener('pointercancel', up);
}

function focusWin(win) {
  for (const w of DESK.querySelectorAll('.win.active')) if (w !== win) w.classList.remove('active');
  win.classList.add('active');
  if (!win.dataset.opened) win.dataset.opened = ++wm.seq;
  if (+win.style.zIndex !== wm.z) win.style.zIndex = ++wm.z;
  wm.peeked = [];
  save();
}

function focusTop() {
  const open = [...DESK.querySelectorAll('.win:not([hidden])')];
  if (!open.length) return;
  focusWin(open.reduce((a, b) => (+a.style.zIndex > +b.style.zIndex ? a : b)));
}

// Open at a cascading spot near the middle of the free desktop.
function place(win) {
  const def = DEFAULTS[winKind(winId(win))] || { w: 600 };
  const d = deskSize(), left = leftEdge(), k = wm.cascade++ % 6;
  const w = Math.min(def.w, d.w - left - 12);
  const x = clamp(left + (d.w - left - w) / 2 - 60 + k * 28, left, Math.max(left, d.w - w - 8));
  const free = d.h - barH();
  const y = clamp(24 + k * 28, 8, Math.max(8, free - 200));
  setRect(win, { x, y, w, h: def.h ? Math.min(def.h, free - y - 12) : null });
}

// Keep a window reachable after the browser window shrinks.
// Works from the saved style, not the layout: hidden and minimized windows
// measure 0 x 0 and must keep their size.
function clampWin(win) {
  if (!win.style.left) return;
  const d = deskSize(), n = (v) => parseInt(v, 10);
  const minW = win.classList.contains('dialog') ? 260 : 300;
  const w = clamp(n(win.style.width) || minW, Math.min(minW, d.w - 8), d.w - 8);
  setRect(win, { w, x: clamp(n(win.style.left), 80 - w, d.w - 80), y: clamp(n(win.style.top) || 0, 0, Math.max(0, d.h - barH() - 30)) });
  if (win.style.height) setRect(win, { h: clamp(n(win.style.height), 160, Math.max(160, d.h - 8)) });
}

function showWin(win) {
  if (win.classList.contains('min')) { restoreMin(win); return; }
  if (win.hidden && !win.style.left) place(win);
  win.hidden = false;
  focusWin(win);
  applyScroll();
}

// ---------- Minimize: the window shrinks into its panel button ----------
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
const screenRect = (el) => {
  const r = el.getBoundingClientRect();
  return { x: r.left, y: r.top, w: r.width, h: r.height };
};
const taskButton = (win) => $('tasks').querySelector(`[data-task="${CSS.escape(winId(win))}"]`);

// The classic caption zoom: a title bar steps from one spot to the other in
// a few hard frames (no easing, no blur).
function zoomCaption(win, from, to, done) {
  if (wm.restoring || reduceMotion.matches || !from || !to) { done(); return; }
  const ghost = document.createElement('div');
  ghost.className = 'zoom-ghost';
  ghost.innerHTML = `${winIcon(win, 16)}<span></span>`;
  ghost.querySelector('span:last-child').textContent = win.querySelector('.titlebar h1, .titlebar h2').textContent;
  document.body.append(ghost);
  const FRAMES = 7;
  let k = 0;
  const step = () => {
    const t = k / FRAMES;
    setRect(ghost, {
      x: from.x + (to.x - from.x) * t, y: from.y + (to.y - from.y) * t,
      w: from.w + (to.w - from.w) * t, h: from.h + (to.h - from.h) * t,
    });
    if (k++ < FRAMES) setTimeout(step, 28);
    else { ghost.remove(); done(); }
  };
  step();
}

function minimize(win) {
  if (win.classList.contains('min')) return;
  const from = win.hidden ? null : screenRect(win.querySelector('.titlebar'));
  win.classList.add('min');
  win.classList.remove('active');
  win.hidden = true;
  focusTop();
  renderTasks();
  const btn = taskButton(win);
  zoomCaption(win, from, btn && screenRect(btn), () => {});
  save();
}

function restoreMin(win, max = false) {
  const btn = taskButton(win);
  win.classList.remove('min');
  const from = btn && screenRect(btn);
  if (max) win.classList.add('max');
  // Measure the title bar where it will land, then show the window after the zoom.
  win.style.visibility = 'hidden';
  win.hidden = false;
  if (max) toggleMax(win, true); else focusWin(win);
  applyScroll();
  const to = screenRect(win.querySelector('.titlebar'));
  zoomCaption(win, from, to, () => { win.style.visibility = ''; });
}

// ---------- Panel: task buttons, tray, clock, show desktop ----------
let tasksQueued = false;
function renderTasks() {
  tasksQueued = false;
  const wins = [...DESK.querySelectorAll('.win')]
    .filter((w) => !w.hidden || w.classList.contains('min'))
    .sort((a, b) => (+a.dataset.opened || 0) - (+b.dataset.opened || 0));
  $('tasks').innerHTML = wins.map((w) => {
    const title = w.querySelector('.titlebar h1, .titlebar h2').textContent;
    const state = w.classList.contains('min') ? ' min' : w.classList.contains('active') ? ' active' : '';
    return `<button class="task${state}" data-task="${winId(w)}" title="${esc(title)}" aria-label="${esc(title)}"${state === ' active' ? ' aria-pressed="true"' : ''}>${winIcon(w, 28)}</button>`;
  }).join('');
}
function queueTasks() {
  if (tasksQueued) return;
  tasksQueued = true;
  requestAnimationFrame(renderTasks);
}

function bindPanel() {
  $('tasks').addEventListener('click', (e) => {
    const b = e.target.closest('[data-task]');
    const win = b && findWin(b.dataset.task);
    if (!win) return;
    if (win.classList.contains('min')) restoreMin(win);
    else if (win.classList.contains('active')) minimize(win);
    else focusWin(win);
  });
  // Tray icons are a demo: each opens its own Properties.
  for (const b of document.querySelectorAll('[data-tray]')) {
    b.addEventListener('click', () => {
      const icon = findIcon('tray', b.dataset.tray);
      if (icon) openProps(icon);
    });
  }
  $('show-desktop').addEventListener('click', showDesktop);
  $('scheme-toggle').addEventListener('click', () => {
    setScheme(document.documentElement.dataset.scheme === 'dark' ? 'light' : 'dark');
  });
  applyScheme();
  const tick = () => {
    const now = new Date();
    $('clock').querySelector('.clock-time').textContent = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    $('clock').querySelector('.clock-date').textContent = now.toLocaleDateString([], { day: 'numeric', month: 'short' });
    $('clock').title = now.toLocaleDateString([], { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
  };
  tick();
  setInterval(tick, 15000);
  bindKickoff();
}

// Show desktop: minimize everything; a second click brings the same windows back.
function showDesktop() {
  if (wm.peeked.length) {
    const back = wm.peeked;
    wm.peeked = [];
    for (const win of back) if (win.isConnected && win.classList.contains('min')) restoreMin(win);
    wm.peeked = [];
    return;
  }
  const open = [...DESK.querySelectorAll('.win:not([hidden])')]
    .sort((a, b) => (+a.style.zIndex || 0) - (+b.style.zIndex || 0));
  for (const win of open) minimize(win);
  wm.peeked = open;
}

// ---------- Application Launcher (simple Kickoff) ----------
const FAVORITES = ['firefox', 'org.kde.dolphin', 'org.kde.konsole', 'systemsettings', 'org.kde.kate',
  'org.videolan.VLC', 'gimp', 'org.gimp.GIMP', 'steam', 'thunderbird', 'org.kde.okular', 'obsidian',
  'code', 'com.discordapp.Discord', 'org.telegram.desktop', 'org.kde.spectacle'];
const PLACES = [
  { open: 'welcome', name: 'Pixel2000', sub: 'The whole pack', icon: 'preferences/preferences-desktop-theme-global.svg' },
  { open: 'browser', name: 'Icons', sub: 'Browse every icon', icon: 'preferences/preferences-desktop-icons.svg' },
  { open: 'plasma', name: 'Plasma style', sub: 'Panel, popups, controls', icon: 'preferences/preferences-desktop-plasma-theme.svg' },
  { open: 'decoration', name: 'Window decoration', sub: 'Frame and title buttons', icon: 'preferences/preferences-desktop-theme-windowdecorations.svg' },
  { open: 'display', name: 'Colours', sub: 'Pixel2000 and Pixel2000 Light', icon: 'preferences/preferences-desktop-color.svg' },
  { open: 'install', name: 'Install', sub: 'Get Pixel2000', icon: 'devices/drive-harddisk.svg' },
  { open: 'about', name: 'Read me', sub: 'The drawing rules', icon: 'mimetypes/text-x-nfo.svg' },
  { href: 'https://github.com/craftpip/pixel2000', name: 'Source', sub: 'GitHub repository', icon: 'places/folder-network.svg' },
];
const ko = { tab: 'apps', cat: 'favorites' };
const esc = (t) => String(t).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');

// "org.kde.dolphin" -> "Dolphin"; labels from the theme win.
function appName(i) {
  if (i.label) return i.label;
  let n = i.n;
  if (/^(org|com|io|net|dev|app|de|im|fr|me|re)\./.test(n)) {
    const parts = n.split('.');
    n = parts.pop();
    if (/^(desktop|app|client|gui|qt|gtk)$/i.test(n) && parts.length > 1) n = parts.pop(); // org.telegram.desktop
  }
  n = n.replace(/[-_]+/g, ' ');
  return n.charAt(0).toUpperCase() + n.slice(1);
}
const apps = () => state.icons.filter((i) => i.c === 'apps' && !i.n.endsWith('.tray'));

function renderKickoff() {
  const q = $('ko-search').value.trim().toLowerCase();
  for (const t of document.querySelectorAll('[data-ko-tab]')) t.setAttribute('aria-selected', t.dataset.koTab === ko.tab);
  const appsCat = state.categories.find((c) => c.id === 'apps');
  const groups = (appsCat?.groups || []).filter((g) => apps().some((i) => i.g === g));
  const cats = ko.tab === 'places' ? [] : [['favorites', 'Favorites', 'places/favorites.svg'], ['all', 'All Applications', 'places/folder.svg'],
    ...groups.map((g) => [g, g, null])];
  $('ko-cats').hidden = !!q || ko.tab === 'places';
  $('ko-cats').innerHTML = cats.map(([id, label, icon]) => {
    const first = icon ? null : apps().find((i) => i.g === id);
    const img = icon ? `${THEME}/scalable/${icon}` : first ? src(first) : `${THEME}/scalable/places/folder.svg`;
    return `<button class="ko-cat" data-ko-cat="${esc(id)}" aria-current="${id === ko.cat}"><img src="${img}" alt="" width="16" height="16">${esc(label)}</button>`;
  }).join('');
  let rows;
  if (ko.tab === 'places' && !q) {
    rows = PLACES.map((pl, k) => `<button class="ko-item" data-ko-place="${k}" role="listitem"><img src="${THEME}/scalable/${pl.icon}" alt="" width="32" height="32"><span><b>${pl.name}</b><small>${pl.sub}</small></span></button>`);
  } else {
    let list = apps();
    if (q) list = list.filter((i) => appName(i).toLowerCase().includes(q) || i.n.toLowerCase().includes(q));
    else if (ko.cat === 'favorites') list = FAVORITES.map((n) => list.find((i) => i.n === n)).filter(Boolean);
    else if (ko.cat !== 'all') list = list.filter((i) => i.g === ko.cat);
    if (!q && ko.cat !== 'favorites') list = [...list].sort((a, b) => appName(a).localeCompare(appName(b)));
    rows = list.slice(0, 400).map((i) => `<button class="ko-item" data-ko-app="${esc(i.n)}" role="listitem" title="${esc(i.n)}"><img src="${src(i)}" alt="" width="32" height="32" loading="lazy"><span><b>${esc(appName(i))}</b><small>${esc(i.g || 'Application')}</small></span></button>`);
    if (!rows.length) rows = [`<p class="ko-empty">No results for “${esc(q)}”</p>`];
  }
  $('ko-list').innerHTML = rows.join('');
  $('ko-list').scrollTop = 0;
}

function toggleKickoff(open = $('kickoff').hidden) {
  $('kickoff').hidden = !open;
  $('launcher').setAttribute('aria-expanded', open);
  $('launcher').classList.toggle('open', open);
  if (open) {
    $('ko-search').value = '';
    renderKickoff();
    $('ko-search').focus({ preventScroll: true });
  }
}

function bindKickoff() {
  $('launcher').addEventListener('click', () => toggleKickoff());
  $('ko-search').addEventListener('input', renderKickoff);
  $('ko-search').addEventListener('keydown', (e) => {
    if (e.key === 'Enter') $('ko-list').querySelector('.ko-item')?.click();
  });
  const pickCat = (e) => {
    const b = e.target.closest('[data-ko-cat]');
    if (b && ko.cat !== b.dataset.koCat) { ko.cat = b.dataset.koCat; renderKickoff(); }
  };
  $('ko-cats').addEventListener('click', pickCat);
  $('ko-cats').addEventListener('mouseover', pickCat); // Kickoff switches on hover
  for (const t of document.querySelectorAll('[data-ko-tab]')) {
    t.addEventListener('click', () => { ko.tab = t.dataset.koTab; renderKickoff(); });
  }
  $('ko-list').addEventListener('click', (e) => {
    const b = e.target.closest('.ko-item');
    if (!b) return;
    toggleKickoff(false);
    if (b.dataset.koApp) { const icon = findIcon('apps', b.dataset.koApp); if (icon) openProps(icon); }
    else {
      const pl = PLACES[+b.dataset.koPlace];
      if (pl.href) window.open(pl.href, '_blank', 'noopener'); else openWin(pl.open);
    }
  });
  for (const b of document.querySelectorAll('[data-power]')) {
    b.addEventListener('click', () => {
      toggleKickoff(false);
      if (b.dataset.power === 'desktop') { wm.peeked = []; showDesktop(); }
      else for (const w of [...DESK.querySelectorAll('.win')]) if (!w.hidden || w.classList.contains('min')) closeWin(w);
    });
  }
  // Click anywhere else, or Escape, closes it.
  document.addEventListener('pointerdown', (e) => {
    if (!$('kickoff').hidden && !e.target.closest('#kickoff, #launcher')) toggleKickoff(false);
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !$('kickoff').hidden) { e.stopImmediatePropagation(); toggleKickoff(false); }
  }, true);
}

function openWin(id) {
  if (id === 'display') { openDisplay(); return; }
  if (id === 'browser') { showWin(createExplorer()); return; } // always a new window
  const win = findWin(id);
  if (win) showWin(win);
}

function unminimize(win) {
  win.classList.remove('min');
}

function toggleMax(win, on = !win.classList.contains('max')) {
  win.classList.toggle('max', on);
  const b = win.querySelector('.tb-max');
  b.innerHTML = on ? GLYPH.restore : GLYPH.max;
  b.title = on ? 'Restore' : 'Maximize';
  b.setAttribute('aria-label', b.title);
  focusWin(win);
}

function closeWin(win) {
  unminimize(win);
  win.classList.remove('active');
  if (win.classList.contains('dialog') || win.classList.contains('dynamic')) {
    if (win.classList.contains('props-win')) wm.props.delete(win.dataset.key);
    explorers.get(winId(win))?.io?.disconnect();
    explorers.delete(winId(win));
    wm.scroll.delete(winId(win));
    win.remove();
  } else {
    win.hidden = true;
    delete win.dataset.opened;
    resetWin(win);
  }
  focusTop();
  queueTasks();
  save();
}

// A closed window opens fresh next time: default place and size, scrolled to
// the top. (Minimize keeps it all. Explorers are removed on close instead.)
function resetWin(win) {
  for (const k of ['left', 'top', 'width', 'height']) win.style[k] = '';
  if (win.classList.contains('max')) toggleMax(win, false);
  win.classList.remove('active');
  wm.scroll.set(winId(win), 0); // applied when it opens again
}

// Saved layout: open and minimized windows in stacking order, bottom first.
function save() {
  queueTasks();
  if (wm.restoring || wm.pending.length) return; // don't drop windows still loading
  clearTimeout(wm.saveTimer);
  wm.saveTimer = setTimeout(() => {
    const wins = [...DESK.querySelectorAll('.win')]
      .filter((w) => !w.hidden || w.classList.contains('min'))
      .sort((a, b) => (+a.style.zIndex || 0) - (+b.style.zIndex || 0))
      .map((w) => ({
        id: winId(w),
        x: parseInt(w.style.left, 10), y: parseInt(w.style.top, 10), w: parseInt(w.style.width, 10),
        h: w.style.height ? parseInt(w.style.height, 10) : null,
        max: w.classList.contains('max'),
        min: w.classList.contains('min') ? 0 : -1,
        o: +w.dataset.opened || 0,
        top: (wm.scroll.has(winId(w)) ? wm.scroll.get(winId(w)) : scroller(w)?.scrollTop) || 0,
        ...(explorers.has(winId(w)) ? { ex: exSettings(explorers.get(winId(w))) } : {}),
      }));
    store.set('desk', JSON.stringify({ v: 1, wins }));
  }, 120);
}

// The window for a saved id, created if it is a pop-up or an explorer.
function winFor(id, saved = {}) {
  if (id === 'display') return ensureDisplay();
  if (isExplorer(id)) return explorers.has(id) ? null : createExplorer(saved.ex, id);
  if (id.startsWith('props:')) {
    const [c, ...rest] = id.slice(6).split('/');
    const icon = state.icons.find((i) => i.c === c && i.n === rest.join('/'));
    return icon ? ensureProps(icon) : null;
  }
  const win = findWin(id);
  return win && !win.classList.contains('dialog') ? win : null;
}

function restoreDesk() {
  let saved = null;
  try { saved = JSON.parse(store.get('desk', 'null')); } catch { saved = null; }
  wm.restoring = true;
  if (!saved || saved.v !== 1 || !Array.isArray(saved.wins)) {
    // First visit: the pack at a glance.
    showWin(findWin('welcome'));
  } else {
    const minimized = [];
    for (const s of saved.wins) {
      // Properties windows need the icon list; they come back once it loads.
      if (String(s.id).startsWith('props:') && !state.icons.length) { wm.pending.push([s, ++wm.z]); continue; }
      const win = winFor(String(s.id), s);
      if (!win) continue;
      if (Number.isFinite(s.x) && s.w >= 200) setRect(win, { x: s.x, y: s.y, w: s.w, h: Number.isFinite(s.h) && s.h >= 120 ? s.h : null });
      else place(win);
      clampWin(win);
      if (s.max && !win.classList.contains('dialog')) toggleMax(win, true);
      if (s.o) { win.dataset.opened = s.o; wm.seq = Math.max(wm.seq, s.o); }
      win.hidden = false;
      focusWin(win);
      if (s.top > 0) wm.scroll.set(winId(win), s.top);
      if (s.min >= 0) minimized.push([s.min, win]);
    }
    for (const [, win] of minimized) minimize(win);
    applyScroll([...explorers.keys()]); // the icon grids aren't drawn yet
  }
  wm.restoring = false;
  save();
}

// Put saved scroll positions back once the windows have their content.
// Minimized windows have no layout yet; they keep theirs until restored.
function applyScroll(skip = []) {
  for (const [id, top] of [...wm.scroll]) {
    const win = findWin(id);
    if (!win || skip.includes(id) || win.hidden) continue;
    if (explorers.has(id)) fillTo(explorers.get(id), top);
    scroller(win).scrollTop = top;
    wm.scroll.delete(id);
  }
}

function restorePending() {
  const list = wm.pending.splice(0);
  if (!list.length) return;
  wm.restoring = true;
  const top = Math.max(...[...DESK.querySelectorAll('.win:not([hidden])')].map((w) => +w.style.zIndex || 0), 0);
  for (const [s, z] of list) {
    const win = winFor(String(s.id));
    if (!win) continue;
    if (Number.isFinite(s.x) && s.w >= 200) setRect(win, { x: s.x, y: s.y, w: s.w }); else place(win);
    clampWin(win);
    if (s.o) { win.dataset.opened = s.o; wm.seq = Math.max(wm.seq, s.o); }
    win.hidden = false;
    win.style.zIndex = z;
    if (s.top > 0) wm.scroll.set(winId(win), s.top);
    if (z > top) focusWin(win);
    if (s.min >= 0) minimize(win);
  }
  wm.restoring = false;
  save();
}

function bindDesk() {
  for (const win of DESK.querySelectorAll('section.window:not(.dialog)')) if (win.id) makeWin(win, win.id);
  const activate = (ic) => {
    if (ic.dataset.open) openWin(ic.dataset.open);
    else if (ic.href) window.open(ic.href, '_blank', 'noopener');
  };
  // Desktop icons open on a single click (or Enter).
  DESK.addEventListener('click', (e) => {
    const ic = e.target.closest('.desk-icon');
    for (const s of DESK.querySelectorAll('.desk-icon.selected')) if (s !== ic) s.classList.remove('selected');
    if (!ic) return;
    if (ic.tagName === 'A') e.preventDefault();
    ic.classList.add('selected');
    activate(ic);
  });
  // Scroll events don't bubble, so listen in the capture phase.
  DESK.addEventListener('scroll', (e) => {
    const win = e.target.closest?.('.win');
    if (win && e.target === scroller(win)) { wm.scroll.delete(winId(win)); save(); }
  }, true);
  window.addEventListener('resize', () => {
    for (const w of DESK.querySelectorAll('.win')) clampWin(w);
  });
}

// ---------- Display Properties: site colour scheme ----------
// Preference is 'system' (follow the OS light/dark setting), 'light' or 'dark'.
const SCHEMES = ['system', 'light', 'dark'];
const osDark = window.matchMedia('(prefers-color-scheme: dark)');
function applyScheme() {
  const pref = store.get('scheme', 'system');
  const dark = pref === 'dark' || (pref === 'system' && osDark.matches);
  if (dark) document.documentElement.dataset.scheme = 'dark';
  else delete document.documentElement.dataset.scheme;
  // Tray switch: shows the mode a click moves to.
  const t = $('scheme-toggle');
  if (t) {
    t.title = dark ? 'Switch to light mode' : 'Switch to dark mode';
    t.querySelector('.mono').style.setProperty('--src', `url('${THEME}/scalable/status/${dark ? 'redshift-status-day' : 'redshift-status-on'}.svg')`);
  }
  const sel = $('scheme');
  if (sel) sel.value = SCHEMES.includes(pref) ? pref : 'system';
  for (const b of document.querySelectorAll('[data-scheme-pick]')) b.setAttribute('aria-checked', (b.dataset.schemePick === 'dark') === dark);
  const sw = $('swatches');
  if (sw) {
    sw.innerHTML = SWATCHES[dark ? 'dark' : 'light'].map(([name, hex]) =>
      `<span class="swatch"><i style="background:${hex}"></i><span>${name}<br><code>${hex}</code></span></span>`).join('');
  }
}
// The colour schemes' main roles (Pixel2000.colors, Pixel2000Light.colors).
const SWATCHES = {
  light: [['Window', '#d4d0c8'], ['View', '#ffffff'], ['Button', '#dfdcd4'], ['Text', '#000000'],
    ['Selection', '#b5d5f5'], ['Focus', '#1084d0'], ['Title bar', '#000080'], ['Title fade', '#1084d0']],
  dark: [['Window', '#2e3237'], ['View', '#25282c'], ['Button', '#3a3f46'], ['Text', '#eff0f1'],
    ['Selection', '#0c3a8f'], ['Focus', '#1084d0'], ['Hover', '#5ab4f0'], ['Panel', '#202326']],
};
function setScheme(name) {
  store.set('scheme', SCHEMES.includes(name) ? name : 'system');
  applyScheme();
}
osDark.addEventListener('change', applyScheme); // follow the OS live

function ensureDisplay() {
  let win = $('display');
  if (!win) {
    win = $('display-tpl').content.firstElementChild.cloneNode(true);
    win.hidden = true;
    DESK.append(win);
    makeWin(win, 'display');
    const sel = win.querySelector('#scheme');
    sel.value = SCHEMES.includes(store.get('scheme', 'system')) ? store.get('scheme', 'system') : 'system';
    sel.addEventListener('change', () => setScheme(sel.value));
    for (const b of win.querySelectorAll('[data-scheme-pick]')) b.addEventListener('click', () => setScheme(b.dataset.schemePick));
    applyScheme();
  }
  return win;
}

function openDisplay() {
  const win = ensureDisplay();
  showWin(win);
  win.querySelector('#scheme').focus({ preventScroll: true });
}

// ---------- Properties windows ----------
// Create (or reuse) the Properties window for an icon without showing it.
function ensureProps(icon, win) {
  const key = `${icon.c}/${icon.n}`;
  const open = wm.props.get(key);
  if (open && open !== win) return open;
  if (!win) {
    win = $('props-tpl').content.firstElementChild.cloneNode(true);
    win.hidden = true;
    DESK.append(win);
    makeWin(win, 'props:' + key);
  } else {
    wm.props.delete(win.dataset.key);
    win.dataset.win = 'props:' + key;
    save();
  }
  win.dataset.key = key;
  wm.props.set(key, win);
  fillProps(win, icon);
  return win;
}

function openProps(icon, win) {
  win = ensureProps(icon, win);
  showWin(win);
  win.querySelector('[data-close].default').focus({ preventScroll: true });
}

function fillProps(win, icon) {
  const q = (c) => win.querySelector(c);
  const dark = isDark(icon);
  q('.p-title').textContent = `${icon.n}.svg Properties`;
  q('.p-icon-small').innerHTML = iconEl(icon, 18);
  q('.p-big').innerHTML = iconEl(icon, 64);
  q('.props-head').classList.toggle('tray', dark);
  q('.p-name').value = icon.n;
  q('.p-type').textContent = TYPE_NAMES[icon.c] + (icon.c !== 'tray' && dark ? ' (for the panel)' : '') +
    (icon.m && icon.c !== 'tray' ? ' · follows light/dark' : '');
  q('.p-path').innerHTML = `<code>${src(icon).split('?')[0]}</code>`;
  q('.p-download').href = src(icon);
  q('.p-download').setAttribute('download', icon.n + '.svg');
  const sizes = dark ? [16, 22, 24, 32, 48] : [16, 22, 24, 32, 48, 96];
  q('.p-sizes').innerHTML = sizes.map((s) => {
    const own = icon.s && icon.s.includes(s);
    const glyph = own ? `<img src="${smallSrc(icon, s)}" width="${s}" height="${s}" alt="${s} px">` : iconEl(icon, s);
    return `<figure><span class="chip${dark ? ' dark' : ''}">${glyph}</span><figcaption>${s}${own ? '*' : ''}</figcaption></figure>`;
  }).join('') + (icon.s ? '<p class="label" style="flex-basis:100%;margin:0">* separately drawn small size</p>' : '');
  renderFamily(win, icon);
  if (state.review) {
    const box = q('.p-review'); box.hidden = false;
    const m = marked(icon);
    q('.p-redo').checked = !!m;
    q('.p-note').value = m ? m.note : '';
    q('.p-redo').onchange = (e) => saveReview(icon, e.target.checked, q('.p-note').value);
    q('.p-note').onchange = (e) => saveReview(icon, q('.p-redo').checked || !!e.target.value.trim(), e.target.value);
  }
}

// An app and its panel tray glyphs, shown together in the Properties window.
function familyMember(path, parent) {
  const [folder, n] = path.split('/');
  const cat = folder === 'status' ? 'tray' : 'apps';
  return state.icons.find((i) => i.n === n && i.c === cat) || { n, c: cat, p: parent };
}

function renderFamily(win, icon) {
  const app = icon.t ? icon : icon.p && state.icons.find((i) => i.n === icon.p && i.c === 'apps');
  const box = win.querySelector('.p-family');
  if (!app || !app.t) { box.hidden = true; return; }
  const members = [app, ...app.t.map((p) => familyMember(p, app.n))];
  const list = win.querySelector('.p-family-list');
  list.innerHTML = members.map((m, k) => {
    const cur = m.n === icon.n && m.c === icon.c;
    return `<button class="member${cur ? ' current' : ''}" data-k="${k}" title="${m.n}"${cur ? ' aria-current="true"' : ''}>
      <span class="chip${isDark(m) ? ' dark' : ''}">${iconEl(m, 32)}</span>
      <span class="cap">${k === 0 ? 'App icon' : m.n}</span></button>`;
  }).join('');
  for (const b of list.querySelectorAll('.member')) {
    b.addEventListener('click', () => openProps(members[+b.dataset.k], win));
  }
  box.hidden = false;
}

async function copy(text, btn) {
  try { await navigator.clipboard.writeText(text); } catch { return; }
  const old = btn.textContent; btn.textContent = 'Copied!';
  setTimeout(() => { btn.textContent = old; }, 1200);
}

// The Window decoration window: title buttons in every state.
function renderDecoration() {
  const key = (k, cls = '') => `<i class="${cls}">${glyph(DECO[k])}</i>`;
  for (const tb of document.querySelectorAll('[data-demo-buttons]')) tb.innerHTML = key('minimize') + key('maximize') + key('close');
  const names = { minimize: 'Minimize', maximize: 'Maximize', restore: 'Restore', close: 'Close', keepabove: 'Keep above',
    keepbelow: 'Keep below', alldesktops: 'All desktops', shade: 'Shade', help: 'Help' };
  const cell = (k, cls, off = false) => `<span class="bar-cell${off ? ' off' : ''}"><span class="title-buttons">${key(k, cls)}</span></span>`;
  $('deco-table').innerHTML = '<span class="h n">Button</span><span class="h">Normal</span><span class="h">Hover</span><span class="h">Pressed</span><span class="h">Inactive</span>' +
    Object.entries(names).map(([k, n]) => `<span class="n">${n}</span>${cell(k, '')}${cell(k, 'hover')}${cell(k, 'pressed')}${cell(k, '', true)}`).join('');
}

function bind() {
  // One set of handlers for every window, including Properties windows added later.
  document.addEventListener('click', (e) => {
    const close = e.target.closest('[data-close]');
    if (close) { closeWin(close.closest('.win')); return; }
    const min = e.target.closest('[data-min]');
    if (min) { minimize(min.closest('.win')); return; }
    const max = e.target.closest('[data-max]');
    if (max) { toggleMax(max.closest('.win')); return; }
    const cp = e.target.closest('.p-copy');
    if (cp) { copy(cp.closest('.window').querySelector('.p-name').value, cp); return; }
    // In-page links such as "Install…" open that window instead of scrolling.
    const link = e.target.closest('a[href^="#"]');
    const id = link && link.getAttribute('href').slice(1);
    if (id && (id === 'display' || id === 'browser' || findWin(id))) { e.preventDefault(); openWin(id); }
  });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    const top = DESK.querySelector('.win.dialog.active:not([hidden])');
    if (top) closeWin(top);
  });
  for (const b of document.querySelectorAll('[data-copy]')) {
    b.addEventListener('click', () => copy($(b.dataset.copy).textContent, b));
  }
}

function renderCoverage(coverage) {
  const number = new Intl.NumberFormat();
  const { covered, total } = coverage;
  const percent = (100 * covered / total).toFixed(1);
  $('coverage-summary').textContent = `${percent}% theme coverage · ${number.format(covered)} of ${number.format(total)} names covered`;
  const meter = $('coverage-meter');
  meter.max = total;
  meter.value = covered;
  const labels = { 'apps-installed': 'Installed apps', apps: 'Breeze apps', mimetypes: 'File types' };
  for (const row of coverage.contexts) {
    const label = document.createElement('dt');
    label.textContent = labels[row.context] ?? row.context[0].toUpperCase() + row.context.slice(1);
    const count = document.createElement('dd');
    count.textContent = `${number.format(row.covered)} / ${number.format(row.total)}`;
    $('coverage-contexts').append(label, count);
  }
  $('coverage').hidden = false;
}

async function loadIcons() {
  const res = await fetch('../icons.json', { cache: 'no-cache' });
  const data = await res.json();
  state.icons = data.icons;
  state.icons.forEach((icon, rank) => { icon.rank = rank; });
  state.categories = data.categories;
  state.folders = Object.fromEntries(data.categories.map((c) => [c.id, c.folder]));
  return data;
}

// ---------- Live reload (dev server only) ----------
// The dev server answers api/version with one stamp for the drawings and one
// for the site's code. A new drawing stamp redraws every open window in
// place; a new code stamp reloads the page, which restores the saved layout.
// The public site has no api/version, so this never runs there.
async function liveReload() {
  const stamp = async () => {
    try {
      const res = await fetch('../api/version', { cache: 'no-store' });
      return res.ok && (res.headers.get('content-type') || '').includes('json') ? res.json() : null;
    } catch { return null; }
  };
  let last = await stamp();
  if (!last) return;
  setInterval(async () => {
    if (document.hidden) return;
    const now = await stamp();
    if (!now) return;
    if (now.site !== last.site) { save(); setTimeout(() => location.reload(), 200); return; }
    if (now.icons !== last.icons) { last = now; await refreshIcons(); }
  }, 2000);
}

async function refreshIcons() {
  try { await loadIcons(); } catch { return; }
  for (const ex of explorers.values()) {
    const pane = ex.win.querySelector('.pane'), top = pane.scrollTop;
    render(ex);
    fillTo(ex, top);
    pane.scrollTop = top;
  }
  for (const [key, win] of wm.props) {
    const [c, ...rest] = key.split('/');
    const icon = findIcon(c, rest.join('/'));
    if (icon) fillProps(win, icon);
  }
  if (!$('kickoff').hidden) renderKickoff();
  showStats();
  queueTasks();
}

function showStats() {
  const by = (c) => state.icons.filter((i) => i.c === c).length;
  $('pack-icons').textContent = `${state.icons.length.toLocaleString()} icons: apps, folders, file types, tray`;
  $('stats').textContent =
    `${by('folders')} folders · ${by('files')} file types · ${by('apps')} apps · ${by('drives') + by('toolbar')} drives & tools · ${by('emblems')} emblems · ${by('settings')} settings · ${by('tray')} tray icons · ${by('widgets')} widgets · ${by('emoji')} emoji · ${by('symbolic')} symbolic · ${state.icons.length} in all`;
}

async function main() {
  const query = new URLSearchParams(location.search).get('q');
  bind();
  renderDecoration();
  bindDesk();
  bindPanel();
  restoreDesk();
  // Each time the site is opened (a new tab or visit), the introduction comes
  // first, on top of any saved windows. A reload in the same tab keeps the
  // layout as it was, unless every window was closed: then the introduction
  // comes back, so the page is never an empty desktop.
  let opened = false;
  try { opened = sessionStorage.getItem('p2k.opened') === '1'; sessionStorage.setItem('p2k.opened', '1'); } catch { /* no storage */ }
  const empty = !DESK.querySelector('.win:not([hidden])') && !wm.pending.length;
  if (PREVIEW) document.body.classList.add('preview');
  else if ((!opened || empty) && query === null && !location.hash) showWin(findWin('welcome'));
  let data;
  try {
    data = await loadIcons();
    for (const ex of explorers.values()) if (ex.cat !== 'all' && !state.folders[ex.cat]) ex.cat = 'all'; // tab gone
  } catch {
    $('stats').textContent = 'Could not load the icon list.';
    wm.pending.length = 0;
    return;
  }
  showStats();
  if (data.coverage) renderCoverage(data.coverage);
  await loadReview();
  updateReviewCount();
  renderAll();
  restorePending();
  applyScroll();
  // A link such as ?q=steam_icon_#browser opens a new explorer with that
  // search. The address is then cleared, so a refresh brings back the saved
  // layout (a window closed after that stays closed).
  if (PREVIEW) {
    for (const w of [...DESK.querySelectorAll('.win:not([hidden])')]) closeWin(w);
    const d = deskSize(), left = leftEdge();
    const ex = createExplorer({ cat: 'apps', size: 48, view: 'icons', groups: false, sort: 'updated' });
    setRect(ex, { x: left, y: 24, w: Math.round(d.w * 0.52), h: d.h - 60 });
    showWin(ex);
    const pl = findWin('plasma');
    setRect(pl, { x: Math.round(left + d.w * 0.52 - 40), y: 90, w: Math.min(760, d.w - left - d.w * 0.52 + 20), h: d.h - 140 });
    showWin(pl);
    document.documentElement.dataset.ready = '1';
  } else if (query !== null) {
    const ex = explorers.get(winId(createExplorer({ q: query })));
    for (const icon of visible(ex)) state.collapsed.delete(`${icon.c}|${icon.g || 'Other'}`);
    renderGrid(ex);
    showWin(ex.win);
  } else if (location.hash) {
    openWin(location.hash.slice(1));
  }
  if (query !== null || location.hash) history.replaceState(null, '', location.pathname);
  liveReload();
}

main();
