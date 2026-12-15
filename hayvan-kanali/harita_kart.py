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
    for la, lo, yazi in cfg.get("etiketler", []):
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
            f1, f2 = fa(66), fa(40)
            w1 = kd.textlength(cfg["yer"], font=f1)
            w2 = kd.textlength(cfg.get("alt", ""), font=f2)
            ww = max(w1, w2) + 52 * S
            x0 = ex - 26 * S if sag else ex - ww + 26 * S
            kd.rounded_rectangle([x0, y - 74 * S, x0 + ww, y + 66 * S], radius=10 * S, fill=(6, 10, 18, int(200 * ea)))
            kd.line([(x0, y - 74 * S), (x0, y + 66 * S)] if sag else [(x0 + ww, y - 74 * S), (x0 + ww, y + 66 * S)],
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
    return im.resize((W, H), Image.LANCZOS)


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
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", str(tmp / "k%04d.png"),
                    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", str(hedef)], check=True)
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
