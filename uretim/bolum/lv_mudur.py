import sys; sys.path.insert(0,'/home/claude/work')
from parts import *
L=Level('mudur',1536); X,Y,H=5.4,4.2,2.9
L.box3=[[0,0,0],[X,Y,H]]; L.extra=dict(floor='tile',H=H,prob=[2.4,2.1,1.5])
L.variants={'gunduz':dict(em={'isik':3},dis='gun',ort=.6)}
L.floor(0,X,0,Y,0,'laminat_z'); L.quad([(0,0,H),(0,Y,H),(X,Y,H),(X,0,H)],'tavan')
D0,D1=.5,1.42; W0,W1,Z0,Z1=1.0,3.2,.95,2.4
L.wall('x',0,0,Y,0,H,1,'duvar_beyaz',[(D0,D1,0,2.1)]); L.wall('x',X,0,Y,0,H,-1,'duvar_beyaz',[(W0,W1,Z0,Z1)]); L.wall('y',0,0,X,0,H,1,'duvar_beyaz'); L.wall('y',Y,0,X,0,H,-1,'duvar_mavi')
for a,b in(((0,0),(X,.014)),((0,Y-.014),(X,Y)),((0,D1+.05),(.014,Y)),((X-.014,0),(X,Y))): L.box((*a,0),(*b,.09),'ceviz',.002,lm=.6)
door(L,'x',0,D0,D1,2.1,1,mat='ceviz'); window(L,'x',X,W0,W1,Z0,Z1,-1); radiator(L,'x',X,1.3,2.9,.14,.6,-1)
# blinds (raised), desk
for i in range(9): L.box((X-.09,W0-.05,2.36-i*.045),(X-.045,W1+.05,2.365-i*.045),'plastik_beyaz',0,rx=(.35,(X-.07,0,2.36-i*.045),'Y'),lm=.5)
L.box((X-.10,W0-.05,2.40),(X-.03,W1+.05,2.45),'plastik_beyaz',.004)
dx,dy=3.55,2.1; L.box((dx-.4,dy-.95,.73),(dx+.4,dy+.95,.765),'ceviz',.006); L.box((dx-.36,dy-.93,0),(dx-.33,dy+.93,.73),'ceviz',.003); 
for s in(-.92,.88): L.box((dx-.36,dy+s,0),(dx+.36,dy+s+.04,.73),'ceviz',.003)
L.box((dx-.02,dy-.86,.12),(dx+.36,dy-.44,.72),'ceviz',.004); L.collide(dx-.42,dy-.98,dx+.42,dy+.98)
for i in range(3): L.box((dx+.36,dy-.85,.14+i*.19),(dx+.372,dy-.45,.31+i*.19),'ceviz',.003); L.box((dx+.372,dy-.70,.25+i*.19),(dx+.385,dy-.60,.262+i*.19),'krom',.002)
# chair
cx,cy=4.42,2.1; L.box((cx-.26,cy-.27,.46),(cx+.24,cy+.27,.55),'deri',.035,seg=3); L.box((cx+.20,cy-.26,.56),(cx+.29,cy+.26,1.28),'deri',.035,seg=3); L.cyl((cx,cy,.1),(cx,cy,.46),.03,'krom',10)
for s in(-.31,.27): L.box((cx-.18,cy+s,.68),(cx+.18,cy+s+.045,.71),'deri',.012,seg=2); L.box((cx-.02,cy+s+.01,.5),(cx+.02,cy+s+.035,.68),'metal_koyu',.004)
for k in range(5): a=k*1.2566; L.cyl((cx,cy,.10),(cx+.3*math.cos(a),cy+.3*math.sin(a),.06),.017,'krom',8); L.ball((cx+.3*math.cos(a),cy+.3*math.sin(a),.03),.028,'plastik_siyah')
L.collide(cx-.35,cy-.35,cx+.35,cy+.35)
# on desk
laptop(L,dx+.14,dy+.45,.765,math.pi/2*1 if 0 else 1.57); L.model('desk_lamp_arm_01',(dx-.1,dy-.78,.765),-1.2,.75,tris=2500,texs=256); cup(L,dx-.1,dy+.78,.765)
L.box((dx-.22,dy-.42,.766),(dx+.12,dy+.08,.768),'deri',0); L.box((dx-.18,dy-.62,.765),(dx+.08,dy-.43,.79),'kirmizi',.004); L.box((dx-.17,dy-.615,.79),(dx+.09,dy-.425,.81),'plastik_mavi',.004); L.decal('kagit',(dx-.03,dy-.17,.7695),(0,-1,0),(1,0,0),w=.21); L.decal('kagit',(dx-.02,dy-.16,.7690),(.1,-1,0),(1,.1,0),w=.21)
teaglass(L,dx-.2,dy+.22,.765); L.box((dx-.16,dy+.05+.42,.765),(dx-.14,dy+.27+.42,.83),'ceviz',.003) if 0 else None
L.box((dx-.02,dy-.60,.811),(dx+.0,dy-.40,.812),'kirmizi',0) if 0 else None
L.box((dx-.19,dy-.63,.812),(dx+.07,dy-.44,.832),'sari',.004,dyn='dosya')
# visitor chairs + coffee table
L.model('modern_arm_chair_01',(2.0,1.15,0),1.57+1.57,1.0,tris=2600,texs=512); L.model('modern_arm_chair_01',(2.0,3.05,0),0,1.0,tris=2600,texs=512); L.collide(1.6,.75,2.4,1.5); L.collide(1.6,2.7,2.4,3.45)
L.box((1.72,1.85,.40),(2.28,2.35,.43),'ceviz',.006); 
for x in(1.75,2.21):
    for y in(1.88,2.28): L.box((x,y,0),(x+.035,y+.035,.40),'metal_koyu',.003)
L.collide(1.7,1.83,2.3,2.37); teaglass(L,1.9,2.1,.43); L.decal('kagit',(2.1,2.12,.4312),(1,.4,0),(-.4,1,0),w=.19)
# cabinets with binders on north wall
L.box((2.7,Y-.42,0),(5.0,Y,.85),'ceviz',.004); L.box((2.7,Y-.36,.85),(5.0,Y-.0,.87),'ceviz',.002)
for i in range(4): L.box((2.72+i*.572,Y-.436,.04),(2.72+i*.572+.555,Y-.42,.82),'ceviz',.003); L.box((3.22+i*.572 if i%2==0 else 2.76+i*.572,Y-.455,.40),(3.232+i*.572 if i%2==0 else 2.772+i*.572,Y-.436,.52),'krom',.002)
for z in(1.22,1.62,2.02): L.box((2.7,Y-.30,z),(5.0,Y,z+.022),'ceviz',.002)
for x in(2.7,3.84,4.98): L.box((x,Y-.30,.87),(x+.022,Y,2.04),'ceviz',.002)
cols=['plastik_mavi','kirmizi','plastik_siyah','yesil','plastik_gri','sari']; r=random.Random(3)
for z in(.875,1.245,1.645):
    x=2.74
    while x<4.92:
        if r.random()<.12 or 3.78<x<3.87: x+=.09; continue
        w=.055 if r.random()<.6 else .075; L.box((x,Y-.28,z),(x+w,Y-.03,z+.31),r.choice(cols),.003,lm=.7); L.box((x+.012,Y-.2815,z+.17),(x+w-.012,Y-.28,z+.27),'plastik_beyaz',0,lm=.5); x+=w+.003
L.collide(2.65,Y-.48,5.05,Y)
# wall: flag, landscape, certificate; corner flag
L.decal('bayrak',(X-.006,.55,1.95),(0,-1,0),(0,0,1),w=.6); L.decal('dag',(1.7,.006,1.7),(-1,0,0),(0,0,1),w=.85); L.box((1.26,0,1.38),(2.14,.005,2.02),'metal_koyu',0); L.decal('takvim',(3.0,.006,1.65),(-1,0,0),(0,0,1),w=.3); L.decal('tahliye',(.006,2.3,1.6),(0,1,0),(0,0,1),w=.4)
L.lathe((.38,3.8,0),[(0,0),(.17,0),(.22,.36),(.235,.40),(.21,.40),(.195,.33),(0,.33)],'plastik_beyaz',22); L.collide(.1,3.5,.7,Y)
for i in range(44):
    a=r.uniform(0,6.28); t=r.uniform(.3,1); b=Vector((.38,3.8,.3+.7*t)); d=Vector((math.cos(a),math.sin(a),r.uniform(.2,1.2))).normalized(); l=r.uniform(.2,.42); md=b+d*l*.6; tp=b+d*l+Vector((0,0,-.08)); sd=d.cross(Vector((0,0,1))).normalized()*.04
    tp.x=max(tp.x,.03); tp.y=min(tp.y,Y-.03); L.mesh([b,md-sd,tp,md+sd],[(0,1,2,3)],'yaprak',smooth=False,recalc=False,lm=.5); L.mesh([b,md+sd,tp,md-sd],[(0,1,2,3)],'yaprak',smooth=False,recalc=False,lm=.5)
L.cyl((.38,3.8,.3),(.40,3.8,1.0),.016,'agac',8)
L.box((.02,2.85,1.35),(.3,3.35,1.37),'ceviz',.002) if 0 else None
# lights
panel_light(L,2.7,2.1,H,1.18,.28); L.area('gunduz',(2.7,2.1,H-.05),(1.15,.26),16,(1,.96,.9)); L.area('gunduz',(X+.12,2.1,1.68),(2.15,1.4),125,(.86,.93,1),d=(-1,0,-.18))
L.rt('gunduz','spot',(X-.05,2.1,2.2),(.86,.93,1),19,to=(2.4,2.1,.7),shadow=1,ang=85); L.rt('gunduz','spot',(1.6,2.1,H-.1),(1,.96,.9),7,to=(3.6,2.1,1.1),ang=70)
L.quad([(X+4.2,-3.2,-.2),(X+4.2,7.6,-.2),(X+4.2,7.6,6.4),(X+4.2,-3.2,6.4)][::-1],'dis_gun',[(1,0),(0,0),(0,1),(1,1)][::-1],dyn='v_gun')
L.collide(-.4,0,0,Y); L.collide(X-.16,0,X+.4,Y); L.collide(0,-.4,X,0); L.collide(0,Y,X,Y+.4)
L.pt('kapi',.6,.96,0,.4); L.pt('kapi_k',0,.96,1.1); L.pt('nermin',4.42,2.1,0,3.14); L.pt('nermin_ayak',4.5,3.1,0,3.14); L.pt('otur',2.05,2.98,0,-.35); L.pt('otur_k',2.0,3.05,.6); L.pt('dosya',dx-.05,dy-.53,.82); L.pt('masa',dx-.4,dy,.8); L.pt('pencere',X,2.1,1.6)
if __name__=='__main__': ana(L,[('gunduz',(.7,1.3,1.65),(4.4,2.3,1.0),78),('gunduz',(2.05,2.98,1.15),(4.4,2.0,1.1),70)])
