"""Harita kartı (13.12.2026, FAUNABLINK birebir: haritada kırmızı nokta + yer etiketi).
Kamera geniş görünümden yere yakınlaşır, nokta atarak belirir, yanında altın yer adı + beyaz alt satır.
Veri: harita_veri/ne50.geojson (Natural Earth 1:50m ülkeler, kamu malı) ve
harita_veri/states-10m.json (us-atlas, ABD eyaletleri, Natural Earth/Census kaynaklı, ISC lisansı).
ÜCRETSİZ (PIL + ffmpeg). Çıktı: <video>/klipler/<ad>.mp4 (1920x1080, 30 fps, sessiz).

Kullanım (hayvan-kanali/ içinde):
  python3 harita_kart.py <video> [ad ...]
     <video>/haritalar.json > "haritalar": [{
        "ad": "harita_glacier", "nokta": [enlem, boylam], "yer": "GLACIER MİLLİ PARKI", "alt": "MONTANA · ABD",
        "vurgu_ulke": ["United States of America"], "vurgu_eyalet": ["Montana"],
        "bas": [bat, güney, doğu, kuzey], "son": [bat, güney, doğu, kuzey],
        "etiketler": [[enlem, boylam, "KANADA"], ...], "sure": 4.5 }]
"""
import json
import math
import pathlib
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

KOK = pathlib.Path(__file__).parent
VERI = KOK / "harita_veri"
W, H, S = 1920, 1080, 2
ALTIN, BEYAZ, SOLUK = (242, 190, 70), (244, 240, 232), (150, 162, 186)
KIRMIZI = (226, 46, 46)
DENIZ = (7, 13, 24)
KARA = (62, 76, 96)
KARA_VURGU = (92, 108, 130)
SINIR = (98, 112, 138)
ANTON = str(KOK / "fontlar" / "Anton-TR.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"


def fa(px):
    return ImageFont.truetype(ANTON, int(px * S))


def fi(px):
    return ImageFont.truetype(INTER, int(px * S))


def ulkeler():
    d = json.load(open(VERI / "ne50.geojson"))
    out = []
    for f in d["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        out.append((f["properties"]["ADMIN"], [p[0] for p in polys]))
    return out


def eyaletler():
    """Minimal TopoJSON çözücü (us-atlas states-10m)."""
    t = json.load(open(VERI / "states-10m.json"))
    sc, tr = t["transform"]["scale"], t["transform"]["translate"]
    arcs = []
    for a in t["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in a:
            x += dx; y += dy
            pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)

    def halka(idx):
        pts = []
        for i in idx:
            seg = arcs[i] if i >= 0 else arcs[~i][::-1]
            pts.extend(seg if not pts else seg[1:])
        return pts

    out = []
    for g in t["objects"]["states"]["geometries"]:
        if g["type"] == "Polygon":
            polys = [g["arcs"]]
        elif g["type"] == "MultiPolygon":
            polys = g["arcs"]
        else:
            continue
        out.append((g["properties"]["name"], [halka(p[0]) for p in polys]))
    return out


_SUV = {}


def su_verisi():
    """Natural Earth 1:10m göller ve nehirler (kamu malı), Doğu Afrika kesiti (25.12.2026, Gustave)."""
    if not _SUV:
        def oku(f):
            out = []
            for ft in json.load(open(VERI / f))["features"]:
                g = ft["geometry"]; ad = ft["properties"].get("name") or ""
                if g["type"] == "Polygon":
                    out.append((ad, [g["coordinates"][0]]))
                elif g["type"] == "MultiPolygon":
                    out.append((ad, [p[0] for p in g["coordinates"]]))
                elif g["type"] == "LineString":
                    out.append((ad, [g["coordinates"]]))
                elif g["type"] == "MultiLineString":
                    out.append((ad, g["coordinates"]))
            return out
        _SUV["gol"] = oku("ne10_goller_dogu_afrika.geojson")
        _SUV["nehir"] = oku("ne10_nehirler_dogu_afrika.geojson")
    return _SUV["gol"], _SUV["nehir"]


GOL, GOL_VURGU = (18, 40, 66), (34, 86, 128)


def kare(cfg, ul, ey, kutu, t):
    """kutu = (bat, güney, doğu, kuzey); t = saniye."""
    b, gu, do, ku = kutu
    lat0 = math.radians((gu + ku) / 2)
    kx = math.cos(lat0)
    # en-boy oranını 16:9'a uydur
    gx, gy = (do - b) * kx, (ku - gu)
    if gx / gy < W / H:
        ek = (gy * W / H / kx - (do - b)) / 2; b -= ek; do += ek
    else:
        ek = ((do - b) * kx * H / W - gy) / 2; gu -= ek; ku += ek

    def P(lon, lat):
        return ((lon - b) / (do - b) * W * S, (ku - lat) / (ku - gu) * H * S)

    im = Image.new("RGB", (W * S, H * S), DENIZ)
    d = ImageDraw.Draw(im)
    vu, ve = set(cfg.get("vurgu_ulke", [])), set(cfg.get("vurgu_eyalet", []))
    ic = lambda ring: any(b - 40 < x < do + 40 and gu - 40 < y < ku + 40 for x, y in ring[:: max(1, len(ring) // 40)])
    for ad, halkalar in ul:
        for r in halkalar:
            if len(r) > 2 and ic(r):
                d.polygon([P(*p) for p in r], fill=KARA_VURGU if ad in vu else KARA)
    for ad, halkalar in ul:
        for r in halkalar:
            if len(r) > 2 and ic(r):
                d.line([P(*p) for p in r] + [P(*r[0])], fill=SINIR, width=2 * S)
    gizle = t < cfg.get("zoom_sure", 1.6) * 0.75 and cfg.get("etiket_sonra")  # geniş görünümde etiket kalabalığı olmasın
    if cfg.get("su"):  # göller + nehirler; "vurgu_su" adları parlak mavi
        gol, nehir = su_verisi()
        vs = set(cfg.get("vurgu_su", []))
        olcek = max(1.0, min(4.0, 12.0 / max(0.5, do - b)))
        for ad, cizgiler in nehir:
            for c in cizgiler:
                if len(c) > 1 and ic(c):
                    vurgu = ad in vs
                    d.line([P(*p) for p in c], fill=(110, 170, 220) if vurgu else (40, 74, 108),
                           width=int((3 if vurgu else 1.5) * olcek * S), joint="curve")
        for ad, halkalar in gol:
            for r in halkalar:
                if len(r) > 2 and ic(r):
                    d.polygon([P(*p) for p in r], fill=GOL_VURGU if ad in vs else GOL)
                    if ad in vs:
                        d.line([P(*p) for p in r] + [P(*r[0])], fill=(110, 170, 220), width=2 * S)
        for la, lo, yazi in ([] if gizle else cfg.get("su_etiketleri", [])):
            x, y = P(lo, la)
            d.text((x, y), yazi, font=fa(30), fill=(130, 180, 225), anchor="mm")
    if ve:
        for ad, halkalar in ey:
            for r in halkalar:
                if len(r) > 2 and ic(r):
                    d.line([P(*p) for p in r] + [P(*r[0])], fill=(128, 142, 168), width=2 * S)
        for ad, halkalar in ey:
            if ad in ve:
                for r in halkalar:
                    if len(r) > 2:
                        d.polygon([P(*p) for p in r], fill=(96, 82, 52))
                        d.line([P(*p) for p in r] + [P(*r[0])], fill=ALTIN, width=3 * S)
    for ad, halkalar in ul:  # vurgulu ülke altın çizgi
        if ad in vu and not ve:
            for r in halkalar:
                if len(r) > 2 and ic(r):
                    d.line([P(*p) for p in r] + [P(*r[0])], fill=ALTIN, width=3 * S)
    for la, lo, yazi in ([] if gizle else cfg.get("etiketler", [])):
        x, y = P(lo, la)
        d.text((x, y), yazi, font=fa(34), fill=SOLUK, anchor="mm")
    # vinyet
    v = Image.new("L", (W // 4, H // 4), 0)
    vp = v.load()
    for yy in range(v.height):
        for xx in range(v.width):
            r = math.hypot((xx / v.width - 0.5) * 1.5, (yy / v.height - 0.5) * 1.6)
            vp[xx, yy] = int(max(0, min(1, (r - 0.45) / 0.5)) * 170)
    v = v.resize(im.size, Image.BICUBIC)
    im = Image.composite(Image.new("RGB", im.size, (2, 5, 10)), im, v)
    d = ImageDraw.Draw(im)
    # güzergâh (28.12.2026, 20-kurt): "iz": [[enlem, boylam], ...] yumuşatılmış çizgi adım adım çizilir
    if cfg.get("iz"):
        iz_ciz(d, P, cfg, t)
    # nokta
    tp = cfg.get("nokta_an", 1.1)
    if t >= tp:
        x, y = P(cfg["nokta"][1], cfg["nokta"][0])
        u = t - tp
        for k in range(2):  # yayılan halka (nabız)
            f = ((u + k * 0.6) % 1.2) / 1.2
            r = (16 + 70 * f) * S
            a = int(255 * (1 - f))
            hal = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(hal).ellipse([x - r, y - r, x + r, y + r], outline=KIRMIZI + (a,), width=4 * S)
            im.paste(hal, (0, 0), hal)
        olc = min(1.0, u / 0.25)
        r = 16 * S * (0.4 + 0.6 * olc)
        d.ellipse([x - r - 4 * S, y - r - 4 * S, x + r + 4 * S, y + r + 4 * S], fill=BEYAZ)
        d.ellipse([x - r, y - r, x + r, y + r], fill=KIRMIZI)
        # etiket
        ea = min(1.0, max(0.0, (t - tp - 0.2) / 0.35))
        if ea > 0:
            kat = Image.new("RGBA", im.size, (0, 0, 0, 0))
            kd = ImageDraw.Draw(kat)
            sag = x < W * S * 0.62
            ex = x + 46 * S if sag else x - 46 * S
            an = "l" if sag else "r"
            o = cfg.get("yazi_olcek", 1.0)  # 29.12.2026 (20-kurt açılış): telefonda okunacak büyük isim kartı
            f1, f2 = fa(66 * o), fa(40 * o)
            w1 = kd.textlength(cfg["yer"], font=f1)
            w2 = kd.textlength(cfg.get("alt", ""), font=f2)
            ww = max(w1, w2) + 52 * S
            x0 = ex - 26 * S if sag else ex - ww + 26 * S
            kd.rounded_rectangle([x0, y - 74 * S * o, x0 + ww, y + 66 * S * o], radius=10 * S, fill=(6, 10, 18, int(200 * ea)))
            kd.line([(x0, y - 74 * S * o), (x0, y + 66 * S * o)] if sag else [(x0 + ww, y - 74 * S * o), (x0 + ww, y + 66 * S * o)],
                    fill=ALTIN + (int(255 * ea),), width=5 * S)
            kd.text((ex, y - 8 * S), cfg["yer"], font=f1, fill=ALTIN + (int(255 * ea),), anchor=an + "s")
            if cfg.get("alt"):
                kd.text((ex, y + 10 * S), cfg["alt"], font=f2, fill=BEYAZ + (int(255 * ea),), anchor=an + "t")
            im.paste(kat, (0, 0), kat)
        # ek noktalar (15.12.2026, 18-ak-leylek): iki yol / iki boğaz gibi birden çok yer. [enlem, boylam, "ADI", "alt"] + isteğe "sol"/"sag"
        for ek in cfg.get("ek_noktalar", []):
            ex_, ey_ = P(ek[1], ek[0])
            ea2 = min(1.0, max(0.0, (t - tp - 0.5) / 0.35))
            if ea2 <= 0:
                continue
            kat = Image.new("RGBA", im.size, (0, 0, 0, 0))
            kd = ImageDraw.Draw(kat)
            yon = ek[4] if len(ek) > 4 else ("sag" if ex_ < W * S * 0.62 else "sol")
            kd.ellipse([ex_ - 20 * S, ey_ - 20 * S, ex_ + 20 * S, ey_ + 20 * S], fill=BEYAZ + (int(255 * ea2),))
            kd.ellipse([ex_ - 15 * S, ey_ - 15 * S, ex_ + 15 * S, ey_ + 15 * S], fill=KIRMIZI + (int(255 * ea2),))
            f1, f2 = fa(52), fa(34)
            w1 = kd.textlength(ek[2], font=f1)
            w2 = kd.textlength(ek[3] if len(ek) > 3 else "", font=f2)
            ww = max(w1, w2) + 44 * S
            sg = yon == "sag"
            exx = ex_ + 40 * S if sg else ex_ - 40 * S
            x0 = exx - 22 * S if sg else exx - ww + 22 * S
            kd.rounded_rectangle([x0, ey_ - 58 * S, x0 + ww, ey_ + 54 * S], radius=10 * S, fill=(6, 10, 18, int(200 * ea2)))
            kd.line([(x0, ey_ - 58 * S), (x0, ey_ + 54 * S)] if sg else [(x0 + ww, ey_ - 58 * S), (x0 + ww, ey_ + 54 * S)], fill=ALTIN + (int(255 * ea2),), width=5 * S)
            kd.text((exx, ey_ - 6 * S), ek[2], font=f1, fill=ALTIN + (int(255 * ea2),), anchor=("l" if sg else "r") + "s")
            if len(ek) > 3 and ek[3]:
                kd.text((exx, ey_ + 8 * S), ek[3], font=f2, fill=BEYAZ + (int(255 * ea2),), anchor=("l" if sg else "r") + "t")
            im.paste(kat, (0, 0), kat)
    if cfg.get("iz"):
        iz_yazilari(im, cfg, t)
    return im.resize((W, H), Image.LANCZOS)


def iz_oran(cfg, t):
    u = min(1.0, max(0.0, (t - cfg.get("iz_bas", 1.6)) / cfg.get("iz_sure", 2.6)))
    return u * u * (3 - 2 * u)


def iz_ciz(d, P, cfg, t):
    """Catmull-Rom ile yumuşatılmış güzergâh; ucunda parlak nokta. Temsilîdir (gerçek GPS verisi değil)."""
    oran = iz_oran(cfg, t)
    if oran <= 0:
        return
    k = [cfg["iz"][0]] + cfg["iz"] + [cfg["iz"][-1]]
    yol = []
    for i in range(1, len(k) - 2):
        p0, p1, p2, p3 = k[i - 1], k[i], k[i + 1], k[i + 2]
        for j in range(30):
            u = j / 30
            la, lo = (0.5 * (2 * p1[a] + (-p0[a] + p2[a]) * u + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * u * u
                             + (-p0[a] + 3 * p1[a] - 3 * p2[a] + p3[a]) * u ** 3) for a in (0, 1))
            yol.append(P(lo, la))
    yol.append(P(cfg["iz"][-1][1], cfg["iz"][-1][0]))
    yol = yol[: max(2, int(len(yol) * oran))]
    d.line(yol, fill=(20, 8, 8), width=13 * S, joint="curve")
    d.line(yol, fill=ALTIN, width=7 * S, joint="curve")
    x, y = yol[-1]
    d.ellipse([x - 13 * S, y - 13 * S, x + 13 * S, y + 13 * S], fill=BEYAZ)


def iz_yazilari(im, cfg, t):
    """Güzergâh ekranda olduğu sürece 'TEMSİLÎ GÜZERGÂH'; "sayac": [bas, son] verilirse km sayacı."""
    d = ImageDraw.Draw(im, "RGBA")
    yazi = "TEMSİLÎ GÜZERGÂH"
    f = fa(36)
    w = d.textlength(yazi, font=f)
    d.rounded_rectangle([56 * S, 52 * S, 96 * S + w, 118 * S], radius=10 * S, fill=(6, 10, 18, 215), outline=ALTIN, width=2 * S)
    d.text((76 * S, 85 * S), yazi, font=f, fill=BEYAZ, anchor="lm")
    if cfg.get("sayac"):
        a, b = cfg["sayac"]
        v = int(round((a + (b - a) * iz_oran(cfg, t)) / 10) * 10)
        s = f"{v:,} KM".replace(",", ".")
        d.rounded_rectangle([W * S - 560 * S, 40 * S, W * S - 50 * S, 230 * S], radius=14 * S, fill=(6, 10, 18, 220))
        d.text((W * S - 305 * S, 112 * S), s, font=fa(96), fill=ALTIN, anchor="mm")
        d.text((W * S - 305 * S, 193 * S), "TEMSİLÎ SAYAÇ", font=fa(34), fill=BEYAZ, anchor="mm")


def uret(klasor, cfg, ul, ey):
    sure, fps = cfg.get("sure", 4.5), 30
    tz = cfg.get("zoom_sure", 1.6)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="harita_"))
    n = int(sure * fps)
    for i in range(n):
        t = i / fps
        p = min(1.0, t / tz)
        e = 1 - (1 - p) ** 3
        # zoom logaritmik genişlikte (düzgün hissettirir)
        b0, s0 = cfg["bas"], cfg["son"]
        cx0, cy0 = (b0[0] + b0[2]) / 2, (b0[1] + b0[3]) / 2
        cx1, cy1 = (s0[0] + s0[2]) / 2, (s0[1] + s0[3]) / 2
        w0, h0 = b0[2] - b0[0], b0[3] - b0[1]
        w1, h1 = s0[2] - s0[0], s0[3] - s0[1]
        k = e
        ww = math.exp(math.log(w0) * (1 - k) + math.log(w1) * k)
        hh = math.exp(math.log(h0) * (1 - k) + math.log(h1) * k)
        # sonrası çok yavaş süzülme (ken burns)
        yav = 1 - 0.04 * max(0.0, t - tz) / max(0.1, sure - tz)
        ww *= yav; hh *= yav
        cx, cy = cx0 + (cx1 - cx0) * k, cy0 + (cy1 - cy0) * k
        kare(cfg, ul, ey, (cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2), t).save(tmp / f"k{i:04d}.png")
    hedef = klasor / "klipler" / f"{cfg['ad']}.mp4"
    hedef.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", str(tmp / "k%04d.png")]
    if cfg.get("ses"):  # kendi sentez sesimiz: yakınlaşmada vuh, nokta düşünce güm
        from grafik_anim import ses_uret
        tp = cfg.get("nokta_an", 1.1)
        olay = [(0.0, "vuh"), (tp, "gum")] + [(tp + 0.5, "tik")] * (1 if cfg.get("ek_noktalar") else 0)
        ses_uret(olay, sure, tmp / "ses.wav")
        cmd += ["-i", str(tmp / "ses.wav"), "-c:a", "aac", "-b:a", "160k", "-shortest"]
    cmd += ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", str(hedef)]
    subprocess.run(cmd, check=True)
    for f in tmp.glob("*.wav"):
        f.unlink()
    for f in tmp.glob("*.png"):
        f.unlink()
    tmp.rmdir()
    print("harita:", hedef)


def main():
    arg = [x for x in sys.argv[1:] if not x.startswith("--")]
    klasor = KOK / arg[0]
    liste = json.load(open(klasor / "haritalar.json"))["haritalar"]
    if len(arg) > 1:
        liste = [g for g in liste if g["ad"] in arg[1:]]
    ul, ey = ulkeler(), eyaletler()
    for g in liste:
        uret(klasor, g, ul, ey)


if __name__ == "__main__":
    main()
