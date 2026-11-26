'use strict';

const THEME = 'Pixel2000';
const TAB_ICONS = {
  all: 'places/folder.svg',
  folders: 'places/folder-documents.svg',
  files: 'mimetypes/application-vnd.openxmlformats-officedocument.wordprocessingml.document.svg',
  apps: 'apps/win2k-white-tulip.svg',
  drives: 'devices/drive-harddisk.svg',
  toolbar: 'actions/view-list-icons.svg',
  tray: 'status/network-wireless.svg',
};
const TYPE_NAMES = {
  folders: 'Folder icon', files: 'File type icon', apps: 'Application icon',
  drives: 'Drive icon', toolbar: 'Toolbar icon', tray: 'Panel tray indicator (white on black)',
};

const $ = (id) => document.getElementById(id);
const store = {
  get(k, d) { try { return localStorage.getItem('p2k.' + k) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem('p2k.' + k, v); } catch { /* private mode */ } },
};

const state = {
  icons: [], categories: [], folders: {},
  cat: 'all', q: '', size: +store.get('size', 48), view: store.get('view', 'icons'),
  hideAliases: store.get('hideAliases', '1') === '1',
};

const isDark = (icon) => icon.c === 'tray' || icon.n.endsWith('.tray');
const src = (icon) => `${THEME}/scalable/${state.folders[icon.c]}/${icon.n}.svg`;
const smallSrc = (icon, s) => `${THEME}/${s}x${s}/${state.folders[icon.c]}/${icon.n}.svg`;

function visible() {
  const q = state.q.trim().toLowerCase();
  return state.icons.filter((i) =>
    (state.cat === 'all' || i.c === state.cat) &&
    (!state.hideAliases || !i.a) &&
    (!q || i.n.toLowerCase().includes(q)));
}

function renderTabs() {
  const counts = { all: 0 };
  for (const i of state.icons) {
    if (state.hideAliases && i.a) continue;
    counts.all++; counts[i.c] = (counts[i.c] || 0) + 1;
  }
  const tabs = [{ id: 'all', label: 'All' }, ...state.categories];
  $('tabs').innerHTML = tabs.map((t) => `
    <button class="tab" role="tab" data-cat="${t.id}" aria-selected="${t.id === state.cat}">
      <img src="${THEME}/scalable/${TAB_ICONS[t.id]}" alt=""${t.id === 'tray' ? ' style="background:#000"' : ''}>
      ${t.label} <span class="count">${counts[t.id] || 0}</span>
    </button>`).join('');
}

function renderGrid() {
  const list = visible();
  const grid = $('grid');
  const details = state.view === 'details';
  grid.className = 'grid' + (details ? ' details' : '');
  grid.style.setProperty('--size', state.size + 'px');
  grid.style.setProperty('--cell', Math.max(96, state.size + 48) + 'px');
  const label = Object.fromEntries(state.categories.map((c) => [c.id, c.label]));
  const rows = list.map((i) => {
    const s = details ? Math.min(state.size, 32) : state.size;
    const img = `<span class="well"><img src="${src(i)}" alt="" width="${s}" height="${s}" loading="lazy" decoding="async"${details ? ` style="width:${s}px;height:${s}px"` : ''}></span>`;
    const name = `<span class="name">${i.n}</span>`;
    const meta = details
      ? `<span class="meta">${label[i.c]}</span><span class="meta path">${i.a ? 'alias of ' + i.a : state.folders[i.c] + '/'}</span>`
      : '';
    return `<button class="item${isDark(i) ? ' tray' : ''}" role="listitem" data-name="${i.n}" data-cat="${i.c}" title="${i.n}">${img}${name}${meta}</button>`;
  });
  grid.innerHTML = (details && list.length
    ? '<div class="head"><span></span><span>Name</span><span>Type</span><span class="path">Notes</span></div>'
    : '') + rows.join('');
  $('empty').hidden = list.length > 0;
  $('empty-q').textContent = state.q;
  $('status-count').textContent = `${list.length} object(s)`;
  for (const b of document.querySelectorAll('[data-size]')) b.setAttribute('aria-pressed', +b.dataset.size === state.size);
  for (const b of document.querySelectorAll('[data-view]')) b.setAttribute('aria-pressed', b.dataset.view === state.view);
}

function render() { renderTabs(); renderGrid(); }

function openProps(icon) {
  const dark = isDark(icon);
  $('props-title').textContent = `${icon.n}.svg Properties`;
  $('props-icon-small').src = src(icon);
  $('props-big').src = src(icon);
  $('props-big').parentElement.classList.toggle('tray', dark);
  $('props-name').value = icon.n;
  $('props-type').textContent = TYPE_NAMES[icon.c] + (icon.c !== 'tray' && dark ? ' (white, for the panel)' : '');
  $('props-path').innerHTML = `<code>${src(icon)}</code>`;
  $('props-alias').textContent = icon.a ? icon.a : '—';
  $('props-download').href = src(icon);
  $('props-download').setAttribute('download', icon.n + '.svg');
  const sizes = dark ? [16, 22, 24, 32, 48] : [16, 24, 32, 48, 96];
  $('props-sizes').innerHTML = sizes.map((s) => {
    const own = icon.s && icon.s.includes(s);
    return `<figure><span class="chip${dark ? ' dark' : ''}"><img src="${own ? smallSrc(icon, s) : src(icon)}" width="${s}" height="${s}" alt="${s} px"></span><figcaption>${s}${own ? '*' : ''}</figcaption></figure>`;
  }).join('') + (icon.s ? '<p class="label" style="flex-basis:100%;margin:0">* separately drawn small size</p>' : '');
  $('status-sel').textContent = icon.n;
  const dlg = $('props');
  if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
  $('props-ok').focus();
}

function closeProps() { const d = $('props'); if (d.close) d.close(); else d.removeAttribute('open'); }

async function copy(text, btn) {
  try { await navigator.clipboard.writeText(text); } catch { return; }
  const old = btn.textContent; btn.textContent = 'Copied!';
  setTimeout(() => { btn.textContent = old; }, 1200);
}

function bind() {
  let t;
  $('search').addEventListener('input', (e) => {
    clearTimeout(t); t = setTimeout(() => { state.q = e.target.value; renderGrid(); }, 80);
  });
  $('tabs').addEventListener('click', (e) => {
    const b = e.target.closest('[data-cat]'); if (!b) return;
    state.cat = b.dataset.cat; render();
  });
  for (const b of document.querySelectorAll('[data-size]')) b.addEventListener('click', () => {
    state.size = +b.dataset.size; store.set('size', state.size); renderGrid();
  });
  for (const b of document.querySelectorAll('[data-view]')) b.addEventListener('click', () => {
    state.view = b.dataset.view; store.set('view', state.view); renderGrid();
  });
  $('hide-aliases').checked = state.hideAliases;
  $('hide-aliases').addEventListener('change', (e) => {
    state.hideAliases = e.target.checked; store.set('hideAliases', state.hideAliases ? '1' : '0'); render();
  });
  $('grid').addEventListener('click', (e) => {
    const b = e.target.closest('.item'); if (!b) return;
    for (const s of document.querySelectorAll('.item.selected')) s.classList.remove('selected');
    b.classList.add('selected');
    openProps(state.icons.find((i) => i.n === b.dataset.name && i.c === b.dataset.cat));
  });
  $('props-ok').addEventListener('click', closeProps);
  $('props-close').addEventListener('click', closeProps);
  $('props').addEventListener('click', (e) => { if (e.target === $('props')) closeProps(); });
  $('props-copy').addEventListener('click', (e) => copy($('props-name').value, e.target));
  for (const b of document.querySelectorAll('[data-copy]')) {
    b.addEventListener('click', () => copy($(b.dataset.copy).textContent, b));
  }
}

function clock() {
  const now = new Date();
  $('clock').textContent = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

async function main() {
  bind(); clock(); setInterval(clock, 15000);
  try {
    const res = await fetch('icons.json');
    const data = await res.json();
    state.icons = data.icons;
    state.categories = data.categories;
    state.folders = Object.fromEntries(data.categories.map((c) => [c.id, c.folder]));
  } catch {
    $('stats').textContent = 'Could not load the icon list.';
    return;
  }
  const unique = state.icons.filter((i) => !i.a).length;
  const by = (c) => state.icons.filter((i) => i.c === c && !i.a).length;
  $('stats').textContent =
    `${state.icons.length} icons · ${unique} unique · ${by('folders')} folders · ${by('files')} file types · ${by('apps')} apps · ${by('tray')} tray`;
  render();
}

main();
