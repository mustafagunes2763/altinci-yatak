import sys; sys.path.insert(0,'/home/claude/work')
from parts import *
L=Level('kat',2048); X,W,H=24.0,2.2,2.7; BY=-2.6; BX=4.6
L.box3=[[0,0,0],[X,W,H]]; L.extra=dict(floor='tile',H=H,prob=[9,1.1,1.5])
L.variants={'acik':dict(em={'isik':8},dis='gece',ort=.7),'gece':dict(em={'isik':8},tags=['gc'],dis='gece',ort=.2,poz=1.25),'karanlik':dict(em={'isik_acil':3},dis='gece',ort=.03,poz=1.9)}
L.floor(0,X,0,W,0,'granit'); L.floor(0,BX,BY,0,0,'granit')
L.quad([(0,0,H),(0,W,H),(X,W,H),(X,0,H)],'tavan_panel'); L.quad([(0,BY,H),(0,0,H),(BX,0,H),(BX,BY,H)],'tavan_panel')
dado=(1.15,'duvar_boya'); DH=2.08
nx=[6.4,10.0,13.6,17.2,20.8]; sx=[8.2,11.8,15.4,19.0,22.6]; nn=['no406','no408','no410','no412','no414']; sn=['no405','no407','no409','no411','no413']; lav=2.4
hN=[(x-.47,x+.47,0,DH) for x in nx]+[(lav-.47,lav+.47,0,DH)]; hS=[(x-.47,x+.47,0,DH) for x in sx]
L.wall('y',W,0,X,0,H,-1,'duvar',hN,dado=dado); L.wall('y',0,BX,X,0,H,1,'duvar',hS,dado=dado)
EX0,EX1=1.75,2.65; EH=2.08
L.wall('y',BY,0,BX,0,H,1,'duvar',[(EX0,EX1,0,EH)],dado=dado); L.wall('x',BX,BY,0,0,H,-1,'duvar',dado=dado)
SY0,SY1=.6,1.56; L.wall('x',0,BY,W,0,H,1,'duvar',[(SY0,SY1,0,DH)],dado=dado)
WY0,WY1,WZ0,WZ1=.45,1.75,.95,2.35; L.wall('x',X,0,W,0,H,-1,'duvar',[(WY0,WY1,WZ0,WZ1)],dado=dado); window(L,'x',X,WY0,WY1,WZ0,WZ1,-1); radiator(L,'x',X,.6,1.6,.14,.6,-1)
# rail + skirting
def strip(a,b,z,h,t,mat):
    x0,x1=min(a[0],b[0]),max(a[0],b[0]); y0,y1=min(a[1],b[1]),max(a[1],b[1]); L.box((x0,y0,z),(x1,y1,z+h),mat,.003,lm=.6)
def along(axis,c,u0,u1,holes,sgn):
    u=u0
    for h in sorted(holes)+[(u1+.05,)]:
        e=min(h[0]-.05,u1)
        if e-u>.05:
            for z,hh,t,m in((0,.1,.012,'granit'),(1.12,.09,.022,'kayin2')):
                if axis=='y': strip((u,c),(e,c+sgn*t),z,hh,t,m)
                else: strip((c,u),(c+sgn*t,e),z,hh,t,m)
        u=(h[1]+.05) if len(h)>1 else u1
along('y',W,0,X,hN,-1); along('y',0,BX,X,hS,1); along('y',BY,0,BX,[(EX0-.12,EX1+.42)],1); along('x',BX,BY,0,[],-1); along('x',0,BY,W,[(SY0,SY1)],1); along('x',X,0,W,[],-1)
for x,n in zip(nx,nn):
    dyn='kapi412' if n=='no412' else None
    door(L,'y',W,x-.47,x+.47,DH,-1,dyn=dyn); L.decal(n,(x,W-(-.03)-.035 if 0 else W+.028,1.62),(1,0,0),(0,0,1),w=.17,mat='isaret',**({'dyn':'kapi412'} if dyn else {}))
    L.quad([(x-.47,W+.18,0),(x+.47,W+.18,0),(x+.47,W+.18,DH),(x-.47,W+.18,DH)],'plastik_siyah',lm=.2)
for x,n in zip(sx,sn): door(L,'y',0,x-.47,x+.47,DH,1); L.decal(n,(x,-.028,1.62),(-1,0,0),(0,0,1),w=.17)
L.pivots['kapi412']=(17.2-.47+.032,W+.05,0)
door(L,'y',W,lav-.47,lav+.47,DH,-1,mat='metal_acik'); L.decal('lavabo',(lav,W+.028,1.7),(1,0,0),(0,0,1),w=.5)
door(L,'x',0,SY0,SY1,DH,1,mat='metal_gri',glass=True); L.quad([(-.9,SY0-.3,0),(-.9,SY1+.3,0),(-.9,SY1+.3,DH+.2),(-.9,SY0-.3,DH+.2)],'duvar_beyaz',lm=.4); L.quad([(-.05,SY0+.1,.2),(-.05,SY1-.1,.2),(-.05,SY1-.1,DH-.1),(-.05,SY0+.1,DH-.1)],'cam',dyn='cam')
L.decal('merdiven',(.006,1.08,DH+.18),(0,1,0),(0,0,1),w=.42); L.decal('cikis',(.03,1.08,DH+.42),(0,1,0),(0,0,1),w=.36,mat='isaret_em'); L.box((0,.89,DH+.34),(.026,1.27,DH+.50),'plastik_beyaz',.002,lm=.4)
# hanging exit sign
L.box((BX+.38,.9,H-.34),(BX+.41,1.3,H-.14),'plastik_beyaz',.002,lm=.4); L.decal('cikis',(BX+.414,1.1,H-.24),(0,1,0),(0,0,1),w=.36,mat='isaret_em'); L.decal('cikis',(BX+.376,1.1,H-.24),(0,-1,0),(0,0,1),w=.36,mat='isaret_em')
for y in(1.0,1.2): L.cyl((BX+.395,y,H-.14),(BX+.395,y,H),.004,'krom',6,lm=.3)
# elevator front
for a,b in(((EX0-.10,BY,0),(EX0,BY+.03,EH+.1)),((EX1,BY,0),(EX1+.10,BY+.03,EH+.1)),((EX0,BY,EH),(EX1,BY+.03,EH+.1))): L.box(a,b,'celik',.004)
for a,b in(((EX0-.02,BY-.16,0),(EX0,BY,EH)),((EX1,BY-.16,0),(EX1+.02,BY,EH)),((EX0,BY-.16,EH),(EX1,BY,EH+.02))): L.box(a,b,'celik',.0)
L.box((EX0,BY-.16,-.02),(EX1,BY,.004),'metal_koyu',0)
mid=(EX0+EX1)/2
for nm,a,b,s in(('as_sol',EX0,mid,1),('as_sag',mid,EX1,-1)):
    vx=(a+b)/2+s*.08; v0,v1=vx-.05,vx+.05
    for q in((a,v0,.006,EH),(v1,b,.006,EH),(v0,v1,.006,1.2),(v0,v1,1.75,EH)): L.box((q[0],BY-.07,q[2]),(q[1],BY-.035,q[3]),'celik',.002,dyn=nm)
    L.quad([(v0,BY-.052,1.2),(v1,BY-.052,1.2),(v1,BY-.052,1.75),(v0,BY-.052,1.75)][::-1],'cam_koyu',dyn=nm)
    L.pivots[nm]=((a+b)/2,BY-.05,0)
L.quad([(EX0+.02,BY-.10,1.1),(EX1-.02,BY-.10,1.1),(EX1-.02,BY-.10,1.85),(EX0+.02,BY-.10,1.85)][::-1],'isik_ev',dyn='yarik')
L.block((EX0,BY-.09,0),(EX1,BY-.05,EH),mat='celik')
# cabin recess
cx0,cx1,cy0,cy1=mid-.62,mid+.62,BY-1.62,BY-.18
L.floor(cx0,cx1,cy0,cy1,0,'lastik'); 
for p in([(cx0,cy0,0),(cx0,cy0,2.2),(cx0,cy1,2.2),(cx0,cy1,0)],[(cx1,cy0,0),(cx1,cy1,0),(cx1,cy1,2.2),(cx1,cy0,2.2)],[(cx0,cy0,0),(cx1,cy0,0),(cx1,cy0,2.2),(cx0,cy0,2.2)][::-1]): L.quad(p[::-1],'celik',lm=.5)
L.quad([(cx0,cy0,2.2),(cx0,cy1,2.2),(cx1,cy1,2.2),(cx1,cy0,2.2)],'plastik_beyaz',lm=.4); L.quad([(mid-.3,cy0+.3,2.19),(mid-.3,cy1-.3,2.19),(mid+.3,cy1-.3,2.19),(mid+.3,cy0+.3,2.19)],'isik',lm=.2); L.area('acik gece',(mid,(cy0+cy1)/2,2.15),(.5,.7),10,(.95,.97,1))
L.decal('cagri',(EX1+.24,BY+.004,1.18),(1,0,0)*1 if 0 else (-1,0,0),(0,0,1),w=.12); L.decal('asansor',(mid,BY+.006,EH+.26),(-1,0,0),(0,0,1),w=.42)
# notice board on BX wall (faces -x)
by0,by1,bz0,bz1=-2.25,-.45,.95,2.0; L.box((BX-.025,by0,bz0),(BX,by1,bz1),'kayin2',.003); L.box((BX-.03,by0+.04,bz0+.04),(BX-.02,by1-.04,bz1-.04),'batt_mavi',0)
nb=[('n_kettle',-2.0,1.62,.20,.04),('n_saat',-1.72,1.60,.20,-.03),('n_su',-1.45,1.63,.19,.02),('n_mac',-1.16,1.68,.21,-.05),('n_kayip',-.88,1.70,.19,.06),('n_ders',-.64,1.62,.18,-.02),('n_etut',-1.95,1.20,.2,.02),('kagit',-1.62,1.20,.16,.05),('ders',-1.30,1.24,.25,-.02),('kagit',-.98,1.22,.16,-.04),('zimmet',-.72,1.22,.16,.03)]
for i,(n,y,z,w,r) in enumerate(nb): L.decal(n,(BX-.032-.0006*i,y,z),(0,-math.cos(r),math.sin(r)),(0,math.sin(r),math.cos(r)),w=w)
L.decal('kat4',(BX-.005,-1.35,2.3),(0,-1,0),(0,0,1),w=.42); L.decal('tahliye',(.006,-.35,1.62),(0,1,0),(0,0,1),w=.42)
# hose cabinet
hx=6.55; L.box((hx-.32,0,.9),(hx+.32,.16,1.62),'kirmizi',.01,seg=2); L.box((hx-.27,.158,.95),(hx+.27,.168,1.57),'kirmizi',.004); L.decal('yangin',(hx,.171,1.44),(-1,0,0),(0,0,1),w=.42); L.cyl((hx+.22,.166,1.22),(hx+.22,.185,1.22),.014,'krom',10); L.collide(hx-.34,0,hx+.34,.2)
def ext(x,y): L.lathe((x,y,.02),[(0,0),(.07,0),(.075,.02),(.075,.38),(.06,.43),(.025,.46),(.025,.50),(0,.50)],'kirmizi',18); L.box((x-.05,y-.015,.52),(x+.06,y+.015,.545),'plastik_siyah',.004); L.tube([(x+.02,y,.5),(x+.10,y,.44),(x+.095,y,.2)],.009,'plastik_siyah',8,lm=.5)
ext(7.05,.12)
# clutter by doors
for x,y,m,r in((10.35,2.02,'metal_koyu',1.5),(13.95,2.0,'plastik_mavi',1.6),(17.62,2.02,'plastik_gri',1.45),(17.9,2.03,'siyah_kumas',1.62),(8.6,.2,'plastik_mavi',-1.5),(15.8,.18,'metal_koyu',-1.7)): slippers(L,x,y,r,m)
L.model('trashbag',(14.35,1.98,0),.6,.62,tris=1200,texs=256); L.model('cardboard_box_01',(19.75,.25,0),.12,1,tris=1200,texs=256); L.collide(19.4,0,20.1,.5)
L.model('plastic_broom',(.32,-2.42,0),.4,1,tris=2200,texs=256,rx=0); 
# drying rack
rx=11.0
for dx in(0,.95):
    for s in(0,1): L.cyl((rx+dx,.12 if s else .56,0),(rx+dx,.56 if s else .12,.95),.009,'metal_acik',8)
for k in range(6): L.cyl((rx-.02,.10+k*.098,.95),(rx+.97,.10+k*.098,.95),.004,'metal_acik',6,lm=.5)
L.collide(rx-.05,0,rx+1.0,.64); towel(L,(rx+.25,.20,.957),.36,.5,.3,'havlu2',r=.008); towel(L,(rx+.70,.30,.957),.34,.42,.46,'kumas_beyaz',r=.008); towel(L,(rx+.35,.50,.957),.42,.38,.5,'siyah_kumas',r=.008); towel(L,(rx+.78,.55,.957),.22,.3,.28,'batt_gri',r=.008)
# water dispenser + bin in bay, bench
def sebil(x,y,f):
    L.box((x-.16,y-.16,0),(x+.16,y+.16,.98),'plastik_beyaz',.02,seg=2); L.lathe((x,y,.98),[(.05,0),(.06,.03),(.135,.07),(.14,.10),(.135,.2),(.14,.3),(.13,.36),(0,.38)],'cam_su',20); a=f
    L.box((x-.10,y+a*.155,.62),(x+.10,y+a*.165,.86),'plastik_gri',.003); 
    for d,c in((-.05,'kirmizi'),(.05,'plastik_mavi')): L.box((x+d-.012,y+a*.16,.76),(x+d+.012,y+a*.205,.80),c,.003)
sebil(.24,-1.75,1); L.collide(0,-1.95,.45,-1.5)
L.lathe((.24,-1.28,0),[(0,.01),(.13,0),(.15,.42),(.155,.43),(.14,.43),(.12,.015),(0,.02)],'plastik_gri',20); L.collide(.05,-1.45,.42,-1.1)
for k in range(3): x=3.35+k*.0
bx=3.62; L.box((bx,BY+.08,.40),(bx+.9,BY+.48,.44),'metal_acik',.01); 
for x in(bx+.08,bx+.80): L.box((x,BY+.12,0),(x+.03,BY+.44,.40),'metal_koyu',.004)
L.box((bx,BY+.05,.46),(bx+.9,BY+.09,.80),'metal_acik',.01); L.collide(bx-.02,BY,bx+.92,BY+.55)
L.model('security_camera_02',(.18,2.0,H-.22),-.8,.55,tris=1500,texs=256)
L.decal('dugme',(BX+.42,.004,1.18),(-1,0,0),(0,0,1),w=.085); L.decal('prizs',(9.2,.004,.3),(-1,0,0),(0,0,1),w=.08); L.decal('prizs',(15.0,W-.004,.3),(1,0,0),(0,0,1),w=.08)
# warning papers, tape (runtime)
L.decal('kullanimdisi',(mid,BY-.028,1.42),(-1,0,0),(0,0,1),w=.42,dyn='uyari'); 
L.box((EX0-.1,BY+.034,1.02),(EX1+.1,BY+.036,1.09),'sari',0,dyn='bant'); L.box((EX0-.1,BY+.036,1.5),(EX1+.1,BY+.038,1.57),'sari',0,dyn='bant',rx=(.32,(mid,BY,1.5),'Y'))
# power panel (şalter) near stairs
L.box((.0,-1.02,1.15),(.10,-.62,1.75),'metal_gri',.006); L.box((.10,-1.0,1.17),(.112,-.64,1.73),'metal_acik',.004,dyn='pano'); L.pivots['pano']=(.10,-1.0,1.45); L.box((.02,-.98,1.19),(.085,-.66,1.71),'plastik_siyah',0); 
for i in range(6): L.box((.085,-.94+i*.046,1.5),(.104,-.915+i*.046,1.57),'plastik_gri',.002,lm=.6)
L.box((.085,-.90,1.28),(.112,-.72,1.40),'plastik_gri',.004,lm=.6); L.box((.112,-.83,1.335),(.15,-.79,1.40),'kirmizi',.004,dyn='salter'); L.pivots['salter']=(.112,-.81,1.34)
# ceiling lights
pl=[(1.4,.9),(1.4,-1.5),(3.3,-1.5),(5.2,1.1),(8.8,1.1),(12.4,1.1),(16.0,1.1),(19.6,1.1),(22.9,1.1)]
for i,(x,y) in enumerate(pl):
    panel_light(L,x,y,H+.028,.58,.58,mat='isik' if i in(1,4,7) else 'isik_b'); L.area('acik',(x,y,H-.02),(.56,.56),15,(1,.96,.89)); 
    if i in(1,4,7): L.area('gece',(x,y,H-.02),(.56,.56),13,(1,.95,.86))
L.variants['acik']['em']['isik_b']=8
for i,x in((3,5.2),(5,12.4),(7,19.6)): L.rt('acik','spot',(x,1.1,H-.05),(1,.96,.89),6.5,to=(x,1.1,0),ang=82,shadow=1 if i==5 else 0)
L.rt('acik','spot',(1.8,-1.2,H-.05),(1,.96,.89),7,to=(1.8,-1.2,0),ang=82); L.rt('gece','spot',(8.8,1.1,H-.05),(1,.95,.86),6,to=(8.8,1.1,0),ang=82,shadow=1); L.rt('gece','spot',(19.6,1.1,H-.05),(1,.95,.86),6,to=(19.6,1.1,0),ang=82); L.rt('gece','spot',(1.4,-1.5,H-.05),(1,.95,.86),6,to=(1.4,-1.5,0),ang=82)
# emergency lights (power cut)
for x,y in((BX+.9,2.16),(16.0,2.16)): L.box((x-.14,y,2.28),(x+.14,y+.04,2.38),'plastik_beyaz',.006,lm=.4); L.quad([(x-.12,y-.001,2.30),(x+.12,y-.001,2.30),(x+.12,y-.001,2.36),(x-.12,y-.001,2.36)],'isik_acil',lm=.2); L.area('karanlik',(x,y-.02,2.33),(.24,.05),1.1,(.8,.92,1),d=(0,-1,-.5)); L.rt('karanlik','spot',(x,y-.05,2.33),(.8,.92,1),.7,to=(x,.6,0),ang=75)
L.area('karanlik',(BX+.45,1.1,H-.24),(.02,.3),.25,(.15,1,.45),d=(1,0,-.1)); L.area('karanlik',(BX+.34,1.1,H-.24),(.02,.3),.25,(.15,1,.45),d=(-1,0,-.1)); L.area('karanlik',(.05,1.08,DH+.42),(.02,.3),.25,(.15,1,.45),d=(1,0,-.1)); L.area('karanlik',(X+.1,1.1,1.65),(1.2,1.3),.5,(.42,.58,1),d=(-1,0,-.2)); L.area('gece',(X+.1,1.1,1.65),(1.2,1.3),.8,(.42,.58,1),d=(-1,0,-.2))
for t in('gece',): L.quad([(X+4,-6,-1),(X+4,8,-1),(X+4,8,7),(X+4,-6,7)][::-1],'dis_'+t,[(1,0),(0,0),(0,1),(1,1)][::-1],dyn='v_'+t)
# colliders
L.collide(-.5,BY-.3,0,W+.3); L.collide(0,W,X,W+.4); L.collide(BX,-3,X,0); L.collide(X,0,X+.4,W); L.collide(0,BY-.4,BX,BY); L.collide(X-.18,.5,X,1.7)
L.pt('asansor',mid,BY+.75,0,1.57); L.pt('asansor_k',mid,BY,1.1); L.pt('merdiven',.6,1.08,0,0); L.pt('merdiven_k',0,1.08,1.1); L.pt('k412',17.2,W,1.2); L.pt('k412_on',17.2,1.35,0,1.57); L.pt('pano',BX,-1.35,1.5); L.pt('salter',.15,-.81,1.45); L.pt('cam',23.2,1.1,0,0); L.pt('lavabo',lav,W,1.2); L.pt('cevat',2.95,-1.7,0,2.4); L.pt('form',mid,cy0,1.4); L.pt('sebil',.24,-1.75,1.0)
if __name__=='__main__': ana(L,[('acik',(5.6,1.3,1.6),(20,1.05,1.3),75),('acik',(4.1,1.7,1.6),(1.2,-1.9,1.1),75),('karanlik',(5.6,1.3,1.6),(20,1.05,1.3),75)])
