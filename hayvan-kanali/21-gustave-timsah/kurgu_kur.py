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
    "sualti": ("sualti", 1.0, 3.0),  # 25.12 KK tur 2: 3 sn sonrası baş kayboluyor
    # olcek_a/b çıkarıldı (25.12 KK: minibüste plaka ve logo, kamera kaydığı için gizlenemedi)
    "kursun_a": ("kursun2", 0, 3), "kursun_b": ("kursun2", 3, 6),
    "tasima_a": ("tasima2", 0, 3), "tasima_b": ("tasima2", 3, 6),
    "gece_a": ("gecegorus", 0.15, 3), "gece_b": ("gecegorus", 3, 6),  # gece_a: 0. kare Veo başlangıç karesi (sazlık)
    "firtina_a": ("firtina", 1.0, 3.5, "crop=iw*0.76:ih*0.76:iw*0.12:ih*0.12"), "firtina_b": ("firtina", 3.5, 4.9, "crop=iw*0.76:ih*0.76:iw*0.12:ih*0.12"),  # 25.12 KK: siyah bant + 4,9 sn sonrası parazit
}
PX_KIRP = {"safari": "crop=iw*0.58:ih*0.58:iw*0.17:ih*0.30"}  # araç direği dışarıda
PX_SINIR = {"balikci_b": 8.0, "safari": 14.5}  # safari: 15. sn sonrası sol altta araç direği  # sonrası kürekçinin yüzü yakın
# kategori → Pexels kaynakları (sırayla dönülür)
KATEGORI = {
    # 25.12 KK: yuzen (su varanı), kuyruk (gharial), yakin (aligatör), yukaridan (tuzlu su timsahı), agiz/dogal (tür belirsiz) çıkarıldı
    "T": ["yuruyen", "kiyida", "kumda", "gunesli", "safari"],                       # karada timsah
    "S": ["safari", "irmak_a", "sualti", "irmak_b", "gozler_b"],                    # suda timsah (Veo parçaları da)
    "Y": ["kumda", "dev_a", "gozler_a", "dev_b"],                                   # yakın plan
    "K": ["balikci_a", "balikci_b", "gun_batimi", "havadan_a"],                     # göl ve insanlar (uzak)
    "M": ["havadan_a", "havadan_b", "gun_batimi"],  # aygir_b çıktı (KK: hayvanat bahçesi görünümü ilgisiz cümlelerde)                       # manzara
    "A": ["aygir_a", "manda"],  # aygir_b çıktı (hayvanat bahçesi)                                            # av hayvanları
}
# rakam kartları: cümle → (büyük, alt, arka plan parçası)
KART = {
    4: ("6 M+", "boyu için deniyor", "dev_b"),
    7: ("300", "ona yazılan can · söylenti", "gozler_b"),
    17: ("İÇ SAVAŞ", "ülke o yıllarda", "px:havadan_a:0"),
    21: ("PATRICE FAYE", "Burundi'de yaşayan bir Fransız", "px:havadan_b:0"),
    29: ("2004", "belgesel televizyonda", "px:gun_batimi:0"),
    30: ("300", "ölüm yazılıyordu", "px:kiyida:0"),
    36: ("17", "tek bir yılda ona bağlanan ölüm", "irmak_b"),
    48: ("2 SAAT", "nefesini tutabiliyor · hareketsizken", "sualti"),
    50: ("60+", "sivri diş", "dev_b"),
    55: ("50 M", "sudan uzakta pusu", "px:yuruyen:0"),
    62: ("3 KAT", "öteki timsahlardan büyük · Faye'e göre", "px:gunesli:0"),
    68: ("YÜZLERCE", "her yıl Afrika'da · tahmin", "px:safari:0"),
    76: ("SUYA GİRME", "uyarıları dinle", "px:yakin:0"),
    90: ("60", "yaş civarında · tahmin", "dev_a"),
    92: ("3", "kurşun izi görüldü", "dev_a"),
    105: ("9 M", "neredeyse bir tonluk kafes", "kafes_b"),
    111: ("3", "dev kement", "px:balikci_a:1"),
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
    8: 'koy',
    9: 'firtina_a',
    10: 'gr_dunya_son harita_afrika_burundi',
    11: 'harita_ruzizi',
    12: 'M A',
    13: 'K',
    14: 'K',
    15: 'Y',
    16: 'gr_c17',
    17: 'K',
    18: 'S',
    19: 'M',
    20: 'gr_c21',
    21: 'fener_a',
    22: 'fener_b',
    23: 'T',
    24: 'Y',
    25: 'T T',
    26: 'S',
    27: 'M',
    28: 'gr_c29',
    29: 'gr_c30',
    30: 'T',
    31: 'Y',
    32: 'M',
    33: 'T',
    34: 'T',
    35: 'gr_c36',
    36: 'kafes_b',
    37: 'Y',
    38: 'S',
    39: 'M',
    40: 'S',
    41: 'dev_b',
    42: 'S',
    43: 'S',
    44: 'gozler_b',
    45: 'S',
    46: 'T S',
    47: 'gr_c48',
    48: 'firlama_a',
    49: 'gr_c50',
    50: 'Y',
    51: 'Y',
    52: 'T',
    53: 'T',
    54: 'gr_c55',
    55: 'T S',
    56: 'T',
    57: 'Y',
    58: 'irmak_b',
    59: 'gr_c62',
    60: 'S',
    61: 'A',
    62: 'A A K',
    63: 'M',
    64: 'T',
    65: 'gr_c68',
    66: 'M',
    67: 'K',
    68: 'T',
    69: 'K S',
    70: 'K koy',
    71: 'K',
    72: 'T',
    73: 'Y',
    74: 'Y',
    '75-76': 'gr_boy_kiyasi',
    '77-78': 'gr_kantar',
    79: 'T Y',
    80: 'T',
    81: 'Y',
    82: 'S',
    83: 'T',
    84: 'S',
    85: 'gr_c90',
    86: 'T',
    87: 'gr_c92',
    88: 'T',
    89: 'M',
    90: 'K',
    91: 'M',
    92: 'S',
    93: 'tasima_a',
    94: 'kafes_a',
    95: 'K',
    96: 'K',
    97: 'M',
    98: 'K',
    99: 'M',
    100: 'gr_c105',
    101: 'tasima_b',
    102: 'gece_a',
    103: 'gece_b',
    104: 'kafes_a',
    105: 'S',
    106: 'gr_c111',
    107: 'S',
    108: 'M',
    109: 'kafes_b',
    110: 'firtina_a',
    111: 'gr_c116',
    112: 'kafes_a',
    113: 'firtina_b',
    114: 'M',
    115: 'gece_a',
    116: 'K',
    117: 'gozler_a',
    '118-120': 'gr_zaman_cizelgesi',
    121: 'S',
    122: 'T',
    123: 'M',
    124: 'K',
    125: 'M',
    126: 'S',
    127: 'gr_c132',
    128: 'T',
    129: 'S',
    130: 'M',
    131: 'fener_a',
    132: 'fener_b',
    '133-134': 'gr_sayi_merdiveni',
    135: 'T',
    136: 'Y',
    137: 'M',
    138: 'dev_a',
    139: 'T',
    140: 'K',
    141: 'kafes_b',
    142: 'kafes_a',
    143: 'dev_b',
    144: 'M M M M',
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
                if ad == son:
                    continue
                return ad
            lst = px[ad]
            if not lst:
                continue
            n = lst[konum[ad] % len(lst)][0]
            if n == son:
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
