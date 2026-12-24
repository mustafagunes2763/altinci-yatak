from lib import *
def bunk(L,x0,y0,open_side,ladder_x,lower=None,upper=None,name=''):
    """2.0 x .9 bunk along x. open_side=+1 if the room is toward +y"""
    x1,y1=x0+2.0,y0+.9; m='metal_gri'; p=.045
    for x in(x0,x1-p):
        for y in(y0,y1-p): L.box((x,y,0),(x+p,y+p,1.78),m,.006); L.box((x-.004,y-.004,0),(x+p+.004,y+p+.004,.03),'plastik_siyah',.003,lm=.4)
        for z0,z1 in((.36,.42),(.92,.96),(1.30,1.36),(1.70,1.745)): L.box((x+.006,y0+p,z0),(x+p-.006,y1-p,z1),m,.005)
        L.box((x+.012,y0+p,.44),(x+p-.012,y1-p,.90),'kayin',.003); L.box((x+.012,y0+p,1.38),(x+p-.012,y1-p,1.68),'kayin',.003)
    for z in(.34,1.28):
        for y in(y0,y1-p): L.box((x0+p,y+.006,z),(x1-p,y+p-.006,z+.09),m,.006)
        for i in range(7): xx=x0+.2+i*.27; L.box((xx,y0+p,z+.05),(xx+.06,y1-p,z+.075),'kayin2',0,lm=.35)
    yo=y1-p/2 if open_side>0 else y0+p/2
    a,b=(x0+.5,x1-.05) if ladder_x<.5 else (x0+.05,x1-.5)
    L.cyl((a,yo,1.66),(b,yo,1.66),.014,m,10); L.cyl((a,yo,1.52),(b,yo,1.52),.011,m,8)
    for x in(a,(a+b)/2,b): L.cyl((x,yo,1.34),(x,yo,1.66),.012,m,8)
    lx=x0+.09 if ladder_x<.5 else x1-.44
    yl=yo+open_side*.045
    for dx in(0,.34): L.cyl((lx+dx,yl,0.02),(lx+dx,yl,1.72),.014,m,10)
    for z in(.28,.56,.84,1.12,1.40): L.cyl((lx,yl,z),(lx+.34,yl,z),.013,m,8)
    for lv,z in((lower,.44),(upper,1.38)):
        if lv: bed(L,x0,y0,z,dar=1 if z>1 else 0,**lv)
def duz(v,f):
    v=np.asarray(v); f=np.asarray(f); a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; c0=v.mean(0); vol=np.einsum('ij,ij->i',a-c0,np.cross(b-c0,c-c0)).sum(); return f if vol>0 else f[:,::-1]
def bed(L,x0,y0,z,duvet=None,dm='cizgili',pillow='yastik1',head=0,tag='',bare='',extra=None,mt='',dar=0):
    cx,cy=x0+1.0,y0+.45
    L.box((x0+.05,y0+.04,z),(x0+1.95,y0+.86,z+.15),'silte',.03,seg=2,tag=mt)
    if duvet is None: return
    L.box((x0+.045,y0+.032,z+.02),(x0+1.955,y0+.868,z+.155),'kumas_beyaz',.03,seg=2,tag=tag)
    s=1 if head==0 else -1; zt=z+.155
    def put(nm,mat,off,rz,sc=1,smooth=True):
        d=np.load(W+f'cloth_{nm}.npz'); v=d['v'].copy(); c,sn=math.cos(rz),math.sin(rz); v=np.stack([v[:,0]*c-v[:,1]*sn,v[:,0]*sn+v[:,1]*c,v[:,2]],1)*sc+np.array(off); return v,duz(v,d['f']),mat
    v,f,m=put(duvet,dm,(cx+s*.02,cy,zt+.004),0 if s>0 else math.pi); v[:,1]=np.clip(v[:,1],y0+.004,None)
    if dar: v[:,1]=cy+(v[:,1]-cy)*.86; v[:,2]=np.maximum(v[:,2],zt-.075+(v[:,2]-zt)*.04)
    o=L.mesh(v.tolist(),f.tolist(),m,tag=tag,lm=.8,recalc=False); 
    pv=np.load(W+f'cloth_{pillow}.npz')['v']; v,f,m=put(pillow,dm if L.rng.random()<.6 else 'kumas_beyaz',(cx-s*.70,cy,zt-pv[:,2].min()-.012),L.rng.uniform(-.12,.12)); L.mesh(v.tolist(),f.tolist(),m,tag=tag,lm=.8,recalc=False)
def cloth_put(L,nm,mat,loc,rz=0,sc=1,**k):
    d=np.load(W+f'cloth_{nm}.npz'); v=d['v']*np.array(sc if hasattr(sc,'__len__') else (sc,)*3); c,s=math.cos(rz),math.sin(rz); v=np.stack([v[:,0]*c-v[:,1]*s,v[:,0]*s+v[:,1]*c,v[:,2]],1)+np.array(loc); return L.mesh(v.tolist(),duz(v,d['f']).tolist(),mat,recalc=False,**k)
def towel(L,c,w,l1,l2,mat,axis='x',r=.02,**k):
    """draped over a rail at c; axis = rail direction"""
    n=12;m=16; V=[];F=[]; rr=L.rng; ph=rr.random()*6; tot=l1+l2+math.pi*r
    for i in range(n+1):
        for j in range(m+1):
            t=j/m*tot; u=(i/n-.5)*w
            if t<l1: y,z=-r,-(l1-t)
            elif t<l1+math.pi*r: a=(t-l1)/r; y,z=-r*math.cos(a),r*math.sin(a)
            else: y,z=r,-(t-l1-math.pi*r)
            q=min(1,abs(z)*3) if z<0 else 0; y+=(.012*math.sin(u*22+ph)+.008*math.sin(u*41+ph*2))*q; uu=u*(1-.05*q*abs(z)*3)
            V.append((c[0]+uu,c[1]+y,c[2]+z) if axis=='x' else (c[0]+y,c[1]+uu,c[2]+z))
    for i in range(n):
        for j in range(m): a=i*(m+1)+j; F.append((a,a+1,a+m+2,a+m+1))
    bm=bmesh.new(); vs=[bm.verts.new(v) for v in V]; [bm.faces.new([vs[i] for i in f]) for f in F]; bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=.006); return L.add(bm,mat,smooth=True,**k)
def locker(L,x0,y0,face,w=.6,d=.55,h=2.0,name=None,tag='',op=None):
    """face=+1: front toward +y"""
    x1=x0+w; yb,yf=(y0,y0+d) if face>0 else (y0+d,y0); t=.018
    L.box((x0,y0,.06),(x1,y0+d,h),'kayin',.002); L.box((x0+.02,min(yb,yf)+.04,0),(x1-.02,max(yb,yf)-.04,.06),'plastik_siyah',0,lm=.4)
    f=yf+face*t; L.box((x0+.004,yf,.075),(x1-.004,f,h-.004),'kayin2',.003)
    L.box((x1-.09,f,1.0),(x1-.075,f+face*.028,1.16),'krom',.004); L.cyl((x1-.082,f,.93),(x1-.082,f+face*.012,.93),.012,'krom',10); 
    for i in range(4): L.box((x0+.2,f-.001,1.80+i*.025),(x1-.2,f+face*.001,1.807+i*.025),'plastik_siyah',0,lm=.3)
    if name: L.decal(name,(x0+w*.42,f+face*.002,1.58),(-face,0,0),(0,0,1),w=.2,tag=tag)
def door(L,axis,c,u0,u1,h,inward,mat='kapi',frame='metal_gri',dyn=None,th=.16,num=None,knob_hi=True,leaf=True,glass=False,tag=''):
    """door in wall plane axis=c, opening u0..u1; wall thickness th extends from c away by -inward"""
    P=(lambda a,u,z:(a,u,z)) if axis=='x' else (lambda a,u,z:(u,a,z)); o=c-inward*th
    for a,b in((u0-.05,u0+.03),(u1-.03,u1+.05)): L.box(P(c+inward*.012,a,0),P(o-inward*.012,b,h+.05),frame,.004,tag=tag)
    L.box(P(c+inward*.012,u0-.05,h-.03),P(o-inward*.012,u1+.05,h+.05),frame,.004,tag=tag)
    if not leaf: return
    k=dict(dyn=dyn) if dyn else dict(tag=tag); a0,a1=c-inward*.03,c-inward*.072
    if glass:
        for q in((u0+.03,u0+.13,0.01,h-.03),(u1-.13,u1-.03,.01,h-.03),(u0+.13,u1-.13,.01,.25),(u0+.13,u1-.13,h-.15,h-.03),(u0+.13,u1-.13,1.0,1.08)): L.box(P(a0,q[0],q[2]),P(a1,q[1],q[3]),mat,.004,**k)
    else: L.box(P(a0,u0+.032,.008),P(a1,u1-.032,h-.033),mat,.003,**k)
    for sd,aa in((1,a0),(-1,a1)):
        q=aa+inward*sd*.004; uk=u1-.10
        L.box(P(aa,uk-.02,.93),P(aa+inward*sd*.006,uk+.02,1.15),'krom',.002,**k); L.cyl(P(aa,uk,1.05),P(aa+inward*sd*.05,uk,1.05),.009,'krom',8,**k); L.box(P(aa+inward*sd*.04,uk-.12,1.04),P(aa+inward*sd*.056,uk+.01,1.06),'krom',.004,**k)
def panel_light(L,x,y,z,sx,sy,mat='isik',tag=''):
    L.box((x-sx/2-.02,y-sy/2-.02,z-.03),(x+sx/2+.02,y+sy/2+.02,z+.002),'plastik_beyaz',.004,lm=.5,tag=tag); L.quad([(x-sx/2,y+sy/2,z-.0315),(x+sx/2,y+sy/2,z-.0315),(x+sx/2,y-sy/2,z-.0315),(x-sx/2,y-sy/2,z-.0315)],mat,lm=.2,tag=tag)
def tubelight(L,x,y,z,l=1.24,axis='x',mat='isik',tag=''):
    q=(l/2,.075) if axis=='x' else (.075,l/2); L.box((x-q[0],y-q[1],z-.05),(x+q[0],y+q[1],z),'plastik_beyaz',.008,lm=.5,tag=tag)
    for s in(-.035,.035):
        a,b=((x-l/2+.03,y+s,z-.068),(x+l/2-.03,y+s,z-.068)) if axis=='x' else ((x+s,y-l/2+.03,z-.068),(x+s,y+l/2-.03,z-.068)); L.cyl(a,b,.0135,mat,8,lm=.15,tag=tag)
def radiator(L,axis,c,u0,u1,z0,h,inward):
    P=(lambda a,u,z:(a,u,z)) if axis=='x' else (lambda a,u,z:(u,a,z)); a0=c+inward*.05; a1=c+inward*.13; L.box(P(a0,u0,z0),P(a1,u1,z0+h),'pvc',.006); n=int((u1-u0)/.05)
    for i in range(n): u=u0+.02+i*(u1-u0-.02)/n; L.box(P(a1-inward*.001,u,z0+.03),P(a1+inward*.010,u+.022,z0+h-.03),'pvc',.004,lm=.8)
    L.cyl(P(a0+inward*.04,u1+.05,z0+.05),P(a0+inward*.04,u1+.05,0),.011,'pvc',8); L.cyl(P(a0+inward*.04,u1,z0+.05),P(a0+inward*.04,u1+.08,z0+.05),.016,'pvc',8); L.cyl(P(a0+inward*.04,u1+.05,z0+.02),P(a0+inward*.04,u1+.05,z0+.09),.022,'plastik_beyaz',10)
def window(L,axis,c,u0,u1,z0,z1,inward,sash=2,depth=.24,mat='pvc',handle=True,tag=''):
    P=(lambda a,u,z:(a,u,z)) if axis=='x' else (lambda a,u,z:(u,a,z)); o=c-inward*depth
    # reveal
    for a,b in(((u0,z0),(u1,z0)),((u1,z0),(u1,z1)),((u1,z1),(u0,z1)),((u0,z1),(u0,z0))):
        q=[P(c,a[0],a[1]),P(c,b[0],b[1]),P(o,b[0],b[1]),P(o,a[0],a[1])]; L.quad(q if (axis=='x')==(inward>0) else q[::-1],'duvar_beyaz',tag=tag)
    L.box(P(c+inward*.03,u0-.03,z0-.03),P(o+inward*.07,u1+.03,z0+.004),'duvar_beyaz',.004,tag=tag)
    f=o+inward*.06; w=(u1-u0)/sash
    for i in range(sash):
        a,b=u0+i*w,u0+(i+1)*w
        for q in((a,a+.065,z0,z1),(b-.065,b,z0,z1),(a+.065,b-.065,z0,z0+.075),(a+.065,b-.065,z1-.065,z1)): L.box(P(f,q[0],q[2]),P(f-inward*.06,q[1],q[3]),mat,.008,tag=tag)
        if handle and i>0: L.box(P(f,a+.02,(z0+z1)/2-.02),P(f+inward*.02,a+.045,(z0+z1)/2+.05),mat,.004,tag=tag); L.box(P(f+inward*.02,a+.024,(z0+z1)/2-.10),P(f+inward*.034,a+.041,(z0+z1)/2+.02),mat,.004,tag=tag)
    q=[P(f-inward*.03,u0,z0),P(f-inward*.03,u1,z0),P(f-inward*.03,u1,z1),P(f-inward*.03,u0,z1)]; L.quad(q if (axis=='x')==(inward>0) else q[::-1],'cam',dyn='cam')
def chair_school(L,x,y,rz,col=None,**k): return L.model('SchoolChair_01',(x,y,0),rz,1.0,tris=2200,texs=512,mat=col,**k)
def slippers(L,x,y,rz,mat):
    for s in(-.06,.06):
        c,sn=math.cos(rz),math.sin(rz); px,py=x-s*sn,y+s*c; pts=[]
        prof=[(-.13,.030),(-.10,.040),(0,.036),(.08,.042),(.13,.036)]
        V=[];F=[]
        for i in range(14):
            a=2*math.pi*i/14; lx=.135*math.cos(a); ly=(.048+.008*math.cos(a))*math.sin(a)
            for z in(0,.026): V.append((px+lx*c-ly*sn,py+lx*sn+ly*c,z))
        for i in range(14): j=(i+1)%14; F.append((2*i,2*j,2*j+1,2*i+1))
        F.append([2*i+1 for i in range(14)]); L.mesh(V,F,mat,smooth=False,lm=.8)
        V=[];F=[]
        for i in range(9):
            a=math.pi*i/8; ly=.056*math.cos(a); z=.02+.062*math.sin(a)
            for lx in(.0,.085): zz=z*(1 if lx==0 else .82); V.append((px+lx*c-ly*sn,py+lx*sn+ly*c,zz))
        for i in range(8): F.append((2*i,2*i+2,2*i+3,2*i+1))
        bm=bmesh.new(); vs=[bm.verts.new(v) for v in V]; [bm.faces.new([vs[i] for i in f]) for f in F]; bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=.007); L.add(bm,mat,smooth=True,lm=.8)
def books(L,x,y,z,n,axis='x',seed=0,h=.23,face=1):
    r=random.Random(seed); cols=['plastik_mavi','kirmizi','yesil','sari','plastik_gri','kumas_beyaz','turuncu','metal_koyu','plastik_beyaz']; u=0
    for i in range(n):
        t=r.uniform(.014,.04); hh=h*r.uniform(.78,1.05); d=r.uniform(.14,.18); c=r.choice(cols)
        a=(x+u,y,z) if axis=='x' else (x,y+u,z); b=(x+u+t,y+d*face,z+hh) if axis=='x' else (x+d*face,y+u+t,z+hh); L.box(a,b,c,.002,lm=.7); u+=t+.0015
    return u
def bookstack(L,x,y,z,n,seed=0):
    r=random.Random(seed); cols=['plastik_mavi','kirmizi','yesil','sari','kumas_beyaz','turuncu','metal_koyu']
    for i in range(n): t=r.uniform(.015,.035); L.box((x-.09,y-.125,z),(x+.09,y+.125,z+t),r.choice(cols),.002,rz=r.uniform(-.3,.3),lm=.7); z+=t+.0005
    return z
def teaglass(L,x,y,z,full=.7,**k):
    p=[(0,.004),(.021,.004),(.0235,.018),(.019,.045),(.024,.075),(.0265,.082)]; L.lathe((x,y,z+.008),[(.045,.002),(.046,.006),(.03,.004),(0,.004)],'plastik_beyaz',18,lm=.5,**k); L.lathe((x,y,z+.008),[(0,.006),(.0195,.006),(.022,.018),(.0178,.045),(.0205,.058),(0,.058)],'cay',16,lm=.5,**k)
def laptop(L,x,y,z,rz,tag='',scr='laptop'):
    c,s=math.cos(rz),math.sin(rz); R=lambda u,v,w:(x+u*c-v*s,y+u*s+v*c,z+w)
    def bx(a,b,mat,**k):
        V=[R(u,v,w) for u in(a[0],b[0]) for v in(a[1],b[1]) for w in(a[2],b[2])]; F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; L.mesh(V,F,mat,smooth=False,tag=tag,**k)
    bx((-.17,-.12,0),(.17,.12,.016),'metal_koyu'); r=SG['klavye']; P=[R(-.14,-.02,.0168),R(.14,-.02,.0168),R(.14,.10,.0168),R(-.14,.10,.0168)]; L.quad(P,'isaret',[(r[0],r[1]),(r[2],r[1]),(r[2],r[3]),(r[0],r[3])],tag=tag)
    t=.28; a=[R(-.17,.12,.016),R(.17,.12,.016),R(.17,.12+.23*math.sin(t),.016+.23*math.cos(t)),R(-.17,.12+.23*math.sin(t),.016+.23*math.cos(t))]; bk=[tuple(np.array(p)+np.array([-.006*-s,.006*c,0])) for p in a]
    L.mesh(a+bk,[(0,1,2,3),(5,4,7,6),(0,4,5,1),(3,2,6,7),(0,3,7,4),(1,5,6,2)],'metal_koyu',smooth=False,tag=tag); r=SG[scr]; f=lambda p:tuple(np.array(p)+np.array([.002*s*1,-.002*c,.0]));
    A=np.array(a[0]);B=np.array(a[1]);C=np.array(a[2]);D=np.array(a[3]); ins=lambda u,v:tuple((A*(1-u)+B*u)*(1-v)+(D*(1-u)+C*u)*v+np.array([.002*s,-.002*c,.0005])); L.quad([ins(.03,.06),ins(.97,.06),ins(.97,.96),ins(.03,.96)],'isaret_em',[(r[0],r[1]),(r[2],r[1]),(r[2],r[3]),(r[0],r[3])],tag=tag)
def kettle(L,x,y,z,rz=0,**k):
    L.lathe((x,y,z),[(0,0),(.075,0),(.078,.012),(.076,.02),(0,.02)],'plastik_siyah',20,**k); L.lathe((x,y,z+.02),[(0,0),(.072,0),(.075,.01),(.066,.09),(.058,.165),(.05,.18),(.02,.19),(0,.192)],'plastik_beyaz',24,**k); L.lathe((x,y,z+.208),[(0,.0),(.012,.0),(.013,.012),(0,.016)],'plastik_siyah',10,**k)
    c,s=math.cos(rz),math.sin(rz); P=[(.056,.17),(.11,.175),(.118,.13),(.108,.07),(.072,.05)]; L.tube([(x+r*c,y+r*s,z+.02+h) for r,h in P],.010,'plastik_siyah',8,**k); L.cyl((x-.05*c,y-.05*s,z+.17),(x-.086*c,y-.086*s,z+.195),.016,'plastik_beyaz',10,r2=.008,**k)
def suitcase(L,x,y,z,rz,mat='plastik_mavi',flat=False,**k):
    w,d,h=(.42,.24,.62)
    if flat: a,b=(-h/2,-w/2,0),(h/2,w/2,d)
    else: a,b=(-w/2,-d/2,.03),(w/2,d/2,.03+h)
    L.box((x+a[0],y+a[1],z+a[2]),(x+b[0],y+b[1],z+b[2]),mat,.035,seg=3,rz=rz,**k)
    for i in range(5):
        if flat: L.box((x-h/2+.06+i*.12,y-w/2+.03,z+d-.004),(x-h/2+.09+i*.12,y+w/2-.03,z+d+.005),mat,.004,rz=0,**k) if rz==0 else None

def cup(L,x,y,z,mat='metal_koyu',**k):
    L.lathe((x,y,z),[(0,0),(.036,0),(.038,.095),(.034,.095),(.032,.006),(0,.006)],mat,16,lm=.6,**k)
    for i,c in enumerate(['plastik_mavi','kirmizi','sari','plastik_siyah']):
        a=i*1.7+.3; L.cyl((x+.012*math.cos(a),y+.012*math.sin(a),z+.01),(x+.033*math.cos(a),y+.033*math.sin(a),z+.155+.01*(i%3)),.0038,c,6,lm=.4,**k)
