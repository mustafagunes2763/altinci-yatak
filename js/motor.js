// Görüntü motoru: bölüm yükleme, malzemeler, ışık haritaları, kamera, son işlem
import * as T from '../lib/three.min.js';
const { GLTFLoader, MeshoptDecoder } = T;
export { T };
export const V = (x, y, z = 0) => new T.Vector3(x, z, -y); // bölüm koordinatı -> sahne
const lerp = (a, b, t) => a + (b - a) * t;
export const yumusa = (a, b, hiz, dt) => lerp(a, b, 1 - Math.exp(-hiz * dt));

export class Motor {
  constructor(canvas, kalite) {
    this.canvas = canvas;
    this.r = new T.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', stencil: false });
    this.r.shadowMap.enabled = true; this.r.shadowMap.type = T.PCFShadowMap; this.r.info.autoReset = true;
    this.r.toneMapping = T.NoToneMapping; this.r.outputColorSpace = T.LinearSRGBColorSpace;
    this.sahne = new T.Scene(); this.kam = new T.PerspectiveCamera(68, 1, 0.04, 140); this.sahne.add(this.kam);
    this.kam.rotation.order = 'YXZ';
    this.gl = new GLTFLoader(); this.cozucu = (async () => { let d = MeshoptDecoder; try { if (!d.supported) throw 0; await d.ready; } catch { d = (await import('../lib/meshopt_yedek.js')).MeshoptDecoder; } this.gl.setMeshoptDecoder(d); })();
    this.texler = new Map(); this.bolumler = new Map(); this.bolum = null;
    this.u = { uIsik: { value: 1 }, uGolge: { value: .62 }, uFener: { value: 0 }, uMin: { value: new T.Vector3() }, uMax: { value: new T.Vector3() }, uProb: { value: new T.Vector3() }, uOrt: { value: 1 }, uEkP: { value: new T.Vector3() }, uEkC: { value: new T.Color(0, 0, 0) }, uDol: { value: new T.Color(0, 0, 0) } };
    this.fener = new T.SpotLight(0xfff2df, 0, 14, .52, .75, 1.6); this.fener.position.set(.12, -.1, 0); this.fener.target.position.set(0, 0, -4); this.kam.add(this.fener, this.fener.target);
    this.pm = new T.PMREMGenerator(this.r); this.post = new Son(this.r); this.kaliteAyarla(kalite);
    this.sars = 0; this.zaman = 0; this.fovHedef = 0; this.kare = [];
  }
  kaliteAyarla(k) {
    this.kalite = k; const d = Math.min(window.devicePixelRatio || 1, 3);
    this.oran = k === 'dusuk' ? Math.min(d, 1) * .85 : k === 'orta' ? Math.min(d, 1.5) : Math.min(d, 2);
    this.post.ornek = k === 'dusuk' ? 0 : 4; this.post.parilti = k !== 'dusuk'; this.golgeBoy = k === 'yuksek' ? 1536 : k === 'orta' ? 1024 : 512; this.aniso = k === 'yuksek' ? 8 : 4; this.boyut();
  }
  boyut() {
    const w = this.canvas.clientWidth || innerWidth, h = this.canvas.clientHeight || innerHeight; this.r.setPixelRatio(1);
    const W = Math.max(2, Math.round(w * this.oran)), H = Math.max(2, Math.round(h * this.oran)); this.r.setSize(W, H, false); this.post.boyut(W, H);
    this.kam.aspect = w / h; this.fovGuncelle();
  }
  fovGuncelle(ek = 0) { // dikey tutuşta yatay görüşü koru
    const a = this.kam.aspect; let f = 62; if (a < 1) f = Math.min(80, 2 * Math.atan(Math.tan(27 * Math.PI / 180) / a) * 180 / Math.PI); this.kam.fov = f + ek + this.fovHedef; this.kam.updateProjectionMatrix();
  }
  // 3B modeller base64 olarak .glb.json içinde durur; böylece her izleyiciye sıradan veri dosyası olarak gider
  async model(u) { const r = await fetch(u + '.json'); if (!r.ok) throw new Error('model ' + u); const b = (await r.json()).glb; let d; if (Uint8Array.fromBase64) d = Uint8Array.fromBase64(b); else { const s = atob(b); d = new Uint8Array(s.length); for (let i = 0; i < d.length; i++) d[i] = s.charCodeAt(i); } return this.gl.parseAsync(d.buffer, ''); }
  async doku(ad, o = {}) {
    const k = (o.yol || '') + ad + (o.lin ? '|l' : ''); if (this.texler.has(k)) return this.texler.get(k);
    const p = (async () => {
      let t; const url = (o.yol || 'tex/') + ad + '.webp';
      const im = await new Promise((c, h) => { const i = new Image(); i.onload = () => c(i); i.onerror = () => h(new Error('doku ' + url)); i.src = url; }); if (im.decode) await im.decode().catch(() => { });
      let kay = im; if (this.kalite === 'dusuk' && !o.lm && im.width > 512) { const c = document.createElement('canvas'); c.width = im.width / 2; c.height = im.height / 2; c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); kay = c; }
      t = new T.Texture(kay); t.flipY = false; t.colorSpace = o.lin ? T.NoColorSpace : T.SRGBColorSpace; t.wrapS = t.wrapT = o.kenar ? T.ClampToEdgeWrapping : T.RepeatWrapping; t.anisotropy = o.lm ? 1 : this.aniso; if (o.lm) { t.generateMipmaps = false; t.minFilter = T.LinearFilter; t.channel = 1; } t.needsUpdate = true; return t;
    })(); this.texler.set(k, p); return p;
  }
  yama(m, sabit) { // sabit yüzeyler: pişmiş ışık + kutu izdüşümlü yansıma + fener
    const u = this.u; m.onBeforeCompile = s => {
      Object.assign(s.uniforms, u);
      s.vertexShader = s.vertexShader.replace('void main() {', 'varying vec3 vWP;\nvoid main() {').replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\n vWP=(modelMatrix*vec4(transformed,1.)).xyz;');
      let f = s.fragmentShader; f = f.replace('varying vec3 vViewPosition;', 'varying vec3 vViewPosition; varying vec3 vWP; uniform float uIsik,uGolge,uFener,uOrt; uniform vec3 uMin,uMax,uProb,uEkP,uEkC;');
      let en = T.ShaderChunk.envmap_physical_pars_fragment.replace('vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );', `
        vec3 a1=(uMax-vWP)/reflectVec, a2=(uMin-vWP)/reflectVec; vec3 am=max(a1,a2); float ad=max(min(min(am.x,am.y),am.z),0.); reflectVec=vWP+reflectVec*ad-uProb;
        vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );`);
      f = f.replace('#include <envmap_physical_pars_fragment>', en);
      const lb = T.ShaderChunk.lights_fragment_begin.replace(/directLight\.color \*= \( directLight\.visible && receiveShadow \) \? ([^;]+?) : 1\.0;/g, 'kS = min( kS, ( directLight.visible && receiveShadow ) ? $1 : 1.0 );');
      f = f.replace('#include <lights_fragment_begin>', 'float kS=1.;\n' + lb);
      let mp = T.ShaderChunk.lights_fragment_maps.replace('irradiance += getIBLIrradiance( geometryNormal );', ''); mp = mp.replace('vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;', 'vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity * uIsik; kLM=dot(lightMapIrradiance,vec3(.33));');
      f = f.replace('#include <lights_fragment_maps>', 'float kLM=uOrt;\n' + mp);
      f = f.replace('vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;', `
        float golge=mix(1.,kS,uGolge); vec3 totalDiffuse = reflectedLight.indirectDiffuse*golge;
        { vec3 fl=vec3(.12,-.1,0.)+vViewPosition; float fd=length(fl); fl/=fd; float c=smoothstep(.70,.97,fl.z); float nl=max(dot(normal,fl),0.);
          totalDiffuse+=material.diffuseColor*vec3(1.,.95,.87)*uFener*c*nl/(.6+fd*fd*.5); vec3 ed=uEkP-vWP; float el=length(ed); vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz); totalDiffuse+=material.diffuseColor*uEkC*max(dot(wn,ed/el)*.8+.2,0.)/(3.+el*el*.22); }`);
      f = f.replace('vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;', 'float so=clamp(kLM/uOrt*1.6,.12,1.)*mix(1.,kS,uGolge*.5); vec3 totalSpecular = reflectedLight.directSpecular*golge*.7 + reflectedLight.indirectSpecular*so;');
      s.fragmentShader = f;
    }; m.customProgramCacheKey = () => 'sabit1'; return m;
  }
  async malzeme(ad, d, b) {
    if (d.length === undefined) { // hazır model
      const [map, nor, arm] = await Promise.all([this.doku(d.diff), d.nor && this.doku(d.nor, { lin: 1 }), d.arm && this.doku(d.arm, { lin: 1 })]);
      return new T.MeshStandardMaterial({ map, normalMap: nor || null, roughnessMap: arm || null, metalnessMap: arm || null, metalness: arm ? 1 : 0, roughness: 1 });
    }
    const [renk, tex, ruf, met, o] = d;
    if (o.glass) return new T.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: .08, roughness: .04, metalness: 0, depthWrite: false });
    if (o.sky) { const map = await this.doku(tex); const m = new T.MeshBasicMaterial({ map, fog: false }); m.color.setScalar(o.sky); m.userData.sky = o.sky; return m; }
    if (o.e) { const m = new T.MeshBasicMaterial({ color: new T.Color(...o.e) }); m.userData.isik = ad; m.userData.renk = new T.Color(...o.e); return m; }
    const m = new T.MeshStandardMaterial({ color: renk, roughness: ruf, metalness: Math.min(met, .88) });
    const [map, nor, rr] = await Promise.all([tex && this.doku(tex), o.n && this.doku(o.n, { lin: 1 }), o.r && this.doku(o.r, { lin: 1 })]);
    if (map) m.map = map; if (nor) { m.normalMap = nor; m.normalScale.setScalar(o.ns ?? 1); } if (rr) { m.roughnessMap = rr; m.roughness = 1; }
    if (o.em) { m.emissive.set(0xffffff); m.emissiveMap = map; m.emissiveIntensity = o.em; m.userData.em = o.em; }
    return m;
  }
  async bolumYukle(ad, ilerle) {
    if (this.bolumler.has(ad)) return this.bolumler.get(ad);
    const p = (async () => {
      const j = await (await fetch(`lvl/${ad}.json`)).json(); await this.cozucu; const g = await this.model(`lvl/${ad}.glb`); const b = { ad, j, grup: g.scene, sabit: [], dyn: {}, mats: {}, lm: {}, isiklar: {}, env: {}, etiketli: [] };
      await Promise.all(Object.entries(j.mats).map(async ([n, d]) => { b.mats[n] = await this.malzeme(n, d, b); }));
      const isle = (o, sabit) => o.traverse(m => {
        if (!m.isMesh) return; const n = m.material.name; let mt = b.mats[n]; if (!mt) { console.warn('malzeme yok', n); return; }
        if (sabit && mt.isMeshStandardMaterial && !mt.transparent) { if (!b.mats['s:' + n]) { const c = mt.clone(); c.userData = { ...mt.userData }; b.mats['s:' + n] = this.yama(c, 1); } mt = b.mats['s:' + n]; m.receiveShadow = true; m.userData.sabit = 1; }
        else if (!sabit && mt.isMeshStandardMaterial && !mt.transparent) { m.castShadow = m.receiveShadow = true; }
        m.material = mt; m.matrixAutoUpdate = !sabit; m.updateMatrix();
      });
      for (const o of [...g.scene.children]) { const s = o.name.startsWith('st_'); isle(o, s); if (s) { o.userData.tag = o.name.slice(3) === 'hep' ? null : o.name.slice(3).split(/[+_ ]/); b.etiketli.push(o); } else if (o.name.startsWith('dy_')) { b.dyn[o.name.slice(3)] = o; o.userData.p0 = o.position.clone(); o.userData.r0 = o.rotation.clone(); } }
      for (const r of j.extra?.resim || []) { const map = await this.doku(r.t), pg = new T.PlaneGeometry(r.w, r.h), q = new T.Mesh(pg, b.mats['resim_' + r.t] = new T.MeshBasicMaterial({ map, fog: false })); for (let i = 0; i < pg.attributes.uv.count; i++) pg.attributes.uv.setY(i, 1 - pg.attributes.uv.getY(i)); q.material.color.setScalar(r.k || 1); q.position.set(r.p[0], r.p[2], -r.p[1]); q.rotation.y = r.yaw + Math.PI / 2; b.grup.add(q); }
      return b;
    })(); this.bolumler.set(ad, p); return p;
  }
  // belleği boşalt: yakında gerekmeyen bölüm, ışık haritası ve dokuları bırak
  async bosalt(bolumler, haritalar, kisiMats) {
    const tut = new Set(kisiMats); for (const [ad, p] of [...this.bolumler]) { const b = await p.catch(() => null); if (!b) { this.bolumler.delete(ad); continue; } for (const v in b.lm) if (!haritalar.has(`${ad}_${v}`) && !(b === this.bolum && v === this.varyant)) { b.lm[v].then(t => t.dispose()); this.texler.delete(`lm/${ad}_${v}`); delete b.lm[v]; if (b.env[v]) { b.env[v].dispose(); delete b.env[v]; } } if (!bolumler.has(ad) && b !== this.bolum) { b.grup.traverse(o => o.geometry?.dispose()); for (const n in b.mats) b.mats[n].dispose(); this.bolumler.delete(ad); } else { for (const n in b.mats) for (const k of ['map', 'normalMap', 'roughnessMap', 'metalnessMap', 'emissiveMap', 'lightMap']) if (b.mats[n][k]) tut.add(b.mats[n][k]); for (const v in b.lm) tut.add(await b.lm[v]); } }
    for (const [k, p] of [...this.texler]) { const t = await p.catch(() => null); if (!t || !tut.has(t)) { t?.dispose(); this.texler.delete(k); } }
  }
  async isikHaritasi(b, v) { if (!b.lm[v]) b.lm[v] = this.doku(`${b.ad}_${v}`, { yol: 'lm/', lm: 1, kenar: 1 }); return b.lm[v]; }
  async gec(ad, varyant) {
    const b = await this.bolumYukle(ad); const vj = b.j.variants[varyant]; if (!vj) throw new Error(ad + ' ' + varyant); const lm = await this.isikHaritasi(b, varyant);
    if (this.bolum && this.bolum !== b) this.sahne.remove(this.bolum.grup); if (this.isikGrup) { this.sahne.remove(this.isikGrup); this.isikGrup.traverse(l => l.shadow?.map?.dispose?.()); }
    this.bolum = b; this.varyant = varyant; this.sahne.add(b.grup);
    for (const o of b.etiketli) o.visible = !o.userData.tag || o.userData.tag.some(t => t === varyant || (vj.tags || []).includes(t));
    for (const n in b.dyn) if (n.startsWith('v_')) b.dyn[n].visible = n.slice(2) === vj.dis;
    for (const [n, m] of Object.entries(b.mats)) { if (n.startsWith('s:')) { m.lightMap = lm; m.lightMapIntensity = vj.k * Math.PI; if (m.userData.em) m.emissiveIntensity = m.userData.em * (vj.ekran ?? 1); m.needsUpdate = true; } if (m.userData.isik) { const e = (vj.em || {})[m.userData.isik] ?? 0; m.userData.guc = e ? Math.min(6, e * .8) : .02; m.color.copy(m.userData.renk).multiplyScalar(m.userData.guc); } if (m.userData.em && !n.startsWith('s:')) m.emissiveIntensity = m.userData.em * (vj.ekran ?? 1); }
    const G = this.isikGrup = new T.Group(); this.canliIsik = [];
    for (const l of (b.j.lights[varyant] || [])) {
      let L; const c = new T.Color(...l.c); if (l.k === 'spot') { L = new T.SpotLight(c, l.i, l.d || 0, Math.min(1.45, l.a * Math.PI / 180), .8, 2); } else if (l.k === 'dir') L = new T.DirectionalLight(c, l.i); else L = new T.PointLight(c, l.i, l.d || 0, 2);
      L.position.copy(V(...l.p)); if (l.to && L.target) { L.target.position.copy(V(...l.to)); G.add(L.target); }
      if (l.s && L.shadow) { L.castShadow = true; L.shadow.mapSize.setScalar(this.golgeBoy); L.shadow.bias = -.0006; L.shadow.normalBias = .02; L.shadow.radius = 2.2; const c2 = L.shadow.camera; c2.near = .1; c2.far = 16; if (l.k === 'dir') { c2.left = c2.bottom = -7; c2.right = c2.top = 7; } }
      L.userData.i = l.i; G.add(L); this.canliIsik.push(L);
    }
    this.sahne.add(G); const bx = b.j.box; const pr = b.j.extra.prob || [(bx[0][0] + bx[1][0]) / 2, (bx[0][1] + bx[1][1]) / 2, 1.5];
    this.u.uMin.value.set(bx[0][0], bx[0][2], -bx[1][1]); this.u.uMax.value.set(bx[1][0], bx[1][2], -bx[0][1]); this.u.uProb.value.copy(V(...pr)); this.u.uOrt.value = vj.ort || .8; this.u.uIsik.value = 1; this.isikKat = 1;
    this.sahne.background = new T.Color(vj.fon || '#05070b'); this.sahne.fog = vj.sis ? new T.FogExp2(vj.sis[0], vj.sis[1]) : null;
    { const o = (vj.ort || .8) * (vj.dolgu ?? .55); this.u.uDol.value.setRGB(o * 1.02, o * .98, o * .94); } for (const n in b.mats) { const q = b.mats[n]; if (q.userData.sky) q.color.setScalar(q.userData.sky * (vj.disk ?? 1)); }
    this.pozlama = vj.poz || 1; this.ton = vj.ton || [1, 1, 1]; b.gizle?.(); this.envCek(b, varyant); return b;
  }
  envCek(b, v) { // odanın gerçek yansıması
    if (!b.env[v]) {
      const rt = new T.WebGLCubeRenderTarget(this.kalite === 'dusuk' ? 128 : 256, { type: T.HalfFloatType, generateMipmaps: false }); const c = new T.CubeCamera(.05, 120, rt); c.position.copy(this.u.uProb.value); const g = []; this.sahne.traverse(o => { if (o.userData.npc && o.visible) { o.visible = false; g.push(o); } });
      const e0 = this.sahne.environment; this.sahne.environment = null; let e = null; for (let t = 0; t < 2; t++) { c.update(this.r, this.sahne); const y = this.pm.fromCubemap(rt.texture); e?.dispose(); e = y; this.sahne.environment = y.texture; } g.forEach(o => o.visible = true); this.sahne.environment = e0; b.env[v] = e.texture; b.env[v].dispose = () => e.dispose(); rt.dispose();
    }
    this.sahne.environment = b.env[v]; this.sahne.environmentIntensity = 1;
  }
  isik(k) { this.isikKat = k; this.u.uIsik.value = k; for (const l of this.canliIsik) l.intensity = l.userData.i * k; const b = this.bolum; for (const n in b.mats) { const m = b.mats[n]; if (m.userData.isik) m.color.copy(m.userData.renk).multiplyScalar(m.userData.guc * k); } this.sahne.environmentIntensity = .25 + .75 * k; }
  fenerAc(a) { this.fenerAcik = a; this.u.uFener.value = a ? 3.2 : 0; this.fener.intensity = a ? 9 : 0; }
  ciz(dt) { if (!this.bolum || !this.ton) return;
    this.zaman += dt; this.post.ciz(this.sahne, this.kam, { t: this.zaman, poz: this.pozlama, ton: this.ton });
  }
}
// --- son işlem: parıltı, film tonu, kenar karartma, gren
class Son {
  constructor(r) {
    this.r = r; this.ornek = 4; this.parilti = true; this.s = new T.Scene(); this.c = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new T.Mesh(new T.PlaneGeometry(2, 2)); this.q.frustumCulled = false; this.s.add(this.q);
    const vs = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}'; const M = (fs, un) => new T.ShaderMaterial({ vertexShader: vs, fragmentShader: fs, uniforms: un, depthTest: false, depthWrite: false });
    this.mB = M('varying vec2 u;uniform sampler2D a;uniform vec2 p;void main(){vec3 c=vec3(0.);for(int i=-1;i<=1;i+=2)for(int j=-1;j<=1;j+=2)c+=min(texture2D(a,u+vec2(float(i),float(j))*p).rgb,vec3(12.));c*=.25;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.85,2.4,l),1.);}', { a: { value: null }, p: { value: new T.Vector2() } });
    this.mL = M('varying vec2 u;uniform sampler2D a;uniform vec2 d;void main(){vec3 c=texture2D(a,u).rgb*.227;c+=(texture2D(a,u+d*1.385).rgb+texture2D(a,u-d*1.385).rgb)*.316;c+=(texture2D(a,u+d*3.231).rgb+texture2D(a,u-d*3.231).rgb)*.0703;gl_FragColor=vec4(c,1.);}', { a: { value: null }, d: { value: new T.Vector2() } });
    this.mS = M(`varying vec2 u;uniform sampler2D a,b1,b2;uniform float t,poz,kar,kir,bula,vig,doy,par;uniform vec3 ton;
      vec3 aces(vec3 v){v=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777)*v;vec3 a=v*(v+.0245786)-.000090537;vec3 b=v*(.983729*v+.4329510)+.238081;return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*(a/b),0.,1.);}
      float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
      void main(){vec2 q=u-.5;float r2=dot(q,q);vec2 k=q*r2*kir;vec3 c;
        if(bula>.01){c=vec3(0.);float w=0.;for(int i=0;i<12;i++){float an=float(i)*2.399;float rr=sqrt(float(i)+.5)/3.5*bula*.022;c+=texture2D(a,u+vec2(cos(an),sin(an))*rr).rgb;w+=1.;}c/=w;}
        else c=vec3(texture2D(a,u-k).r,texture2D(a,u).g,texture2D(a,u+k).b);
        c+=par*(texture2D(b1,u).rgb*.35+texture2D(b2,u).rgb*.55); c*=ton*poz*1.55; c*=1.-vig*smoothstep(.12,.62,r2);
        c=aces(c); float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,doy); c=mix(c,c*c*(3.-2.*c),.16);
        c=mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,c)); c+=(h(gl_FragCoord.xy+fract(t)*61.)-.5)*(.034-.018*l); gl_FragColor=vec4(c*(1.-kar),1.);}`, { a: { value: null }, b1: { value: null }, b2: { value: null }, t: { value: 0 }, poz: { value: 1 }, kar: { value: 0 }, kir: { value: .006 }, bula: { value: 0 }, vig: { value: .75 }, doy: { value: 1.02 }, par: { value: 1 }, ton: { value: new T.Vector3(1, 1, 1) } });
    this.o = this.mS.uniforms;
  }
  boyut(w, h) {
    [this.A, this.B1, this.B2, this.C1, this.C2].forEach(x => x?.dispose()); this.w = w; this.h = h; const o = { type: T.HalfFloatType, minFilter: T.LinearFilter, magFilter: T.LinearFilter, depthBuffer: false };
    this.A = new T.WebGLRenderTarget(w, h, { ...o, depthBuffer: true, samples: this.ornek }); const f = (k) => new T.WebGLRenderTarget(Math.max(1, w / k | 0), Math.max(1, h / k | 0), o); this.B1 = f(4); this.B2 = f(4); this.C1 = f(12); this.C2 = f(12);
  }
  gecis(m, rt) { this.q.material = m; this.r.setRenderTarget(rt); this.r.render(this.s, this.c); }
  ciz(s, c, p) {
    const r = this.r; r.setRenderTarget(this.A); r.render(s, c); const u = this.o; u.par.value = this.parilti ? 1 : 0;
    if (this.parilti) {
      const sm = r.shadowMap.autoUpdate; r.shadowMap.autoUpdate = false;
      this.mB.uniforms.a.value = this.A.texture; this.mB.uniforms.p.value.set(1 / this.w, 1 / this.h); this.gecis(this.mB, this.B1); const L = this.mL.uniforms;
      L.a.value = this.B1.texture; L.d.value.set(1 / this.B1.width, 0); this.gecis(this.mL, this.B2); L.a.value = this.B2.texture; L.d.value.set(0, 1 / this.B1.height); this.gecis(this.mL, this.B1);
      L.a.value = this.B1.texture; L.d.value.set(1.2 / this.C1.width, 0); this.gecis(this.mL, this.C1); L.a.value = this.C1.texture; L.d.value.set(0, 1.2 / this.C1.height); this.gecis(this.mL, this.C2); L.a.value = this.C2.texture; L.d.value.set(2.4 / this.C1.width, 0); this.gecis(this.mL, this.C1); L.a.value = this.C1.texture; L.d.value.set(0, 2.4 / this.C1.height); this.gecis(this.mL, this.C2); r.shadowMap.autoUpdate = sm;
    }
    u.a.value = this.A.texture; u.b1.value = this.B1.texture; u.b2.value = this.C2.texture; u.t.value = p.t % 100; u.poz.value = p.poz; u.ton.value.set(...p.ton); this.gecis(this.mS, null);
  }
}
