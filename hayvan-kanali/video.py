"""Senaryo + ses + görsellerden YouTube'a hazır video üretir.

Kullanım:
  python video.py 01-dans-vebasi              # video.mp4, altyazi.srt, kapak.jpg
  python video.py 01-dans-vebasi --onizleme   # sadece onizleme.jpg (her çekimden bir kare)
  python video.py 01-dans-vebasi --kapak      # sadece küçük resimler: kapak.jpg ve varsa kapak_B.jpg, kapak_C.jpg
                                              # (senaryo.json > "kapak_alternatifler": [{"buyuk": [..], "kucuk": ".."}, ...])

Girdi (video klasöründe): senaryo.json, cekimler.json, gorseller/, ses/000.wav ...
İsteğe bağlı: senaryo.json'da "ambiyans": {"dosya": "../sesler/bahce.ogg", "seviye": 0.07, "kaynak": "..."}
  → anlatımın altına çok kısık doğa sesi döşenir (CC0 kayıtlar; kaynak açıklamaya yazılır).
Dikey (Shorts): senaryo.json'da "dikey": true → 1080x1920, üstte sabit "ust_yazi" (satır listesi), büyük orta altyazı,
  bölüm ve kapak üretilmez. Görseller ve klipler ana videodan kullanılabilir (gorseller/klipler klasörlerine bağlantı).
Gerekenler: ffmpeg, pip install pillow numpy
"""
import json
import os
import re
import multiprocessing as mp
import pathlib
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

G, Y, FPS = 1920, 1080, 30
DIKEY = False
PARCA_SINIR = 74


def bicim_ayarla(senaryo):
    """Yatay (1920x1080) ya da dikey Shorts (1080x1920) biçimini senaryoya göre seçer."""
    global G, Y, DIKEY, PARCA_SINIR, ARA_CUMLE, BITIS, GIRIS, KLIP_FPS
    KLIP_FPS = int(senaryo.get("klip_fps", KLIP_FPS))  # 29.12.2026: 30 kare/sn gerçek görüntü 24'e düşürülünce her 5 karede 1 kare tekrarlıyordu (m47 KK)
    DIKEY = bool(senaryo.get("dikey"))
    if senaryo.get("altyazi_stili") == "zack":  # 1 Ara: Zack temposu — kısa cümle arası, kısa kuyruk
        ARA_CUMLE, BITIS = 0.2, 1.2
        GIRIS = 0.15  # 2 Ara: kedi dili izleyicinin %48,6'sı kaydırıp geçti; anlatıcı ilk anda başlasın (eski 0,7 sn sessizlik)
    if "ara_cumle" in senaryo:  # 3 Ara: isteğe bağlı cümle arası (Tezgâh TV diyalogları); verilmezse eski davranış
        ARA_CUMLE = float(senaryo["ara_cumle"])
    if "bitis_sn" in senaryo:  # 4 Ara: skeçte son espri karesi için kuyruk süresi
        BITIS = float(senaryo["bitis_sn"])
    if "giris_sn" in senaryo:  # 18 Ara (Melo 2.0): anlatıcı ilk karede başlasın
        GIRIS = float(senaryo["giris_sn"])
    G, Y = (1080, 1920) if DIKEY else (1920, 1080)
    PARCA_SINIR = 38 if DIKEY else 74
SR = 48000
ARA_CUMLE, ARA_SAHNE, GIRIS, BITIS = 0.35, 0.85, 0.7, 2.5
GECIS = 0.35  # çekimler arası geçiş süresi (sn)
KANCA_SURE = 1.6  # kanca kapağının tam görünür kaldığı süre (sn)
YAZI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
YAZI_KALIN = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"

KOK = pathlib.Path(__file__).parent


# ---------------------------------------------------------------- zaman çizelgesi
def sesi_oku(yol: pathlib.Path) -> np.ndarray:
    ham = subprocess.run(["ffmpeg", "-v", "error", "-i", str(yol), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    ses = np.frombuffer(ham, dtype=np.int16).astype(np.float32) / 32768
    kenar = int(SR * 0.01)
    ses[:kenar] *= np.linspace(0, 1, kenar)
    ses[-kenar:] *= np.linspace(1, 0, kenar)
    return ses



def dogal_yerlesim(klasor: pathlib.Path, sk: int, ilk: int, adet: int):
    """Doğal akış (12 Ara, kanal sahibi: "geçişlerde nefes kesintisi mi var, bir gariplik var").
    Cümleler sahne kaydından kesilip aralarına sabit sessizlik konunca nefesler yarıda kalıyordu.
    Burada sahne kaydı (ses/sahne_NN.wav) olduğu gibi çalınır; her cümlenin yeri, kendi dosyasının
    sahne kaydı içinde bulunmasıyla (çapraz ilinti) belirlenir. Bir cümle tek başına yeniden
    seslendirildiyse sahne kaydında bulunamaz: o zaman None döner ve eski yönteme düşülür."""
    yol = klasor / "ses" / f"sahne_{sk:02d}.wav"
    if not yol.exists():
        return None
    sahne = sesi_oku(yol)
    F = np.fft.rfft(sahne, n=1 << int(np.ceil(np.log2(len(sahne) + SR))))
    ofsetler, onceki = [], -1
    for i in range(ilk, ilk + adet):
        d = next((d for d in sorted((klasor / "ses").glob(f"{i:03d}.*")) if d.suffix != ".json"), None)
        if d is None:
            return None
        c = sesi_oku(d)
        boy = min(len(c) - int(0.1 * SR), SR)
        kum = np.concatenate([[0.0], np.cumsum(c.astype(np.float64) ** 2)])
        enerji = kum[boy:] - kum[:-boy]  # sessiz baş yerine cümlenin en dolu 1 saniyesi
        ps = int(np.argmax(enerji[::480])) * 480
        parca = c[ps:ps + boy]
        n = len(F) * 2 - 2
        ilinti = np.fft.irfft(F * np.conj(np.fft.rfft(parca, n=n)), n=n)[:len(sahne)]
        k = int(np.argmax(ilinti))
        guc = np.sqrt(np.sum(parca ** 2) * np.sum(sahne[k:k + len(parca)] ** 2)) + 1e-9
        if ilinti[k] / guc < 0.9 or k <= onceki:
            return None
        o = (k - ps) / SR
        ofsetler.append((max(o, 0.0), len(c) / SR))
        onceki = k
    # 16 Ara (kirpi, kalite kontrol RET): senaryodan cümle silinince sahne kaydında o cümle hâlâ duruyordu ve
    # doğal akış onu altyazısız çaldı. Cümleler arası ya da sondaki boşluk 2,5 sn'yi aşarsa kayıtta fazladan
    # konuşma vardır: doğal akış kullanılmaz, cümle dosyalarına düşülür (ya da sahne kaydı kırpılmalı).
    bosluklar = [ofsetler[j + 1][0] - sum(ofsetler[j]) for j in range(len(ofsetler) - 1)]
    bosluklar += [ofsetler[0][0], len(sahne) / SR - sum(ofsetler[-1])]
    if max(bosluklar) > 2.5:
        print(f"UYARI: sahne_{sk:02d}.wav içinde {max(bosluklar):.1f} sn'lik fazladan kayıt var "
              f"(silinmiş cümle?); doğal akış yerine cümle dosyaları kullanılıyor.", file=sys.stderr)
        return None
    return sahne, ofsetler

def cizelge(klasor: pathlib.Path):
    """Cümlelerin başlangıç/bitiş zamanlarını ve birleşik ses kaydını döndürür."""
    senaryo = json.loads((klasor / "senaryo.json").read_text(encoding="utf-8"))
    bicim_ayarla(senaryo)
    cumleler, t, parcalar = [], GIRIS, []
    for sk, sahne in enumerate(senaryo["sahneler"]):
        if senaryo.get("dogal_akis"):  # 12 Ara: sahne kaydı kesilmeden, kendi nefes ve duraklarıyla
            yer = dogal_yerlesim(klasor, sk, len(cumleler), len(sahne["cumleler"]))
            if yer:
                kayit_s, ofsetler = yer
                parcalar.append((t, kayit_s))
                for j, (c, (o, sure)) in enumerate(zip(sahne["cumleler"], ofsetler)):
                    bas = t + o
                    sonraki = t + ofsetler[j + 1][0] if j + 1 < len(ofsetler) else t + len(kayit_s) / SR + ARA_SAHNE
                    cumleler.append({"yazi": c["yazi"], "bas": bas, "bit": bas + sure, "ara": sonraki - (bas + sure),
                                     "bolum": sahne["ad"] if j == 0 else None})
                t = cumleler[-1]["bit"] + cumleler[-1]["ara"]
                continue
        for j, c in enumerate(sahne["cumleler"]):
            i = len(cumleler)
            dosya = next((d for d in sorted((klasor / "ses").glob(f"{i:03d}.*")) if d.suffix != ".json"), None)
            if dosya:
                ses = sesi_oku(dosya)
                sure = len(ses) / SR
                parcalar.append((t, ses))
            else:  # ses henüz yoksa süreyi metinden tahmin et (önizleme için)
                sure = len(c["yazi"]) / 14
            son = j == len(sahne["cumleler"]) - 1
            # 4 Ara: "sonra_bekle" = skeçte sessiz komik an için cümle sonrası bekleme
            cumleler.append({"yazi": c["yazi"], "bas": t, "bit": t + sure, "ara": float(c.get("sonra_bekle", ARA_SAHNE if son else ARA_CUMLE)),
                             "bolum": sahne["ad"] if j == 0 else None})
            t += sure + cumleler[-1]["ara"]
    toplam = cumleler[-1]["bit"] + BITIS
    kayit = np.zeros(int(toplam * SR) + SR, dtype=np.float32)
    for bas, ses in parcalar:
        k = int(bas * SR)
        kayit[k:k + len(ses)] += ses
    return cumleler, toplam, kayit, senaryo


def cekimleri_kur(klasor: pathlib.Path, cumleler, toplam):
    plan = json.loads((klasor / "cekimler.json").read_text(encoding="utf-8"))["cekimler"]
    assert sum(c["n"] for c in plan) == len(cumleler), "cekimler.json cümle sayısıyla uyuşmuyor"
    i = 0
    for k, c in enumerate(plan):
        ilk, son = cumleler[i], cumleler[i + c["n"] - 1]
        c["bas"] = 0.0 if k == 0 else ilk["bas"] - cumleler[i - 1]["ara"] / 2
        c["bit"] = toplam if k == len(plan) - 1 else son["bit"] + son["ara"] / 2
        i += c["n"]
    # Hızlı kurgu (27 Kasım, Zack D. Films temposu): "gorseller": [ad | {gorsel, a, b, klip}, ...] verilen çekim
    # eşit alt çekimlere bölünür; alt çekimler arasında sert kesme ve hafif "punch-in" yakınlaşma olur.
    acik = []
    for c in plan:
        liste = c.get("gorseller")
        if not liste:
            acik.append(c)
            continue
        # 13 Ara: "pay" verilirse alt çekim süresi paya göre (ör. oylama kartı tam "sen seç" sözünde girsin)
        paylar = [(g.get("pay", 1.0) if isinstance(g, dict) else 1.0) for g in liste]
        birim = (c["bit"] - c["bas"]) / sum(paylar)
        t0 = c["bas"]
        for j, g in enumerate(liste):
            g = {"gorsel": g} if isinstance(g, str) else dict(g)
            g.pop("pay", None)
            alt = {k: v for k, v in c.items() if k not in ("gorseller", "gorsel", "klip", "a", "b", "kesme")}
            alt.update({"a": [0.5, 0.5, 0.92], "b": [0.5, 0.5, 0.74]})
            alt.update(g)
            alt["bas"], alt["bit"] = t0, t0 + paylar[j] * birim
            t0 = alt["bit"]
            alt["kesme"] = j > 0 or c.get("kesme", False)
            acik.append(alt)
    return acik


# ---------------------------------------------------------------- altyazı
def parcala(metin: str, sinir: int = None):
    """Cümleyi ekrana sığacak, yaklaşık eşit uzunlukta altyazı parçalarına böler."""
    sinir = sinir or PARCA_SINIR
    if len(metin) <= sinir:
        return [metin]
    adet = -(-len(metin) // sinir)
    hedef = len(metin) / adet
    kelimeler, konum, adaylar = metin.split(), 0, []
    for i, k in enumerate(kelimeler[:-1]):
        konum += len(k) + 1
        odul = 14 if k[-1] in ".?!:;" else 8 if k[-1] == "," else 0  # noktalamadan bölmeyi tercih et
        if k.lower() == "ya" and kelimeler[i + 1].lower().strip(".,;:?!") == "da":
            odul = -999  # 3 Ara: "ya | da" bölünmez
        adaylar.append((abs(konum - hedef) - odul, i + 1))
    kes = min(adaylar)[1]
    return [" ".join(kelimeler[:kes])] + parcala(" ".join(kelimeler[kes:]), sinir)


def altyazilar(cumleler):
    liste = []
    for c in cumleler:
        parcalar = parcala(c["yazi"])
        toplam = sum(len(p) for p in parcalar)
        t = c["bas"]
        for p in parcalar:
            sure = (c["bit"] - c["bas"]) * len(p) / toplam
            liste.append({"yazi": p, "bas": t, "bit": t + sure})
            t += sure
        liste[-1]["bit"] += min(0.25, c["ara"] * 0.7)
    return liste


def kelime_altyazilari(cumleler, en_cok=3, karakter=14):
    """Shorts için kelime kelime altyazı: 1–3 kelimelik gruplar; her kelimenin zamanı harf sayısıyla orantılı."""
    gruplar = []
    for c in cumleler:
        kel = c["yazi"].split()
        uz = [len(k) + 2 for k in kel]
        top, t = sum(uz), c["bas"]
        zam = []
        for k, u in zip(kel, uz):
            d = (c["bit"] - c["bas"]) * u / top
            zam.append((k, t, t + d))
            t += d
        birlesik = []  # 3 Ara (z8 kalite kontrol): "ya da" ikili kalıbı iki gruba bölünmesin
        for z in zam:
            if birlesik and birlesik[-1][0].lower() == "ya" and z[0].lower().strip(".,;:?!") == "da":
                birlesik[-1] = (birlesik[-1][0] + " " + z[0], birlesik[-1][1], z[2])
            else:
                birlesik.append(z)
        zam = birlesik
        g = []
        for z in zam:
            if g and (len(g) >= en_cok or sum(len(x[0]) + 1 for x in g) + len(z[0]) > karakter or g[-1][0][-1] in ".,;:?!"):
                gruplar.append(g)
                g = []
            g.append(z)
        if g:
            gruplar.append(g)
        gruplar[-1][-1] = (gruplar[-1][-1][0], gruplar[-1][-1][1], gruplar[-1][-1][2] + min(0.25, c["ara"] * 0.7))
    return gruplar


def kelime_katmani(kelimeler, aktif: int, font, kontur=8):
    """Grubun kelimelerini tek satırda çizer; konuşulan kelime sarı ve biraz büyük."""
    aralik = font.getlength(" ")
    boy = [font.getlength(k) for k in kelimeler]
    gen = int(sum(boy) + aralik * (len(kelimeler) - 1)) + 60
    yuk = int(font.size * 1.5) + 30
    kat = Image.new("RGBA", (gen, yuk), (0, 0, 0, 0))
    golge = Image.new("RGBA", kat.size, (0, 0, 0, 0))
    for katman, kaydir, alfa in ((golge, 5, 180), (kat, 0, 255)):
        ciz = ImageDraw.Draw(katman)
        x = 30
        for i, (k, b) in enumerate(zip(kelimeler, boy)):
            sec = (i in aktif) if isinstance(aktif, (set, frozenset)) else (i == aktif)  # 10 Ara: küme = sarı anahtar kelimeler
            renk = ((250, 204, 72) if sec else (255, 255, 255)) if katman is kat else (0, 0, 0)
            ciz.text((x + kaydir, 15 + kaydir), k, font=font, fill=renk + (alfa,), stroke_width=kontur, stroke_fill=(0, 0, 0, alfa))
            x += b + aralik
    golge = golge.filter(ImageFilter.GaussianBlur(6))
    golge.alpha_composite(kat)
    return golge


def srt_yaz(liste, yol: pathlib.Path):
    def z(t):
        ms = int(round(t * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    yol.write_text("\n".join(f"{i + 1}\n{z(a['bas'])} --> {z(a['bit'])}\n{a['yazi']}\n" for i, a in enumerate(liste)),
                   encoding="utf-8")


def gercek_kunye(klasor: pathlib.Path):
    """<video>/gercek_kaynaklar.json (gercek_gorsel.py yazar) → açıklama satırları. Shorts klasöründen de üst videoyu bulur."""
    for k in (klasor, klasor.parent.parent):
        p = k / "gercek_kaynaklar.json"
        if p.exists():
            kayit = json.loads(p.read_text(encoding="utf-8"))
            cek = klasor / "cekimler.json"  # yalnızca bu videoda gerçekten kullanılan gerçek fotoğraf/klipler
            if cek.exists():
                kullanilan = set()
                for c in json.loads(cek.read_text(encoding="utf-8")).get("cekimler", []):
                    kullanilan.update(x for x in (c.get("gorsel"), c.get("klip")) if x)
                    for a in c.get("gorseller", []):  # 12 Ara: alt çekimdeki fotoğraflar da atıf ister (kangal: p8, p19 atıfsız kaldı)
                        kullanilan.update(x for x in ((a,) if isinstance(a, str) else (a.get("gorsel"), a.get("klip"))) if x)
                        if isinstance(a, dict):  # 13 Ara: birleşik kartın (oylama kartı) içindeki gerçek fotoğraflar da atıf ister
                            kullanilan.update(a.get("icindeki", []))
                sj = klasor / "senaryo.json"  # küçük resimde kullanılan gerçek fotoğrafların da atfı yazılır
                if sj.exists():
                    s = json.loads(sj.read_text(encoding="utf-8"))
                    kullanilan.update(x.get("gorsel") for x in [s.get("kapak") or {}] + s.get("kapak_alternatifler", []) if x.get("gorsel"))
                kayit = {ad: a for ad, a in kayit.items() if ad in kullanilan}
            satir, gorulen = [], set()
            for a in kayit.values():  # aynı fotoğraf (ör. kapakta da kullanılan) bir kez yazılır; kısa biçim (23 Kasım: açıklama 5.000 sınırı)
                if a["sayfa"] in gorulen:
                    continue
                gorulen.add(a["sayfa"])
                baslik = re.sub(r"^iNaturalist gözlem \d+ \((.+)\)$", r"\1", a["baslik"].replace("File:", ""))
                yazar = re.sub(r",\s*some rights reserved.*$|\s*\(CC[^)]*\)$", "", a["yazar"]).strip()
                satir.append(f"- {baslik} – {yazar} – {a['lisans']} – {a['sayfa'].replace('https://', '').replace('www.', '')}")
            return satir
    return []


def yukleme_yaz(senaryo, cumleler, yol: pathlib.Path):
    """YouTube'a yüklerken kopyalanacak başlık, açıklama, bölümler ve etiketler."""
    bolumler = [(0 if i == 0 else round(c["bas"]), c["bolum"]) for i, c in enumerate(cumleler) if c["bolum"]]
    satirlar = ["BAŞLIK", senaryo["baslik"], "", "AÇIKLAMA", senaryo.get("aciklama", "")]
    if not senaryo.get("dikey") and len(bolumler) >= 3:  # Shorts'ta bölüm olmaz; YouTube en az 3 bölüm ister (fragman tek bölüm)
        satirlar += ["", "Bölümler:"] + [f"{t // 60}:{t % 60:02d} {ad}" for t, ad in bolumler]
    paleoz = bool(senaryo.get("kaynak_gruplari"))  # 13 Ara: Paleoz birebir — konuya göre gruplu kaynak, yorum sorusu en sonda
    if senaryo.get("yorum_sorusu") and not paleoz:
        satirlar += ["", "🌿 " + senaryo["yorum_sorusu"]]
    if senaryo.get("kaynaklar") and paleoz:
        kalan = list(senaryo["kaynaklar"])
        satirlar += ["", "KAYNAKLAR"]
        for grup, desenler in senaryo["kaynak_gruplari"].items():
            secilen = [k for k in kalan if any(re.search(d, k, re.I) for d in desenler)]
            if secilen:
                satirlar += ["", grup] + [f"- {k}" for k in secilen]
                kalan = [k for k in kalan if k not in secilen]
        if kalan:
            satirlar += ["", "Diğer"] + [f"- {k}" for k in kalan]
    elif senaryo.get("kaynaklar"):  # Shorts'ta kaynak açıklamanın içinde
        satirlar += ["", "Kaynaklar:"] + [f"- {k}" for k in senaryo["kaynaklar"]]
    gercek = gercek_kunye(yol.parent)
    if gercek and senaryo.get("kunye_grupla"):  # 29 Ara (kurt, açıklama 5.000 sınırı): tür+lisans tek satır, yazarlar birlikte, iNaturalist adresi kısaltılır
        gruplar, cc0, nps, diger = {}, [], [], []
        for s in gercek:
            m = re.match(r"^- (.+?) – (.+?) – (.+?) – inaturalist\.org/observations/(\d+)$", s)
            if m and m.group(3) == "CC0":
                cc0.append(m.group(4))
            elif m:
                tur = m.group(1).replace(" – kontrastı artırılmış kesit", "")
                tur = re.sub(r"^iNaturalist gözlem \d+ \((.+)\)$", r"\1", tur)
                if tur.startswith("Canis lupus"):  # alt türler tek satırda (açıklama 5.000 sınırı)
                    tur = "Canis lupus ve alt türleri"
                yz = re.sub(r"[\U0001F000-\U0001FFFF]", "", m.group(2).replace("(c) ", "").replace("© ", "")).strip()
                g = gruplar.setdefault((tur, m.group(3)), ([], []))
                if yz not in g[0]:
                    g[0].append(yz)
                g[1].append(m.group(4))
            elif "NPS / Neal Herbert" in s:
                nps.append(s)
            else:
                diger.append(s)
        gercek = ["(iNat = inaturalist.org/observations/ numarası; kareler kırpıldı, bazılarında ışık/kontrast ayarlandı)"]
        gercek += [f"- {tur} – © {', '.join(y)} – {lis} – iNat {', '.join(n)}" for (tur, lis), (y, n) in gruplar.items()]
        if cc0:
            gercek.append(f"- CC0 (hak saklı değil) – iNat {', '.join(cc0)}")
        if nps:
            gercek.append("- Yellowstone videoları (Lamar sürüsü, vericili kurt, Tower Junction) – NPS / Neal Herbert – Kamu malı – nps.gov/yell/learn/photosmultimedia")
        gercek += diger
    if gercek:  # gerçek fotoğraf atıfları (CC BY / BY-SA lisansı gereği yazar + lisans + adres)
        satirlar += ["", "Gerçek fotoğraflar:"] + gercek
    varsayilan = ("Gerçek fotoğraflar yukarıda yazarlarıyla belirtilmiştir; diğer görseller yapay zekâ ile üretilmiş çizimlerdir; "
                  "seslendirme yapay zekâ ile yapılmıştır. Bilgiler yukarıdaki kaynaklardan derlenmiştir.") if gercek else (
                  "Görseller yapay zekâ ile üretilmiş çizimlerdir; seslendirme yapay zekâ ile yapılmıştır. "
                  "Bilgiler yukarıdaki kaynaklardan derlenmiştir.")
    beyan = senaryo.get("beyan", varsayilan)
    if gercek and beyan.startswith("Görseller yapay zekâ"):  # Shorts kurulumunun hazır beyanı gerçek fotoğrafı saymaz
        beyan = "Gerçek fotoğraflar yukarıda yazarlarıyla belirtilmiştir; diğer görseller yapay zekâ ile üretilmiş çizimlerdir; " \
                "seslendirme yapay zekâ ile yapılmıştır."
    elif not gercek and beyan.startswith("Gerçek fotoğraflar"):
        beyan = varsayilan
    if beyan not in "\n".join(satirlar):  # 3 Ara: açıklamada zaten varsa ikinci kez yazma
        satirlar += ["", beyan]
    if senaryo.get("ambiyans", {}).get("kaynak"):
        k = senaryo["ambiyans"]["kaynak"]  # 13 Ara: "Müzik: …" ile başlayan kaynağa "Doğa sesi:" öneki eklenmez
        satirlar += [k if k.startswith("Müzik") else "Doğa sesi: " + k]
    imza = (KOK / "kanal" / "imza.txt")
    if "imza" in senaryo:  # 5 Ara: yeni kanal (Zaman Kapsülü) kendi imzasını taşır; Avlu imzası ASLA girmez
        if senaryo["imza"]:
            satirlar += ["", senaryo["imza"].strip()]
    elif imza.exists() and senaryo.get("tur") != "dizi":  # 3 Ara: kanal imzası dizi (Tezgâh TV) videolarına girmesin
        satirlar += ["", imza.read_text(encoding="utf-8").strip()]
    if paleoz and senaryo.get("yorum_sorusu"):  # Paleoz: açıklamanın son satırı tek yorum sorusu
        satirlar += ["", "🌿 " + senaryo["yorum_sorusu"]]
    satirlar += ["", "ETİKETLER", ", ".join(senaryo.get("etiketler", []))]
    yol.write_text("\n".join(satirlar) + "\n", encoding="utf-8")


def satirla(metin: str, font, genislik: int):
    """Metni en fazla iki dengeli satıra böler."""
    if font.getlength(metin) <= genislik * 0.62:
        return [metin]
    kelimeler = metin.split()
    en_iyi = min(range(1, len(kelimeler)),
                 key=lambda i: abs(font.getlength(" ".join(kelimeler[:i])) - font.getlength(" ".join(kelimeler[i:]))))
    return [" ".join(kelimeler[:en_iyi]), " ".join(kelimeler[en_iyi:])]


def yazi_katmani(satirlar, font, renk=(255, 255, 255), kontur=4, aralik=1.25):
    """Konturlu ve gölgeli yazıyı saydam bir katman olarak çizer."""
    yuk = int(font.size * aralik)
    gen = int(max(font.getlength(s) for s in satirlar)) + 40
    kat = Image.new("RGBA", (gen, yuk * len(satirlar) + 30), (0, 0, 0, 0))
    golge = Image.new("RGBA", kat.size, (0, 0, 0, 0))
    for katman, dolgu, kaydir in ((golge, (0, 0, 0, 170), 4), (kat, renk + (255,), 0)):
        ciz = ImageDraw.Draw(katman)
        for i, s in enumerate(satirlar):
            x = (gen - font.getlength(s)) / 2
            ciz.text((x + kaydir, 10 + i * yuk + kaydir), s, font=font, fill=dolgu,
                     stroke_width=kontur, stroke_fill=(0, 0, 0, dolgu[3]))
    golge = golge.filter(ImageFilter.GaussianBlur(5))
    golge.alpha_composite(kat)
    return golge


def etiket_katmani(metin: str):
    font = ImageFont.truetype(YAZI, 46 if DIKEY else 34)  # dikeyde telefonda okunacak büyüklük
    yuk = 86 if DIKEY else 64
    gen = int(font.getlength(metin)) + 56
    kat = Image.new("RGBA", (gen, yuk), (0, 0, 0, 0))
    ciz = ImageDraw.Draw(kat)
    ciz.rounded_rectangle((0, 0, gen - 1, yuk - 1), radius=10, fill=(12, 10, 8, 200))
    ciz.rectangle((0, 0, 7, yuk - 1), fill=(214, 164, 62, 255))
    ciz.text((30, yuk // 2), metin, font=font, fill=(245, 240, 230, 255), anchor="lm")
    return kat


def grafik_katmani(metin: str, renk: str = "krom", isaret: str = None):
    """1 Ara: Zack tarzı 3D görünümlü ekran grafiği (parlak metin + derinlik gölgesi; isteğe bağlı onay/çarpı işareti)."""
    f = ImageFont.truetype(YAZI_KALIN, 150)
    while f.getlength(metin) > G - 160 and f.size > 80:
        f = ImageFont.truetype(YAZI_KALIN, f.size - 8)
    renkler = {"krom": ((255, 255, 255), (150, 160, 175)), "kirmizi": ((255, 120, 110), (170, 20, 20)),
               "yesil": ((150, 255, 150), (20, 140, 40)), "sari": ((255, 240, 150), (210, 150, 0))}
    ust, alt = renkler.get(renk, renkler["krom"])
    gen, yuk = int(f.getlength(metin)) + 80, int(f.size * 1.45) + 60
    isaret_yuk = 230 if isaret else 0
    kat = Image.new("RGBA", (max(gen, 300), yuk + isaret_yuk), (0, 0, 0, 0))
    x0 = (kat.width - gen) // 2 + 40
    d = ImageDraw.Draw(kat)
    if isaret:  # büyük yuvarlak işaret (onay yeşil / çarpı kırmızı)
        cx, cy, r = kat.width // 2, 105, 95
        d.ellipse((cx - r + 8, cy - r + 10, cx + r + 8, cy + r + 10), fill=(0, 0, 0, 120))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(40, 190, 70, 255) if isaret == "onay" else (220, 40, 40, 255), outline=(255, 255, 255, 255), width=10)
        if isaret == "onay":
            d.line([(cx - 45, cy + 2), (cx - 12, cy + 38), (cx + 50, cy - 35)], fill=(255, 255, 255, 255), width=24, joint="curve")
        else:
            d.line([(cx - 40, cy - 40), (cx + 40, cy + 40)], fill=(255, 255, 255, 255), width=24)
            d.line([(cx - 40, cy + 40), (cx + 40, cy - 40)], fill=(255, 255, 255, 255), width=24)
    ty = isaret_yuk + 15
    for k in range(14, 0, -1):  # ekstrüzyon (3D derinlik)
        d.text((x0 + k, ty + k), metin, font=f, fill=(int(alt[0] * 0.45), int(alt[1] * 0.45), int(alt[2] * 0.45), 255))
    maske = Image.new("L", kat.size, 0)
    ImageDraw.Draw(maske).text((x0, ty), metin, font=f, fill=255)
    egim = Image.new("RGBA", kat.size)
    for yy in range(kat.height):  # üstten alta parlak → koyu degrade
        o = min(max((yy - ty) / (f.size * 1.2), 0), 1)
        egim.paste(tuple(int(ust[i] * (1 - o) + alt[i] * o) for i in range(3)) + (255,), (0, yy, kat.width, yy + 1))
    d.text((x0, ty), metin, font=f, fill=(30, 30, 40, 255), stroke_width=4, stroke_fill=(30, 30, 40, 255))  # kontur önce
    kat.paste(egim, (0, 0), maske)
    golge = kat.copy().filter(ImageFilter.GaussianBlur(10))
    golge.putalpha(golge.getchannel("A").point(lambda v: int(v * 0.5)))
    son = Image.new("RGBA", kat.size, (0, 0, 0, 0))
    son.alpha_composite(golge, (6, 10))
    son.alpha_composite(kat)
    return son


def soluk(kat: Image.Image, oran: float) -> Image.Image:
    if oran >= 0.999:
        return kat
    kopya = kat.copy()
    kopya.putalpha(kat.getchannel("A").point(lambda a: int(a * oran)))
    return kopya


# ---------------------------------------------------------------- görüntü
def sabit_katman():
    """Köşe karartması ve altyazı okunurluğu için alt gölge."""
    yy, xx = np.mgrid[0:Y, 0:G].astype(np.float32)
    uzak = np.sqrt(((xx - G / 2) / (G / 2)) ** 2 + ((yy - Y / 2) / (Y / 2)) ** 2)
    kose = np.clip((uzak - 0.75) / 0.75, 0, 1) ** 1.6 * 150
    if DIKEY:  # üst yazı ve orta-alt altyazı için üstte ve altta yumuşak karartma
        alt = np.clip((yy - Y * 0.5) / (Y * 0.5), 0, 1) ** 1.2 * 165 + np.clip((Y * 0.22 - yy) / (Y * 0.22), 0, 1) ** 1.5 * 150
    else:
        alt = np.clip((yy - Y * 0.68) / (Y * 0.32), 0, 1) ** 1.3 * 175
    alfa = np.clip(kose + alt, 0, 235).astype(np.uint8)
    kat = np.zeros((Y, G, 4), dtype=np.uint8)
    kat[..., 3] = alfa
    return Image.fromarray(kat, "RGBA")


def sigdir_tuvali(gorsel: Image.Image) -> Image.Image:
    """Görseli kırpmadan, kendi bulanık kopyasının üzerinde 16:9 tuvale yerleştirir."""
    tg, ty = 2880, 1620
    olcek = max(tg / gorsel.width, ty / gorsel.height)
    zemin = gorsel.resize((int(gorsel.width * olcek) + 1, int(gorsel.height * olcek) + 1), Image.BICUBIC)
    zemin = zemin.crop(((zemin.width - tg) // 2, (zemin.height - ty) // 2, (zemin.width + tg) // 2, (zemin.height + ty) // 2))
    zemin = Image.blend(zemin.filter(ImageFilter.GaussianBlur(45)), Image.new("RGB", (tg, ty), (14, 11, 8)), 0.62)
    olcek = min(ty * 0.68 / gorsel.height, tg * 0.8 / gorsel.width, 2.0 * tg / G)
    on = gorsel.resize((int(gorsel.width * olcek), int(gorsel.height * olcek)), Image.LANCZOS)
    x, y = (tg - on.width) // 2, int(ty * 0.43 - on.height / 2)  # altyazıya yer bırakmak için biraz yukarıda
    golge = Image.new("RGBA", (tg, ty), (0, 0, 0, 0))
    ImageDraw.Draw(golge).rectangle((x - 6, y + 10, x + on.width + 26, y + on.height + 36), fill=(0, 0, 0, 200))
    zemin = zemin.convert("RGBA")
    zemin.alpha_composite(golge.filter(ImageFilter.GaussianBlur(28)))
    zemin = zemin.convert("RGB")
    ImageDraw.Draw(zemin).rectangle((x - 5, y - 5, x + on.width + 4, y + on.height + 4), fill=(236, 228, 210))
    zemin.paste(on, (x, y))
    return zemin


KLIP_DOGRUDAN = os.environ.get("KLIP_DOGRUDAN") == "1"  # 13 Ara: disk dar olunca klip önbelleği yazılmaz
KLIP_FPS = 24  # Kling klipleri 24 kare/sn; önbellek klibin kendi hızında tutulur (30'a çevirmek %25 fazla disk harcıyordu, 28 Kasım)


def klipleri_hazirla(klasor: pathlib.Path, zamanli_plan=None):
    """cekimler.json'daki klipleri 1920x1080, 30 fps ham karelere çevirir (işçi süreçler bellek eşlemeyle okur).
    zamanli_plan (Sahne.plan) verilirse her klipten yalnızca çekimde gerçekten kullanılan süre önbelleğe alınır
    (28 Kasım: 13 klipli uzun video ~12 GB önbellek istiyordu, disk doldu; klip çekimden uzunsa zaten yalnızca başı oynar)."""
    gerek = {}
    for c in zamanli_plan or []:
        if c.get("klip"):
            gerek[c["klip"]] = max(gerek.get(c["klip"], 0.0), c["bit"] - c["bas"] + 0.2)
    plan = json.loads((klasor / "cekimler.json").read_text(encoding="utf-8"))["cekimler"]
    gecici = klasor / "_gecici"
    gecici.mkdir(exist_ok=True)
    kx = {}
    # hızlı kurgudaki alt çekimlerin ("gorseller") klipleri de hazırlanır (28 Kasım: yalnız üst düzey klipler hazırlanıyordu)
    plan = plan + [g for c in plan for g in c.get("gorseller", []) if isinstance(g, dict)]
    for c in plan:  # dikeyde klibin hangi yatay bölümü alınacak (0 sol, 0,5 orta, 1 sağ)
        if c.get("klip"):  # kz: yakınlaştırma (1 = yok), ky: yakınlaştırınca hangi dikey bölüm (0 üst, 0,5 orta, 1 alt)
            kx.setdefault(c["klip"], (c.get("kx", 0.5), max(1.0, c.get("kz", 1.0)), c.get("ky", 0.5), c.get("kt"), c.get("dolgu")))
    for ad in sorted(kx):
        hedef = gecici / f"klip_{ad}.mkv"  # 11 Ara: ham .rgb yerine kayıpsıza yakın sıkıştırılmış önbellek (kangal: 41 GB ham istiyordu, disk 5 GB)
        if not (klasor / "klipler" / f"{ad}.mp4").exists():
            print(f"UYARI: klipler/{ad}.mp4 yok, o çekimde görsel kullanılacak")
            continue
        if not hedef.exists():
            # kt: [bas, bit] sn — klibin yalnızca temiz aralığı kullanılır (denetçi ŞARTLI dediğinde)
            aralik = ["-ss", str(kx[ad][3][0]), "-to", str(kx[ad][3][1])] if kx[ad][3] else []
            if ad in gerek:  # yalnızca gereken süre (klip daha kısaysa ffmpeg klibin sonunda durur)
                sure = min(gerek[ad], kx[ad][3][1] - kx[ad][3][0]) if kx[ad][3] else gerek[ad]
                aralik = (["-ss", str(kx[ad][3][0])] if kx[ad][3] else []) + ["-t", f"{sure:.2f}"]
            kaynak_gen = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width",
                                             "-of", "csv=p=0", str(klasor / "klipler" / f"{ad}.mp4")],
                                            capture_output=True, text=True).stdout.strip() or G)
            keskin = ",unsharp=5:5:0.6:5:5:0.0" if kaynak_gen < 0.8 * min(G, Y) * 1.2 and kaynak_gen < 1000 else ""  # 720p (Wan) büyütülürken keskinleştir
            vf = (f"scale={round(G * kx[ad][1])}:{round(Y * kx[ad][1])}:force_original_aspect_ratio=increase:flags=lanczos,"
                  f"crop={G}:{Y}:(iw-{G})*{kx[ad][0]}:(ih-{Y})*{kx[ad][2]}{keskin},fps={KLIP_FPS}")
            if kx[ad][4]:  # 18 Ara (Melo 2.0): yatay kaynak kırpılmaz; kendi bulanık kopyası üst-alt dolgu olur.
                # kz: ön görüntünün genişliği G'nin kaç katı (1 = tam sığar), kx yatay bölüm, dolgu: ön görüntü merkezinin y oranı
                on_g = round(G * kx[ad][1] / 2) * 2
                yer = kx[ad][4] if isinstance(kx[ad][4], (int, float)) and not isinstance(kx[ad][4], bool) else 0.45
                vf = (f"split[a][b];[a]scale={G}:{Y}:force_original_aspect_ratio=increase,crop={G}:{Y},boxblur=30:3,"
                      f"eq=brightness=-0.08:saturation=1.1[z];[b]scale={on_g}:-2:flags=lanczos,crop={min(on_g, G)}:ih:(iw-ow)*{kx[ad][0]}:0[o];"
                      f"[z][o]overlay=(W-w)/2:'max(0,min(H-h,H*{yer}-h/2))'{keskin},fps={KLIP_FPS}")
            if KLIP_DOGRUDAN:  # 13 Ara: önbelleksiz; kare akışı kaynak mp4'ten doğrudan okunur (177 klipte önbellek ~3,5 GB istiyordu)
                kaynak = klasor / "klipler" / f"{ad}.mp4"
                uz = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(kaynak)],
                                          capture_output=True, text=True).stdout.strip() or 0)
                ss = float(aralik[aralik.index("-ss") + 1]) if "-ss" in aralik else 0.0
                t = float(aralik[aralik.index("-t") + 1]) if "-t" in aralik else (float(aralik[aralik.index("-to") + 1]) - ss if "-to" in aralik else uz - ss)
                (gecici / f"klip_{ad}.json").write_text(json.dumps({"girdi": str(kaynak), "aralik": aralik, "vf": vf,
                                                                    "kare": max(1, int(min(t, uz - ss) * KLIP_FPS))}))
                continue
            subprocess.run(["ffmpeg", "-v", "error", "-y", *aralik, "-i", str(klasor / "klipler" / f"{ad}.mp4"), "-an", "-vf", vf,
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-pix_fmt", "yuv444p", str(hedef)], check=True)


class KlipAkis:
    """11 Ara: önbellek klibini ffmpeg borusundan sırayla okur (diskte ham kare yok). Kareler hep ileri istenir;
    geri gidilirse akış baştan açılır. Son okunan kare tutulur (aynı kare tekrar istenince yeniden okunmaz)."""

    def __init__(self, yol: pathlib.Path):
        self.yol = yol
        self.dogrudan = json.loads(yol.read_text()) if yol.suffix == ".json" else None
        if self.dogrudan:
            self.kare_sayisi = self.dogrudan["kare"]
            self.ff, self.sira, self.son = None, -1, None
            return
        self.kare_sayisi = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets",
                                               "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(yol)],
                                              capture_output=True, text=True).stdout.strip() or 1)
        self.ff, self.sira, self.son = None, -1, None

    def _ac(self):
        if self.ff:
            self.ff.kill(); self.ff.wait()
        d = self.dogrudan
        girdi = [*d["aralik"], "-i", d["girdi"], "-an", "-vf", d["vf"]] if d else ["-i", str(self.yol)]
        self.ff = subprocess.Popen(["ffmpeg", "-v", "error", *girdi, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                   stdout=subprocess.PIPE, bufsize=G * Y * 3)
        self.sira, self.son = -1, None

    def kapat(self):
        if self.ff:
            self.ff.kill(); self.ff.wait(); self.ff = None

    def kare(self, i: int) -> np.ndarray:
        if self.ff is None or i < self.sira:
            self._ac()
        while self.sira < i:
            b = self.ff.stdout.read(G * Y * 3)
            if len(b) < G * Y * 3:
                break
            self.son, self.sira = np.frombuffer(b, dtype=np.uint8).reshape(Y, G, 3), self.sira + 1
        return self.son if self.son is not None else np.zeros((Y, G, 3), np.uint8)


class Sahne:
    """Bir video klasörünün tüm çizim verisi; her işçi süreç kendi kopyasını kurar."""

    def __init__(self, klasor: pathlib.Path):
        self.klasor = klasor
        self.cumleler, self.toplam, self.kayit, self.senaryo = cizelge(klasor)
        self.plan = cekimleri_kur(klasor, self.cumleler, self.toplam)
        self.alt = altyazilar(self.cumleler)
        _m2 = (self.senaryo.get("melo") or {}).get("surum") == 2  # 18 Ara: Melo ekranda 1–2 kelime gösteriyor
        self.kelime = kelime_altyazilari(self.cumleler, *((2, 13) if _m2 else ())) if DIKEY and self.senaryo.get("altyazi_stili") in ("kelime", "zack") else None  # zack: 1 Ara, vurgusuz beyaz
        _duz = [c for s in self.senaryo.get("sahneler", []) for c in s.get("cumleler", [])]
        def _gzaman(gr, cz):  # 3 Ara (z8): "gecikme" verilirse grafik cümle başından o kadar sonra girer ve cümle bitişiyle kesilmez (sondaki espri karesi)
            if "gecikme" in gr:
                b = cz["bas"] + gr["gecikme"]
                return b, b + gr.get("sure", 1.0)
            return cz["bas"] + 0.15, min(cz["bit"], cz["bas"] + 0.15 + gr.get("sure", 99))
        self.grafikler = [dict(_duz[i]["grafik"], bas=_gzaman(_duz[i]["grafik"], cz)[0], bit=_gzaman(_duz[i]["grafik"], cz)[1]) for i, cz in enumerate(self.cumleler)
                          if i < len(_duz) and _duz[i].get("grafik")]  # 1 Ara: Zack tarzı ekran grafikleri
        for gc in self.grafikler:
            gc.setdefault("renk", "krom")
        self.kare_sayisi = int(self.toplam * FPS)
        self._gorsel, self._kat, self._klip = {}, {}, {}
        self.sabit = sabit_katman()
        if self.senaryo.get("altyazi_stili") == "zack" or (self.senaryo.get("melo") or {}).get("surum") == 2:  # 1 Ara: Zack; 18 Ara: Melo'da da köşe karartması yok (52 kare incelendi)
            self.sabit = Image.new("RGBA", (G, Y), (0, 0, 0, 0))
        if self.senaryo.get("filigran") and not DIKEY:  # 13 Ara: Paleoz birebir — sağ altta küçük kanal imzası (onlarda "PALEOZ")
            self.sabit = self.sabit.copy()
            _d = ImageDraw.Draw(self.sabit)
            _f = ImageFont.truetype(YAZI_KALIN, 30)
            _d.text((G - 48, Y - 40), self.senaryo["filigran"], font=_f, fill=(232, 190, 90, 150), anchor="rs")
        # 15 Ara (vidIQ rakip izleme, FAUNABLINK Kongo 4:04): video ortasında sağ üst köşede sessiz "ABONE OL" düğmesi.
        # senaryo.json > "abone_dugmesi": [cümle no, ...] → o cümle başladıktan 0,5 sn sonra 4 sn görünür. Sözlü çağrı kuralı değişmez.
        self.abone = []
        if self.senaryo.get("abone_dugmesi") and not DIKEY:
            for i in self.senaryo["abone_dugmesi"]:
                if i < len(self.cumleler):
                    self.abone.append(self.cumleler[i]["bas"] + 0.5)
            if self.abone:
                fa = ImageFont.truetype(YAZI_KALIN, 38)
                gen = int(fa.getlength("ABONE OL")) + 120
                self.abone_kat = Image.new("RGBA", (gen + 12, 96), (0, 0, 0, 0))
                _d = ImageDraw.Draw(self.abone_kat)
                _d.rounded_rectangle((6, 10, gen + 6, 86), radius=38, fill=(0, 0, 0, 90))
                _d.rounded_rectangle((2, 4, gen + 2, 80), radius=38, fill=(214, 32, 39, 240))
                _d.polygon([(38, 26), (38, 58), (66, 42)], fill=(255, 255, 255, 255))  # oynat üçgeni
                _d.text((84, 42), "ABONE OL", font=fa, fill=(255, 255, 255, 255), anchor="lm")
        self.siyah = Image.new("RGB", (G, Y), (0, 0, 0))
        # 17.12.2026: Melo biso tarzı katmanlar (melo.py): turuncu BÜYÜK altyazı, kanal imzası, ilk karede ok, ortada ABONE/beğeni/kalp
        self.melo = self.senaryo.get("melo") if DIKEY else None
        self.melo_cta = None
        if self.melo and self.melo.get("cta"):
            import melo as _melo
            _c = [self.cumleler[i] for i in self.melo["cta"] if i < len(self.cumleler)]
            if _c:
                self.melo_cta = _melo.Cta(_c[0]["bas"], _c[-1]["bit"], YAZI_KALIN, G, Y)
        self.melo_ikon = None
        if self.melo and (self.melo.get("ikonlar") or self.melo.get("son")):  # 18 Ara: Melo 2.0 şaka ikonları + sonda beğeni şakası
            import melo as _melo
            self.melo_ikon = _melo.Ikonlar(self.melo.get("ikonlar"), self.melo.get("son"), self.cumleler, G, Y)
        self.f_alt =ImageFont.truetype(YAZI_KALIN if DIKEY else YAZI, 66 if DIKEY else 50)
        self.f_kelime = ImageFont.truetype(YAZI_KALIN, 132 if self.senaryo.get("altyazi_stili") == "zack" else 112)
        _m = self.senaryo.get("melo") or {}
        if DIKEY and _m.get("surum") == 2:  # 18 Ara: Melo altyazısı küçük, yuvarlak kalın yazı (Baloo 2, OFL)
            self.f_kelime = ImageFont.truetype(str(KOK / "fonts" / "Baloo2-ExtraBold.ttf"), int(_m.get("yazi_boy", 84)))
        self.ust = None
        if DIKEY and self.senaryo.get("ust_yazi"):
            f = ImageFont.truetype(YAZI_KALIN, 104)
            while max(f.getlength(x) for x in self.senaryo["ust_yazi"]) > G - 120 and f.size > 60:
                f = ImageFont.truetype(YAZI_KALIN, f.size - 4)
            satirlar = [yazi_katmani([x], f, (255, 255, 255) if i % 2 == 0 else (250, 204, 72), 7)
                        for i, x in enumerate(self.senaryo["ust_yazi"])]
            self.ust = Image.new("RGBA", (G, sum(k.height for k in satirlar) + 10), (0, 0, 0, 0))
            y = 0
            for k in satirlar:
                self.ust.alpha_composite(k, ((G - k.width) // 2, y))
                y += k.height - 30

        # Kanca kapağı (30 Kasım, rakip analizi: ilk kare kapak resmi gibi olmalı). senaryo.json > "kanca": ["ÜST", "ALT"]
        # İlk KANCA_SURE saniye ekranın üst üçte birini dev, konturlu, renkli yazı kaplar; sonra solup sabit üst yazıya döner.
        self.kanca = None
        if DIKEY and self.senaryo.get("kanca"):
            f = ImageFont.truetype(YAZI_KALIN, int(self.senaryo.get("kanca_punto", 170)))  # 9 Ara: senaryo "kanca_punto" ile küçültülebilir (2 satırda kalsın, saça değmesin)
            kelimeler = " ".join(self.senaryo["kanca"]).split()
            PAY = 150  # 3 Ara (z8): açılış vuruşu ilk 0,4 sn %7 büyütür; uzun kanca kelimesi (HAPŞIRIĞINI) kenardan taşıyordu
            while max(f.getlength(k) for k in kelimeler) > G - PAY and f.size > 96:
                f = ImageFont.truetype(YAZI_KALIN, f.size - 6)
            def kir(font):  # satırları genişliğe göre yeniden kır
                sat, s = [], ""
                for k in kelimeler:
                    aday = (s + " " + k).strip()
                    if font.getlength(aday) <= G - PAY:
                        s = aday
                    else:
                        sat.append(s)
                        s = k
                return [x for x in sat + [s] if x]
            satirlar_k = kir(f)
            while len(satirlar_k) > 3 and f.size > 110:  # en çok 3 satır: hayvanın gözü yazının altında kalsın
                f = ImageFont.truetype(YAZI_KALIN, f.size - 8)
                satirlar_k = kir(f)
            if self.senaryo.get("kanca_punto") and all(f.getlength(x) <= G - PAY for x in self.senaryo["kanca"]):
                satirlar_k = list(self.senaryo["kanca"])  # 9 Ara: punto verilince satırlar kapakla aynı kırılır
            renkler = [(255, 255, 255), (255, 214, 64), (255, 72, 56), (255, 255, 255)]
            katlar = [yazi_katmani([x], f, renkler[i % 4], 12) for i, x in enumerate(satirlar_k)]
            UST = 70  # 8 Ara (ZK7 kalite kontrol): bant ekranın en üstünden başlasın; açılış vuruşunda üstte açık şerit kalıyordu
            yuk = sum(k.height for k in katlar) - 34 * (len(katlar) - 1) + 60 + UST
            self.kanca = Image.new("RGBA", (G, yuk), (0, 0, 0, 0))
            # okunurluk için üstten aşağı kararan yumuşak bant
            bant = Image.new("L", (1, yuk))
            for yy in range(yuk):
                bant.putpixel((0, yy), int(150 * (1 - yy / yuk) ** 0.8))
            self.kanca.paste(Image.new("RGBA", (G, yuk), (0, 0, 0, 255)), (0, 0), bant.resize((G, yuk)))
            y = 20 + UST
            for k in katlar:
                self.kanca.alpha_composite(k, ((G - k.width) // 2, y))
                y += k.height - 34

    def gorsel(self, c):
        anahtar = (c["gorsel"], c.get("kip"))
        if anahtar not in self._gorsel:
            yol = next((self.klasor / "gorseller").glob(c["gorsel"] + ".*"), None)
            if yol is None:  # StopIteration işçi süreçte sessizce yutuluyor ve video yarıda kesiliyordu (28 Kasım)
                raise FileNotFoundError(f"görsel yok: {c['gorsel']}")
            g = Image.open(yol).convert("RGB")
            if c.get("kip") == "ust_kart":  # 12 Ara: grafik kartı küçülüp üste çıkar; alt şerit altyazıya kalır (rakam kesilmez, altyazı etikete binmez)
                arka = g.crop((0, 0, 1, g.height)).resize(g.size)
                k = g.resize((round(g.width * 0.84), round(g.height * 0.84)), Image.LANCZOS)
                m = Image.new("L", k.size, 0)
                ImageDraw.Draw(m).rectangle((24, 24, k.width - 25, k.height - 25), fill=255)
                arka.paste(k, ((g.width - k.width) // 2, 0), m.filter(ImageFilter.GaussianBlur(12)))
                g = arka
            self._gorsel[anahtar] = sigdir_tuvali(g) if c.get("kip") == "sigdir" else g
        return self._gorsel[anahtar]

    def derinlik(self, c):
        """Fotoğrafın derinlik haritası (NN/derinlik/ad.png) ya da None."""
        ad = c["gorsel"]
        if not hasattr(self, "_derinlik"):
            self._derinlik = {}
        if ad not in self._derinlik:
            yol = self.klasor / "derinlik" / f"{ad}.png"
            if yol.exists() and not c.get("kip"):
                import paralaks
                self._derinlik[ad] = paralaks.oku(yol)
            else:
                self._derinlik[ad] = None
        return self._derinlik[ad]

    def katman(self, anahtar, uret):
        if anahtar not in self._kat:
            self._kat[anahtar] = uret()
        return self._kat[anahtar]

    def klip_kare(self, c, t):
        """Klipli çekimde t anındaki kare. Klip çekimden kısaysa çekime yayılacak kadar yavaşlatılır."""
        ad = c["klip"]
        if ad not in self._klip:
            if len(self._klip) >= 3:  # açık ffmpeg sayısını sınırla: en eski akışı kapat
                eski = next(iter(self._klip)); self._klip.pop(eski).kapat()
            j = self.klasor / "_gecici" / f"klip_{ad}.json"
            self._klip[ad] = KlipAkis(j if j.exists() else self.klasor / "_gecici" / f"klip_{ad}.mkv")
        akis = self._klip[ad]
        uzunluk, sure = akis.kare_sayisi / KLIP_FPS, c["bit"] - c["bas"]
        hiz = min(1.0, uzunluk / sure)
        i = min(int((t - c["bas"]) * KLIP_FPS * hiz + 0.01), akis.kare_sayisi - 1)
        return Image.fromarray(akis.kare(max(i, 0)))

    def kamera(self, c, t):
        """t anında c çekiminin görüntüsü (kamera hareketi uygulanmış, 1920x1080)."""
        if c.get("klip") and any((self.klasor / "_gecici" / f"klip_{c['klip']}.{u}").exists() for u in ("mkv", "json")):
            kare = self.klip_kare(c, t)
            if c.get("zoom"):  # 18 Ara (Melo 2.0): klipte hafif yakınlaşma [başta, sonda], 1 = yok
                p = min(max((t - c["bas"]) / max(c["bit"] - c["bas"], 0.01), 0.0), 1.0)
                z = c["zoom"][0] + (c["zoom"][1] - c["zoom"][0]) * p
                if z > 1.001:
                    gen, yuk = G / z, Y / z
                    kare = kare.resize((G, Y), Image.BICUBIC, box=((G - gen) / 2, (Y - yuk) / 2, (G + gen) / 2, (Y + yuk) / 2))
            return Image.blend(kare, self.siyah, c["karart"]) if c.get("karart") else kare
        g = self.gorsel(c)
        p = (t - c["bas"]) / (c["bit"] - c["bas"])
        p = p * p * (3 - 2 * p)  # yumuşak başlayıp yumuşak biten kamera hareketi
        cx, cy, w = (a + (b - a) * p for a, b in zip(c.get("a", [0.5, 0.5, 1.0]), c.get("b", [0.5, 0.5, 0.85])))
        oran = G / Y  # yatayda 16:9, dikeyde 9:16 kesit; w en büyük kesitin oranı
        gen = min(w, 1.0) * min(g.width, g.height * oran)
        yuk = gen / oran
        x0 = min(max(cx * g.width - gen / 2, 0), g.width - gen)
        y0 = min(max(cy * g.height - yuk / 2, 0), g.height - yuk)
        d = self.derinlik(c)
        if d is not None:  # 29.12.2026: derinlik haritası varsa ön ve arka plan ayrı kayar
            import paralaks
            kare = paralaks.kare(g, d, (x0, y0, x0 + gen, y0 + yuk), p, paralaks.yon(c["gorsel"]), G, Y)
        else:
            kare = g.resize((G, Y), Image.BICUBIC, box=(x0, y0, x0 + gen, y0 + yuk))
        if c.get("karart"):
            kare = Image.blend(kare, self.siyah, c["karart"])
        return kare

    def kare(self, n: int) -> Image.Image:
        t = n / FPS
        k = next((i for i, c in enumerate(self.plan) if t < c["bit"]), len(self.plan) - 1)
        c = self.plan[k]
        kare = self.kamera(c, t)
        if k > 0 and t - c["bas"] < GECIS and not c.get("kesme"):  # önceki çekimden yumuşak geçiş (hızlı kurguda sert kesme)
            kare = Image.blend(self.kamera(self.plan[k - 1], t), kare, (t - c["bas"]) / GECIS)
        kare.paste(self.sabit, (0, 0), self.sabit)

        gir = min((t - c["bas"]) / 0.5, 1.0)
        cik = min((c["bit"] - t) / 0.4, 1.0) if k < len(self.plan) - 1 else 1.0
        if c.get("etiket"):
            kat = soluk(self.katman(("e", c["etiket"]), lambda: etiket_katmani(c["etiket"])), max(min(gir, cik), 0))
            # 29.12.2026: "etiket_xy" verilirse etiket orada çizilir (grafik kartının üstüne binmesin)
            kare.paste(kat, tuple(c["etiket_xy"]) if c.get("etiket_xy") else (60, 420) if DIKEY else (70, 64), kat)
        if c.get("baslik"):
            b = c["baslik"]
            buyuk = self.katman(("b", b["buyuk"]), lambda: yazi_katmani(
                [b["buyuk"]], ImageFont.truetype(YAZI_KALIN, 150 if len(b["buyuk"]) < 14 else 104), (244, 206, 106), 6))
            kucuk = self.katman(("k", b["kucuk"]), lambda: yazi_katmani(
                [b["kucuk"]], ImageFont.truetype(YAZI, 54 if len(b["kucuk"]) < 30 else 42), (240, 234, 222), 3))
            oran = max(min(min((t - c["bas"] - 0.3) / 0.7, 1.0), cik), 0)
            by = 760 if DIKEY else 330
            for kat, y in ((buyuk, by), (kucuk, by + buyuk.height + 6)):
                kat = soluk(kat, oran)
                kare.paste(kat, ((G - kat.width) // 2, y), kat)

        kanca_oran = 0.0
        if self.kanca is not None:
            kanca_oran = 1.0 if t < KANCA_SURE else max(1.0 - (t - KANCA_SURE) / 0.3, 0.0)
            if kanca_oran > 0:
                kat = soluk(self.kanca, kanca_oran) if kanca_oran < 1 else self.kanca
                kare.paste(kat, (0, 0), kat)
        if self.ust is not None and kanca_oran < 1:
            kat = soluk(self.ust, 1 - kanca_oran) if kanca_oran > 0 else self.ust
            kare.paste(kat, (0, 130), kat)
        for gc in self.grafikler:  # 1 Ara: Zack tarzı ekran grafikleri (cümle boyunca, zıplayarak girer)
            if gc["bas"] <= t < gc["bit"]:
                gk = self.katman(("g", gc["metin"], gc["renk"], gc.get("isaret")), lambda: grafik_katmani(gc["metin"], gc["renk"], gc.get("isaret")))
                p = min((t - gc["bas"]) / 0.22, 1.0)
                olcek = 0.55 + 0.55 * p if p < 1 else 1.0 + 0.06 * max(0.0, 1 - (t - gc["bas"] - 0.22) / 0.15)
                olcek *= gc.get("olcek", 1.0)
                kat = gk.resize((max(int(gk.width * olcek), 1), max(int(gk.height * olcek), 1)))
                cik_g = min((gc["bit"] - t) / 0.2, 1.0)
                if cik_g < 1:
                    kat = soluk(kat, max(cik_g, 0))
                kare.paste(kat, ((G - kat.width) // 2, int(Y * gc.get("y", 0.30)) - kat.height // 2), kat)
        for ab in self.abone:  # 15 Ara: sağ üstten kayarak girer, 4 sn kalır, solup çıkar
            if ab <= t < ab + 4.0:
                p = min((t - ab) / 0.35, 1.0)
                p = 1 - (1 - p) ** 3
                kat = self.abone_kat if t < ab + 3.7 else soluk(self.abone_kat, max((ab + 4.0 - t) / 0.3, 0))
                x = int(G - 60 - kat.width * p + (1 - p) * 60)
                kare.paste(kat, (x, 56), kat)
        if DIKEY and self.senaryo.get("son_soru") and t >= self.toplam - float(self.senaryo.get("son_soru_sn", 1.2)):  # 10 Ara: son saniyede yalnız ekran yazısı soru (seste yok)
            kat = self.katman(("soru", self.senaryo["son_soru"]), lambda: yazi_katmani(satirla(self.senaryo["son_soru"], ImageFont.truetype(YAZI_KALIN, 96), G - 160), ImageFont.truetype(YAZI_KALIN, 96), (255, 214, 64), 10))
            kare.paste(kat, ((G - kat.width) // 2, int(Y * float(self.senaryo.get("son_soru_y", 0.16)))), kat)  # 14 Ara: son_soru_y (saça değmesin)
        if self.melo:
            import melo as _melo
            ok = self.melo.get("ok")
            if ok and t < float(ok.get("sure", 2.5)):
                _melo.ok_ciz(kare, ok["uc"], ok["kuyruk"], t, G, Y, ok.get("renk", "kirmizi"))
            if self.melo_cta is not None:
                self.melo_cta.ciz(kare, t)
            if self.melo_ikon is not None:
                self.melo_ikon.ciz(kare, t)
            if self.melo.get("imza"):
                kat = self.katman(("imza", self.melo["imza"]), lambda: _melo.imza_katmani(self.melo["imza"], YAZI_KALIN))
                kare.paste(kat, ((G - kat.width) // 2, int(Y * (self.senaryo.get("altyazi_y", 0.64) + 0.075))), kat)
        if self.kelime is not None:
            g = next((g for g in self.kelime if g[0][1] <= t < g[-1][2]), None)
            if g and t < float(self.senaryo.get("altyazi_ilk_gizle", 0)):  # 27.12: kelime altyazısında da ilk sn'lerde tek yazı (5b-3)
                g = None
            if g:
                aktif = next((i for i, z in enumerate(g) if z[1] <= t < z[2]), len(g) - 1)
                metin = tuple(z[0] for z in g)
                f = self.f_kelime
                while sum(f.getlength(x) for x in metin) + f.getlength(" ") * (len(metin) - 1) > G - 140 and f.size > 60:
                    f = ImageFont.truetype(f.path, f.size - 6)
                if self.senaryo.get("altyazi_stili") == "zack" and not self.senaryo.get("kelime_vurgu"):  # Zack tarzı: konuşulan kelime renklenmez, hepsi beyaz, kalın kontur
                    aktif = -1  # 10.12.2026 Avlu: senaryo "kelime_vurgu": true → konuşulan kelime sarı (rakip döküm kuralı 3)
                    vur = {v.lower() for v in self.senaryo.get("vurgu_kelimeler", [])}  # 10 Ara (ZK): anahtar kelimeler sarı
                    if vur:
                        aktif = frozenset(i for i, w in enumerate(metin) if w.lower().strip(".,;:?!'\"") in vur)
                kk = 10 if (isinstance(aktif, frozenset) or aktif < 0) else 8
                if self.melo and self.melo.get("altyazi"):
                    import melo as _melo
                    _s2 = self.melo.get("surum") == 2
                    kat = self.katman(("km", metin, aktif, f.size), lambda: _melo.altyazi_katmani(list(metin), aktif, f, kontur=7 if _s2 else 10, beyaz=_s2, renk=tuple(self.melo.get("vurgu_renk", (255, 214, 40)))))
                else:
                    kat = self.katman(("k", metin, aktif, f.size), lambda: kelime_katmani(list(metin), aktif, f, kontur=kk))
                kare.paste(kat, ((G - kat.width) // 2, int(Y * self.senaryo.get("altyazi_y", 0.64)) - kat.height // 2), kat)
            return kare
        a = next((a for a in self.alt if a["bas"] <= t < a["bit"]), None)
        gizle = self.senaryo.get("altyazi_gizle")  # 15.12.2026: kendi yazısı olan kart/haritada altyazı kartın etiketini örtmesin
        if a and DIKEY and t < float(self.senaryo.get("altyazi_ilk_gizle", 0)):  # 25.12: Shorts 5b, ilk 2 sn yalnız üst yazı
            a = None
        if a and gizle and not DIKEY:
            c = next((c for c in self.plan if c["bas"] <= t < c["bit"]), None)
            if c and (c.get("klip") in gizle or c.get("gorsel") in gizle):
                a = None
        if a:
            if DIKEY:  # Shorts'ta altyazı ortanın biraz altında; alttaki düğme ve açıklama alanına girmez
                kat = self.katman(("a", a["yazi"]), lambda: yazi_katmani(satirla(a["yazi"], self.f_alt, (G - 80) / 0.62), self.f_alt, kontur=6))
                # 0,72: yüzlere yer kalsın (dört videoda altyazı burna bindi); YouTube'un alt bilgi alanı ~0,80'den başlar
                kare.paste(kat, ((G - kat.width) // 2, int(Y * self.senaryo.get("altyazi_y", 0.72)) - kat.height // 2), kat)
            else:
                kat = self.katman(("a", a["yazi"]), lambda: yazi_katmani(satirla(a["yazi"], self.f_alt, G - 300), self.f_alt))
                kare.paste(kat, ((G - kat.width) // 2, Y - 78 - kat.height), kat)
        return kare


# ---------------------------------------------------------------- çıktı
def parca_uret(gorev):
    klasor, bas, bit, yol = gorev
    sahne = Sahne(klasor)
    ff = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{G}x{Y}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-threads", "2", str(yol)],
        stdin=subprocess.PIPE)
    for n in range(bas, bit):
        ff.stdin.write(sahne.kare(n).tobytes())
    ff.stdin.close()
    assert ff.wait() == 0
    return yol


def onizleme(sahne: Sahne, yol: pathlib.Path):
    """Her çekimin ortasından bir kare alıp tek sayfada toplar."""
    kg, ky = (270, 480) if DIKEY else (480, 270)
    kareler = [sahne.kare(int((c["bas"] + c["bit"]) / 2 * FPS)).resize((kg, ky), Image.BICUBIC) for c in sahne.plan]
    sutun = 6 if DIKEY else 4
    sayfa = Image.new("RGB", (sutun * kg, -(-len(kareler) // sutun) * ky), (20, 20, 20))
    for i, k in enumerate(kareler):
        sayfa.paste(k, (i % sutun * kg, i // sutun * ky))
    sayfa.save(yol, quality=85)


def kapak(sahne: Sahne, yol: pathlib.Path, k=None):
    """YouTube küçük resmi (1280x720), senaryo.json'daki "kapak" alanından:
    {"gorsel": "kapak", "buyuk": ["YILAN", "DEĞİL!"], "kucuk": "Sağır da değil", "konum": "sol"}"""
    k = k or sahne.senaryo["kapak"]
    g = Image.open(next((sahne.klasor / "gorseller").glob(k["gorsel"] + ".*"))).convert("RGB")
    olcek = max(1280 / g.width, 720 / g.height)
    g = g.resize((round(g.width * olcek), round(g.height * olcek)), Image.LANCZOS)
    kare = g.crop(((g.width - 1280) // 2, (g.height - 720) // 2, (g.width - 1280) // 2 + 1280, (g.height - 720) // 2 + 720))
    sol = k.get("konum", "sol") == "sol"
    yy, xx = np.mgrid[0:720, 0:1280].astype(np.float32)
    uzaklik = xx if sol else 1280 - xx
    golge = np.zeros((720, 1280, 4), dtype=np.uint8)
    golge[..., 3] = (np.clip(1 - uzaklik / 820, 0, 1) ** 0.9 * 200).astype(np.uint8)
    golge = Image.fromarray(golge, "RGBA")
    if k.get("golge", True):  # 12 Ara: yazı üstteki siyah banttaysa hayvanı karartma
        kare.paste(golge, (0, 0), golge)
    ciz = ImageDraw.Draw(kare)
    buyuk = ImageFont.truetype(YAZI_KALIN, 150)
    while max(buyuk.getlength(s) for s in k["buyuk"]) > k.get("genislik", 580) and buyuk.size > 80:
        buyuk = ImageFont.truetype(YAZI_KALIN, buyuk.size - 6)
    kucuk = ImageFont.truetype(YAZI_KALIN, 58)
    while k.get("kucuk") and kucuk.getlength(k["kucuk"]) + 44 > k.get("genislik", 580) + 60 and kucuk.size > 40:
        kucuk = ImageFont.truetype(YAZI_KALIN, kucuk.size - 2)  # alt etiket de hayvanın üstüne taşmasın
    renkler = [(255, 255, 255), (250, 204, 72)]
    # "y": yazı bloğunun dikey merkezi (varsayılan 360); hayvan ortadaysa yazı üste/alta alınabilir (28 Kas, kış kapak C)
    y = k.get("y", 360) - (len(k["buyuk"]) * buyuk.size * 1.02 + (kucuk.size + 24 if k.get("kucuk") else 0)) / 2
    for i, satir in enumerate(k["buyuk"]):
        x = 56 if sol else 1280 - 56 - buyuk.getlength(satir)
        ciz.text((x, y), satir, font=buyuk, fill=renkler[i % 2], stroke_width=8, stroke_fill=(0, 0, 0))
        y += buyuk.size * 1.02
    if k.get("kucuk"):
        gen = kucuk.getlength(k["kucuk"]) + 44
        x = 56 if sol else 1280 - 56 - gen
        ciz.rounded_rectangle((x, y + 20, x + gen, y + 24 + kucuk.size + 18), radius=14, fill=(196, 52, 38))
        ciz.text((x + 22, y + 24), k["kucuk"], font=kucuk, fill=(255, 255, 255))
    kare.save(yol, quality=92)


def ses_yuksekligi_duzelt(video: pathlib.Path, hedef=-14.0, tepe=-2.5):
    """Tek geçişli loudnorm hedefin altında kalabiliyor; ölçüp farkı kazançla kapatır, tepeleri sınırlar (görüntüye dokunmaz)."""
    def olc(yol):
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(yol), "-af", "ebur128=peak=true", "-f", "null", "-"],
                           capture_output=True, text=True)
        ozet = r.stderr[r.stderr.rfind("Summary:"):]
        import re as _re
        return (float(_re.search(r"I:\s+(-?[\d.]+) LUFS", ozet).group(1)),
                float(_re.search(r"Peak:\s+(-?[\d.]+) dBFS", ozet).group(1)))
    for _ in range(3):
        olculen, gercek_tepe = olc(video)
        fark = hedef - olculen
        # Kabul aralığı -16..-13 LUFS. Deney (16 Kasım 2026): tek geçiş -15,7 LUFS verip konuşmayı birebir korurken,
        # -14'e zorlamak için eklenen kazanç + sınırlayıcı + ikinci AAC kodlaması konuşma netliğini bozdu ("sağır"→"sahar").
        # YouTube kısık videoları yükseltmez, yalnızca yüksekleri kısar; 1-2 dB kısık olmak netlik kaybından iyidir.
        if -16.0 <= olculen <= -13.0 and gercek_tepe <= -1.0:
            return
        gecici = video.with_name("_ses_duzelt.mp4")
        sinir = 10 ** (tepe / 20)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-map", "0:v", "-map", "0:a", "-c:v", "copy",
                        "-af", f"volume={fark:.2f}dB,alimiter=limit={sinir:.4f}:level=disabled:attack=5:release=50,aresample=48000",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(gecici)], check=True)
        gecici.replace(video)


def kapaklari_yaz(senaryo, klasor):
    """A (kapak.jpg) ve "Test ve karşılaştır" için B, C seçenekleri (kapak_B.jpg, kapak_C.jpg)."""
    import types
    sahne = types.SimpleNamespace(senaryo=senaryo, klasor=klasor)
    kapak(sahne, klasor / "kapak.jpg")
    for harf, alt in zip("BC", senaryo.get("kapak_alternatifler", [])):
        kapak(sahne, klasor / f"kapak_{harf}.jpg", {**senaryo["kapak"], **alt})


def main():
    klasor = KOK / sys.argv[1]
    senaryo_ham = json.loads((klasor / "senaryo.json").read_text(encoding="utf-8"))
    bicim_ayarla(senaryo_ham)
    if "--kapak" in sys.argv:
        kapaklari_yaz(senaryo_ham, klasor)
        print("küçük resimler yazıldı:", ", ".join(p.name for p in sorted(klasor.glob("kapak*.jpg"))))
        return
    if "--ses-duzelt" in sys.argv:  # yalnızca bitmiş videonun ses yüksekliğini düzelt
        ses_yuksekligi_duzelt(klasor / "video.mp4")
        return
    sahne = Sahne(klasor)
    klipleri_hazirla(klasor, sahne.plan)
    if "--onizleme" in sys.argv:
        onizleme(sahne, klasor / "onizleme.jpg")
        shutil.rmtree(klasor / "_gecici", ignore_errors=True)  # dikey klip önbelleği klip başına ~900 MB; diski doldurmasın
        return
    eksik = [i for i in range(len(sahne.cumleler)) if not list((klasor / "ses").glob(f"{i:03d}.*"))]
    assert not eksik, f"ses dosyası eksik cümleler: {eksik}"

    gecici = klasor / "_gecici"
    srt_yaz(sahne.alt, klasor / "altyazi.srt")
    if sahne.senaryo.get("kapak") and not DIKEY and not sahne.senaryo["kapak"].get("hazir"):  # 13 Ara: elle yapılmış kapak (kapak_paleoz.py) ezilmesin
        kapaklari_yaz(sahne.senaryo, klasor)
    yukleme_yaz(sahne.senaryo, sahne.cumleler, klasor / "yukleme.txt")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", str(gecici / "ses.wav")],
                   input=sahne.kayit.tobytes(), check=True)

    isci = 4
    sinir = [sahne.kare_sayisi * i // isci for i in range(isci + 1)]
    gorevler = [(klasor, sinir[i], sinir[i + 1], gecici / f"p{i}.mp4") for i in range(isci)]
    with mp.Pool(isci) as havuz:
        parcalar = havuz.map(parca_uret, gorevler)
    for f in gecici.glob("klip_*.mkv"):  # kareler işlendi; birleştirmeden önce diski boşalt (uzun videoda ~8 GB)
        f.unlink()
    (gecici / "liste.txt").write_text("".join(f"file '{p.name}'\n" for p in parcalar))
    amb = sahne.senaryo.get("ambiyans")
    girdiler, filtre = ["-i", str(gecici / "ses.wav")], "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]"
    if amb:
        dikey_kisa = bool(sahne.senaryo.get("dikey"))  # 26.12 KK tur 6: Shorts döngüsünde altlık başta/sonda kısılmasın
        son = sahne.toplam - (0.4 if dikey_kisa else 3)
        solma = f"afade=t=in:d=0.2,afade=t=out:st={son:.2f}:d=0.4" if dikey_kisa else f"afade=t=in:d=2,afade=t=out:st={son:.2f}:d=3"
        girdiler += ["-stream_loop", "-1", "-i", str((klasor / amb["dosya"]).resolve())]
        # Anlatıcı konuşurken doğa sesi otomatik kısılır (ducking); yalnızca duraklarda, girişte ve kapanışta duyulur.
        # Deney (16 Kasım 2026): sabit seviyedeki kuş sesi, konuşma tanımada "sağır"ı "sahar" yaptırıyordu.
        filtre = ("[1:a]aresample=48000,aformat=channel_layouts=mono,asplit=2[ses][yan];"
                  f"[2:a]aresample=48000,aformat=channel_layouts=mono,highpass=f=120,volume={amb.get('seviye', 0.07)},"
                  f"{solma}[amb0];"
                  f"[amb0][yan]sidechaincompress=threshold={amb.get('esik', 0.003)}:ratio={amb.get('oran', 20)}:attack=5:release=600:makeup=1[amb];"  # 25.12: esik/oran senaryodan (Gustave: müzik konuşma altında da hafif duyulsun)
                  
                  "[ses][amb]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(gecici / "liste.txt"), *girdiler,
         "-filter_complex", filtre, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", str(klasor / "video.mp4")], check=True)
    ses_yuksekligi_duzelt(klasor / "video.mp4")
    # 3 Ara (Tezgâh oturumu hata bildirimi): yeni kurgu yazıldı → eski efektsiz kopya geçersiz;
    # silinmezse efekt_ekle.py eski kurgunun üstüne efekt ekleyip yeni kurguyu yok sayar.
    (klasor / "video_efektsiz.mp4").unlink(missing_ok=True)
    sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(klasor / "video.mp4")], capture_output=True, text=True).stdout or 0)
    assert abs(sure - sahne.toplam) < 1.0, f"video {sure:.1f} sn, plan {sahne.toplam:.1f} sn: bir parça eksik (28 Kasım dersi)"
    if "--gecici-tut" in sys.argv:  # hata ayıklama: ara parçaları bırak
        return
    for d in gecici.iterdir():
        d.unlink()
    gecici.rmdir()
    print(f"Hazır: {klasor / 'video.mp4'}  ({sahne.toplam:.0f} sn)")


if __name__ == "__main__":
    main()
