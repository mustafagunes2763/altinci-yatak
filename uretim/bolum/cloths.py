import bpy,math,random,numpy as np,os,sys
W='/home/claude/work/build/'
def reset(): 
    bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
def out(name,o,dec=None,thick=0,sm=1):
    bpy.context.view_layer.objects.active=o
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); n=bpy.data.objects.new('r',me); bpy.context.scene.collection.objects.link(n); bpy.context.view_layer.objects.active=n; bpy.ops.object.select_all(action='DESELECT'); n.select_set(True)
    def ap(t,**k):
        m=n.modifiers.new(t,t); [setattr(m,a,b) for a,b in k.items()]; bpy.ops.object.modifier_apply(modifier=m.name)
    if sm: ap('SMOOTH',factor=.5,iterations=sm)
    if dec: ap('DECIMATE',ratio=dec)
    if thick: ap('SOLIDIFY',thickness=thick,offset=-1)
    me=n.data; me.calc_loop_triangles(); v=np.array([x.co[:] for x in me.vertices],np.float32); f=np.array([t.vertices[:] for t in me.loop_triangles],np.int32)
    np.savez(W+f'cloth_{name}.npz',v=v,f=f); print(name,len(v),len(f),v.min(0),v.max(0)); sys.stdout.flush()
def grid(nx,ny,sx,sy,z,seed=0,crump=0,rot=0,off=(0,0)):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=nx,y_subdivisions=ny,size=1,location=(0,0,0)); o=bpy.context.object; r=random.Random(seed); ph=[r.random()*6 for _ in range(8)]
    for v in o.data.vertices:
        x,y=v.co.x*sx,v.co.y*sy; h=0
        if crump: h=crump*(math.sin(x*7+ph[0]+math.sin(y*5+ph[1])*1.5)+math.sin(y*9+ph[2]+math.sin(x*6+ph[3])*1.3)+.5*math.sin((x+y)*13+ph[4]))
        x*=1-crump*2.4; y*=1-crump*2.4; v.co=(x*math.cos(rot)-y*math.sin(rot)+off[0],x*math.sin(rot)+y*math.cos(rot)+off[1],z+h)
    return o
def coll(o,fr=12): m=o.modifiers.new('c','COLLISION'); o.collision.thickness_outer=.008; o.collision.cloth_friction=fr
def sim(o,frames,stiff=12,bend=.6,mass=.35,pressure=None,selfc=True,shrink=0,q=7):
    m=o.modifiers.new('cl','CLOTH'); s=m.settings; s.quality=q; s.mass=mass; s.tension_stiffness=s.compression_stiffness=stiff; s.shear_stiffness=stiff*.6; s.bending_stiffness=bend; s.air_damping=2; m.collision_settings.use_self_collision=selfc; m.collision_settings.self_distance_min=.012; m.collision_settings.distance_min=.008; m.collision_settings.collision_quality=3
    if pressure: s.use_pressure=True; s.uniform_pressure_force=pressure
    s.shrink_min=shrink; m.point_cache.frame_end=frames; sc=bpy.context.scene; sc.frame_end=frames
    for f in range(1,frames+1): sc.frame_set(f)
def mattress():
    bpy.ops.mesh.primitive_cube_add(size=1); c=bpy.context.object; c.scale=(1.9,.84,.16); c.location=(0,0,-.08); bpy.ops.object.transform_apply(location=True,scale=True); b=c.modifiers.new('b','BEVEL'); b.width=.03; b.segments=3; bpy.ops.object.modifier_apply(modifier='b'); coll(c); return c
# duvets (x along the bed; pillow at -x)
def duvet(name,seed,crump,rot,off,sx=1.62,sy=1.34,fold=False):
    reset(); mattress(); bpy.ops.mesh.primitive_plane_add(size=6,location=(0,0,-.34)); coll(bpy.context.object); o=grid(38,32,sx,sy,.10+crump*3,seed,crump,rot,off); sim(o,75,stiff=10,bend=1.2); out(name,o,dec=.5,thick=.012,sm=3)
duvet('yorgan1',1,0.004,.02,(.13,.02)); duvet('yorgan2',2,.028,.07,(.14,.03)); duvet('yorgan3',7,.034,-.10,(.20,-.05),1.5,1.3)
import sys; sys.exit()
def pillow(name,seed,sx=.62,sy=.40,p=6):
    reset(); bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(sy,sx,.02); bpy.ops.object.transform_apply(scale=True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=16); bpy.ops.object.mode_set(mode='OBJECT'); o.location=(0,0,.2); r=random.Random(seed)
    for v in o.data.vertices: v.co.z+=r.uniform(-.002,.002)
    bpy.ops.mesh.primitive_plane_add(size=3); coll(bpy.context.object,30); sim(o,45,stiff=20,bend=.3,mass=.3,pressure=p,selfc=False); out(name,o,dec=.5,sm=1)
pillow('yastik1',1); pillow('yastik2',5,p=4.5)
# folded blanket: stacked rounded layers (procedural), jacket on hook: cloth pinned
def jacket(name):
    reset(); o=grid(26,34,.62,.95,0,3,.02); 
    for v in o.data.vertices: x,y,z=v.co; v.co=(x,-.09-.10*math.cos(x*4.2)+z*.3,y)
    bpy.ops.mesh.primitive_plane_add(size=4,location=(0,0,0),rotation=(math.pi/2,0,0)); coll(bpy.context.object); g=o.vertex_groups.new(name='p'); g.add([v.index for v in o.data.vertices if v.co.z>.44 and abs(v.co.x)<.05],1,'ADD')
    bpy.context.view_layer.objects.active=o; m=o.modifiers.new('cl','CLOTH'); s=m.settings; s.quality=6; s.vertex_group_mass='p'; s.tension_stiffness=s.compression_stiffness=14; s.bending_stiffness=1.5; m.collision_settings.use_self_collision=True; m.collision_settings.self_distance_min=.01; m.point_cache.frame_end=50; sc=bpy.context.scene; sc.frame_end=50
    for f in range(1,51): sc.frame_set(f)
    out(name,o,thick=.018,sm=2)
jacket('ceket')
