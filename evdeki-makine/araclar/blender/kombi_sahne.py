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
import bpy, bmesh, math, sys, random, os
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
SAHNE, CIKTI, W, H, ORNEK = a[0], a[1], int(a[2]), int(a[3]), int(a[4])
ANIM = int(a[a.index("--anim") + 1]) if "--anim" in a else 0
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100  # etiket yerleşimi kadraj oranını bilsin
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
YATAY_KAM = {"k1": ((0.55, -2.7, 1.38), (0.38, -0.1, 1.3), 26), "k1b": ((0.3, -1.45, 1.58), (KX, KY, KZ + 0.02), 30),
             "k2": ((0.6, -3.1, 1.12), (0.42, -0.05, 1.06), 24), "k6": ((0.6, -2.5, 1.42), (0.3, KY, 1.36), 28)}


DIKEY_KAM = {   # Shorts (dikey) için yatay tasarlanan ayrıntı sahnelerinin kadrajı
    "u6": ((0.05, -1.35, 0.1), (-0.04, 0, 0.04), 52),
    "u4": ((0.1, -1.45, 0.2), (0.07, 0, 0.0), 34),
    "u3": ((0.15, -1.8, 0.3), (0, 0, 0.2), 38),
}


def kamera(kp, hp, lens, f=None):
    if not YATAY and SAHNE in DIKEY_KAM: kp, hp, lens = DIKEY_KAM[SAHNE]
    if YATAY:
        if SAHNE in YATAY_KAM: kp, hp, lens = YATAY_KAM[SAHNE]
        else: lens = lens * 0.72   # ayrıntı çekimleri: yatayda biraz geniş
    bpy.ops.object.empty_add(location=hp); hd = bpy.context.object
    bpy.ops.object.camera_add(location=kp); k = bpy.context.object; sc.camera = k
    k.constraints.new("TRACK_TO").target = hd; k.data.lens = lens
    if f:
        k.data.dof.use_dof = True; k.data.dof.focus_object = hd; k.data.dof.aperture_fstop = f * 2.2  # 8 Ara: yakın planlar daha net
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


PARCA = {}      # ad → {"nes": [nesneler], "hedef": (x,y,z), "yazi": "Türkçe ad"}
ETIKET = []     # (yazi, hedef, yön) — sahne sonunda kameraya dönük kurulur
VURGU = set()   # öne çıkan parça adları (boşsa hiçbiri soluk değil)


def parca(ad, yazi, hedef):
    PARCA.setdefault(ad, {"nes": [], "hedef": hedef, "yazi": yazi})
    return PARCA[ad]["nes"]


def topla(liste, *nes):
    for o in nes: liste.append(o)
    return nes[0] if len(nes) == 1 else nes


def somun(ad, mrk, r, eksen, liste):
    return topla(liste, silindir(ad, mrk, r, r * 0.9, pirinc, eksen, 6))


def kombi(kapakli=False, ic=True):
    """Ayrıntılı kombi (8 Ara, kanal sahibi: 'modeller düz, ne nedir anlaşılmıyor'). Parçalar PARCA'ya kayıtlı → etiket + vurgu."""
    p = {}
    t = 0.012
    x0, z0 = KX, KZ
    gv = parca("govde", "Kombi", (x0 + KW / 2, YF, z0 + 0.2))
    p["arka"] = topla(gv, kutu("k_arka", (x0, -0.02 - t / 2, z0), (KW, t, KH), beyaz))
    for s_ in (-1, 1):
        p[f"yan{s_}"] = topla(gv, kutu(f"k_yan{s_}", (x0 + s_ * (KW / 2 - t / 2), KY, z0), (t, KD, KH), beyaz, 0.004))
    p["ust"] = topla(gv, kutu("k_ust", (x0, KY, z0 + KH / 2 - t / 2), (KW, KD, t), beyaz, 0.004))
    p["alt"] = topla(gv, kutu("k_alt", (x0, KY, z0 - KH / 2 + t / 2), (KW, KD, t), beyaz, 0.004))
    p["kapak"] = kutu("k_kapak", (x0, YF + t / 2, z0), (KW, t, KH), beyaz if kapakli else kapak_m, 0.006)
    if not kapakli and SAHNE != "k6": p["kapak"].hide_render = True
    topla(gv, kutu("k_panel", (x0, YF - 0.005, z0 - KH / 2 + 0.05), (KW - 0.04, 0.012, 0.07), malzeme("panel", (0.75, 0.76, 0.78), puruz=0.3), 0.004))
    mn = parca("gosterge", "Basınç göstergesi", (x0 - 0.1, YF - 0.015, z0 - KH / 2 + 0.05))
    n0 = len(bpy.data.objects); manometre((x0 - 0.1, YF - 0.012, z0 - KH / 2 + 0.05), 0.026, 0); mn += list(bpy.data.objects)[n0:]
    if not ic:
        return p
    zb, ze, zp = z0 - 0.1, z0 + 0.03, z0 - KH / 2 + 0.14
    yalitim = malzeme("yalitim", (0.62, 0.6, 0.56), puruz=0.9)
    # yanma odası: arka ve yan yalıtım levhaları
    yo = parca("yanma", "Yanma odası", (x0 - 0.17, KY - 0.06, zb + 0.07))
    topla(yo, kutu("yo_arka", (x0 - 0.05, -0.05, ze - 0.04), (0.27, 0.01, 0.26), yalitim, 0.003))
    for s_ in (-1, 1): topla(yo, kutu(f"yo_yan{s_}", (x0 - 0.05 + s_ * 0.135, KY + 0.03, ze - 0.04), (0.008, 0.2, 0.26), yalitim, 0.003))
    # brülör: 7 rampa + manifold, her rampada alev sırası
    br = parca("brulor", "Brülör", (x0 + 0.06, KY - 0.06, zb))
    topla(br, kutu("br_manifold", (x0 - 0.05, KY + 0.075, zb - 0.012), (0.24, 0.02, 0.02), celik, 0.004))
    for i in range(7):
        bx = x0 - 0.05 - 0.09 + i * 0.03
        topla(br, kutu(f"br_rampa{i}", (bx, KY, zb), (0.018, 0.15, 0.022), malzeme("rampa", (0.7, 0.72, 0.75), metal=0.8, puruz=0.3), 0.006))
        for j in range(5):
            by = KY - 0.06 + j * 0.03
            bpy.ops.mesh.primitive_cone_add(radius1=0.007, depth=0.03, location=(bx, by, zb + 0.026)); c = bpy.context.object; c.data.materials.append(alev_m)
            bpy.ops.mesh.primitive_cone_add(radius1=0.004, depth=0.022, location=(bx, by, zb + 0.048)); c = bpy.context.object; c.data.materials.append(alev2_m)
    # gaz vanası (brülörün solunda, siyah gövde + bobin)
    gvn = parca("gazvana", "Gaz vanası", (x0 - 0.2, KY - 0.04, zb - 0.06))
    topla(gvn, kutu("gaz_vanasi", (x0 - 0.17, KY + 0.02, zb - 0.06), (0.05, 0.05, 0.04), koyu, 0.005))
    topla(gvn, silindir("gaz_bobin", (x0 - 0.17, KY - 0.015, zb - 0.06), 0.014, 0.025, malzeme("bobin", (0.15, 0.15, 0.17), puruz=0.5), "y"))
    topla(gvn, boru("gaz_hatti", [(x0 - 0.17, KY + 0.02, zb - 0.08), (x0 - 0.17, KY + 0.02, z0 - KH / 2 - 0.2)], 0.007, malzeme("gaz_boru", (0.85, 0.75, 0.2), metal=0.5, puruz=0.35)))
    topla(gvn, boru("gaz_br", [(x0 - 0.145, KY + 0.02, zb - 0.06), (x0 - 0.12, KY + 0.075, zb - 0.06), (x0 - 0.12, KY + 0.075, zb - 0.02)], 0.006, celik))
    # alev çubuğu ve ateşleme elektrodu (seramik tabanlı)
    ac = parca("cubuk", "Alev çubuğu", (x0 + 0.085, KY - 0.02, zb + 0.06))
    topla(ac, silindir("alev_cubugu_k", (x0 + 0.075, KY - 0.03, zb + 0.04), 0.0025, 0.07, celik), silindir("cubuk_seramik", (x0 + 0.075, KY - 0.03, zb + 0.0), 0.007, 0.02, malzeme("seramik_k", (0.93, 0.91, 0.86), puruz=0.6)))
    # birincil eşanjör: ince kanatlar + kıvrımlı bakır boru (U dönüşler)
    es = parca("esanjor", "Eşanjör", (x0 + 0.08, KY - 0.06, ze + 0.02))
    for i in range(24):
        topla(es, kutu(f"kanat{i}", (x0 - 0.05 - 0.11 + i * 0.0096, KY, ze), (0.0025, 0.13, 0.1), malzeme("kanat_m", (0.78, 0.8, 0.83), metal=0.7, puruz=0.3)))
    for k, dz in enumerate((-0.03, 0.0, 0.03)):
        topla(es, silindir(f"es_boru{k}", (x0 - 0.05, KY + (-0.035 if k % 2 == 0 else 0.035), ze + dz), 0.008, 0.26, bakir, "x"))
    for k, (xx, dz) in enumerate(((x0 + 0.08, -0.015), (x0 - 0.18, 0.015))):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.035, minor_radius=0.008, location=(xx, KY, ze + dz), rotation=(0, 0, 0)); u_ = bpy.context.object
        u_.rotation_euler = (0, math.radians(90), 0); u_.data.materials.append(bakir); bpy.ops.object.shade_smooth(); topla(es, u_)
    # fan (salyangoz gövde) ve eş merkezli baca
    fn = parca("fan", "Fan", (x0 + 0.06, KY - 0.04, z0 + 0.2))
    topla(fn, silindir("fan_govde", (x0 - 0.05, KY, z0 + 0.2), 0.055, 0.07, malzeme("fan_m", (0.25, 0.27, 0.3), puruz=0.4), "y", 48))
    topla(fn, kutu("fan_cikis", (x0 - 0.05, KY, z0 + 0.26), (0.06, 0.06, 0.06), malzeme("fan_m2", (0.25, 0.27, 0.3), puruz=0.4), 0.006))
    topla(fn, silindir("fan_motor", (x0 - 0.05, KY - 0.05, z0 + 0.2), 0.025, 0.04, koyu, "y"))
    topla(fn, kutu("davlumbaz", (x0 - 0.05, KY, z0 + 0.135), (0.27, 0.15, 0.04), celik, 0.006))
    bc = parca("baca", "Baca", (x0 - 0.0, KY, z0 + KH / 2 + 0.2))
    topla(bc, silindir("baca", (x0 - 0.05, KY, z0 + KH / 2 + 0.12), 0.05, 0.32, beyaz), silindir("baca_ic", (x0 - 0.05, KY, z0 + KH / 2 + 0.29), 0.03, 0.02, celik))
    # genleşme tankı: yuvarlak kenarlı kırmızı, kelepçe ve hava ventili
    tk = parca("tank", "Genleşme tankı", (x0 + 0.21, -0.07, z0 + 0.17))
    tnk = silindir("tank", (x0 + 0.13, -0.02 - 0.05, z0 + 0.12), 0.075, 0.05, tank_m, "y", 64)
    bv = tnk.modifiers.new("bv", "BEVEL"); bv.width = 0.018; bv.segments = 6; topla(tk, tnk); p["tank"] = tnk
    topla(tk, silindir("tank_ventil", (x0 + 0.13, -0.1, z0 + 0.12), 0.006, 0.015, pirinc, "y"))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.077, minor_radius=0.004, location=(x0 + 0.13, -0.07, z0 + 0.12), rotation=(math.radians(90), 0, 0)); kl = bpy.context.object
    kl.data.materials.append(celik); topla(tk, kl)
    topla(tk, boru("tank_boru", [(x0 + 0.13, -0.07, z0 + 0.045), (x0 + 0.13, -0.07, z0 - 0.05), (x0 + 0.1, KY, z0 - 0.05)], 0.006, bakir))
    # pompa: salyangoz gövde + çıkış ağzı + kanatlı motor + klemens kutusu
    pm = parca("pompa", "Pompa", (x0 - 0.2, KY - 0.07, zp + 0.02))
    pg = silindir("pompa", (x0 - 0.12, KY, zp), 0.038, 0.05, pompa_m, "y", 48); bv = pg.modifiers.new("bv", "BEVEL"); bv.width = 0.006; bv.segments = 3; topla(pm, pg); p["pompa"] = pg
    topla(pm, silindir("pompa_agiz", (x0 - 0.12, KY, zp + 0.045), 0.014, 0.03, pompa_m))
    topla(pm, silindir("pompa_motor", (x0 - 0.12, KY - 0.06, zp), 0.03, 0.07, koyu, "y", 32))
    for i in range(10):
        a_ = i * math.pi / 5; topla(pm, kutu(f"pm_kanat{i}", (x0 - 0.12 + 0.031 * math.cos(a_), KY - 0.06, zp + 0.031 * math.sin(a_)), (0.004, 0.06, 0.004), koyu))
    topla(pm, kutu("pm_klemens", (x0 - 0.12, KY - 0.06, zp + 0.038), (0.03, 0.035, 0.016), malzeme("klemens", (0.12, 0.12, 0.13), puruz=0.5), 0.003))
    # otomatik hava purjörü (pompa üstünde küçük pirinç)
    pj = parca("purjor", "Otomatik purjör", (x0 - 0.17, KY + 0.02, zp + 0.1))
    topla(pj, silindir("purjor", (x0 - 0.12, KY, zp + 0.075), 0.01, 0.028, pirinc), silindir("purjor_kapak", (x0 - 0.12, KY, zp + 0.093), 0.006, 0.008, malzeme("pj_kapak", (0.1, 0.1, 0.1), puruz=0.5)))
    # plakalı eşanjör: dalgalı plakalar, uç plakalar, cıvatalar, bağlantı ağızları
    pl = parca("plaka", "Plakalı eşanjör", (x0 + 0.01, KY - 0.08, zp + 0.07))
    for i in range(14):
        topla(pl, kutu(f"plaka{i}", (x0 + 0.01, KY - 0.04 + i * 0.006, zp), (0.07, 0.0035, 0.11), malzeme("plaka_m", (0.8, 0.82, 0.85), metal=0.8, puruz=0.25), 0.002))
    for yy in (KY - 0.048, KY + 0.044): topla(pl, kutu(f"uc_plaka{yy}", (x0 + 0.01, yy, zp), (0.08, 0.008, 0.12), malzeme("uc_plaka", (0.35, 0.37, 0.4), puruz=0.4), 0.003))
    for dx in (-0.034, 0.034):
        for dz in (-0.054, 0.054): topla(pl, silindir(f"civata{dx}{dz}", (x0 + 0.01 + dx, KY, zp + dz), 0.003, 0.1, celik, "y", 12))
    for dx in (-0.02, 0.02):
        for dz in (-0.035, 0.035): topla(pl, silindir(f"pl_agiz{dx}{dz}", (x0 + 0.01 + dx, KY - 0.06, zp + dz), 0.006, 0.02, pirinc, "y"))
    # yönlendirme vanası: pirinç gövde + beyaz motor başlığı + kablo
    vn = parca("vana", "Yönlendirme vanası", (x0 + 0.1, KY - 0.06, zp + 0.06))
    topla(vn, kutu("vana", (x0 + 0.1, KY, zp - 0.02), (0.045, 0.045, 0.04), pirinc, 0.006))
    topla(vn, silindir("vana_motor", (x0 + 0.1, KY, zp + 0.02), 0.02, 0.04, beyaz))
    topla(vn, boru("vana_kablo", [(x0 + 0.1, KY, zp + 0.04), (x0 + 0.1, KY + 0.05, zp + 0.06), (x0 + 0.05, KY + 0.1, zp + 0.06)], 0.002, koyu))
    # emniyet ventili: altıgen pirinç gövde + kırmızı başlık
    vt = parca("ventil", "Emniyet ventili", (x0 + 0.2, KY - 0.03, zp + 0.02))
    vtl = silindir("ventil", (x0 + 0.17, KY + 0.03, zp - 0.03), 0.014, 0.05, pirinc, "z", 6); topla(vt, vtl); p["ventil"] = vtl
    topla(vt, silindir("ventil_kol", (x0 + 0.17, KY + 0.03, zp + 0.005), 0.01, 0.02, malzeme("kirmizi_kol", (0.75, 0.1, 0.08), puruz=0.4)))
    topla(vt, boru("tahliye", [(x0 + 0.17, KY + 0.03, zp - 0.055), (x0 + 0.17, KY + 0.03, z0 - KH / 2 - 0.25)], 0.006, malzeme("plastik", (0.85, 0.85, 0.85), puruz=0.5)))
    # elektronik kart (arka alt, yeşil)
    ek = parca("kart", "Elektronik kart", (x0 - 0.02, -0.04, zp - 0.07))
    topla(ek, kutu("kart", (x0 + 0.02, -0.03, zp - 0.065), (0.16, 0.006, 0.06), malzeme("pcb", (0.05, 0.3, 0.12), puruz=0.5), 0.002))
    for i in range(9):
        topla(ek, kutu(f"kart_parca{i}", (x0 - 0.05 + i * 0.018, -0.036, zp - 0.065 + (0.012 if i % 2 else -0.01)), (0.01, 0.006, 0.01), malzeme(f"kp{i % 3}", ((0.1, 0.1, 0.1), (0.75, 0.75, 0.78), (0.7, 0.55, 0.2))[i % 3], puruz=0.4)))
    # iç bakır borular + rakor somunları (açık uç yok)
    bo = parca("boru", "Borular", (x0 - 0.2, KY, ze - 0.03))
    topla(bo, boru("ic1", [(x0 - 0.12, KY, zp + 0.06), (x0 - 0.195, KY, zp + 0.06), (x0 - 0.195, KY, ze - 0.03), (x0 - 0.17, KY, ze - 0.03)], 0.007, bakir))
    topla(bo, boru("ic2", [(x0 + 0.07, KY, ze + 0.03), (x0 + 0.1, KY, ze + 0.03), (x0 + 0.1, KY, zp)], 0.007, bakir))
    topla(bo, boru("ic3", [(x0 + 0.078, KY, zp - 0.02), (x0 + 0.05, KY, zp - 0.02)], 0.007, bakir))
    topla(bo, boru("ic4", [(x0 - 0.03, KY, zp), (x0 - 0.082, KY, zp)], 0.007, bakir))
    topla(bo, boru("ic5", [(x0 + 0.122, KY, zp - 0.02), (x0 + 0.17, KY, zp - 0.02), (x0 + 0.17, KY + 0.03, zp - 0.02)], 0.006, bakir))
    for i, (pp, ek_) in enumerate((((x0 - 0.17, KY, ze - 0.03), "x"), ((x0 + 0.07, KY, ze + 0.03), "x"), ((x0 + 0.1, KY, zp + 0.0), "z"), ((x0 - 0.082, KY, zp), "x"), ((x0 + 0.05, KY, zp - 0.02), "x"))):
        somun(f"somun{i}", pp, 0.011, ek_, bo)
    # alttan çıkan bağlantılar: rakorlar
    for i, xx in enumerate((x0 - 0.06, x0 + 0.06, x0 - 0.17, x0 + 0.17)):
        somun(f"alt_rakor{i}", (xx, KY + 0.04 if abs(xx - x0) < 0.1 else KY + 0.02, ZA_ - 0.008), 0.014, "z", bo)
    return p


ZA_ = KZ - KH / 2


def merkez(ad):
    bpy.context.view_layer.update(); pts = []
    for o in PARCA[ad]["nes"]:
        if o is None or o.type not in ("MESH", "CURVE"): continue
        if ad == "gazvana" and not o.name.startswith(("gaz_vanasi", "gaz_bobin")): continue   # çizgi vana gövdesinde bitsin, boruda değil
        pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    if not pts: return Vector(PARCA[ad]["hedef"])
    return sum(pts, Vector()) / len(pts)


def etiket(ad, yon=(0.12, 0.0, 0.06)):
    """PARCA'daki parçanın adını, yanına ince çizgiyle koy (sahne sonunda kurulur)."""
    if ad in PARCA: ETIKET.append((PARCA[ad]["yazi"], ("parca", ad), yon))


SABIT = {}   # etiket yazısı → elle verilen ekran konumu (x, y), sahne/yön bazında


def etiket_serbest(yazi, hedef, yon=(0.12, 0.0, 0.06), sabit=None):
    ETIKET.append((yazi, hedef, yon))
    if sabit: SABIT[yazi] = sabit


def etiketleri_kur(kam, olcek=1.0):
    """Etiketleri ekran düzleminde yerleştir: kadraj içinde, birbirine binmeden, kameraya yakın (hiçbir parçanın arkasında kalmaz)."""
    if not ETIKET: return
    kam.data.dof.use_dof = False   # etiketler kameraya yakın: bulanık kalmasın
    from bpy_extras.object_utils import world_to_camera_view
    font = bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf")
    yaz_m = isik_m("etiket_yazi", (1, 1, 1), 2.2); hap_m = isik_m("etiket_hap", (0.02, 0.035, 0.09), 1.0); cizgi_m = isik_m("etiket_cizgi", (1.0, 0.75, 0.3), 2.0)
    kol = bpy.data.collections.new("etiketler"); sc.collection.children.link(kol)
    bpy.context.view_layer.update()
    mw = kam.matrix_world; kl = Vector(mw.translation)
    sag = (mw.to_3x3() @ Vector((1, 0, 0))).normalized(); ust = (mw.to_3x3() @ Vector((0, 1, 0))).normalized(); ileri = (mw.to_3x3() @ Vector((0, 0, -1))).normalized()
    def olcu(D):   # D derinliğinde kadrajın gerçek genişlik/yüksekliği (projeksiyonla ölçülür)
        c = kl + ileri * D; qx = world_to_camera_view(sc, kam, c + sag * 0.01); qy = world_to_camera_view(sc, kam, c + ust * 0.01)
        return 0.01 / max(abs(qx.x - 0.5), 1e-6), 0.01 / max(abs(qy.y - 0.5), 1e-6)
    def ekrandan(x, y, D):
        fw_, fh_ = olcu(D); return kl + ileri * D + sag * (x - 0.5) * fw_ + ust * (y - 0.5) * fh_
    yerlesen = []; cizgiler = []
    bant = (0.06, 0.2) if YATAY else (0.17, 0.33)   # altyazı bandı — etiket girmesin
    X_LIM = (0.04, 0.96) if YATAY else (0.05, 0.86)  # dikey: sağdaki Shorts düğmeleri
    Y_LIM = (0.06, 0.94) if YATAY else (0.21, 0.93)  # dikey: alt %20 Shorts başlık/kanal adı alanı
    def ekran_kutu(nesneler, pay=0.0):
        xs_, ys_ = [], []
        for o in nesneler:
            if o is None or o.type not in ("MESH", "CURVE") or o.hide_render: continue
            for c in o.bound_box:
                v_ = world_to_camera_view(sc, kam, o.matrix_world @ Vector(c))
                if v_.z > 0: xs_.append(v_.x); ys_.append(v_.y)
        if not xs_: return None
        return (min(xs_) - pay, min(ys_) - pay, max(xs_) + pay, max(ys_) + pay)
    def nokta_kutu(p_, r_=0.03):
        v_ = world_to_camera_view(sc, kam, Vector(p_)); ry_ = r_ * (W / H if not YATAY else 1.0) if False else r_
        return (v_.x - r_, v_.y - ry_, v_.x + r_, v_.y + ry_)
    def ortu(a, b):
        return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    def kesisir(r_, x1, y1, x2, y2):
        for t_ in [k_ / 12 for k_ in range(13)]:
            px_, py_ = x1 + (x2 - x1) * t_, y1 + (y2 - y1) * t_
            if r_[0] < px_ < r_[2] and r_[1] < py_ < r_[3]: return True
        return False
    def capraz(a, b, c, d):
        def yon_(p, q, r): return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return yon_(a, b, c) * yon_(a, b, d) < 0 and yon_(c, d, a) * yon_(c, d, b) < 0
    engeller = []   # (ekran kutusu, ağırlık)
    for ad_, v_ in PARCA.items():
        if ad_ in ("govde", "yanma", "boru"): continue
        k_ = ekran_kutu(v_["nes"])
        if k_ and (k_[2] - k_[0]) < 0.6: engeller.append((k_, 1.0))
    for (_, hedef_, _) in ETIKET:
        if isinstance(hedef_, tuple) and hedef_ and hedef_[0] == "parca":
            k_ = ekran_kutu(PARCA[hedef_[1]]["nes"], 0.01)
        else:
            k_ = nokta_kutu(hedef_)
        if k_: engeller.append((k_, 3.0))
    for o in sc.objects:   # eylem nesneleri: oklar, damlalar, petek, gösterge
        if o.type == "MESH" and not o.hide_render and o.name.startswith(("ok", "Sphere", "petek", "mano", "ibre", "v_")):
            k_ = ekran_kutu([o], 0.008)
            if k_ and (k_[2] - k_[0]) < 0.5: engeller.append((k_, 2.0))
    if not any(v["nes"] for v in PARCA.values()):   # ayrıntı sahnesi (kombi yok): görünen her nesne engel
        for o in sc.objects:
            if o.type == "MESH" and not o.hide_render and not o.name.startswith(("Cone", "akim")):
                k_ = ekran_kutu([o], 0.004)
                if k_ and (k_[2] - k_[0]) < 0.6 and (k_[3] - k_[1]) < 0.6: engeller.append((k_, 1.5))
    for o in sc.objects:   # alevler ve akım: her biri ayrı yasak bölge (görsel RET: etiket alevlerin üstüne biniyordu)
        if o.type == "MESH" and not o.hide_render and o.name.startswith(("Cone", "akim")):
            k_ = ekran_kutu([o], 0.006)
            if k_: engeller.append((k_, 3.0))
    for p_ in ENGEL.get(SAHNE, []): engeller.append((nokta_kutu(p_, 0.03), 1.2 if SAHNE == "k2" else 4.0))
    for i, (yazi, hedef, yon) in enumerate(ETIKET):
        h = merkez(hedef[1]) if isinstance(hedef, tuple) and hedef and hedef[0] == "parca" else Vector(hedef)
        q = world_to_camera_view(sc, kam, h + Vector(yon) * olcek); qh = world_to_camera_view(sc, kam, h)
        D = max(qh.z * 0.45, 0.05)                      # kameraya yakın derinlik
        fw, fh = olcu(D)
        boy = fh * (0.04 if YATAY else 0.031)
        cu = bpy.data.curves.new(f"et{i}", "FONT"); cu.body = yazi; cu.font = font; cu.size = boy; cu.align_x = "CENTER"; cu.align_y = "CENTER"
        to = bpy.data.objects.new(f"et{i}", cu); kol.objects.link(to); to.data.materials.append(yaz_m)
        bpy.context.view_layer.update()
        gen_ = max(to.dimensions.x, len(yazi) * boy * 0.56)
        wn = (gen_ + boy * 1.0) / fw; hn = boy * 1.7 / fh
        # aday tarama: etiket hiçbir hedefin, parçanın ya da eylemin (damla, ok) üstüne binmesin; kenar boşluklarına, uzun çizgiyle
        best = None
        xs = [x0_ + k_ * 0.025 for k_ in range(41) for x0_ in [X_LIM[0] + wn / 2] if x0_ + k_ * 0.025 <= X_LIM[1] - wn / 2] or [0.5]
        ys = [Y_LIM[0] + hn / 2 + k_ * 0.02 for k_ in range(60) if Y_LIM[0] + hn / 2 + k_ * 0.02 <= Y_LIM[1] - hn / 2] or [0.5]
        for x_ in xs:
            for y_ in ys:
                if bant[0] - hn / 2 - 0.005 < y_ < bant[1] + hn / 2 + 0.005: continue
                r_ = (x_ - wn / 2 - 0.008, y_ - hn / 2 - 0.006, x_ + wn / 2 + 0.008, y_ + hn / 2 + 0.006)
                c_ = sum(ortu(r_, e_) * w_ for e_, w_ in engeller) * 40
                c_ += sum(ortu(r_, (b_[0] - b_[2] / 2 - 0.012, b_[1] - b_[3] / 2 - 0.01, b_[0] + b_[2] / 2 + 0.012, b_[1] + b_[3] / 2 + 0.01)) for b_ in yerlesen) * 4000
                for (cx_, cy_, ex_, ey_) in cizgiler:   # başka etiketin çizgisini kesmesin, çizgiler çaprazlanmasın
                    if kesisir(r_, cx_, cy_, ex_, ey_): c_ += 0.6
                    if capraz((qh.x, qh.y), (x_, y_), (cx_, cy_), (ex_, ey_)): c_ += 0.8
                for b_ in yerlesen:   # kendi çizgisi başka etiketin üstünden geçmesin
                    if kesisir((b_[0] - b_[2] / 2, b_[1] - b_[3] / 2, b_[0] + b_[2] / 2, b_[1] + b_[3] / 2), qh.x, qh.y, x_, y_): c_ += 0.6
                for e_, w_ in engeller:   # çizgi parçaların/eylemin üstünden geçmesin (kendi hedefi hariç)
                    if w_ >= 2 and not (e_[0] <= qh.x <= e_[2] and e_[1] <= qh.y <= e_[3]):
                        ic_ = (e_[0] + 0.25 * (e_[2] - e_[0]), e_[1] + 0.25 * (e_[3] - e_[1]), e_[2] - 0.25 * (e_[2] - e_[0]), e_[3] - 0.25 * (e_[3] - e_[1]))
                        if kesisir(ic_, qh.x, qh.y, x_, y_): c_ += 0.15
                d_ = math.hypot(x_ - qh.x, (y_ - qh.y) * (H / W)); c_ += 1.5 * max(0.0, d_ - 0.13) + 0.6 * max(0.0, 0.06 - d_) + 0.15 * math.hypot(x_ - q.x, y_ - q.y)
                if best is None or c_ < best[0]: best = (c_, x_, y_)
        x, y = best[1], best[2]
        if yazi in SABIT: x, y = SABIT[yazi]   # elle yerleşim (otomatik tarama bu sahnede yetersiz)
        print("ETIKET", yazi, "hedef", round(qh.x, 3), round(qh.y, 3), "yer", round(x, 3), round(y, 3), "maliyet", round(best[0], 3))
        cizgiler.append((qh.x, qh.y, x, y))
        yerlesen.append((x, y, wn, hn))
        uc = ekrandan(x, y, D)
        bpy.ops.object.empty_add(location=uc); em = bpy.context.object
        em.rotation_euler = mw.to_euler()               # kamerayla aynı yöne bakar
        to.parent = em; to.location = (0, 0, boy * 0.05)
        bpy.ops.mesh.primitive_plane_add(size=1); hp = bpy.context.object; kol.objects.link(hp); sc.collection.objects.unlink(hp)
        hp.parent = em; hp.scale = (gen_ + boy * 1.0, boy * 1.7, 1); hp.data.materials.append(hap_m)
        bv = hp.modifiers.new("bv", "BEVEL"); bv.affect = "VERTICES"; bv.width = boy * 0.5; bv.segments = 6
        # çizgi: hedeften hapın kenarına
        hd_ = ekrandan(qh.x, qh.y, D * 1.02); uc2 = ekrandan(x, y, D * 1.02)   # çizgi hapın arkasında: yazının üstünden geçmez
        v = uc2 - hd_; L = v.length
        if L > boy:
            bpy.ops.mesh.primitive_cylinder_add(radius=boy * 0.06, depth=L, location=hd_ + v / 2); cz = bpy.context.object
            cz.rotation_euler = v.to_track_quat("Z", "Y").to_euler(); cz.data.materials.append(cizgi_m); kol.objects.link(cz); sc.collection.objects.unlink(cz); cz.visible_shadow = False
        bpy.ops.mesh.primitive_uv_sphere_add(radius=boy * 0.2, location=hd_); nk = bpy.context.object; nk.data.materials.append(cizgi_m)
        kol.objects.link(nk); sc.collection.objects.unlink(nk)
        for o in (to, hp, nk): o.visible_shadow = False
    try:   # konturu etiketlere çizme
        ls = sc.view_layers[0].freestyle_settings.linesets
        if not ls: ls.new("kontur")
        ls[0].select_by_collection = True; ls[0].collection = kol; ls[0].collection_negation = "EXCLUSIVE"
    except Exception as e_:
        print("etiket kontur", e_)


def vurgula():
    """VURGU dışındaki kombi parçaları soluk, yarı saydam (x-ray); vurgulanan parça hafif parlar."""
    if not VURGU: return
    hayalet = malzeme("hayalet", (0.45, 0.5, 0.6), puruz=0.5, alfa=0.07)
    for ad, v in PARCA.items():
        for o in v["nes"]:
            if o is None or not hasattr(o, "data") or o.data is None: continue
            if ad in VURGU:
                continue
            if ad in ("govde", "yanma") : continue
            o.data.materials.clear(); o.data.materials.append(hayalet); o.visible_shadow = False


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
dunya_rengi((0.008, 0.01, 0.02) if (SAHNE in ("k1", "k1b", "k2", "k6") or SAHNE.startswith("kp_")) else (0.03, 0.035, 0.055))  # ayrıntı çekimlerinde metal kararmasın
KP = SAHNE.startswith("kp_")
if SAHNE in ("k1", "k1b", "k2", "k6") or KP:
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
    if SAHNE != "k1b" and not KP:  # durağan iç yakın planda akış noktaları havada asılı görünüyordu
        akis("g", ic_git if SAHNE != "k6" else git, 26, 0.012, sicak_m, 0.025)
        akis("d", don + [(KX - 0.12, KY + 0.04, zp_ - 0.04)], 22, 0.012, soguk_m, 0.025)
    if SAHNE == "k1":
        k, hd = kamera((0.45, -1.9, 1.3), (0.12, -0.1, 1.72), 32, 5.6)
        if ANIM:
            k0 = Vector(k.location); hdv = Vector(hd.location)
            k.keyframe_insert("location", frame=1); k.location = k0 + (hdv - k0) * 0.28; k.keyframe_insert("location", frame=ANIM)
    elif SAHNE == "k1b":
        kamera((0.32, -0.95, 1.45), (KX, KY, KZ - 0.02), 40 if YATAY else 34, 4.0)   # dikey: geri çekildi, etiketlere kenar boşluğu
        k1b_et = (("pompa", (-0.06, -0.04, -0.09)), ("plaka", (0.0, -0.06, -0.12)), ("vana", (0.07, -0.04, -0.11)), ("brulor", (-0.1, -0.04, -0.06)),
                  ("esanjor", (-0.1, -0.04, 0.08)), ("tank", (0.02, -0.04, 0.12)), ("fan", (0.1, -0.04, 0.05)))
        for ad, yon in k1b_et:
            if YATAY or ad in ("pompa", "brulor", "esanjor", "tank"):   # dikey Shorts: basınç hikâyesinin 4 parçası (7 etiket kalabalıktı)
                etiket(ad, yon)
    elif KP:
        ad = SAHNE[3:]; VURGU.add(ad); h = merkez(ad)
        kamera(tuple(h + Vector((0.12, -0.5, 0.05))), tuple(h), 45, 9.0)
        for nm in ("k_yan1", "k_yan-1", "yo_yan1", "yo_yan-1"): bpy.data.objects[nm].hide_render = True
        if ad not in ("brulor", "cubuk", "esanjor", "gazvana"):
            for o in bpy.data.objects:
                if o.name.startswith("Cone"): o.hide_render = True
        etiket(ad, (0.07, -0.04, 0.07))
    elif SAHNE == "k2":
        k, hd = kamera((0.95, -2.7, 1.0), (0.38, -0.05, 0.98), 30 if YATAY else 25, 8.0)   # dikey: etiketlere duvar boşluğu
        for i, (b, s, mm) in enumerate((((KX + 0.13, -0.12, 0.6), (KX + 0.13, -0.12, 0.3), sicak_m), ((PETEK[0] - 0.55, -0.12, 0.3), (PETEK[0] - 0.45, -0.12, 0.3), sicak_m),
                                         ((PETEK[0] + 0.45, -0.12, 0.12), (PETEK[0] + 0.3, -0.12, 0.12), soguk_m), ((KX - 0.13, -0.12, 0.3), (KX - 0.13, -0.12, 0.6), soguk_m))):
            ok(f"ok{i}", b, s, 0.02, mm)
        etiket_serbest("Kombi", (KX + KW / 2, KY, KZ + 0.2), (0.2, 0, 0.1)); etiket_serbest("Petek", (PETEK[0] + 0.3, -0.07, PETEK[1] + 0.45), (0.15, 0, 0.12))
        etiket_serbest("Sıcak gidiş", (KX + 0.13, -0.12, 0.45), (0.25, 0, 0.05)); etiket_serbest("Soğuk dönüş", (KX - 0.13, -0.12, 0.45), (-0.25, 0, 0.05))   # görsel RET: soğuk dönüş mavi oka bağlı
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

# ---------------- uzun video sahneleri (yatay tasarlandı; dikeyde de çalışır)
def isiklar_detay():
    isik((0.8, -0.9, 0.7), (0, 0, 0), 45, 1.2, (1.0, 0.9, 0.8)); isik((-0.8, -0.5, 0.2), (0, 0, 0), 18, 1.2, (0.5, 0.65, 1.0))


def anahtar(o, alan, kareler):
    for f, v in kareler:
        setattr(o, alan, v); o.keyframe_insert(alan, frame=max(1, f))


if SAHNE == "u1":   # termostat ısı ister → kombiye sinyal
    oda(); kombi(kapakli=True, ic=False)
    kutu("termostat", (-0.9, -0.015, 1.5), (0.12, 0.03, 0.12), beyaz, 0.01)
    silindir("t_kadran", (-0.9, -0.032, 1.5), 0.04, 0.006, malzeme("t_k", (0.85, 0.86, 0.88), puruz=0.3), "y")
    led = silindir("t_led", (-0.87, -0.034, 1.455), 0.005, 0.004, isik_m("led", (1.0, 0.45, 0.1), 6.0), "y")
    yol = [(-0.84, -0.04, 1.5), (-0.4, -0.04, 1.5), (KX - KW / 2 - 0.01, -0.04, KZ)]
    akis("sinyal", yol, 10, 0.008, isik_m("sinyal_m", (1.0, 0.6, 0.2), 5.0), 0.03)
    isik((-1.2, -2.2, 2.4), (-0.4, 0, 1.5), 220, 2.0, (1.0, 0.8, 0.6)); isik((1.0, -2.0, 1.6), (-0.4, 0, 1.5), 60, 2.0, (0.5, 0.65, 1.0))
    kamera((-0.45, -2.0, 1.45), (-0.42, 0, 1.5), 32, 5.6)
elif SAHNE in ("u2", "u2b", "u2c", "u9"):   # ateşleme / alev söner, gaz vanası kapanır / u2c: alevden akım geçer / eşanjörde kireç
    kutu("u_brulor", (0, 0, 0), (0.42, 0.14, 0.05), celik, 0.004)
    alevler = []; alev_m.node_tree.nodes["Emission"].inputs[1].default_value = 2.2; alev2_m.node_tree.nodes["Emission"].inputs[1].default_value = 2.0
    for i in range(9):
        x = -0.16 + i * 0.04
        silindir(f"meme{i}", (x, 0, 0.03), 0.006, 0.012, pirinc)
        for j, (rr, hh, mm, dz) in enumerate(((0.012, 0.05, alev_m, 0.06), (0.008, 0.04, alev2_m, 0.095))):
            bpy.ops.mesh.primitive_cone_add(radius1=rr, depth=hh, location=(x, 0, dz)); a_ = bpy.context.object; a_.data.materials.append(mm); alevler.append(a_)
    cubuk = silindir("alev_cubugu", (0.2, 0.02, 0.07), 0.003, 0.09, celik); silindir("cubuk_taban", (0.2, 0.02, 0.025), 0.009, 0.03, malzeme("seramik", (0.92, 0.9, 0.85), puruz=0.6))
    kir_m = malzeme("kirec", (0.9, 0.88, 0.82), puruz=0.9)
    for i in range(18):
        k_ = kutu(f"u_kanat{i}", (-0.19 + i * 0.022, 0, 0.22), (0.005, 0.14, 0.12), bakir)
    silindir("u_esb", (0, 0, 0.19), 0.012, 0.44, bakir, "x"); silindir("u_esb2", (0, 0, 0.25), 0.012, 0.44, bakir, "x")
    vana = kutu("gaz_vana", (-0.3, 0, -0.06), (0.07, 0.06, 0.06), pirinc, 0.005)
    silindir("gaz_boru", (-0.45, 0, -0.06), 0.012, 0.24, celik, "x"); boru("gaz_boru2", [(-0.265, 0, -0.06), (-0.2, 0, -0.06), (-0.2, 0, -0.025)], 0.01, celik)
    kol = kutu("vana_kolu", (-0.3, -0.045, -0.06), (0.012, 0.01, 0.07), malzeme("sari_kol", (0.95, 0.75, 0.1), puruz=0.4))
    bpy.ops.object.select_all(action="DESELECT"); kol.select_set(True); bpy.context.view_layer.objects.active = kol
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")   # görsel RET: kol dünya merkezi etrafında dönüp havaya uçuyordu
    if SAHNE == "u9":
        for i in range(140):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(0.003, 0.008), location=(-0.19 + random.randint(0, 17) * 0.022 + random.choice((-0.003, 0.003)), random.uniform(-0.07, 0.07), random.uniform(0.165, 0.28)))
            bpy.context.object.data.materials.append(kir_m)
        for a_ in alevler: a_.hide_render = True
        kamera((0.25, -0.55, 0.35), (0, 0, 0.2), 45, 6.0)
    else:
        if SAHNE in ("u2b", "u2c") and not YATAY:   # dikey: eşanjör gizli, etiketlere yer (alev ve akım öne çıkar)
            for o in bpy.data.objects:
                if o.name.startswith(("u_kanat", "u_esb")): o.hide_render = True
        if SAHNE in ("u2b", "u2c"):   # em5: çubuk → alev → brülör akımı + kontrol kartı ve kablolar (kart gaz vanasını kapatır)
            akim_m = isik_m("akim_m", (1.0, 0.85, 0.1), 12.0)
            akim_yol = [(0.12, 0.0, 0.03), (0.14, 0.0, 0.06), (0.17, 0.0, 0.09), (0.2, 0.02, 0.112), (0.2, 0.02, 0.03), (0.2, 0.06, -0.02), (0.12, 0.085, -0.09)]   # brülör → alev → çubuk → kablo → kontrol devresi
            akis("akim", akim_yol, 14, 0.008, akim_m, 0.006)
            kart_ = kutu("u_kart", (0.05, 0.09, -0.11), (0.14, 0.008, 0.07), malzeme("pcb_u", (0.05, 0.3, 0.12), puruz=0.5), 0.002)
            for i in range(6):
                kutu(f"u_kp{i}", (-0.0 + i * 0.02, 0.084, -0.11 + (0.012 if i % 2 else -0.01)), (0.01, 0.006, 0.01), malzeme(f"ukp{i % 3}", ((0.1, 0.1, 0.1), (0.75, 0.75, 0.78), (0.7, 0.55, 0.2))[i % 3], puruz=0.4))
            kablo_m = malzeme("kablo_u", (0.08, 0.08, 0.09), puruz=0.5)
            boru("kablo1", [(0.2, 0.02, 0.01), (0.2, 0.06, -0.02), (0.12, 0.085, -0.09)], 0.0025, kablo_m)
            boru("kablo2", [(-0.02, 0.085, -0.11), (-0.2, 0.06, -0.08), (-0.3, 0.03, -0.03)], 0.0025, kablo_m)
            if SAHNE == "u2b" and ANIM:   # alev sönünce akım da kesilir
                for o in bpy.data.objects:
                    if o.name.startswith("akim") and o.type == "MESH": anahtar(o, "hide_render", [(1, False), (14, True)])
        if SAHNE == "u2":
            gaz_m = isik_m("gaz", (0.55, 0.75, 1.0), 0.6); gz = []
            for i in range(30):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.004, location=(-0.16 + (i % 9) * 0.04, 0, 0.035)); g_ = bpy.context.object; g_.data.materials.append(gaz_m); gz.append(g_)
            kv = kutu("kivilcim", (0.17, 0, 0.05), (0.03, 0.003, 0.004), isik_m("kiv", (1.0, 1.0, 0.9), 30.0)); kv.rotation_euler = (0, 0.5, 0)
            if ANIM:
                for i, g_ in enumerate(gz):
                    z0 = g_.location.z; anahtar(g_, "location", [(1 + i % 6, Vector((g_.location.x, 0, z0))), (12 + i % 6, Vector((g_.location.x, random.uniform(-0.02, 0.02), z0 + 0.08)))])
                    anahtar(g_, "hide_render", [(1, False), (16, True)])
                anahtar(kv, "hide_render", [(1, True), (10, False), (14, True)])
                for a_ in alevler: anahtar(a_, "scale", [(1, (0.01, 0.01, 0.01)), (12, (0.01, 0.01, 0.01)), (20, (1, 1, 1))])
            else:
                kv.hide_render = True
        elif SAHNE == "u2b":   # alev söner, vana kolu kapanır (u2c'de alev hep yanar)
            if ANIM:
                for a_ in alevler: anahtar(a_, "scale", [(1, (1, 1, 1)), (10, (1, 1, 1)), (16, (0.01, 0.01, 0.01))])
                anahtar(kol, "rotation_euler", [(1, (0, 0, 0)), (18, (0, 0, 0)), (26, (0, math.radians(90), 0))])
        bpy.ops.object.light_add(type="POINT", location=(0, -0.12, 0.08)); pl = bpy.context.object; pl.data.energy = 3; pl.data.color = (0.5, 0.65, 1.0)
        if YATAY: kamera((0.12, -0.62, 0.16), (-0.03, 0, 0.06), 40, 5.0)
        else: kamera((0.03, -1.25, 0.1), (-0.05, 0, 0.0), 36, 5.0)   # dikey: çubuk, alev, kart ve vana birlikte
    isiklar_detay()
elif SAHNE in ("u3", "u3b"):   # petek: su girer/çıkar · üstte hava
    kutu("p_duvar", (0, 0.08, 0.3), (4, 0.02, 3.0), duvar_m)
    for i in range(10):
        kutu(f"pd{i}", (-0.27 + i * 0.06, 0, 0.3), (0.045, 0.07, 0.5), malzeme(f"pd_m{i}", (0.88, 0.89, 0.9), puruz=0.3, alfa=0.35), 0.01)
    silindir("p_ust", (0, 0, 0.53), 0.018, 0.64, petek_m, "x"); silindir("p_alt", (0, 0, 0.07), 0.018, 0.64, petek_m, "x")
    silindir("p_giris", (-0.38, 0, 0.53), 0.012, 0.14, celik, "x"); silindir("p_cikis", (0.38, 0, 0.07), 0.012, 0.14, celik, "x")
    yol = [(-0.45, 0, 0.53), (-0.27, 0, 0.53), (-0.27, 0, 0.07), (0.45, 0, 0.07)]
    if SAHNE == "u3":
        for i in range(10):
            x = -0.27 + i * 0.06
            akis(f"pk{i}", [(x, 0, 0.53), (x, 0, 0.07)], 6, 0.01, sicak_m if i < 6 else soguk_m, 0.012)
        akis("pg", [(-0.45, 0, 0.53), (-0.27, 0, 0.53)], 5, 0.011, sicak_m, 0.012); akis("pc", [(0.27, 0, 0.07), (0.45, 0, 0.07)], 5, 0.011, soguk_m, 0.012)
    else:
        for i in range(10):
            x = -0.27 + i * 0.06
            akis(f"pk{i}", [(x, 0, 0.36), (x, 0, 0.07)], 4, 0.01, sicak_m, 0.008)
        hv = malzeme("hava_p", (0.35, 0.5, 0.75), puruz=0.2, isik=0.6, isik_renk=(0.3, 0.5, 0.9), alfa=0.9)  # em: beyaz petekte seçilsin
        for i in range(110):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.01, 0.019), location=(-0.27 + random.randint(0, 9) * 0.06 + random.uniform(-0.01, 0.01), random.uniform(-0.015, 0.015), random.uniform(0.39, 0.51)))
            o = bpy.context.object; o.data.materials.append(hv)
            if ANIM: anahtar(o, "location", [(1, Vector(o.location)), (ANIM, Vector(o.location) + Vector((0, 0, 0.01)))])
    isik((0.6, -1.4, 1.0), (0, 0, 0.3), 70, 1.5, (1.0, 0.88, 0.75)); isik((-0.8, -1.0, 0.5), (0, 0, 0.3), 25, 1.5, (0.5, 0.65, 1.0))
    kamera((0.15, -1.25, 0.38), (0, 0, 0.3), 38, 6.0)
elif SAHNE == "u4":   # eş merkezli baca kesiti: içte atık gaz dışarı, dışta temiz hava içeri; fan
    kutu("b_duvar", (0.35, 0.05, 0), (0.16, 0.5, 0.5), malzeme("tugla_b", (0.2, 0.09, 0.06), puruz=0.85))
    dis_b = silindir("b_dis", (0.2, 0, 0), 0.08, 0.9, beyaz, "x", 64); ic_b = silindir("b_ic", (0.2, 0, 0), 0.045, 0.92, celik, "x", 64)
    icx = silindir("b_dis_oyuk", (0.2, 0, 0), 0.072, 0.95, beyaz, "x", 64); icx.hide_render = True
    m = dis_b.modifiers.new("oy", "BOOLEAN"); m.operation = "DIFFERENCE"; m.object = icx; m.solver = "EXACT"
    icy = silindir("b_ic_oyuk", (0.2, 0, 0), 0.039, 0.95, celik, "x", 64); icy.hide_render = True
    m = ic_b.modifiers.new("oy", "BOOLEAN"); m.operation = "DIFFERENCE"; m.object = icy; m.solver = "EXACT"
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.2, -0.5, 0)); kes = bpy.context.object; kes.scale = (2, 1, 1); kes.hide_render = True
    for o in (dis_b, ic_b):
        mm = o.modifiers.new("kes", "BOOLEAN"); mm.operation = "DIFFERENCE"; mm.object = kes; mm.solver = "EXACT"
    akis("gaz_c", [(-0.25, 0.0, 0.0), (0.65, 0.0, 0.0)], 18, 0.012, isik_m("atik", (0.95, 0.55, 0.25), 2.5), 0.03)
    for zz in (0.058, -0.058):
        akis(f"hava_g{zz}", [(0.65, -0.01, zz), (-0.25, -0.01, zz)], 10, 0.012, isik_m(f"hava_b{zz}", (0.3, 0.7, 1.0), 4.0), 0.02)
        ok(f"ok_hava{zz}", (0.6, -0.03, zz * 1.0), (0.45, -0.03, zz * 1.0), 0.008, isik_m(f"okh{zz}", (0.3, 0.7, 1.0), 4.0))
    ok("ok_gaz", (0.45, -0.03, 0.0), (0.6, -0.03, 0.0), 0.01, isik_m("okg", (1.0, 0.55, 0.2), 4.0))
    piv_f = bpy.data.objects.new("fan_p", None); sc.collection.objects.link(piv_f); piv_f.location = (-0.3, 0, 0)
    for i in range(6):
        kp_ = kutu(f"kanat_f{i}", (0, 0, 0.04), (0.006, 0.03, 0.07), celik); kp_.parent = piv_f; kp_.rotation_euler = (0, 0, 0)
        kp_.location = (0, 0.04 * math.sin(i * math.pi / 3), 0.04 * math.cos(i * math.pi / 3)); kp_.rotation_euler = (i * math.pi / 3, 0, 0)
    silindir("fan_gobek", (-0.3, 0, 0), 0.015, 0.02, koyu, "x")
    if ANIM: anahtar(piv_f, "rotation_euler", [(1, (0, 0, 0)), (ANIM, (math.radians(720), 0, 0))])
    isiklar_detay(); kamera((0.05, -0.9, 0.25), (0.12, 0, 0), 34, 8.0)
elif SAHNE in ("u5", "u5b"):   # plakalı eşanjör kesiti · musluktan sıcak su
    if SAHNE == "u5":
        for i in range(9):
            kutu(f"pl{i}", (0, -0.12 + i * 0.03, 0), (0.3, 0.004, 0.36), celik)
            if i < 8:
                kutu(f"kn{i}", (0, -0.105 + i * 0.03, 0), (0.28, 0.024, 0.34), malzeme(f"kn_m{i}", (1.0, 0.45, 0.1) if i % 2 == 0 else (0.2, 0.55, 1.0), puruz=0.3, isik=0.5, isik_renk=(1.0, 0.45, 0.1) if i % 2 == 0 else (0.2, 0.55, 1.0), alfa=0.75))
        bpy.data.objects["pl0"].hide_render = True
        for i in range(7):
            ok(f"isi{i}", (0.02, -0.105 + i * 0.03 + 0.004, 0.05 - 0.02 * (i % 3)), (0.02, -0.105 + i * 0.03 + 0.026, 0.05 - 0.02 * (i % 3)), 0.004, isik_m(f"isi_m{i}", (1.0, 0.85, 0.4), 4.0))
        kamera((0.62, -0.18, 0.12), (0.0, 0.0, 0.0), 40, 8.0)
    else:
        kutu("lavabo", (0, 0.02, -0.12), (0.5, 0.35, 0.06), beyaz, 0.02)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.15, location=(0, -0.02, -0.09)); can = bpy.context.object; can.scale = (1, 0.8, 0.45)
        m_ = bpy.data.objects["lavabo"].modifiers.new("canak", "BOOLEAN"); m_.operation = "DIFFERENCE"; m_.object = can; m_.solver = "EXACT"; can.hide_render = True
        silindir("gider", (0, -0.02, -0.155), 0.018, 0.004, malzeme("krom_g", (0.85, 0.85, 0.88), metal=1.0, puruz=0.15))
        krom = malzeme("krom", (0.9, 0.9, 0.92), metal=1.0, puruz=0.1)
        silindir("batarya", (0, 0.12, 0.0), 0.022, 0.22, krom); boru("agiz", [(0, 0.12, 0.1), (0, 0.04, 0.12), (0, -0.02, 0.09)], 0.014, krom)
        akim = silindir("akim", (0, -0.02, -0.03), 0.006, 0.22, malzeme("su_akim", (0.85, 0.93, 1.0), puruz=0.0, gecir=1.0, ior=1.33, alfa=0.55))
        if ANIM: anahtar(akim, "scale", [(1, (1, 1, 0.01)), (8, (1, 1, 1))])
        buh = []
        for i in range(10):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.01, 0.025), location=(random.uniform(-0.04, 0.04), random.uniform(-0.05, 0.0), -0.08)); o = bpy.context.object
            o.data.materials.append(malzeme(f"buhar{i}", (0.9, 0.92, 0.95), puruz=0.8, alfa=0.08))
            if ANIM: anahtar(o, "location", [(1 + i, Vector(o.location)), (ANIM, Vector(o.location) + Vector((0, 0, 0.18)))])
        kutu("u5_duvar", (0, 0.2, 0.2), (3, 0.02, 2), malzeme("fayans", (0.22, 0.28, 0.36), puruz=0.3)); kutu("u5_yan", (-0.6, -0.4, 0.2), (0.02, 1.5, 2), malzeme("fayans2", (0.22, 0.28, 0.36), puruz=0.3))
        kamera((0.5, -0.12, 0.1), (0, 0.05, 0.0), 40, 5.0)
    isiklar_detay()
elif SAHNE in ("u6", "u6b"):   # yoğuşma suyu borudan akar · dışarıda donmuş yoğuşma borusu
    if SAHNE == "u6":
        for i in range(14):
            kutu(f"y_kanat{i}", (-0.15 + i * 0.023, 0, 0.15), (0.005, 0.12, 0.12), malzeme("y_k", (0.62, 0.64, 0.68), metal=0.7, puruz=0.3), 0.0015)
        for zz in (0.125, 0.175):   # görsel RET (model düz): kanatların içinden geçen, dönen suyu taşıyan bakır borular + U dönüşü
            silindir(f"y_bakir{zz}", (0.0, 0, zz), 0.011, 0.38, bakir, "x")
        boru("y_udonus", [(0.19, 0, 0.125), (0.215, 0, 0.125), (0.215, 0, 0.175), (0.19, 0, 0.175)], 0.011, bakir)
        for i, xx in enumerate((-0.1, 0.0, 0.1)):   # atık gazın ısısı borudaki suya geçer
            ok(f"isi_y{i}", (xx, -0.075, 0.26), (xx, -0.075, 0.2), 0.006, isik_m(f"isi_y_m{i}", (1.0, 0.55, 0.2), 4.0))
        boru("y_boru", [(0.0, 0, 0.08), (0.0, 0, -0.1), (0.25, 0, -0.18), (0.9, 0, -0.18)], 0.01, malzeme("y_plastik", (0.9, 0.9, 0.9), puruz=0.5))
        kutu("y_toplama", (0.0, 0, 0.085), (0.34, 0.12, 0.01), malzeme("y_tava", (0.55, 0.57, 0.6), puruz=0.4))
        dmat = malzeme("y_damla", (0.4, 0.7, 1.0), puruz=0.05, isik=0.5, isik_renk=(0.3, 0.6, 1.0))
        for i in range(40):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, location=(-0.15 + random.randint(0, 13) * 0.023 + 0.004, random.uniform(-0.05, 0.05), random.uniform(0.1, 0.2)))
            o = bpy.context.object; o.data.materials.append(dmat)
            if ANIM:
                f0 = random.randint(1, ANIM - 10); z0 = o.location.z
                anahtar(o, "scale", [(1, (0.01,) * 3), (f0, (0.01,) * 3), (f0 + 6, (1, 1, 1.3))])
                anahtar(o, "location", [(f0 + 6, Vector(o.location)), (min(f0 + 12, ANIM), Vector((o.location.x, o.location.y, 0.09)))])
        dam = []
        for i in range(8):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.01, location=(random.uniform(-0.1, 0.1), 0, 0.09)); d_ = bpy.context.object; d_.data.materials.append(su_m); dam.append(d_)
            if ANIM: anahtar(d_, "location", [(1 + i * 4, Vector(d_.location)), (8 + i * 4, Vector((0, 0, 0.0))), (12 + i * 4, Vector((0.0, 0, -0.08)))])
        for zz in (0.12, 0.17, 0.22): akis(f"atik_y{zz}", [(-0.3, 0, zz), (0.3, 0, zz)], 8, 0.01, isik_m(f"atik_y_m{zz}", (0.95, 0.6, 0.3), 2.0), 0.02)
        kamera((0.25, -0.75, 0.15), (0.05, 0, 0.05), 38, 6.0)
    else:
        dunya_rengi((0.01, 0.015, 0.035))
        tg = bpy.data.materials.new("d_tugla"); tg.use_nodes = True; nt = tg.node_tree; bs = nt.nodes["Principled BSDF"]
        br = nt.nodes.new("ShaderNodeTexBrick"); br.inputs["Color1"].default_value = (0.3, 0.13, 0.08, 1); br.inputs["Color2"].default_value = (0.22, 0.1, 0.06, 1)
        br.inputs["Mortar"].default_value = (0.4, 0.38, 0.36, 1); br.inputs["Scale"].default_value = 4.0
        tcb = nt.nodes.new("ShaderNodeTexCoord"); mpb = nt.nodes.new("ShaderNodeMapping"); mpb.inputs["Rotation"].default_value = (math.radians(90), 0, 0)
        nt.links.new(tcb.outputs["Object"], mpb.inputs["Vector"]); nt.links.new(mpb.outputs[0], br.inputs["Vector"]); nt.links.new(br.outputs["Color"], bs.inputs["Base Color"])
        kutu("d_duvar", (0, 0.1, 0.5), (2, 0.2, 2), tg)
        boru("d_boru", [(0.0, 0.0, 0.4), (0.0, -0.08, 0.4), (0.0, -0.08, 0.0)], 0.012, malzeme("d_plastik", (0.85, 0.85, 0.85), puruz=0.5))
        buz = malzeme("buz", (0.85, 0.94, 1.0), puruz=0.08, gecir=1.0, ior=1.31)
        for i in range(25):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=random.uniform(0.014, 0.02), location=(random.uniform(-0.006, 0.006), -0.08 + random.uniform(-0.006, 0.006), random.uniform(0.0, 0.25)))
            bpy.context.object.data.materials.append(buz); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_cone_add(radius1=0.012, depth=0.08, location=(0, -0.08, -0.04), rotation=(math.pi, 0, 0)); bpy.context.object.data.materials.append(buz)
        kar = [((random.uniform(-0.8, 0.8), random.uniform(-0.8, -0.1), random.uniform(-0.3, 1.2)), random.uniform(0.004, 0.009)) for _ in range(150)]
        kr = kure_bulut = None
        kutu("d_zemin", (0, -0.5, -0.3), (2, 1.2, 0.05), malzeme("karli", (0.85, 0.88, 0.95), puruz=0.8))
        for (pp, rr) in kar:
            bpy.ops.mesh.primitive_uv_sphere_add(radius=rr * 0.6, segments=8, ring_count=6, location=pp); bpy.context.object.data.materials.append(isik_m("kar_t", (0.85, 0.9, 1.0), 0.8)); bpy.ops.object.shade_smooth()
        bpy.ops.object.light_add(type="POINT", location=(0.2, -0.4, 0.4)); pb = bpy.context.object; pb.data.energy = 8; pb.data.color = (0.7, 0.85, 1.0)
        isik((0.6, -1.0, 0.8), (0, 0, 0.2), 30, 1.5, (0.6, 0.75, 1.0))
        kamera((0.28, -0.75, 0.25), (0, -0.05, 0.15), 38, 5.0)
    isiklar_detay()
elif SAHNE == "u7":   # termostatik radyatör vanası: kafa döner (rakamsız)
    for i in range(5):
        kutu(f"t7p{i}", (0.1 + i * 0.06, 0, 0.0), (0.045, 0.07, 0.4), petek_m, 0.01)
    boru("t7boru", [(-0.3, 0, -0.17), (-0.05, 0, -0.17), (0.05, 0, -0.17)], 0.012, celik)
    kutu("t7govde", (-0.05, 0, -0.17), (0.05, 0.04, 0.04), krom := malzeme("krom7", (0.9, 0.9, 0.92), metal=1.0, puruz=0.12), 0.006)
    kafa = silindir("t7kafa", (-0.05, 0, -0.09), 0.03, 0.1, beyaz, "z", 48)
    for i in range(12):
        a_ = i * math.pi / 6; kk = kutu(f"t7tirtik{i}", (-0.05 + 0.031 * math.cos(a_), 0.031 * math.sin(a_), -0.09), (0.004, 0.004, 0.08), malzeme("gri7", (0.8, 0.8, 0.82), puruz=0.4))
        bpy.context.view_layer.update(); kk.parent = kafa; kk.matrix_parent_inverse = kafa.matrix_world.inverted()
    if ANIM: anahtar(kafa, "rotation_euler", [(1, (0, 0, 0)), (ANIM, (0, 0, math.radians(-300)))])
    kutu("t7duvar", (0, 0.08, 0), (1.5, 0.02, 1), duvar_m)
    isiklar_detay(); kamera((0.15, -0.5, 0.0), (0.02, 0, -0.1), 40, 5.0)
elif SAHNE == "u8":   # karbonmonoksit dedektörü (yazısız)
    oda()
    dd = silindir("dedektor", (0, -0.02, 2.1), 0.06, 0.03, beyaz, "y", 48)
    silindir("ded_led", (0.03, -0.037, 2.12), 0.005, 0.004, isik_m("yesil", (0.2, 1.0, 0.3), 6.0), "y")
    for i in range(6): kutu(f"ded_yarik{i}", (-0.025 + i * 0.01, -0.037, 2.085), (0.004, 0.003, 0.03), koyu)
    isik((-0.8, -1.6, 2.6), (0, 0, 2.1), 120, 1.5, (1.0, 0.85, 0.7))
    kamera((0.2, -0.6, 2.05), (0, 0, 2.1), 40, 4.0)

# ---------------- petek (emU2): ısı haritası, hava, tortu, termostatik vana, dengeleme, perde
def isi_m(ad, mod, zmin, zmax, guc=0.7):
    """Petek yüzeyi ısı haritası: sicak / soguk / ust (üst soğuk) / alt (alt soğuk) / ilik"""
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeNewGeometry"); sx = nt.nodes.new("ShaderNodeSeparateXYZ"); mr = nt.nodes.new("ShaderNodeMapRange"); cr = nt.nodes.new("ShaderNodeValToRGB")
    mr.inputs[1].default_value = zmin; mr.inputs[2].default_value = zmax
    nt.links.new(tc.outputs["Position"], sx.inputs[0]); nt.links.new(sx.outputs[2], mr.inputs[0]); nt.links.new(mr.outputs[0], cr.inputs[0])   # dünya konumu: ısı haritası petek yüksekliğine göre
    S = (1.0, 0.33, 0.05, 1); C = (0.15, 0.45, 1.0, 1); I = (0.95, 0.65, 0.35, 1)
    el = cr.color_ramp.elements
    renk = {"sicak": [(0.0, S), (1.0, S)], "soguk": [(0.0, C), (1.0, C)], "ilik": [(0.0, I), (1.0, I)],
            "ust": [(0.0, S), (0.42, S), (0.62, C), (1.0, C)], "alt": [(0.0, C), (0.38, C), (0.58, S), (1.0, S)]}[mod]
    el[0].position, el[0].color = renk[0]; el[1].position, el[1].color = renk[1]
    for pos, col in renk[2:]: e_ = el.new(pos); e_.color = col
    nt.links.new(cr.outputs[0], b.inputs["Base Color"]); nt.links.new(cr.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = guc
    b.inputs["Roughness"].default_value = 0.35
    return m


def petek_kur(ad, x0=0.0, z0=0.12, mod="sicak", n=10, W=0.055, H=0.6, cam=False, valf=True):
    """Dilimli panel petek; dünya z'sine göre ısı haritası (nesne koordinatı yerine konumla eşleşsin diye dilimler z0 tabanlı)"""
    if cam: mat = malzeme(ad + "_cam", (0.85, 0.88, 0.92), puruz=0.15, alfa=0.18)
    else: mat = isi_m(ad + "_isi", mod, z0, z0 + H)
    for i in range(n):
        d = kutu(f"{ad}_d{i}", (x0 - (n - 1) * W / 2 + i * W, 0, z0 + H / 2), (W * 0.8, 0.075, H), mat, 0.012)
    for zz, nm in ((z0 + H - 0.035, "ust"), (z0 + 0.035, "alt")):
        h_ = silindir(f"{ad}_{nm}", (x0, 0, zz), 0.022, n * W + 0.01, mat, "x")
    if valf:
        L = x0 - n * W / 2; R = x0 + n * W / 2
        silindir(f"{ad}_trv_g", (L - 0.03, 0, z0 + 0.035), 0.016, 0.05, pirinc, "x")
        silindir(f"{ad}_trv_bas", (L - 0.03, 0, z0 + 0.1), 0.024, 0.09, beyaz)
        silindir(f"{ad}_trv_somun", (L - 0.03, 0, z0 + 0.06), 0.02, 0.014, pirinc, kose=6)
        silindir(f"{ad}_trv_kapak", (L - 0.03, 0, z0 + 0.15), 0.021, 0.008, beyaz)
        for j in range(14):
            a_ = 2 * math.pi * j / 14
            kb = kutu(f"{ad}_trv_kb{j}", (L - 0.03 + 0.024 * math.cos(a_), 0.024 * math.sin(a_), z0 + 0.1), (0.005, 0.005, 0.08), beyaz, 0.002)
        silindir(f"{ad}_ayar", (R + 0.03, 0, z0 + 0.035), 0.016, 0.05, pirinc, "x"); silindir(f"{ad}_ayar_kap", (R + 0.03, 0, z0 + 0.07), 0.014, 0.03, beyaz)
        silindir(f"{ad}_vida", (R + 0.008, 0, z0 + H - 0.035), 0.008, 0.02, pirinc, "x")
        for xx in (L - 0.03, R + 0.03): silindir(f"{ad}_boru{xx:.2f}", (xx, 0, (z0 - 0.0) / 2 + 0.0), 0.011, z0 + 0.02, celik)
    return mat


def petek_oda(zemin=True):
    kutu("p_duvar", (0, 0.1, 0.9), (6, 0.04, 3), duvar_m)
    if zemin: kutu("p_zemin", (0, -1.5, -0.02), (6, 3.2, 0.04), parke)


def yorunge(k, hd, derece=14, yakinlas=0.12):
    """kural 16a: hareketli kamera — hedef etrafında yay + hafif yaklaşma"""
    if not ANIM: return
    c = Vector(hd.location); p0 = Vector(k.location) - c
    for f in range(1, ANIM + 1, max(1, ANIM // 8)):
        t = (f - 1) / max(ANIM - 1, 1); a = math.radians(-derece / 2 + derece * t)
        v = Vector((p0.x * math.cos(a) - p0.y * math.sin(a), p0.x * math.sin(a) + p0.y * math.cos(a), p0.z)) * (1 - yakinlas * t)
        k.location = c + v; k.keyframe_insert("location", frame=f)
    k.location = c + Vector((p0.x * math.cos(math.radians(derece / 2)) - p0.y * math.sin(math.radians(derece / 2)), p0.x * math.sin(math.radians(derece / 2)) + p0.y * math.cos(math.radians(derece / 2)), p0.z)) * (1 - yakinlas); k.keyframe_insert("location", frame=ANIM)


PETEK_MOD = {"p_ust_soguk": "ust", "p_alt_soguk": "alt", "p_saglam": "sicak", "p_soguk": "soguk"}
if SAHNE in PETEK_MOD:
    petek_oda(); petek_kur("pt", mod=PETEK_MOD[SAHNE])
    if SAHNE == "p_saglam":
        for i in range(10):
            akis(f"pk{i}", [(-0.2475 + i * 0.055, -0.045, 0.69), (-0.2475 + i * 0.055, -0.045, 0.16)], 5, 0.008, sicak_m, 0.01)
    isik((0.9, -1.4, 1.2), (0, 0, 0.4), 60, 1.5, (1.0, 0.9, 0.8)); isik((-1.0, -1.0, 0.6), (0, 0, 0.4), 25, 1.5, (0.5, 0.65, 1.0))
    k, hd = kamera((0.35, -1.45, 0.62), (0, 0, 0.42), 40, 6.0); yorunge(k, hd)
elif SAHNE == "dort_petek":
    petek_oda()
    for i, md in enumerate(("ust", "alt", "soguk", "ilik")):
        petek_kur(f"dp{i}", x0=-0.9 + i * 0.6, mod=md, n=6)
    isik((0.9, -2.2, 1.4), (0, 0, 0.4), 90, 2.5, (1.0, 0.9, 0.8)); isik((-1.2, -1.6, 0.8), (0, 0, 0.4), 35, 2.0, (0.5, 0.65, 1.0))
    k, hd = kamera((0.1, -2.6, 0.75), (0, 0, 0.42), 34, 8.0); yorunge(k, hd, 8, 0.08)
elif SAHNE in ("p_hava", "p_tortu", "p_tortu_yakin", "p_hava_yakin", "t6"):   # şeffaf petek kesiti: içte su; üstte hava ya da dipte tortu
    petek_oda(); petek_kur("pc", cam=True)
    su_s = malzeme("su_sicak", (1.0, 0.45, 0.12), puruz=0.1, isik=0.6, isik_renk=(1.0, 0.4, 0.1), alfa=0.55)
    su_c = malzeme("su_soguk", (0.3, 0.55, 1.0), puruz=0.1, isik=0.4, isik_renk=(0.2, 0.5, 1.0), alfa=0.55)
    if SAHNE in ("p_hava", "p_hava_yakin", "t6"):
        kutu("su_alt", (0, 0, 0.12 + 0.2), (0.53, 0.06, 0.38), su_s)          # sıcak su altta
        hv = malzeme("hava_kab", (0.92, 0.95, 1.0), puruz=0.05, isik=0.3, alfa=0.7)
        for i in range(70):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.008, 0.016), location=(random.uniform(-0.26, 0.26), random.uniform(-0.02, 0.02), random.uniform(0.54, 0.69)))
            o = bpy.context.object; o.data.materials.append(hv)
            if ANIM:
                z1 = o.location.z; anahtar(o, "location", [(1, Vector((o.location.x, o.location.y, random.uniform(0.18, 0.45)))), (int(ANIM * random.uniform(0.4, 0.9)), Vector((o.location.x, o.location.y, z1)))])
    else:
        kutu("su_ust", (0, 0, 0.12 + 0.36), (0.53, 0.06, 0.42), su_s); kutu("su_alt2", (0, 0, 0.12 + 0.09), (0.53, 0.06, 0.12), su_c)
        camur = malzeme("camur", (0.07, 0.04, 0.025), puruz=0.95)
        for i in range(90):   # dipte topak topak koyu çamur tabakası
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=12, ring_count=8, location=(random.uniform(-0.25, 0.25), random.uniform(-0.022, 0.022), random.uniform(0.125, 0.15)))
            o = bpy.context.object; o.scale = (random.uniform(0.018, 0.035), random.uniform(0.012, 0.02), random.uniform(0.008, 0.016)); o.data.materials.append(camur); bpy.ops.object.shade_smooth()
        pas = malzeme("pas_pulu", (0.5, 0.2, 0.06), metal=0.3, puruz=0.7)
        for i in range(110):  # pas pulları: yassı, düzensiz; suyla iner ve dibe çöker
            bpy.ops.mesh.primitive_cube_add(size=1, location=(random.uniform(-0.25, 0.25), random.uniform(-0.024, 0.024), random.uniform(0.15, 0.2)))
            o = bpy.context.object; o.scale = (random.uniform(0.004, 0.009), random.uniform(0.003, 0.007), 0.0012)
            o.rotation_euler = (random.uniform(0, 3), random.uniform(0, 3), random.uniform(0, 3)); o.data.materials.append(pas)
            if ANIM and i % 2 == 0:
                z1 = o.location.z; anahtar(o, "location", [(1, Vector((o.location.x, o.location.y, random.uniform(0.3, 0.62)))), (int(ANIM * random.uniform(0.5, 0.95)), Vector((o.location.x, o.location.y, z1)))])
                anahtar(o, "rotation_euler", [(1, (0, 0, 0)), (ANIM, (random.uniform(1, 4), random.uniform(1, 4), 0))])
        akis("giris_ak", [(-0.24, -0.05, 0.69), (0.0, -0.05, 0.69), (0.05, -0.05, 0.52), (0.08, -0.05, 0.34)], 6, 0.01, sicak_m, 0.012)
    isik((0.9, -1.4, 1.2), (0, 0, 0.4), 60, 1.5, (1.0, 0.9, 0.8)); isik((-1.0, -1.0, 0.6), (0, 0, 0.4), 25, 1.5, (0.5, 0.65, 1.0))
    if SAHNE == "p_tortu_yakin": k, hd = kamera((0.16, -0.5, 0.26), (0.04, 0, 0.16), 46, 6.0); yorunge(k, hd, 12, 0.08)
    elif SAHNE == "p_hava_yakin": k, hd = kamera((0.14, -0.5, 0.72), (0.04, 0, 0.6), 46, 6.0); yorunge(k, hd, 12, 0.08)
    elif SAHNE == "t6": k, hd = kamera((0.2, -0.9, 0.62), (0.02, 0, 0.5), 38, 6.0); yorunge(k, hd, 10, 0.08)
    else: k, hd = kamera((0.3, -1.2, 0.55), (0, 0, 0.42), 42, 6.0); yorunge(k, hd)
elif SAHNE == "p_trv_eski":   # termostatik vana kesiti: dolgu genleşir, pim iner, su durur
    dunya_rengi((0.03, 0.04, 0.08))
    govde = malzeme("trv_govde", (0.85, 0.65, 0.3), metal=0.8, puruz=0.3, alfa=0.35)
    kutu("trv_kanal", (0, 0, 0), (0.36, 0.06, 0.06), govde, 0.01)
    silindir("trv_boyun", (0, 0, 0.08), 0.03, 0.12, govde)
    silindir("trv_bas", (0, 0, 0.22), 0.06, 0.16, malzeme("trv_beyaz", (0.95, 0.95, 0.96), puruz=0.3, alfa=0.3))
    dolgu = silindir("trv_dolgu", (0, 0, 0.2), 0.035, 0.07, malzeme("dolgu", (0.95, 0.8, 0.3), puruz=0.5, isik=0.4))
    pim = silindir("trv_pim", (0, 0, 0.09), 0.008, 0.13, celik)
    tapa = silindir("trv_tapa", (0, 0, 0.032), 0.022, 0.012, lastik)
    akis("trv_su", [(-0.2, 0, 0.0), (0.2, 0, 0.0)], 10, 0.01, sicak_m, 0.012)
    if ANIM:
        anahtar(dolgu, "scale", [(1, (1, 1, 1)), (int(ANIM * 0.35), (1, 1, 1)), (int(ANIM * 0.75), (1, 1, 1.8))])
        for o_, dz in ((pim, -0.025), (tapa, -0.025)):
            z0_ = o_.location.z; anahtar(o_, "location", [(int(ANIM * 0.35), Vector((0, 0, z0_))), (int(ANIM * 0.75), Vector((0, 0, z0_ + dz)))])
        for o in bpy.data.objects:
            if o.name.startswith("trv_su") and o.type == "MESH" and o.location.x > -0.03: anahtar(o, "hide_render", [(1, False), (int(ANIM * 0.75), True)])
    isiklar_detay(); k, hd = kamera((0.28, -0.62, 0.22), (0, 0, 0.1), 42, 6.0); yorunge(k, hd, 18, 0.1)
elif SAHNE in ("p_denge", "p_denge2"):   # kombi → dört petek; yakınlar çok su, uzaklar az (dengesiz) / eşit (dengeli)
    petek_oda()
    kutu("dk_kombi", (-1.35, -0.05, 1.0), (0.32, 0.22, 0.48), beyaz, 0.02)
    boru("dk_ana", [(-1.3, -0.05, 0.76), (-1.3, -0.05, 0.08), (1.25, -0.05, 0.08)], 0.014, celik)
    modlar = ("sicak", "sicak", "ilik", "soguk") if SAHNE == "p_denge" else ("sicak",) * 4
    adet = (10, 8, 3, 1) if SAHNE == "p_denge" else (5, 5, 5, 5)
    for i, (md, ad_) in enumerate(zip(modlar, adet)):
        x = -0.75 + i * 0.6; petek_kur(f"dk{i}", x0=x, z0=0.2, mod=md, n=6, H=0.5, valf=False)
        boru(f"dk_kol{i}", [(x - 0.19, -0.05, 0.08), (x - 0.19, -0.05, 0.24)], 0.011, celik)
        akis(f"dk_ak{i}", [(-1.3, -0.07, 0.08), (x - 0.19, -0.07, 0.08), (x - 0.19, -0.07, 0.24)], ad_, 0.012, sicak_m, 0.015)
    isik((0.6, -2.4, 1.6), (0, 0, 0.4), 110, 3.0, (1.0, 0.9, 0.8)); isik((-1.4, -1.8, 0.9), (0, 0, 0.4), 40, 2.0, (0.5, 0.65, 1.0))
    k, hd = kamera((0.05, -2.9, 1.0), (-0.1, 0, 0.45), 32, 8.0); yorunge(k, hd, 8, 0.06)
elif SAHNE in ("p_trv", "p_trv_takili"):   # termostatik vana kesiti: pirinç gövde, kaburgalı baş, körüklü dolgu, pim, yay, tapa ve yuva
    dunya_rengi((0.03, 0.04, 0.08))
    pir_s = malzeme("trv_pirinc_s", (0.88, 0.64, 0.28), metal=0.8, puruz=0.3, alfa=0.28)
    pir = malzeme("trv_pirinc", (0.85, 0.6, 0.25), metal=0.9, puruz=0.3)
    silindir("trv_kanal", (0, 0, 0), 0.034, 0.36, pir_s, "x")
    for sx in (-0.19, 0.19): silindir(f"trv_somun{sx:+.2f}", (sx, 0, 0), 0.042, 0.04, pir, "x", 6)
    silindir("trv_boyun", (0, 0, 0.065), 0.026, 0.07, pir_s)
    silindir("trv_bag", (0, 0, 0.105), 0.034, 0.02, pir, kose=6)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.017, minor_radius=0.004, location=(0, 0, -0.004)); o = bpy.context.object; o.name = "trv_yuva"; o.data.materials.append(pir)
    kutu("trv_bolme", (0.0, 0, -0.022), (0.006, 0.05, 0.03), pir)
    bas_m = malzeme("trv_bas_m", (0.96, 0.96, 0.97), puruz=0.3, alfa=0.22)
    silindir("trv_bas", (0, 0, 0.2), 0.05, 0.16, bas_m); silindir("trv_kapak", (0, 0, 0.285), 0.046, 0.012, bas_m)
    for j in range(18):
        a_ = 2 * math.pi * j / 18; kb = kutu(f"trv_kb{j}", (0.05 * math.cos(a_), 0.05 * math.sin(a_), 0.2), (0.007, 0.007, 0.15), bas_m, 0.002)
    dl = malzeme("dolgu", (0.95, 0.75, 0.25), metal=0.4, puruz=0.35, isik=0.35, isik_renk=(1.0, 0.7, 0.2))
    parcalar = [silindir("trv_dolgu", (0, 0, 0.205), 0.027, 0.07, dl)]
    for j in range(7):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.029, minor_radius=0.005, location=(0, 0, 0.175 + j * 0.01)); o = bpy.context.object; o.data.materials.append(dl); parcalar.append(o)
    bpy.ops.object.select_all(action="DESELECT")
    for o in parcalar: o.select_set(True)
    bpy.context.view_layer.objects.active = parcalar[0]; bpy.ops.object.join(); dolgu = bpy.context.object; dolgu.name = "trv_dolgu"
    sc.cursor.location = (0, 0, 0.243); bpy.ops.object.origin_set(type="ORIGIN_CURSOR"); sc.cursor.location = (0, 0, 0)
    takili = SAHNE == "p_trv_takili"
    pim_m = isik_m("pim_kirmizi", (1.0, 0.15, 0.1), 2.5) if takili else celik
    pim = silindir("trv_pim", (0, 0, 0.1), 0.006, 0.13, pim_m)
    yay = boru("trv_yay", [(0.014 * math.cos(t_ * 0.5), 0.014 * math.sin(t_ * 0.5), 0.05 + t_ * 0.0012) for t_ in range(60)], 0.0022, celik)
    tapa = silindir("trv_tapa", (0, 0, 0.032), 0.02, 0.01, lastik)
    if takili:
        bpy.ops.mesh.primitive_torus_add(major_radius=0.009, minor_radius=0.0035, location=(0, 0, 0.12)); o = bpy.context.object; o.name = "trv_pas"; o.data.materials.append(malzeme("pas_h", (0.5, 0.2, 0.06), puruz=0.9))
        pim.location.z -= 0.024; tapa.location.z -= 0.024
        akis("trv_su", [(-0.2, 0, 0.0), (-0.03, 0, 0.0)], 6, 0.01, sicak_m, 0.004)
    else:
        su = akis("trv_su", [(-0.2, 0, 0.0), (-0.01, 0, 0.0), (0.0, 0, -0.012), (0.01, 0, 0.0), (0.2, 0, 0.0)], 12, 0.01, sicak_m, 0.012)
        if ANIM:
            anahtar(dolgu, "scale", [(1, (1, 1, 1)), (int(ANIM * 0.3), (1, 1, 1)), (int(ANIM * 0.7), (1, 1, 1.35))])
            for o_ in (pim, tapa):
                z0_ = o_.location.z; anahtar(o_, "location", [(int(ANIM * 0.3), Vector((0, 0, z0_))), (int(ANIM * 0.7), Vector((0, 0, z0_ - 0.024)))])
            for o in su: anahtar(o, "hide_render", [(1, False), (int(ANIM * 0.72), True)])
    isiklar_detay(); k, hd = kamera((0.3, -0.62, 0.24), (0, 0, 0.1), 42, 6.0); yorunge(k, hd, 18, 0.1)
elif SAHNE == "p_trv_dis":   # petek köşesinde termostatik vana, yakın
    petek_oda(); petek_kur("pt", mod="soguk")
    isik((0.6, -1.2, 0.8), (-0.3, 0, 0.2), 60, 1.2, (1.0, 0.9, 0.8)); isik((-1.0, -0.8, 0.5), (-0.3, 0, 0.2), 25, 1.2, (0.5, 0.65, 1.0))
    k, hd = kamera((-0.08, -0.62, 0.36), (-0.3, 0, 0.2), 44, 6.0); yorunge(k, hd, 14, 0.1)
elif SAHNE == "p_suzgec":   # kombi altı dönüş borusunda mıknatıslı süzgeç: parçacıklar mıknatısa yapışır
    dunya_rengi((0.03, 0.04, 0.08))
    boru("sz_boru", [(-0.4, 0, 0.0), (-0.06, 0, 0.0)], 0.018, celik); boru("sz_boru2", [(0.06, 0, 0.0), (0.4, 0, 0.0)], 0.018, celik)
    silindir("sz_kap", (0, 0, 0.09), 0.055, 0.2, malzeme("sz_cam", (0.85, 0.88, 0.92), puruz=0.02, alfa=0.06))
    silindir("sz_ust", (0, 0, 0.2), 0.058, 0.025, malzeme("sz_siyah", (0.08, 0.08, 0.09), puruz=0.4))
    silindir("sz_alt", (0, 0, -0.012), 0.058, 0.02, malzeme("sz_siyah2", (0.08, 0.08, 0.09), puruz=0.4))
    silindir("sz_miknatis", (0, 0, 0.1), 0.013, 0.17, malzeme("miknatis", (0.6, 0.62, 0.66), metal=0.9, puruz=0.25))
    kp = malzeme("kara_parca", (0.06, 0.035, 0.02), puruz=0.6)
    for i in range(160):
        a_ = random.uniform(0, 6.28); r_ = random.uniform(0.014, 0.02); z_ = random.uniform(0.03, 0.17)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(0.004, 0.0065), location=(r_ * math.cos(a_), r_ * math.sin(a_), z_)); o = bpy.context.object; o.data.materials.append(kp)
        if ANIM and i % 3 == 0: anahtar(o, "location", [(1, Vector((random.uniform(-0.35, -0.1), 0, 0.0))), (int(ANIM * random.uniform(0.4, 0.95)), Vector(o.location))])
    akis("sz_su", [(-0.4, 0, 0.0), (-0.04, 0, 0.0), (0, 0, 0.06), (0.04, 0, 0.0), (0.4, 0, 0.0)], 14, 0.008, isik_m("donus_su", (0.4, 0.65, 1.0), 4.0), 0.012)
    isiklar_detay(); isik((0.0, 0.5, 0.3), (0, 0, 0.1), 40, 1.5, (0.8, 0.9, 1.0))
    k, hd = kamera((0.2, -0.6, 0.2), (0, 0, 0.09), 50, 6.0); yorunge(k, hd, 16, 0.1)
elif SAHNE == "p_biri_soguk":   # bütün petekler sıcak, biri buz gibi
    petek_oda()
    for i, md in enumerate(("sicak", "sicak", "soguk", "sicak")):
        petek_kur(f"bs{i}", x0=-0.75 + i * 0.5, mod=md, n=7, W=0.05, H=0.5)
    isik((0.8, -2.0, 1.3), (0, 0, 0.4), 90, 2.5, (1.0, 0.9, 0.8)); isik((-1.2, -1.5, 0.8), (0, 0, 0.4), 35, 2.0, (0.5, 0.65, 1.0))
    k, hd = kamera((0.15, -2.1, 0.7), (0, 0, 0.38), 34, 8.0); yorunge(k, hd, 8, 0.08)
elif SAHNE in ("p_perde", "p_hava_akim", "p_mobilya"):   # petek önü açık: sıcak hava yükselir / perde kapanır / kanepe önünü keser
    petek_oda(); petek_kur("pp", mod="sicak")
    kutu("pp_pencere", (0, 0.07, 1.25), (0.9, 0.02, 0.7), malzeme("cam_p", (0.55, 0.7, 0.9), puruz=0.05, isik=0.5, alfa=0.6))
    for (x_, z_, w_, h_) in ((0, 1.61, 0.98, 0.04), (0, 0.89, 0.98, 0.04), (-0.47, 1.25, 0.04, 0.74), (0.47, 1.25, 0.04, 0.74), (0, 1.25, 0.025, 0.7)):
        kutu(f"pp_cerceve{x_}{z_}", (x_, 0.05, z_), (w_, 0.05, h_), beyaz, 0.005)
    kutu("pp_denizlik", (0, 0.0, 0.86), (1.1, 0.16, 0.03), beyaz, 0.006)
    oklar = []
    for i, xx in enumerate((-0.2, 0.0, 0.2)):
        oklar += ok(f"sicak_hava{i}", (xx, -0.12, 0.78), (xx, -0.2, 1.1), 0.012, isik_m(f"shv{i}", (1.0, 0.5, 0.15), 3.5))
        oklar += ok(f"serin_hava{i}", (xx, -0.6, 0.06), (xx, -0.18, 0.1), 0.01, isik_m(f"chv{i}", (0.3, 0.6, 1.0), 3.5))
    if SAHNE == "p_perde":
        silindir("korniz", (0, -0.24, 1.74), 0.012, 1.7, celik, "x")
        kumas = malzeme("kumas", (0.62, 0.38, 0.3), puruz=0.95)
        yarilar = []
        for yan in (-1, 1):
            bos = bpy.data.objects.new(f"perde_{yan}", None); sc.collection.objects.link(bos); yarilar.append(bos)
            for j in range(10):
                kv = kutu(f"perde_{yan}_{j}", (yan * (0.04 + j * 0.062), -0.24 + (0.012 if j % 2 else -0.012), 0.9), (0.075, 0.01, 1.66), kumas, 0.004)
                kv.parent = bos
                if j % 2: kv.scale.y = 1.0
            for j in range(10): silindir(f"halka_{yan}_{j}", (yan * (0.04 + j * 0.066), -0.24, 1.74), 0.016, 0.006, celik, "y")
        if ANIM:
            for yan, bos in zip((-1, 1), yarilar):
                anahtar(bos, "location", [(1, Vector((yan * 0.55, 0, 0))), (int(ANIM * 0.55), Vector((0, 0, 0)))])
            for o in oklar:
                if o.name.startswith("sicak_hava"): anahtar(o, "hide_render", [(1, False), (int(ANIM * 0.6), True)])
    elif SAHNE == "p_mobilya":
        kn = malzeme("kanepe", (0.32, 0.4, 0.5), puruz=0.9)
        kutu("kn_taban", (0, -0.38, 0.2), (1.2, 0.55, 0.22), kn, 0.04); kutu("kn_sirt", (0, -0.16, 0.48), (1.2, 0.16, 0.42), kn, 0.05)
        for sx in (-0.62, 0.62): kutu(f"kn_kol{sx}", (sx, -0.38, 0.36), (0.14, 0.55, 0.36), kn, 0.05)
        for sx in (-0.28, 0.28): kutu(f"kn_minder{sx}", (sx, -0.42, 0.36), (0.54, 0.45, 0.11), kn, 0.04)
        for sx in (-0.55, 0.55):
            for sy in (-0.6, -0.18): silindir(f"kn_ayak{sx}{sy}", (sx, sy, 0.045), 0.02, 0.09, malzeme("ahsap", (0.35, 0.2, 0.1), puruz=0.6))
        for o in oklar:
            if o.name.startswith("serin_hava"): o.hide_render = True
    isik((0.9, -1.6, 1.4), (0, 0, 0.5), 70, 1.8, (1.0, 0.9, 0.8)); isik((-1.0, -1.2, 0.7), (0, 0, 0.5), 25, 1.5, (0.5, 0.65, 1.0))
    if SAHNE == "p_mobilya": k, hd = kamera((1.1, -2.3, 1.45), (0, -0.15, 0.45), 32, 6.0)
    else: k, hd = kamera((0.7, -1.9, 0.9), (0, -0.1, 0.6), 34, 6.0)
    yorunge(k, hd)
elif SAHNE == "p_perde_eski":
    petek_oda(); petek_kur("pp", mod="sicak")
    kutu("pp_pencere", (0, 0.07, 1.25), (0.9, 0.02, 0.7), malzeme("cam_p", (0.55, 0.7, 0.9), puruz=0.05, isik=0.5, alfa=0.6))
    oklar = []
    for i, xx in enumerate((-0.2, 0.0, 0.2)):
        oklar += ok(f"sicak_hava{i}", (xx, -0.12, 0.78), (xx, -0.2, 1.1), 0.012, isik_m(f"shv{i}", (1.0, 0.5, 0.15), 3.5))
        oklar += ok(f"serin_hava{i}", (xx, -0.6, 0.06), (xx, -0.18, 0.1), 0.01, isik_m(f"chv{i}", (0.3, 0.6, 1.0), 3.5))
    if SAHNE == "p_perde":
        perde = kutu("perde", (0, -0.2, 1.6), (1.2, 0.02, 1.4), malzeme("kumas", (0.55, 0.3, 0.3), puruz=0.9), 0.005)
        if ANIM:
            anahtar(perde, "location", [(1, Vector((0, -0.2, 1.6))), (int(ANIM * 0.5), Vector((0, -0.2, 0.72)))])
            for o in oklar: anahtar(o, "hide_render", [(1, False), (int(ANIM * 0.55), True)])
        else: perde.location.z = 0.72
    isik((0.9, -1.6, 1.4), (0, 0, 0.5), 70, 1.8, (1.0, 0.9, 0.8)); isik((-1.0, -1.2, 0.7), (0, 0, 0.5), 25, 1.5, (0.5, 0.65, 1.0))
    k, hd = kamera((0.7, -1.9, 0.9), (0, -0.1, 0.6), 34, 6.0); yorunge(k, hd)
elif SAHNE == "p_vida":
    petek_oda(); petek_kur("pv", mod="sicak")
    isik((0.9, -1.4, 1.2), (0, 0, 0.4), 60, 1.5, (1.0, 0.9, 0.8)); isik((-1.0, -1.0, 0.6), (0, 0, 0.4), 25, 1.5, (0.5, 0.65, 1.0))
    k, hd = kamera((0.75, -0.95, 0.5), (0.12, 0, 0.4), 40, 6.0); yorunge(k, hd, 10, 0.1)
# ---------------- em8 petek tıkırdar (Shorts): genleşme, askı, boru sürtünmesi, büzülme, hava
ses_m = isik_m("ses_halka", (1.0, 0.82, 0.3), 3.0)


def ses_halkasi(ad, mrk, r0=0.03, n=3, gecikme=0):
    """temas noktasından yayılan ses halkaları (kameraya bakan ince torus); animde büyüyüp söner"""
    hs = []
    for i in range(n):
        bpy.ops.mesh.primitive_torus_add(major_radius=r0 * (1 + 0.7 * i), minor_radius=0.0028, major_segments=48, minor_segments=8, location=mrk, rotation=(math.radians(90), 0, 0))
        o = bpy.context.object; o.name = f"{ad}{i}"; o.data.materials.append(ses_m); hs.append(o)
        if ANIM:
            per = max(ANIM // 2, 8)
            for f0 in range(1 + gecikme + i * per // n, ANIM + 1, per):
                anahtar(o, "scale", [(f0, Vector((0.35, 0.35, 0.35))), (min(f0 + per - 1, ANIM), Vector((1.5, 1.5, 1.5)))])
    return hs


def askilar(z0=0.12, H=0.6, xs=(-0.2, 0.2)):
    """peteği duvara tutan çelik askılar (petek üst kolektörünün arkasında)"""
    for x_ in xs:
        kutu(f"aski_d{x_}", (x_, 0.072, z0 + H - 0.0), (0.035, 0.012, 0.12), celik, 0.003)       # duvar plakası (petek üstünden görünür)
        kutu(f"aski_k{x_}", (x_, 0.04, z0 + H + 0.035), (0.026, 0.07, 0.014), celik, 0.002)      # kanca kolu, kolektörün üstüne biner
        kutu(f"aski_u{x_}", (x_, 0.006, z0 + H + 0.012), (0.026, 0.012, 0.04), celik, 0.002)     # kanca ucu, önden kolektörü tutar
    return [(x_, 0.02, z0 + H + 0.03) for x_ in xs]


EM8_ISIK = lambda: (isik((0.9, -1.4, 1.2), (0, 0, 0.4), 60, 1.5, (1.0, 0.9, 0.8)), isik((-1.0, -1.0, 0.6), (0, 0, 0.4), 25, 1.5, (0.5, 0.65, 1.0)))
if SAHNE in ("t1", "t3", "t5"):
    petek_oda()
    bos = bpy.data.objects.new("petek_bos", None); sc.collection.objects.link(bos); bos.location = (0, 0, 0.12)
    ad0 = set(o.name for o in bpy.data.objects)
    petek_kur("t", mod={"t1": "sicak", "t3": "sicak", "t5": "soguk"}[SAHNE])
    for o in bpy.data.objects:
        if o.name not in ad0 and o.name.startswith("t_d"): pass
    noktalar = askilar()
    if SAHNE == "t1":
        ses_halkasi("sh1", (noktalar[1][0], -0.05, noktalar[1][2]), 0.03); ses_halkasi("sh2", (0.33, -0.05, 0.06), 0.025, 3, 6)
        k, hd = kamera((0.42, -1.25, 0.71), (0.06, 0, 0.52), 34, 6.0); yorunge(k, hd, 10, 0.08)   # em8 ilk kare: kanca yazısına üstte boşluk
    elif SAHNE == "t3":   # genleşme: soğuk hâlin silik çerçevesi + dışa oklar
        cerceve = malzeme("soguk_cerceve", (0.3, 0.6, 1.0), puruz=0.3, isik=1.5, isik_renk=(0.3, 0.6, 1.0), alfa=0.9)
        W_, H_ = 0.52, 0.56
        for (x_, z_, w_, h_) in ((0, 0.12 + 0.02 + H_, W_, 0.006), (0, 0.14, W_, 0.006), (-W_ / 2, 0.14 + H_ / 2, 0.006, H_), (W_ / 2, 0.14 + H_ / 2, 0.006, H_)):
            kutu(f"cer{x_}{z_}", (x_, -0.045, z_), (w_, 0.004, h_), cerceve)
        gm = isik_m("genles_ok", (1.0, 0.45, 0.08), 3.5)
        for zz in (0.3, 0.55):
            ok("okL", (-0.25, -0.06, zz), (-0.36, -0.06, zz), 0.006, gm); ok("okR", (0.25, -0.06, zz), (0.36, -0.06, zz), 0.006, gm)
        ok("okU", (0.0, -0.06, 0.7), (0.0, -0.06, 0.8), 0.006, gm)
        ses_halkasi("sh1", (noktalar[1][0], -0.05, noktalar[1][2]), 0.03)
        k, hd = kamera((0.3, -1.3, 0.55), (0, 0, 0.45), 36, 6.0); yorunge(k, hd, 8, 0.08)
    else:   # t5 büzülme: içe oklar
        bm = isik_m("buzul_ok", (0.2, 0.6, 1.0), 3.5)
        for zz in (0.3, 0.55):
            ok("okL", (-0.38, -0.06, zz), (-0.28, -0.06, zz), 0.006, bm); ok("okR", (0.38, -0.06, zz), (0.28, -0.06, zz), 0.006, bm)
        ses_halkasi("sh1", (noktalar[0][0], -0.05, noktalar[0][2]), 0.025, 2)
        k, hd = kamera((-0.3, -1.3, 0.55), (0, 0, 0.45), 36, 6.0); yorunge(k, hd, 8, 0.08)
    EM8_ISIK()
elif SAHNE == "t2":   # sıcak su soğuk peteğe girer: üst sıcak, alt soğuk; üst kolektörde akış
    petek_oda(); petek_kur("t", mod="alt"); askilar()
    akis("giris_ak", [(-0.27, -0.03, 0.69), (0.26, -0.03, 0.69)], 8, 0.011, sicak_m, 0.008)
    EM8_ISIK(); k, hd = kamera((0.25, -1.2, 0.6), (0, 0, 0.44), 36, 6.0); yorunge(k, hd, 10, 0.08)
elif SAHNE == "t4":   # duvar boyunca giden boru, kelepçe (askı) noktasında sürtünme
    petek_oda()
    bk = malzeme("bakir8", (0.72, 0.36, 0.2), metal=0.9, puruz=0.3)
    silindir("t4_boru", (0.0, 0.035, 0.25), 0.016, 1.6, bk, "x")
    for x_ in (-0.25, 0.25):
        silindir(f"t4_kel{x_}", (x_, 0.035, 0.25), 0.021, 0.022, celik, "x")
        kutu(f"t4_kelayak{x_}", (x_, 0.065, 0.25), (0.018, 0.03, 0.012), celik, 0.002)
        silindir(f"t4_vida{x_}", (x_, 0.075, 0.25), 0.006, 0.012, celik, "y")
    gm = isik_m("uzama_ok", (1.0, 0.45, 0.08), 3.5)
    ok("t4_ok1", (-0.05, -0.01, 0.29), (0.08, -0.01, 0.29), 0.004, gm)
    ses_halkasi("sh4", (0.25, -0.0, 0.25), 0.022)
    if ANIM:
        b_ = bpy.data.objects["t4_boru"]; anahtar(b_, "location", [(1, Vector((-0.012, 0.035, 0.25))), (ANIM, Vector((0.012, 0.035, 0.25)))])
    isik((0.5, -0.8, 0.6), (0, 0, 0.25), 40, 1.2, (1.0, 0.9, 0.8)); isik((-0.6, -0.6, 0.3), (0, 0, 0.25), 15, 1.2, (0.5, 0.65, 1.0))
    k, hd = kamera((0.32, -0.85, 0.42), (0.14, 0.03, 0.25), 40, 5.0); yorunge(k, hd, 10, 0.1)
elif SAHNE == "t7":   # salonda petek, pencere altı, ısınırken ses halkaları
    petek_oda(); petek_kur("t", mod="sicak"); nk = askilar()
    kutu("t7_pencere", (0, 0.07, 1.25), (0.9, 0.02, 0.7), malzeme("cam_t7", (0.35, 0.5, 0.75), puruz=0.05, isik=0.3, alfa=0.6))
    for (x_, z_, w_, h_) in ((0, 1.61, 0.98, 0.04), (0, 0.89, 0.98, 0.04), (-0.47, 1.25, 0.04, 0.74), (0.47, 1.25, 0.04, 0.74), (0, 1.25, 0.025, 0.7)):
        kutu(f"t7_cerceve{x_}{z_}", (x_, 0.05, z_), (w_, 0.05, h_), beyaz, 0.005)
    kutu("t7_denizlik", (0, 0.0, 0.86), (1.1, 0.16, 0.03), beyaz, 0.006)
    ses_halkasi("sh7", (nk[1][0], -0.05, nk[1][2]), 0.03)
    EM8_ISIK(); k, hd = kamera((0.6, -2.2, 0.95), (0, 0, 0.7), 32, 6.0); yorunge(k, hd, 8, 0.06)
if SAHNE == "k7":
    # manometre yakın plan: ibre yeşil bölgeden kırmızıya iner (rakam yok)
    kutu("panel7", (0, 0.02, 0), (0.6, 0.03, 0.36), beyaz, 0.01)
    piv = manometre((0, 0.0, 0.0), 0.09, 20)
    if ANIM:
        piv.keyframe_insert("rotation_euler", frame=1); piv.rotation_euler = (0, math.radians(-105), 0); piv.keyframe_insert("rotation_euler", frame=ANIM)
    isik((0.5, -0.8, 0.5), (0, 0, 0), 30, 1.0, (1.0, 0.92, 0.85)); isik((-0.6, -0.5, -0.2), (0, 0, 0), 12, 1.2, (0.6, 0.7, 1.0))
    kamera((0.1, -0.42, 0.06), (0, 0, 0), 50, 8.0)

ENGEL = {   # etiketin örtmemesi gereken eylem noktaları (dünya koordinatı)
    "k4": [(0, 0, -0.2 - 0.04 * i) for i in range(8)],
    "k5": [(0.005, 0, -0.05 - 0.05 * i) for i in range(8)],
    "k2": [(x_, KY + 0.04, ZA - (ZA - 0.22) * t_ / 6) for x_ in (KX + 0.06, KX - 0.06) for t_ in range(7)]
          + [(PETEK[0] - 0.36, -0.04, 0.22 + (PETEK[1] + 0.48 - 0.22) * t_ / 6) for t_ in range(7)],
}
SERBEST = {   # sahne başına serbest etiketler: (yazı, hedef, yön)
    "k3": [("Su", (0.0, -0.03, 0.06), (-0.15, 0, 0.1)), ("Lastik zar", (0.0, 0.01, -0.02), (0.06, 0, -0.17)), ("Sıkışan hava", (0.0, 0.045, 0.06), (0.12, 0, 0.12))],
    "k4": [("Emniyet ventili", (0, 0, 0.03), (0.12, 0, 0.1)), ("Tahliye borusu", (0, 0, -0.16), (0.1, 0, -0.04))],
    "k5": [("Sızıntı", (0.005, 0, -0.05), (0.12, 0, 0.06))],
    "k7": [("Basınç göstergesi", (0, -0.01, 0.09), (0, 0, 0.06))],
    "u1": [("Oda termostatı", (-0.9, -0.03, 1.5), (0, 0, 0.15)), ("Kombi", (KX, YF, KZ + 0.2), (0, 0, 0.25))],
    "u2": [("Gaz memeleri", (-0.1, 0, 0.035), (-0.08, 0, -0.12)), ("Alev çubuğu", (0.2, 0.02, 0.1), (0.06, 0, 0.12)), ("Gaz vanası", (-0.3, 0, -0.06), (-0.02, 0, -0.1))],
    "u2b": [("Alev çubuğu", (0.2, 0.02, 0.1), (0.06, 0, 0.12)), ("Gaz vanası", (-0.3, 0, -0.06), (-0.02, 0, -0.1))],
    "u2c": [("Alev çubuğu", (0.2, 0.02, 0.1), (0.06, 0, 0.12)), ("Akım", (0.15, 0.0, 0.07), (-0.1, 0, 0.1)), ("Kontrol devresi", (0.05, 0.09, -0.11), (0.05, 0, -0.1))],
    "u9": [("Kireç", (0, 0, 0.2), (0.12, 0, 0.12))],
    "u3": [("Sıcak su girer", (-0.42, 0, 0.53), (0, 0, 0.1)), ("Serinleyen su çıkar", (0.42, 0, 0.07), (0, 0, -0.1))],
    "u3b": [("Sıkışan hava", (0, 0, 0.47), (0.1, 0, 0.12))],
    "u4": [("Atık gaz dışarı", (0.3, 0, 0), (0, 0, -0.2)), ("Temiz hava içeri", (0.3, 0, 0.058), (0.05, 0, 0.22)), ("Fan", (-0.3, 0, 0), (0, 0, 0.12))],
    "u5": [("Kombiden sıcak su", (0.0, -0.105, 0.0), (0.05, -0.1, 0.16)), ("Şebeke suyu", (0.0, -0.075, -0.05), (0.05, -0.05, -0.16))],
    "u5b": [("Sıcak su", (0, -0.02, 0.0), (0.1, 0, 0.08))],
    "u6": [("Yoğuşan su", (0, 0, 0.09), (-0.15, 0, -0.02)), ("Tahliye borusu", (0.25, 0, -0.18), (0, 0, 0.08))],
    "u6b": [("Donmuş yoğuşma borusu", (0, -0.08, 0.15), (0.12, 0, 0.08))],
    "u7": [("Termostatik vana", (-0.05, 0, -0.09), (0, 0, 0.12))],
    "u8": [("Karbonmonoksit dedektörü", (0, -0.02, 2.1), (0, 0, 0.08))],
}
SERBEST.update({
    "p_ust_soguk": [("Soğuk", (0.0, -0.04, 0.62), (0.2, 0, 0.12)), ("Sıcak", (0.0, -0.04, 0.22), (0.2, 0, -0.1))],
    "p_alt_soguk": [("Sıcak", (0.0, -0.04, 0.62), (0.2, 0, 0.12)), ("Soğuk", (0.0, -0.04, 0.22), (0.2, 0, -0.1))],
    "p_hava": [("Hava", (0.1, -0.03, 0.63), (0.15, 0, 0.12)), ("Sıcak su", (-0.1, -0.03, 0.3), (-0.15, 0, -0.1))],
    "p_tortu": [("Tortu", (0.1, -0.03, 0.14), (0.15, 0, -0.08)), ("Sıcak su", (-0.15, -0.03, 0.55), (-0.15, 0, 0.12))],
    "p_tortu_yakin": [("Pas parçaları", (-0.05, -0.025, 0.19), (-0.1, 0, 0.1)), ("Tortu", (0.12, -0.025, 0.135), (0.08, 0, -0.08))],
    "p_hava_yakin": [("Sıkışan hava", (0.05, -0.02, 0.63), (0.1, 0, 0.1))],
    "p_trv": [("Dolgu", (0, 0, 0.21), (0.15, 0, 0.08)), ("Pim", (0, 0, 0.09), (0.15, 0, 0.0)), ("Sıcak su", (-0.15, 0, 0.0), (-0.05, 0, -0.1))],
    "p_trv_takili": [("Takılı pim", (0, 0, 0.09), (0.15, 0, 0.04)), ("Su geçemez", (-0.06, 0, 0.0), (-0.05, 0, -0.11))],
    "p_trv_dis": [("Termostatik vana", (-0.305, -0.02, 0.24), (-0.08, 0, 0.12))],
    "p_suzgec": [("Mıknatıslı süzgeç", (0, -0.05, 0.19), (0.14, 0, 0.08)), ("Yakalanan parçacıklar", (0.0, -0.02, 0.06), (0.15, 0, -0.08))],
    "p_biri_soguk": [("Buz gibi", (0.25, -0.04, 0.62), (0, 0, 0.15))],
    "p_mobilya": [("Kanepe önünü kapatıyor", (0, -0.4, 0.5), (0.3, 0, 0.2))],
    "p_denge": [("Pompaya yakın", (-0.75, -0.04, 0.5), (0, 0, 0.3)), ("Uzak", (1.05, -0.04, 0.5), (0, 0, 0.3))],
    "p_denge2": [("Dengeli", (-0.15, -0.04, 0.55), (0, 0, 0.25))],
    "p_hava_akim": [("Isınan hava", (0.0, -0.18, 1.0), (0.25, 0, 0.1)), ("Serin hava", (0.2, -0.4, 0.08), (0.2, 0, 0.12))],
    "p_perde": [("Perde", (0.45, -0.25, 1.2), (0.25, 0, 0.1))],
    "p_vida": [("Hava alma vidası", (0.283, 0, 0.685), (0.1, 0, 0.12)), ("Ayar vanası", (0.305, 0, 0.17), (0.1, 0, -0.12)), ("Termostatik vana", (-0.305, 0, 0.21), (-0.1, 0, 0.12))],
    "dort_petek": [("Üstü soğuk", (-0.9, -0.04, 0.72), (0, 0, 0.15)), ("Altı soğuk", (-0.3, -0.04, 0.72), (0, 0, 0.15)), ("Buz gibi", (0.3, -0.04, 0.72), (0, 0, 0.15)), ("Ilık", (0.9, -0.04, 0.72), (0, 0, 0.15))],
})
SERBEST.update({
    "t1": [("Askı", (0.2, 0.04, 0.76), (0.12, 0, 0.12))],
    "t2": [("Sıcak su", (0.0, -0.04, 0.64), (0.2, 0, 0.12)), ("Soğuk metal", (0.0, -0.04, 0.22), (0.2, 0, -0.1))],
    "t3": [("Genleşen metal", (0.25, -0.05, 0.55), (0.12, 0, 0.12)), ("Soğukken", (-0.26, -0.045, 0.3), (-0.1, 0, -0.12))],
    "t4": [("Boru", (-0.1, 0.035, 0.25), (-0.05, 0, 0.12)), ("Askı", (0.25, 0.035, 0.25), (0.05, 0, -0.1))],
    "t5": [("Soğuyan metal", (-0.25, -0.05, 0.55), (-0.12, 0, 0.12))],
    "t6": [("Hava", (0.1, -0.03, 0.63), (0.12, 0, 0.12)), ("Sıcak su", (-0.1, -0.03, 0.3), (-0.12, 0, -0.1))],
})
SERBEST_SABIT = {   # dikey (Shorts) elle konumlar: (yazı → (x, y))
    "u2c": {"Alev çubuğu": (0.72, 0.74), "Akım": (0.42, 0.74), "Kontrol devresi": (0.58, 0.355)},
    "u2b": {"Alev çubuğu": (0.72, 0.74), "Gaz vanası": (0.24, 0.74)},
    "u6b": {"Donmuş yoğuşma borusu": (0.5, 0.82)},
    "u6": {"Yoğuşan su": (0.5, 0.84), "Tahliye borusu": (0.25, 0.42)},
    "u3": {"Sıcak su girer": (0.3, 0.86), "Serinleyen su çıkar": (0.55, 0.36)},
    "t2": {"Sıcak su": (0.6, 0.86), "Soğuk metal": (0.62, 0.42)},
    "t4": {"Boru": (0.28, 0.7), "Askı": (0.7, 0.42)},
}
for (y_, h_, yon_) in SERBEST.get(SAHNE, []): etiket_serbest(y_, h_, yon_, None if YATAY else SERBEST_SABIT.get(SAHNE, {}).get(y_))
vurgula()
if sc.camera is not None and not os.environ.get("ETIKETSIZ"): etiketleri_kur(sc.camera)   # ETIKETSIZ=1: küçük resim için yazısız
# ince kontur (parçalar birbirinden ayrışsın); etiketler ve soluk parçalar hariç değil — x-ray görünümü
sc.render.use_freestyle = True; sc.view_layers[0].use_freestyle = True
if not sc.view_layers[0].freestyle_settings.linesets: sc.view_layers[0].freestyle_settings.linesets.new("kontur")
sc.render.line_thickness_mode = "ABSOLUTE"; sc.render.line_thickness = max(1.0, max(W, H) / 1100)
try:
    ls = sc.view_layers[0].freestyle_settings.linesets[0]
    if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new("kontur_stil")
    ls.linestyle.color = (0.04, 0.05, 0.09); ls.linestyle.thickness = max(1.0, max(W, H) / 1100)
    ls.select_by_visibility = True; ls.select_by_edge_types = True; ls.select_silhouette = True; ls.select_border = True; ls.select_crease = False
except Exception as e_:
    print("freestyle ayar", e_)
sc.render.engine = "CYCLES"; sc.cycles.samples = ORNEK; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 12; sc.cycles.transmission_bounces = 12; sc.cycles.transparent_max_bounces = 16
sc.render.resolution_x = W; sc.render.resolution_y = H
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
if os.environ.get("ISIDBG"): exec(open(os.environ["ISIDBG"]).read()); sys.exit(0)
if os.environ.get("KOLDBG"):
    for f_ in (1, 18, 26, ANIM or 1):
        sc.frame_set(f_); o_ = bpy.data.objects.get("vana_kolu")
        if o_: print("KOLDBG", f_, tuple(round(v, 3) for v in o_.matrix_world.translation), tuple(round(v, 2) for v in o_.rotation_euler), o_.parent)
    sys.exit(0)
if ANIM:
    sc.frame_start, sc.frame_end = 1, ANIM; sc.render.filepath = CIKTI + "_"; bpy.ops.render.render(animation=True)
else:
    sc.render.filepath = CIKTI; bpy.ops.render.render(write_still=True)
print("tamam", CIKTI)
