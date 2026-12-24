import cv2,numpy as np,json,glob,os,hashlib,sys
P='/home/claude/work/chars/proc/'; O='/home/claude/game/ch/'; seen=json.load(open(P+'seen.json')) if os.path.exists(P+'seen.json') else {}
def hsvmask(im,h0,h1,s0=60,v0=20): h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); return ((h[...,0]>=h0)&(h[...,0]<=h1)&(h[...,1]>=s0)&(h[...,2]>=v0))
def tint(im,mask,rgb,gain=1.0,keep=.0,contrast=1.0):
    f=im.astype(np.float32); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); m=g[mask].mean(); n=(1+(g/m-1)*contrast)*gain; t=np.dstack([n*rgb[2],n*rgb[1],n*rgb[0]]); a=cv2.GaussianBlur(mask.astype(np.float32),(0,0),1.5)[...,None]; return np.clip(f*(1-a)+(t*(1-keep)+f*keep)*a,0,255).astype(np.uint8)
def region(im,x0,x1,y0,y1): s=im.shape[0]; m=np.zeros(im.shape[:2],bool); m[int(y0*s):int(y1*s),int(x0*s):int(x1*s)]=True; return m
def patch(im,cx,cy,r,dx,dy):
    s=im.shape[0]; cx,cy,r,dx,dy=[int(v*s) for v in(cx,cy,r,dx,dy)]; yy,xx=np.mgrid[0:s,0:s]; a=np.clip((r-np.hypot(xx-cx,yy-cy))/(r*.12),0,1)[...,None]; sh=np.roll(im,(dy,dx),(0,1)).astype(np.float32); return (im*(1-a)+sh*a).astype(np.uint8)
def rectpatch(im,x0,x1,y0,y1,dx,dy):
    s=im.shape[0]; a=np.zeros((s,s),np.float32); a[int(y0*s):int(y1*s),int(x0*s):int(x1*s)]=1; a=cv2.GaussianBlur(a,(0,0),6)[...,None]; sh=np.roll(im,(int(dy*s),int(dx*s)),(0,1)).astype(np.float32); return (im*(1-a)+sh*a).astype(np.uint8)
def nologo0204(im): return patch(im,.563,.173,.082,.39,0)
def shirt02(im,col,trim,gain=1,cut=.42):
    im=nologo0204(im); s=im.shape[0]; R=region(im,0,1,0,cut)|region(im,.755,1,0,1); den=region(im,0,.742,.41,1); R&=~den
    org=hsvmask(im,5,22,90)&R; navy=(cv2.cvtColor(im,cv2.COLOR_BGR2HSV)[...,2]<150)&hsvmask(im,100,125,190)&R; out=tint(im,R,col,gain,contrast=1.5); out=tint(out,cv2.dilate(org.astype(np.uint8),np.ones((5,5)))>0,trim); return out
E={
'yusuf':lambda im:shirt02(im,(104,112,120),(58,64,72)),
'kerem':lambda im:shirt02(im,(36,84,66),(222,214,190),cut=.41),
'ogr3':lambda im:shirt02(im,(96,38,42),(40,40,46),cut=.41),
'ogr2':lambda im:shirt02(im,(44,46,52),(150,120,60)),
}
def e01(im,shirt,tr,g1,g2):
    T=region(im,.355,.715,0,.98); sh=~T&~region(im,0,.34,.06,.32); sh&=~region(im,.70,.90,.12,.21)
    return tint(tint(im,sh,shirt,g1,contrast=1.6),T,tr,g2,contrast=.9)
E['hasan']=lambda im:e01(im,(150,176,200),(34,40,54),1,1)
def e06(im,col):
    im=rectpatch(im,.18,.31,.10,.19,0,-.1); im=rectpatch(im,.42,.64,.11,.24,0,-.14); return tint(im,region(im,0,1,0,.41)|region(im,.77,1,0,1),col,1,contrast=1.8)
E['ogr1']=lambda im:e06(im,(196,186,160))
def onur(im): h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.int32); m=hsvmask(im,150,180,50)|hsvmask(im,0,6,50); h[...,0]=np.where(m,108,h[...,0]); h[...,1]=np.where(m,(h[...,1]*.55).astype(int),h[...,1]); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
E['onur']=onur
def ayse(im): # female_casualsuit01
    s=im.shape[0]; im=rectpatch(im,.70,.90,.14,.33,0,0) ; R=region(im,0,1,0,.44)|region(im,.70,1,.55,.88); out=tint(im,R&hsvmask(im,90,130,40),(226,226,220),1,contrast=.8); org=hsvmask(out,4,24,90)&R; out=tint(out,cv2.dilate(org.astype(np.uint8),np.ones((9,9)))>0,(222,222,216)); 
    gm=region(im,.70,.88,.14,.32); out=tint(out,gm,(224,224,218),1,contrast=.15); return out
E['ayse']=ayse
SZ=lambda n:(256 if n.startswith(('eyes','teeth','eyebrows','eyelashes','tongue')) else 128 if 'gen_' in n else 256 if n.startswith('skin_rough') else 512 if n.startswith(('hair','outfit_shoes')) else 1024)
for c in sys.argv[1:]:
    mj=json.load(open(P+c+'.mats.json')); names={}
    for f in glob.glob(P+c+'__*'):
        n=os.path.basename(f)[len(c)+2:].rsplit('.',1)[0]; im=cv2.imread(f,cv2.IMREAD_UNCHANGED); ed=n.startswith('outfit_') and 'casualsuit' in n and 'normal' not in n and c in E
        if ed: im=E[c](im[...,:3])
        if 'casualsuit' in n and 'normal' in n:
            if '02' in n or '04' in n: im=patch(im,.563,.173,.086,.39,0)
            if '06' in n: im=rectpatch(im,.18,.31,.10,.19,0,-.1); im=rectpatch(im,.42,.64,.11,.24,0,-.14)
        if n.startswith('look') and im.shape[2]==4:  # saç dibi dolu, sakal noktalı
            s=im.shape[0]; a=im[...,3].astype(np.float32); hair=np.zeros((s,s),bool); hair[:int(.86*s),int(.62*s):int(.822*s)]=True; rg=np.random.default_rng(7); nz=cv2.GaussianBlur(rg.random((s,s)).astype(np.float32),(0,0),.8); nz=np.clip((nz-nz.mean())/nz.std()*.32+.62,.12,1.15)
            beard=np.zeros((s,s),bool); beard[int(.33*s):int(.70*s),int(.822*s):]=True; im[...,:3]=np.where(hair[...,None],im[...,:3]*.75,im[...,:3]*.34).astype(np.uint8); im[...,3]=np.where(hair,np.clip(cv2.GaussianBlur(a,(0,0),1.6)*1.7,0,255),np.where(beard,np.clip(a*1.05*nz,0,255),a*.62)).astype(np.uint8)
        h=hashlib.md5(im.tobytes()).hexdigest()[:10]
        if h not in seen:
            s=SZ(n); s=512 if ('normal' in n and 'shoes' in n) else s; r=cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA) if im.shape[0]>s else im; fn=(n if not ed else c+'_'+n)[:40].replace('.','_'); seen[h]=fn; cv2.imwrite(O+fn+'.webp',r,[cv2.IMWRITE_WEBP_QUALITY,84 if 'normal' not in n else 88])
        names[n]=seen[h]
    for m in mj.values():
        for k in('map','nor','mr'): m[k]=names.get(m[k]) if m[k] else None
    json.dump(mj,open(O+c+'.json','w'),separators=(',',':')); print(c,os.path.getsize(O+c+'.json'))
json.dump(seen,open(P+'seen.json','w'))
