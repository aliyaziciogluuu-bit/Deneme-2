"""em7 su borusu donunca neden patlar (Blender, Cycles). Yardımcılar kombi_sahne.py'den kopyalandı.
Kullanım: <bpyenv>/bin/python boru_sahne.py <sahne> <cikti> <genislik> <yukseklik> <ornek> [--anim KARE]
Sahneler:
  s1  ilk kare: duvar dibinde boru; solda buz tıkacı, sağda çatlaktan fışkıran su (sonuç)
  s2  su donar: saydam boruda buz soldan büyür (anim)
  s3  sıkışan su: buz tıkacı ile kapalı musluk arasında su, basınç okları büyür (anim)
  s4  çatlak: su bölümünde boru yarılır, su fışkırır (anim)
  s5  nerede donar: dış duvar kesiti, dışta kar, borunun dış tarafı buz
  s6  buz erir, çatlaktan su akar, yere damlar (anim)
Ölçek gerçek değil; borular okunurluk için büyük. Marka, yazı, rakam yok.
"""

import bpy, bmesh, math, sys, random, os
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
SAHNE, CIKTI, W, H, ORNEK = a[0], a[1], int(a[2]), int(a[3]), int(a[4])
ANIM = int(a[a.index("--anim") + 1]) if "--anim" in a else 0
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100  # etiket yerleşimi kadraj oranını bilsin
random.seed(17)

# kombi: duvar y=0 (oda -y), kombi merkezi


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
YATAY = W > H
YATAY_KAM = {}
DIKEY_KAM = {}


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


ENGEL = {}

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



def isiklar_detay():
    isik((0.8, -0.9, 0.7), (0, 0, 0), 45, 1.2, (1.0, 0.9, 0.8)); isik((-0.8, -0.5, 0.2), (0, 0, 0), 18, 1.2, (0.5, 0.65, 1.0))


def anahtar(o, alan, kareler):
    for f, v in kareler:
        setattr(o, alan, v); o.keyframe_insert(alan, frame=max(1, f))


def yorunge(k, hd, derece=14, yakinlas=0.12):
    """kural 16a: hareketli kamera — hedef etrafında yay + hafif yaklaşma"""
    if not ANIM: return
    c = Vector(hd.location); p0 = Vector(k.location) - c
    for f in range(1, ANIM + 1, max(1, ANIM // 8)):
        t = (f - 1) / max(ANIM - 1, 1); a = math.radians(-derece / 2 + derece * t)
        v = Vector((p0.x * math.cos(a) - p0.y * math.sin(a), p0.x * math.sin(a) + p0.y * math.cos(a), p0.z)) * (1 - yakinlas * t)
        k.location = c + v; k.keyframe_insert("location", frame=f)
    k.location = c + Vector((p0.x * math.cos(math.radians(derece / 2)) - p0.y * math.sin(math.radians(derece / 2)), p0.x * math.sin(math.radians(derece / 2)) + p0.y * math.cos(math.radians(derece / 2)), p0.z)) * (1 - yakinlas); k.keyframe_insert("location", frame=ANIM)



# ---------------- em7 boru sahneleri
# Dikey boru duvar önünde: x=0, y=BY; z ZA..ZU. Üstte duvara girer (dışarı, soğuk). Altta kapalı musluk.
BY, BR, BT = -0.14, 0.085, 0.01      # boru merkez y, dış yarıçap, et kalınlığı
ZA, ZU = 0.32, 1.42                   # su bölümü alt (musluk üstü), boru üst (dirsek)
ZB = 0.98                             # buz tıkacının alt ucu (tam donmuş hâl)
ZC = 0.62                             # çatlak yüksekliği (su bölümünde)
bakir = malzeme("bakir", (0.85, 0.42, 0.22), metal=0.85, puruz=0.3)
bakir_ic = malzeme("bakir_ic", (0.55, 0.25, 0.12), metal=0.6, puruz=0.45)
pirinc = malzeme("pirinc", (0.85, 0.65, 0.3), metal=0.7, puruz=0.3)
buz_m = malzeme("buz", (0.78, 0.92, 1.0), puruz=0.1, isik=0.2, isik_renk=(0.7, 0.9, 1.0), kaplama=0.8)
kiragi_m = malzeme("kiragi", (0.85, 0.92, 1.0), puruz=0.95, alfa=0.55)
su_m = isik_m("su", (0.03, 0.28, 1.0), 1.4)
damla_m = malzeme("damla", (0.45, 0.75, 1.0), puruz=0.05, isik=0.8, isik_renk=(0.3, 0.65, 1.0))
basinc_m = isik_m("basinc", (1.0, 0.18, 0.0), 4.0)
duvar_m = malzeme("duvar", (0.06, 0.075, 0.12), puruz=0.85)
beton = malzeme("beton", (0.16, 0.17, 0.2), puruz=0.9)
kar_m = isik_m("kar", (0.85, 0.92, 1.0), 1.3)
kirmizi_m = malzeme("kol", (0.7, 0.08, 0.06), puruz=0.35, kaplama=0.5)
kesik = []    # sol-ön çeyreği kesilecek nesneler (kesit)
CATLAK = [0.0, 0.0, 0.0]


def kesit_kutu():
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-1.0, BY - 1.0, 1.0)); k = bpy.context.object; k.scale = (2.0, 2.0, 4)
    k.hide_render = True; k.hide_viewport = True; k.name = "kesit_kutu"
    for o in kesik:
        m = o.modifiers.new("kes", "BOOLEAN"); m.operation = "DIFFERENCE"; m.object = k; m.solver = "EXACT"


def boru_kur(catlak=False):
    """bakır boru (içi boş), üstte dirsekle duvara girer; altta musluk (kapalı)."""
    silindir("boru_dis", (0, BY, (ZA - 0.06 + ZU) / 2), BR, ZU - ZA + 0.06, bakir, "z", 48)
    bpy.ops.object.modifier_add(type="SOLIDIFY")
    o = bpy.context.object; o.modifiers["Solidify"].thickness = BT; o.modifiers["Solidify"].offset = -1
    o.name = "boru"; kesik.append(o)
    # üst dirsek: duvara giren yatay parça
    silindir("dirsek", (0, BY / 2 + 0.02, ZU), BR, abs(BY) + 0.1, bakir, "y", 48); kesik.append(bpy.context.object)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=BR, location=(0, BY, ZU)); s_ = bpy.context.object; s_.data.materials.append(bakir); bpy.ops.object.shade_smooth(); kesik.append(s_)
    # duvar delik rozeti
    silindir("rozet", (0, -0.004, ZU), BR * 1.6, 0.008, malzeme("rozet", (0.8, 0.8, 0.82), metal=0.6, puruz=0.3), "y", 48)
    # kelepçeler
    for z_ in (0.5, 1.2):
        silindir(f"kelepce{z_}", (0, BY, z_), BR + 0.008, 0.025, malzeme("kel", (0.7, 0.72, 0.75), metal=0.9, puruz=0.3), "z", 48)
        kutu(f"kel_ayak{z_}", (0, BY / 2 - 0.01, z_), (0.02, abs(BY) - 0.03, 0.02), malzeme("kel2", (0.6, 0.62, 0.65), metal=0.9, puruz=0.3))
    # musluk (kapalı): pirinç gövde + kırmızı kol (boruya dik = kapalı)
    silindir("musluk", (0, BY, ZA - 0.05), BR * 1.35, 0.13, pirinc, "z", 6)
    silindir("musluk_alt", (0, BY, ZA - 0.2), BR, 0.2, bakir, "z", 48)
    silindir("musluk_mil", (0, BY - 0.09, ZA - 0.05), 0.012, 0.08, pirinc, "y")
    kutu("musluk_kol", (0, BY - 0.135, ZA - 0.05), (0.2, 0.025, 0.035), kirmizi_m, 0.006)
    if catlak:
        # çatlak: kameraya bakan dış yüzde (sağ-ön) koyu zikzak yarık
        aci = math.radians(-70); nx, ny = math.cos(aci), math.sin(aci)
        cm = isik_m("catlak_m", (0.25, 0.7, 1.0), 2.5)
        zz = [(ZC - 0.1 + 0.02 * i, random.uniform(-0.007, 0.007)) for i in range(11)]
        for i in range(len(zz) - 1):
            (z0, d0), (z1, d1) = zz[i], zz[i + 1]
            t0 = (nx * BR * 1.002 - ny * d0, BY + ny * BR * 1.002 + nx * d0, z0); t1 = (nx * BR * 1.002 - ny * d1, BY + ny * BR * 1.002 + nx * d1, z1)
            boru(f"catlak{i}", [t0, t1], 0.0022, cm)
        CATLAK[:] = [nx * BR * 1.03, BY + ny * BR * 1.03, ZC]
    return o


def ortam(kar=True):
    dunya_rengi((0.012, 0.018, 0.04))
    kutu("duvar", (0, 0.1, 1.2), (4, 0.2, 3), duvar_m)
    kutu("zemin", (0, -1.5, -0.05), (4, 3, 0.1), beton)
    # soğuk ışık + hafif sıcak dolgu
    isik((-0.9, -1.2, 1.9), (0, BY, 0.9), 120, 1.6, (0.55, 0.75, 1.0))
    isik((1.0, -1.0, 0.4), (0, BY, 0.7), 35, 1.2, (1.0, 0.75, 0.5))
    isik((0.2, -0.6, 2.4), (0, BY, 1.2), 40, 0.8, (0.8, 0.9, 1.0))


def buz_kur(z0, z1, ad="buz"):
    """buz tıkacı: boru içini dolduran düzensiz yüzeyli silindir"""
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=BR - BT - 0.001, depth=z1 - z0, location=(0, BY, (z0 + z1) / 2))
    o = bpy.context.object; o.name = ad; o.data.materials.append(buz_m)
    d = o.modifiers.new("dl", "DISPLACE"); t = bpy.data.textures.new("buz_t", "VORONOI"); t.noise_scale = 0.03; d.texture = t; d.strength = 0.0025
    kesik.append(o); return o


def kiragi(z0, z1):
    """buzlu bölümde borunun dış yüzünde kırağı (pürüzlü beyaz kabuk)"""
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=BR + 0.004, depth=z1 - z0, location=(0, BY, (z0 + z1) / 2)); o = bpy.context.object
    o.data.materials.append(kiragi_m); o.modifiers.new("so", "SOLIDIFY").thickness = 0.004
    d = o.modifiers.new("dl", "DISPLACE"); t = bpy.data.textures.new("kir_t", "CLOUDS"); t.noise_scale = 0.01; d.texture = t; d.strength = 0.004
    kesik.append(o); return o


def su_kur(z0, z1):
    silindir("su", (0, BY, (z0 + z1) / 2), BR - BT - 0.001, z1 - z0, su_m, "z", 40); kesik.append(bpy.context.object)
    return bpy.context.object


def kristaller(z0, z1, n=40):
    """buzun kesit yüzünde parlak kristal izleri"""
    out = []
    for i in range(n):
        z_ = random.uniform(z0 + 0.01, z1 - 0.01); y_ = random.uniform(BY - BR + 0.015, BY - 0.004)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(0.004, 0.008), location=(-0.001, y_, z_))
        o = bpy.context.object; o.data.materials.append(isik_m(f"kr{i}", (0.9, 0.97, 1.0), 2.0)); out.append(o)
    return out


def fiskirma(ad, kok, yon, adet, uzun, anim0=1):
    """çatlaktan fışkıran su damlaları: parabol boyunca"""
    ds = []
    for i in range(adet):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.004, 0.009), segments=12, ring_count=8)
        o = bpy.context.object; o.name = f"{ad}{i}"; o.data.materials.append(damla_m); bpy.ops.object.shade_smooth(); ds.append(o)
        def yer(t):
            return Vector(kok) + Vector(yon) * (uzun * t) + Vector((random.uniform(-0.01, 0.01), 0, -0.9 * (uzun * t) ** 2))
        t0 = i / adet
        if ANIM:
            for f in range(anim0, ANIM + 1, 2):
                t = ((f - anim0) * 0.035 + t0) % 1.0; o.location = yer(t); o.keyframe_insert("location", frame=f)
                o.scale = (1, 1, 1) if f >= anim0 else (0, 0, 0)
            if anim0 > 1:
                o.scale = (0, 0, 0); o.keyframe_insert("scale", frame=1); o.keyframe_insert("scale", frame=anim0 - 1)
                o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=anim0)
        else:
            o.location = yer(t0)
    return ds


def basinc_oklari(z0, z1, n=4, olcek=1.0):
    """basınç okları kesit yüzünde (y=BY düzlemi, x<0 açık çeyrek): sola duvara, uçlarda yukarı/aşağı"""
    oklar = []; yy = BY - 0.003; xr = BR - BT - 0.004
    for i in range(n):
        z_ = z0 + (z1 - z0) * (i + 0.5) / n
        oklar += ok(f"okb{i}", (-0.004, yy, z_), (-xr * olcek, yy, z_), 0.004, basinc_m)
    oklar += ok("okb_ust", (-xr / 2, yy, z1 - 0.06), (-xr / 2, yy, z1 + 0.0), 0.004, basinc_m)
    oklar += ok("okb_alt", (-xr / 2, yy, z0 + 0.06), (-xr / 2, yy, z0 - 0.0), 0.004, basinc_m)
    return oklar


SERBEST = {}
SERBEST_SABIT = {"s3": {"Buz tıkacı": (0.3, 0.88), "Sıkışan su": (0.72, 0.52), "Kapalı musluk": (0.32, 0.24)}}
if SAHNE in ("s1", "s1y"):   # ilk kare: buz tıkacı üstte, çatlaktan su fışkırır
    ortam(); boru_kur(catlak=True)
    buz_kur(ZB, ZU - 0.01); kristaller(ZB, ZU); kiragi(ZB + 0.03, ZU - 0.05)
    su_kur(ZA, ZB)
    fiskirma("fis", tuple(CATLAK), (0.15, -0.9, 0.35), 30, 0.42)
    kesit_kutu()
    SERBEST["s1"] = [("Buz", (0, BY, ZB + 0.2), (0.15, 0, 0.05)), ("Çatlak", tuple(CATLAK), (0.15, -0.1, -0.05))]
    k, hd = kamera((-0.3, -0.78, 0.86), (0.0, BY, 0.84), 30, 6.0); yorunge(k, hd, 10, 0.08)
elif SAHNE == "s2":   # su donar, buz genleşerek büyür
    ortam(); boru_kur()
    from mathutils import Matrix
    b = buz_kur(ZB, ZU - 0.01); su_kur(ZA, ZB); s_ = su_kur(ZB, ZU + 0.02)
    h_ = ZU + 0.02 - ZB
    b.data.transform(Matrix.Translation((0, 0, -h_ / 2))); b.location.z += h_ / 2      # kök üstte
    s_.data.transform(Matrix.Translation((0, 0, h_ / 2))); s_.location.z -= h_ / 2     # kök altta
    if ANIM:
        anahtar(b, "scale", [(1, Vector((1, 1, 0.04))), (int(ANIM * 0.85), Vector((1, 1, 1)))])
        anahtar(s_, "scale", [(1, Vector((1, 1, 0.96))), (int(ANIM * 0.85), Vector((1, 1, 0.001)))])
    else:
        b.scale.z = 0.6; s_.scale.z = 0.4
    kesit_kutu()
    SERBEST["s2"] = [("Donan su", (0, BY, ZB + 0.15), (0.18, 0, 0.05)), ("Su", (0, BY, 0.55), (0.18, 0, 0))]
    k, hd = kamera((-0.32, -0.95, 1.2), (0.0, BY, 1.05), 34, 6.0); yorunge(k, hd, 10, 0.1)
elif SAHNE == "s3":   # buz tıkacı ile kapalı musluk arasında sıkışan su, basınç artar
    ortam(); boru_kur()
    buz_kur(ZB, ZU - 0.01); kristaller(ZB, ZU, 25); su_kur(ZA, ZB); kiragi(ZB + 0.03, ZU - 0.05)
    oklar = basinc_oklari(ZA + 0.05, ZB - 0.05, 5)
    if ANIM:
        for o in oklar: anahtar(o, "scale", [(1, Vector((0.3, 0.3, 0.3))), (ANIM, Vector((1.25, 1.25, 1.25)))])
    kesit_kutu()
    SERBEST["s3"] = [("Buz tıkacı", (0, BY, ZB + 0.15), (0.18, 0, 0.05)), ("Sıkışan su", (0, BY, 0.68), (0.2, 0, 0)), ("Kapalı musluk", (0, BY - 0.13, ZA - 0.05), (0.2, 0, -0.05))]
    k, hd = kamera((-0.42, -0.95, 0.85), (-0.02, BY, 0.68), 36, 6.0); yorunge(k, hd, 8, 0.08)
elif SAHNE == "s4":   # su bölümünde çatlak açılır, su fışkırır
    ortam(); boru_kur(catlak=True)
    buz_kur(ZB, ZU - 0.01); su_kur(ZA, ZB); kiragi(ZB + 0.03, ZU - 0.05)
    fiskirma("fis", tuple(CATLAK), (0.15, -0.9, 0.35), 30, 0.42, anim0=max(1, int(ANIM * 0.3)) if ANIM else 1)
    kesit_kutu()
    SERBEST["s4"] = [("Çatlak", tuple(CATLAK), (0.15, -0.1, -0.05))]
    k, hd = kamera((-0.3, -0.75, 0.72), (0.03, BY, 0.64), 36, 5.0); yorunge(k, hd, 10, 0.12)
elif SAHNE == "s5":   # dışarıdaki musluk: duvardan çıkan boru, buz sarkıtları, kar; duvar içinde x-ray buz
    dunya_rengi((0.01, 0.02, 0.05))
    kutu("dis_duvar", (0, 0.1, 1.2), (4, 0.2, 3), malzeme("dis_siva", (0.16, 0.19, 0.26), puruz=0.9))
    kutu("kar_zemin", (0, -1.5, -0.03), (4, 3, 0.06), kar_m)
    for i in range(9):   # kar yığını
        bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.12, 0.22), location=(random.uniform(-0.5, 0.5), random.uniform(-0.25, 0.0), -0.06)); bpy.context.object.scale.z = 0.45
        bpy.context.object.data.materials.append(kar_m); bpy.ops.object.shade_smooth()
    MZ = 0.62; DY = -0.09; DR = 0.032; ZT = 1.15
    silindir("dis_cikis", (0, DY / 2, ZT), DR, abs(DY) + 0.02, bakir, "y", 40)          # duvardan çıkan yatay parça
    bpy.ops.mesh.primitive_uv_sphere_add(radius=DR, location=(0, DY, ZT)); bpy.context.object.data.materials.append(bakir); bpy.ops.object.shade_smooth()
    silindir("dis_boru", (0, DY, (MZ + ZT) / 2), DR, ZT - MZ, bakir, "z", 40)          # duvar boyunca inen boru
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=DR + 0.006, depth=ZT - MZ - 0.06, location=(0, DY, (MZ + ZT) / 2))   # boru üstünde buz kabuğu
    o = bpy.context.object; o.data.materials.append(malzeme("dis_buz", (0.8, 0.92, 1.0), puruz=0.5, isik=0.15, isik_renk=(0.7, 0.9, 1.0), alfa=0.45))
    d = o.modifiers.new("dl", "DISPLACE"); t = bpy.data.textures.new("disbuz_t", "CLOUDS"); t.noise_scale = 0.012; d.texture = t; d.strength = 0.006
    for z_ in (0.8, 1.05):
        silindir(f"dkel{z_}", (0, DY, z_), DR + 0.012, 0.02, malzeme("dkel", (0.7, 0.72, 0.75), metal=0.9, puruz=0.3), "z", 40)
    silindir("dis_musluk", (0, DY, MZ - 0.03), 0.05, 0.08, pirinc, "z", 6)
    silindir("dis_agiz", (0, DY - 0.06, MZ - 0.05), 0.02, 0.1, pirinc, "y", 32)
    silindir("dis_mil", (0, DY - 0.05, MZ + 0.02), 0.01, 0.05, pirinc, "y"); kutu("dis_kol", (0, DY - 0.08, MZ + 0.02), (0.12, 0.02, 0.02), kirmizi_m, 0.004)
    for i, (x_, L_) in enumerate(((-0.008, 0.16), (0.01, 0.11), (0.0, 0.22))):   # buz sarkıtları musluk ağzından
        bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.012, radius2=0.0, depth=L_, location=(x_, DY - 0.105 + 0.004 * i, MZ - 0.07 - L_ / 2), rotation=(math.radians(180), 0, 0))
        bpy.context.object.data.materials.append(buz_m); bpy.ops.object.shade_smooth()
    for i in range(260):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.0035, location=(random.uniform(-1.2, 1.2), random.uniform(-2.0, -0.1), random.uniform(0.0, 2.2)))
        bpy.context.object.data.materials.append(kar_m)
    isik((-0.8, -1.4, 1.8), (0, 0, MZ), 70, 1.6, (0.55, 0.75, 1.0)); isik((0.9, -1.0, 0.5), (0, 0, MZ), 15, 1.0, (1.0, 0.8, 0.6))
    SERBEST["s5"] = [("Dış boru", (0.03, DY - 0.03, 0.95), (0.2, 0, 0.05)), ("Buz sarkıtı", (0.0, DY - 0.105, MZ - 0.2), (-0.2, 0, -0.05))]
    k, hd = kamera((0.42, -1.25, 0.95), (0.0, DY, 0.82), 30, 6.0); yorunge(k, hd, 10, 0.08)
elif SAHNE == "s6":   # buz erir, çatlaktan su akar ve yere damlar
    ortam(); boru_kur(catlak=True)
    from mathutils import Matrix
    b = buz_kur(ZB, ZU - 0.01); kristaller(ZB + 0.25, ZU, 15); su_kur(ZA, ZB); s_ = su_kur(ZB, ZU + 0.02)
    h_ = ZU + 0.02 - ZB
    b.data.transform(Matrix.Translation((0, 0, -h_ / 2))); b.location.z += h_ / 2      # kök üstte: buz yukarı çekilir
    s_.data.transform(Matrix.Translation((0, 0, h_ / 2))); s_.location.z -= h_ / 2     # erimiş su alttan yükselir
    if ANIM:
        anahtar(b, "scale", [(1, Vector((1, 1, 0.85))), (ANIM, Vector((1, 1, 0.4)))])
        anahtar(s_, "scale", [(1, Vector((1, 1, 0.15))), (ANIM, Vector((1, 1, 0.6)))])
    else:
        b.scale.z = 0.55; s_.scale.z = 0.45
    damla_m = malzeme("damla6", (0.12, 0.42, 1.0), puruz=0.03, isik=0.3, isik_renk=(0.1, 0.4, 1.0))
    fiskirma("akan", tuple(CATLAK), (0.05, -0.35, -0.25), 22, 0.5)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.28, depth=0.004, location=(0.12, -0.3, 0.002)); bk = bpy.context.object
    bk.data.materials.append(malzeme("birikinti", (0.1, 0.35, 0.8), puruz=0.02, isik=0.12, isik_renk=(0.2, 0.5, 1.0), alfa=0.75))
    dd = bk.modifiers.new("dl", "DISPLACE"); tt = bpy.data.textures.new("bk_t", "CLOUDS"); tt.noise_scale = 0.15; dd.texture = tt; dd.strength = 0.02; dd.direction = "X"
    bk.scale.y = 0.75
    if ANIM: anahtar(bk, "scale", [(1, Vector((0.2, 0.15, 1))), (ANIM, Vector((1, 0.75, 1)))])
    kesit_kutu()
    SERBEST["s6"] = [("Eriyen buz", (0, BY, ZU - 0.12), (0.15, 0, 0.05)), ("Sızan su", (0.12, -0.3, 0.01), (0.2, 0, 0.05))]
    k, hd = kamera((-0.5, -1.55, 1.1), (0.04, BY - 0.05, 0.72), 30, 6.0); yorunge(k, hd, 8, 0.08)

for (y_, h_, yon_) in SERBEST.get(SAHNE, []): etiket_serbest(y_, h_, yon_, None if YATAY else SERBEST_SABIT.get(SAHNE, {}).get(y_))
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