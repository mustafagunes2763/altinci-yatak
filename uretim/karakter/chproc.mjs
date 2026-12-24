import {NodeIO,Document} from '@gltf-transform/core'; import {ALL_EXTENSIONS,EXTMeshoptCompression,KHRMeshQuantization} from '@gltf-transform/extensions'; import {resample,quantize,reorder,prune,dedup,meshopt} from '@gltf-transform/functions'; import {MeshoptEncoder,MeshoptDecoder,MeshoptSimplifier} from 'meshoptimizer'; import fs from 'fs';
await MeshoptEncoder.ready; await MeshoptSimplifier.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
const [,,src,dst]=process.argv; const doc=await io.read(src); const root=doc.getRoot();
const mesh=root.listMeshes()[0], node=root.listNodes().find(n=>n.getMesh()===mesh), skin=node.getSkin(); const names=mesh.getExtras().targetNames; const buf=root.listBuffers()[0];
const groups={blink:['eyeBlinkLeft','eyeBlinkRight'],wide:['eyeWideLeft','eyeWideRight'],squint:['eyeSquintLeft','eyeSquintRight'],browDown:['browDownLeft','browDownRight'],browUp:['browInnerUp'],browOut:['browOuterUpLeft','browOuterUpRight'],jaw:['jawOpen'],smile:['mouthSmile'],frown:['mouthFrown'],pucker:['mouthPucker'],press:['mouthPress'],PP:['viseme_PP'],FF:['viseme_FF'],SS:['viseme_SS'],aa:['viseme_aa'],E:['viseme_E'],O:['viseme_O'],U:['viseme_U']}; const gk=Object.keys(groups);
const prims=mesh.listPrimitives(); const P=prims[0].getAttribute('POSITION').getArray(),N=prims[0].getAttribute('NORMAL').getArray(),UV=prims[0].getAttribute('TEXCOORD_0').getArray(),J=prims[0].getAttribute('JOINTS_0').getArray(),WW=prims[0].getAttribute('WEIGHTS_0').getArray(),nv=P.length/3;
const T=gk.map(g=>{const o=new Float32Array(nv*3);for(const n of groups[g]){const a=prims[0].listTargets()[names.indexOf(n)].getAttribute('POSITION').getArray();for(let i=0;i<o.length;i++)o[i]+=a[i]}return o});
{const js=skin.listJoints(),pj=js.findIndex(j=>j.getName()==='Phone');if(pj>=0){const M=skin.getInverseBindMatrices().getElement(pj,[]);/* rest rotation identity-ish: o=-R^T t */const o=[0,1,2].map(r=>-(M[r*4]*M[12]+M[r*4+1]*M[13]+M[r*4+2]*M[14]));let c=0;for(let i=0;i<nv;i++)if(J[i*4]===pj&&WW[i*4]>.5){for(let k=0;k<3;k++)P[i*3+k]=o[k]+(P[i*3+k]-o[k])*1000;c++}console.log('phone verts',c,o)}}
const face=new Uint8Array(nv);for(const t of T)for(let i=0;i<nv;i++)if(Math.hypot(t[i*3],t[i*3+1],t[i*3+2])>2e-5)face[i]=1;
const budget={Teeth:900,Outfit:9000,Shoes:1500,'Short hair':12000,'Buzz cut':5000,Beard:4500,'Heels':700,'Heel soles':200,'Skin details':1e9,Eyes:700,'Chef jacket':3000,Gold:150};
const parent=node.getParentNode()||root.listScenes()[0];let tot=0;
const mats={};
function emit(name,idx,mat,morph){ if(!idx.length)return; const map=new Map(),ord=[];const out=new Uint16Array(idx.length);for(let i=0;i<idx.length;i++){let k=map.get(idx[i]);if(k===undefined){k=ord.length;map.set(idx[i],k);ord.push(idx[i])}out[i]=k} if(ord.length>65535)throw 'big';
 const take=(A,n,C)=>{const o=new C(ord.length*n);ord.forEach((v,i)=>{for(let k=0;k<n;k++)o[i*n+k]=A[v*n+k]});return o}; const ac=(a,t)=>doc.createAccessor().setArray(a).setType(t).setBuffer(buf);
 const p=doc.createPrimitive().setMaterial(mat).setIndices(ac(out,'SCALAR')).setAttribute('POSITION',ac(take(P,3,Float32Array),'VEC3')).setAttribute('NORMAL',ac(take(N,3,Float32Array),'VEC3')).setAttribute('TEXCOORD_0',ac(take(UV,2,Float32Array),'VEC2')).setAttribute('JOINTS_0',ac(take(J,4,Uint8Array),'VEC4')).setAttribute('WEIGHTS_0',ac(take(WW,4,Float32Array),'VEC4'));
 const m=doc.createMesh(name).addPrimitive(p);const used=[]; if(morph)gk.forEach((g,gi)=>{const a=take(T[gi],3,Float32Array);let mx=0;for(const v of a)mx=Math.max(mx,Math.abs(v));if(mx>1e-4){p.addTarget(doc.createPrimitiveTarget().setAttribute('POSITION',ac(a,'VEC3')));used.push(g)}}); if(used.length)m.setExtras({targetNames:used}).setWeights(used.map(()=>0));
 const n=doc.createNode(name).setMesh(m).setSkin(skin); parent.addChild(n); tot+=idx.length/3; return [name,idx.length/3,ord.length,used.length]}
const log=[];const seen={};
prims.forEach((p,pi)=>{const mat=p.getMaterial(),n=mat.getName();let idx=Array.from(p.getIndices().getArray());const key=n;
 if(n==='Skin'){const h=[],b=[];for(let i=0;i<idx.length;i+=3){const f=face[idx[i]]||face[idx[i+1]]||face[idx[i+2]];(f?h:b).push(idx[i],idx[i+1],idx[i+2])} 
  const bs=simp(b,4200); log.push(emit('Skin_yuz',h,mat,true),emit('Skin_govde',bs,mat,false));return}
 const bud=budget[n]??5000; if(idx.length/3>bud*1.1)idx=simp(idx,bud,/hair|Buzz|Beard/.test(n));
 const anyF=idx.some(i=>face[i]); const nm=n+(seen[n]?'_'+seen[n]:'');seen[n]=(seen[n]||0)+1; log.push(emit(nm,idx,mat,anyF&&!/hair|Buzz|Hair|Shoes|Outfit/.test(n)))});
function simp(idx,target,cards){ if(idx.length/3<=target)return idx; if(cards){ // drop whole cards (connected comps) at random
   const par=new Int32Array(nv).map((_,i)=>i);const f=x=>{while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x};for(let i=0;i<idx.length;i+=3){const a=f(idx[i]);par[f(idx[i+1])]=a;par[f(idx[i+2])]=f(a)} const keep=target/(idx.length/3);const o=[];for(let i=0;i<idx.length;i+=3){const r=f(idx[i]);const h=((r*2654435761)>>>0)/4294967296;if(h<keep)o.push(idx[i],idx[i+1],idx[i+2])}return o}
 const [r]=MeshoptSimplifier.simplify(new Uint32Array(idx),P,3,Math.floor(target)*3,.012,['LockBorder']);return Array.from(r)}
node.setMesh(null).setSkin(null); mesh.dispose();
for(const a of root.listAnimations())for(const c of a.listChannels()){const p=c.getTargetPath(),nn=c.getTargetNode()?.getName()||'';if(p==='scale'||p==='weights'||(p==='translation'&&nn!=='Hips'&&nn!=='Phone')||/Hand(Thumb|Index|Middle|Ring|Pinky)4|Toe_End|HeadTop|Jaw|Eye|WeaponR/.test(nn))c.dispose()}
await doc.transform(prune({keepAttributes:false,keepLeaves:true}),dedup(),resample({tolerance:2e-3}));
// textures out
const base=dst.replace(/\.glb$/,'');const texs=[];for(const t of root.listTextures()){texs.push([t.getName()||t.getURI(),t.getMimeType()]);const f=`${base}__${(t.getName()||t.getURI()).replace(/\.[a-z]+$/,'')}.${t.getMimeType().split('/')[1]}`;fs.writeFileSync(f,t.getImage())}
const mj={};for(const m of root.listMaterials()){const g=(t)=>t?(t.getName()||t.getURI()).replace(/\.[a-z]+$/,''):null;mj[m.getName()]={c:m.getBaseColorFactor(),r:m.getRoughnessFactor(),m:m.getMetallicFactor(),a:m.getAlphaMode(),ds:m.getDoubleSided(),map:g(m.getBaseColorTexture()),nor:g(m.getNormalTexture()),mr:g(m.getMetallicRoughnessTexture())};m.setBaseColorTexture(null).setNormalTexture(null).setMetallicRoughnessTexture(null).setOcclusionTexture(null).setEmissiveTexture(null)}
fs.writeFileSync(base+'.mats.json',JSON.stringify(mj));
for(const m of root.listMaterials())for(const e of m.listExtensions())e.dispose();
await doc.transform(prune({keepAttributes:true,keepLeaves:true}),meshopt({encoder:MeshoptEncoder,level:'high',quantizePosition:14,quantizeNormal:8,quantizeTexcoord:12,quantizeWeight:8,quantizationVolume:'scene'}));
await io.write(dst,doc);console.log(dst,'tris',tot,'KB',fs.statSync(dst).size>>10,JSON.stringify(log),root.listAnimations().map(a=>a.getName()).join());
