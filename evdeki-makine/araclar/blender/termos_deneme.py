import bpy, math
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mat(n,c,metal=0,rough=.3,emit=0,alpha=1,trans=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*c,1); b.inputs["Metallic"].default_value=metal; b.inputs["Roughness"].default_value=rough
    if emit: b.inputs["Emission Color"].default_value=(*c,1); b.inputs["Emission Strength"].default_value=emit
    b.inputs["Alpha"].default_value=alpha; b.inputs["Transmission Weight"].default_value=trans
    return m
def cyl(r,d,z,name,m):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=d,location=(0,0,z)); o=bpy.context.object; o.name=name; o.data.materials.append(m)
    bpy.ops.object.shade_smooth(); return o
celik=mat("celik",(.8,.82,.85),metal=1,rough=.25)
cam=mat("cam",(.75,.85,1),rough=.05,trans=1)
cay=mat("cay",(1,.35,.05),emit=3)
vakum=mat("vakum",(.15,.4,1),emit=.6)
kapak=mat("kapak",(.05,.05,.07),rough=.5)
dis=cyl(1.0,4,0,"dis",celik); ic_bos=cyl(.92,3.9,.05,"b1",celik)
cam_dis=cyl(.75,3.6,0,"camdis",cam); cam_ic=cyl(.68,3.5,.05,"b2",cam)
cay_o=cyl(.66,2.8,-.3,"cay",cay)
boslukv=cyl(.9,3.7,0,"vakum",vakum); bv_ic=cyl(.76,3.8,0,"b3",vakum)
kap=cyl(.85,.6,2.3,"kapak",kapak)
def fark(a,b):
    md=a.modifiers.new("f","BOOLEAN"); md.object=b; md.operation="DIFFERENCE"; b.hide_render=True
fark(dis,ic_bos); fark(cam_dis,cam_ic); fark(boslukv,bv_ic)
# ceyrek kesit
bpy.ops.mesh.primitive_cube_add(size=1,location=(1.5,-1.5,0)); kes=bpy.context.object; kes.scale=(3,3,6); kes.hide_render=True
for o in (dis,cam_dis,cay_o,boslukv,kap): fark(o,kes)
vakum.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=.25; vakum.blend_method="BLEND" if hasattr(vakum,"blend_method") else None
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.01,.02,.06,1)
bpy.ops.object.light_add(type="AREA",location=(3,-4,5)); l=bpy.context.object; l.data.energy=900; l.data.size=4; l.rotation_euler=(math.radians(50),0,math.radians(35))
bpy.ops.object.light_add(type="AREA",location=(-4,2,3)); l2=bpy.context.object; l2.data.energy=300; l2.data.color=(.4,.6,1); l2.rotation_euler=(math.radians(60),0,math.radians(-120))
bpy.ops.object.camera_add(location=(5.5,-6.5,2.2)); c=bpy.context.object; sc.camera=c
tr=c.constraints.new("TRACK_TO"); bpy.ops.object.empty_add(location=(0,0,.1)); tr.target=bpy.context.object
c.data.lens=55
sc.render.engine="CYCLES"; sc.cycles.samples=48; sc.cycles.device="CPU"
sc.render.resolution_x=720; sc.render.resolution_y=1280
sc.render.filepath="" + __import__("sys").argv[-1] + ""
bpy.ops.render.render(write_still=True)
