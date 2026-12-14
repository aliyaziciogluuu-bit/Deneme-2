"""FAUNABLINK kapak YAZI yöntemi birebir (13.12.2026; rakibin 25 kapağı ölçüldü):
- Dar kalın blok harf (Anton), DÜZ renk: gölge, kontur, kutu YOK (siyah fon zaten ayırır).
- 1–2 satır, satırlar birbirine göre ORTALI; boşta kalan siyah alana, hayvanın/insanın yanına konur.
- Büyük harf yüksekliği ≈ kapak yüksekliğinin %12–15'i (yazı bloğu genişliği ≈ %30–35).
- Renk: tehdit kelimesi kırmızı (236,28,28); kişi/özne kelimesi BEYAZ ("SAKIN | GİRME!", "SEN - YEMSİN!", "BİZ | YEMDİK").
- İnce kırmızı kavisli ok (≈5 px), yazıdan küçük insana; uç dolu üçgen.
Kullanım: python3 kapak_fb.py <video> <gorsel> <cikti.jpg> "SAKIN:b|KAÇMA!:r" --merkez x,y [--boy 0.14] [--ok x,y]
  satır içinde kelime renkleri: "SEN:b YEMSİN!:r" (boşlukla ayrılmış kelime:renk; rengi yazılmayan kelime kırmızı), "|" alt satır; r=kırmızı b=beyaz s=sarı.
"""
import math, pathlib, sys
from PIL import Image, ImageDraw, ImageFont

KOK = pathlib.Path(__file__).parent
ANTON = str(KOK / "fontlar" / "Anton-TR.ttf")
W, H, S = 1280, 720, 3
RENK = {"r": (236, 28, 28), "b": (255, 255, 255), "s": (255, 230, 0)}


def sec(a, ad, cevir=True):
    if ad in a:
        i = a.index(ad); v = a[i + 1]; del a[i:i + 2]
        return [float(t) for t in v.split(",")] if cevir else v


def main():
    a = sys.argv[1:]
    merkez = sec(a, "--merkez"); ok = sec(a, "--ok"); boy = sec(a, "--boy")
    boy = boy[0] if boy else 0.14
    video, gorsel, cikti, yazi = a[:4]
    klasor = KOK / video
    im = Image.open(klasor / gorsel).convert("RGB")
    w0, h0 = im.size
    if w0 / h0 > W / H:
        y = int(h0 * W / H); im = im.crop(((w0 - y) // 2, 0, (w0 - y) // 2 + y, h0))
    else:
        y = int(w0 * H / W); im = im.crop((0, (h0 - y) // 2, w0, (h0 - y) // 2 + y))
    im = im.resize((W * S, H * S), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    # yazı tipi: büyük harf yüksekliği = boy * H
    f = ImageFont.truetype(ANTON, 100)
    cap = f.getbbox("H", anchor="ls")[1] * -1
    f = ImageFont.truetype(ANTON, int(100 * boy * H * S / cap))
    caph = boy * H * S
    satirlar = []
    for s in yazi.split("|"):
        parcalar = []
        for p in s.split(" "):
            t, _, r = p.rpartition(":") if ":" in p else (p, "", "r")
            parcalar.append((t, RENK[r or "r"]))
        satirlar.append(parcalar)
    ara = caph * 0.28
    toplam = len(satirlar) * caph + (len(satirlar) - 1) * ara
    cx, cy = merkez[0] * W * S, merkez[1] * H * S
    taban = cy - toplam / 2 + caph
    alt_kenar = 0; sag_kenar = 0; sol_kenar = 1e9
    for parcalar in satirlar:
        bosluk = f.getlength(" ")
        gen = sum(f.getlength(t) for t, _ in parcalar) + bosluk * (len(parcalar) - 1)
        x = cx - gen / 2
        sol_kenar = min(sol_kenar, x); sag_kenar = max(sag_kenar, x + gen)
        for t, r in parcalar:
            d.text((x, taban), t, font=f, fill=r, anchor="ls")
            x += f.getlength(t) + bosluk
        alt_kenar = taban + f.getbbox("Ç", anchor="ls")[3] * 0.4
        taban += caph + ara
    if ok:
        uc = (ok[0] * W * S, ok[1] * H * S)
        bas = (min(max(uc[0], sol_kenar + 30 * S), sag_kenar - 30 * S) if uc[1] > alt_kenar else sag_kenar + 14 * S,
               alt_kenar + 14 * S if uc[1] > alt_kenar else cy)
        kont = (bas[0], uc[1]) if abs(uc[0] - bas[0]) > 40 * S else ((bas[0] + uc[0]) / 2 + 50 * S, (bas[1] + uc[1]) / 2)
        nok = [((1 - t) ** 2 * bas[0] + 2 * (1 - t) * t * kont[0] + t * t * uc[0],
                (1 - t) ** 2 * bas[1] + 2 * (1 - t) * t * kont[1] + t * t * uc[1]) for t in [i / 50 for i in range(51)]]
        d.line(nok[:-3], fill=RENK["r"], width=5 * S, joint="curve")
        p0, p1 = nok[-6], nok[-1]; aci = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); b = 24 * S
        d.polygon([p1, (p1[0] - b * math.cos(aci - 0.45), p1[1] - b * math.sin(aci - 0.45)),
                   (p1[0] - b * math.cos(aci + 0.45), p1[1] - b * math.sin(aci + 0.45))], fill=RENK["r"])
    son = im.resize((W, H), Image.LANCZOS)
    hedef = klasor / cikti
    son.save(hedef, quality=92)
    son.resize((168, 94), Image.LANCZOS).save(hedef.with_name(hedef.stem + "_telefon.png"))
    print("yazıldı:", hedef)


if __name__ == "__main__":
    main()
