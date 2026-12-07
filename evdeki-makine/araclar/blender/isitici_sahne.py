"""Su ısıtıcı sahneleri (em2) — klasik elektrikli su ısıtıcının çeyrek kesiti.
Kullanım: <bpyenv>/bin/python isitici_sahne.py <sahne> <cikti> [genislik yukseklik ornek] [--anim KARE]
  --anim KARE: s1 için KARE sayıda PNG (cikti klasör/onek: cikti_0001.png …) — buhar kanaldan akar, kabarcıklar yükselir, kamera hafif ilerler.
Sahneler: s1 s2 s3 s4 s5 s6 s7 s8
Kesit: x>0, y<0 çeyreği yok (kamera +x,-y'den bakar). Sap +x tarafında, y=0 düzleminde ortalı → kesitte sapın içi (buhar kanalı, disk) görünür.
"""
import bpy, bmesh, math, sys, random
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
ANIM = 0
if "--anim" in args:
    i = args.index("--anim"); ANIM = int(args[i + 1]); args = args[:i] + args[i + 2:]
SAHNE, CIKTI = args[0], args[1]
W = int(args[2]) if len(args) > 2 else 1080
H = int(args[3]) if len(args) > 3 else 1920
ORNEK = int(args[4]) if len(args) > 4 else 80
ACI = 360 if SAHNE == "s8" else 270
KAPALI = SAHNE == "s5"                 # disk şıklamış, düğme atmış, eleman sönük
BOS = SAHNE == "s6"                    # su neredeyse bitmiş
AZ = SAHNE == "s7"                     # az su
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
random.seed(11)


def malzeme(ad, renk, metal=0.0, puruz=0.3, isik=0.0, isik_renk=None, gecis=0.0, alfa=1.0, kaplama=0.0, ior=1.45):
    m = bpy.data.materials.new(ad); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*renk, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = puruz
    b.inputs["Transmission Weight"].default_value = gecis
    b.inputs["IOR"].default_value = ior
    b.inputs["Alpha"].default_value = alfa
    b.inputs["Coat Weight"].default_value = kaplama
    if isik:
        b.inputs["Emission Color"].default_value = (*(isik_renk or renk), 1)
        b.inputs["Emission Strength"].default_value = isik
    return m


def dondur(ad, profil, mlz, aci=None, adim=96):
    aci = ACI if aci is None else aci
    me = bpy.data.meshes.new(ad); bm = bmesh.new()
    vs = [bm.verts.new((r, 0, z)) for r, z in profil]
    f = bm.faces.new(vs)
    bmesh.ops.spin(bm, geom=[f] + vs + list(f.edges), cent=(0, 0, 0), axis=(0, 0, 1),
                   angle=math.radians(aci), steps=adim, use_duplicate=False)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(ad, me); sc.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    me.materials.append(mlz)
    return o


def duvar(dis, ic):
    return dis + list(reversed(ic))


def kutu(ad, x0, x1, y0, y1, z0, z1, mlz):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    o = bpy.context.object; o.name = ad; o.scale = (x1 - x0, y1 - y0, z1 - z0)
    o.data.materials.append(mlz); return o


def kes(o):
    """x>0, y<0 çeyreğini boolean ile çıkar (dondur ile yapılamayan parçalar için)."""
    if ACI == 360: return
    if "kesici" not in bpy.data.objects:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(2.5, -2.5, 1.0)); k = bpy.context.object
        k.name = "kesici"; k.scale = (5, 5, 6); k.hide_render = True; k.hide_viewport = True
    md = o.modifiers.new("kes", "BOOLEAN"); md.object = bpy.data.objects["kesici"]; md.operation = "DIFFERENCE"


def boru(ad, noktalar, r, mlz):
    cu = bpy.data.curves.new(ad, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 6
    sp = cu.splines.new("POLY"); sp.points.add(len(noktalar) - 1)
    for p, (x, y, z) in zip(sp.points, noktalar): p.co = (x, y, z, 1)
    o = bpy.data.objects.new(ad, cu); sc.collection.objects.link(o); o.data.materials.append(mlz)
    return o


# ---------------- malzemeler
govde_m = malzeme("govde", (0.8, 0.82, 0.86), metal=1, puruz=0.35)
plastik = malzeme("plastik", (0.03, 0.035, 0.045), puruz=0.45, kaplama=0.3)
plastik_ic = malzeme("plastik_ic", (0.12, 0.13, 0.16), puruz=0.6)
su_m = malzeme("su", (0.25, 0.6, 1.0), puruz=0.05, gecis=0.6, ior=1.33, isik=0.9, isik_renk=(0.25, 0.6, 1.0))
kabarcik_m = malzeme("kabarcik", (1, 1, 1), puruz=0.05, isik=1.2, isik_renk=(0.85, 0.95, 1.0))
buhar_m = malzeme("buhar", (1, 1, 1), puruz=0.3, isik=3.0, isik_renk=(1.0, 0.92, 0.8), alfa=0.85)
eleman_on = malzeme("eleman_on", (1.0, 0.3, 0.03), puruz=0.4, isik=6.0, isik_renk=(1.0, 0.35, 0.04))
eleman_kizgin = malzeme("eleman_kizgin", (1.0, 0.12, 0.02), puruz=0.4, isik=9.0, isik_renk=(1.0, 0.15, 0.02))
eleman_off = malzeme("eleman_off", (0.15, 0.08, 0.06), metal=0.6, puruz=0.5)
bakir = malzeme("bakir", (0.95, 0.5, 0.3), metal=1, puruz=0.25)
celik = malzeme("celik", (0.75, 0.78, 0.82), metal=1, puruz=0.2)
disk_isik = malzeme("disk_isik", (1.0, 0.75, 0.3), metal=0.5, puruz=0.3, isik=2.5, isik_renk=(1.0, 0.7, 0.25))
kanal_m = malzeme("kanal", (0.85, 0.92, 1.0), puruz=0.05, gecis=1.0, ior=1.2)
ok_m = malzeme("ok", (1.0, 0.92, 0.75), puruz=0.4, isik=2.0, isik_renk=(1.0, 0.9, 0.7))
ok_tur = malzeme("ok_tur", (1.0, 0.3, 0.03), puruz=0.4, isik=2.2, isik_renk=(1.0, 0.32, 0.03))
zemin_m = malzeme("zemin", (0.012, 0.022, 0.06), puruz=0.38)

# ---------------- ölçüler (birim ≈ 10 cm)
R0, R1, Z0, Z1, K = 0.78, 0.66, 0.30, 2.15, 0.04   # gövde alt/üst yarıçap, alt/üst kot, duvar
def rz(z):  # gövde iç yarıçapı z'de
    return R0 + (R1 - R0) * (z - Z0) / (Z1 - Z0)
# taban (güç tabanı) ve gövde
dondur("guc_tabani", [(0, 0.0), (R0 + 0.06, 0.0), (R0 + 0.08, 0.06), (R0 + 0.02, 0.12), (0, 0.12)], plastik)
dondur("alt_govde", [(0, 0.12), (R0 + 0.02, 0.12), (R0 + 0.02, Z0), (0, Z0)], plastik)
dis = [(R0, Z0), (R1, Z1), (R1 + 0.03, Z1 + 0.05)]
ic = [(R0 - K, Z0 + 0.06), (R1 - K, Z1), (R1 - K + 0.03, Z1 + 0.05)]
dondur("govde", duvar(dis, ic), govde_m)
dondur("taban_plaka", [(0, Z0), (R0 - K, Z0), (R0 - K, Z0 + 0.06), (0, Z0 + 0.06)], celik)
# ısıtıcı eleman: taban plakasının altında halka
el_m = eleman_off if KAPALI else (eleman_kizgin if BOS else eleman_on)
for i, r in enumerate((0.25, 0.42, 0.58)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.028, location=(0, 0, Z0 - 0.04))
    t = bpy.context.object; t.data.materials.append(el_m); kes(t)
# su
ZS = 0.55 if BOS else (0.85 if AZ else 1.55)
dondur("su", [(0, Z0 + 0.065), (rz(Z0) - K - 0.005, Z0 + 0.065), (rz(ZS) - K - 0.005, ZS), (0, ZS)], su_m)
# kapak
dondur("kapak", [(0, Z1 + 0.05), (R1 + 0.04, Z1 + 0.05), (R1 + 0.02, Z1 + 0.14), (0.25, Z1 + 0.20), (0.0, Z1 + 0.20)], plastik)
dondur("kapak_topuz", [(0, Z1 + 0.20), (0.12, Z1 + 0.20), (0.10, Z1 + 0.30), (0, Z1 + 0.30)], plastik)
# ağız (-x tarafı, basit)
bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.16, radius2=0.06, depth=0.35, location=(-R1 - 0.12, 0.25, Z1 - 0.05))
a = bpy.context.object; a.rotation_euler = (0, math.radians(-60), 0); a.data.materials.append(govde_m)
# sap (+x tarafı, y=0'da ortalı; kesitte içi görünür)
SX0, SX1, SY = R0 + 0.05, R0 + 0.30, 0.12
for o in (kutu("sap_dis", SX1 - 0.05, SX1, -SY, SY, Z0 + 0.1, Z1 - 0.1, plastik),
          kutu("sap_ust", rz(Z1 - 0.15) - 0.02, SX1, -SY, SY, Z1 - 0.22, Z1 - 0.08, plastik),
          kutu("sap_alt", R0 - 0.02, SX1, -SY, SY, Z0 - 0.05, Z0 + 0.16, plastik),
          kutu("sap_arka", SX1 - 0.05, SX1 + 0.01, -SY, SY, Z0 - 0.05, Z1 - 0.08, plastik_ic)):
    kes(o)
# buhar kanalı: suyun üst bölgesinden sapın üstüne, sapın içinden aşağı diske
KX = SX1 - 0.12
kanal = [(rz(Z1 - 0.25) - 0.08, 0.0, Z1 - 0.25), (rz(Z1 - 0.15), 0.0, Z1 - 0.15), (KX, 0.0, Z1 - 0.15), (KX, 0.0, Z0 + 0.22)]
boru("kanal", kanal, 0.05, kanal_m)
# bimetal disk (iki katman) + düğme kolu
DZ = Z0 + 0.13; isik_disk = SAHNE in ("s1", "s3")
yon = -1 if KAPALI else 1   # kubbe yönü: kapalıda ters
for mlz, dz in (((disk_isik if isik_disk else bakir), 0.014), (celik, -0.014)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(KX, 0.0, DZ + dz), segments=32, ring_count=16)
    d = bpy.context.object; d.scale = (1, 1, 0.22 * yon); d.data.materials.append(mlz)
kol_z = DZ - 0.06 if not KAPALI else DZ - 0.10
kutu("kol", KX - 0.02, SX1 + 0.08, -0.03, 0.03, kol_z - 0.02, kol_z + 0.02, celik)
kutu("dugme", SX1 - 0.02, SX1 + 0.10, -0.05, 0.05, Z0 + (0.02 if KAPALI else -0.04), Z0 + (0.12 if KAPALI else 0.06), malzeme("dugme", (0.9, 0.3, 0.05), puruz=0.4, isik=(0 if KAPALI else 1.5), isik_renk=(1.0, 0.4, 0.05)))


# ---------------- oklar, parçacıklar
def ok(bas, son, mlz=None, kalin=0.035):
    bas, son = Vector(bas), Vector(son); v = son - bas; L = v.length; uc = min(0.16, L * 0.4)
    q = v.to_track_quat("Z", "Y")
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=kalin, depth=L - uc, location=bas + v.normalized() * (L - uc) / 2)
    g = bpy.context.object; g.rotation_euler = q.to_euler(); g.data.materials.append(mlz or ok_m)
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=kalin * 2.6, depth=uc, location=son - v.normalized() * uc / 2)
    u = bpy.context.object; u.rotation_euler = q.to_euler(); u.data.materials.append(mlz or ok_m)


def kure(p, r, mlz):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=p, segments=12, ring_count=6)
    o = bpy.context.object; o.data.materials.append(mlz); return o


def yol_nokta(t):   # kanal üzerinde 0..1 parametre
    seg = [Vector(p) for p in kanal]; L = [(seg[i + 1] - seg[i]).length for i in range(len(seg) - 1)]
    d = t * sum(L)
    for i, l in enumerate(L):
        if d <= l: return seg[i] + (seg[i + 1] - seg[i]) * (d / l)
        d -= l
    return seg[-1]


KAYNIYOR = SAHNE in ("s1", "s2", "s3", "s6")
kabarciklar, buharlar = [], []
if KAYNIYOR:
    for _ in range(45 if not BOS else 12):   # kabarcıklar (kesit yüzünün önünde, y<0, x>0 bölgesinde değil: kesit düzlemine yakın)
        r = random.uniform(0.05, rz(Z0) - 0.12); a = random.uniform(math.radians(95), math.radians(355))
        p = Vector((r * math.cos(a), r * math.sin(a), random.uniform(Z0 + 0.1, ZS - 0.03)))
        if p.x > 0 and p.y < 0: p.y = 0.02
        kabarciklar.append((kure(p, random.uniform(0.015, 0.04), kabarcik_m), p.copy()))
if SAHNE in ("s1", "s3", "s6"):
    for k in range(9):   # kanalda buhar taneleri
        t = k / 9
        buharlar.append((kure(yol_nokta(t), 0.038, buhar_m), t))
if SAHNE == "s3":
    ok((KX + 0.0, -0.05, Z1 - 0.25), (KX + 0.0, -0.05, DZ + 0.35), kalin=0.03)
if SAHNE == "s4":
    ok((KX - 0.1, -0.06, DZ + 0.05), (KX - 0.32, -0.06, DZ + 0.05), mlz=ok_tur, kalin=0.022)
    ok((KX + 0.1, -0.06, DZ + 0.05), (KX + 0.32, -0.06, DZ + 0.05), mlz=ok_tur, kalin=0.022)
if SAHNE == "s6":
    for _ in range(30):
        kure((random.uniform(-0.4, 0.4), random.uniform(-0.3, 0.3), random.uniform(Z1 + 0.35, Z1 + 1.4)), random.uniform(0.04, 0.09), buhar_m)
if SAHNE == "s7":
    ok((0.0, -0.05, Z0 - 0.25), (0.0, -0.05, Z0 - 0.08), mlz=ok_tur, kalin=0.02)

# animasyon: buhar kanal boyunca akar, kabarcıklar yükselir
if ANIM:
    sc.frame_start, sc.frame_end = 1, ANIM
    for f in range(1, ANIM + 1):
        u = (f - 1) / ANIM
        for o, t0 in buharlar:
            o.location = yol_nokta((t0 + u * 1.5) % 1.0); o.keyframe_insert("location", frame=f)
        for o, p0 in kabarciklar:
            z = Z0 + 0.1 + ((p0.z - Z0 - 0.1) + u * 0.9) % max(ZS - Z0 - 0.13, 0.1)
            o.location = (p0.x, p0.y, z); o.keyframe_insert("location", frame=f)

# ---------------- sahne: zemin, ışık, dünya
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, -0.005)); bpy.context.object.data.materials.append(zemin_m)
dunya = bpy.data.worlds.new("dunya"); sc.world = dunya; dunya.use_nodes = True
dunya.node_tree.nodes["Background"].inputs[0].default_value = (0.004, 0.009, 0.028, 1)
def isik(ad, konum, hedef, guc, boyut, renk=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=konum); l = bpy.context.object; l.name = ad
    l.data.energy = guc; l.data.size = boyut; l.data.color = renk
    l.rotation_euler = (Vector(hedef) - Vector(konum)).to_track_quat("-Z", "Y").to_euler()
isik("ana", (4.0, -4.5, 4.5), (0, 0, 1.2), 650, 3.0, (1.0, 0.96, 0.92))
isik("dolgu", (-4.0, -3.5, 5.0), (0, 0, 0.8), 180, 4.0, (0.55, 0.7, 1.0))
isik("arka_kenar", (-1.5, 4.0, 3.5), (0, 0, 1.4), 520, 1.5, (0.35, 0.55, 1.0))
isik("ust", (0.5, 0.5, 6.0), (0, 0, 1.0), 120, 2.0, (1.0, 0.85, 0.7))

KAMERA = {  # (konum, hedef, lens)
    "s1": ((4.2, -4.6, 2.7), (0.35, 0, 1.2), 46),
    "s2": ((2.6, -2.4, 2.4), (SX1 - 0.15, 0, Z1 - 0.35), 50),
    "s3": ((3.4, -3.6, 1.9), (KX, 0, 1.15), 44),
    "s4": ((1.6, -1.5, 0.7), (KX, 0, DZ), 60),
    "s5": ((1.9, -1.8, 0.9), (KX - 0.2, 0, DZ + 0.05), 50),
    "s6": ((4.6, -5.2, 3.3), (0.15, 0, 1.5), 42),
    "s7": ((4.6, -5.2, 2.6), (0.15, 0, 1.0), 46),
    "s8": ((4.6, -5.2, 2.9), (0.1, 0, 1.25), 46),
}
kp, hp, LENS = KAMERA[SAHNE]
bpy.ops.object.empty_add(location=hp); hedef = bpy.context.object
bpy.ops.object.camera_add(location=kp); kam = bpy.context.object; sc.camera = kam
t = kam.constraints.new("TRACK_TO"); t.target = hedef
kam.data.lens = LENS
if ANIM:  # kamera hafif ilerler
    v = Vector(hp) - Vector(kp)
    kam.location = Vector(kp); kam.keyframe_insert("location", frame=1)
    kam.location = Vector(kp) + v * 0.12; kam.keyframe_insert("location", frame=ANIM)

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = ORNEK; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 10; sc.cycles.transmission_bounces = 10; sc.cycles.glossy_bounces = 6
sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100
try:
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
if ANIM:
    sc.render.filepath = CIKTI + "_"; sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(animation=True)
else:
    sc.render.filepath = CIKTI
    bpy.ops.render.render(write_still=True)
print("tamam", CIKTI)
