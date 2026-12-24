import sys; sys.path.insert(0,'/home/claude/work')
from parts import *
L=Level('dis',2048)
L.box3=[[-60,-45,-1],[60,45,40]]; L.extra=dict(floor='kar',H=20,prob=[-9,0,2.0],acik=1,resim=[dict(t='lobi',p=[.14,0,1.375],w=6,h=2.75,yaw=3.14159,k=3.4)])
L.variants={'gece':dict(em={'isik_ev':3,'isik_ev2':3,'isik_sari':9,'isik_soguk':5},ort=.12,poz=1.5,fon='#17171b',sis=['#17171b',.016],world=(.010,.014,.024))}
R=random.Random(11); FH=3.05; HW=21.0
# facade with windows
cols=[-19.2+i*2.4 for i in range(17)]; ww,wh=1.35,1.35; ent=(-3.0,3.0)
holes=[]
for fl in range(5):
    for c in cols:
        if fl==0 and ent[0]-1<c<ent[1]+1: continue
        holes.append((c-ww/2,c+ww/2,fl*FH+1.05,fl*FH+1.05+wh))
L.wall('x',0,-HW,HW,0,5*FH+.5,-1,'cephe',holes+[(ent[0],ent[1],0,2.75)],dado=(1.0,'cephe2'),sub=6)
for i,h in enumerate(holes):
    fl=int(h[2]/FH); is412=(fl==4 and abs((h[0]+h[1])/2-4.8)<.1)
    lit=is412 or R.random()<(.42 if fl>0 else .25); m=('isik_ev' if R.random()<.72 or is412 else 'isik_ev2') if lit else 'cam_koyu'
    L.quad([(.14,h[0],h[2]),(.14,h[1],h[2]),(.14,h[1],h[3]),(.14,h[0],h[3])][::-1],m,lm=.3)
    # curtain half
    if lit and R.random()<.6 and not is412: q=h[0]+(ww*R.uniform(.25,.55) if R.random()<.5 else 0); 
    for a,b in(((.0,h[0],h[2]),(.14,h[0]+.0,h[3])),): pass
    for y0,y1,z0,z1 in((h[0],h[0]+.06,h[2],h[3]),(h[1]-.06,h[1],h[2],h[3]),((h[0]+h[1])/2-.035,(h[0]+h[1])/2+.035,h[2],h[3]),(h[0],h[1],h[2],h[2]+.06),(h[0],h[1],h[3]-.06,h[3])): L.box((.07,y0,z0),(.12,y1,z1),'pvc',0,lm=.3)
    for q in([(0,h[0],h[2]),(.14,h[0],h[2]),(.14,h[0],h[3]),(0,h[0],h[3])],[(0,h[1],h[2]),(.14,h[1],h[2]),(.14,h[1],h[3]),(0,h[1],h[3])][::-1],[(0,h[0],h[3]),(.14,h[0],h[3]),(.14,h[1],h[3]),(0,h[1],h[3])]): L.quad(q,'cephe',lm=.4)
    L.box((-.07,h[0]-.06,h[2]-.05),(.14,h[1]+.06,h[2]),'beton',0,lm=.5); L.box((-.065,h[0]-.05,h[2]),(.03,h[1]+.05,h[2]+R.uniform(.025,.06)),'kar',.012,lm=.6)
for fl in range(1,5): L.box((-.05,-HW,fl*FH+.06),(0,HW,fl*FH+.22),'cephe2',.01,lm=.6)
L.box((-.35,-HW-.3,5*FH+.5),(.6,HW+.3,5*FH+.68),'beton',.02); L.box((-.33,-HW-.28,5*FH+.68),(.5,HW+.28,5*FH+.84),'kar',.05,seg=2)
for y in(-15.6,-6.0,8.4,13.2): L.cyl((-.08,y,0),(-.08,y,5*FH+.4),.05,'plastik_gri',8)
L.model('exterior_aircon_unit',(-.35,10.8,4.1),0,1,tris=1200,texs=256,parts=['exterior_aircon_unit'],skip=['rusted'])if 0 else None
# entrance
L.box((-3.2,-3.4,2.95),(0,3.4,3.2),'beton',.02); L.box((-3.15,-3.35,3.2),(-.02,3.35,3.38),'kar',.06,seg=2)
for y in(-3.1,3.1): L.box((-3.0,y-.16,0),(-2.68,y+.16,2.95),'beton',.02); L.collide(-3.05,y-.2,-2.63,y+.2)
L.box((-3.24,-2.9,3.24),(-3.18,2.9,3.92),'metal_koyu',.01); L.decal('yurtadi',(-3.245,0,3.58),(0,-1,0),(0,0,1),w=4.35,mat='isaret_em')
for y in(-1.6,1.6): panel_light(L,-1.6,y,2.95,.9,.22,mat='isik_soguk')
L.quad([(1.6,-3,0),(1.6,3,0),(1.6,3,2.75),(1.6,-3,2.75)][::-1],'isik_ev2',lm=.2); L.floor(0,1.6,-3,3,.005,'granit',lm=.5)
for y in(-3.0,-1.75,-.92,0,.92,1.75,2.94): L.box((-.02,y,0),(.06,y+.07,2.75),'metal_koyu',.004)
for z in(.0,2.15,2.68): L.box((-.02,-3,z),(.06,3,z+.07),'metal_koyu',.004)
L.quad([(.02,-3,0),(.02,3,0),(.02,3,2.75),(.02,-3,2.75)][::-1],'cam',dyn='cam')
for y in(-.06,.10): L.cyl((-.07,y,.85),(-.07,y,1.35),.014,'krom',10)
L.box((-2.0,-1.0,0),(-.3,1.0,.02),'lastik',.004); L.decal('n_saat',(-.03,1.35,1.5),(0,-1,0),(0,0,1),w=.24); L.decal('bayrak',(-3.25,-3.9,3.0),(0,-1,0),(0,0,1),w=.1) if 0 else None
# ground
def grid(x0,x1,y0,y1,nx,ny,mat,fn,lm=1):
    vs=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny) for i in range(nx+1) for j in range(ny+1)]; vs=[(x,y,fn(x,y)) for x,y in vs]; fs=[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]; L.mesh(vs,fs,mat,recalc=False,lm=lm)
def hn(x,y): return .07*math.sin(x*.7+1.3*math.sin(y*.5))+.05*math.sin(y*.9+x*.3)+.03*math.sin(x*2.1+y*1.7)
PW=1.9
def snow(x,y):
    d=max(0,abs(y)-PW); e=min(1,d/.9); s=e*e*(3-2*e); dl=min(1,max(0,-x-.2)/1.2)
    lot=1 if not(-22<x<-5 and -17<y<-8.0) else .25
    return .0+s*(.24+hn(x,y)*1.3)*dl*lot+ (.10*math.exp(-((d-.9)/.35)**2)*(1+.6*math.sin(x*2.7+y)) if d>0 else 0)*dl
grid(-40,-.0,PW,32,56,40,'kar',snow); grid(-40,-.0,-32,-PW,56,40,'kar',snow)
grid(-40,-3.2,-PW,PW,60,8,'karezik',lambda x,y:.012*math.sin(x*3.1+y*2)+.012*math.sin(y*5+x)+.03*max(0,(abs(y)-1.35)/.55)); grid(-3.2,0,-PW-1.3,PW+1.3,4,4,'parke',lambda x,y:.006)
# fence & gate
FX=-27
for s in(-1,1):
    L.box((FX-.3,s*2.6-.3,0),(FX+.3,s*2.6+.3,2.3),'cephe2',.02); L.box((FX-.34,s*2.6-.34,2.3),(FX+.34,s*2.6+.34,2.42),'kar',.04,seg=2); L.collide(FX-.35,s*2.6-.35,FX+.35,s*2.6+.35)
    y=s*2.9
    L.box((FX-.12,min(y,s*30),0),(FX+.12,max(y,s*30),.5),'beton',.01); L.box((FX-.13,min(y,s*30),.5),(FX+.13,max(y,s*30),.58),'kar',.03)
    for k in range(int(27/.16)): yy=y+s*(.1+k*.16); L.box((FX-.01,yy-.01,.5),(FX+.01,yy+.01,1.7),'metal_koyu',0,lm=.25)
    for z in(.72,1.6): L.box((FX-.02,min(y,s*30),z),(FX+.02,max(y,s*30),z+.04),'metal_koyu',0,lm=.4)
L.collide(FX-.3,2.9,FX+.3,32); L.collide(FX-.3,-32,FX+.3,-2.9)
# lamps
def lamp(x,y,to):
    L.cyl((x,y,0),(x,y,.5),.09,'metal_koyu',12,r2=.07); L.cyl((x,y,.5),(x,y,4.6),.05,'metal_koyu',10,r2=.038); dx,dy=to; L.tube([(x,y,4.55),(x+dx*.25,y+dy*.25,4.8),(x+dx*.8,y+dy*.8,4.88)],.028,'metal_koyu',8)
    hx,hy=x+dx*1.0,y+dy*1.0; L.box((hx-.22,hy-.11,4.82),(hx+.22,hy+.11,4.90),'metal_koyu',.02,rz=math.atan2(dy,dx)); L.quad([(hx-.17,hy-.08,4.818),(hx-.17,hy+.08,4.818),(hx+.17,hy+.08,4.818),(hx+.17,hy-.08,4.818)],'isik_sari',lm=.3); L.box((x-.06,y-.06,4.60),(x+.06,y+.06,4.64),'kar',.01,lm=.4)
    L.spot('gece',(hx,hy,4.78),1150,(1,.66,.34),ang=150,blend=1,r=.12); L.collide(x-.12,y-.12,x+.12,y+.12)
    return hx,hy
lp=[lamp(-8.5,3.0,(0,-1)),lamp(-17.5,-3.0,(0,1)),lamp(-25.0,3.3,(0,-1)),lamp(-13,-8.0,(0,-1))]
for i,(x,y) in enumerate(lp[:3]): L.rt('gece','spot',(x,y,4.75),(1,.66,.34),60,to=(x,y,0),ang=66,shadow=1 if i==0 else 0,dist=16)
L.area('gece',(-1.6,0,2.88),(1.6,3.6),75,(.92,.96,1)); L.area('gece',(1.2,0,1.4),(5.6,2.5),50,(1,.93,.82),d=(-1,0,-.1)); L.rt('gece','spot',(-1.6,0,2.9),(.92,.96,1),16,to=(-1.9,0,0),ang=80,dist=12); L.rt('gece','dir',(-10,-12,20),(.35,.45,.75),.22,to=(0,0,0))
L.area('gece',(-3.6,0,3.7),(.1,4),10,(.95,.97,1),d=(1,0,-.2))
# benches
def bench(x,y,f):
    for s in(-.7,.7): L.box((x+s-.03,y-.2,0),(x+s+.03,y+.2,.42),'metal_koyu',.005); L.box((x+s-.03,y-f*.22-.03,.42),(x+s+.03,y-f*.22+.03,.86),'metal_koyu',.005)
    for i in range(4): L.box((x-.85,y-.19+i*.10,.42),(x+.85,y-.11+i*.10,.455),'kayin2',.004)
    for i in range(2): L.box((x-.85,y-f*.19-.015,.55+i*.15),(x+.85,y-f*.19+.015,.65+i*.15),'kayin2',.004)
    L.box((x+.12,y-.18,.455),(x+.85,y+.2,.50),'kar',.02,seg=2); L.box((x-.86,y-f*.2-.03,.80),(x+.86,y-f*.2+.03,.835),'kar',.012)
    L.collide(x-.9,y-.28,x+.9,y+.28)
bench(-8.6,2.55,-1) if 0 else bench(-10.2,2.35,1*-1); bench(-19.4,-2.35,1)
# bins
for x,y in((-6.6,2.3),(-16.2,-2.35)): L.lathe((x,y,.0),[(0,.0),(.17,0),(.2,.62),(.21,.64),(.0,.66)],'metal_koyu',16); L.lathe((x,y,.65),[(0,.09),(.12,.07),(.2,0)][::-1],'kar',14)
# parked cars under snow
for i,(x,y) in enumerate(((-9.2,-12.2),(-12.6,-12.6),(-18.4,-12.3))):
    o=L.model('covered_car',(x,y,-.02),math.pi/2*(1 if 0 else 0)+R.uniform(-.05,.05),1.0,tris=2600,skip=['wheel'],mat='kar',lm=1); 
# trees
def tree(x,y,h,seed):
    r=random.Random(seed); V=[];F=[]
    def seg(a,b,ra,rb,n):
        d=(b-a).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); k=len(V)
        for p,rr in((a,ra),(b,rb)):
            for i in range(n): t=2*math.pi*i/n; V.append(tuple(p+u*rr*math.cos(t)+w*rr*math.sin(t)))
        for i in range(n): j=(i+1)%n; F.append((k+i,k+j,k+n+j,k+n+i))
    def br(p,d,l,rad,dep):
        n=6 if dep==0 else 4 if dep<3 else 3; q=p
        for i in range(3): e=q+d*l/3; r2=rad*(1-.13*(i+1)); seg(q,e,rad*(1-.13*i),r2,n); q=e; d=(d+Vector((r.uniform(-.14,.14),r.uniform(-.14,.14),r.uniform(-.02,.12)))).normalized()
        if dep>=4: return
        for i in range(3 if dep<3 else 2):
            a=r.uniform(0,6.28); s=r.uniform(.45,.85); o=d.orthogonal().normalized(); o.rotate(Matrix.Rotation(a,3,d)); nd=(d*(1-s*.5)+o*s).normalized(); nd.z=max(nd.z,.02); br(q-d*l*r.uniform(0,.25),nd.normalized(),l*r.uniform(.58,.78),rad*.58,dep+1)
    br(Vector((x,y,-.1)),Vector((0,0,1)),h*.32,.11,0); L.mesh(V,F,'agac',recalc=False,lm=.45); L.collide(x-.15,y-.15,x+.15,y+.15)
tree(-13.6,4.6,6.5,1); tree(-21.8,-4.9,7.2,2); tree(-5.8,-5.4,5.8,3); tree(-20.5,6.0,6.8,5); tree(-6.8,7.8,6.2,8)
# backdrop
for t,p in(('a',[(-58,-60,-6),(-58,60,-6),(-58,60,34),(-58,-60,34)]),('b',[(60,-46,-6),(-60,-46,-6),(-60,-46,34),(60,-46,34)]),('c',[(-60,46,-6),(60,46,-6),(60,46,34),(-60,46,34)])): L.quad(p[::-1],'dis_gece',[(0,0),(2,0),(2,1),(0,1)][::-1],dyn='gok_'+t)
L.collide(-1,-32,.4,-3.02); L.collide(-1,3.02,.4,32); L.collide(-40,4.2,0,33); L.collide(-40,-33,0,-4.2); L.collide(-40,-5,-29.5,5)
L.pt('basla',-25.2,0,0,0); L.pt('kapi',-.8,0,0,0); L.pt('kapi_k',0,0,1.2); L.pt('bank',-10.4,2.35,.46,-1.57); L.pt('bank_ben',-9.7,2.3,0,-1.7); L.pt('baran',-14.5,.4,0,0); L.pt('motor',-13.8,-.75,0,0); L.pt('cam412',.1,4.8,13.8); L.pt('tabela',-3.2,0,3.6); L.pt('kapi_cik',-2.2,0,0,3.14); L.pt('menu',-17.2,-1.4,1.75,.08)
if __name__=='__main__': ana(L,[('gece',(-17.2,-1.2,1.7),(0,.6,4.2),75),('gece',(-3.5,.3,1.65),(-20,0,1.3),75)])
