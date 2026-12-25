"""Gustave kurgusu (25.12.2026): Veo + Pexels görüntülerini parçalara böler, rakam kartlarını (ust_kart) basar,
cekimler.json'u cümle haritasından kurar. Ücretsiz.

Kullanım:  python3 kurgu_kur.py [parca] [kart] [plan]   (hiçbiri verilmezse üçü de)
- parca: footage/px/*.mp4 ve veo/*.mp4 → klipler/<ad>.mp4 (1920x1080, sessiz, ≈4 sn)
- kart : grafik_anim.ust_kart ile rakam kartları → klipler/gr_cNN.mp4
- plan : HARITA'dan cekimler.json (kategori harfleri sırayla sıradaki kullanılmamış parçayı alır)
"""
import json
import pathlib
import shutil
import subprocess
import sys

K = pathlib.Path(__file__).parent
KL = K / "klipler"
PX = K / "footage" / "px"
VEO = K / "veo"
sys.path.insert(0, str(K.parent))

# Veo parçaları: ad → (kaynak, bas, bit, kırpma)
VEO_PARCA = {
    "kafes_a": ("kafes", 0, 3), "kafes_b": ("kafes", 3, 6),
    "dev_a": ("dev", 0, 3), "dev_b": ("dev", 3, 6),
    "koy": ("koyluler", 0, 6, "crop=iw*0.6:ih*0.6:iw*0.22:0"),  # alttaki bozuk timsah başları dışarıda
    "irmak_a": ("irmak", 0, 3), "irmak_b": ("irmak", 3, 6),
    "fener_a": ("fener", 0, 3), "fener_b": ("fener", 3, 6),
    "gozler_a": ("gozler", 0, 3), "gozler_b": ("gozler", 3, 6),
    "firlama_a": ("firlama", 0, 2.6, "crop=1486:836:217:122"),  # 25.12 KK tur 2: 2,6 sn sonrası timsah küçülüp yok oluyor; firlama_b çıktı
    "sualti": ("sualti", 1.0, 3.0),
    # 25.12 KK tur 3 plan tekrarı: aynı kaynaklardan aynalı ve yakın kadraj ikinci parçalar
    "irmak_d": ("irmak", 3.5, 6.5, "hflip,crop=iw*0.75:ih*0.75:iw*0.2:ih*0.15"), "gozler_d": ("gozler", 3.5, 6.5, "hflip,crop=iw*0.75:ih*0.75:iw*0.05:ih*0.15"),
    "irmak_c": ("irmak", 1.5, 4.5, "hflip,crop=iw*0.8:ih*0.8:iw*0.1:ih*0.1"), "dev_c": ("dev", 1.5, 4.5, "hflip,crop=iw*0.8:ih*0.8:iw*0.1:ih*0.1"), "gozler_c": ("gozler", 1.5, 4.5, "hflip,crop=iw*0.8:ih*0.8:iw*0.1:ih*0.1"),
    "sualti_b": ("sualti", 1.0, 3.0, "hflip,crop=iw*0.85:ih*0.85:iw*0.075:ih*0.05"),  # 25.12 KK tur 2: 3 sn sonrası baş kayboluyor
    # olcek_a/b çıkarıldı (25.12 KK: minibüste plaka ve logo, kamera kaydığı için gizlenemedi)
    "kursun_a": ("kursun2", 0, 3), "kursun_b": ("kursun2", 3, 6),
    "tasima_a": ("tasima2", 0, 3), "tasima_b": ("tasima2", 3, 6),
    "gece_a": ("gecegorus", 0.15, 3), "gece_b": ("gecegorus", 3, 6),  # gece_a: 0. kare Veo başlangıç karesi (sazlık)
    "firtina_a": ("firtina", 1.0, 3.5, "crop=iw*0.76:ih*0.76:iw*0.12:ih*0.12"), "firtina_b": ("firtina", 3.5, 4.9, "crop=iw*0.76:ih*0.76:iw*0.12:ih*0.12"),  # 25.12 KK: siyah bant + 4,9 sn sonrası parazit
}
PX_KIRP = {"safari": "crop=iw*0.58:ih*0.58:iw*0.17:ih*0.30",
           "yuruyen": "eq=contrast=1.18:saturation=1.45:gamma=0.95", "kiyida": "eq=contrast=1.15:saturation=1.4:gamma=0.95"}  # 25.12 KK tur 4: gri solgun planlar  # araç direği dışarıda
PX_SINIR = {"balikci_b": 8.0, "safari": 14.5}  # safari: 15. sn sonrası sol altta araç direği  # sonrası kürekçinin yüzü yakın
# kategori → Pexels kaynakları (sırayla dönülür)
KATEGORI = {
    # 25.12 KK: yuzen (su varanı), kuyruk (gharial), yakin (aligatör), yukaridan (tuzlu su timsahı), agiz/dogal (tür belirsiz) çıkarıldı
    "T": ["kumda", "safari", "kiyida"],  # 25.12 KK tur 5: gri yuruyen çıktı
     # 25.12 KK tur 3: gunesli (kırmızı toprak, çiftlik görünümü) çıktı                       # karada timsah
    "S": ["safari", "irmak_a", "sualti", "irmak_b", "gozler_b", "irmak_c", "sualti_b", "irmak_d", "gozler_d"],                    # suda timsah (Veo parçaları da)
    "Y": ["kumda", "dev_a", "gozler_a", "dev_b", "dev_c", "gozler_c"],                                   # yakın plan
    "K": ["balikci_a", "balikci_b", "havadan_b"],  # 25.12 KK tur 4: gün batımı ve havadan_a çok dönüyordu                     # göl ve insanlar (uzak)
    "M": ["havadan_a", "havadan_b"],  # 25.12 KK tur 5: gun_batimi 7 kez dönüyordu
     # aygir_b çıktı (KK: hayvanat bahçesi görünümü ilgisiz cümlelerde)                       # manzara
    "A": ["aygir_a", "manda"],  # aygir_b çıktı (hayvanat bahçesi)                                            # av hayvanları
}
# rakam kartları: cümle → (büyük, alt, arka plan parçası)
KART = {
    4: ("6 M+", "boyu için deniyor", "dev_b"),
    7: ("300", "ona yazılan can · söylenti", "gozler_b"),
    17: ("İÇ SAVAŞ", "ülke doksanlarda", "px:havadan_a:0"),
    21: ("PATRICE FAYE", "Burundi'de yaşayan bir Fransız", "px:havadan_b:0"),
    29: ("2004", "belgesel televizyonda", "px:gun_batimi:0"),
    30: ("300", "ölüm yazılıyordu", "px:kiyida:0"),
    36: ("17", "tek bir yılda ona bağlanan ölüm", "irmak_b"),
    48: ("2 SAAT", "nefesini tutabiliyor · hareketsizken", "sualti"),
    50: ("60+", "sivri diş", "dev_b"),
    55: ("50 M", "sudan uzakta pusu", "px:yuruyen:0"),
    62: ("3 KAT", "öteki timsahlardan büyük · Faye'e göre", "px:kumda:1"),
    68: ("YÜZLERCE", "her yıl Afrika'da · tahmin", "px:safari:0"),
    76: ("SUYA GİRME", "uyarıları dinle", "px:yakin:0"),
    90: ("60", "yaş civarında · tahmin", "dev_a"),
    92: ("3", "kurşun izi görüldü", "dev_a"),
    105: ("9 M", "neredeyse bir tonluk kafes", "kafes_b"),
    111: ("3", "dev kement", "px:balikci_a:1"),
    901: ("2 YIL", "süren yakalama çabası", "kafes_a"),
    116: ("KAYIT YOK", "o gece kamera çalışmadı", "gece_b"),
    132: ("80", "yaşında olmalı · tahmin doğruysa", "dev_b")  # 25.12 bilgi kontrolü: 60 tahmini 2005 tarihli,
}
# cümle haritası: "i" ya da "i-j" (birden çok cümle tek çekim) → simgeler
# simge: kategori harfi, Veo parçası adı, grafik adı (klipler/<ad>.mp4) ya da "kart" (o cümlenin rakam kartı)
# 25.12 metin editörü düzeltmesiyle yeniden numaralandı (kart simgeleri gr_cN eski numarayla)
HARITA = {
    0: 'kafes_a kafes_b',
    1: 'irmak_a',
    2: 'dev_a',
    3: 'gr_c7',
    4: 'S',
    5: 'S sualti gece_a',
    6: 'gozler_a',
    7: 'gr_c4',
    8: 'K',
    9: 'koy',
    10: 'firtina_a',
    11: 'gr_dunya_son harita_afrika_burundi',
    12: 'harita_ruzizi',
    13: 'M A',
    14: 'K',
    15: 'K',
    16: 'Y',
    17: 'gr_c17',
    18: 'K',
    19: 'S',
    20: 'M',
    21: 'gr_c21',
    22: 'fener_a',
    23: 'fener_b',
    24: 'T',
    25: 'Y',
    26: 'T T',
    27: 'S',
    28: 'M',
    29: 'gr_c29',
    30: 'gr_c30',
    31: 'T',
    32: 'Y',
    33: 'M',
    34: 'T',
    35: 'T',
    36: 'gr_c36',
    37: 'kafes_b',
    38: 'Y',
    39: 'S',
    40: 'M',
    41: 'S',
    42: 'dev_b',
    43: 'S',
    44: 'S',
    45: 'gozler_b',
    46: 'S',
    47: 'T S',
    48: 'gr_c48',
    49: 'firlama_a',
    50: 'gr_c50',
    51: 'Y',
    52: 'Y',
    53: 'T',
    54: 'T',
    55: 'gr_c55',
    56: 'T S',
    57: 'T',
    58: 'Y',
    59: 'irmak_b',
    60: 'gr_c62',
    61: 'S',
    62: 'A',
    63: 'A A K',
    64: 'M',
    65: 'T',
    66: 'gr_c68',
    67: 'M',
    68: 'K',
    69: 'T',
    70: 'K S',
    71: 'K koy',
    72: 'K',
    73: 'T',
    74: 'Y',
    75: 'Y',
    '76-77': 'gr_boy_kiyasi',
    '78-79': 'gr_kantar',
    80: 'T Y',
    81: 'T',
    82: 'Y',
    83: 'S',
    84: 'T',
    85: 'S',
    86: 'gr_c90',
    87: 'T',
    88: 'gr_c92',
    89: 'T',
    90: 'M',
    91: 'K',
    92: 'M',
    93: 'S',
    94: 'tasima_a',
    95: 'kafes_a',
    96: 'K',
    97: 'K',
    98: 'M',
    99: 'gr_c901',
    100: 'M',
    101: 'gr_c105',
    102: 'tasima_b',
    103: 'gece_a',
    104: 'gece_b',
    105: 'tasima_b',
    106: 'S',
    107: 'gr_c111',
    108: 'S',
    109: 'M',
    110: 'gece_b',
    111: 'firtina_a',
    112: 'gr_c116',
    113: 'tasima_a',
    114: 'firtina_b',
    115: 'M',
    116: 'gece_a',
    117: 'K',
    118: 'Y',
    '119-121': 'gr_zaman_cizelgesi',
    122: 'S',
    123: 'T',
    124: 'M',
    125: 'K',
    126: 'M',
    127: 'S',
    128: 'gr_c132',
    129: 'T',
    130: 'S',
    131: 'M',
    132: 'fener_a',
    133: 'fener_b',
    '134-135': 'gr_sayi_merdiveni',
    136: 'T',
    137: 'Y',
    138: 'M',
    139: 'Y',
    140: 'T',
    141: 'K',
    142: 'gece_b',
    143: 'tasima_a',
    144: 'Y',
    145: 'M M M M',
}
ENC = ["-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
       "-movflags", "+faststart"]


def sure(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout.strip())


def kes(kaynak, bas, bit, cikti, kirp=None):
    if cikti.exists():
        return
    vf = (kirp + "," if kirp else "") + "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{bas}", "-to", f"{bit}", "-i", str(kaynak),
                    "-vf", vf, *ENC, str(cikti)], check=True)


def px_parcalari():
    """Her Pexels kaynağı için [(ad, bas, bit)], 4 sn'lik ardışık parçalar."""
    out = {}
    for f in sorted(PX.glob("*.mp4")):
        ad = f.stem
        uz = min(sure(f), PX_SINIR.get(ad, 1e9)) - 0.3
        t, i, lst = 0.3, 0, []
        while t + 3.0 <= uz:
            lst.append((f"px_{ad}_{i}", t, min(t + 4.0, uz)))
            t += 4.0; i += 1
        out[ad] = lst
    return out


def indir():
    """footage/px_indir.json'daki Pexels mp4'lerini indirir (ham dosyalar git'te tutulmuyor, 892 MB)."""
    PX.mkdir(parents=True, exist_ok=True)
    for ad, url in json.loads((K / "footage" / "px_indir.json").read_text()).items():
        if not (PX / f"{ad}.mp4").exists():
            subprocess.run(["curl", "-sL", "-o", str(PX / f"{ad}.mp4"), url], check=True)


def parca():
    indir()
    KL.mkdir(exist_ok=True)
    for ad, v in VEO_PARCA.items():
        kes(VEO / f"{v[0]}.mp4", v[1], v[2], KL / f"{ad}.mp4", v[3] if len(v) > 3 else None)
    for ad, lst in px_parcalari().items():
        for n, b, s in lst:
            kes(PX / f"{ad}.mp4", b, s, KL / f"{n}.mp4", PX_KIRP.get(ad))
    go = K / "grafik_ornek"
    for g in ("gr_boy_kiyasi", "gr_kantar", "gr_zaman_cizelgesi", "gr_sayi_merdiveni"):
        if not (KL / f"{g}.mp4").exists():
            shutil.copy(go / f"{g}.mp4", KL / f"{g}.mp4")
    kes(go / "gr_dunya.mp4", 2.0, 5.0, KL / "gr_dunya_son.mp4")


def kart():
    import grafik_anim as ga
    tmp = K / "_kart_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    for c, (buyuk, alt, arka) in KART.items():
        if (KL / f"gr_c{c}.mp4").exists():
            continue
        yol = KL / f"px_{arka.split(':')[1]}_{arka.split(':')[2]}.mp4" if arka.startswith("px:") else KL / f"{arka}.mp4"
        if sure(yol) < 4.2:  # kısa Veo parçası: son kare dondurulur (yoksa kart sonunda yapay zemine düşüyordu)
            uzun = tmp / f"_uzun_{yol.stem}.mp4"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(yol), "-vf", "tpad=stop_mode=clone:stop_duration=3",
                            *ENC, str(uzun)], check=True)
            yol = uzun
        assert sure(yol) >= 4.2, f"kart {c}: zemin {sure(yol):.1f} sn < 4,2 (yapay zemine düşer)"
        ga.ust_kart(tmp, buyuk, alt, f"c{c}", uzerine=yol, sure=4.0)
        shutil.copy(tmp / f"gr_c{c}.mp4", KL / f"gr_c{c}.mp4")
        shutil.copy(tmp / f"gr_c{c}_son.png", tmp / f"kart_c{c}.png")
        shutil.rmtree(tmp / f"_c{c}", ignore_errors=True)


def plan():
    px = px_parcalari()
    sira = {k: 0 for k in KATEGORI}           # kategoride sıradaki kaynak
    konum = {ad: 0 for ad in px}               # kaynakta sıradaki parça
    kullanim = {}
    son = None

    def sec(harf):
        nonlocal son
        kaynaklar = KATEGORI[harf]
        for _ in range(len(kaynaklar) * 3):
            ad = kaynaklar[sira[harf] % len(kaynaklar)]
            sira[harf] += 1
            if ad not in px:  # Veo parçası
                if ad == son or (kullanim.get(ad, 0) >= 3 and _ < len(kaynaklar) * 2):
                    continue
                return ad
            lst = px[ad]
            if not lst:
                continue
            n = lst[konum[ad] % len(lst)][0]
            if n == son or (kullanim.get(n, 0) >= 3 and _ < len(kaynaklar) * 2):
                konum[ad] += 1
                continue
            konum[ad] += 1
            return n
        raise RuntimeError(harf)


    cekimler = []
    anahtarlar = sorted(HARITA, key=lambda k: int(str(k).split("-")[0]))
    beklenen = 0
    for k in anahtarlar:
        a, b = (int(x) for x in str(k).split("-")) if "-" in str(k) else (int(k), int(k))
        assert a == beklenen, f"cümle {beklenen} eksik"
        beklenen = b + 1
        adlar = []
        for s in HARITA[k].split():
            n = f"gr_c{a}" if s == "kart" else sec(s) if s in KATEGORI else s
            assert (KL / f"{n}.mp4").exists(), f"klipler/{n}.mp4 yok (cümle {a})"
            adlar.append(n); son = n
            kullanim[n] = kullanim.get(n, 0) + 1
        c = {"n": b - a + 1}
        if len(adlar) == 1:
            c["klip"] = adlar[0]
        else:
            c["gorseller"] = [{"klip": x} for x in adlar]
        cekimler.append(c)
    (K / "cekimler.json").write_text(json.dumps({"not": "25.12.2026 kurgu_kur.py ile kuruldu; elle değiştirme, HARITA'yı düzelt.",
                                                 "cekimler": cekimler}, ensure_ascii=False, indent=1), encoding="utf-8")
    tekrar = {n: s for n, s in kullanim.items() if s > 1}
    print(f"{len(cekimler)} çekim, {beklenen} cümle, {len(kullanim)} farklı parça; tekrar: {tekrar}")


if __name__ == "__main__":
    is_ = sys.argv[1:] or ["parca", "kart", "plan"]
    for x in is_:
        globals()[x]()
