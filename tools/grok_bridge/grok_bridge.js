// Grok bridge snippets (Dec 9, 2026). See README.md in this folder.
// Run each block in the named tab with Claude in Chrome's JavaScript tool.

// ---------------------------------------------------------------------------
// 1. HELPER TAB — after navigating to
//    drive.google.com/thumbnail?id=<DRIVE_FILE_ID>&sz=w1920
//    (it redirects to lh3.googleusercontent.com). Change NAME per still.
// ---------------------------------------------------------------------------
const NAME = 'C4_R01';
const blob = await (await fetch(location.href)).blob();
const db = await new Promise((resolve) => {
  const req = indexedDB.open('kfdb', 1);
  req.onupgradeneeded = () => req.result.createObjectStore('kf');
  req.onsuccess = () => resolve(req.result);
});
await new Promise((resolve) => {
  const tx = db.transaction('kf', 'readwrite');
  tx.objectStore('kf').put(blob, NAME);
  tx.oncomplete = resolve;
});
blob.size;

// ---------------------------------------------------------------------------
// 2. GROK TAB — bootstrap (re-run after any full page load)
// ---------------------------------------------------------------------------
window.__kf = {};
window.addEventListener('message', (e) => {
  if (e.data && e.data.kfname && e.data.blob) window.__kf[e.data.kfname] = e.data.blob;
});

// Put named blobs into Grok's file input; order = Image 1, Image 2, ...
window.__upload = (names) => {
  const input = document.querySelector('input[type=file]');
  const dt = new DataTransfer();
  names.forEach((n) => {
    const b = window.__kf[n];
    const ext = b.type === 'image/jpeg' ? '.jpg' : '.png';
    dt.items.add(new File([b], n + ext, { type: b.type || 'image/png' }));
  });
  input.files = dt.files;
  input.dispatchEvent(new Event('change', { bubbles: true }));
  return names.length;
};

// Fetch a Grok generation (image.jpg or generated_video.mp4) into __kf.
// The account folder is read from an image already on the page so it is never hard-coded.
window.__grab = async (generationId, name, file = 'image.jpg') => {
  const sample = [...document.querySelectorAll('img[src*="assets.grok.com/users/"]')][0];
  const userBase = sample.src.match(/https:\/\/assets\.grok\.com\/users\/[^/]+/)[0];
  let b;
  for (let t = 0; t < 5; t++) {
    const r = await fetch(`${userBase}/generated/${generationId}/${file}${t % 2 ? '' : '?cache=1'}`,
      { credentials: 'include', cache: 'no-store' });
    b = await r.blob();
    if (b.size) break;
    await new Promise((res) => setTimeout(res, 1500));
  }
  window.__kf[name] = b;
  return b.size;
};

// Save a blob to Downloads (Drive sync picks it up).
window.__save = (name, filename) => {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(window.__kf[name]);
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
};

// Contact sheet of N frames from a video URL, for viewing only.
window.__sheet = async (src, N = 24, cols = 8, crop = 0.5) => {
  document.querySelectorAll('#cl-sheet').forEach((e) => e.remove());
  const s = document.createElement('div');
  s.id = 'cl-sheet';
  Object.assign(s.style, { position: 'fixed', inset: '0', background: '#fff', zIndex: 100000,
    display: 'grid', gridTemplateColumns: `repeat(${cols},1fr)`, gap: '2px', padding: '2px',
    font: '11px sans-serif', alignContent: 'start' });
  document.body.appendChild(s);
  const v = document.createElement('video');
  v.muted = true;
  v.src = src;
  await new Promise((r) => { v.onloadedmetadata = r; setTimeout(r, 8000); });
  const d = v.duration;
  const W = 160, H = Math.round(160 * v.videoHeight / (v.videoWidth * crop));
  for (let k = 0; k < N; k++) {
    const c = document.createElement('canvas');
    c.width = W; c.height = H;
    const t = Math.min(d - 0.04, d * k / (N - 1));
    const w = document.createElement('div');
    w.appendChild(c); w.append(t.toFixed(2) + 's'); s.appendChild(w);
    v.currentTime = t;
    await new Promise((r) => { v.onseeked = r; setTimeout(r, 4000); });
    const sw = v.videoWidth * crop;
    c.getContext('2d').drawImage(v, (v.videoWidth - sw) / 2, 0, sw, v.videoHeight, 0, 0, W, H);
  }
  return d;
};

// Then open the popup:
window.open('https://lh3.googleusercontent.com/favicon.ico', 'kfpop');

// ---------------------------------------------------------------------------
// 3. POPUP TAB (lh3.googleusercontent.com/favicon.ico) — send stills to Grok
// ---------------------------------------------------------------------------
const NAMES = ['MARK_MASTER', 'C4_R01', 'C4_R02'];
const pdb = await new Promise((resolve) => {
  const req = indexedDB.open('kfdb', 1);
  req.onsuccess = () => resolve(req.result);
});
for (const k of NAMES) {
  const b = await new Promise((resolve) => {
    const q = pdb.transaction('kf').objectStore('kf').get(k);
    q.onsuccess = () => resolve(q.result);
  });
  if (b) window.opener.postMessage({ kfname: k, blob: b }, '*');
}
