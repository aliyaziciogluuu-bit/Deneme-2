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
KAPALI = SAHNE == "s5" and "--anim" not in sys.argv   # disk şıklamış, düğme atmış, eleman sönük (animasyonda açık başlar, şıklar)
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


def fircala(m, olcek=(1.0, 1.0, 60.0), guc=0.18):
    """Fırçalanmış metal: pürüzlülüğe tek yönde gerilmiş gürültü."""
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = olcek
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 40.0; nz.inputs["Detail"].default_value = 8.0
    cr = nt.nodes.new("ShaderNodeMapRange"); cr.inputs["To Min"].default_value = max(b.inputs["Roughness"].default_value - guc, 0.02)
    cr.inputs["To Max"].default_value = b.inputs["Roughness"].default_value + guc
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], cr.inputs["Value"]); nt.links.new(cr.outputs["Result"], b.inputs["Roughness"])
    return m


def fayans(m, renk1, renk2, olcek=6.0):
    """Duvar fayansı: tuğla dokusu (derz koyu)."""
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    br = nt.nodes.new("ShaderNodeTexBrick"); br.inputs["Scale"].default_value = olcek
    br.inputs["Color1"].default_value = (*renk1, 1); br.inputs["Color2"].default_value = (*renk2, 1)
    br.inputs["Mortar"].default_value = (0.01, 0.012, 0.02, 1); br.inputs["Mortar Size"].default_value = 0.01
    br.offset = 0.0; br.squash = 1.0
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    return m


def ahsap(m, renk1, renk2):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.6, 8.0, 1.0)
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 3.0; wv.inputs["Distortion"].default_value = 6.0; wv.inputs["Detail"].default_value = 4.0
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*renk1, 1); cr.color_ramp.elements[1].color = (*renk2, 1)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], wv.inputs["Vector"])
    nt.links.new(wv.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs["Color"], b.inputs["Base Color"])
    return m


# ---------------- malzemeler
govde_m = fircala(malzeme("govde", (0.8, 0.82, 0.86), metal=1, puruz=0.3))
plastik = malzeme("plastik", (0.03, 0.035, 0.045), puruz=0.45, kaplama=0.3)
plastik_ic = malzeme("plastik_ic", (0.12, 0.13, 0.16), puruz=0.6)
su_m = malzeme("su", (0.08, 0.35, 0.95), puruz=0.05, gecis=0.25, ior=1.33, isik=0.8, isik_renk=(0.1, 0.4, 1.0))
su_yuzey = malzeme("su_yuzey", (0.6, 0.85, 1.0), puruz=0.1, isik=3.0, isik_renk=(0.6, 0.85, 1.0))
kabarcik_m = malzeme("kabarcik", (1, 1, 1), puruz=0.05, isik=1.2, isik_renk=(0.85, 0.95, 1.0))
buhar_m = malzeme("buhar", (1, 1, 1), puruz=0.5, isik=2.2, isik_renk=(1.0, 0.95, 0.88), alfa=0.6)
eleman_on = malzeme("eleman_on", (1.0, 0.3, 0.03), puruz=0.4, isik=12.0, isik_renk=(1.0, 0.35, 0.04))
eleman_kizgin = malzeme("eleman_kizgin", (1.0, 0.08, 0.02), puruz=0.4, isik=18.0, isik_renk=(1.0, 0.15, 0.02))
eleman_off = malzeme("eleman_off", (0.15, 0.08, 0.06), metal=0.6, puruz=0.5)
bakir = malzeme("bakir", (0.95, 0.5, 0.3), metal=1, puruz=0.25)
celik = fircala(malzeme("celik", (0.75, 0.78, 0.82), metal=1, puruz=0.22), guc=0.12)
celik_mavi = malzeme("celik_mavi", (0.45, 0.6, 0.85), metal=0.9, puruz=0.25)
ok_mavi = malzeme("ok_mavi", (0.4, 0.65, 1.0), puruz=0.4, isik=2.0, isik_renk=(0.4, 0.65, 1.0))
disk_isik = malzeme("disk_isik", (1.0, 0.75, 0.3), metal=0.5, puruz=0.3, isik=2.5, isik_renk=(1.0, 0.7, 0.25))
kanal_m = malzeme("kanal", (0.85, 0.92, 1.0), puruz=0.05, gecis=1.0, ior=1.2)
ok_m = malzeme("ok", (1.0, 0.92, 0.75), puruz=0.4, isik=2.0, isik_renk=(1.0, 0.9, 0.7))
ok_tur = malzeme("ok_tur", (1.0, 0.3, 0.03), puruz=0.4, isik=2.2, isik_renk=(1.0, 0.32, 0.03))
zemin_m = malzeme("zemin", (0.012, 0.022, 0.06), puruz=0.38)
duvar_m = fayans(malzeme("duvar", (0.1, 0.13, 0.2), puruz=0.25), (0.07, 0.09, 0.15), (0.09, 0.11, 0.18))
tezgah_m = ahsap(malzeme("tezgah", (0.2, 0.12, 0.07), puruz=0.35, kaplama=0.4), (0.07, 0.04, 0.025), (0.16, 0.09, 0.05))
led_m = malzeme("led", (0.2, 0.6, 1.0), isik=8.0, isik_renk=(0.2, 0.6, 1.0))
lastik_m = malzeme("lastik", (0.02, 0.02, 0.02), puruz=0.8)
cam_pencere = malzeme("pencere", (0.4, 0.65, 1.0), puruz=0.05, gecis=0.7, ior=1.45, isik=0.3, isik_renk=(0.3, 0.6, 1.0))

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
_sp = [(r * math.cos(a), r * math.sin(a), Z0 - 0.045) for a, r in ((math.radians(d), 0.12 + 0.48 * d / 1080) for d in range(0, 1081, 6))]
_spt = boru("eleman", _sp, 0.03, el_m)
bpy.context.view_layer.objects.active = _spt; _spt.select_set(True); bpy.ops.object.convert(target="MESH"); kes(_spt)
# bağlantı pimi, kablo, lastik ayaklar
dondur("pim_alt", [(0, 0.12), (0.10, 0.12), (0.10, 0.20), (0.06, 0.24), (0, 0.24)], celik)
boru("kablo", [(-0.4, 0.75, 0.03), (-0.9, 1.0, 0.02), (-1.6, 1.3, 0.02), (-2.5, 1.5, 0.02)], 0.03, plastik)

# su
ZS = 0.55 if BOS else (0.85 if AZ else 1.55)
dondur("su", [(0, Z0 + 0.065), (rz(Z0) - K - 0.005, Z0 + 0.065), (rz(ZS) - K - 0.005, ZS), (0, ZS)], su_m)
dondur("su_yuzey", [(0, ZS), (rz(ZS) - K - 0.005, ZS), (rz(ZS) - K - 0.005, ZS + 0.012), (0, ZS + 0.012)], su_yuzey)
# kapak
dondur("kapak", [(0, Z1 + 0.05), (R1 + 0.04, Z1 + 0.05), (R1 + 0.02, Z1 + 0.14), (0.25, Z1 + 0.20), (0.0, Z1 + 0.20)], plastik)
dondur("kapak_topuz", [(0, Z1 + 0.20), (0.12, Z1 + 0.20), (0.10, Z1 + 0.30), (0, Z1 + 0.30)], plastik)
# ağız (-x tarafı, basit)
_az = math.radians(225); _ux, _uy = math.cos(_az), math.sin(_az)
bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.2, radius2=0.07, depth=0.45, location=((R1 + 0.12) * _ux, (R1 + 0.12) * _uy, Z1 - 0.12))
a = bpy.context.object; a.data.materials.append(govde_m)
a.rotation_euler = Vector((_ux, _uy, 0.9)).to_track_quat("Z", "Y").to_euler()
# sap (+x tarafı, y=0'da ortalı; kesitte içi görünür)
SX0, SX1, SY = R0 + 0.05, R0 + 0.30, 0.12
for o in (kutu("sap_dis", SX1 - 0.05, SX1, -SY, SY, Z0 + 0.1, Z1 - 0.1, plastik),
          kutu("sap_ust", rz(Z1 - 0.15) + 0.01, SX1, -SY, SY, Z1 - 0.24, Z1 - 0.10, plastik),
          kutu("sap_alt", R0 - 0.02, SX1, -SY, SY, Z0 - 0.05, Z0 + 0.16, plastik),
          kutu("sap_arka", SX1 - 0.05, SX1 + 0.01, -SY, SY, Z0 - 0.05, Z1 - 0.08, plastik_ic)):
    bv = o.modifiers.new("yuvarla", "BEVEL"); bv.width = 0.03; bv.segments = 4
    kes(o)
# kapak menteşesi (sap tarafında), su seviye penceresi (görünür ön-sol), düğmede LED
kutu("mentese", R1 - 0.05, R1 + 0.12, -0.08, 0.08, Z1 + 0.05, Z1 + 0.13, plastik)
for _i in range(9):   # seviye penceresi: dikey şerit + çentikler (yazısız)
    _z = Z0 + 0.25 + _i * 0.13; _a = math.radians(250); _r = rz(_z) + 0.004
    bpy.ops.mesh.primitive_cube_add(size=1, location=(_r * math.cos(_a), _r * math.sin(_a), _z))
    _o = bpy.context.object; _o.scale = (0.012, 0.09, 0.008); _o.rotation_euler = (0, 0, _a); _o.data.materials.append(plastik)
_a = math.radians(250); _r = rz(1.0) + 0.002
bpy.ops.mesh.primitive_cube_add(size=1, location=(_r * math.cos(_a), _r * math.sin(_a), (Z0 + 0.2 + Z1 - 0.3) / 2))
_o = bpy.context.object; _o.scale = (0.01, 0.07, Z1 - 0.3 - Z0 - 0.2); _o.rotation_euler = (0, 0, _a); _o.data.materials.append(cam_pencere)
# buhar kanalı: suyun üst bölgesinden sapın üstüne, sapın içinden aşağı diske
KX = SX1 - 0.12
kanal = [(rz(Z1 - 0.25) - 0.08, 0.0, Z1 - 0.25), (rz(Z1 - 0.15), 0.0, Z1 - 0.15), (KX, 0.0, Z1 - 0.15), (KX, 0.0, Z0 + 0.22)]
boru("kanal", kanal, 0.05, kanal_m)
# bimetal disk (iki katman) + düğme kolu
DZ = Z0 + 0.13; isik_disk = SAHNE in ("s1", "s3")
yon = -1 if KAPALI else 1   # kubbe yönü: kapalıda ters
disk_ler = []
for mlz, dz in (((disk_isik if isik_disk else bakir), 0.016), (celik_mavi, -0.016)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(KX, 0.0, DZ + dz - (0.05 if KAPALI else 0)), segments=64, ring_count=32)
    d = bpy.context.object; d.scale = (1, 1, (0.4 if KAPALI else 0.22) * yon); d.data.materials.append(mlz); bpy.ops.object.shade_smooth(); disk_ler.append(d)
kol_z = DZ - 0.06 if not KAPALI else DZ - 0.16
kol_o = kutu("kol", KX - 0.02, SX1 + 0.08, -0.03, 0.03, kol_z - 0.02, kol_z + 0.02, celik)
dugme_o = kutu("dugme", SX1 - 0.02, SX1 + 0.10, -0.05, 0.05, Z0 + (0.10 if KAPALI else -0.04), Z0 + (0.24 if KAPALI else 0.06), malzeme("dugme", (0.9, 0.3, 0.05), puruz=0.4, isik=(3.0 if KAPALI else 1.0), isik_renk=(1.0, 0.4, 0.05)))


# ---------------- oklar, parçacıklar
def ok(bas, son, mlz=None, kalin=0.035):
    bas, son = Vector(bas), Vector(son); v = son - bas; L = v.length; uc = min(0.16, L * 0.4)
    q = v.to_track_quat("Z", "Y")
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=kalin, depth=L - uc, location=bas + v.normalized() * (L - uc) / 2)
    g = bpy.context.object; g.rotation_euler = q.to_euler(); g.data.materials.append(mlz or ok_m)
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=kalin * 2.6, depth=uc, location=son - v.normalized() * uc / 2)
    u = bpy.context.object; u.rotation_euler = q.to_euler(); u.data.materials.append(mlz or ok_m)


def kure(p, r, mlz):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=p, segments=24, ring_count=12)
    o = bpy.context.object; o.data.materials.append(mlz); bpy.ops.object.shade_smooth(); return o


def yol_nokta(t):   # kanal üzerinde 0..1 parametre
    seg = [Vector(p) for p in kanal]; L = [(seg[i + 1] - seg[i]).length for i in range(len(seg) - 1)]
    d = t * sum(L)
    for i, l in enumerate(L):
        if d <= l: return seg[i] + (seg[i + 1] - seg[i]) * (d / l)
        d -= l
    return seg[-1]


if not KAPALI:   # düğmede açık ışığı
    kure((SX1 + 0.10, -0.06, Z0 + 0.01), 0.025, led_m)
for a in range(4):   # lastik ayaklar
    kure(((R0 - 0.08) * math.cos(math.radians(45 + 90 * a)), (R0 - 0.08) * math.sin(math.radians(45 + 90 * a)), -0.005), 0.035, lastik_m)
KAYNIYOR = SAHNE in ("s1", "s2", "s3", "s6")
kabarciklar, buharlar = [], []
if KAYNIYOR:
    for _ in range(140 if not BOS else 25):   # kabarcıklar (kesit yüzünün önünde, y<0, x>0 bölgesinde değil: kesit düzlemine yakın)
        r = random.uniform(0.05, rz(Z0) - 0.12); a = random.uniform(math.radians(95), math.radians(355))
        p = Vector((r * math.cos(a), r * math.sin(a), random.uniform(Z0 + 0.1, ZS - 0.03)))
        if p.x > 0 and p.y < 0: p.y = 0.02
        kabarciklar.append((kure(p, random.uniform(0.025, 0.06), kabarcik_m), p.copy()))
if SAHNE in ("s1", "s2", "s3", "s6"):
    for k in range(12 if SAHNE != "s2" else 4):   # kanalda buhar taneleri
        t = 0.12 + 0.88 * k / 12 if SAHNE != "s2" else 0.12 + 0.05 * k
        buharlar.append((kure(yol_nokta(t), 0.045, buhar_m), t))
if SAHNE == "s3":
    ok((KX + 0.0, -0.05, Z1 - 0.25), (KX + 0.0, -0.05, DZ + 0.35), kalin=0.03)
if SAHNE == "s4":   # üst katman (bakır) çok genleşir: uzun turuncu oklar; alt (çelik) az: kısa mavi oklar
    ok((KX - 0.12, -0.14, DZ + 0.03), (KX - 0.30, -0.14, DZ + 0.03), mlz=ok_tur, kalin=0.016)
    ok((KX + 0.12, -0.14, DZ + 0.03), (KX + 0.30, -0.14, DZ + 0.03), mlz=ok_tur, kalin=0.016)
    ok((KX - 0.12, -0.14, DZ - 0.04), (KX - 0.18, -0.14, DZ - 0.04), mlz=ok_mavi, kalin=0.014)
    ok((KX + 0.12, -0.14, DZ - 0.04), (KX + 0.18, -0.14, DZ - 0.04), mlz=ok_mavi, kalin=0.014)
if SAHNE == "s6":
    for _ in range(40):
        h = random.uniform(0.0, 1.0)
        kure((random.uniform(-0.1, 0.1) * (1 + 3 * h), random.uniform(-0.1, 0.1) * (1 + 3 * h), Z1 + 0.32 + h * 1.0), 0.06 + 0.1 * h, buhar_m)
if SAHNE == "s7":
    ok((0.0, -0.05, Z0 - 0.25), (0.0, -0.05, Z0 - 0.08), mlz=ok_tur, kalin=0.02)

# animasyon: buhar kanal boyunca akar, kabarcıklar yükselir
if ANIM:
    sc.frame_start, sc.frame_end = 1, ANIM
    for f in range(1, ANIM + 1):
        u = (f - 1) / ANIM
        for o, t0 in buharlar:
            o.location = yol_nokta(0.12 + ((t0 - 0.12 + u * 2.6) % 0.88)); o.keyframe_insert("location", frame=f)
        for o, p0 in kabarciklar:
            z = Z0 + 0.1 + ((p0.z - Z0 - 0.1) + u * 2.4) % max(ZS - Z0 - 0.13, 0.1)
            o.location = (p0.x, p0.y, z); o.keyframe_insert("location", frame=f)

if ANIM and SAHNE == "s5":   # disk şıklar (kare ~%45'te), kol iner, düğme kalkar, eleman söner
    sc.frame_start, sc.frame_end = 1, ANIM
    ks = int(ANIM * 0.45); ke = ks + 3
    for d in disk_ler:
        z0 = d.location.z
        for f, (sz, dz) in ((1, (0.22, 0)), (ks, (0.22, 0)), (ke, (-0.4, -0.05)), (ANIM, (-0.4, -0.05))):
            d.scale = (1, 1, sz); d.location.z = z0 + dz; d.keyframe_insert("scale", frame=f); d.keyframe_insert("location", frame=f)
    for o, dz in ((kol_o, -0.10), (dugme_o, 0.14)):
        z0 = o.location.z
        for f, v in ((1, 0), (ks, 0), (ke, dz), (ANIM, dz)):
            o.location.z = z0 + v; o.keyframe_insert("location", frame=f)
    gi = el_m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for f, v in ((1, 12.0), (ke, 12.0), (min(ke + 10, ANIM), 0.0), (ANIM, 0.0)):
        gi.default_value = v; gi.keyframe_insert("default_value", frame=f)
    for fc in [c for o in bpy.data.objects if o.animation_data and o.animation_data.action for c in getattr(o.animation_data.action, "fcurves", [])]:
        for k in fc.keyframe_points: k.interpolation = "CONSTANT" if False else "BEZIER"

# kenar yumuşatma: bütün ağlara hafif bevel (kesit kenarları dahil)
for _o in list(sc.objects):
    if _o.type == "MESH" and _o.name not in ("kesici",) and not any(m.type == "BEVEL" for m in _o.modifiers):
        _b = _o.modifiers.new("kenar", "BEVEL"); _b.width = 0.006; _b.segments = 2; _b.limit_method = "ANGLE"

# ---------------- sahne: mutfak (tezgâh + fayans duvar), ışık, dünya
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, -0.06)); bpy.context.object.data.materials.append(zemin_m)
kutu("tezgah", -6, 6, -4, 2.2, -0.06, -0.005, tezgah_m)
bpy.ops.mesh.primitive_plane_add(size=1, location=(-1.0, 2.2, 3.0)); _w = bpy.context.object
_w.scale = (14, 7, 1); _w.rotation_euler = (math.radians(90), 0, 0); _w.data.materials.append(duvar_m)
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

KAMERA = {  # (konum, hedef, lens) — ısıtıcı kadrajın ~%28–68'inde
    "s1": ((4.8, -5.4, 2.9), (0.2, 0, 0.95), 40),
    "s2": ((2.9, -2.9, 2.6), (SX1 - 0.2, 0, Z1 - 0.55), 46),
    "s3": ((3.8, -4.1, 2.2), (KX - 0.2, 0, 0.85), 40),
    "s4": ((1.7, -1.7, 0.75), (KX, 0, DZ + 0.12), 50),
    "s5": ((1.9, -1.9, 0.95), (KX - 0.2, 0, DZ + 0.12), 46),
    "s6": ((5.0, -5.6, 3.3), (0.15, 0, 1.25), 36),
    "s7": ((4.8, -5.4, 2.7), (0.2, 0, 0.8), 40),
    "s8": ((4.8, -5.4, 2.9), (0.1, 0, 0.95), 40),
}
kp, hp, LENS = KAMERA[SAHNE]
bpy.ops.object.empty_add(location=hp); hedef = bpy.context.object
bpy.ops.object.camera_add(location=kp); kam = bpy.context.object; sc.camera = kam
t = kam.constraints.new("TRACK_TO"); t.target = hedef
kam.data.lens = LENS
if ANIM:  # kamera hafif ilerler
    v = Vector(hp) - Vector(kp)
    kam.location = Vector(kp); kam.keyframe_insert("location", frame=1)
    kam.location = Vector(kp) + v * 0.28; kam.keyframe_insert("location", frame=ANIM)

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
