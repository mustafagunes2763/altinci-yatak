import sys; sys.path.insert(0,'/home/claude/work')
from parts import *
L=Level('asansor',1024); X,Y,H=1.24,1.45,2.2   # door on y=Y side... kabin: kapi +y yonunde
L.box3=[[0,0,0],[X,Y,H]]; L.extra=dict(floor='metal',H=H,prob=[.62,.7,1.3])
L.variants={'acik':dict(em={'isik_soguk':8},ort=1.0,poz=.9),'los':dict(em={'isik_acil':2.5,'isik':6},ort=.12,poz=2.9)}
L.floor(0,X,0,Y,0,'lastik'); L.quad([(0,0,H),(0,Y,H),(X,Y,H),(X,0,H)],'celik')
def pane(axis,c,u0,u1,n,ins):
    w=(u1-u0)/n
    for i in range(n):
        a,b=u0+i*w+.004,u0+(i+1)*w-.004
        if axis=='x': L.box((c-ins*.02,a,.12),(c+ins*.008,b,H-.02),'celik',.003)
        else: L.box((a,c-ins*.02,.12),(b,c+ins*.008,H-.02),'celik',.003)
    if axis=='x': L.box((c-ins*.02,u0,0),(c+ins*.014,u1,.115),'metal_koyu',.003); L.quad([(c,u0,0),(c,u1,0),(c,u1,H),(c,u0,H)][::(1 if ins>0 else -1)],'metal_koyu',lm=.5)
    else: L.box((u0,c-ins*.02,0),(u1,c+ins*.014,.115),'metal_koyu',.003); L.quad([(u0,c,0),(u1,c,0),(u1,c,H),(u0,c,H)][::(-1 if ins>0 else 1)],'metal_koyu',lm=.5)
pane('x',0,0,Y,3,1); pane('x',X,0,Y,3,-1); pane('y',0,0,X,3,1)
# rails
for x,s in((0,1),(X,-1)):
    L.cyl((x+s*.06,.18,.92),(x+s*.06,Y-.35 if x else Y-.18,.92),.017,'krom',12)
    for y in(.25,.95): L.cyl((x,y,.92),(x+s*.06,y,.92),.010,'krom',8)
L.cyl((.18,.06,.92),(X-.18,.06,.92),.017,'krom',12); 
for x in(.3,X-.3): L.cyl((x,0,.92),(x,.06,.92),.010,'krom',8)
# front wall with door opening .17...1.07
D0,D1,DH=.17,1.07,2.05
for a,b,z0,z1 in((0,D0,0,H),(D1,X,0,H),(D0,D1,DH,H)): L.box((a,Y-.012,z0),(b,Y+.05,z1),'celik',.003)
mid=(D0+D1)/2
for nm,a,b,s in(('ic_sol',D0,mid,1),('ic_sag',mid,D1,-1)): L.box((a,Y+.012,.004),(b,Y+.04,DH),'celik',.002,dyn=nm); L.pivots[nm]=((a+b)/2,Y+.02,0)
L.block((D0,Y+.02,0),(D1,Y+.05,DH),mat='celik')
L.box((D0,Y-.01,-.01),(D1,Y+.16,.003),'metal_koyu',0)
# button panel on right wall near door
py=1.17; L.box((X-.022,py-.14,.86),(X-.006,py+.14,1.62),'metal_acik',.003); L.decal('buton',(X-.0235,py,1.24),(0,-1,0),(0,0,1),h=.72)
# labels on left wall / back
L.decal('et_mavi',(.0115,.95,1.62),(0,-1,0) if 0 else (0,1,0),(0,0,1),w=.17,dyn='et_mavi'); L.decal('et_kirmizi',(.0100,.95,1.62),(0,1,0),(0,0,1),w=.166)
L.decal('kapasite',(X-.0095,.75,1.72),(0,-1,0),(0,0,1),w=.20)
L.box((.0,.42,1.38),(.012,.66,1.76),'plastik_beyaz',.002); L.decal('bakimform',(.0135,.54,1.57),(0,1,0),(0,0,1),w=.23)
L.pivots['et_mavi']=(.0115,.865,1.68)
# ceiling light
L.box((.18,.25,H-.03),(X-.18,Y-.25,H),'plastik_beyaz',.004,lm=.5)
for y0,y1 in((.33,.60),(.85,1.12)): L.quad([(.28,y0,H-.031),(.28,y1,H-.031),(X-.28,y1,H-.031),(X-.28,y0,H-.031)],'isik_soguk',lm=.3)
L.quad([(.12,Y-.0125,2.11),(.24,Y-.0125,2.11),(.24,Y-.0125,2.15),(.12,Y-.0125,2.15)],'isik_acil',lm=.3)
L.area('acik',(X/2,Y/2,H-.05),(.7,.8),13,(.93,.97,1)); L.area('los',(.18,Y-.03,2.12),(.12,.04),.5,(1,.62,.35),d=(.4,-1,-.7))
L.rt('acik','spot',(X/2,Y/2,H-.04),(.93,.97,1),2.6,to=(X/2,Y/2,0),ang=86,shadow=1); L.rt('los','point',(.2,Y-.1,2.1),(1,.62,.35),.22); L.rt('los','point',(.62,Y+1.1,2.45),(1,.95,.86),1.3)
# behind the door: floor beyond / shaft wall. runtime lit
k=dict(dyn='duvar')
L.quad([(-.4,Y+.22,-.2),(X+.4,Y+.22,-.2),(X+.4,Y+.22,1.52),(-.4,Y+.22,1.52)],'beton',**k); L.box((-.4,Y+.18,1.52),(X+.4,Y+.7,1.74),'beton',.01,**k); L.box((D0-.02,Y+.17,1.74),(D1+.02,Y+.24,1.755),'celik',0,**k)
L.quad([(-.6,Y+2.2,1.74),(X+.6,Y+2.2,1.74),(X+.6,Y+2.2,3),(-.6,Y+2.2,3)],'duvar',**k); L.quad([(-.6,Y+.2,1.745),(X+.6,Y+.2,1.745),(X+.6,Y+2.2,1.745),(-.6,Y+2.2,1.745)],'granit',**k); L.quad([(.3,Y+1.0,2.6),(.3,Y+1.6,2.6),(.9,Y+1.6,2.6),(.9,Y+1.0,2.6)],'isik',**k)
k=dict(dyn='kat')
L.quad([(-1.2,Y+.05,0),(X+1.2,Y+.05,0),(X+1.2,Y+2.2,0),(-1.2,Y+2.2,0)],'granit',**k); L.quad([(-1.2,Y+2.2,0),(X+1.2,Y+2.2,0),(X+1.2,Y+2.2,1.15),(-1.2,Y+2.2,1.15)],'duvar_boya',**k); L.quad([(-1.2,Y+2.2,1.15),(X+1.2,Y+2.2,1.15),(X+1.2,Y+2.2,2.7),(-1.2,Y+2.2,2.7)],'duvar',**k)
L.pt('ben',X*.5,.45,0,1.57); L.pt('buton',X,py,1.25); L.pt('kapi',mid,Y,1.3); L.pt('etiket',0,.95,1.62); L.pt('form',0,.54,1.57); L.pt('telefon',X,py,.98); L.pt('ekran',X,py,1.52); L.pt('yan',.34,.42,0,.6); L.pt('yan2',.9,.95,0,2.8); L.pt('yer',.36,.5,0,.8)
if __name__=='__main__': ana(L,[('acik',(.62,.12,1.62),(.62,1.4,1.3),92),('acik',(.95,1.2,1.62),(.0,.6,1.45),85)])
