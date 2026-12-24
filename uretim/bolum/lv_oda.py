import sys; sys.path.insert(0,'/home/claude/work')
from parts import *
L=Level('oda',2048); s=L
X,Y,H=7.0,4.4,2.9
L.box3=[[0,0,0],[X,Y,H]]; L.extra=dict(floor='tile',H=H)
DAY='gunduz'; LIT='aksam0 aksam1'
L.variants={
 'aksam0':dict(em={'isik':8},dis='gece',world=(.004,.006,.012)),
 'aksam1':dict(em={'isik':8},dis='gece',world=(.004,.006,.012)),
 'gece':dict(em={},dis='gece',disk=.4,poz=2.3,ort=.16,world=(.004,.006,.012)),
 'gunduz':dict(em={},dis='gun',poz=1.0,ort=.5,world=(.02,.022,.025))}
B='aksam1 gece gunduz'
L.floor(0,X,0,Y,0,'odazemin')
L.quad([(0,0,H),(0,Y,H),(X,Y,H),(X,0,H)],'tavan')
D0,D1=1.75,2.65; W0,W1,Z0,Z1=1.05,3.35,.98,2.5
L.wall('x',0,0,Y,0,H,1,'duvar',[(D0,D1,0,2.12)],dado=(1.15,'duvar_mavi'))
L.wall('x',X,0,Y,0,H,-1,'duvar',[(W0,W1,Z0,Z1)],dado=None)
L.wall('y',0,0,X,0,H,1,'duvar'); L.wall('y',Y,0,X,0,H,-1,'duvar')
for (a,b) in(((0,0),(X,.012)),((0,Y-.012),(X,Y)),((0,0),(.012,D0-.05)),((0,D1+.05),(.012,Y)),((X-.012,0),(X,Y))): L.box((a[0],a[1],0),(b[0],b[1],.08),'kayin',.002,lm=.6)
door(L,'x',0,D0,D1,2.12,1,dyn='kapi'); L.pivots={'kapi':(-.05,D0+.032,0)}
L.floor(-.17,0,D0,D1,.002,'granit')
# hall glow seen under/around door: blocker behind
L.quad([(-.17,D0,0),(-.17,D1,0),(-.17,D1,2.12),(-.17,D0,2.12)],'plastik_siyah',tag='',lm=.2)
window(L,'x',X,W0,W1,Z0,Z1,-1)
radiator(L,'x',X,1.45,2.95,.14,.6,-1)
# curtains
def curtain(y0,y1,z0,z1,x,mat,seed):
    n=int((y1-y0)/.02); V=[];F=[]; r=random.Random(seed); ph=r.random()*6
    for i in range(n+1):
        t=i/n; y=y0+(y1-y0)*t; d=.028*math.sin(t*(y1-y0)*46+ph)+.012*math.sin(t*(y1-y0)*23+ph*2)
        for j in range(5): f=j/4; V.append((x+d*(.55+.6*f),y+.012*math.sin(f*3+t*9+ph)*f,z1-(z1-z0)*f))
    for i in range(n):
        for j in range(4): a=i*5+j; F.append((a,a+5,a+6,a+1))
    bm=bmesh.new(); vs=[bm.verts.new(v) for v in V]; [bm.faces.new([vs[i] for i in f]) for f in F]; bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=.004); L.add(bm,mat,smooth=True)
L.cyl((X-.10,.72,2.66),(X-.10,3.68,2.66),.014,'krom',10); curtain(.78,1.32,.72,2.65,X-.10,'perde',1); curtain(3.02,3.62,.72,2.65,X-.10,'perde',2)
# lockers
for i,n in enumerate(['d_baran','d_kerem','d_selim']): locker(L,.42+i*.6,Y-.55,-1,name=n)
for i,n in enumerate(['d_yusuf','d_onur',None]): locker(L,.42+i*.6,0,1,name=n)
L.collide(.42,Y-.6,2.22,Y); L.collide(.42,0,2.22,.6)
suitcase(L,.85,Y-.28,2.0,0,'metal_koyu',flat=True); suitcase(L,1.75,.27,2.0,.05,'kirmizi',flat=True); L.model('cardboard_box_01',(.78,.27,2.0),.2,.78,tris=1200,texs=256); L.model('plastic_container',(1.78,Y-.28,2.0),1.57,.62,tris=900,texs=256)
# bunks
bunk(L,2.42,Y-.92,-1,0,lower=dict(duvet='yorgan1',dm='cizgili'),upper=dict(duvet='yorgan3',dm='batt_gri',pillow='yastik2'))
bunk(L,4.78,Y-.92,-1,1,lower=dict(duvet='yorgan2',dm='cizgili',pillow='yastik2',head=1),upper=dict(duvet='yorgan1',dm='batt_bordo',head=1))
bunk(L,4.78,.02,1,1,lower=dict(duvet='yorgan1',dm='cizgili',head=1,tag=B),upper=dict(duvet='yorgan2',dm='batt_mavi',head=1))
L.collide(2.42,Y-1.0,6.8,Y); L.collide(4.78,0,6.8,1.0); L.collide(6.80,1.4,7,3.0)
# items under beds
suitcase(L,3.2,Y-.45,0,0,'plastik_gri',flat=True); L.model('plastic_crate_03',(6.2,Y-.45,0),.1,.9,tris=1500,texs=256); suitcase(L,6.1,.42,0,.03,'yesil',flat=True,tag=B)
slippers(L,4.4,3.2,1.2,'plastik_mavi'); slippers(L,2.9,3.28,1.75,'siyah_kumas'); slippers(L,5.3,1.18,-1.4,'plastik_gri'); slippers(L,.28,1.45,1.5,'metal_koyu')
# desk on right wall
dx0,dx1=2.45,4.6
L.box((dx0,0,.72),(dx1,.62,.75),'kayin',.003)
for x in(dx0+.02,(dx0+dx1)/2-.02,dx1-.06): L.box((x,.02,0),(x+.04,.06,.72),'metal_gri',.004); L.box((x,.55,0),(x+.04,.59,.72),'metal_gri',.004); L.box((x,.06,.66),(x+.04,.55,.70),'metal_gri',.004)
L.box((dx0,.01,.35),(dx1,.03,.72),'kayin2',0); L.collide(dx0,0,dx1,.66)
for z in(1.38,1.72): L.box((dx0,0,z),(dx1,.24,z+.022),'kayin',.002)
for x in(dx0,(dx0+dx1)/2,dx1-.02): L.box((x,0,1.38),(x+.02,.24,2.05),'kayin',.002)
u=books(L,dx0+.04,.02,1.402,11,seed=1); books(L,dx0+.6,.02,1.402,8,seed=5); books(L,dx0+1.12,.02,1.402,14,seed=2); books(L,dx0+.05,.02,1.742,9,seed=3); bookstack(L,dx0+.72,.13,1.742,5,4); L.model('plastic_thermos',(dx1-.2,.12,1.742),.4,1,tris=900,texs=256); L.model('alarm_clock_01',(0,0,0)) if 0 else None
laptop(L,dx0+.45,.33,.75,math.pi); bookstack(L,dx0+.95,.22,.75,4,9); cup(L,dx0+1.02,.45,.75)
L.model('desk_lamp_arm_01',(dx0+1.75,.18,.75),2.4,.8,tris=3500,texs=256)
L.decal('kagit',(dx0+1.45,.36,.7515),(-1,.12,0),(-.12,-1,0),w=.2); L.decal('kagit',(dx0+1.62,.33,.7525),(-1,-.25,0),(.25,-1,0),w=.2); L.decal('defterkapak',(dx0+1.35,.42,.753),(-1,.3,0),(-.3,-1,0),w=.17); L.box((dx0+1.264,.33,.7502),(dx0+1.434,.51,.7525),'plastik_beyaz',0,lm=.3) if 0 else None
teaglass(L,dx0+.82,.45,.75); teaglass(L,dx0+1.95,.47,.75)
chair_school(L,dx0+.45,.92,math.pi+.1); chair_school(L,dx0+1.62,1.02,math.pi-.35)
L.collide(dx0+.22,.62,dx0+.70,1.1); L.collide(dx0+1.38,.62,dx0+1.88,1.2)
L.decal('kpss',(dx0+.35,.004,1.17),(-1,0,0),(0,0,1),h=.3); L.decal('ders',(dx0+.75,.004,1.18),(-1,0,0),(0,0,1),h=.2); L.decal('takvim',(dx0+1.55,.004,1.16),(-1,0,0),(0,0,1),h=.28)
L.decal('dag',(6.0,.004,2.25),(-1,0,0),(0,0,1),w=.55); L.decal('n_mac',(5.3,.004,2.2),(-1,0,0),(0,0,1),w=.22)
L.decal('bayrak',(3.4,Y-.004,2.35),(1,0,0),(0,0,1),w=.42)
L.decal('tahliye',(.003,1.35,1.55),(0,1,0),(0,0,1),w=.32); L.decal('dugme',(.004,2.80,1.12),(0,1,0),(0,0,1),w=.085)
for y in(.95,): pass
L.decal('prizs',(4.72,.004,.9),(-1,0,0),(0,0,1),w=.08); L.decal('prizs',(2.32,.004,.9),(-1,0,0),(0,0,1),w=.08); L.decal('prizs',(4.6,Y-.004,.4),(1,0,0),(0,0,1),w=.08)
# extension lead (ucleme) + cables
L.box((4.62,.66,0),(4.68,.96,.035),'plastik_beyaz',.006); L.tube([(4.72,.015,.88),(4.72,.03,.5),(4.70,.05,.02),(4.66,.4,.012),(4.65,.66,.012)],.004,'plastik_beyaz',6,lm=.4); L.tube([(2.9,.03,.74),(2.88,.02,.4),(2.6,.02,.3),(2.34,.015,.86)],.0035,'plastik_siyah',6,lm=.4)
# hooks+coats behind door, towels
L.box((.0,2.95,1.72),(.02,3.7,1.80),'kayin2',.002)
for i in range(4): L.cyl((.02,3.05+i*.18,1.755),(.07,3.05+i*.18,1.77),.008,'krom',8)
cloth_put(L,'ceket','siyah_kumas',(.05,3.12,1.30),math.pi/2); cloth_put(L,'ceket','batt_mavi',(.05,3.48,1.32),math.pi/2,(.92,.9,.97))
towel(L,(4.12,Y-.92+.022,1.665),.34,.46,.34,'havlu'); towel(L,(5.75,.90-.022,1.665),.4,.42,.46,'havlu2'); towel(L,(5.4,Y-.92+.022,1.665),.34,.3,.42,'kumas_beyaz')
# window sill
teaglass(L,X-.14+.05,1.62,Z0+.004); teaglass(L,X-.02,1.76,Z0+.004); L.model('food_apple_01',(X+.02,2.0,Z0+.004),0,.9,tris=600,texs=128); L.lathe((X+.05,2.95,Z0+.004),[(0,0),(.05,0),(.065,.11),(.07,.115),(.06,.115),(.055,.1),(0,.1)],'turuncu',18)
for i in range(26):
    a=L.rng.uniform(0,6.28); r=L.rng.uniform(.02,.12); h=L.rng.uniform(.06,.2); b=Vector((X+.05,2.95,Z0+.10)); t=b+Vector((r*math.cos(a)*.6-.02,r*math.sin(a),h)); sd=Vector((-math.sin(a),math.cos(a),0))*.018; m=(b+t)/2+Vector((0,0,.03)); L.mesh([b,m-sd,t,m+sd],[(0,1,2,3)],'yaprak',smooth=False,lm=.4)
# bin
L.lathe((.28,1.18,0),[(0,.01),(.11,.0),(.135,.28),(.14,.285),(.13,.285),(.105,.015),(0,.02)],'plastik_gri',20); L.collide(.1,1.0,.42,1.32)
# dynamic props
kettle(L,X-.03,2.45,Z0+.004,rz=2.0,dyn='kettle'); L.model('binder_notebook',(5.9,.45,.60),1.3,1,tris=2500,parts=['closed'],texs=512,dyn='defter')
for t in('gece','gun'): L.quad([(X+4.2,-3.2,-.6),(X+4.2,7.6,-.6),(X+4.2,7.6,6.0),(X+4.2,-3.2,6.0)][::-1],'dis_'+t,[(1,0),(0,0),(0,1),(1,1)][::-1],dyn='v_'+t)
L.model('plastic_bottle_gallon',(2.75,.3,0),.3,1) if 0 else None; L.model('multi_cleaner_5_litre',(.62,1.02,0),2.0,1,tris=900,texs=256) if 0 else None
# lights
for x in(1.9,4.9): tubelight(L,x,2.2,H,1.24,'x'); L.area(LIT,(x,2.2,H-.085),(1.2,.16),46,(1,.945,.85))
for i,x in enumerate((1.9,4.9)): L.rt(LIT,'spot',(x,2.2,H-.1),(1,.945,.85),11,to=(x,2.2,0),shadow=1 if i==1 else 0,ang=80)
# night: street lamp from below-left, moon, hall light under the door
L.area('gece',(X+.10,2.2,1.75),(2.2,1.45),6.5,(.42,.58,1),d=(-1,0,-.25)); L.spot('gece',(X+5.5,-1.2,-4.5),1300,(1,.62,.28),d=(-5.6,3.0,6.6),ang=46,blend=.3,r=.05); L.area('gece',(-.02,2.2,.012),(.8,.02),.35,(1,.9,.75),d=(1,0,.05))
L.rt('gece','dir',(X,2.2,2.6),(.45,.6,1),.9,to=(3,2.2,.5),shadow=1); L.rt('gece','spot',(X+2,1,-1),(1,.62,.3),2.0,to=(3.5,2.6,2.5),ang=50)
L.area('gunduz',(X+.12,2.2,1.76),(2.25,1.48),150,(.86,.93,1),d=(-1,0,-.18)); L.rt('gunduz','spot',(X-.1,2.2,2.3),(.86,.93,1),30,to=(3.2,2.2,.7),shadow=1,ang=85)
# points
L.pt('kapi',.55,2.2,0,0); L.pt('giris',.75,2.2,0,0); L.pt('orta',3.4,2.2); L.pt('pencere',6.3,2.2); L.pt('yatak6',5.8,1.35,0,-1.57); L.pt('yatak6bas',5.9,.45,.62); L.pt('dolap6',1.32,1.05,0,-1.57); L.pt('dolap_ben',1.92,1.05); L.pt('masa1',dx0+.45,.92,0,-1.57); L.pt('masa2',dx0+1.62,1.02); L.pt('kettle',X-.03,2.45,Z0); L.pt('baran_yatak',3.35,3.25); L.pt('yusuf_ust',5.8,.47,1.55); L.pt('kerem_yatak',5.6,3.3)
if __name__=='__main__': ana(L,[('aksam1',(.5,2.3,1.65),(5,2.1,1.0),80),('aksam0',(3.9,2.9,1.6),(6.0,.3,.7),75)])
