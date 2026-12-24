import numpy as np, cv2, random
O='/home/claude/game/tex/'
W,H=1536,1024
def ridge(seed,base,amp,oct=6):
    r=np.random.default_rng(seed); x=np.arange(W); y=np.zeros(W)
    for k in range(oct): f=2**k; y+=np.sin(x/W*2*np.pi*f*1.3+r.random()*6)*amp/f**1.05
    return (base+y).astype(int)
def make(night):
    r=random.Random(12); im=np.zeros((H,W,3),np.float32); yy=np.linspace(0,1,H)[:,None]
    if night: top=np.array([34,22,16]);bot=np.array([58,60,78]); im[:]=(top*(1-yy**1.6)+bot*yy**1.6)[:,None,:]
    else: top=np.array([232,226,220]);bot=np.array([240,236,232]); im[:]=(top*(1-yy)+bot*yy)[:,None,:]
    def fill(y,c,snow=None):
        for x in range(W): im[y[x]:,x]=c
    m1=ridge(3,430,70); m2=ridge(8,520,40)
    if night: 
        for x in range(W): im[m1[x]:,x]=np.array([44,36,32])*(1+.25*np.sin(x*.05)); 
        for x in range(W): im[m2[x]:,x]=(30,25,24)
    else:
        for x in range(W): im[m1[x]:,x]=(222,214,208)
        t=cv2.GaussianBlur(np.random.default_rng(2).random((H,W)).astype(np.float32),(0,0),9); t=(t-t.mean())/t.std()
        for x in range(W): im[m2[x]:,x]=(202,192,184)
        im[430:,:]+=(t[430:,:,None]*4)
    pts=[]
    for lay in range(4):
        x=-30; base=600+lay*78; 
        while x<W:
            w=r.randint(60,130)+lay*22; h=r.randint(80,190)+lay*46; y0=base-h+r.randint(-14,14); c=np.array([22,19,18])*(1+.25*lay) if night else np.array([178,172,166])*(1-.10*lay)+np.array([r.randint(-8,8)]*3)+np.array([r.randint(-10,4),0,r.randint(0,12)])
            cv2.rectangle(im,(x,y0),(x+w,H),c.tolist(),-1); 
            if not night: cv2.rectangle(im,(x-3,y0-7-lay),(x+w+3,y0+2),(246,243,240),-1)
            else: cv2.rectangle(im,(x-2,y0-5),(x+w+2,y0),(70,62,58),-1)
            ws=9+lay*3; hs=12+lay*4
            for i in range(x+8,x+w-ws,ws+8+lay*2):
                for j in range(y0+14,H,hs+12+lay*3):
                    if night:
                        if r.random()<.30: col=r.choice([(120,190,250),(150,205,245),(200,225,235),(90,150,225)]); k=r.uniform(.45,1.05); cv2.rectangle(im,(i,j),(i+ws,j+hs),[v*k for v in col],-1)
                        else: cv2.rectangle(im,(i,j),(i+ws,j+hs),(30,25,22),-1)
                    else: cv2.rectangle(im,(i,j),(i+ws,j+hs),(118,110,104) if r.random()<.85 else (170,200,225),-1)
            x+=w+r.randint(4,46)
    if night:
        gl=np.zeros_like(im)
        for _ in range(70):
            x,y=r.randint(0,W),r.randint(470,930); s=r.uniform(1.5,3.6); cv2.circle(gl,(x,y),int(s),(110,185,255) if r.random()<.75 else (230,230,220),-1)
        im+=gl+cv2.GaussianBlur(gl,(0,0),7)*5+cv2.GaussianBlur(gl,(0,0),26)*14
        im+=cv2.GaussianBlur(np.maximum(im-120,0),(0,0),14)*.6
        im=cv2.GaussianBlur(im,(0,0),2.0); im*=.62
    else:
        fog=np.clip((yy-.35)*0+.35*(1-yy),0,1)[...,None]; im=im*(1-fog)+np.array([238,234,230])*fog; im=cv2.GaussianBlur(im,(0,0),2.4)
    cv2.imwrite(O+('dis_gece' if night else 'dis_gun')+'.webp',np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,82]); return im
a=make(True);b=make(False);cv2.imwrite('ds.jpg',np.hstack([cv2.resize(np.clip(v,0,255).astype(np.uint8),(768,512)) for v in(a,b)]))
