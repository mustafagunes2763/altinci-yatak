// Telefona yükleme ve internetsiz oynama: menüdeki "Yükle" düğmesi ve indirme durumu
const $ = i => document.getElementById(i), MB = b => (b / 1048576).toFixed(0);
const kurulu = matchMedia('(display-mode: standalone),(display-mode: fullscreen)').matches && !document.fullscreenElement || navigator.standalone === true;
const apple = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
let istem = null, kayit = null, iniyor = false, tam = false;
addEventListener('beforeinstallprompt', e => { e.preventDefault(); istem = e; ciz(); });
addEventListener('appinstalled', () => { istem = null; indir(); });

function yaz(t) { const d = $('kurDurum'); d.textContent = t; d.hidden = !t; }
function ciz() { const b = $('mKur'); if (!kayit) { b.hidden = true; return; } b.hidden = iniyor || (kurulu && tam); b.textContent = kurulu ? 'İnternetsiz için indir' : 'Yükle'; }
function sor(t, dinle) { const k = new MessageChannel(); k.port1.onmessage = e => dinle(e.data); (navigator.serviceWorker.controller || kayit.active).postMessage({ t }, [k.port2]); }

export function indir() {
  if (iniyor || tam || !kayit) return; iniyor = true; ciz(); yaz('İndiriliyor'); navigator.storage?.persist?.().catch(() => { });
  sor('indir', m => {
    if (m.t === 'ilerleme') yaz(`İnternetsiz oynamak için indiriliyor: ${MB(m.b)} / ${MB(m.top)} MB`);
    if (m.t === 'tamam') { iniyor = false; tam = true; yaz('Oyunun tamamı indi. Artık internetsiz de açılır.'); ciz(); }
    if (m.t === 'hata') { iniyor = false; yaz('İndirme yarım kaldı. İnternetin gelince düğmeye yeniden dokun, kaldığı yerden sürer.'); ciz(); }
  });
}
async function bas() {
  if (istem) { const e = istem; istem = null; e.prompt(); const { outcome } = await e.userChoice; if (outcome !== 'accepted') { istem = null; yaz('Vazgeçtin. İstersen tarayıcı menüsünden “Uygulamayı yükle”yi seçebilirsin.'); ciz(); return; } indir(); return; }
  if (!kurulu) $('kurYol').hidden = false; indir();
}
$('mKur').onclick = () => bas(); $('kurKapat').onclick = () => { $('kurYol').hidden = true; };
$('kurMetin').textContent = apple ? 'Safari’de alttaki Paylaş simgesine dokun, “Ana Ekrana Ekle”yi seç. Sonra oyunu ana ekrandan bir kez internet varken aç, kalanı kendi iner.' : 'Tarayıcının menüsünü aç (⋮) ve “Uygulamayı yükle” ya da “Ana ekrana ekle”yi seç. Kalan oyun dosyalarını oyun kendisi indirir.';

(async () => {
  if (!('serviceWorker' in navigator) || !isSecureContext) return;
  try { kayit = await navigator.serviceWorker.register('sw.js'); await navigator.serviceWorker.ready; } catch { kayit = null; return; }
  sor('durum', m => { if (m.t !== 'durum') return; tam = m.tam; ciz(); if (kurulu && !tam) indir(); });
  // yeni sürüm: oynarken araya girmez, menüde düğmeyle geçilir
  const yeni = () => { if (kayit.waiting && navigator.serviceWorker.controller) $('mGun').hidden = false; };
  yeni(); kayit.addEventListener('updatefound', () => { const w = kayit.installing; w?.addEventListener('statechange', () => { if (w.state === 'installed') yeni(); }); });
  if (navigator.onLine) kayit.update().catch(() => { });
  $('mGun').onclick = () => { navigator.serviceWorker.addEventListener('controllerchange', () => location.reload(), { once: true }); kayit.waiting?.postMessage({ t: 'gec' }); };
})();
