import sys; sys.path.insert(0,'/home/claude/work')
from parts import *
L=Level('yemek',2048); X,Y,H=16.0,10.5,3.3
L.box3=[[0,0,0],[X,Y,H]]; L.extra=dict(floor='tile',H=H,prob=[7,5,1.6])
L.variants={'aksam':dict(em={'isik':8},dis='gece',ort=.7)}
L.floor(0,X,0,Y,0,'granit'); L.quad([(0,0,H),(0,Y,H),(X,Y,H),(X,0,H)],'tavan_panel')
DH=2.1; dado=(1.4,'fayans'); D0,D1=1.0,2.5; KX=13.2
W=[(a,a+1.7,.95,2.6) for a in(1.2,3.9,6.6,9.3)]
L.wall('y',0,0,X,0,H,1,'duvar',[(D0,D1,0,DH)],dado=dado); L.wall('y',Y,0,X,0,H,-1,'duvar',W,dado=None); L.wall('x',0,0,Y,0,H,1,'duvar',dado=dado); L.wall('x',X,0,Y,0,H,-1,'fayans',[(7.6,8.5,0,DH)])
for w in W: window(L,'y',Y,*w,-1); radiator(L,'y',Y,w[0]+.15,w[1]-.15,.14,.6,-1)
DM=(D0+D1)/2; door(L,'y',0,D0,DM,DH,1,mat='metal_acik'); door(L,'y',0,DM,D1,DH,1,mat='metal_acik'); door(L,'x',X,7.6,8.5,DH,-1,mat='metal_acik'); L.box((DM-.19,0,DH+.16),(DM+.19,.026,DH+.32),'plastik_beyaz',.002,lm=.4); L.decal('cikis',(DM,.03,DH+.24),(-1,0,0),(0,0,1),w=.36,mat='isaret_em')
for y in(3.4,7.2): L.box((6.75,y-.22,0),(7.19,y+.22,H),'fayans',.01); L.collide(6.72,y-.25,7.22,y+.25)
# counter along y at x=KX
C0,C1=1.4,7.0
L.box((KX,C0,.12),(KX+.75,C1,.86),'celik',.006); L.box((KX+.05,C0+.02,0),(KX+.7,C1-.02,.12),'plastik_siyah',0,lm=.4); L.box((KX-.02,C0-.02,.86),(KX+.77,C1+.02,.90),'celik',.006)
for i in range(4): L.cyl((KX-.30+i*.075,C0,.86),(KX-.30+i*.075,C1,.86),.013,'krom',10)
for y in np.arange(C0+.3,C1,1.05): L.box((KX-.32,y-.015,.80),(KX,y+.015,.85),'celik',.004)
L.collide(KX-.36,C0-.05,KX+.8,C1+.05)
# glass guard + heat lamp shelf
for y in np.arange(C0+.05,C1,1.38): L.cyl((KX+.18,y,.90),(KX+.18,y,1.28),.014,'krom',10); 
L.box((KX+.05,C0,1.28),(KX+.60,C1,1.305),'celik',.004); L.quad([(KX+.04,C0,1.02),(KX+.04,C1,1.02),(KX+.16,C1,1.275),(KX+.16,C0,1.275)][::-1],'cam',dyn='cam')
foods=['corba','fasulye','pilav','cacik','salata']
for i,f in enumerate(foods):
    y=C0+.62+i*.92; L.box((KX+.14,y-.36,.895),(KX+.66,y+.36,.915),'celik',.004)
    for a,b in(((KX+.17,y-.33),(KX+.63,y-.31)),((KX+.17,y+.31),(KX+.63,y+.33)),((KX+.17,y-.33),(KX+.19,y+.33)),((KX+.61,y-.33),(KX+.63,y+.33))): L.box((a[0],a[1],.905),(b[0],b[1],.945),'krom',.002,lm=.6)
    n=10; vs=[];fs=[]; am=.004 if f in('corba','cacik') else .022
    for a in range(n+1):
        for b in range(n+1): vs.append((KX+.19+.42*a/n,y-.31+.62*b/n,.925+am*(L.rng.random()+.6*math.sin(a*.6)*math.sin(b*.5))))
    for a in range(n):
        for b in range(n): k=a*(n+1)+b; fs.append((k,k+n+1,k+n+2,k+1))
    L.mesh(vs,fs,f,smooth=True,recalc=False); L.cyl((KX+.4,y+.05,.94),(KX+.72,y+.16,1.12),.008,'krom',8); 
# trays stack, cutlery, bread
def tray(x,y,z,rz=0,food=False,tag='',dyn=None):
    k=dict(dyn=dyn) if dyn else dict(tag=tag); c,s=math.cos(rz),math.sin(rz); P=lambda u,v,w:(x+u*c-v*s,y+u*s+v*c,z+w)
    def bx(a,b,mat): V=[P(u,v,w) for u in(a[0],b[0]) for v in(a[1],b[1]) for w in(a[2],b[2])]; L.mesh(V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,smooth=False,**k)
    bx((-.21,-.155,0),(.21,.155,.006),'celik')
    for a,b in(((-.21,-.155),(.21,-.147)),((-.21,.147),(.21,.155)),((-.21,-.155),(-.202,.155)),((.202,-.155),(.21,.155)),((-.202,-.012),(.202,-.004)),((.0,-.004),(.008,.147)),((-.075,-.147),(-.067,-.012)),((.07,-.147),(.078,-.012))): bx((*a,.004),(*b,.024),'celik')
    if food:
        def blob(u,v,ru,rv,h,mat,n=14,rough=.0):
            r_=random.Random(int((u+3)*999+v*77)); vs=[P(u,v,.006+h)]; fs=[]
            for q,(sc,hh) in enumerate(((.55,h*.85),(1,.006))):
                for i in range(n): a=2*math.pi*i/n; j=1+r_.uniform(-rough,rough); vs.append(P(u+ru*sc*j*math.cos(a),v+rv*sc*j*math.sin(a),.006+hh))
            for i in range(n): j=(i+1)%n; fs+= [(0,1+i,1+j),(1+i,1+n+i,1+n+j,1+j)]
            L.mesh(vs,fs,mat,smooth=True,**k)
        def bowl(u,v,mat): L.lathe(P(u,v,.006),[(0,0),(.035,0),(.058,.035),(.062,.036),(.056,.03),(.034,.006),(0,.006)],'celik',18,**k); L.lathe(P(u,v,.006),[(0,.027),(.053,.027)],mat,18,**k)
        bowl(-.115,.07,'corba'); blob(.105,.072,.085,.06,.03,'fasulye',rough=.12); blob(-.138,-.08,.055,.055,.034,'pilav',rough=.08); bowl(.002,-.08,'cacik')
        for q in range(2 if food!=2 else 4): bx((.09+q*.018,-.13,.006),(.105+q*.018,-.03,.075),'ekmek'); bx((.0888+q*.018,-.123,.008),(.1062+q*.018,-.037,.068),'ekmekic')
def halfbread(x,y,z,rz,n=3,**k):
    c,s=math.cos(rz),math.sin(rz)
    for i in range(n): L.box((x+i*.022*c-.008,y+i*.022*s-.05,z),(x+i*.022*c+.008,y+i*.022*s+.05,z+.07),'ekmek',.006,rz=rz,**k)
for i in range(14): L.box((KX+.12,C0-.75,.86+i*.012),(KX+.54,C0-.44,.866+i*.012),'celik',.002,lm=.5)
L.box((KX+.02,C0-.9,0),(KX+.72,C0-.12,.86),'celik',.006); L.collide(KX-.02,C0-.95,KX+.75,C0-.1)
L.box((KX+.12,C0-.38,.86),(KX+.60,C0-.16,1.0),'plastik_gri',.006)
for i in range(16): a=L.rng.uniform(-.1,.1); xx=KX+.16+i*.026; L.cyl((xx,C0-.27+a*.4,.90),(xx+a*.3,C0-.27,1.09),.004,'krom',5,lm=.4)
L.model('plastic_crate_03',(KX+.38,C1+.42,.0),0,1.0,tris=1300,texs=256); L.model('plastic_crate_03',(KX+.38,C1+.42,.30),.05,1.0,tris=1300,texs=256); 
for i in range(26): L.box((KX+.2+.07*(i%5),C1+.25+.075*(i//5%4),.55+.02*(i%3)),(KX+.25+.07*(i%5),C1+.33+.075*(i//5%4),.62+.02*(i%3)),'ekmek',.012,rz=L.rng.uniform(-.8,.8),lm=.5)
L.collide(KX,C1+.1,KX+.8,C1+.8)
# back: hood, shelves, pots
L.box((X-.9,1.6,2.2),(X,6.4,2.75),'celik',.01); L.box((X-.75,1.6,.0),(X,6.4,.88),'celik',.008)
for i,(y,r,h,m) in enumerate(((2.1,.2,.32,'krom'),(2.75,.17,.24,'krom'),(3.5,.22,.36,'krom'),(4.4,.18,.26,'krom'),(5.2,.2,.3,'krom'))): L.lathe((X-.38,y,.88),[(0,0),(r,0),(r,h),(r+.012,h+.006),(r+.005,h+.02),(.03,h+.05),(.03,h+.07),(0,h+.07)],m,24,lm=.6)
L.decal('menu',(KX+.33,C0-.6,2.1) if 0 else (12.9,.006,1.95),(-1,0,0),(0,0,1),w=.72); L.decal('n_su',(11.9,.006,1.75),(-1,0,0),(0,0,1),w=.24); L.decal('n_saat',(11.55,.006,1.78),(-1,0,0),(0,0,1),w=.24)
# TV
L.box((.05,4.5,1.95),(.11,5.9,2.75),'plastik_siyah',.008); L.box((0,5.0,2.2),(.05,5.4,2.5),'metal_koyu',0,lm=.3); L.decal('dag',(.113,5.2,2.35),(0,1,0),(0,0,1),w=1.32,h=.72,mat='isaret_em')
# tables with fixed stools
def table(x,y):
    L.box((x-.9,y-.38,.72),(x+.9,y+.38,.75),'kayin',.006); L.box((x-.905,y-.385,.722),(x+.905,y+.385,.745),'metal_koyu',0,lm=.4)
    for s in(-.62,.62): L.box((x+s-.03,y-.03,.03),(x+s+.03,y+.03,.72),'metal_gri',.004); L.box((x+s-.03,y-.62,0),(x+s+.03,y+.62,.04),'metal_gri',.006)
    L.box((x-.62,y-.03,.30),(x+.62,y+.03,.35),'metal_gri',.004)
    for i in(-.6,0,.6):
        for sd in(-1,1):
            L.tube([(x+i,y,.33),(x+i,y+sd*.42,.30),(x+i,y+sd*.62,.41)],.016,'metal_gri',8,lm=.6); L.lathe((x+i,y+sd*.64,.41),[(0,0),(.12,0),(.165,.025),(.17,.04),(.16,.045),(.10,.036),(0,.034)],'plastik_mavi',20)
    L.collide(x-.92,y-.78,x+.92,y+.78)
TX=[2.6,5.0,8.8,11.0]; TY=[2.4 if 0 else 2.9,5.35,7.9]
for x in TX:
    for y in TY:
        if (x,y)==(2.6,2.9) and 0: continue
        table(x,y); L.lathe((x+L.rng.uniform(-.1,.1),y,.75),[(0,0),(.028,0),(.03,.06),(.018,.075),(.018,.085),(0,.088)],'plastik_beyaz',12,lm=.4); L.box((x+.14,y-.06,.75),(x+.26,y+.05,.83),'krom',.006,lm=.5)
tray(4.55,5.17,.75,.05,True); tray(9.3,2.72,.75,-.05,True); tray(8.6,3.12,.75,3.1,True); tray(2.8,8.1,.75,3.2,False); tray(11.4,8.1,.75,3.0,True)
# player + yusuf trays at table (5.0,7.9)
tray(4.75,7.72,.75,0,True,dyn='tepsi_ben'); 
def soup(x,y): 
    tray(x,y,.75,math.pi,False,dyn='tepsi_yusuf'); L.lathe((x+.11,y-.07,.756),[(0,0),(.035,0),(.058,.035),(.062,.036),(.056,.03),(.034,.006),(0,.006)],'celik',18,dyn='tepsi_yusuf'); L.lathe((x+.11,y-.07,.756),[(0,.027),(.053,.027)],'corba',18,dyn='tepsi_yusuf'); 
    for q in range(4): L.box((x-.13+q*.02,y+.03,.756),(x-.115+q*.02,y+.13,.83),'ekmek',.004,dyn='tepsi_yusuf'); L.box((x-.1312+q*.02,y+.037,.758),(x-.1138+q*.02,y+.123,.823),'ekmekic',0,dyn='tepsi_yusuf')
soup(4.85,8.10)
for xx,yy in((4.4,7.95),(5.2,7.85)): L.lathe((xx,yy,.75),[(0,.004),(.03,.0),(.036,.09),(.034,.09),(.028,.006),(0,.006)],'cam_su',16,lm=.5)
# lights
for x in(2.4,5.6,8.8,12.0,14.6):
    for y in(2.0,5.2,8.4): panel_light(L,x,y,H+.028,.58,.58); L.area('aksam',(x,y,H-.02),(.56,.56),21,(1,.965,.90))
L.rt('aksam','spot',(5.6,8.4,H-.05),(1,.965,.9),12,to=(4.9,7.9,0),ang=80,shadow=1); L.rt('aksam','spot',(2.4,3.6,H-.05),(1,.965,.9),9,to=(2.4,3.6,0),ang=84); L.rt('aksam','spot',(9.5,4.5,H-.05),(1,.965,.9),11,to=(9.5,4.5,0),ang=84); L.rt('aksam','spot',(14.2,4.2,H-.05),(1,.965,.9),11,to=(14.2,4.2,0),ang=84)
L.quad([(-6,Y+5,-1),(X+6,Y+5,-1),(X+6,Y+5,8),(-6,Y+5,8)],'dis_gece',[(0,0),(1,0),(1,1),(0,1)],dyn='v_gece')
L.collide(-.4,0,0,Y); L.collide(X,0,X+.4,Y); L.collide(0,-.4,X,0); L.collide(0,Y-.15,X,Y+.4)
L.pt('kapi',DM,.8,0,1.57); L.pt('kapi_k',DM,0,1.1); L.pt('sira',KX-.75,1.9,0,0); L.pt('servis',KX-.75,3.2,0,0); L.pt('servis_k',KX,3.2,1.0); L.pt('ayse',KX+1.15,3.2,0,3.14); L.pt('masa',4.75,6.9,0,1.57); L.pt('masa_k',4.75,7.9,.8); L.pt('ben_otur',4.4,7.26,0,1.35); L.pt('yusuf',5.0,8.54,0,-1.57)
if __name__=='__main__': ana(L,[('aksam',(1.6,.7,1.65),(9,6.5,1.0),78),('aksam',(11.6,1.4,1.65),(14.4,5.5,1.0),78),('aksam',(4.4,7.26,1.2),(4.9,8.4,.95),70)])
