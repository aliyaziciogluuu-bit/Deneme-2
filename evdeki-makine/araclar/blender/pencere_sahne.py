"""em3 çift cam pencere sahneleri (Blender, Cycles).
Kullanım: <bpyenv>/bin/python pencere_sahne.py <sahne> <cikti> <genislik> <yukseklik> <ornek> [--anim KARE]
Sahneler:
  b1 içeriden kış gecesi pencere, iç yüzde buğu (anim: kamera yaklaşır)
  b2 kesit (yan), üç yer işareti: iç yüz / ara / dış yüz (ara olan parlak)
  b3 patlatılmış görünüm: parçalar yerine oturur (anim)
  b4 ısı kamerası görünümü: tek cam (sıcak, ısı kaçıyor) / çift cam (soğuk), dışarıdan
  b5 kenar kesiti yakın: ara çıta, nem alıcı taneler, conta
  b6 iç yüzde buğu damlaları oluşur, nemli hava cama gelir (anim)
  b7 dışarıdan sabah: dış yüzde çiy
  b8 kenar kesiti: çatlak conta, nem içeri sızar, iki cam arası buğulanır (anim)
  b9 dışarıdan gece: sıcak ışıklı pencere, kar
Ölçek gerçek değil: cam kalınlığı ve boşluk okunurluk için büyütülmüştür.
"""
import bpy, bmesh, math, sys, random
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
SAHNE, CIKTI, W, H, ORNEK = a[0], a[1], int(a[2]), int(a[3]), int(a[4])
ANIM = int(a[a.index("--anim") + 1]) if "--anim" in a else 0
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
random.seed(7)

# ölçüler (x genişlik, y derinlik: içerisi -y, dışarısı +y, z yükseklik)
PW, PH, ZC = 1.4, 1.8, 1.5          # cam boyu, merkez yüksekliği
T, G = 0.03, 0.12                   # cam kalınlığı, boşluk
YI, YO = -(G / 2 + T), (G / 2 + T)  # iç camın oda yüzü, dış camın dış yüzü
KESIT = SAHNE in ("b2", "b5", "b8")
TERMAL = SAHNE == "b4"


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


def buzlu(ad, yogun=1.0, alttan=True):
    """buğu katmanı: buzlu cam + saydam karışımı, gürültü ve alttan yoğunlaşma; 'yogun' değeri canlandırılabilir"""
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial"); mix = nt.nodes.new("ShaderNodeMixShader")
    sd = nt.nodes.new("ShaderNodeBsdfTransparent"); bz = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bz.inputs["Base Color"].default_value = (0.78, 0.83, 0.9, 1); bz.inputs["Roughness"].default_value = 0.6
    for ad_ in ("Transmission Weight", "Transmission"):
        if ad_ in bz.inputs: bz.inputs[ad_].default_value = 0.65; break
    tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9.0
    nz.inputs["Detail"].default_value = 6.0
    sep = nt.nodes.new("ShaderNodeSeparateXYZ"); mt = nt.nodes.new("ShaderNodeMath"); mt.operation = "MULTIPLY"
    # nesne koordinatı = dünya koordinatı (kutu() konumu uygular): z, ZC±PH/2 aralığında
    g1 = nt.nodes.new("ShaderNodeMath"); g1.operation = "SUBTRACT"; g1.inputs[0].default_value = ZC + 0.5
    gr = nt.nodes.new("ShaderNodeMath"); gr.operation = "MULTIPLY_ADD"; gr.use_clamp = True
    gr.inputs[1].default_value = (1 / 1.3) if alttan else 0.0; gr.inputs[2].default_value = 0.0 if alttan else 0.6
    yg = nt.nodes.new("ShaderNodeMath"); yg.operation = "MULTIPLY"; yg.inputs[1].default_value = yogun; yg.name = "yogun"
    cl = nt.nodes.new("ShaderNodeMath"); cl.operation = "MULTIPLY"; cl.use_clamp = True
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(tc.outputs["Object"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], g1.inputs[1]); nt.links.new(g1.outputs[0], gr.inputs[0]); nt.links.new(nz.outputs["Fac"], mt.inputs[0]); nt.links.new(gr.outputs[0], mt.inputs[1])
    nt.links.new(mt.outputs[0], cl.inputs[0]); cl.inputs[1].default_value = 1.5
    nt.links.new(cl.outputs[0], yg.inputs[0]); nt.links.new(yg.outputs[0], mix.inputs[0])
    nt.links.new(sd.outputs[0], mix.inputs[1]); nt.links.new(bz.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], o.inputs[0])
    m.blend_method = "BLEND" if hasattr(m, "blend_method") else None
    return m


def kutu(ad, mrk, olc, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=mrk); o = bpy.context.object; o.name = ad; o.scale = olc
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 3
    o.data.materials.append(mat); return o


def kure_bulutu(ad, noktalar, mat, alt=2, yolc=1.0, buyume=False):
    """çok sayıda küçük küreyi tek nesnede toplar (hızlı); yolc: y yönünde basıklık; buyume: 'buyuk' şekil anahtarı (küçükten büyümeye)"""
    me = bpy.data.meshes.new(ad); bm = bmesh.new(); merkez = []
    for nk in noktalar:
        p, r = nk[0], nk[1]; zs = nk[2] if len(nk) > 2 else 1.0  # zs: dikey uzama (akan damla)
        g = bmesh.ops.create_icosphere(bm, subdivisions=alt, radius=r)
        for v in g["verts"]: v.co.y *= yolc; v.co.z *= zs
        bmesh.ops.translate(bm, verts=g["verts"], vec=Vector(p)); merkez += [Vector(p)] * len(g["verts"])
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ad, me); sc.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    o.data.materials.append(mat)
    if buyume:
        o.shape_key_add(name="Basis"); k = o.shape_key_add(name="buyuk"); b = o.data.shape_keys.key_blocks["Basis"]
        for i, v in enumerate(b.data): v.co = merkez[i] + (v.co - merkez[i]) * 0.04
        k.value = 1.0
    return o


# ---------------- malzemeler
cam_m = malzeme("cam", (0.92, 0.97, 1.0), puruz=0.02, gecir=1.0, ior=1.45)
su_m = malzeme("su", (1.0, 1.0, 1.0), puruz=0.0, gecir=1.0, ior=1.33)  # em3 görsel RET: gri boncuk yerine tam saydam su
pvc_m = malzeme("pvc", (0.78, 0.79, 0.8), puruz=0.35, kaplama=0.2)
cita_m = malzeme("cita", (0.75, 0.77, 0.8), metal=1.0, puruz=0.28)
conta_m = malzeme("conta", (0.02, 0.02, 0.025), puruz=0.7)
tane_m = malzeme("tane", (0.85, 0.8, 0.6), puruz=0.5, isik=0.15, isik_renk=(1.0, 0.75, 0.35))
duvar_ic = malzeme("duvar_ic", (0.055, 0.07, 0.12), puruz=0.75)
duvar_dis = malzeme("duvar_dis", (0.16, 0.17, 0.2), puruz=0.9)
duvar_kes = malzeme("duvar_kes", (0.5, 0.45, 0.4), puruz=0.9)
ahsap_m = malzeme("ahsap", (0.22, 0.12, 0.06), puruz=0.35, kaplama=0.3)
kar_m = isik_m("kar", (0.85, 0.9, 1.0), 1.2)
gok_m = isik_m("gok", (0.02, 0.04, 0.12), 1.0)
pencere_uzak = isik_m("uzak", (1.0, 0.6, 0.25), 2.2)
turuncu = isik_m("turuncu", (1.0, 0.45, 0.08), 8.0)
soluk = isik_m("soluk", (0.5, 0.35, 0.2), 1.5)
nem_m = isik_m("nem", (0.1, 0.4, 1.0), 1.6)
hava_m = malzeme("hava", (1, 1, 1), puruz=0.6, isik=0.35, isik_renk=(0.9, 0.95, 1.0), alfa=0.18)

parcalar = []   # kesitte kesilecek nesneler


def igu(acik=False):
    """yalıtımlı cam ünitesi: iki cam, ara çıta (alt çıta oyuk + nem alıcı taneler), conta"""
    out = {}
    out["ic_cam"] = kutu("ic_cam", (0, -(G / 2 + T / 2), ZC), (PW, T, PH), cam_m)
    out["dis_cam"] = kutu("dis_cam", (0, (G / 2 + T / 2), ZC), (PW, T, PH), cam_m)
    cw, cy = 0.07, G - 0.012        # çıta genişliği (düzlemde), derinliği
    e = 0.035                        # conta bandı (cam kenarı ile çıta arası)
    z0, z1 = ZC - PH / 2 + e, ZC + PH / 2 - e
    x0, x1 = -PW / 2 + e, PW / 2 - e
    # üst, sol, sağ çıtalar dolu
    out["cita_u"] = kutu("cita_u", (0, 0, z1 - cw / 2), (x1 - x0, cy, cw), cita_m)
    out["cita_l"] = kutu("cita_l", (x0 + cw / 2, 0, ZC), (cw, cy, z1 - z0 - 2 * cw), cita_m)
    out["cita_r"] = kutu("cita_r", (x1 - cw / 2, 0, ZC), (cw, cy, z1 - z0 - 2 * cw), cita_m)
    # alt çıta: oyuk kutu (4 duvar) + içinde taneler
    s = 0.006; zc = z0 + cw / 2
    out["cita_a1"] = kutu("cita_a1", (0, 0, z0 + s / 2), (x1 - x0, cy, s), cita_m)
    out["cita_a2"] = kutu("cita_a2", (0, 0, z0 + cw - s / 2), (x1 - x0, cy, s), cita_m)
    out["cita_a3"] = kutu("cita_a3", (0, -cy / 2 + s / 2, zc), (x1 - x0, s, cw), cita_m)
    out["cita_a4"] = kutu("cita_a4", (0, cy / 2 - s / 2, zc), (x1 - x0, s, cw), cita_m)
    tn = []
    for _ in range(420):
        tn.append(((random.uniform(-0.3, 0.0), random.uniform(-cy / 2 + 0.016, cy / 2 - 0.016), random.uniform(z0 + 0.016, z0 + cw - 0.016)), random.uniform(0.008, 0.011)))
    out["taneler"] = kure_bulutu("taneler", tn, tane_m, alt=1)
    # conta: çıtanın dışında, iki cam arasında
    cd = G - 0.004
    out["conta_a"] = kutu("conta_a", (0, 0, ZC - PH / 2 + e / 2), (PW, cd, e), conta_m)
    out["conta_u"] = kutu("conta_u", (0, 0, ZC + PH / 2 - e / 2), (PW, cd, e), conta_m)
    out["conta_l"] = kutu("conta_l", (-PW / 2 + e / 2, 0, ZC), (e, cd, PH - 2 * e), conta_m)
    out["conta_r"] = kutu("conta_r", (PW / 2 - e / 2, 0, ZC), (e, cd, PH - 2 * e), conta_m)
    return out


def cerceve_duvar():
    fw, fd = 0.11, 0.34
    o = []
    o.append(kutu("cer_a", (0, 0, ZC - PH / 2 - fw / 2 + 0.03), (PW + 2 * fw, fd, fw), pvc_m, 0.01))
    o.append(kutu("cer_u", (0, 0, ZC + PH / 2 + fw / 2 - 0.03), (PW + 2 * fw, fd, fw), pvc_m, 0.01))
    o.append(kutu("cer_l", (-PW / 2 - fw / 2 + 0.03, 0, ZC), (fw, fd, PH), pvc_m, 0.01))
    o.append(kutu("cer_r", (PW / 2 + fw / 2 - 0.03, 0, ZC), (fw, fd, PH), pvc_m, 0.01))
    dk = 0.5; dy = 0.05
    WX = PW / 2 + fw - 0.03; zA = ZC - PH / 2 - fw + 0.03; zU = ZC + PH / 2 + fw - 0.03
    o.append(kutu("duv_l", (-WX - 2.5, dy, 2.0), (5.0, dk, 6.0), duvar_ic))
    o.append(kutu("duv_r", (WX + 2.5, dy, 2.0), (5.0, dk, 6.0), duvar_ic))
    o.append(kutu("duv_a", (0, dy, zA / 2 - 1.0), (2 * WX, dk, zA + 2.0), duvar_ic))
    o.append(kutu("duv_u", (0, dy, (zU + 5.0) / 2), (2 * WX, dk, 5.0 - zU), duvar_ic))
    o.append(kutu("pervaz", (0, -0.33, zA - 0.025), (2 * WX + 0.25, 0.32, 0.05), ahsap_m, 0.008))
    return o


def kesit_uygula(nesneler, x=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x + 10, 0, 2)); k = bpy.context.object; k.scale = (20, 20, 20)
    k.hide_render = True; k.hide_viewport = True
    for o in nesneler:
        if o.type != "MESH": continue
        m = o.modifiers.new("kes", "BOOLEAN"); m.operation = "DIFFERENCE"; m.object = k; m.solver = "EXACT"
    # kesik yüzlerin malzemesi aynı kalır; duvar kesiti açık ton
    return k


def su_bugu_m():
    m = bpy.data.materials.new("su_bugu"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.6
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (0.3, 0.34, 0.42, 1); cr.color_ramp.elements[1].color = (0.04, 0.05, 0.08, 1); cr.color_ramp.elements[1].position = 0.75
    nt.links.new(lw.outputs["Facing"], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.12; b.inputs["Coat Weight"].default_value = 1.0; b.inputs["Coat Roughness"].default_value = 0.02
    if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = 0.9
    return m


def damlalar(y, adet, zmin, zmax, rmin, rmax, yon=-1, ad="damla", xmax=None, mat=None, cakisma=False):
    n = []; izgara = {}
    for _ in range(adet):
        z = zmin + (zmax - zmin) * (random.random() ** 1.15)  # alt kenarda yığılma azaltıldı
        r = random.uniform(rmin, rmax) * (1.25 if z < zmin + 0.2 * (zmax - zmin) else 1.0)
        zs = random.uniform(1.8, 2.6) if random.random() < 0.05 and r > (rmin + rmax) / 2 else 1.0  # birkaç akan damla
        x = random.uniform(-PW / 2 + 0.06, PW / 2 - 0.06 if xmax is None else xmax)
        if cakisma:  # em3 2. RET: üst üste binen damlalar çift halka yapıyordu → değmeyenler kalır
            hx, hz = int(x / 0.03), int(z / 0.03); yakin = [q for i in (-1, 0, 1) for j in (-1, 0, 1) for q in izgara.get((hx + i, hz + j), [])]
            if any((x - qx) ** 2 + (z - qz) ** 2 < (r * zs + qr + 0.002) ** 2 for qx, qz, qr in yakin): continue
            izgara.setdefault((hx, hz), []).append((x, z, r * zs))
        n.append(((x, y + yon * r * 0.5, z), r, zs))
    return kure_bulutu(ad, n, mat or su_m, yolc=0.45, buyume=True)


def isik(k, h, g, b, r=(1, 1, 1)):
    bpy.ops.object.light_add(type="AREA", location=k); l = bpy.context.object
    l.data.energy = g; l.data.size = b; l.data.color = r; l.rotation_euler = (Vector(h) - Vector(k)).to_track_quat("-Z", "Y").to_euler()
    l.visible_camera = False; l.visible_transmission = False; l.visible_glossy = False
    return l


def dis_dunya(sabah=False):
    """dışarısı: gece gökyüzü düzlemi, uzak sıcak pencereler, kar"""
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 9, 3)); g = bpy.context.object; g.scale = (40, 20, 1)
    g.rotation_euler = (math.radians(90), 0, 0)
    g.data.materials.append(isik_m("gok2", (0.25, 0.4, 0.65) if sabah else (0.02, 0.04, 0.12), 1.0))
    if not sabah and SAHNE != "b3":
        for i in range(18):
            kutu(f"uzak{i}", (random.uniform(-6, 6), 8.5, random.uniform(0.8, 5)), (0.25, 0.05, 0.35), pencere_uzak)
    kar = []
    for _ in range(260):
        kar.append(((random.uniform(-4, 4), random.uniform(0.6, 7.0), random.uniform(-0.5, 5.5)), random.uniform(0.008, 0.02)))
    return kure_bulutu("kar", kar, kar_m, alt=1) if not sabah else None


def dunya_rengi(r):
    d = bpy.data.worlds.new("d"); sc.world = d; d.use_nodes = True; d.node_tree.nodes["Background"].inputs[0].default_value = (*r, 1)


def kamera(kp, hp, lens, f=None):
    bpy.ops.object.empty_add(location=hp); hd = bpy.context.object
    bpy.ops.object.camera_add(location=kp); k = bpy.context.object; sc.camera = k
    k.constraints.new("TRACK_TO").target = hd; k.data.lens = lens
    if f:
        k.data.dof.use_dof = True; k.data.dof.focus_object = hd; k.data.dof.aperture_fstop = f
    return k, hd


def ileri(k, kp, hp, oran):
    v = Vector(hp) - Vector(kp)
    k.location = Vector(kp); k.keyframe_insert("location", frame=1)
    k.location = Vector(kp) + v * oran; k.keyframe_insert("location", frame=ANIM)


# ---------------- sahneler
if TERMAL:
    # ısı kamerası: dışarıdan duvar ve iki pencere; renk = sıcaklık (mor soğuk → sarı sıcak), rakam yok
    dunya_rengi((0.01, 0.0, 0.03))
    def termal(ad, renk, guc=1.0):
        return isik_m(ad, renk, guc)
    duvar_t = bpy.data.materials.new("duvar_t"); duvar_t.use_nodes = True; nt = duvar_t.node_tree; nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial"); e = nt.nodes.new("ShaderNodeEmission"); nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 3.0; cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (0.08, 0.0, 0.22, 1); cr.color_ramp.elements[1].color = (0.22, 0.02, 0.4, 1)
    nt.links.new(nz.outputs["Fac"], cr.inputs[0]); nt.links.new(cr.outputs[0], e.inputs[0]); e.inputs[1].default_value = 1.0; nt.links.new(e.outputs[0], o.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.3, 2.0)); d = bpy.context.object; d.scale = (8, 6, 1)
    d.rotation_euler = (math.radians(90), 0, 0); d.data.materials.append(duvar_t)

    # em3 görsel RET sonrası: üstte TEK cam, altta ÇİFT cam; ikisi de yandan açılı, kalınlık görünür.
    # Turuncu ısı okları odadan (arkadan) gelir: tek camdan kalın geçer, çift camda aradaki boşlukta durur. Rakam/yazı yok.
    d.location = (0, -2.5, 2.0)
    def gradyan_m(ad, sicak, soguk, guc=1.2):
        m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
        o = nt.nodes.new("ShaderNodeOutputMaterial"); e = nt.nodes.new("ShaderNodeEmission"); tc = nt.nodes.new("ShaderNodeTexCoord")
        gr = nt.nodes.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"; mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Location"].default_value = (-0.5, -0.5, -0.5); mp.inputs["Scale"].default_value = (1.4, 1.4, 1.4)
        cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*soguk, 1); cr.color_ramp.elements[1].color = (*sicak, 1)
        nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"]); nt.links.new(mp.outputs[0], gr.inputs["Vector"]); nt.links.new(gr.outputs["Fac"], cr.inputs[0])
        nt.links.new(cr.outputs[0], e.inputs[0]); e.inputs[1].default_value = guc; nt.links.new(e.outputs[0], o.inputs[0]); return m
    cer_m = isik_m("cer_t", (0.5, 0.08, 0.42), 1.2)
    ok_m = isik_m("ok_t", (1.0, 0.35, 0.02), 1.6)
    def ok(ad, x, y0, y1, z, kalin, ust):
        bpy.ops.mesh.primitive_cylinder_add(radius=kalin, depth=y1 - y0, location=(x, (y0 + y1) / 2, z), rotation=(math.radians(90), 0, 0)); c = bpy.context.object
        c.data.materials.append(ok_m); c.parent = ust
        bpy.ops.mesh.primitive_cone_add(radius1=kalin * 2.4, depth=kalin * 4, location=(x, y1 + kalin * 2, z), rotation=(math.radians(-90), 0, 0)); k = bpy.context.object
        k.data.materials.append(ok_m); k.parent = ust
    def levha(ad, y, mat, ust):
        o = kutu(ad, (0, y, 0), (1.3, 0.035, 0.9), mat); o.parent = ust
        for dx, dz, sx, sz in ((0, -0.48, 1.4, 0.06), (0, 0.48, 1.4, 0.06), (-0.68, 0, 0.06, 1.0), (0.68, 0, 0.06, 1.0)):
            c = kutu(ad + f"c{dx}{dz}", (dx, y, dz), (sx, 0.05, sz), cer_m); c.parent = ust
    for ad, z, cift in (("tek", 2.75, False), ("cift", 1.25, True)):
        bpy.ops.object.empty_add(location=(0, 0, z)); ust = bpy.context.object; ust.rotation_euler = (0, 0, math.radians(-68))
        if cift:
            levha("cift_ic", -0.13, gradyan_m("cift_ic_m", (1.0, 0.55, 0.1), (0.85, 0.2, 0.05)), ust)   # oda tarafı: ılık
            levha("cift_dis", 0.13, gradyan_m("cift_dis_m", (0.25, 0.06, 0.5), (0.1, 0.02, 0.3)), ust)  # dış taraf: soğuk mor
            for i, (x, zz) in enumerate(((-0.35, 0.18), (0.0, -0.12), (0.35, 0.15))):
                ok(f"ok_c{i}", x, -0.75, -0.2, zz, 0.018, ust)  # ince oklar, boşluğa varmadan durur
        else:
            levha("tek_l", 0.0, gradyan_m("tek_m", (1.0, 0.92, 0.3), (1.0, 0.35, 0.03)), ust)  # sıcak: ısı kaçıyor
            for i, (x, zz) in enumerate(((-0.35, 0.18), (0.0, -0.12), (0.35, 0.15))):
                ok(f"ok_t{i}", x, -0.75, 0.62, zz, 0.045, ust)  # kalın oklar camı geçip dışarı çıkar
    kamera((1.2, 6.5, 2.0), (0.05, 0, 2.0), 58)
    kam = sc.camera
else:
    sabah = SAHNE == "b7"
    dunya_rengi((0.12, 0.17, 0.25) if sabah else (0.005, 0.008, 0.02))
    dis_dunya(sabah)
    duvar = cerceve_duvar(); parcalar += duvar
    if SAHNE == "b3":
        # patlatılmış görünüm: duvar/çerçeve yok, ünite karanlık odada havada
        for o in duvar: o.hide_render = True
    u = igu(); parcalar += list(u.values())
    if SAHNE in ("b7", "b9"):
        for o in duvar:
            if o.name.startswith("duv"): o.data.materials[0] = duvar_dis
    # oda zemini ve içeri ışığı
    zm = kutu("zemin", (0, -3.5, -0.05), (10, 6.5, 0.1), malzeme("parke", (0.12, 0.07, 0.04), puruz=0.3, kaplama=0.3))
    if SAHNE == "b3": zm.hide_render = True
    if not sabah:
        isik((-1.8, -3.0, 2.6), (0, 0, 1.4), 260 if SAHNE != "b3" else 380, 2.0, (1.0, 0.72, 0.45))
        isik((1.6, -2.4, 1.0), (0, 0, 1.5), 90, 1.5, (1.0, 0.8, 0.6))
        isik((0.0, 3.0, 3.0), (0, 0, 1.5), 140, 3.0, (0.4, 0.55, 1.0))
    else:
        isik((1.5, 3.5, 3.0), (0, 0, 1.5), 500, 4.0, (0.85, 0.92, 1.0)); isik((-2, -3, 2.5), (0, 0, 1.4), 120, 2.0, (1.0, 0.8, 0.6))

    if SAHNE in ("b1", "b6", "b7", "b8"):
        # damlalarda parlama için küçük, yansımada görünen sıcak/soğuk noktalar
        for pos, renk, e in (((-0.9, -1.6, 2.3), (1.0, 0.75, 0.5), 35), ((0.8, -1.2, 0.9), (1.0, 0.65, 0.4), 20), ((0.6, 1.4, 2.4), (0.6, 0.75, 1.0), 25)):
            bpy.ops.object.light_add(type="POINT", location=pos); pl = bpy.context.object; pl.data.energy = e; pl.data.color = renk; pl.data.shadow_soft_size = 0.05
            pl.visible_camera = False; pl.visible_glossy = False; pl.visible_transmission = False  # camda kopuk beyaz disk yapıyordu; yansımayı panel verir
        # damlalarda oda yansıması: kameranın görmediği, yalnız yansımada görünen geniş, loş panel (em3: damlalar delik gibi kararmasın)
        yon_y = -1 if SAHNE != "b7" else 1
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0.3, yon_y * 2.2, 1.7)); rp = bpy.context.object
        rp.scale = (3.0, 1.6, 1); rp.rotation_euler = (math.radians(90), 0, 0); rp.data.materials.append(isik_m("yansima", (1.0, 0.85, 0.7) if yon_y < 0 else (0.85, 0.9, 1.0), 1.5))
        rp.visible_camera = False; rp.visible_diffuse = False; rp.visible_shadow = False
    if SAHNE in ("b1", "b6"):
        bz = kutu("bugu", (0, YI - 0.0004, ZC), (PW, 0.001, PH), buzlu("bugu_m", yogun=1.0))
        dm = damlalar(YI, 1250, ZC - PH / 2 + 0.05, ZC + PH / 2 - 0.2, 0.004, 0.013, -1, mat=su_bugu_m(), cakisma=True)
        # her damlada küçük parlak yansıma: yalnız damlaları aydınlatan nokta ışık (ışık bağlama), camda disk yapmaz
        dk = bpy.data.collections.new("damla_k"); sc.collection.children.link(dk); dk.objects.link(dm)
        bpy.ops.object.light_add(type="POINT", location=(0.9, -1.6, 1.9)); pp = bpy.context.object; pp.data.energy = 150; pp.data.shadow_soft_size = 0.02
        pp.data.color = (1.0, 0.92, 0.82); pp.visible_camera = False
        try:
            pp.light_linking.receiver_collection = dk
        except Exception:
            pass
        if SAHNE == "b1":
            perde_m = malzeme("perde", (0.03, 0.05, 0.14), puruz=0.85)
            for sx in (-1, 1):
                bpy.ops.mesh.primitive_grid_add(x_subdivisions=60, y_subdivisions=4, size=1, location=(sx * 1.25, -0.42, 1.5))
                pr = bpy.context.object; pr.scale = (0.7, 3.2, 1); pr.rotation_euler = (math.radians(90), 0, 0)
                bpy.ops.object.transform_apply(scale=True, rotation=True)
                for v in pr.data.vertices: v.co.y += 0.05 * math.sin(v.co.x * 40)
                pr.data.materials.append(perde_m); bpy.ops.object.shade_smooth()
            k, hd = kamera((0.35, -3.3, 1.55), (0, 0, 1.45), 30, 5.6)
            if ANIM: ileri(k, (0.35, -3.3, 1.55), (0, 0, 1.45), 0.35)
        else:
            k, hd = kamera((0.25, -0.75, 1.05), (0, YI, 0.95), 40, 2.8)
            hd.location = (0, YI, 0.95)
            puf = []
            # nemli hava: küçük, soluk kabarcıklar; kameranın önünü kapatmaz (kamera y=-0.75)
            for i in range(0):  # kabarcıklar odak dışında leke gibi duruyordu; kaldırıldı (em3)
                bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.012, 0.028), location=(random.uniform(-0.35, 0.15), random.uniform(-0.38, -0.22), random.uniform(0.8, 1.12)))
                o = bpy.context.object; o.data.materials.append(hava_m); bpy.ops.object.shade_smooth(); puf.append(o)
            if ANIM:
                kb = dm.data.shape_keys.key_blocks["buyuk"]; kb.value = 0.0; kb.keyframe_insert("value", frame=1); kb.value = 1.0; kb.keyframe_insert("value", frame=ANIM)
                yg = bz.data.materials[0].node_tree.nodes["yogun"]
                yg.inputs[1].default_value = 0.0; yg.inputs[1].keyframe_insert("default_value", frame=1)
                yg.inputs[1].default_value = 1.0; yg.inputs[1].keyframe_insert("default_value", frame=ANIM)
                for o in puf:
                    p0 = o.location.copy(); o.keyframe_insert("location", frame=1)
                    o.location = (p0.x, YI - 0.02, p0.z + 0.04); o.keyframe_insert("location", frame=ANIM)
    elif SAHNE == "b7":
        damlalar(YO, 1600, ZC - PH / 2 + 0.05, ZC + PH / 2 - 0.1, 0.004, 0.012, +1, "cig")
        bz = kutu("bugu_dis", (0, YO + 0.0004, ZC), (PW, 0.001, PH), buzlu("bugu_dis_m", yogun=0.7, alttan=False))
        # em3 görsel RET: dışarıda olduğumuz belli olsun → tuğla cephe + alçak, sıcak sabah güneşi
        tg = bpy.data.materials.new("tugla"); tg.use_nodes = True; nt = tg.node_tree; bs = nt.nodes["Principled BSDF"]
        br = nt.nodes.new("ShaderNodeTexBrick"); br.inputs["Color1"].default_value = (0.42, 0.17, 0.09, 1); br.inputs["Color2"].default_value = (0.32, 0.12, 0.07, 1)
        br.inputs["Mortar"].default_value = (0.55, 0.52, 0.48, 1); br.inputs["Scale"].default_value = 3.2; br.inputs["Mortar Size"].default_value = 0.015
        tcb = nt.nodes.new("ShaderNodeTexCoord"); mpb = nt.nodes.new("ShaderNodeMapping"); mpb.inputs["Rotation"].default_value = (math.radians(90), 0, 0)
        nt.links.new(tcb.outputs["Object"], mpb.inputs["Vector"]); nt.links.new(mpb.outputs[0], br.inputs["Vector"]); nt.links.new(br.outputs["Color"], bs.inputs["Base Color"])
        bs.inputs["Roughness"].default_value = 0.85
        for o in duvar:
            if o.name.startswith("duv"): o.data.materials[0] = tg
        bpy.ops.object.light_add(type="SUN", location=(3, 5, 4)); gs = bpy.context.object; gs.data.energy = 1.6; gs.data.color = (1.0, 0.72, 0.45)
        gs.rotation_euler = (math.radians(75), 0, math.radians(150)); gs.data.angle = math.radians(2)
        kamera((-0.6, 3.6, 1.55), (0, 0, 1.45), 30, 5.6)
    elif SAHNE == "b9":
        # dışarıdan gece; içeride sıcak oda ışığı
        isik((0.6, -1.8, 2.2), (0, 0, 1.2), 160, 2.5, (1.0, 0.6, 0.3))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.18, location=(0.35, -1.6, 1.05)); lm = bpy.context.object
        lm.data.materials.append(isik_m("lamba", (1.0, 0.55, 0.22), 4.0)); bpy.ops.object.shade_smooth()
        bpy.ops.object.light_add(type="POINT", location=(0.35, -1.6, 1.05)); bpy.context.object.data.energy = 60; bpy.context.object.data.color = (1.0, 0.6, 0.3)
        isik((-1.5, 3.5, 3.5), (0, 0, 1.5), 60, 3.0, (0.5, 0.65, 1.0))
        k, hd = kamera((-0.55, 3.4, 1.25), (0, 0, 1.5), 30, 5.6)
    elif SAHNE == "b3":
        kp, hp = (2.3, -3.0, 2.3), (0, 0, ZC)
        k, hd = kamera(kp, hp, 34, 6.0)
        gaz = kutu("gaz", (0, 0, ZC), (PW - 0.1, G - 0.02, PH - 0.1), malzeme("gaz_m", (0.6, 0.8, 1.0), puruz=0.5, isik=0.6, isik_renk=(0.5, 0.75, 1.0), alfa=0.0))
        if ANIM:
            def uc(o, ofs, f0, f1):
                p = o.location.copy(); o.location = p + Vector(ofs); o.keyframe_insert("location", frame=1); o.keyframe_insert("location", frame=f0)
                o.location = p; o.keyframe_insert("location", frame=f1)
            N = ANIM
            uc(u["ic_cam"], (0, -0.45, 0), 1, int(N * 0.4)); uc(u["dis_cam"], (0, 0.45, 0), 1, int(N * 0.4))  # em3 RET: parçalar yakından gelir, havada dağınık durmaz
            for ad, ofs in (("cita_u", (0, 0, 0.22)), ("cita_l", (-0.22, 0, 0)), ("cita_r", (0.22, 0, 0)), ("cita_a1", (0, 0, -0.22)), ("cita_a2", (0, 0, -0.22)), ("cita_a3", (0, 0, -0.22)), ("cita_a4", (0, 0, -0.22)), ("taneler", (0, 0, -0.22))):
                uc(u[ad], ofs, 1, int(N * 0.5))
            for ad, ofs in (("conta_u", (0, 0, 0.3)), ("conta_a", (0, 0, -0.3)), ("conta_l", (-0.3, 0, 0)), ("conta_r", (0.3, 0, 0))):
                uc(u[ad], ofs, int(N * 0.1), int(N * 0.65))
            b = gaz.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Alpha"]
            b.default_value = 0.0; b.keyframe_insert("default_value", frame=int(N * 0.65))
            b.default_value = 0.35; b.keyframe_insert("default_value", frame=N)
            k.location = Vector(kp); k.keyframe_insert("location", frame=1)
            k.location = Vector((1.5, -3.4, 2.0)); k.keyframe_insert("location", frame=N)
        else:
            gaz.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.35
    elif KESIT:
        kesit_uygula(parcalar)
        zA = ZC - PH / 2
        if SAHNE == "b2":
            for y, parlak in ((YI - 0.04, False), (0.0, True), (YO + 0.04, False)):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05 if parlak else 0.035, location=(0.0, y, ZC - 0.25))
                o = bpy.context.object; o.data.materials.append(turuncu if parlak else soluk); bpy.ops.object.shade_smooth()
                bpy.ops.mesh.primitive_torus_add(major_radius=0.09 if parlak else 0.065, minor_radius=0.006, location=(0.01, y, ZC - 0.25), rotation=(0, math.radians(90), 0))
                bpy.context.object.data.materials.append(turuncu if parlak else soluk)
            kamera((1.55, -0.95, 1.4), (0, 0, 1.3), 34, 8.0)
        elif SAHNE == "b5":
            isik((1.2, -0.6, 0.9), (0, 0, zA + 0.1), 60, 0.6, (1.0, 0.9, 0.8))
            kamera((0.75, -0.42, zA + 0.32), (0, 0, zA + 0.07), 45, 2.8)
        elif SAHNE == "b8":
            isik((1.2, -0.6, 0.9), (0, 0, zA + 0.1), 60, 0.6, (1.0, 0.9, 0.8))
            # çatlak: alt contada yarık (karanlık boşluk) + içeri sızan mavi nem damlaları + aradaki buğu
            u["conta_a"].modifiers["kes"].show_render = True
            bpy.ops.mesh.primitive_cube_add(size=1, location=(-0.012, 0.0, zA + 0.018)); yk = bpy.context.object; yk.scale = (0.03, G * 0.7, 0.05)  # kesit yüzünde görünür; yk.hide_render = True
            m = u["conta_a"].modifiers.new("yarik", "BOOLEAN"); m.operation = "DIFFERENCE"; m.object = yk; m.solver = "EXACT"
            # em3 görsel RET: çatlak görünsün → yarığın içinde ince, parlak açık-mavi çizgi (dış nemli havanın girdiği yer)
            kutu("yarik_isik", (0.003, 0.0, zA + 0.018), (0.004, G * 0.75, 0.012), isik_m("yarik_m", (0.05, 0.45, 1.0), 2.5))
            ara = kutu("ara_bugu", (0, 0, ZC), (PW - 0.08, 0.002, PH - 0.08), buzlu("ara_m", yogun=1.0))
            # aradaki buğuyu kesitte iki camın iç yüzlerine de damla olarak koy
            # kesit boolean'ı damla bulutunu kesmiyordu (kesilen yarıdaki damlalar havada kalıyordu): damlalar yalnız x<0'a konur
            d1 = damlalar(-G / 2, 450, ZC - PH / 2 + 0.06, ZC - 0.1, 0.003, 0.009, +1, "ara_d1", xmax=-0.012); d2 = damlalar(G / 2, 450, ZC - PH / 2 + 0.06, ZC - 0.1, 0.003, 0.009, -1, "ara_d2", xmax=-0.012)
            kesit_uygula([ara], x=0.0)
            nm = []
            for i in range(12):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.012, 0.018), location=(-0.022 + random.uniform(-0.01, 0.01), random.uniform(-0.02, 0.02), zA - 0.08 - 0.04 * i))
                o = bpy.context.object; o.data.materials.append(nem_m); bpy.ops.object.shade_smooth(); nm.append(o)
            kamera((0.62, -0.34, zA + 0.3), (-0.05, 0, zA + 0.08), 40, 3.2)  # çatlağa yakın
            if "kar" in bpy.data.objects: bpy.data.objects["kar"].hide_render = True  # yakın kar taneleri ekranı dolduruyordu
            if ANIM:
                yg = ara.data.materials[0].node_tree.nodes["yogun"]
                yg.inputs[1].default_value = 0.0; yg.inputs[1].keyframe_insert("default_value", frame=1)
                yg.inputs[1].default_value = 1.2; yg.inputs[1].keyframe_insert("default_value", frame=ANIM)
                for d in (d1, d2):
                    kb = d.data.shape_keys.key_blocks["buyuk"]; kb.value = 0.0; kb.keyframe_insert("value", frame=1); kb.value = 1.0; kb.keyframe_insert("value", frame=ANIM)
                for i, o in enumerate(nm):
                    p0 = o.location.copy(); o.keyframe_insert("location", frame=1)
                    o.location = (p0.x - random.uniform(0.0, 0.05), p0.y, zA + 0.03 + 0.028 * i); o.keyframe_insert("location", frame=ANIM)

# kar düşüşü (anim)
if ANIM and "kar" in bpy.data.objects:
    kr = bpy.data.objects["kar"]; kr.keyframe_insert("location", frame=1); kr.location.z -= 0.6; kr.keyframe_insert("location", frame=ANIM)

sc.render.engine = "CYCLES"; sc.cycles.samples = ORNEK; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 16; sc.cycles.transmission_bounces = 16; sc.cycles.transparent_max_bounces = 24
sc.render.resolution_x = W; sc.render.resolution_y = H
try:
    if TERMAL: raise Exception
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
if ANIM:
    sc.frame_start, sc.frame_end = 1, ANIM; sc.render.filepath = CIKTI + "_"; bpy.ops.render.render(animation=True)
else:
    sc.render.filepath = CIKTI; bpy.ops.render.render(write_still=True)
print("tamam", CIKTI)
