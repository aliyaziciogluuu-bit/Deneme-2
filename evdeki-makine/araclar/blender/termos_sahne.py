"""Termos sahneleri (em1) — termos_v2 tabanlı; sahneye göre kamera, ok, parçacık, kapak, sıvı rengi.
Kullanım: <bpyenv>/bin/python termos_sahne.py <sahne> <cikti.png> [genislik yukseklik ornek]
Sahneler: s1a s1b s2 s3 s4 s5 s6 s7 s8
(taban) Termos kesiti v2 — profil döndürme (270°, çeyrek kesit), gerçekçi malzeme, stüdyo ışığı.
Kullanım: <bpyenv>/bin/python termos_v2.py <cikti.png> [genislik yukseklik ornek]"""
import bpy, bmesh, math, sys
from mathutils import Vector
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
SAHNE = args[0]; CIKTI = args[1]; W = int(args[2]) if len(args) > 2 else 1080; H = int(args[3]) if len(args) > 3 else 1920
ORNEK = int(args[4]) if len(args) > 4 else 96
ACI = 360 if SAHNE == "s8" else 270
SOGUK = SAHNE == "s7"
KAPAK_ACIK = SAHNE == "s6"
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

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

def dondur(ad, profil, mlz, aci=None, adim=96, kapali=True):
    """profil: [(r, z), ...] kesit çokgeni (XZ düzleminde). Z ekseni etrafında 'aci' derece döndürür."""
    aci = ACI if aci is None else aci
    me = bpy.data.meshes.new(ad); bm = bmesh.new()
    vs = [bm.verts.new((r, 0, z)) for r, z in profil]
    if kapali:
        f = bm.faces.new(vs); geom = [f] + vs + list(f.edges)
    else:
        es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]; geom = vs + es
    bmesh.ops.spin(bm, geom=geom, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.radians(aci), steps=adim, use_duplicate=False)
    # kesit yüzlerini kapat (başlangıç kesiti zaten yüz; bitiş kesiti spin ile oluşur)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(ad, me); sc.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    me.materials.append(mlz)
    o.modifiers.new("kenar", "WEIGHTED_NORMAL")
    return o

def duvar(dis, ic):
    """dis: dış yüzey profili (aşağıdan yukarı), ic: iç yüzey profili (aşağıdan yukarı) → kapalı kesit."""
    return dis + list(reversed(ic))

# ---------------- malzemeler
celik = malzeme("celik", (0.78, 0.80, 0.83), metal=1, puruz=0.22)
celik_koyu = malzeme("celik_koyu", (0.45, 0.47, 0.5), metal=1, puruz=0.35)
ayna = malzeme("ayna", (0.92, 0.95, 1.0), metal=1, puruz=0.04)          # gümüş kaplı cam yüzeyi
cam = malzeme("cam", (0.9, 0.95, 1.0), puruz=0.02, gecis=1.0, ior=1.5)
vakum = malzeme("vakum", (0.1, 0.35, 1.0), puruz=0.5, isik=2.2, isik_renk=(0.15, 0.45, 1.0), alfa=0.35)
cay = malzeme("cay", (0.35, 0.04, 0.005), puruz=0.06, gecis=0.2, isik=0.55, isik_renk=(1.0, 0.22, 0.02), kaplama=0.6, ior=1.33)
if SOGUK:
    cay = malzeme("soguk", (0.02, 0.12, 0.35), puruz=0.06, gecis=0.3, isik=0.7, isik_renk=(0.2, 0.6, 1.0), kaplama=0.6, ior=1.33)
ok_m = malzeme("ok", (1.0, 0.25, 0.02), puruz=0.4, isik=2.2, isik_renk=(1.0, 0.28, 0.02))
if SAHNE in ("s2", "s3", "s4"):  # çayın üstünde turuncu ok kaybolur → sıcak sarı-beyaz
    ok_m = malzeme("ok_sari", (1.0, 0.9, 0.45), puruz=0.4, isik=1.6, isik_renk=(1.0, 0.85, 0.35))
hava_m = malzeme("hava", (0.9, 0.95, 1.0), puruz=0.3, isik=0.9, isik_renk=(0.85, 0.92, 1.0))
sicak_m = malzeme("sicak", (1.0, 0.2, 0.02), puruz=0.5, isik=4.0, isik_renk=(1.0, 0.25, 0.03), alfa=0.6)
plastik = malzeme("plastik", (0.025, 0.03, 0.04), puruz=0.42, kaplama=0.3)
mantar = malzeme("tikac", (0.12, 0.13, 0.15), puruz=0.6)
lastik = malzeme("lastik", (0.05, 0.05, 0.05), puruz=0.8)
zemin_m = malzeme("zemin", (0.012, 0.022, 0.06), puruz=0.38)
for m in (vakum,):
    m.blend_method = "BLEND" if hasattr(m, "blend_method") else None

# ---------------- ölçüler (birim ≈ 10 cm; termos ~32 cm)
R_DIS, KAL = 0.56, 0.035
Z0, Z_OMUZ, Z_BOYUN, Z_AGIZ = 0.0, 2.35, 2.62, 2.80
def dis_govde(r):
    return [(r - 0.06, Z0), (r, Z0 + 0.07), (r, Z_OMUZ), (r * 0.92, Z_OMUZ + 0.12), (0.40, Z_BOYUN), (0.40, Z_AGIZ)]
dis_p = dis_govde(R_DIS); ic_p = [(r - KAL if r > 0.05 else r, z + (KAL if z == Z0 else 0)) for r, z in dis_govde(R_DIS)]
govde = dondur("govde", duvar(dis_p, ic_p), celik)
# taban halkası
dondur("taban", [(0.0, -0.02), (R_DIS - 0.05, -0.02), (R_DIS - 0.05, 0.03), (0.0, 0.03)], celik_koyu)

# cam şişe (çift cidar): dış cam cidar, vakum boşluğu, iç cam cidar
RG, RI = 0.49, 0.38          # dış ve iç cam yarıçapı
ZB, ZT = 0.22, 2.48          # cam şişe alt ve boyun
def sise_profil(r, kal, alt):
    # yuvarlak tabanlı silindir + daralan boyun
    yay = [(r * math.sin(math.radians(a)), alt + r * 0.55 * (1 - math.cos(math.radians(a)))) for a in range(0, 91, 10)]
    return [(0.0, alt)] + yay[1:] + [(r, ZT - 0.25), (0.30 + (r - RI) * 0.6, ZT), (0.30 + (r - RI) * 0.6, ZT + 0.12)]
def kabuk(r, kal, alt, mlz, ad):
    dis = sise_profil(r, kal, alt)
    ic = [(max(x - kal, 0.0), z + (kal if i == 0 else 0)) for i, (x, z) in enumerate(sise_profil(r, kal, alt))]
    return dondur(ad, duvar(dis, ic), mlz)
kabuk(RG, 0.012, ZB, cam, "dis_cam")
kabuk(RG - 0.012, 0.006, ZB + 0.012, ayna, "dis_ayna")
kabuk(RI + 0.018, 0.006, ZB + 0.08, ayna, "ic_ayna")
kabuk(RI + 0.012, 0.012, ZB + 0.086, cam, "ic_cam")
# vakum katmanı (iki cidar arası, ışıklı mavi "boşluk")
vak_dis = sise_profil(RG - 0.02, 0, ZB + 0.02)[:-2]
vak_ic = sise_profil(RI + 0.026, 0, ZB + 0.075)[:-2]
dondur("vakum", duvar(vak_dis, vak_ic), vakum)
# alttaki mühür ucu ve destek lastiği
dondur("muhur", [(0, ZB - 0.07), (0.035, ZB - 0.06), (0.05, ZB + 0.01), (0, ZB + 0.01)], cam)
dondur("destek", [(0.0, 0.035), (0.20, 0.035), (0.22, 0.10), (0.18, ZB - 0.02), (0.0, ZB - 0.02)], lastik)

# çay (iç cidarın içinde, üst yüzeyi düz)
ZC = 1.95
cay_p = [(0.0, ZB + 0.10)] + [(x - 0.004, z) for x, z in sise_profil(RI - 0.002, 0, ZB + 0.10)[1:-2] if z < ZC] + [(RI - 0.006, ZC), (0.0, ZC)]
dondur("cay", cay_p, cay)

# tıkaç (boyunda) ve bardak-kapak
dondur("tikac", [(0.0, ZT - 0.05), (0.27, ZT - 0.05), (0.31, ZT + 0.20), (0.33, ZT + 0.30), (0.0, ZT + 0.30)], mantar)
KZ = Z_AGIZ - 0.32
kap_dis = [(0.47, KZ), (0.49, KZ + 0.05), (0.50, KZ + 0.55), (0.47, KZ + 0.62), (0.0, KZ + 0.62)]
kap_ic = [(0.445, KZ), (0.462, KZ + 0.05), (0.47, KZ + 0.58), (0.0, KZ + 0.58)]
dondur("kapak", [(0.0, KZ + 0.62)] + list(reversed(kap_dis[:-1])) + [(0.445, KZ)] + kap_ic[1:], plastik)
# kapak halkası
dondur("halka", [(0.495, KZ + 0.12), (0.515, KZ + 0.12), (0.515, KZ + 0.17), (0.495, KZ + 0.17)], celik_koyu)

if KAPAK_ACIK:
    for ad in ("tikac", "kapak", "halka"):   # kalite kontrol (6 Ara): havada duran parçalar yanıltıcı → kapak tamamen kaldırıldı
        bpy.data.objects[ad].hide_render = True

# ---------------- oklar, parçacıklar (kesit düzlemi: y=0, x>0 tarafı kameraya bakar)
import random
random.seed(7)
def ok(bas, son, mlz=None, kalin=0.035):
    bas, son = Vector(bas), Vector(son); v = son - bas; L = v.length; uc = min(0.16, L * 0.4)
    q = v.to_track_quat("Z", "Y")
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=kalin, depth=L - uc, location=bas + v.normalized() * (L - uc) / 2)
    g = bpy.context.object; g.rotation_euler = q.to_euler(); g.data.materials.append(mlz or ok_m)
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=kalin * 2.6, depth=uc, location=son - v.normalized() * uc / 2)
    u = bpy.context.object; u.rotation_euler = q.to_euler(); u.data.materials.append(mlz or ok_m)
def parcacik(merkez, r=0.018, mlz=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=merkez, segments=16, ring_count=8)
    bpy.context.object.data.materials.append(mlz or hava_m)
def kesit(r, z, y=-0.03):
    return (r, y, z)
if SAHNE in ("s2", "s3"):
    for z in (0.7, 1.1, 1.5):
        ok(kesit(0.08, z), kesit(RI - 0.02, z))
if SAHNE == "s3":
    for _ in range(5):
        parcacik(kesit(random.uniform(RI + 0.035, RG - 0.03), random.uniform(0.5, 2.0)), 0.012)
    for _ in range(40):
        parcacik(kesit(random.uniform(RG + 0.012, R_DIS - KAL - 0.01), random.uniform(0.3, 2.2)), 0.012)
if SAHNE == "s4":   # V biçimli yansıma: çaydan duvara, duvardan çaya geri (kalite kontrol 6 Ara)
    for z in (0.55, 1.30):
        ok(kesit(0.03, z), kesit(RI + 0.02, z + 0.30), kalin=0.045)
        ok(kesit(RI + 0.02, z + 0.38), kesit(0.03, z + 0.68), kalin=0.045)
if SAHNE == "s5":
    for _ in range(14):
        parcacik(kesit(random.uniform(0.04, 0.27), random.uniform(ZC + 0.05, ZT - 0.12)), 0.014)
if SAHNE == "s6":
    for x, h in ((0.06, 0.9), (0.16, 1.1), (0.24, 0.8)):
        ok(kesit(x, ZC + 0.05), kesit(x * 1.2, ZC + 0.05 + h))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.33, minor_radius=0.05, location=(0, 0, ZT + 0.1))
    bpy.context.object.data.materials.append(sicak_m)
    for _ in range(18):
        parcacik((random.uniform(-0.2, 0.25), random.uniform(-0.25, 0.1), random.uniform(ZT + 0.3, ZT + 1.3)), random.uniform(0.02, 0.04), sicak_m)
if SAHNE == "s7":
    for z in (0.7, 1.2, 1.7):
        ok(kesit(R_DIS + 0.55, z), kesit(RG + 0.005, z))

# ---------------- sahne: zemin, ışık, dünya
# çok geniş zemin: ufuk çizgisi sonsuzda kalır, karanlık fonda kaybolur
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, -0.02)); zemin = bpy.context.object; zemin.data.materials.append(zemin_m)
dunya = bpy.data.worlds.new("dunya"); sc.world = dunya; dunya.use_nodes = True
dunya.node_tree.nodes["Background"].inputs[0].default_value = (0.004, 0.009, 0.028, 1)
dunya.node_tree.nodes["Background"].inputs[1].default_value = 1.0
def isik(ad, konum, hedef, guc, boyut, renk=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=konum); l = bpy.context.object; l.name = ad
    l.data.energy = guc; l.data.size = boyut; l.data.color = renk
    l.rotation_euler = (Vector(hedef) - Vector(konum)).to_track_quat("-Z", "Y").to_euler()
isik("ana", (4.0, -4.5, 4.5), (0, 0, 1.2), 650, 3.0, (1.0, 0.96, 0.92))
isik("dolgu", (-4.0, -3.5, 5.0), (0, 0, 0.8), 180, 4.0, (0.55, 0.7, 1.0))
isik("arka_kenar", (-1.5, 4.0, 3.5), (0, 0, 1.4), 520, 1.5, (0.35, 0.55, 1.0))
isik("ust", (0.5, 0.5, 6.0), (0, 0, 1.0), 120, 2.0, (1.0, 0.85, 0.7))

# ---------------- kamera (kesit yüzü kameraya bakar)
KAMERA = {  # sahne: (kamera konumu, hedef, lens)
    "s1a": ((4.4, -5.4, 3.1), (0, 0, 1.55), 62),
    "s1b": ((2.9, -3.6, 2.4), (0.05, 0, 1.45), 44),
    "s2":  ((3.6, -4.4, 2.4), (0.1, 0, 1.25), 52),
    "s3":  ((1.5, -1.9, 1.5), (0.35, 0, 1.25), 55),
    "s4":  ((3.0, -3.7, 2.2), (0.1, 0, 1.30), 52),
    "s5":  ((1.9, -2.4, 3.0), (0.1, 0, 2.30), 50),
    "s6":  ((3.4, -4.2, 3.4), (0.05, 0, 2.15), 46),
    "s7":  ((4.4, -5.4, 3.1), (0.2, 0, 1.40), 46),
    "s8":  ((4.4, -5.4, 3.1), (0, 0, 1.55), 52),
}
kp, hp, LENS = KAMERA[SAHNE]
bpy.ops.object.empty_add(location=hp); hedef = bpy.context.object
bpy.ops.object.camera_add(location=kp); kam = bpy.context.object; sc.camera = kam
t = kam.constraints.new("TRACK_TO"); t.target = hedef
kam.data.lens = LENS
kam.data.dof.use_dof = SAHNE != "s4"; kam.data.dof.focus_distance = (Vector(kp) - Vector(hp)).length; kam.data.dof.aperture_fstop = 5.6

# ---------------- render
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = ORNEK
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 10; sc.cycles.transmission_bounces = 10; sc.cycles.glossy_bounces = 6
sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100
try:
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
sc.render.filepath = CIKTI
bpy.ops.render.render(write_still=True)
print("tamam", CIKTI)
