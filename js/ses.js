// Ses: ortam döngüleri, efektler, konuşma, müzik, mekâna göre yankı
const fnv = t => { let h = 2166136261; for (const b of new TextEncoder().encode(t)) h = Math.imul(h ^ b, 16777619) >>> 0; return h.toString(16).padStart(8, '0'); };
const YANKI = { oda: [.35, .10], kat: [1.5, .30], giris: [1.3, .26], yemek: [1.7, .28], asansor: [.45, .30], mudur: [.4, .11], dis: [.9, .05] };
export class Ses {
  constructor() { this.buf = new Map(); this.donguler = {}; this.ayar = { ana: 1, muzik: .7, konusma: 1 }; }
  baslat() {
    if (this.c) { this.c.resume(); return; } const C = window.AudioContext || window.webkitAudioContext; if (!C) return; const c = this.c = new C();
    this.ana = c.createGain(); const k = c.createDynamicsCompressor(); k.threshold.value = -14; k.ratio.value = 3; this.ana.connect(k); k.connect(c.destination);
    this.ef = c.createGain(); this.or = c.createGain(); this.mu = c.createGain(); this.ko = c.createGain(); this.con = c.createConvolver(); this.yan = c.createGain(); this.con.connect(this.yan); this.yan.connect(this.ana);
    for (const g of [this.ef, this.or, this.mu, this.ko]) g.connect(this.ana); this.ef.connect(this.con); this.uygula(); this.yanki('oda'); c.resume();
    document.addEventListener('visibilitychange', () => { if (document.hidden) c.suspend(); else c.resume(); });
  }
  uygula() { if (!this.c) return; const a = this.ayar; this.ana.gain.value = a.ana; this.mu.gain.value = a.muzik; this.ko.gain.value = a.konusma; }
  yanki(l) { if (!this.c) return; const [d, w] = YANKI[l] || YANKI.oda; const n = this.c.sampleRate * d * 1.3 | 0, b = this.c.createBuffer(2, n, this.c.sampleRate); for (let ch = 0; ch < 2; ch++) { const x = b.getChannelData(ch); let y = 0; for (let i = 0; i < n; i++) { const r = (Math.random() * 2 - 1) * Math.exp(-i / n * 6.2); y += (r - y) * (l === 'asansor' ? .75 : .42); x[i] = y; } } this.con.buffer = b; this.yan.gain.value = w; this.yOran = w; }
  // sesler bölüm paketlerinde durur (ses/k1.mp3 …); dizin.json her sesin yerini söyler. Çözülmüş konuşma belleği şişirmesin diye son 10 tanesi tutulur.
  paket(p) { const m = this.paketler ||= new Map(); if (!m.has(p)) { const y = fetch(`ses/${p}.mp3`).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }); y.catch(() => m.delete(p)); m.set(p, y); } return m.get(p); }
  dizinAl() { return this.dizin ||= fetch('ses/dizin.json').then(r => { if (!r.ok) throw 0; return r.json(); }).catch(() => { this.dizin = null; return {}; }); }
  hazirla(b) { this.dizinAl(); for (const p of ['efekt', 'ortam', 'k' + (b || 1)]) this.paket(p).catch(() => { }); }
  async al(k, gecici) {
    if (this.buf.has(k)) return this.buf.get(k);
    const p = (async () => { const y = (await this.dizinAl())[k]; if (!y) throw 0; const a = (await this.paket(y[0])).slice(y[1], y[1] + y[2]); return await new Promise((c, h) => this.c.decodeAudioData(a, c, h)); })().catch(() => { this.buf.delete(k); return null; });
    this.buf.set(k, p); if (gecici) { const g = this.gec ||= []; g.push(k); while (g.length > 10) this.buf.delete(g.shift()); } return p;
  }
  async cal(ad, g = 1, o = {}) { if (!this.c) return; const b = await this.al(ad); if (!b) return; const s = this.c.createBufferSource(); s.buffer = b; s.playbackRate.value = o.hiz || 1; const v = this.c.createGain(); v.gain.value = g; s.connect(v); v.connect(this.ef); s.start(); return s; }
  async dongu(ad, g, hedef) { // g=0 durdurur
    if (!this.c) return; const D = this.donguler, t = this.c.currentTime; if (!g) { const d = D[ad]; if (d) { d.istek = 0; d.v?.gain.setTargetAtTime(0, t, .35); const s = d.s; setTimeout(() => { try { s?.stop(); } catch { } }, 1800); delete D[ad]; } return; }
    if (D[ad]) { D[ad].v?.gain.setTargetAtTime(g, t, .4); D[ad].g = g; return; } const d = D[ad] = { istek: 1, g }; const b = await this.al(ad); if (!b || !d.istek) return; d.s = this.c.createBufferSource(); d.s.buffer = b; d.s.loop = true; d.v = this.c.createGain(); d.v.gain.value = 0; d.s.connect(d.v); d.v.connect(hedef || this.or); d.s.start(); d.v.gain.setTargetAtTime(d.g, this.c.currentTime, .5);
  }
  ortam(ad) { if (this.ortamAd === ad) return; if (this.ortamAd) this.dongu(this.ortamAd, 0); this.ortamAd = ad; if (ad) this.dongu(ad, 1); }
  muzik(ad, g = .5) { if (this.muzikAd && this.muzikAd !== ad) this.dongu(this.muzikAd, 0); this.muzikAd = ad; if (ad) this.dongu(ad, g, this.mu); }
  async konus(kim, metin, o = {}) { // {sure, zaman(), siddet(), bitti, dur()}
    if (!this.c) return null; const b = await this.al(fnv(kim + '|' + metin), 1); if (!b) return null; const c = this.c, s = c.createBufferSource(); s.buffer = b; const an = c.createAnalyser(); an.fftSize = 512; s.connect(an); let son = an; const v = c.createGain();
    if (o.tel) { const h = c.createBiquadFilter(), l = c.createBiquadFilter(); h.type = 'highpass'; h.frequency.value = 420; l.type = 'lowpass'; l.frequency.value = 2900; an.connect(h); h.connect(l); son = l; v.gain.value = 1.15; }
    else if (o.uzak) { const l = c.createBiquadFilter(); l.type = 'lowpass'; l.frequency.value = o.bogul ? 850 : 1700; an.connect(l); son = l; v.gain.value = o.bogul ? 1.1 : .75; } else v.gain.value = 1;
    let p = null; if (c.createStereoPanner && !o.tel) { p = c.createStereoPanner(); p.pan.value = o.pan || 0; son.connect(p); son = p; } son.connect(v); v.connect(this.ko); if (!o.tel) { const w = c.createGain(); w.gain.value = o.uzak ? 1.6 : .8; v.connect(w); w.connect(this.con); }
    const t0 = c.currentTime + .03; s.start(t0); const d = new Uint8Array(an.fftSize); let bit; const bitti = new Promise(k => { bit = k; s.onended = k; });
    return { sure: b.duration, bitti, pan: x => { if (p) p.pan.value = x; }, zaman: () => c.currentTime - t0, siddet: () => { an.getByteTimeDomainData(d); let m = 0; for (let i = 0; i < d.length; i += 4) { const x = (d[i] - 128) / 128; m += x * x; } return Math.min(1, Math.sqrt(m / (d.length / 4)) * 4.6); }, dur: () => { try { v.gain.setTargetAtTime(0, c.currentTime, .03); s.stop(c.currentTime + .12); } catch { } bit(); } };
  }
  hepsiSus() { for (const k of Object.keys(this.donguler)) this.dongu(k, 0); this.ortamAd = this.muzikAd = null; }
}
