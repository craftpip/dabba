// Pixel2000 homepage: the icon lab (groups, search, close-up) and the copy button.
const THEME = 'Pixel2000';
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

// A hand-picked first view: icons people recognise at a glance.
const FEATURED = `folder folder-documents folder-download folder-music folder-pictures folder-videos user-home user-trash-full
firefox org.mozilla.firefox google-chrome chromium org.kde.dolphin org.kde.konsole utilities-terminal org.kde.kate code
vlc org.videolan.VLC gimp org.gimp.GIMP inkscape org.inkscape.Inkscape blender obsidian md.obsidian.Obsidian discord
com.discordapp.Discord telegram org.telegram.desktop thunderbird libreoffice-writer libreoffice-calc steam spotify
com.spotify.Client systemsettings preferences-system org.kde.discover start-here-kde
application-pdf text-markdown text-x-python application-zip audio-x-generic video-x-generic image-x-generic
text-html application-vnd.openxmlformats-officedocument.wordprocessingml.document text-csv application-x-iso9660-image
drive-harddisk drive-removable-media media-optical computer network-workgroup printer`.split(/\s+/);

const GROUPS = [
  ['featured', 'Featured'], ['apps', 'Apps'], ['folders', 'Folders'], ['files', 'File types'],
  ['drives', 'Drives'], ['settings', 'Settings'], ['tray', 'Tray'], ['emoji', 'Emoji'],
];
const PAGE = 120;

const lab = { icons: [], folders: {}, labels: {}, group: 'featured', q: '', list: [], shown: 0, io: null };

function src(icon, size) {
  const folder = lab.folders[icon.c];
  const base = size && icon.s?.includes(size) ? `${size}x${size}` : 'scalable';
  const path = icon.f && !size ? icon.f : `${base}/${folder}/${icon.n}.svg`;
  return `${THEME}/${path}?v=${icon.v || 0}`;
}

function pick() {
  const q = lab.q.trim().toLowerCase();
  if (q) {
    return lab.icons.filter((i) => i.n.toLowerCase().includes(q) || i.label?.toLowerCase().includes(q)
      || i.al?.some((a) => a.toLowerCase().includes(q)));
  }
  if (lab.group === 'featured') {
    const by = new Map();
    for (const i of lab.icons) {
      by.set(i.n, i);
      for (const a of i.al || []) if (!by.has(a)) by.set(a, i);
    }
    const seen = new Set();
    return FEATURED.map((n) => by.get(n)).filter((i) => i && !seen.has(i) && seen.add(i));
  }
  return lab.icons.filter((i) => i.c === lab.group);
}

function render() {
  const wall = $('#icon-wall');
  lab.list = pick();
  lab.shown = 0;
  wall.innerHTML = '';
  wall.scrollTop = 0;
  if (!lab.list.length) {
    wall.innerHTML = `<p class="icon-empty">No icon matches “${esc(lab.q)}”. The set grows every week.</p>`;
    return;
  }
  more();
  if (!lab.q) select(lab.list[0], wall.firstElementChild);
}

function more() {
  const wall = $('#icon-wall');
  const end = Math.min(lab.shown + PAGE, lab.list.length);
  const html = [];
  for (let k = lab.shown; k < end; k++) {
    const i = lab.list[k];
    const name = i.label || i.n;
    html.push(`<button class="ic" data-k="${k}" aria-pressed="false" title="${esc(name)}"><img src="${src(i)}" alt="" width="48" height="48" loading="lazy"><span>${esc(name)}</span></button>`);
  }
  wall.querySelector('.sentinel')?.remove();
  wall.insertAdjacentHTML('beforeend', html.join(''));
  lab.shown = end;
  if (end < lab.list.length) {
    const s = document.createElement('span');
    s.className = 'sentinel';
    wall.append(s);
    lab.io.observe(s);
  }
}

function select(icon, el) {
  if (!icon) return;
  for (const b of document.querySelectorAll('.ic[aria-pressed="true"]')) b.setAttribute('aria-pressed', 'false');
  el?.setAttribute('aria-pressed', 'true');
  $('#zoom-img').src = src(icon);
  $('#zoom-name').textContent = icon.label || icon.n;
  const extra = icon.al?.length ? ` · ${icon.al.length} more name${icon.al.length > 1 ? 's' : ''}` : '';
  $('#zoom-meta').textContent = (lab.labels[icon.c] || '') + extra;
  $('#zoom-sizes').innerHTML = [16, 22, 32, 48].map((s) =>
    `<figure><img src="${src(icon, s)}" alt="" width="${s}" height="${s}"><figcaption>${s}</figcaption></figure>`).join('');
}

async function main() {
  // Copy button
  for (const b of document.querySelectorAll('[data-copy]')) {
    b.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(document.getElementById(b.dataset.copy).textContent);
        b.textContent = 'Copied';
        setTimeout(() => { b.textContent = 'Copy'; }, 1400);
      } catch { /* clipboard blocked: the command stays selectable */ }
    });
  }

  let data;
  try {
    data = await (await fetch('icons.json')).json();
  } catch {
    $('#icon-wall').innerHTML = '<p class="icon-empty">The icon list could not load.</p>';
    return;
  }
  for (const c of data.categories) { lab.folders[c.id] = c.folder; lab.labels[c.id] = c.label; }
  lab.icons = data.icons.filter((i) => i.c !== 'symbolic' && i.c !== 'animations');
  const count = data.icons.length.toLocaleString('en');
  $('#icon-count').textContent = count;
  $('#stat-icons').textContent = count;

  const chips = $('#icon-cats');
  chips.innerHTML = GROUPS.map(([id, label]) =>
    `<button class="chip" role="tab" data-g="${id}" aria-selected="${id === lab.group}">${label}</button>`).join('');
  chips.addEventListener('click', (e) => {
    const b = e.target.closest('.chip');
    if (!b) return;
    lab.group = b.dataset.g;
    lab.q = '';
    $('#icon-q').value = '';
    for (const c of chips.children) c.setAttribute('aria-selected', String(c === b));
    render();
  });

  let t;
  $('#icon-q').addEventListener('input', (e) => {
    clearTimeout(t);
    t = setTimeout(() => { lab.q = e.target.value; render(); }, 150);
  });

  const wall = $('#icon-wall');
  lab.io = new IntersectionObserver((es) => { if (es.some((x) => x.isIntersecting)) more(); }, { root: wall, rootMargin: '400px' });
  wall.addEventListener('click', (e) => {
    const b = e.target.closest('.ic');
    if (b) select(lab.list[+b.dataset.k], b);
  });
  render();
}

main();
