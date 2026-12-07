import bpy, sys, math
from mathutils import Vector
a=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
glb, out, kesik = a[0], a[1], a[2]=="1"
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=glb)
obs=[o for o in sc.objects if o.type=="MESH"]
# ölçek ve konum: yükseklik 2.5, taban z=0
import mathutils
mn=Vector((1e9,)*3); mx=Vector((-1e9,)*3)
for o in obs:
    for c in o.bound_box:
        w=o.matrix_world@Vector(c); mn=Vector(map(min,mn,w)); mx=Vector(map(max,mx,w))
s=2.5/(mx.z-mn.z)
for o in sc.objects:
    if o.parent is None:
        o.scale*=s; o.location=(o.location-Vector(((mn.x+mx.x)/2,(mn.y+mx.y)/2,mn.z)))*s
print("boyut",mx-mn)
if kesik:
    bpy.ops.mesh.primitive_cube_add(size=1,location=(2.5,-2.5,1.0)); k=bpy.context.object; k.scale=(5,5,6); k.hide_render=True
    for o in obs:
        m=o.modifiers.new("kes","BOOLEAN"); m.object=k; m.operation="DIFFERENCE"; m.solver="EXACT"
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(0.004,0.009,0.028,1)
def isik(k,h,g,b,r=(1,1,1)):
    bpy.ops.object.light_add(type="AREA",location=k); l=bpy.context.object; l.data.energy=g; l.data.size=b; l.data.color=r
    l.rotation_euler=(Vector(h)-Vector(k)).to_track_quat("-Z","Y").to_euler()
isik((4,-4.5,4.5),(0,0,1.2),650,3,(1,.96,.92)); isik((-4,-3.5,5),(0,0,.8),180,4,(.55,.7,1)); isik((-1.5,4,3.5),(0,0,1.4),520,1.5,(.35,.55,1))
bpy.ops.mesh.primitive_plane_add(size=600,location=(0,0,0))
bpy.ops.object.empty_add(location=(0,0,1.2)); h=bpy.context.object
for ang in (0,):
    bpy.ops.object.camera_add(location=(4.8,-5.4,2.9)); c=bpy.context.object; sc.camera=c; t=c.constraints.new("TRACK_TO"); t.target=h; c.data.lens=42
sc.render.engine="CYCLES"; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.render.resolution_x=540; sc.render.resolution_y=960
sc.view_settings.view_transform="AgX"
sc.render.filepath=out; bpy.ops.render.render(write_still=True)
