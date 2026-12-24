import sys; sys.path.insert(0,'/home/claude/work')
from parts import *
L=Level('giris',2048); X,Y,H=14.0,10.0,3.3
L.box3=[[0,0,0],[X,Y,H]]; L.extra=dict(floor='tile',H=H,prob=[7,5,1.6])
L.variants={'acik':dict(em={'isik':8,'isik_b':8},dis='gece',ort=.7),'gece':dict(em={'isik':8},dis='gece',ort=.3,poz=1.15),'karanlik':dict(em={'isik_acil':3},dis='gece',ort=.03,poz=1.9)}
L.floor(0,X,0,Y,0,'granit'); L.quad([(0,0,H),(0,Y,H),(X,Y,H),(X,0,H)],'tavan_panel')
DH=2.1; dado=(1.2,'duvar_boya')
EY0,EY1=3.05,3.95; SY0,SY1=6.3,7.3; YK0,YK1=11.0,12.5; M0,M1=8.6,9.55; I0,I1=11.6,12.55
L.wall('y',0,0,X,0,H,1,'duvar',[(YK0,YK1,0,DH)],dado=dado); L.wall('y',Y,0,X,0,H,-1,'duvar',[(M0,M1,0,DH),(I0,I1,0,DH)],dado=dado)
L.wall('x',X,0,Y,0,H,-1,'duvar',[(EY0,EY1,0,2.08),(SY0,SY1,0,DH)],dado=dado)
# glazed front
G0,G1=1.0,9.0; L.wall('x',0,0,Y,0,H,1,'duvar',[(G0,G1,0,2.75)],dado=dado)
ms=[1.0,2.45,3.9,5.0,6.1,7.55,9.0]
for y in ms: L.box((-.12,y-.035,0),(0,y+.035,2.75),'metal_koyu',.004)
for z in(0,2.2,2.68): L.box((-.12,G0,z),(0,G1,z+.07),'metal_koyu',.004)
L.box((-.10,G0,.9),(-.02,3.9,.95),'metal_koyu',.003); L.box((-.10,6.1,.9),(-.02,G1,.95),'metal_koyu',.003)
L.quad([(-.06,G0,0),(-.06,G1,0),(-.06,G1,2.7),(-.06,G0,2.7)],'cam',dyn='cam')
for y,s in((4.93,1),(5.07,-1)): L.cyl((.05,y,.85),(.05,y,1.35),.014,'krom',10); L.cyl((0,y,.9),(.05,y,.9),.008,'krom',6); L.cyl((0,y,1.3),(.05,y,1.3),.008,'krom',6)
L.box((.25,3.7,0),(1.75,6.3,.012),'lastik',.004); L.decal('n_saat',(.004,4.45,1.55),(0,1,0),(0,0,1),w=.2) if 0 else None
# pillars
for x,y in((7.2,2.6),(7.2,7.3)): L.box((x-.24,y-.24,0),(x+.24,y+.24,H),'granit',.012); L.collide(x-.27,y-.27,x+.27,y+.27)
def strip(a,b,z,h,t,m): L.box((min(a[0],b[0]),min(a[1],b[1]),z),(max(a[0],b[0]),max(a[1],b[1]),z+h),m,.003,lm=.6)
def along(axis,c,u0,u1,holes,sgn):
    u=u0
    for h in sorted(holes)+[(u1+.05,)]:
        e=min(h[0]-.05,u1)
        if e-u>.05:
            for z,hh,t,m in((0,.1,.012,'granit'),(1.17,.09,.022,'kayin2')): strip((u,c) if axis=='y' else (c,u),(e,c+sgn*t) if axis=='y' else (c+sgn*t,e),z,hh,t,m)
        u=(h[1]+.05) if len(h)>1 else u1
along('y',0,0,X,[(YK0,YK1)],1); along('y',Y,0,X,[(M0,M1),(I0,I1)],-1); along('x',X,0,Y,[(EY0-.12,EY1+.42),(SY0,SY1)],-1)
# turnstiles x=4.4
TX=4.4
def unit(y):
    L.box((TX-.55,y-.11,0),(TX+.55,y+.11,.96),'celik',.012); L.box((TX-.57,y-.13,.96),(TX+.57,y+.13,1.0),'metal_koyu',.008); L.collide(TX-.58,y-.14,TX+.58,y+.14)
ys=[2.55,3.55,4.55,5.55]
for y in ys: unit(y)
for i,y in enumerate(ys[:-1]):
    hub=(TX,y+.11,.84); L.cyl((TX,y+.10,.84),(TX,y+.20,.84),.05,'krom',14)
    for k in range(3):
        a=math.radians(90 if k==0 else (210 if k==1 else 330)); d=Vector((math.cos(a)*.0,0,0)); 
        if k==0: L.cyl((TX,y+.17,.84),(TX,y+.72,.84),.017,'krom',10)
        else: L.cyl((TX,y+.17,.84),(TX+(.34 if k==1 else -.34),y+.42,.50),.017,'krom',10)
    # terminal
    L.cyl((TX-.42,y,1.0),(TX-.42,y,1.22),.018,'metal_koyu',10); L.box((TX-.50,y-.06,1.22),(TX-.47,y+.06,1.42),'plastik_siyah',.006); L.decal('terminal',(TX-.5015,y,1.32),(0,-1,0),(0,0,1),w=.105,mat='isaret_em')
    L.box((TX+.30,y-.06,1.0),(TX+.42,y+.06,1.012),'isik_acil' if 0 else 'yesil',.002,lm=.5)
def glass(a,b,z0,z1):
    L.quad([(a[0],a[1],z0),(b[0],b[1],z0),(b[0],b[1],z1),(a[0],a[1],z1)],'cam',dyn='cam')
for y0,y1 in((0,2.40),(5.70,6.95)):
    glass((TX,y0,0),(TX,y1,0),.08,1.25); L.box((TX-.02,y0,1.25),(TX+.02,y1,1.29),'krom',.004); L.box((TX-.02,y0,.04),(TX+.02,y1,.08),'krom',.004); L.collide(TX-.06,y0,TX+.06,y1)
    for y in(y0+.03,(y0+y1)/2,y1-.03): L.cyl((TX,y,0),(TX,y,1.27),.02,'krom',10)
# reception desk: L-shape, y>7
dx0,dx1,dy0=3.0,6.6,7.0
L.box((dx0,dy0,.08),(dx1,dy0+.10,1.06),'kayin',.004); L.box((dx0-.06,dy0-.12,1.06),(dx1+.06,dy0+.34,1.10),'ceviz',.008); L.box((dx0,dy0+.02,0),(dx1,dy0+.08,.08),'plastik_siyah',0,lm=.4)
for i in range(1,5): L.box((dx0+i*.72-.004,dy0-.002,.12),(dx0+i*.72+.004,dy0+.001,1.02),'metal_koyu',0,lm=.4)
L.box((dx1-.10,dy0+.10,.08),(dx1,Y-1.2,1.06),'kayin',.004); L.box((dx1-.30,dy0+.34,1.06),(dx1+.06,Y-1.15,1.10),'ceviz',.008)
L.box((dx0+.05,dy0+.12,.72),(dx1-.12,dy0+.72,.75),'kayin2',.003); L.collide(dx0-.1,dy0-.15,dx1+.08,dy0+.75); L.collide(dx1-.35,dy0,dx1+.08,Y-1.15)
L.decal('danisma',((dx0+dx1)/2,dy0-.004,.62),(1,0,0),(0,0,1),w=1.1)
# monitors, phone, registry, lamp
def monitor(x,y,z,yaw,scr,w=.52,h=.32):
    c,s=math.cos(yaw),math.sin(yaw); nx,ny=-s,c # face normal direction = (nx,ny)
    U=Vector((c,s,0)); N=Vector((s,-c,0)); C=Vector((x,y,z+.12+h/2))
    P=[C-U*w/2-Vector((0,0,h/2)),C+U*w/2-Vector((0,0,h/2)),C+U*w/2+Vector((0,0,h/2)),C-U*w/2+Vector((0,0,h/2))]; Q=[p-N*.03 for p in P]; P=[p+N*.004 for p in P]
    L.mesh([tuple(p) for p in P+Q],[(0,1,2,3),(5,4,7,6),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'plastik_siyah',smooth=False); L.decal(scr,tuple(C+N*.006),tuple(U),(0,0,1),w=w*.95,h=h*.92,mat='isaret_em')
    L.cyl((x,y,z),(x,y,z+.14),.02,'plastik_siyah',8); L.box((x-.11,y-.08,z),(x+.11,y+.08,z+.012),'plastik_siyah',.004)
monitor(4.1,dy0+.34,.75,math.pi,'ekran'); monitor(4.75,dy0+.34,.75,math.pi-.18,'laptop'); L.decal('klavye',(4.55,dy0+.60,.758),(-1,0,0),(0,-1,0),w=.4); L.box((4.34,dy0+.52,.75),(4.76,dy0+.68,.757),'plastik_siyah',.002)
L.box((5.35,dy0+.4,.75),(5.55,dy0+.62,.79),'plastik_siyah',.008); L.box((5.37,dy0+.41,.79),(5.42,dy0+.61,.825),'plastik_siyah',.008)
L.model('clipboard',(3.6,dy0+.12,1.103),.2,1,tris=700,texs=256); L.decal('kagit',(3.6,dy0+.11,1.109),(1,.2,0),(-.2,1,0),w=.19); cup(L,3.95,dy0+.12,1.10)
teaglass(L,5.1,dy0+.5,.75); L.model('plastic_thermos',(3.35,dy0+.45,.75),1,1,tris=800,texs=256)
L.box((5.72,dy0-.02,1.102),(6.06,dy0+.22,1.128),'yesil',.003,dyn='kdefter'); L.decal('kagit',(5.89,dy0+.10,1.1295),(1,0,0),(0,1,0),w=.15,dyn='kdefter')
# guard chair
gx,gy=4.3,8.35; L.box((gx-.24,gy-.22,.44),(gx+.24,gy+.24,.52),'deri',.03,seg=2); L.box((gx-.23,gy+.22,.55),(gx+.23,gy+.29,1.12),'deri',.03,seg=2); L.cyl((gx,gy,.1),(gx,gy,.44),.028,'metal_koyu',10)
for k in range(5): a=k*1.2566; L.cyl((gx,gy,.10),(gx+.28*math.cos(a),gy+.28*math.sin(a),.06),.016,'metal_koyu',8); L.ball((gx+.28*math.cos(a),gy+.28*math.sin(a),.03),.028,'plastik_siyah')
# back wall: name sign, key cabinet, clock, flag pole, heater
L.decal('yurtadi2',(4.6,Y-.012,2.55),(1,0,0),(0,0,1),w=3.6); L.box((3.4,Y-.10,1.25),(4.3,Y,1.95),'kayin2',.004); L.box((3.44,Y-.105,1.29),(4.26,Y-.098,1.91),'metal_koyu',0,lm=.5)
for i in range(8):
    for j in range(4): L.box((3.51+i*.095,Y-.118,1.42+j*.14),(3.525+i*.095,Y-.106,1.48+j*.14),'krom' if (i*j)%3 else 'sari',0,lm=.3)
L.model('wall_clock',(5.35,Y-.03,2.0),0,1.15,tris=1600,texs=512,skip=['hand'],rx=0) if 0 else None
def clock(x,y,z,face):
    L.cyl((x,y,z),(x,y+face*.035,z),.17,'plastik_siyah',28); yy=y+face*.036; L.cyl((x,y+face*.03,z),(x,yy,z),.155,'plastik_beyaz',28,lm=1)
    for k in range(12): a=k*math.pi/6; r0=.125 if k%3 else .112; c,s=math.sin(a),math.cos(a); L.mesh([(x+c*r0-s*.004,yy+face*.001,z+s*r0+c*.004),(x+c*r0+s*.004,yy+face*.001,z+s*r0-c*.004),(x+c*.143+s*.004,yy+face*.001,z+s*.143-c*.004),(x+c*.143-s*.004,yy+face*.001,z+s*.143+c*.004)],[(0,1,2,3)],'plastik_siyah',smooth=False,recalc=False,lm=.6)
clock(5.6,Y,2.0,-1)
L.cyl((2.75,9.3,0),(2.75,9.3,2.3),.014,'krom',10); L.ball((2.75,9.3,2.32),.03,'sari'); L.cyl((2.75,9.3,0),(2.75,9.3,.05),.13,'krom',20)
r_=SG['bayrak']
def fv(i,j): return (2.75+.02+.34*(i/8)*(1-.35*j/9)+.02*math.sin(j*1.3),9.3+.05*math.sin(i*1.6+j*.4),2.24-j*.115-.05*(i/8))
for i in range(8):
    for j in range(9):
        u=lambda I,J:(r_[0]+(r_[2]-r_[0])*(J/9),r_[1]+(r_[3]-r_[1])*(I/8)); q=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)]
        for rev in(0,1): p=[(fv(*x)[0],fv(*x)[1]+(.002 if rev else -.002),fv(*x)[2]) for x in q]; w=[u(*x) for x in q]; L.quad(p[::-1] if rev else p,'isaret',w[::-1] if rev else w,lm=.8)
L.decal('bayrak',(1.6,Y-.006,2.2),(1,0,0),(0,0,1),w=1.0)
# waiting seats
def seats(x,y,n,f):
    for i in range(n):
        sx=x+i*.56; L.box((sx,y,.42),(sx+.52,y+.46,.445),'metal_koyu',.01); L.box((sx,y+(.44 if f>0 else -.01),.50),(sx+.52,y+(.47 if f>0 else .02),.86),'metal_koyu',.01)
    L.box((x,y+.2,.36),(x+n*.56-.04,y+.26,.42),'metal_gri',.004)
    for sx in(x+.2,x+n*.56-.28): L.box((sx,y+.05,0),(sx+.05,y+.41,.03),'metal_gri',.004); L.box((sx,y+.2,.03),(sx+.05,y+.26,.36),'metal_gri',.004)
    L.collide(x,y-.02,x+n*.56,y+.5)
seats(8.3,3.4,4,1); seats(8.3,5.6,4,-1)
L.box((8.9,4.5,.36),(10.0,5.05,.40),'kayin',.006); L.collide(8.9,4.5,10.0,5.05)
for x in(8.95,9.92): L.box((x,4.55,0),(x+.03,5.0,.36),'metal_koyu',.003)
L.decal('kagit',(9.3,4.78,.402),(1,.3,0),(-.3,1,0),w=.2); teaglass(L,9.7,4.7,.40)
# plant
def pot(x,y): L.lathe((x,y,0),[(0,0),(.17,0),(.22,.36),(.235,.40),(.21,.40),(.195,.33),(0,.33)],'plastik_beyaz',22); L.collide(x-.25,y-.25,x+.25,y+.25)
pot(13.4,9.4); L.model('pachira_aquatica_01',(0,0,0),0,1,tris=100,parts=['zzz']) if 0 else None
L.rng=random.Random(9)
def plant(x,y,z,h):
    L.cyl((x,y,z),(x+.03,y,z+h*.6),.018,'agac',8,r2=.012)
    for i in range(34):
        a=L.rng.uniform(0,6.28); t=L.rng.uniform(.35,1); b=Vector((x+.03*t,y,z+h*.6*t)); l=L.rng.uniform(.25,.5); d=Vector((math.cos(a),math.sin(a),L.rng.uniform(.2,1.1))).normalized(); mid=b+d*l*.6; tip=b+d*l+Vector((0,0,-.10)); sd=d.cross(Vector((0,0,1))).normalized()*.045
        L.mesh([b,mid-sd,tip,mid+sd],[(0,1,2,3)],'yaprak',smooth=False,recalc=False,lm=.5); L.mesh([b,mid+sd,tip,mid-sd],[(0,1,2,3)],'yaprak',smooth=False,recalc=False,lm=.5)
plant(13.4,9.4,.3,1.25); pot(.45,9.5); plant(.45,9.5,.3,1.0)
# notice board on south wall
L.box((5.2,0,.95),(8.2,.025,2.1),'kayin2',.003); L.box((5.24,.02,.99),(8.16,.031,2.06),'batt_mavi',0)
nb=['n_saat','n_kettle','n_su','n_etut','n_ders','n_kayip','tahliye','n_mac','kagit','zimmet','ders','kagit','dag']
for i,n in enumerate(nb):
    r=L.rng.uniform(-.05,.05); x=7.95-(i%7)*.40; z=1.74 if i<7 else 1.24; w={'tahliye':.33,'ders':.3,'dag':.32}.get(n,.23); L.decal(n,(x,.033+.0005*i,z),(-math.cos(r),0,math.sin(r)),(math.sin(r),0,math.cos(r)),w=w)
# vending + sebil
L.box((9.0,0,.05),(9.85,.78,1.86),'metal_koyu',.012); L.decal('otomat',(9.40,.783,1.12),(-1,0,0),(0,0,1),w=.70,h=1.15,mat='isaret_em'); L.box((9.1,.78,.18),(9.75,.79,.42),'plastik_siyah',.004); L.collide(8.95,0,9.9,.85); L.area('acik gece',(9.42,.82,1.1),(.6,.9),6,(.85,.93,1),d=(0,1,0))
L.box((10.25,.03,0),(10.57,.35,.98),'plastik_beyaz',.02,seg=2); L.lathe((10.41,.19,.98),[(.05,0),(.06,.03),(.135,.07),(.14,.10),(.135,.2),(.14,.3),(.13,.36),(0,.38)],'cam_su',20); L.box((10.31,.345,.62),(10.51,.356,.86),'plastik_gri',.003); L.collide(10.2,0,10.62,.42)
# doors
def dbl(axis,c,a,b,inward,sign):
    m=(a+b)/2
    door(L,axis,c,a,m,DH,inward,mat='metal_acik',glass=False); door(L,axis,c,m,b,DH,inward,mat='metal_acik')
dbl('y',0,YK0,YK1,1,0); L.decal('yemekhane',((YK0+YK1)/2,.006,DH+.28),(-1,0,0),(0,0,1),w=.95)
door(L,'y',Y,M0,M1,DH,-1,mat='ceviz'); L.decal('mudur',((M0+M1)/2,Y-.006,DH+.24),(1,0,0),(0,0,1),w=.62); door(L,'y',Y,I0,I1,DH,-1,mat='ceviz'); L.decal('idare',((I0+I1)/2,Y-.006,DH+.22),(1,0,0),(0,0,1),w=.4)
door(L,'x',X,SY0,SY1,DH,-1,mat='metal_gri',glass=True); L.quad([(X+.9,SY0-.3,0),(X+.9,SY1+.3,0),(X+.9,SY1+.3,DH+.2),(X+.9,SY0-.3,DH+.2)][::-1],'duvar_beyaz',lm=.4)
L.decal('merdiven',(X-.006,(SY0+SY1)/2,DH+.2),(0,-1,0),(0,0,1),w=.42); L.box((X-.026,(SY0+SY1)/2-.19,DH+.36),(X,(SY0+SY1)/2+.19,DH+.52),'plastik_beyaz',.002,lm=.4); L.decal('cikis',(X-.03,(SY0+SY1)/2,DH+.44),(0,-1,0),(0,0,1),w=.36,mat='isaret_em')
L.box((.0,4.81,2.86),(.026,5.19,3.02),'plastik_beyaz',.002,lm=.4); L.decal('cikis',(.03,5.0,2.94),(0,1,0),(0,0,1),w=.36,mat='isaret_em')
# elevator
EH=2.08; mid=(EY0+EY1)/2
for a,b in(((X-.03,EY0-.10,0),(X,EY0,EH+.1)),((X-.03,EY1,0),(X,EY1+.10,EH+.1)),((X-.03,EY0,EH),(X,EY1,EH+.1))): L.box(a,b,'celik',.004)
for a,b in(((X,EY0-.02,0),(X+.16,EY0,EH)),((X,EY1,0),(X+.16,EY1+.02,EH)),((X,EY0,EH),(X+.16,EY1,EH+.02))): L.box(a,b,'celik',0)
for nm,a,b,s in(('as_sol',EY0,mid,1),('as_sag',mid,EY1,-1)):
    v=(a+b)/2+s*.08; v0,v1=v-.05,v+.05
    for q in((a,v0,.006,EH),(v1,b,.006,EH),(v0,v1,.006,1.2),(v0,v1,1.75,EH)): L.box((X+.035,q[0],q[2]),(X+.07,q[1],q[3]),'celik',.002,dyn=nm)
    L.quad([(X+.052,v0,1.2),(X+.052,v1,1.2),(X+.052,v1,1.75),(X+.052,v0,1.75)][::-1],'cam_koyu',dyn=nm); L.pivots[nm]=(X+.05,(a+b)/2,0)
L.block((X+.05,EY0,0),(X+.09,EY1,EH),mat='celik'); L.floor(X,X+1.7,EY0-.2,EY1+.2,-.002,'lastik',lm=.4); L.quad([(X+1.6,EY0-.2,0),(X+1.6,EY1+.2,0),(X+1.6,EY1+.2,2.2),(X+1.6,EY0-.2,2.2)][::-1],'celik',lm=.4)
L.decal('cagri',(X-.004,EY1+.26,1.18),(0,-1,0),(0,0,1),w=.12); L.decal('asansor',(X-.006,mid,EH+.26),(0,-1,0),(0,0,1),w=.42)
L.decal('kullanimdisi',(X+.03,mid,1.42),(0,-1,0),(0,0,1),w=.42,dyn='uyari')
L.model('security_camera_02',(X-.3,.3,H-.25),2.3,.55,tris=1400,texs=256); L.model('security_camera_02',(6.9,Y-.25,H-.25),-1.9,.55,tris=1400,texs=256)
# umbrella/snow shovel: broom, wet mat
L.model('plastic_broom',(.3,1.0,0),1.8,1,tris=2000,texs=256)
# lights
for i,(x,y) in enumerate([(x,y) for x in(1.8,5.4,9.0,12.4) for y in(2.0,5.0,8.0)]):
    ga=i in(1,5,7,10); panel_light(L,x,y,H+.028,.58,.58,mat='isik' if ga else 'isik_b'); L.area('acik',(x,y,H-.02),(.56,.56),21,(1,.965,.90)); 
    if ga: L.area('gece',(x,y,H-.02),(.56,.56),20,(1,.95,.86))
L.rt('acik','spot',(4.6,7.2,H-.05),(1,.965,.9),13,to=(4.5,7.9,0),ang=80,shadow=1); L.rt('acik','spot',(1.8,5,H-.05),(1,.965,.9),8,to=(1.8,5,0),ang=82); L.rt('acik','spot',(9,5,H-.05),(1,.965,.9),9,to=(9,5,0),ang=82); L.rt('acik','spot',(12.4,4,H-.05),(1,.965,.9),9,to=(12.4,4,0),ang=82)
L.rt('gece','spot',(5.4,8.0,H-.05),(1,.95,.86),12,to=(4.5,8.0,0),ang=80,shadow=1); L.rt('gece','spot',(1.8,5,H-.05),(1,.95,.86),8,to=(1.8,5,0),ang=82); L.rt('gece','spot',(9,5,H-.05),(1,.95,.86),9,to=(9,5,0),ang=82)
L.area('acik gece',(-.2,5,1.4),(7.5,2.4),3.0,(.5,.62,1),d=(1,0,-.1)); L.area('karanlik',(-.2,5,1.4),(7.5,2.4),6.5,(.42,.55,1),d=(1,0,-.15)); L.rt('karanlik','dir',(-3,5,3),(.45,.6,1),.4,to=(6,5,0),shadow=1)
for x,y,dy in((7.2,7.02,-1),(7.2,2.88,1)): L.box((x-.14,min(y,y+dy*.04),2.4),(x+.14,max(y,y+dy*.04),2.5),'plastik_beyaz',.006,lm=.4); yy=y+dy*.041; q=[(x-.12,yy,2.42),(x+.12,yy,2.42),(x+.12,yy,2.48),(x-.12,yy,2.48)]; L.quad(q if dy<0 else q[::-1],'isik_acil',lm=.2); L.area('karanlik',(x,yy+dy*.02,2.45),(.24,.05),2.6,(.8,.92,1),d=(0,dy,-.5)); L.rt('karanlik','spot',(x,yy,2.45),(.8,.92,1),1.6,to=(x,yy+dy*2,0),ang=78)
L.quad([(-5,-6,-1.2),(-5,17,-1.2),(-5,17,9),(-5,-6,9)],'dis_gece',[(0,0),(1,0),(1,1),(0,1)],dyn='v_gece')
L.collide(-.4,0,0,Y); L.collide(X,0,X+.4,Y); L.collide(0,-.4,X,0); L.collide(0,Y,X,Y+.4); L.collide(X-.1,9,X,10); L.collide(2.6,9.1,2.9,9.5)
L.pt('dis_kapi',.7,5,0,0); L.pt('dis_kapi_k',0,5,1.1); L.pt('hasan',4.3,8.30,0,-1.57); L.pt('hasan_ayak',4.4,7.95,0,-1.57); L.pt('danisma',4.5,6.6,0,1.57); L.pt('danisma_dis',3.6,6.55,0,1.4); L.pt('terminal',TX-.5,3.55,1.32); L.pt('gecis_a',3.3,4.05); L.pt('gecis_b',5.4,4.05); L.pt('asansor',X-.8,mid,0,0); L.pt('asansor_k',X,mid,1.1); L.pt('merdiven',X-.7,6.8,0,0); L.pt('merdiven_k',X,6.8,1.1); L.pt('yemekhane',11.75,.7,0,-1.57); L.pt('yemekhane_k',11.75,0,1.1); L.pt('mudur',9.07,Y-.8,0,1.57); L.pt('mudur_k',9.07,Y,1.2); L.pt('pano',6.7,.03,1.5); L.pt('kdefter',5.89,7.1,1.12); L.pt('otomat',9.4,.8,1.1); L.pt('oturma',9.4,3.65,0,1.57)
if __name__=='__main__': ana(L,[('acik',(1.0,4.4,1.65),(9,6.4,1.1),78),('acik',(9.6,7.0,1.65),(2.5,6.8,1.1),75),('acik',(7.5,5,1.65),(14,3.4,1.2),70)])
