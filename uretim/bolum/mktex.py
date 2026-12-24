import numpy as np, cv2, os
A='/home/claude/assets/tex/'; O='/home/claude/game/tex/'
def rd(n,g=False): 
    im=cv2.imread(A+n+'.jpg',cv2.IMREAD_GRAYSCALE if g else cv2.IMREAD_COLOR); assert im is not None,n; return im
def wr(n,im,s=None,q=82):
    if s: im=cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA)
    cv2.imwrite(O+n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])
def nrm(h,k): # height->normal gl
    h=h.astype(np.float32); dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k
    n=np.dstack([np.ones_like(h),dy,-dx]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255).astype(np.uint8)
rng=np.random.default_rng(3)
def noise(s,o,seed=0):
    r=np.random.default_rng(seed); out=np.zeros((s,s),np.float32)
    for k in o:
        g=r.random((k,k)).astype(np.float32); g=np.pad(g,((0,1),(0,1)),mode='wrap'); 
        x=np.linspace(0,k,s,endpoint=False); xi=x.astype(int); f=x-xi; f=f*f*(3-2*f)
        a=g[xi][:,xi]*(1-f)[None]+g[xi][:,xi+1]*f[None]; b=g[xi+1][:,xi]*(1-f)[None]+g[xi+1][:,xi+1]*f[None]
        out+=(a*(1-f)[:,None]+b*f[:,None])/len(o)
    return out
# --- granite tile 2x2 (60cm) and room tile 3x3 (33cm)
def tile(name,base,n,grout,gcol,bright,contrast,seed,rough,tint=(1,1,1)):
    s=1024; b=cv2.cvtColor(rd(base),cv2.COLOR_BGR2GRAY).astype(np.float32); b=cv2.resize(b,(s,s)); b=(b-b.mean())/b.std()
    b=b*contrast+bright; c=np.dstack([b*tint[2],b*tint[1],b*tint[0]]); w=s//n; r=np.random.default_rng(seed)
    out=np.zeros_like(c); 
    for i in range(n):
        for j in range(n):
            y0,y1,x0,x1=i*s//n,(i+1)*s//n,j*s//n,(j+1)*s//n
            sh=(r.integers(0,s),r.integers(0,s)); t=np.roll(c,sh,(0,1))
            if r.random()<.5: t=t[:,::-1]
            out[y0:y1,x0:x1]=t[y0:y1,x0:x1]*(1+r.normal(0,.018))+r.normal(0,1.5)
    yy,xx=np.mgrid[0:s,0:s]; d=np.minimum(np.minimum(xx%(s/n),s/n-xx%(s/n)),np.minimum(yy%(s/n),s/n-yy%(s/n)))
    g=np.clip((grout+1-d),0,1); dirt=noise(s,[4,9,21],seed)
    out=out*(1-.06*dirt[...,None])
    out=out*(1-g[...,None])+np.array(gcol[::-1],np.float32)*(.85+.3*dirt[...,None])*g[...,None]
    wr(name,np.clip(out,0,255).astype(np.uint8),1024,80)
    ro=rough+ (noise(s,[3,7,19,43],seed+1)-.5)*.16; ro=np.clip(ro*(1-g)+.85*g,0,1); wr(name+'_r',(ro*255).astype(np.uint8),512,80)
    hh=np.clip(d/ (grout+2.5),0,1); wr(name+'_n',nrm(hh*1.0,1.2),1024,86)
tile('granit','terrazzo_tiles_diff',2,1.6,(120,118,114),176,9,5,.24,(1.0,.985,.955))
_b=noise(1024,[3,7,17,41,97],77); _b=(_b-_b.mean())/_b.std(); _sp=np.random.default_rng(5).random((1024,1024)).astype(np.float32); _sp=cv2.GaussianBlur((_sp>.985).astype(np.float32),(0,0),1.1); _sp/=_sp.max(); _t=np.clip(128+_b*22-_sp*40,0,255).astype(np.uint8); cv2.imwrite(A+'_oda.jpg',_t); tile('odazemin','_oda',3,2.0,(150,140,126),190,5.5,9,.33,(1.0,.955,.885))
# fabrics
w=cv2.resize(rd('Fabric032_Color',True),(1024,1024)).astype(np.float32); w=w/w.mean(); 
def stripes(name,cols,ws,q=80):
    s=1024; line=np.zeros((s,3),np.float32); x=0; tot=sum(ws); 
    for c,wd in zip(cols,ws):
        a=int(x/tot*s); x+=wd; b=int(x/tot*s); line[a:b]=c[::-1]
    im=np.repeat(line[None],s,0)*w[...,None]*(1-.05*noise(s,[5,11],7))[...,None]; im=cv2.GaussianBlur(im,(3,3),0); wr(name,np.clip(im,0,255).astype(np.uint8),1024,q)
B=(66,98,150);L=(206,216,232);W=(232,234,236)
stripes('cizgili',[W,B,W,L,W,B,W,L],[10,5,2.2,1.4]*2)
stripes('silte',[(226,224,214),(92,112,150),(226,224,214),(150,164,190),(226,224,214),(92,112,150),(226,224,214),(150,164,190)],[7,1.2,1.4,1.0]*2)
wr('kumas_n',rd('Fabric032_NormalGL'),512,86)
wr('kumas',np.clip(w*232,0,255).astype(np.uint8),512,80)
f=rd('Fabric034_Color',True).astype(np.float32); wr('battaniye',np.clip(f/f.mean()*205,0,255).astype(np.uint8),512,80); wr('battaniye_n',rd('Fabric034_NormalGL'),512,85)
f=rd('Fabric036_Color',True).astype(np.float32); wr('perde',np.clip(f/f.mean()*215,0,255).astype(np.uint8),512,80); wr('perde_n',rd('Fabric036_NormalGL'),512,85)
# plaster (gray, tinted at runtime)
p=rd('Plaster001_Color',True).astype(np.float32); p=p/cv2.GaussianBlur(p,(0,0),60); dirt=noise(1024,[2,5,11,23],11); wr('siva',np.clip(p*(236-14*dirt),0,255).astype(np.uint8),1024,80); wr('siva_n',rd('Plaster001_NormalGL'),1024,86)
wr('tavanpanel',rd('OfficeCeiling001_Color'),1024,80); wr('tavanpanel_n',rd('OfficeCeiling001_NormalGL'),1024,85)
# wood laminates, gray-normalised so tint sets colour
for n,src,c in(('laminat','angli_veneer_diff',1.0),('laminat2','cherry_veneer_diff',1.0),('ceviz','european_walnut_veneer_04_diff',1.0)):
    v=rd(src).astype(np.float32); v=v/v.mean((0,1))*np.array([1,1,1]); v=1+(v-1)*1.25; wr(n,np.clip(v*205,0,255).astype(np.uint8),1024,80)
wr('laminat_n',rd('angli_veneer_nor_gl'),512,85)
m=rd('Metal009_Color'); wr('celik',m,1024,82); wr('celik_n',rd('Metal009_NormalGL'),1024,86); r=rd('Metal009_Roughness',True).astype(np.float32); sm=noise(1024,[3,6,13,29],5); r=np.clip(r*.9+sm*46,0,255); wr('celik_r',r.astype(np.uint8),1024,80)
wr('fayans',rd('Tiles036_Color'),512,82); wr('fayans_n',rd('Tiles036_NormalGL'),512,86); wr('fayans_r',rd('Tiles036_Roughness',True),512,80)
wr('lastik',rd('Rubber001_Color'),512,82); wr('lastik_n',rd('Rubber001_NormalGL'),512,85)
wr('kar',rd('Snow006_Color'),1024,82); wr('kar_n',rd('Snow006_NormalGL'),1024,86); 
wr('karezik',rd('Snow014_Color'),1024,82); wr('karezik_n',rd('Snow014_NormalGL'),1024,86)
S=1024;R=np.random.default_rng(8);im=np.zeros((S,S),np.float32);hh=np.zeros((S,S),np.float32);bw,bh=S//4,S//8
for r in range(8):
    for c in range(-1,5):
        x0=c*bw+(bw//2 if r%2 else 0);y0=r*bh;v=R.normal(128,9);
        for xx in(x0,):
            a,b=max(0,xx+4),min(S,xx+bw-4)
            if b>a:
                R2=np.random.default_rng((r*7+(c%4))*13);im[y0+4:y0+bh-4,a:b]=128+R2.normal(0,10);hh[y0+4:y0+bh-4,a:b]=1
im[im==0]=70;hh=cv2.GaussianBlur(hh,(0,0),2.2);sp=cv2.GaussianBlur(R.random((S,S)).astype(np.float32),(0,0),1.2);sp=(sp-sp.mean())/sp.std();im=im+sp*7+(noise(S,[3,8,20],31)-.5)*30
wr('parke',np.clip(np.dstack([im*.98,im,im*1.01]),0,255).astype(np.uint8),1024,80);wr('parke_n',nrm(hh+sp*.02,2.2),1024,85);os.path.exists(O+'parke_r.webp') and os.remove(O+'parke_r.webp')
wr('beton',rd('concrete_wall_008_diff'),1024,80); wr('beton_n',rd('concrete_wall_008_nor_gl'),1024,85)
s=rd('white_stucco_diff',True).astype(np.float32); s=s/cv2.GaussianBlur(s,(0,0),70); wr('cephe',np.clip(s*(228-26*noise(1024,[2,4,9,17],21)),0,255).astype(np.uint8),1024,80); wr('cephe_n',rd('white_stucco_nor_gl'),1024,85)
