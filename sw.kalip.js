// Çevrimdışı oynama. Bu dosya uretim/surum.py ile üretilir; elle değiştirme, kalıbı (sw.kalip.js) değiştir.
const SURUM = '@SURUM@', KUTU = 'altinci-yatak';
// yol: [içerik özeti, bayt]
const DOSYA = @LISTE@;
const CEKIRDEK = /^(index\.html|js\/|lib\/|font\/|simge\/|manifest)/;
const taban = new URL('./', self.location).href;
const anahtar = y => `${taban}${y}?h=${DOSYA[y][0]}`;
async function al(y, kutu) { // özetli adres: her sürüm kendi dosyasını alır
  const k = anahtar(y), r = await fetch(k, { cache: 'no-cache' }); if (!r.ok) throw new Error(`${r.status} ${y}`);
  const b = await r.blob(); if (b.size !== DOSYA[y][1]) throw new Error('eksik ' + y);
  const c = new Response(b, { headers: { 'Content-Type': r.headers.get('Content-Type') || '' } }); await kutu.put(k, c.clone()); return c;
}
async function indir(yollar, bildir) {
  const kutu = await caches.open(KUTU), var_ = new Set((await kutu.keys()).map(r => r.url)); let bitti = 0; const top = yollar.reduce((a, y) => a + DOSYA[y][1], 0), kalan = [];
  for (const y of yollar) if (var_.has(anahtar(y))) bitti += DOSYA[y][1]; else kalan.push(y);
  bildir?.(bitti, top); let hata = null;
  await Promise.all(Array.from({ length: 5 }, async () => { while (kalan.length && !hata) { const y = kalan.shift(); try { await al(y, kutu).catch(() => al(y, kutu)); bitti += DOSYA[y][1]; bildir?.(bitti, top); } catch (e) { hata = e; } } }));
  if (hata) throw hata;
}
async function tamMi() { return !!(await (await caches.open(KUTU)).match(taban + '__tam')); }
self.addEventListener('install', e => e.waitUntil((async () => {
  // oyunun tamamı daha önce indirildiyse yeni sürümün değişen dosyaları da şimdi iner
  const hepsi = Object.keys(DOSYA); await indir(await tamMi() ? hepsi : hepsi.filter(y => CEKIRDEK.test(y)));
  if (!self.registration.active) await self.skipWaiting();
})()));
self.addEventListener('activate', e => e.waitUntil((async () => {
  const kutu = await caches.open(KUTU), gerek = new Set(Object.keys(DOSYA).map(anahtar)); gerek.add(taban + '__tam');
  for (const r of await kutu.keys()) if (!gerek.has(r.url)) await kutu.delete(r); await self.clients.claim();
})()));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return; const u = new URL(e.request.url); if (!u.href.startsWith(taban)) return;
  let y = decodeURIComponent(u.href.slice(taban.length).split(/[?#]/)[0]); if (!y) y = 'index.html'; if (!DOSYA[y]) return;
  e.respondWith((async () => { const kutu = await caches.open(KUTU); return await kutu.match(anahtar(y)) || al(y, kutu).catch(() => fetch(e.request)); })());
});
self.addEventListener('message', e => {
  const p = e.ports[0], t = e.data?.t; if (t === 'gec') { self.skipWaiting(); return; }
  if (t === 'durum') e.waitUntil(tamMi().then(tam => p.postMessage({ t: 'durum', tam, surum: SURUM, top: Object.values(DOSYA).reduce((a, x) => a + x[1], 0) })));
  if (t === 'indir') e.waitUntil(indir(Object.keys(DOSYA), (b, top) => p.postMessage({ t: 'ilerleme', b, top })).then(async () => { await (await caches.open(KUTU)).put(taban + '__tam', new Response(SURUM)); p.postMessage({ t: 'tamam' }); }).catch(h => p.postMessage({ t: 'hata', h: String(h) })));
});
