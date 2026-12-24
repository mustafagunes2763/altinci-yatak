# Level builder: geometry helpers + lightmap bake + export
import bpy, bmesh, math, json, os, random, subprocess, sys, time
import numpy as np
from mathutils import Vector, Matrix, Euler
W='/home/claude/work/build/'; G='/home/claude/game/'; TEX=G+'tex/'
SG=json.load(open(W+'isaret.json'))
# name:(tint, tex, size[m], rough, metal, {opts})
M={
'duvar':('#e6dcc6','siva',2.2,.9,0,{'n':'siva_n','ns':.35}),
'duvar_beyaz':('#e9e8e3','siva',2.2,.9,0,{'n':'siva_n','ns':.35}),
'duvar_boya':('#8b9ea6','siva',2.2,.32,0,{'n':'siva_n','ns':.18}),
'duvar_mavi':('#a9bcc6','siva',2.2,.6,0,{'n':'siva_n','ns':.25}),
'tavan':('#efeeea','siva',2.2,.95,0,{'n':'siva_n','ns':.5}),
'tavan_panel':('#f0efeb','tavanpanel',3.6,.95,0,{'n':'tavanpanel_n','ns':.8}),
'granit':('#ffffff','granit',1.2,1,0,{'n':'granit_n','r':'granit_r','ns':.6}),
'odazemin':('#ffffff','odazemin',1.0,1,0,{'n':'odazemin_n','r':'odazemin_r','ns':.6}),
'kayin':('#d8b283','laminat',1.3,.42,0,{'n':'laminat_n','ns':.15,'g':1}),
'kayin2':('#cda673','laminat2',1.3,.42,0,{'n':'laminat_n','ns':.15,'g':1}),
'laminat_z':('#a98a66','laminat2',1.5,.38,0,{'n':'laminat_n','ns':.2}),
'kapi':('#b98e5e','laminat',1.5,.4,0,{'n':'laminat_n','ns':.15,'g':1}),
'ceviz':('#7d5a3d','ceviz',1.1,.4,0,{'g':1}),
'metal_gri':('#5f676d','',1,.42,.25,{}),
'metal_acik':('#c4c8ca','',1,.4,.15,{}),
'metal_koyu':('#2c3033','',1,.45,.4,{}),
'krom':('#d5d8da','',1,.16,1,{}),
'celik':('#ffffff','celik',1.0,1,1,{'n':'celik_n','r':'celik_r','ns':.35,'g':1}),
'pvc':('#eceeed','',1,.35,0,{}),
'plastik_siyah':('#17191b','',1,.5,0,{}),
'plastik_gri':('#8d9396','',1,.5,0,{}),
'plastik_mavi':('#27507f','',1,.42,0,{}),
'plastik_beyaz':('#e6e6e2','',1,.4,0,{}),
'turuncu':('#c65a1f','',1,.5,0,{}),
'kirmizi':('#a81c18','',1,.35,.1,{}),
'sari':('#d9a51c','',1,.45,0,{}),
'yesil':('#1f6a3c','',1,.5,0,{}),
'cizgili':('#f4f4f4','cizgili',.62,.95,0,{'n':'kumas_n','ns':.5,'nt':.35}),
'silte':('#e9e6da','silte',.5,.95,0,{'n':'kumas_n','ns':.5,'nt':.35}),
'kumas_beyaz':('#e9e8e4','kumas',.35,.95,0,{'n':'kumas_n','ns':.5}),
'batt_mavi':('#3b5c86','battaniye',.7,1,0,{'n':'battaniye_n','ns':.8}),
'batt_bordo':('#7a2f32','battaniye',.7,1,0,{'n':'battaniye_n','ns':.8}),
'batt_gri':('#777a78','battaniye',.7,1,0,{'n':'battaniye_n','ns':.8}),
'havlu':('#c98a3c','battaniye',.4,1,0,{'n':'battaniye_n','ns':1}),
'havlu2':('#4d8a86','battaniye',.4,1,0,{'n':'battaniye_n','ns':1}),
'perde':('#9fb2bd','perde',.6,.95,0,{'n':'perde_n','ns':.5}),
'siyah_kumas':('#22252a','battaniye',.5,1,0,{'n':'battaniye_n','ns':.8}),
'deri':('#2a2220','',1,.5,0,{}),
'lastik':('#8a8a8a','lastik',.8,.7,0,{'n':'lastik_n','ns':.6}),
'fayans':('#f2f1ec','fayans',1.6,1,0,{'n':'fayans_n','r':'fayans_r','ns':.5}),
'beton':('#b8b5ae','beton',2.4,.92,0,{'n':'beton_n','ns':.8}),
'cephe':('#d8cdb6','cephe',3,.95,0,{'n':'cephe_n','ns':.6}),
'cephe2':('#7f8f97','cephe',3,.95,0,{'n':'cephe_n','ns':.6}),
'kar':('#f3f6fb','kar',2.6,.8,0,{'n':'kar_n','ns':1}),
'karezik':('#dfe5ee','karezik',2.2,.7,0,{'n':'karezik_n','ns':1}),
'parke':('#a9a7a2','parke',.8,.85,0,{'n':'parke_n','ns':.8}),
'asfalt':('#4a4c4f','lastik',1.4,.9,0,{'n':'lastik_n','ns':.6}),
'agac':('#4a3b30','battaniye',.5,1,0,{'n':'battaniye_n','ns':1}),
'yaprak':('#2f5a36','',1,.6,0,{}),
'toprak':('#3a2c22','battaniye',.4,1,0,{}),
'salata':('#4f7a35','battaniye',.12,.7,0,{'n':'battaniye_n','ns':2}),
'cay':('#8a2c0c','',1,.12,0,{}),
'corba':('#c7772a','',1,.35,0,{}),
'fasulye':('#a8481f','battaniye',.16,.4,0,{'n':'battaniye_n','ns':2}),
'pilav':('#efe6cc','battaniye',.1,.7,0,{'n':'battaniye_n','ns':2}),
'cacik':('#e8efe2','',1,.4,0,{}),
'ekmek':('#b77a3c','battaniye',.2,.8,0,{'n':'battaniye_n','ns':.8}),
'ekmekic':('#efe0bd','battaniye',.12,.95,0,{'n':'battaniye_n','ns':1}),
'isaret':('#ffffff','isaret',0,.55,0,{'atlas':1}),
'isaret_em':('#ffffff','isaret',0,.5,0,{'atlas':1,'em':1.6}),
'isik':('#fff6e6','',1,1,0,{'e':(1,.955,.88),'es':7}),
'isik_soguk':('#eef6ff','',1,1,0,{'e':(.9,.96,1),'es':7}),
'isik_sari':('#ffd9a0','',1,1,0,{'e':(1,.72,.38),'es':9}),
'isik_b':('#fff6e6','',1,1,0,{'e':(1,.955,.88),'es':7}),'isik_acil':('#dff0ff','',1,1,0,{'e':(.85,.95,1),'es':3}),'cam_su':('#9ec7d8','',1,.08,0,{}),
'isik_ev':('#ffcf94','',1,1,0,{'e':(1,.76,.45),'es':1.5}),
'isik_ev2':('#dfeaf5','',1,1,0,{'e':(.85,.93,1),'es':1.3}),
'cam_koyu':('#0b0f14','',1,.06,.1,{}),
'cam':('#dfe9ec','',1,.05,0,{'glass':1}),
'dis_gece':('#ffffff','dis_gece',0,1,0,{'sky':1.0}),'dis_gun':('#ffffff','dis_gun',0,1,0,{'sky':1.6}),
'gokyuzu':('#ffffff','',1,1,0,{'e':(1,1,1),'es':1,'sky':1}),
}
def hx(h): 
    h=h.lstrip('#'); return [((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4)]
_avg={}
def texavg(t):
    if t not in _avg:
        im=bpy.data.images.load(TEX+t+'.webp'); im.scale(16,16); a=np.array(im.pixels[:]).reshape(-1,4)[:,:3].mean(0); _avg[t]=[((v+.055)/1.055)**2.4 for v in a]; bpy.data.images.remove(im)
    return _avg[t]
class Level:
    def __init__(s,name,size=2048):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.name=name; s.size=size; s.mats={}; s.objs=[]; s.dyn=[]; s.col=[]; s.pts={}; s.lights={}; s.rlights={}; s.boxes=[]; s.extra={}; s.blk=[]; s.pivots={}; s.box3=None
        s.sc=bpy.context.scene; s.sc.render.engine='CYCLES'; s.sc.cycles.device='CPU'
        s.world=bpy.data.worlds.new('w'); s.sc.world=s.world; s.rng=random.Random(5)
    def mat(s,n):
        if n in s.mats: return s.mats[n]
        m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
        if n.startswith('m_'): 
            im=bpy.data.images.load(s.modeltex[n]['diff']); tn=nt.nodes.new('ShaderNodeTexImage'); tn.image=im; nt.links.new(tn.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6
        else:
            c,t,sz,r,me,o=M[n]; c=hx(c)
            if o.get('atlas'):
                im=bpy.data.images.load(TEX+'isaret.webp',check_existing=True); tn=nt.nodes.new('ShaderNodeTexImage'); tn.image=im; nt.links.new(tn.outputs[0],b.inputs['Base Color'])
                if o.get('em'): nt.links.new(tn.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=o['em']*.6
            else:
                if t: a=texavg(t); c=[x*y for x,y in zip(c,a)]
                b.inputs['Base Color'].default_value=(*c,1)
            b.inputs['Roughness'].default_value=min(1,r if not o.get('r') else .35); b.inputs['Metallic'].default_value=min(me,.6)
            if 'e' in o: b.inputs['Emission Color'].default_value=(*o['e'],1); b.inputs['Emission Strength'].default_value=0
        s.mats[n]=m; return m
    # ---- mesh from bmesh
    def add(s,bm,mat,name='o',tag='',lm=1.0,uv='box',smooth=False,dyn=None,rot=None):
        me=bpy.data.meshes.new(name); 
        if uv=='box': boxuv(bm,M[mat][2] if mat in M and M[mat][2] else 1,grain=M.get(mat,(0,)*5+({},))[5].get('g'))
        bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new(name,me); s.sc.collection.objects.link(ob); me.materials.append(s.mat(mat))
        for p in me.polygons: p.use_smooth=smooth
        ob['tag']=tag; ob['lm']=lm
        if dyn is not None: ob['dyn']=dyn; s.dyn.append(ob)
        else: s.objs.append(ob)
        return ob
    def box(s,a,b,mat,bev=.004,**k):
        a,b=[min(p,q) for p,q in zip(a,b)],[max(p,q) for p,q in zip(a,b)]
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
        for v in bm.verts: v.co=Vector([(p+q)/2+c*(q-p) for p,q,c in zip(a,b,v.co)])
        m=min(q-p for p,q in zip(a,b))
        if bev and m>bev*2.2: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=k.pop('seg',1),affect='EDGES',profile=.5)
        else: k.pop('seg',None)
        rz=k.pop('rz',0); 
        if rz: c=Vector([(p+q)/2 for p,q in zip(a,b)]); bmesh.ops.rotate(bm,verts=bm.verts,cent=c,matrix=Matrix.Rotation(rz,3,'Z'))
        r=k.pop('rx',None)
        if r: bmesh.ops.rotate(bm,verts=bm.verts,cent=Vector(r[1]),matrix=Matrix.Rotation(r[0],3,r[2]))
        return s.add(bm,mat,smooth=False,**k)
    def quad(s,pts,mat,uvs=None,**k):
        bm=bmesh.new(); vs=[bm.verts.new(p) for p in pts]; f=bm.faces.new(vs); 
        if uvs: 
            l=bm.loops.layers.uv.new('UVMap')
            for lp,u in zip(f.loops,uvs): lp[l].uv=u
            return s.add(bm,mat,uv='own',**k)
        return s.add(bm,mat,**k)
    # wall rectangle with holes: axis 'x' => plane x=c spanning y,z ; dir normal sign
    def wall(s,axis,c,u0,u1,z0,z1,nsign,mat,holes=(),dado=None,sub=1.2,**k):
        us=sorted({u0,u1,*[h[i] for h in holes for i in(0,1)]}); zs=sorted({z0,z1,*[h[i] for h in holes for i in(2,3)],*([dado[0]] if dado else [])})
        def split(a):
            out=[a[0]]
            for p,q in zip(a,a[1:]):
                n=max(1,int(math.ceil((q-p)/sub))); out+=[p+(q-p)*i/n for i in range(1,n+1)]
            return out
        us=[u for u in us if u0<=u<=u1]; zs=[z for z in zs if z0<=z<=z1]
        for (za,zb),mt in ([((z0,dado[0]),dado[1]),((dado[0],z1),mat)] if dado else [((z0,z1),mat)]):
            bm=bmesh.new(); vc={}
            def V(u,z):
                key=(round(u,5),round(z,5))
                if key not in vc: vc[key]=bm.verts.new((c,u,z) if axis=='x' else (u,c,z))
                return vc[key]
            for a,b in zip(us,us[1:]):
                for e,f in zip(zs,zs[1:]):
                    if e<za-1e-6 or f>zb+1e-6: continue
                    if any(h[0]<=a+1e-6 and h[1]>=b-1e-6 and h[2]<=e+1e-6 and h[3]>=f-1e-6 for h in holes): continue
                    q=[V(a,e),V(b,e),V(b,f),V(a,f)]
                    # normal: axis x: (y,z) ccw gives +x
                    if (axis=='x')!=(nsign>0): q=q[::-1]
                    bm.faces.new(q)
            s.add(bm,mt,lm=k.get('lm',1),tag=k.get('tag',''))
    def floor(s,x0,x1,y0,y1,z,mat,up=1,**k):
        p=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]; return s.quad(p if up>0 else p[::-1],mat,**k)
    def decal(s,name,c,u,v,w=None,h=None,mat='isaret',**k):
        """c center, u right vector, v up vector (unit)"""
        r=SG[name]; 
        if w is None: w=h*r[4]
        if h is None: h=w/r[4]
        c,u,v=Vector(c),Vector(u).normalized(),Vector(v).normalized()
        P=[c-u*w/2-v*h/2,c+u*w/2-v*h/2,c+u*w/2+v*h/2,c-u*w/2+v*h/2]; k.setdefault('lm',1.3)
        return s.quad(P,mat,[(r[0],r[1]),(r[2],r[1]),(r[2],r[3]),(r[0],r[3])],**k)
    def cyl(s,a,b,r,mat,n=12,r2=None,cap=True,smooth=True,**k):
        a,b=Vector(a),Vector(b); d=b-a; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=cap,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=d.length)
        bmesh.ops.transform(bm,verts=bm.verts,matrix=Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
        o=s.add(bm,mat,**k); 
        if smooth: autosmooth(o)
        return o
    def tube(s,pts,r,mat,n=8,**k):
        for a,b in zip(pts,pts[1:]): s.cyl(a,b,r,mat,n,**k)
        for p in pts[1:-1]: s.ball(p,r*1.0,mat,**k)
    def ball(s,c,r,mat,n=8,**k):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=max(4,n//2),radius=r); bmesh.ops.translate(bm,verts=bm.verts,vec=c); return s.add(bm,mat,smooth=True,**k)
    def lathe(s,c,prof,mat,n=20,**k):
        bm=bmesh.new(); rings=[]
        for r,z in prof:
            rings.append([bm.verts.new((c[0]+r*math.cos(2*math.pi*i/n),c[1]+r*math.sin(2*math.pi*i/n),c[2]+z)) for i in range(n)] if r>1e-5 else [bm.verts.new((c[0],c[1],c[2]+z))])
        for A,B in zip(rings,rings[1:]):
            for i in range(n):
                q=[A[i%len(A)],A[(i+1)%len(A)],B[(i+1)%len(B)],B[i%len(B)]]; u=[]; [u.append(v) for v in q if v not in u]
                if len(u)>2: bm.faces.new(u)
        if len(prof)==2 and prof[0][0]==0 and prof[0][1]==prof[1][1]: bmesh.ops.reverse_faces(bm,faces=bm.faces[:])
        o=s.add(bm,mat,smooth=True,**k); autosmooth(o); return o
    def mesh(s,verts,faces,mat,smooth=True,recalc=True,**k):
        bm=bmesh.new(); vs=[bm.verts.new(v) for v in verts]; [bm.faces.new([vs[i] for i in f]) for f in faces]
        if recalc: bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        return s.add(bm,mat,smooth=smooth,**k)
    # imported Poly Haven model
    def model(s,n,loc,rz=0,sc=1,tris=2500,parts=None,skip=(),texs=512,lm=.6,tag='',dyn=None,rx=0,ry=0,mat=None):
        d=f'/home/claude/assets/models/{n}/'; g=[f for f in os.listdir(d) if f.endswith('.gltf') or f.endswith('.obj')][0]
        before=set(bpy.data.objects)
        if g.endswith('.gltf'): bpy.ops.import_scene.gltf(filepath=d+g)
        else: bpy.ops.wm.obj_import(filepath=d+g)
        new=[o for o in bpy.data.objects if o not in before]; ms=[o for o in new if o.type=='MESH' and (parts is None or any(p in o.name for p in parts)) and not any(p in o.name for p in skip)]
        for o in ms: 
            mw=o.matrix_world.copy(); o.parent=None; o.data.transform(mw); o.matrix_world=Matrix.Identity(4)
        for o in new:
            if o not in ms: bpy.data.objects.remove(o)
        bpy.ops.object.select_all(action='DESELECT')
        for o in ms: o.select_set(True)
        bpy.context.view_layer.objects.active=ms[0]
        if len(ms)>1: bpy.ops.object.join()
        o=bpy.context.view_layer.objects.active; nt=len(o.data.loop_triangles) if o.data.loop_triangles else sum(len(p.vertices)-2 for p in o.data.polygons)
        if nt>tris: md=o.modifiers.new('d','DECIMATE'); md.ratio=tris/nt; bpy.ops.object.modifier_apply(modifier='d')
        # one material per source material, own textures
        for i,sl in enumerate(o.data.materials):
            if mat: o.data.materials[i]=s.mat(mat); continue
            base=sl.name.split('.')[0]; key='m_'+base
            if not hasattr(s,'modeltex'): s.modeltex={}
            if key not in s.modeltex:
                td=d+'textures/' if os.path.isdir(d+'textures') else d; fs=os.listdir(td); pick=lambda *w:next((td+f for f in fs if all(x in f for x in w)),None)
                pre=base if any(f.startswith(base+'_') for f in fs) else n
                s.modeltex[key]={'diff':pick(pre+'_diff') or pick(pre,'diff') or pick('Color'),'nor':pick(pre,'nor_gl') or pick('NormalGL'),'arm':pick(pre,'arm'),'size':texs,'src':sl}
            o.data.materials[i]=s.mat(key)
        T=Matrix.Translation(loc)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(sc,4); o.data.transform(T)
        for l in list(o.data.uv_layers)[1:]: o.data.uv_layers.remove(l)
        if o.data.uv_layers: o.data.uv_layers[0].name='UVMap'
        o['tag']=tag; o['lm']=lm; o.name=n
        for p in o.data.polygons: p.use_smooth=True
        autosmooth(o,40)
        if dyn is not None: o['dyn']=dyn; s.dyn.append(o)
        else: s.objs.append(o)
        return o
    def dup(s,o,loc=(0,0,0),rz=0,cent=(0,0,0),tag=None):
        me=o.data.copy(); n=bpy.data.objects.new(o.name,me); s.sc.collection.objects.link(n); me.transform(Matrix.Translation(Vector(loc))@Matrix.Translation(cent)@Matrix.Rotation(rz,4,'Z')@Matrix.Translation(-Vector(cent))); n['tag']=o['tag'] if tag is None else tag; n['lm']=o['lm']; s.objs.append(n); return n
    def block(s,a,b,var='',mat='plastik_gri'):
        o=s.box(a,b,mat,0,tag=var); s.objs.remove(o); s.blk.append(o); return o
    def collide(s,x0,y0,x1,y1,tag=''): s.col.append([round(v,3) for v in (min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))]+([tag] if tag else []))
    def pt(s,n,x,y,z=0,yaw=0): s.pts[n]=[round(x,3),round(y,3),round(z,3),round(yaw,3)]
    # lights: variant-> list
    def area(s,var,c,size,power,color=(1,.95,.87),d=(0,0,-1),rt=None):
        l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=power; l.color=color; o=bpy.data.objects.new('a',l); s.sc.collection.objects.link(o); o.location=c; o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
        for v in var.split(): s.lights.setdefault(v,[]).append(o)
        return o
    def spot(s,var,c,power,color,d=(0,0,-1),ang=70,blend=.6,r=.1):
        l=bpy.data.lights.new('s','SPOT'); l.energy=power; l.color=color; l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=r; o=bpy.data.objects.new('s',l); s.sc.collection.objects.link(o); o.location=c; o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
        for v in var.split(): s.lights.setdefault(v,[]).append(o)
    def point(s,var,c,power,color,r=.08):
        l=bpy.data.lights.new('p','POINT'); l.energy=power; l.color=color; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); s.sc.collection.objects.link(o); o.location=c
        for v in var.split(): s.lights.setdefault(v,[]).append(o)
    def rt(s,var,kind,pos,color,inten,to=None,shadow=0,dist=0,ang=60):
        """runtime light for characters"""
        for v in var.split(): s.rlights.setdefault(v,[]).append(dict(k=kind,p=list(pos),c=list(color),i=inten,to=list(to) if to else None,s=shadow,d=dist,a=ang))
    # ---- uv2 atlas
    def unwrap(s,margin=.0016):
        obs=s.objs; t=time.time()
        bpy.ops.object.select_all(action='DESELECT')
        for o in obs:
            me=o.data
            if not me.uv_layers: me.uv_layers.new(name='UVMap')
            l=me.uv_layers.new(name='LM'); me.uv_layers.active=l; o.select_set(True)
        bpy.context.view_layer.objects.active=obs[0]
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=0,area_weight=0,correct_aspect=False,scale_to_bounds=False)
        bpy.ops.object.mode_set(mode='OBJECT')
        # normalise island scale to world area * lm factor
        for o in obs:
            me=o.data; me.calc_loop_triangles(); uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers['LM'].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
            isl=islands(me,uv); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
            tl=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('loops',tl); tl=tl.reshape(-1,3); tv=np.empty_like(tl.ravel()); me.loop_triangles.foreach_get('vertices',tv); tv=tv.reshape(-1,3)
            a3=np.linalg.norm(np.cross(co[tv[:,1]]-co[tv[:,0]],co[tv[:,2]]-co[tv[:,0]]),axis=1)/2; e1=uv[tl[:,1]]-uv[tl[:,0]]; e2=uv[tl[:,2]]-uv[tl[:,0]]; a2=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0])/2
            it=isl[tl[:,0]]; n=isl.max()+1; A3=np.bincount(it,a3,n); A2=np.bincount(it,a2,n); f=np.sqrt(np.maximum(A3,1e-9)/np.maximum(A2,1e-12))*o['lm']; f=np.clip(f,0,1e4)
            uv*=f[isl][:,None]*.01; me.uv_layers['LM'].data.foreach_set('uv',uv.ravel())
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT') if False else None
        bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION',margin=margin,shape_method='AABB')
        bpy.ops.object.mode_set(mode='OBJECT')
        nf=sum(len(o.data.polygons) for o in obs); tot2=0
        s.join(); print(s.name,'objs',len(obs),'faces',nf,'uvmax',tot2,'unwrap',round(time.time()-t,1),'s')
    def join(s):
        groups={}
        for o in s.objs: groups.setdefault(o['tag'],[]).append(o)
        outs=[]
        for t,l in groups.items():
            bpy.ops.object.select_all(action='DESELECT')
            for o in l: o.select_set(True)
            bpy.context.view_layer.objects.active=l[0]
            if len(l)>1: bpy.ops.object.join()
            o=bpy.context.view_layer.objects.active; o.name='st_'+(t.replace(' ','+') or 'hep'); o['tag']=t
            for u in [u.name for u in o.data.uv_layers]:
                if u not in('UVMap','LM'): o.data.uv_layers.remove(o.data.uv_layers[u])
            outs.append(o)
        s.objs=outs
    def preview(s,var,cam,to,out,res=(960,600),spp=24,fov=70,world=None,hide=()):
        s.apply(var,world,hide); c=bpy.data.cameras.new('c'); c.angle=math.radians(fov); o=bpy.data.objects.new('c',c); s.sc.collection.objects.link(o); o.location=cam; o.rotation_euler=(Vector(to)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); s.sc.camera=o
        s.sc.render.resolution_x,s.sc.render.resolution_y=res; s.sc.cycles.samples=spp; s.sc.cycles.use_denoising=True; s.sc.view_settings.view_transform='AgX'; s.sc.render.filepath=out; s.sc.render.image_settings.file_format='JPEG'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(o)
    def apply(s,var,world=None,hide=()):
        for v,ls in s.lights.items():
            for l in ls: l.hide_render=True
        for l in s.lights.get(var,[]): l.hide_render=False
        cfg=s.variants[var]; 
        for o in s.objs+s.dyn+s.blk:
            t=o['tag'] ; o.hide_render=bool(t) and not any(x in cfg.get('tags',[]) or x==var for x in t.split()) or (o.get('dyn') is not None and not cfg.get('dyn'))
        em=cfg.get('em',{})
        for n,m in s.mats.items():
            if n.startswith('isik') or n=='gokyuzu': m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=em.get(n,0)
        w=cfg.get('world',(0,0,0)); s.world.use_nodes=True; nt=s.world.node_tree; nt.nodes.clear(); bg=nt.nodes.new('ShaderNodeBackground'); out=nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],out.inputs[0])
        if isinstance(w[0],str): e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'/home/claude/assets/hdri/{w[0]}.hdr',check_existing=True); nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=w[1]
        else: bg.inputs[0].default_value=(*w,1); bg.inputs[1].default_value=1
    def bake(s,var,spp=64,scale=None):
        t=time.time(); s.apply(var); sz=s.size; img=bpy.data.images.new('lm_'+var,sz,sz,float_buffer=True,alpha=False); img.generated_color=(0,0,0,1)
        for n,m in s.mats.items():
            nt=m.node_tree; nd=nt.nodes.get('BK') or nt.nodes.new('ShaderNodeTexImage'); nd.name='BK'; nd.image=img; nt.nodes.active=nd
            uv=nt.nodes.get('BKUV') or nt.nodes.new('ShaderNodeUVMap'); uv.name='BKUV'; uv.uv_map='LM'; nt.links.new(uv.outputs[0],nd.inputs[0])
            for x in nt.nodes:
                if x.type=='TEX_IMAGE' and x.name!='BK' and not x.inputs[0].is_linked: u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='UVMap'; nt.links.new(u.outputs[0],x.inputs[0])
        bpy.ops.object.select_all(action='DESELECT'); vis=[o for o in s.objs if not o.hide_render]
        for o in vis: o.select_set(True); o.data.uv_layers.active=o.data.uv_layers['LM']
        bpy.context.view_layer.objects.active=vis[0]
        c=s.sc.cycles; c.samples=spp; c.use_denoising=False; c.max_bounces=6; c.diffuse_bounces=5; c.glossy_bounces=1; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
        bk=s.sc.render.bake; bk.use_pass_direct=True; bk.use_pass_indirect=True; bk.use_pass_color=False; bk.margin=6; bk.margin_type='EXTEND'; bk.use_clear=True
        bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=6,use_clear=True)
        a=np.empty(sz*sz*4,np.float32); img.pixels.foreach_get(a); a=a.reshape(sz,sz,4)[:,:,:3]; bpy.data.images.remove(img)
        a=denoise(a[::-1].copy()); np.save(W+f'lm_{s.name}_{var}.npy',a.astype(np.float16)); s.encode(var,a); print(s.name,var,'baked',round(time.time()-t,1),'s max',a.max(),'p99',np.percentile(a,99),'mean',a.mean()); sys.stdout.flush()
    def encode(s,var,a):
        import cv2
        a=np.nan_to_num(a); lum=a.max(2); p=np.percentile(lum[lum>0],99.6) if (lum>0).any() else 1; k=float(max(p,1e-4))
        x=np.clip(a/k,0,1); x=np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-8),1/2.4)-.055); r=np.random.default_rng(1).random(x.shape[:2])[...,None]-.5
        im=np.clip(x*255+r*.9+.5,0,255).astype(np.uint8)[:,:,::-1]; cv2.imwrite(G+f'lm/{s.name}_{var}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,88]); s.variants[var]['k']=round(k,5)
    def export(s):
        import cv2
        outs=list(s.objs)
        dg={}
        for o in s.dyn: dg.setdefault(o['dyn'],[]).append(o)
        for t,l in dg.items():
            bpy.ops.object.select_all(action='DESELECT')
            for o in l: o.select_set(True)
            bpy.context.view_layer.objects.active=l[0]
            if len(l)>1: bpy.ops.object.join()
            o=bpy.context.view_layer.objects.active; o.name='dy_'+t
            if t in s.pivots: p=Vector(s.pivots[t]); o.data.transform(Matrix.Translation(-p)); o.location=p
            outs.append(o)
        # strip material nodes so exporter emits bare names
        for m in bpy.data.materials: m.use_nodes=False
        bpy.ops.object.select_all(action='DESELECT')
        for o in outs: o.hide_render=False; o.select_set(True)
        bpy.ops.export_scene.gltf(filepath=W+s.name+'.glb',export_format='GLB',use_selection=True,export_materials='EXPORT',export_image_format='NONE',export_normals=True,export_texcoords=True,export_animations=False,export_yup=True,export_apply=False)
        mats={}
        for n in s.mats:
            if n.startswith('m_'):
                mt=s.modeltex[n]; sz=mt['size']; e={}
                for k,suf in(('diff',''),('nor','_n'),('arm','_a')):
                    if mt[k]: im=cv2.imread(mt[k]); fn=n+suf; 
                    if mt[k]: cv2.imwrite(G+f'tex/{fn}.webp',cv2.resize(im,(sz if k!='arm' else sz//2,)*2,interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,82]); e[k]=fn
                mats[n]=e
        used=sorted(s.mats); js=dict(name=s.name,mats={n:([M[n][0],M[n][1],M[n][3],M[n][4],M[n][5]] if n in M else mats[n]) for n in used},col=s.col,pts=s.pts,variants=s.variants,lights=s.rlights,box=s.box3,extra=s.extra,floor=s.extra.get('floor','granit'))
        json.dump(js,open(G+f'lvl/{s.name}.json','w'),ensure_ascii=False,separators=(',',':')); print('exported',s.name,os.path.getsize(W+s.name+'.glb')//1024,'KB', sum(len(p.vertices)-2 for o in outs for p in o.data.polygons),'tris')
def islands(me,uv):
    # union loops: same poly, and same vertex+uv
    n=len(me.loops); par=np.arange(n)
    vi=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',vi); key=np.stack([vi.astype(np.int64),np.round(uv[:,0]*1e5).astype(np.int64),np.round(uv[:,1]*1e5).astype(np.int64)],1)
    _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); ls=np.empty(len(me.polygons),np.int32); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_start',ls); me.polygons.foreach_get('loop_total',lt)
    m=inv.max()+1; p=np.arange(m)
    def find(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    for a,c in zip(ls,lt):
        r=find(inv[a])
        for k in range(1,c):
            q=find(inv[a+k])
            if q!=r: p[q]=r
    root=np.array([find(x) for x in range(m)]); _,lab=np.unique(root,return_inverse=True); return lab.ravel()[inv]
def boxuv(bm,size,grain=False):
    l=bm.loops.layers.uv.get('UVMap') or bm.loops.layers.uv.new('UVMap'); bm.normal_update()
    if grain:
        mn=[min(v.co[i] for v in bm.verts) for i in range(3)]; mx=[max(v.co[i] for v in bm.verts) for i in range(3)]; long=max(range(3),key=lambda i:mx[i]-mn[i]); off=(mn[0]*1.7+mn[1]*2.3+mn[2]*.9)
    for f in bm.faces:
        n=f.normal; a=max(range(3),key=lambda i:abs(n[i]))
        for lp in f.loops:
            c=lp.vert.co; u,v=((c.y,c.z),(c.x,c.z),(c.x,c.y))[a]
            if grain:
                ax=((1,2),(0,2),(0,1))[a]; 
                if ax[0]!=long and (ax[1]==long): u,v=v,u
                u+=off; v+=off*.6
            lp[l].uv=(u/size,v/size)
def autosmooth(o,ang=35):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang)) if hasattr(bpy.ops.object,'shade_smooth_by_angle') else None
OID='/usr/local/lib/python3.13/site-packages/pyoidn/oidn/bin/oidnDenoise'
def denoise(a):
    h,w,_=a.shape; p='/tmp/lm_in.pfm'; q='/tmp/lm_out.pfm'
    with open(p,'wb') as f: f.write(f'PF\n{w} {h}\n-1.0\n'.encode()); f.write(a[::-1].astype('<f4').tobytes())
    env=dict(os.environ,LD_LIBRARY_PATH=os.path.dirname(OID).replace('/bin','/lib')); os.chmod(OID,0o755)
    r=subprocess.run([OID,'--hdr',p,'-o',q],env=env,capture_output=True,text=True)
    if r.returncode: print('OIDN fail',r.stdout[-300:],r.stderr[-300:]); return a
    b=open(q,'rb').read(); hd=b.split(b'\n',3); d=np.frombuffer(hd[3],'<f4').reshape(h,w,3)[::-1]; return np.maximum(d,0).copy()
# cloth helpers (baked once, cached)
def cloth(name,build):
    p=W+f'cloth_{name}.npz'
    if os.path.exists(p): z=np.load(p); return z['v'],z['f']
    v,f=build(); np.savez(p,v=v,f=f); return v,f

def ana(L,prevs=()):
    a=sys.argv[1:]; only=[x for x in L.variants if x in a]
    L.unwrap()
    if 'prev' in a:
        for i,(v,c,t,f) in enumerate(prevs):
            if only and v not in only: continue
            L.preview(v,c,t,f'/home/claude/work/pv_{L.name}{i}.jpg',res=(720,420),spp=20,fov=f)
    if 'bake' in a:
        for v in (only or L.variants): L.bake(v,int(a[a.index('bake')+1]))
    if 'bake' in a or 'exp' in a: 
        old=G+f'lvl/{L.name}.json'
        if os.path.exists(old):
            ov=json.load(open(old))['variants']
            for v in L.variants:
                if 'k' not in L.variants[v] and 'k' in ov.get(v,{}): L.variants[v]['k']=ov[v]['k']
        L.export()
