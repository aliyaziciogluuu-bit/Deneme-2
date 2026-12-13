"""Sıradakini sen seç kartı (13.12.2026, Donca kalıbı): 3 aday fotoğrafı + altın adlar.
Kullanım: python3 oylama_karti.py <çıktı.png> <foto1> <AD1> <foto2> <AD2> <foto3> <AD3>"""
import sys
import grafik_kart2 as g
from PIL import Image, ImageDraw, ImageOps

cikti, *ikili = sys.argv[1:]
foto = list(zip(ikili[0::2], ikili[1::2]))
im = g.zemin(); d = ImageDraw.Draw(im); S, P = g.S, g.P
d.text(P(1280, 190), "SIRADAKİ VİDEOYU SEN SEÇ", font=g.fa(110), fill=g.BEYAZ, anchor="mm")
d.line([P(1180, 275), P(1380, 275)], fill=g.ALTIN, width=6 * S)
w, h, ara = 680, 560, 90
x0, y0 = (2560 - (3 * w + 2 * ara)) // 2, 380
for i, (yol, ad) in enumerate(foto):
    f = ImageOps.fit(Image.open(yol).convert("RGB"), (w * S, h * S), centering=(0.5, 0.5))
    x = x0 + i * (w + ara)
    d.rounded_rectangle([P(x - 8, y0 - 8), P(x + w + 8, y0 + h + 8)], radius=22 * S, fill=g.ALTIN)
    m = Image.new("L", (w * S, h * S), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w * S, h * S], radius=18 * S, fill=255)
    im.paste(f, P(x, y0), m)
    d.text(P(x + w / 2, y0 + h + 80), ad, font=g.fa(76), fill=g.ALTIN, anchor="mm")
d.text(P(1280, 1300), "YORUMLARA YAZ", font=g.fa(64), fill=g.BEYAZ, anchor="mm")
g.bitir(im).save(cikti)
