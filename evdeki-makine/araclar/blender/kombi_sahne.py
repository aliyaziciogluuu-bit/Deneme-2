"""Kombi sahneleri (Blender, Cycles) — tek kombi modeli: em4 Shorts + uzun video için.
Kullanım: <bpyenv>/bin/python kombi_sahne.py <sahne> <cikti> <genislik> <yukseklik> <ornek> [--anim KARE]
Sahneler:
  k1  salonda duvar tipi kombi, ön kapak kesik; alev yanar, su borulardan akar (anim: kamera yaklaşır)
  k1b kombinin içi yakın: brülör, eşanjör, pompa, genleşme tankı, emniyet ventili
  k2  kapalı devre: kombi → petek → kombi, sıcak (turuncu) gidiş, soğuk (mavi) dönüş (anim: akış)
  k3  genleşme tankı kesiti: su tarafı, diyafram, hava tarafı; diyafram hava tarafına esner (anim)
  k4  emniyet ventili: basınç yükselince açılır, tahliye borusundan su damlar (anim)
  k5  boru bağlantısında sızıntı: damla oluşur ve düşer (anim)
  k6  kombi bütün: ön kapak kapanır (kapanış imzası, anim)
  k7  manometre yakın plan: ibre yeşilden kırmızıya iner (rakamsız, anim)
Ölçek gerçek değil; parçalar okunurluk için sadeleştirilmiştir. Marka, yazı, rakam yok.
"""
import bpy, bmesh, math, sys, random
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
SAHNE, CIKTI, W, H, ORNEK = a[0], a[1], int(a[2]), int(a[3]), int(a[4])
ANIM = int(a[a.index("--anim") + 1]) if "--anim" in a else 0
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
random.seed(11)

# kombi: duvar y=0 (oda -y), kombi merkezi
KX, KZ = 0.0, 1.55
KW, KH, KD = 0.44, 0.72, 0.30
KY = -0.02 - KD / 2          # gövde merkezi y
YF = -0.02 - KD              # ön yüz y


# ---------------- yardımcılar
def malzeme(ad, renk, metal=0.0, puruz=0.4, isik=0.0, isik_renk=None, alfa=1.0, gecir=0.0, ior=1.45, kaplama=0.0):
    m = bpy.data.materials.new(ad); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*renk, 1); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = puruz; b.inputs["Alpha"].default_value = alfa; b.inputs["IOR"].default_value = ior
    b.inputs["Coat Weight"].default_value = kaplama
    for ad_ in ("Transmission Weight", "Transmission"):
        if ad_ in b.inputs: b.inputs[ad_].default_value = gecir; break
    if isik:
        b.inputs["Emission Color"].default_value = (*(isik_renk or renk), 1); b.inputs["Emission Strength"].default_value = isik
    return m


def isik_m(ad, renk, guc):
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); o = nt.nodes.new("ShaderNodeOutputMaterial")
    e.inputs[0].default_value = (*renk, 1); e.inputs[1].default_value = guc; nt.links.new(e.outputs[0], o.inputs[0]); return m


def kutu(ad, mrk, olc, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=mrk); o = bpy.context.object; o.name = ad; o.scale = olc
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 3
    o.data.materials.append(mat); return o


def silindir(ad, mrk, r, boy, mat, eksen="z", kose=32):
    rot = {"z": (0, 0, 0), "x": (0, math.radians(90), 0), "y": (math.radians(90), 0, 0)}[eksen]
    bpy.ops.mesh.primitive_cylinder_add(vertices=kose, radius=r, depth=boy, location=mrk, rotation=rot); o = bpy.context.object
    o.name = ad; o.data.materials.append(mat); bpy.ops.object.shade_smooth(); return o


def boru(ad, noktalar, r, mat):
    cu = bpy.data.curves.new(ad, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 4
    sp = cu.splines.new("POLY"); sp.points.add(len(noktalar) - 1)
    for p, q in zip(sp.points, noktalar): p.co = (*q, 1)
    o = bpy.data.objects.new(ad, cu); sc.collection.objects.link(o); o.data.materials.append(mat); return o


YATAY = W > H   # uzun video (16:9): sahne başına yatay kadraj
YATAY_KAM = {"k1": ((0.55, -2.7, 1.38), (0.38, -0.1, 1.3), 26), "k1b": ((0.3, -1.2, 1.55), (KX, KY, KZ), 30),
             "k2": ((0.6, -3.1, 1.12), (0.42, -0.05, 1.06), 24), "k6": ((0.6, -2.5, 1.42), (0.3, KY, 1.36), 28)}


def kamera(kp, hp, lens, f=None):
    if YATAY:
        if SAHNE in YATAY_KAM: kp, hp, lens = YATAY_KAM[SAHNE]
        else: lens = lens * 0.72   # ayrıntı çekimleri: yatayda biraz geniş
    bpy.ops.object.empty_add(location=hp); hd = bpy.context.object
    bpy.ops.object.camera_add(location=kp); k = bpy.context.object; sc.camera = k
    k.constraints.new("TRACK_TO").target = hd; k.data.lens = lens
    if f:
        k.data.dof.use_dof = True; k.data.dof.focus_object = hd; k.data.dof.aperture_fstop = f
    return k, hd


def isik(k, h, g, b, r=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=k); l = bpy.context.object
    l.data.energy = g; l.data.size = b; l.data.color = r; l.rotation_euler = (Vector(h) - Vector(k)).to_track_quat("-Z", "Y").to_euler()
    l.visible_camera = False; l.visible_glossy = False
    return l


def dunya_rengi(r):
    d = bpy.data.worlds.new("d"); sc.world = d; d.use_nodes = True; d.node_tree.nodes["Background"].inputs[0].default_value = (*r, 1)


def ok(ad, bas, son, r, mat):
    v = Vector(son) - Vector(bas); L = v.length; q = v.to_track_quat("Z", "Y")
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=L * 0.72, location=Vector(bas) + v * 0.36); c = bpy.context.object; c.rotation_euler = q.to_euler()
    bpy.ops.mesh.primitive_cone_add(radius1=r * 2.4, depth=L * 0.28, location=Vector(bas) + v * 0.86); k = bpy.context.object; k.rotation_euler = q.to_euler()
    for o in (c, k): o.data.materials.append(mat); o.name = ad
    return [c, k]


def yol_uzunluk(p):
    return [0.0] + [sum((Vector(p[i + 1]) - Vector(p[i])).length for i in range(j + 1)) for j in range(len(p) - 1)]


def yolda(p, cum, s):
    s = s % cum[-1]
    for i in range(len(p) - 1):
        if cum[i + 1] >= s:
            t = (s - cum[i]) / max(cum[i + 1] - cum[i], 1e-6); return Vector(p[i]).lerp(Vector(p[i + 1]), t)
    return Vector(p[-1])


def akis(ad, p, adet, r, mat, hiz):
    """yol boyunca akan küreler (her karede anahtar, sabit ara değer → sarmada çizgi yok)"""
    cum = yol_uzunluk(p); ks = []
    for i in range(adet):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=12, ring_count=8); o = bpy.context.object; o.name = f"{ad}{i}"
        o.data.materials.append(mat); bpy.ops.object.shade_smooth(); ks.append(o)
        s0 = cum[-1] * i / adet
        if ANIM:
            for f in range(1, ANIM + 1):
                o.location = yolda(p, cum, s0 + hiz * (f - 1)); o.keyframe_insert("location", frame=f)
            for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action, "fcurves") else []:
                for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
        else:
            o.location = yolda(p, cum, s0)
    return ks


# ---------------- malzemeler
beyaz = malzeme("govde", (0.9, 0.91, 0.92), puruz=0.35, kaplama=0.3)
kapak_m = malzeme("kapak", (0.92, 0.93, 0.95), puruz=0.3, alfa=0.12)
celik = malzeme("celik", (0.55, 0.57, 0.6), metal=1.0, puruz=0.35)
koyu = malzeme("koyu", (0.06, 0.07, 0.08), puruz=0.5)
bakir = malzeme("bakir", (0.85, 0.42, 0.22), metal=0.7, puruz=0.32)
pirinc = malzeme("pirinc", (0.85, 0.65, 0.3), metal=0.6, puruz=0.35)
pompa_m = malzeme("pompa", (0.12, 0.2, 0.42), puruz=0.4, kaplama=0.4)
tank_m = malzeme("tank", (0.7, 0.08, 0.06), puruz=0.35, kaplama=0.5)
lastik = malzeme("lastik", (0.04, 0.04, 0.045), puruz=0.6)
sicak_m = isik_m("sicak", (1.0, 0.42, 0.06), 3.5)
soguk_m = isik_m("soguk", (0.15, 0.55, 1.0), 3.0)
alev_m = isik_m("alev", (0.25, 0.5, 1.0), 6.0)
alev2_m = isik_m("alev2", (1.0, 0.55, 0.15), 4.0)
su_m = malzeme("su", (0.55, 0.8, 1.0), puruz=0.05, gecir=0.6, ior=1.33, alfa=0.85)
duvar_m = malzeme("duvar", (0.06, 0.075, 0.12), puruz=0.8)
parke = malzeme("parke", (0.13, 0.075, 0.04), puruz=0.35, kaplama=0.3)
petek_m = malzeme("petek", (0.88, 0.89, 0.9), puruz=0.3, kaplama=0.3)


# ---------------- manometre (rakamsız: beyaz kadran, kırmızı-yeşil-kırmızı yay, ibre)
def manometre(c, r, aci):
    cx, cy, cz = c
    silindir("mano_yuz", (cx, cy, cz), r, 0.006, malzeme("mano_beyaz", (0.95, 0.95, 0.94), puruz=0.25), "y", 64)
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=r * 0.08, location=(cx, cy - 0.002, cz), rotation=(math.radians(90), 0, 0))
    bz = bpy.context.object; bz.data.materials.append(celik); bpy.ops.object.shade_smooth()
    for ad, a0, a1, renk in (("dusuk", -125, -80, (0.85, 0.12, 0.08)), ("normal", -55, 45, (0.15, 0.7, 0.25)), ("yuksek", 85, 125, (0.85, 0.12, 0.08))):
        nk = [(cx + r * 0.78 * math.sin(math.radians(t)), cy - 0.0045, cz + r * 0.78 * math.cos(math.radians(t))) for t in range(a0, a1 + 1, 5)]
        boru("yay_" + ad, nk, r * 0.07, malzeme("yay_m_" + ad, renk, puruz=0.4))
    bpy.ops.object.empty_add(location=(cx, cy - 0.007, cz)); piv = bpy.context.object; piv.rotation_euler = (0, math.radians(aci), 0)
    ib = kutu("ibre", (0, 0, r * 0.32), (r * 0.06, 0.002, r * 0.7), malzeme("ibre_m", (0.08, 0.08, 0.09), puruz=0.4)); ib.parent = piv
    silindir("ibre_merkez", (cx, cy - 0.008, cz), r * 0.09, 0.004, koyu, "y")
    return piv


# ---------------- oda
def oda():
    kutu("duvar", (0, 0.05, 1.5), (8, 0.1, 4), duvar_m)
    kutu("zemin", (0, -2.5, -0.05), (8, 5, 0.1), parke)
    kutu("supurgelik", (0, -0.01, 0.05), (8, 0.02, 0.1), malzeme("sup", (0.7, 0.7, 0.72), puruz=0.4))


# ---------------- kombi
PETEK = (0.72, 0.45)   # petek merkezi x, alt z


def kombi(kapakli=False, ic=True):
    p = {}
    t = 0.012
    x0, z0 = KX, KZ
    p["arka"] = kutu("k_arka", (x0, -0.02 - t / 2, z0), (KW, t, KH), beyaz)
    for s in (-1, 1):
        p[f"yan{s}"] = kutu(f"k_yan{s}", (x0 + s * (KW / 2 - t / 2), KY, z0), (t, KD, KH), beyaz, 0.004)
    p["ust"] = kutu("k_ust", (x0, KY, z0 + KH / 2 - t / 2), (KW, KD, t), beyaz, 0.004)
    p["alt"] = kutu("k_alt", (x0, KY, z0 - KH / 2 + t / 2), (KW, KD, t), beyaz, 0.004)
    # ön kapak: kesitte yarı saydam, kapalıda opak
    p["kapak"] = kutu("k_kapak", (x0, YF + t / 2, z0), (KW, t, KH), beyaz if kapakli else kapak_m, 0.006)
    if not kapakli and SAHNE != "k6": p["kapak"].hide_render = True  # kesit: ön kapak yok (sütlü görünüyordu)
    # alt kontrol şeridi + boş gösterge (rakamsız)
    kutu("k_panel", (x0, YF - 0.005, z0 - KH / 2 + 0.05), (KW - 0.04, 0.012, 0.07), malzeme("panel", (0.75, 0.76, 0.78), puruz=0.3))
    manometre((x0 - 0.1, YF - 0.012, z0 - KH / 2 + 0.05), 0.026, 0)
    if not ic:
        return p
    # brülör ve alevler
    zb = z0 - 0.1
    p["brulor"] = kutu("brulor", (x0 - 0.05, KY, zb), (0.22, 0.12, 0.035), celik, 0.003)
    for i in range(7):
        for j in range(2):
            bx = x0 - 0.05 - 0.09 + i * 0.03; by = KY - 0.025 + j * 0.05
            bpy.ops.mesh.primitive_cone_add(radius1=0.009, depth=0.035, location=(bx, by, zb + 0.035)); c = bpy.context.object; c.data.materials.append(alev_m)
            bpy.ops.mesh.primitive_cone_add(radius1=0.006, depth=0.03, location=(bx, by, zb + 0.06)); c = bpy.context.object; c.data.materials.append(alev2_m)
    # birincil eşanjör: bakır kanatlar + içinden geçen boru
    ze = z0 + 0.03
    for i in range(16):
        kutu(f"kanat{i}", (x0 - 0.05 - 0.1 + i * 0.0133, KY, ze), (0.004, 0.12, 0.1), bakir)
    for dz in (-0.03, 0.03):
        silindir(f"es_boru{dz}", (x0 - 0.05, KY, ze + dz), 0.009, 0.24, bakir, "x")
    # baca davlumbazı ve bacası
    kutu("davlumbaz", (x0 - 0.05, KY, z0 + 0.15), (0.24, 0.16, 0.06), celik, 0.004)
    silindir("baca", (x0 - 0.05, KY, z0 + KH / 2 + 0.12), 0.04, 0.32, celik)
    # genleşme tankı (arka sağ, kırmızı yassı)
    p["tank"] = silindir("tank", (x0 + 0.13, -0.02 - 0.05, z0 + 0.12), 0.075, 0.05, tank_m, "y", 48)
    boru("tank_boru", [(x0 + 0.13, -0.07, z0 + 0.06), (x0 + 0.13, -0.07, z0 - 0.05), (x0 + 0.1, KY, z0 - 0.05)], 0.006, bakir)  # tank → eşanjör çıkış hattı
    # pompa (alt sol): gövde + motor
    zp = z0 - KH / 2 + 0.14
    p["pompa"] = silindir("pompa", (x0 - 0.12, KY, zp), 0.04, 0.06, pompa_m, "y")
    silindir("pompa_motor", (x0 - 0.12, KY - 0.06, zp), 0.03, 0.07, koyu, "y")
    # plakalı eşanjör (alt orta)
    for i in range(10):
        kutu(f"plaka{i}", (x0 + 0.01, KY - 0.04 + i * 0.008, zp), (0.07, 0.005, 0.1), celik)
    # yönlendirme vanası + emniyet ventili (alt sağ)
    kutu("vana", (x0 + 0.1, KY, zp - 0.02), (0.05, 0.05, 0.05), pirinc, 0.004)
    p["ventil"] = silindir("ventil", (x0 + 0.17, KY + 0.03, zp - 0.03), 0.014, 0.05, pirinc)
    silindir("ventil_kol", (x0 + 0.17, KY + 0.03, zp + 0.005), 0.008, 0.02, malzeme("kirmizi_kol", (0.75, 0.1, 0.08), puruz=0.4))
    boru("tahliye", [(x0 + 0.17, KY + 0.03, zp - 0.055), (x0 + 0.17, KY + 0.03, z0 - KH / 2 - 0.25)], 0.006, malzeme("plastik", (0.85, 0.85, 0.85), puruz=0.5))
    # iç bakır borular
    # em4 görsel RET: açık uç yok — pompa → (brülörün yanından) eşanjör girişi; eşanjör çıkışı → vana; vana → plakalı eşanjör → pompa; vana → ventil
    boru("ic1", [(x0 - 0.12, KY, zp + 0.04), (x0 - 0.195, KY, zp + 0.04), (x0 - 0.195, KY, ze - 0.03), (x0 - 0.17, KY, ze - 0.03)], 0.007, bakir)
    boru("ic2", [(x0 + 0.07, KY, ze + 0.03), (x0 + 0.1, KY, ze + 0.03), (x0 + 0.1, KY, zp + 0.005)], 0.007, bakir)
    boru("ic3", [(x0 + 0.075, KY, zp - 0.02), (x0 + 0.046, KY, zp - 0.02)], 0.007, bakir)
    boru("ic4", [(x0 - 0.024, KY, zp), (x0 - 0.08, KY, zp)], 0.007, bakir)
    boru("ic5", [(x0 + 0.125, KY, zp - 0.02), (x0 + 0.17, KY, zp - 0.02), (x0 + 0.17, KY + 0.03, zp - 0.02)], 0.006, bakir)
    return p


ZA = KZ - KH / 2   # kombi alt z


def tesisat():
    """kombi altından çıkan gidiş (sıcak) ve dönüş (soğuk) boruları, petek"""
    px, pz = PETEK
    git = [(KX + 0.06, KY + 0.04, ZA), (KX + 0.06, KY + 0.04, 0.22), (KX + 0.06, -0.04, 0.22), (px - 0.36, -0.04, 0.22), (px - 0.36, -0.04, pz + 0.48), (px - 0.3, -0.06, pz + 0.48)]
    don = [(px + 0.3, -0.06, pz + 0.06), (px + 0.36, -0.04, pz + 0.06), (px + 0.36, -0.04, 0.12), (KX - 0.06, -0.04, 0.12), (KX - 0.06, KY + 0.04, 0.12), (KX - 0.06, KY + 0.04, ZA)]
    boru("gidis", git, 0.011, malzeme("boru_g", (0.75, 0.73, 0.7), metal=0.8, puruz=0.35))
    boru("donus", don, 0.011, malzeme("boru_d", (0.75, 0.73, 0.7), metal=0.8, puruz=0.35))
    # petek: dikey dilimler
    for i in range(12):
        kutu(f"petek{i}", (px - 0.28 + i * 0.051, -0.07, pz + 0.27), (0.04, 0.06, 0.5), petek_m, 0.01)
    kutu("petek_ust", (px, -0.07, pz + 0.48), (0.6, 0.05, 0.03), petek_m, 0.01)
    kutu("petek_alt", (px, -0.07, pz + 0.06), (0.6, 0.05, 0.03), petek_m, 0.01)
    return git, don


# ---------------- sahneler
dunya_rengi((0.008, 0.01, 0.02) if SAHNE in ("k1", "k1b", "k2", "k6") else (0.03, 0.035, 0.055))  # ayrıntı çekimlerinde metal kararmasın
if SAHNE in ("k1", "k1b", "k2", "k6"):
    oda()
    p = kombi(kapakli=(SAHNE == "k6"), ic=True)
    git, don = tesisat()
    isik((-1.6, -2.4, 2.6), (KX, KY, KZ), 260, 2.0, (1.0, 0.78, 0.55))     # sıcak oda lambası
    isik((1.8, -2.0, 1.8), (KX, KY, KZ), 90, 2.5, (0.5, 0.65, 1.0))       # soğuk dolgu
    bpy.ops.object.light_add(type="POINT", location=(KX - 0.05, KY, KZ - 0.05)); al = bpy.context.object
    al.data.energy = 6 if SAHNE != "k6" else 0; al.data.color = (1.0, 0.55, 0.2); al.data.shadow_soft_size = 0.05
    # akış: gidiş turuncu, dönüş mavi (kombinin içinde de devam eder)
    zp_, ze_ = ZA + 0.14, KZ + 0.03
    ic_git = [(KX - 0.195, KY, zp_ + 0.04), (KX - 0.195, KY, ze_ - 0.03), (KX + 0.07, KY, ze_ - 0.03), (KX + 0.1, KY, ze_ + 0.03), (KX + 0.1, KY, zp_ - 0.02), (KX + 0.06, KY + 0.04, ZA)] + git
    if SAHNE != "k1b":  # durağan iç yakın planda akış noktaları havada asılı görünüyordu
        akis("g", ic_git if SAHNE != "k6" else git, 26, 0.012, sicak_m, 0.025)
        akis("d", don + [(KX - 0.12, KY + 0.04, zp_ - 0.04)], 22, 0.012, soguk_m, 0.025)
    if SAHNE == "k1":
        k, hd = kamera((0.45, -1.9, 1.3), (0.12, -0.1, 1.72), 32, 5.6)
        if ANIM:
            k0 = Vector(k.location); hdv = Vector(hd.location)
            k.keyframe_insert("location", frame=1); k.location = k0 + (hdv - k0) * 0.28; k.keyframe_insert("location", frame=ANIM)
    elif SAHNE == "k1b":
        kamera((0.32, -0.95, 1.45), (KX, KY, KZ - 0.02), 40, 4.0)
    elif SAHNE == "k2":
        k, hd = kamera((0.95, -2.7, 1.0), (0.38, -0.05, 0.98), 30, 8.0)
        for i, (b, s, mm) in enumerate((((KX + 0.13, -0.12, 0.6), (KX + 0.13, -0.12, 0.3), sicak_m), ((PETEK[0] - 0.55, -0.12, 0.3), (PETEK[0] - 0.45, -0.12, 0.3), sicak_m),
                                         ((PETEK[0] + 0.45, -0.12, 0.12), (PETEK[0] + 0.3, -0.12, 0.12), soguk_m), ((KX - 0.13, -0.12, 0.3), (KX - 0.13, -0.12, 0.6), soguk_m))):
            ok(f"ok{i}", b, s, 0.02, mm)
    else:  # k6: kapak kapanır
        kamera((0.5, -2.2, 1.35), (KX, KY, KZ - 0.05), 34, 5.6)
        kp = p["kapak"]
        if ANIM:
            kp.location = (0, -0.35, 0); kp.keyframe_insert("location", frame=1)
            kp.location = (0, 0, 0); kp.keyframe_insert("location", frame=int(ANIM * 0.7))
elif SAHNE == "k3":
    # genleşme tankı kesiti, karanlık fonda ayrıntı çekimi
    R, L = 0.16, 0.12
    def disk_mesh(ad, y, bombe, mat):
        me = bpy.data.meshes.new(ad); bm = bmesh.new(); halka, seg = 10, 64
        merkez = bm.verts.new((0, y + bombe, 0)); onceki = None; ilk = []
        for h in range(1, halka + 1):
            r = R * 0.985 * h / halka; cur = []
            for s in range(seg):
                a_ = 2 * math.pi * s / seg; cur.append(bm.verts.new((r * math.cos(a_), y + bombe * (1 - (r / R) ** 2), r * math.sin(a_))))
            if onceki is None:
                for s in range(seg): bm.faces.new((merkez, cur[s], cur[(s + 1) % seg]))
            else:
                for s in range(seg): bm.faces.new((onceki[s], cur[s], cur[(s + 1) % seg], onceki[(s + 1) % seg]))
            onceki = cur
        bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ad, me); sc.collection.objects.link(o); o.data.materials.append(mat)
        for f in me.polygons: f.use_smooth = True
        return o
    # kabuk: dış silindir - iç silindir, sonra yarısı kesilir
    dis = silindir("kabuk", (0, 0, 0), R + 0.012, L + 0.024, tank_m, "y", 96)
    icx = silindir("kabuk_ic", (0, 0, 0), R, L, tank_m, "y", 96); icx.hide_render = True
    m = dis.modifiers.new("oyuk", "BOOLEAN"); m.operation = "DIFFERENCE"; m.object = icx; m.solver = "EXACT"
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.5, 0, 0)); kes = bpy.context.object; kes.scale = (1, 1, 1); kes.hide_render = True
    # su tarafı (ön, -y): açık mavi dolgu; diyafram (koyu lastik) hava tarafına esner
    dy = disk_mesh("diyafram", 0.0, -0.01, lastik)
    dy.modifiers.new("kal", "SOLIDIFY").thickness = 0.006
    su_t = malzeme("su_t", (0.2, 0.55, 1.0), puruz=0.2, isik=0.12, isik_renk=(0.2, 0.5, 1.0), alfa=0.85)
    YON = -0.012
    su_dolu = silindir("su_dolu", (0, (-L / 2 + YON) / 2, 0), R * 0.99, L / 2 + YON, su_t, "y", 96)
    # su merceği: düz ön yüz (YON) ile diyafram arasını doldurur; diyafram esneyince birlikte büyür (siyah boşluk olmasın)
    me = bpy.data.meshes.new("su_mercek"); bm = bmesh.new(); halka, seg = 10, 64
    on_m = bm.verts.new((0, YON, 0)); ar_m = bm.verts.new((0, -0.01, 0)); on_p = ar_p = None; arka_v = [ar_m]
    for h in range(1, halka + 1):
        r = R * 0.985 * h / halka; on_c, ar_c = [], []
        for s_ in range(seg):
            a_ = 2 * math.pi * s_ / seg; x_, z_ = r * math.cos(a_), r * math.sin(a_)
            on_c.append(bm.verts.new((x_, YON, z_))); ar_c.append(bm.verts.new((x_, -0.01 * (1 - (r / R) ** 2), z_)))
        arka_v += ar_c
        for s_ in range(seg):
            n_ = (s_ + 1) % seg
            if on_p is None:
                bm.faces.new((on_m, on_c[n_], on_c[s_])); bm.faces.new((ar_m, ar_c[s_], ar_c[n_]))
            else:
                bm.faces.new((on_p[s_], on_p[n_], on_c[n_], on_c[s_])); bm.faces.new((ar_p[s_], ar_c[s_], ar_c[n_], ar_p[n_]))
        on_p, ar_p = on_c, ar_c
    for s_ in range(seg):
        n_ = (s_ + 1) % seg; bm.faces.new((on_p[s_], ar_p[s_], ar_p[n_], on_p[n_]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.verts.index_update()
    arka_idx = [v.index for v in arka_v]; bm.to_mesh(me); bm.free()
    mercek = bpy.data.objects.new("su_mercek", me); sc.collection.objects.link(mercek); mercek.data.materials.append(su_t)
    # hava tarafı: küçük beyaz zerreler
    hava = []
    for i in range(60):
        r = R * 0.9 * math.sqrt(random.random()); aa = random.random() * 2 * math.pi
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.005, segments=8, ring_count=6, location=(r * math.cos(aa), random.uniform(0.012, L / 2 - 0.008), r * math.sin(aa)))
        o = bpy.context.object; o.data.materials.append(isik_m(f"hava{i}", (0.85, 0.9, 1.0), 1.2)); hava.append(o)
    # bağlantı borusu (su tarafı) ve hava ventili (arka)
    silindir("t_boru", (0, -L / 2 - 0.08, 0), 0.02, 0.16, bakir, "y")
    silindir("t_ventil", (0, L / 2 + 0.04, 0), 0.012, 0.06, pirinc, "y")
    for o in (dis, dy, su_dolu, mercek):
        mm = o.modifiers.new("kes", "BOOLEAN"); mm.operation = "DIFFERENCE"; mm.object = kes; mm.solver = "EXACT"
    for o in hava:
        if o.location.x > 0: o.hide_render = True
    ok("ok_su", (-0.02, -L / 2 - 0.18, 0), (-0.02, -L / 2 - 0.02, 0), 0.01, sicak_m)
    if ANIM:
        # diyafram hava tarafına bombelenir, hava zerreleri arkaya sıkışır, su dolgusu büyür
        dy.shape_key_add(name="Basis"); kb = dy.shape_key_add(name="esner")
        for v_b, v_k in zip(dy.data.shape_keys.key_blocks["Basis"].data, kb.data):
            r = math.hypot(v_b.co.x, v_b.co.z); v_k.co.y = 0.035 * (1 - (r / R) ** 2)
        kb.value = 0; kb.keyframe_insert("value", frame=1); kb.value = 1; kb.keyframe_insert("value", frame=ANIM)
        mercek.shape_key_add(name="Basis"); km = mercek.shape_key_add(name="esner")
        for i_ in arka_idx:
            v_ = km.data[i_]; r = math.hypot(v_.co.x, v_.co.z); v_.co.y = 0.035 * (1 - (r / R) ** 2)
        km.value = 0; km.keyframe_insert("value", frame=1); km.value = 1; km.keyframe_insert("value", frame=ANIM)
        for o in hava:
            o.keyframe_insert("location", frame=1); r = math.hypot(o.location.x, o.location.z)
            o.location.y = max(o.location.y, 0.035 * (1 - (r / R) ** 2) + 0.012) + (L / 2 - 0.008 - o.location.y) * 0.45; o.keyframe_insert("location", frame=ANIM)
        su_dolu.scale = (1, 1, 1); su_dolu.keyframe_insert("scale", frame=1)
    isik((1.2, -1.0, 0.9), (0, 0, 0), 60, 1.2, (1.0, 0.9, 0.8)); isik((-1.0, -0.6, -0.4), (0, 0, 0), 25, 1.5, (0.5, 0.65, 1.0))
    isik((0.4, 1.0, 0.6), (0, 0, 0), 30, 1.0, (0.6, 0.7, 1.0))
    kamera((0.62, -0.42, 0.18), (0.0, 0.0, 0.0), 50, 6.0)
elif SAHNE in ("k4", "k5"):
    # ayrıntı: emniyet ventili / boru bağlantısında sızıntı (karanlık fonda)
    if SAHNE == "k4":
        silindir("v_govde", (0, 0, 0), 0.04, 0.12, pirinc); silindir("v_kol", (0, 0, 0.09), 0.025, 0.06, malzeme("kol", (0.75, 0.1, 0.08), puruz=0.4))
        silindir("v_giris", (-0.12, 0, 0.0), 0.022, 0.16, bakir, "x")
        silindir("v_cikis", (0, 0, -0.12), 0.016, 0.14, malzeme("plastik", (0.85, 0.85, 0.85), puruz=0.5))
        # içerideki yaylı tıpa: basınçla kalkar
        ty = silindir("v_tipa", (0, 0.0, 0.0), 0.02, 0.02, lastik)
        ok("ok_basinc", (-0.26, 0, 0.0), (-0.1, 0, 0.0), 0.012, sicak_m)
        dam = []
        kol = bpy.data.objects["v_kol"]
        silindir("v_mil", (0, 0, 0.08), 0.008, 0.06, celik)  # em4 görsel RET: başlık kalkınca mil görünür, havada durmaz
        for i in range(9):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.016, location=(0, 0, -0.2)); d = bpy.context.object
            d.scale = (1, 1, 1.4); d.data.materials.append(su_m); bpy.ops.object.shade_smooth(); dam.append(d)
        cam = ((0.42, -0.5, 0.12), (0, 0, -0.02), 55)
    else:
        silindir("b1", (-0.15, 0, 0), 0.03, 0.3, malzeme("boru", (0.75, 0.73, 0.7), metal=0.8, puruz=0.35), "x")
        silindir("b2", (0.15, 0, 0), 0.03, 0.3, malzeme("boru2", (0.75, 0.73, 0.7), metal=0.8, puruz=0.35), "x")
        silindir("rakor", (0, 0, 0), 0.042, 0.07, pirinc, "x", 6)
        dam = []
        for i in range(4):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.011, location=(0.005, 0, -0.045)); d = bpy.context.object
            d.scale = (1, 1, 1.3); d.data.materials.append(su_m); bpy.ops.object.shade_smooth(); dam.append(d)
        # zeminde küçük birikinti
        bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=0.002, location=(0.01, 0, -0.42)); bk = bpy.context.object; bk.scale = (1.3, 1, 1)
        bk.data.materials.append(su_m)
        kutu("zemin_d", (0, 0, -0.43), (2, 2, 0.02), parke)
        cam = ((0.38, -0.55, 0.05), (0, 0, -0.12), 45)
    if ANIM:
        for i, d in enumerate(dam):
            f0 = (4 + int(i * (ANIM - 16) / len(dam))) if SAHNE == "k4" else 1 + int(i * ANIM / len(dam)); z0 = d.location.z
            d.scale = (0.01, 0.01, 0.01); d.keyframe_insert("scale", frame=1); d.keyframe_insert("scale", frame=max(f0, 1))
            d.location.z = z0; d.keyframe_insert("location", frame=max(f0, 1))
            d.scale = (1, 1, 1.4); d.keyframe_insert("scale", frame=f0 + 6)
            d.location.z = z0 - 0.04; d.keyframe_insert("location", frame=f0 + 6)
            d.location.z = z0 - 0.42; d.keyframe_insert("location", frame=f0 + 14)
            d.scale = (0.01, 0.01, 0.01); d.keyframe_insert("scale", frame=f0 + 15)
        if SAHNE == "k4":
            ty.keyframe_insert("location", frame=1); ty.location.z = 0.03; ty.keyframe_insert("location", frame=5)
            kol.keyframe_insert("location", frame=1); kol.location.z += 0.03; kol.keyframe_insert("location", frame=5)  # kırmızı başlık kalkar
    else:
        for i, d in enumerate(dam): d.location.z -= 0.06 * i; d.scale = (1, 1, 1.4) if i < 3 else (0.01,) * 3
    isik((0.8, -0.8, 0.6), (0, 0, 0), 45, 1.0, (1.0, 0.9, 0.8)); isik((-0.8, -0.4, 0.2), (0, 0, 0), 20, 1.2, (0.5, 0.65, 1.0))
    kamera(*cam, 5.0)

if SAHNE == "k7":
    # manometre yakın plan: ibre yeşil bölgeden kırmızıya iner (rakam yok)
    kutu("panel7", (0, 0.02, 0), (0.6, 0.03, 0.36), beyaz, 0.01)
    piv = manometre((0, 0.0, 0.0), 0.09, 20)
    if ANIM:
        piv.keyframe_insert("rotation_euler", frame=1); piv.rotation_euler = (0, math.radians(-105), 0); piv.keyframe_insert("rotation_euler", frame=ANIM)
    isik((0.5, -0.8, 0.5), (0, 0, 0), 30, 1.0, (1.0, 0.92, 0.85)); isik((-0.6, -0.5, -0.2), (0, 0, 0), 12, 1.2, (0.6, 0.7, 1.0))
    kamera((0.1, -0.42, 0.06), (0, 0, 0), 50, 8.0)

sc.render.engine = "CYCLES"; sc.cycles.samples = ORNEK; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 12; sc.cycles.transmission_bounces = 12; sc.cycles.transparent_max_bounces = 16
sc.render.resolution_x = W; sc.render.resolution_y = H
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
if ANIM:
    sc.frame_start, sc.frame_end = 1, ANIM; sc.render.filepath = CIKTI + "_"; bpy.ops.render.render(animation=True)
else:
    sc.render.filepath = CIKTI; bpy.ops.render.render(write_still=True)
print("tamam", CIKTI)
