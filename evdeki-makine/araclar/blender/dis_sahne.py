"""Cihazın DIŞ görünüş sahnesi: yapay zekâ ile üretilmiş GLB modeli (TRELLIS) mutfak ortamında çizer.
İç kesit sahneleri cihaz betiğinde (ör. isitici_sahne.py) kalır; bu betik yalnız açılış/kapanış gibi dış kareler içindir.
Kullanım: <bpyenv>/bin/python dis_sahne.py <model.glb> <cikti.png> <genislik> <yukseklik> <ornek> [--don DERECE] [--buhar] [--kamera dis|yakin] [--anim KARE]
"""
import bpy, math, sys, random
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
def bayrak(ad, varsayilan=None, deger=True):
    if ad not in a: return varsayilan
    i = a.index(ad); return a[i + 1] if deger else True
GLB, CIKTI, W, H, ORNEK = a[0], a[1], int(a[2]), int(a[3]), int(a[4])
DON = float(bayrak("--don", "0")); BUHAR = bayrak("--buhar", False, False); KAMERA = bayrak("--kamera", "dis")
ANIM = int(bayrak("--anim", "0"))
YUKSEK = 2.45
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
random.seed(5)


def malzeme(ad, renk, metal=0.0, puruz=0.3, isik=0.0, isik_renk=None, alfa=1.0, kaplama=0.0):
    m = bpy.data.materials.new(ad); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*renk, 1); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = puruz; b.inputs["Alpha"].default_value = alfa; b.inputs["Coat Weight"].default_value = kaplama
    if isik:
        b.inputs["Emission Color"].default_value = (*(isik_renk or renk), 1); b.inputs["Emission Strength"].default_value = isik
    return m


def fayans(m, r1, r2, olcek=6.0):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = olcek; br.inputs["Color1"].default_value = (*r1, 1); br.inputs["Color2"].default_value = (*r2, 1)
    br.inputs["Mortar"].default_value = (0.01, 0.012, 0.02, 1); br.inputs["Mortar Size"].default_value = 0.01; br.offset = 0.0
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"]); return m


def ahsap(m, r1, r2):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.6, 8.0, 1.0)
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 3.0; wv.inputs["Distortion"].default_value = 6.0
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*r1, 1); cr.color_ramp.elements[1].color = (*r2, 1)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], wv.inputs["Vector"])
    nt.links.new(wv.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs["Color"], b.inputs["Base Color"]); return m


# model: içe al, tabanı z=0'a, yüksekliği YUKSEK'e getir, z etrafında DON derece çevir
bpy.ops.import_scene.gltf(filepath=GLB)
kok = [o for o in sc.objects if o.parent is None]
bpy.ops.object.empty_add(location=(0, 0, 0)); tut = bpy.context.object
for o in kok: o.parent = tut
bpy.context.view_layer.update()
mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
for o in sc.objects:
    if o.type == "MESH":
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
s = YUKSEK / (mx.z - mn.z)
tut.scale = (s, s, s); tut.location = (-(mn.x + mx.x) / 2 * s, -(mn.y + mx.y) / 2 * s, -mn.z * s)
tut.rotation_euler = (0, 0, math.radians(DON))

# mutfak
zemin_m = malzeme("zemin", (0.012, 0.022, 0.06), puruz=0.38)
duvar_m = fayans(malzeme("duvar", (0.1, 0.13, 0.2), puruz=0.25), (0.07, 0.09, 0.15), (0.09, 0.11, 0.18))
tezgah_m = ahsap(malzeme("tezgah", (0.2, 0.12, 0.07), puruz=0.35, kaplama=0.4), (0.07, 0.04, 0.025), (0.16, 0.09, 0.05))
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, -0.06)); bpy.context.object.data.materials.append(zemin_m)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.9, -0.033)); t = bpy.context.object; t.scale = (12, 6.2, 0.055); t.data.materials.append(tezgah_m)
bpy.ops.mesh.primitive_plane_add(size=1, location=(-1.0, 2.2, 3.0)); wl = bpy.context.object
wl.scale = (14, 7, 1); wl.rotation_euler = (math.radians(90), 0, 0); wl.data.materials.append(duvar_m)

# buhar: kapağın üstünden yükselen yumuşak bulut (canlandırılabilir)
buhar_m = malzeme("buhar", (1, 1, 1), puruz=0.5, isik=1.8, isik_renk=(1.0, 0.95, 0.88), alfa=0.35)
buharlar = []
if BUHAR:
    for _ in range(45):
        h = random.random()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05 + 0.11 * h, location=(random.uniform(-0.08, 0.08) * (1 + 3 * h), random.uniform(-0.08, 0.08) * (1 + 3 * h), YUKSEK + 0.05 + h * 0.75), segments=24, ring_count=12)
        o = bpy.context.object; o.data.materials.append(buhar_m); bpy.ops.object.shade_smooth(); buharlar.append((o, o.location.copy(), h))

# ışık, dünya, kamera
dunya = bpy.data.worlds.new("dunya"); sc.world = dunya; dunya.use_nodes = True
dunya.node_tree.nodes["Background"].inputs[0].default_value = (0.004, 0.009, 0.028, 1)
def isik(k, h, g, b, r=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=k); l = bpy.context.object
    l.data.energy = g; l.data.size = b; l.data.color = r; l.rotation_euler = (Vector(h) - Vector(k)).to_track_quat("-Z", "Y").to_euler()
isik((4.0, -4.5, 4.5), (0, 0, 1.2), 650, 3.0, (1.0, 0.96, 0.92)); isik((-4.0, -3.5, 5.0), (0, 0, 0.8), 180, 4.0, (0.55, 0.7, 1.0))
isik((-1.5, 4.0, 3.5), (0, 0, 1.4), 520, 1.5, (0.35, 0.55, 1.0)); isik((0.5, 0.5, 6.0), (0, 0, 1.0), 120, 2.0, (1.0, 0.85, 0.7))
kp, hp, lens = {"dis": ((4.8, -5.4, 2.9), (0.1, 0, 1.65), 40), "yakin": ((3.2, -3.6, 2.6), (0.05, 0, 1.6), 42)}[KAMERA]
bpy.ops.object.empty_add(location=hp); hd = bpy.context.object
bpy.ops.object.camera_add(location=kp); kam = bpy.context.object; sc.camera = kam
kam.constraints.new("TRACK_TO").target = hd; kam.data.lens = lens
kam.data.dof.use_dof = True; kam.data.dof.focus_object = hd; kam.data.dof.aperture_fstop = 4.0

if ANIM:
    sc.frame_start, sc.frame_end = 1, ANIM
    v = Vector(hp) - Vector(kp)
    kam.location = Vector(kp); kam.keyframe_insert("location", frame=1)
    kam.location = Vector(kp) + v * 0.22; kam.keyframe_insert("location", frame=ANIM)
    for f in range(1, ANIM + 1):
        u = (f - 1) / ANIM
        for o, p0, h in buharlar:
            hh = (h + u * 1.2) % 1.0
            o.location = (p0.x * (1 + 3 * hh) / (1 + 3 * h), p0.y * (1 + 3 * hh) / (1 + 3 * h), YUKSEK + 0.05 + hh * 0.75)
            o.scale = ((0.05 + 0.11 * hh) / (0.05 + 0.11 * h),) * 3
            o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)

sc.render.engine = "CYCLES"; sc.cycles.samples = ORNEK; sc.cycles.use_denoising = True
sc.render.resolution_x = W; sc.render.resolution_y = H
try:
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
if ANIM:
    sc.render.filepath = CIKTI + "_"; bpy.ops.render.render(animation=True)
else:
    sc.render.filepath = CIKTI; bpy.ops.render.render(write_still=True)
print("tamam", CIKTI)
