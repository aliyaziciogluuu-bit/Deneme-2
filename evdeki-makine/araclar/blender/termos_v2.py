"""Termos kesiti v2 — profil döndürme (270°, çeyrek kesit), gerçekçi malzeme, stüdyo ışığı.
Kullanım: <bpyenv>/bin/python termos_v2.py <cikti.png> [genislik yukseklik ornek]"""
import bpy, bmesh, math, sys
from mathutils import Vector
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
CIKTI = args[0]; W = int(args[1]) if len(args) > 1 else 1080; H = int(args[2]) if len(args) > 2 else 1920
ORNEK = int(args[3]) if len(args) > 3 else 160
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

def dondur(ad, profil, mlz, aci=270, adim=96, kapali=True):
    """profil: [(r, z), ...] kesit çokgeni (XZ düzleminde). Z ekseni etrafında 'aci' derece döndürür."""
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
DIKEY = H > W
bpy.ops.object.empty_add(location=(0, 0, 1.70 if DIKEY else 1.62)); hedef = bpy.context.object
bpy.ops.object.camera_add(location=(4.4, -5.4, 3.1)); kam = bpy.context.object; sc.camera = kam
t = kam.constraints.new("TRACK_TO"); t.target = hedef
if DIKEY:
    kam.data.lens = 50                      # üstte kapak yazısı için boşluk
else:
    kam.data.lens = 40; kam.data.shift_x = -0.16   # termos sağda, sol yarı etiket/ok için boş
kam.data.dof.use_dof = True; kam.data.dof.focus_distance = 7.3; kam.data.dof.aperture_fstop = 5.6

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
