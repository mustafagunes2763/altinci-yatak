// İnsanlar: iskelet animasyonu, yüz ifadesi, göz teması, dudak uyumu
import { T, V, yumusa } from './motor.js';
const KLIP = { dur: 'Idle', yuru: 'Walk', anlat: 'Talk with gestures', konus: 'Talk', otur: 'Sit idle (chair)', bakin: 'Look around', telefonda: 'Phone call', agla: 'Cry', yaslan: 'Lean on wall', agir: 'Slouch walk', mesaj: 'Texting', gul: 'Laugh', uyu: 'Sleep', goster: 'Point', yaz: 'Write on the board', bas: 'Use / press' };
const RUH = {
  notr: {}, sert: { browDown: .55, press: .25, squint: .2 }, kizgin: { browDown: .95, squint: .35, frown: .3 }, uzgun: { browUp: .8, frown: .45, blink: .12 }, yorgun: { blink: .3, frown: .2, browUp: .2 },
  gulumse: { smile: .85, squint: .3 }, sicak: { smile: .5, browUp: .18 }, saskin: { wide: .7, browOut: .7, jaw: .12 }, korku: { wide: .85, browUp: .9, press: .1 }, suclu: { browUp: .6, press: .4, blink: .22 }, hasta: { blink: .42, browUp: .5, frown: .3 }
};
const HARF = { a: 'aa', e: 'E', ı: 'E', i: 'E', o: 'O', ö: 'O', u: 'U', ü: 'U', b: 'PP', p: 'PP', m: 'PP', f: 'FF', v: 'FF', s: 'SS', z: 'SS', ş: 'SS', ç: 'SS', c: 'SS', j: 'SS' };
const q1 = new T.Quaternion(), q3 = new T.Quaternion(), e1 = new T.Euler(), v1 = new T.Vector3(), v2 = new T.Vector3(), m1 = new T.Matrix4();

export class Karakter {
  constructor(motor, ad) { this.m = motor; this.ad = ad; this.kok = new T.Group(); this.kok.userData.npc = 1; this.klip = {}; this.morf = []; this.ruh = 'notr'; this.agirlik = {}; this.goz = Math.random() * 3; this.bakHedef = null; this.bakG = 0; this.yolu = null; this.ses = null; this.poz = null; this.pozG = 0; this.nefes = Math.random() * 6; this.bx = 0; this.by = 0; this.hizi = 1; }
  async yukle() {
    await this.m.cozucu; const [g, mj] = await Promise.all([this.m.model(`ch/${this.ad}.glb`), fetch(`ch/${this.ad}.json`).then(r => r.json())]); this.govde = g.scene; this.kok.add(g.scene); const mats = {};
    await Promise.all(Object.entries(mj).map(async ([n, d]) => { mats[n] = await this.malzeme(n, d); }));
    this.kemik = {}; this.telefonParca = []; const ekle = [];
    g.scene.traverse(o => {
      if (o.isBone || (!o.isMesh && !o.isSkinnedMesh)) this.kemik[o.name] = o; if (!o.isSkinnedMesh) return;
      const n = o.material.name; o.material = mats[n]; o.frustumCulled = false; o.castShadow = !/details|lashes|brows|Mouth|Teeth/.test(n); o.receiveShadow = !/hair|Hair|Buzz/.test(n); if (/^Phone/.test(n)) { this.telefonParca.push(o); o.visible = false; o.castShadow = false; }
      if (o.morphTargetDictionary) this.morf.push(o); if (/details/.test(n)) o.renderOrder = 1; if (/brows/.test(n)) o.renderOrder = 2; if (/lashes/.test(n)) o.renderOrder = 3;
      if (mats[n].userData.iki) { const c = o.clone(); c.material = mats[n].userData.iki; c.renderOrder = 4; c.castShadow = false; c.skeleton = o.skeleton; c.bindMatrix = o.bindMatrix; c.bindMatrixInverse = o.bindMatrixInverse; ekle.push([o.parent, c]); }
    }); ekle.forEach(([p, c]) => p.add(c));
    this.mikser = new T.AnimationMixer(g.scene); for (const a of g.animations) this.klip[a.name] = this.mikser.clipAction(a); this.oyna('dur', 0);
    const lk = this.kemik; this.sol = [lk.LeftEye, lk.RightEye].filter(Boolean); this.gozQ = this.sol.map(b => b.quaternion.clone());
    const blob = this.lekeYap(); this.kok.add(blob); this.leke = blob; return this;
  }
  lekeYap() { // ayak altı temas gölgesi
    if (!Karakter.lk) { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const g = x.createRadialGradient(32, 32, 2, 32, 32, 31); g.addColorStop(0, 'rgba(0,0,0,.62)'); g.addColorStop(.5, 'rgba(0,0,0,.28)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); Karakter.lk = new T.CanvasTexture(c); }
    const m = new T.Mesh(new T.PlaneGeometry(.95, .8), new T.MeshBasicMaterial({ map: Karakter.lk, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 })); m.rotation.x = -Math.PI / 2; m.position.y = .006; return m;
  }
  async malzeme(n, d) {
    const y = { yol: 'ch/', }; const [map, nor, mr] = await Promise.all([d.map && this.m.doku(d.map, y), d.nor && this.m.doku(d.nor, { ...y, lin: 1 }), d.mr && this.m.doku(d.mr, { ...y, lin: 1 })]);
    const M = (o = {}) => { const m = new T.MeshStandardMaterial({ map: map || null, normalMap: nor || null, roughness: d.r, metalness: d.m, side: d.ds ? T.DoubleSide : T.FrontSide, ...o }); m.color.setRGB(d.c[0], d.c[1], d.c[2]); m.name = n; m.onBeforeCompile = s => this.dolgu(s); m.customProgramCacheKey = () => 'npc'; return m; };
    if (n === 'Skin' || n === 'Mouth') { const m = M({ roughnessMap: mr || null, roughness: n === 'Mouth' ? .5 : .82 }); if (n === 'Skin') m.color.lerp(new T.Color(1, 1, 1), .5); return n === 'Skin' ? this.ten(m) : m; }
    if (n === 'Skin details') { const m = M({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }); return this.ten(m); }
    if (/lashes|brows/.test(n)) return M({ transparent: true, depthWrite: false, opacity: d.c[3], polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -2 });
    if (n === 'Eyes') return M({ roughness: .08, envMapIntensity: 1.4 });
    if (/hair|Hair|Buzz|Beard/.test(n)) { const kart = !d.map || /gen_/.test(d.map); const m = M({ alphaTest: kart ? .35 : .5, roughness: .62, side: T.DoubleSide, envMapIntensity: .6 }); if (!kart) { m.userData.iki = M({ transparent: true, depthWrite: false, alphaTest: .04, roughness: .62, side: T.DoubleSide, envMapIntensity: .6 }); } return m; }
    if (n === 'Phone display') { const m = M(); m.emissive.set(0xbfd8ff); m.emissiveIntensity = .8; return m; }
    if (d.a === 'MASK') return M({ alphaTest: .5 }); if (d.a === 'BLEND') return M({ transparent: true }); return M();
  }
  dolgu(s) { // yüzü karanlıkta bırakmayan yumuşak dolgu ışığı
    s.uniforms.uDol = this.m.u.uDol; s.fragmentShader = s.fragmentShader.replace('varying vec3 vViewPosition;', 'varying vec3 vViewPosition; uniform vec3 uDol;').replace('vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;', 'vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + material.diffuseColor*uDol*pow(.5+.5*dot(normal,normalize(normalize(vViewPosition)+vec3(-.45,.35,0.))),1.6)*.55;');
  }
  ten(m) { // deri: gölge sınırında hafif kızıl geçiş
    m.onBeforeCompile = s => { this.dolgu(s);
      let c = T.ShaderChunk.lights_physical_pars_fragment; c = c.replace(/float dotNL = saturate\( dot\( geometryNormal, directLight\.direction \) \);\s*vec3 irradiance = dotNL \* directLight\.color;/, 'float dRaw = dot( geometryNormal, directLight.direction ); float dotNL = saturate( dRaw ); vec3 irradiance = dotNL * directLight.color; vec3 irrSSS = max( vec3(0.), ( vec3( dRaw ) + vec3( .34, .12, .07 ) ) / vec3( 1.34, 1.12, 1.07 ) ) * directLight.color;');
      c = c.replace(/reflectedLight\.directDiffuse \+= irradiance \* BRDF_Lambert/, 'reflectedLight.directDiffuse += irrSSS * BRDF_Lambert'); s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', /irrSSS \*/.test(c) ? c : T.ShaderChunk.lights_physical_pars_fragment);
    }; m.customProgramCacheKey = () => 'ten'; return m;
  }
  koy(x, y, yaw = 0, z = 0) { this.kok.position.copy(V(x, y, z)); this.yaw = yaw; this.kok.rotation.y = yaw + Math.PI / 2; this.yolu = null; return this; }
  get x() { return this.kok.position.x; } get y() { return -this.kok.position.z; }
  oyna(ad, gecis = .35, hiz = 1) { const a = this.klip[KLIP[ad]] || this.klip[KLIP.dur]; if (!a) return; for (const p of this.telefonParca) p.visible = ad === 'mesaj' || ad === 'telefonda'; this.anim = ad; if (this.simdi === a) { a.timeScale = hiz; return; } a.reset(); a.timeScale = hiz; a.time = Math.random() * a.getClip().duration * .8; a.enabled = true; a.setEffectiveWeight(1); a.play(); if (this.simdi && gecis) this.simdi.crossFadeTo(a, gecis, false); else if (this.simdi) this.simdi.stop(); this.simdi = a; return this; }
  bak(h) { this.bakHedef = h; return this; } // Vector3 | () => Vector3 | null
  kafa(o = v1) { return this.kemik.Head.getWorldPosition(o); }
  git(yol, hiz = 1.25, bitis = 'dur') { this.kok.position.y = 0; const kl = hiz < 1 ? 'agir' : 'yuru'; this.oyna(this.klip[KLIP[kl]] ? kl : 'yuru', .25, hiz / 1.25); return new Promise(c => { this.yolu = { p: yol.map(p => V(p[0], p[1])), hiz, c, bitis }; }); }
  don(yaw) { this.donHedef = yaw; return this; }
  guncelle(dt, kamPos) {
    if (!this.kok.visible) return;
    if (this.yolu) {
      const Y = this.yolu, h = Y.p[0], p = this.kok.position; v1.set(h.x - p.x, 0, h.z - p.z); const u = v1.length(), adim = Y.hiz * dt; if (u > .01) { const hy = Math.atan2(v1.x, v1.z); let f = hy - this.kok.rotation.y; f = Math.atan2(Math.sin(f), Math.cos(f)); this.kok.rotation.y += f * Math.min(1, dt * 7); this.yaw = this.kok.rotation.y - Math.PI / 2; }
      if (u <= adim) { p.x = h.x; p.z = h.z; Y.p.shift(); if (!Y.p.length) { this.yolu = null; this.oyna(Y.bitis); Y.c(); } } else { v1.multiplyScalar(adim / u); p.x += v1.x; p.z += v1.z; }
    } else if (this.donHedef != null) { let f = this.donHedef + Math.PI / 2 - this.kok.rotation.y; f = Math.atan2(Math.sin(f), Math.cos(f)); this.kok.rotation.y += f * Math.min(1, dt * 4); this.yaw = this.kok.rotation.y - Math.PI / 2; if (Math.abs(f) < .01) this.donHedef = null; }
    const K = this.kemik; if (this.temiz) for (const n in this.temiz) K[n].quaternion.copy(this.temiz[n]); else { this.temiz = {}; for (const n in K) if (K[n].isBone) this.temiz[n] = K[n].quaternion.clone(); }
    this.mikser.update(dt); this.nefes += dt; const tn = this.nefes; for (const n in this.temiz) this.temiz[n].copy(K[n].quaternion);
    // kolları gövdeye yaklaştır
    if (this.anim === 'dur' || this.anim === 'konus' || this.anim === 'bakin') { K.LeftArm.quaternion.multiply(q1.setFromAxisAngle(v1.set(1, 0, 0), .10)); K.RightArm.quaternion.multiply(q1.setFromAxisAngle(v1.set(1, 0, 0), .10)); }
    this.pozG = yumusa(this.pozG, this.poz ? 1 : 0, 5, dt); if (this.poz || this.pozG > .01) { this.sonPoz = this.poz || this.sonPoz; for (const [b, x, y, z] of this.sonPoz) if (K[b]) K[b].quaternion.multiply(q1.setFromEuler(e1.set(x * this.pozG, y * this.pozG, z * this.pozG))); }
    if (K.Spine1) K.Spine1.quaternion.multiply(q1.setFromAxisAngle(v1.set(1, 0, 0), Math.sin(tn * 1.5) * .008));
    // bakış
    const hd = typeof this.bakHedef === 'function' ? this.bakHedef() : this.bakHedef; let tx = 0, ty = 0; this.kok.updateMatrixWorld(true);
    if (hd) { this.kafa(v2); v1.copy(hd).sub(v2); const pq = K.Head.getWorldQuaternion(q1).invert(); v1.applyQuaternion(pq); ty = Math.atan2(v1.x, v1.z); tx = -Math.atan2(v1.y, Math.hypot(v1.x, v1.z)); if (Math.abs(ty) > 1.75) { ty = 0; tx = 0; } }
    const kis = (a, l) => Math.max(-l, Math.min(l, a)); this.by = yumusa(this.by, kis(ty, 1.15), 4.5, dt); this.bx = yumusa(this.bx, kis(tx, .6), 4.5, dt); this.bakG = yumusa(this.bakG, hd ? 1 : 0, 3, dt);
    K.Head.getWorldQuaternion(q3); const uygula = (b, k) => { if (!b) return; const pq = b.parent.getWorldQuaternion(q1); const sq = q3; const R = new T.Quaternion().setFromEuler(e1.set(this.bx * k * this.bakG, this.by * k * this.bakG, Math.sin(tn * .7) * .012, 'YXZ')); const W = sq.clone().multiply(R).multiply(sq.clone().invert()); const yerel = pq.clone().invert().multiply(W).multiply(pq); b.quaternion.premultiply(yerel); b.updateWorldMatrix(false, true); };
    uygula(K.Neck, .42); uygula(K.Head, .5);
    this.gozT = (this.gozT || 0) - dt; if (this.gozT < 0) { this.gozT = .5 + Math.random() * 2.2; this.sx = (Math.random() - .5) * .10; this.sy = (Math.random() - .5) * .05; } this.sol.forEach((b, i) => { b.quaternion.copy(this.gozQ[i]); const gy = kis(ty - this.by * .88, .42) * this.bakG + this.sx, gx = kis(tx - this.bx * .88, .3) * this.bakG + this.sy; b.quaternion.multiply(q1.setFromEuler(e1.set(gx, gy, 0, 'YXZ'))); });
    this.yuz(dt);
  }
  yuz(dt) {
    const h = { ...RUH[this.ruh] }; this.goz -= dt; if (this.goz < 0) this.goz = 2 + Math.random() * 4; const k = this.goz < .14 ? 1 - Math.abs(this.goz - .07) / .07 : 0; h.blink = Math.max(h.blink || 0, k); if (this.kapali) h.blink = 1;
    if (this.ses) { const s = this.ses(); if (s) { h.jaw = (h.jaw || 0) + s.g * .42; if (s.v) h[s.v] = (h[s.v] || 0) + Math.min(1, s.g * 1.5) * .7; h.browUp = (h.browUp || 0) + s.g * .12; h.press = 0; } }
    for (const a of ['blink', 'wide', 'squint', 'browDown', 'browUp', 'browOut', 'jaw', 'smile', 'frown', 'pucker', 'press', 'PP', 'FF', 'SS', 'aa', 'E', 'O', 'U']) this.agirlik[a] = a === 'blink' && k > 0 ? h.blink : yumusa(this.agirlik[a] || 0, h[a] || 0, /^(jaw|PP|FF|SS|aa|E|O|U)$/.test(a) ? 22 : 6, dt);
    for (const o of this.morf) for (const a in o.morphTargetDictionary) o.morphTargetInfluences[o.morphTargetDictionary[a]] = this.agirlik[a] || 0;
  }
  dokular() { const s = new Set(); this.kok.traverse(o => { if (o.material) for (const k of ['map', 'normalMap', 'roughnessMap']) if (o.material[k]) s.add(o.material[k]); }); return s; }
  birak() { this.kok.removeFromParent(); this.kok.traverse(o => { if (o.geometry) { o.geometry.dispose(); o.material.dispose(); o.skeleton?.dispose(); } }); }
}
// Metinden dudak hareketi: harfleri ses süresine yayar, şiddeti ses dalgasından alır
export function dudak(metin, sure, zaman, siddet) { const h = [...metin.toLocaleLowerCase('tr')].filter(c => /[a-zçğıöşü ,.?!…]/.test(c)); return () => { const t = zaman(); if (t < 0 || t > sure) return null; const i = Math.floor(t / sure * h.length); return { g: siddet(), v: HARF[h[i]] || null }; }; }
