"""Yayından önce çalıştır: dosya listesini ve özetleri çıkarıp sw.js üretir."""
import hashlib,json,os
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L={}
for d in ('','js','lib','font','simge','ses','lvl','lm','ch','tex'):
    for f in sorted(os.listdir(os.path.join(K,d))):
        p=os.path.join(K,d,f); y=f'{d}/{f}' if d else f
        if not os.path.isfile(p) or (not d and f not in('index.html','manifest.webmanifest')) or f.startswith(('.','ekran-')) or f.endswith(('.txt','.glb')): continue
        b=open(p,'rb').read(); L[y]=[hashlib.sha256(b).hexdigest()[:10],len(b)]
s=hashlib.sha256(json.dumps(L).encode()).hexdigest()[:8]; t=open(K+'/sw.kalip.js').read().replace('@SURUM@',s).replace('@LISTE@',json.dumps(L,separators=(',',':')))
open(K+'/sw.js','w').write(t); print('sürüm',s,len(L),'dosya',sum(x[1] for x in L.values())>>20,'MB')
