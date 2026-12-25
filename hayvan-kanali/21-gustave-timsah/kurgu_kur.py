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
    "firlama_a": ("firlama", 0, 3, "crop=1486:836:217:122"), "firlama_b": ("firlama", 3, 6, "crop=1486:836:217:122"),
    "sualti": ("sualti", 1.0, 4.5),
    "olcek_a": ("olcek", 0, 3), "olcek_b": ("olcek", 3, 6),
    "kursun_a": ("kursun2", 0, 3), "kursun_b": ("kursun2", 3, 6),
    "tasima_a": ("tasima2", 0, 3), "tasima_b": ("tasima2", 3, 6),
    "gece_a": ("gecegorus", 0, 3), "gece_b": ("gecegorus", 3, 6),
    "firtina_a": ("firtina", 1.0, 3.5), "firtina_b": ("firtina", 3.5, 5.6),
}
PX_KIRP = {"safari": "crop=iw*0.65:ih*0.65:iw*0.15:ih*0.25"}  # araç direği dışarıda
PX_SINIR = {"balikci_b": 8.0}  # sonrası kürekçinin yüzü yakın
# kategori → Pexels kaynakları (sırayla dönülür)
KATEGORI = {
    "T": ["yuruyen", "kiyida", "kumda", "gunesli", "dogal", "yukaridan", "safari"],  # karada timsah
    "S": ["yuzen", "yakin", "kuyruk", "safari", "yukaridan"],                       # suda timsah
    "Y": ["agiz", "dogal", "yakin", "kumda"],                                       # yakın plan
    "K": ["balikci_a", "balikci_b", "gun_batimi", "havadan_a"],                     # göl ve insanlar (uzak)
    "M": ["havadan_a", "havadan_b", "gun_batimi", "aygir_b"],                       # manzara
    "A": ["aygir_a", "manda", "aygir_b"],                                            # av hayvanları
}
# rakam kartları: cümle → (büyük, alt, arka plan parçası)
KART = {
    4: ("6 M+", "boyu için deniyor", "dev_b"),
    5: ("1987", "ilk saldırı kayıtları", "px:balikci_a:0"),
    7: ("300", "ona yazılan can · söylenti", "gozler_b"),
    17: ("İÇ SAVAŞ", "ülke o yıllarda", "px:havadan_a:0"),
    21: ("PATRICE FAYE", "Burundi'de yaşayan bir Fransız", "px:havadan_b:0"),
    29: ("2004", "belgesel televizyonda", "px:gun_batimi:0"),
    30: ("300", "ölüm yazılıyordu", "px:kiyida:0"),
    36: ("17", "tek bir yılda ona bağlanan ölüm", "px:yuzen:0"),
    48: ("2 SAAT", "nefesini tutabiliyor · hareketsizken", "px:kuyruk:0"),
    50: ("60+", "sivri diş", "px:agiz:0"),
    55: ("50 M", "sudan uzakta pusu", "px:yuruyen:0"),
    62: ("3 KAT", "öteki timsahlardan büyük · Faye'e göre", "px:gunesli:0"),
    68: ("YÜZLERCE", "her yıl Afrika'da · tahmin", "px:safari:0"),
    76: ("SUYA GİRME", "uyarıları dinle", "px:yakin:0"),
    90: ("60", "yaş civarında · tahmin", "dev_a"),
    92: ("3", "kurşun izi görüldü", "kursun_b"),
    105: ("9 M", "neredeyse bir tonluk kafes", "kafes_b"),
    111: ("3", "dev kement", "px:balikci_a:1"),
    116: ("KAYIT YOK", "o gece kamera çalışmadı", "gece_b"),
    132: ("70", "yaşında olmalı · tahmin doğruysa", "dev_b"),
}
# cümle haritası: "i" ya da "i-j" (birden çok cümle tek çekim) → simgeler
# simge: kategori harfi, Veo parçası adı, grafik adı (klipler/<ad>.mp4) ya da "kart" (o cümlenin rakam kartı)
HARITA = {
    0: "kafes_a kafes_b", 1: "irmak_a", 2: "gozler_a", 3: "dev_a", 4: "kart", 5: "kart", 6: "koy", 7: "kart",
    8: "S", 9: "S sualti gece_a", 10: "firtina_a",
    11: "gr_dunya_son harita_afrika_burundi", 12: "harita_ruzizi", 13: "M A", 14: "K", 15: "K", 16: "Y", 17: "kart",
    18: "K", 19: "S", 20: "M", 21: "kart", 22: "fener_a", 23: "fener_b", 24: "T", 25: "Y",
    26: "T T", 27: "S", 28: "M", 29: "kart", 30: "kart", 31: "T", 32: "Y", 33: "M", 34: "T", 35: "T", 36: "kart",
    37: "kafes_b", 38: "Y", 39: "S",
    40: "M", 41: "S", 42: "dev_b", 43: "S", 44: "S", 45: "gozler_b", 46: "T S", 47: "sualti", 48: "kart",
    49: "firlama_a firlama_b", 50: "kart", 51: "Y", 52: "Y", 53: "T", 54: "T", 55: "kart", 56: "T S", 57: "T",
    58: "T", 59: "T", 60: "Y",
    61: "irmak_b", 62: "kart", 63: "S", 64: "A", 65: "A A K", 66: "M", 67: "T", 68: "kart", 69: "M", 70: "K",
    71: "K S", 72: "K koy", 73: "K", 74: "K", 75: "M", 76: "kart", 77: "T", 78: "Y", 79: "Y",
    "80-81": "gr_boy_kiyasi", "82-83": "gr_kantar", 84: "olcek_a olcek_b", 85: "T", 86: "Y", 87: "S", 88: "T",
    89: "S", 90: "kart", 91: "kursun_a",
    92: "kart", 93: "T", 94: "M", 95: "K", 96: "M", 97: "S", 98: "tasima_a",
    99: "kafes_a", 100: "K", 101: "K", 102: "M", 103: "K", 104: "M", 105: "kart", 106: "tasima_b", 107: "gece_a",
    108: "gece_b", 109: "kafes_a", 110: "S", 111: "kart", 112: "S", 113: "M", 114: "kafes_b", 115: "firtina_a",
    116: "kart", 117: "kafes_a", 118: "firtina_b", 119: "M", 120: "gece_a", 121: "K", 122: "gozler_a",
    "123-125": "gr_zaman_cizelgesi", 126: "S", 127: "T", 128: "M", 129: "K", 130: "M", 131: "S", 132: "kart",
    133: "T", 134: "S",
    135: "M", 136: "fener_a", 137: "fener_b", "138-139": "gr_sayi_merdiveni", 140: "T", 141: "Y", 142: "M",
    143: "S", 144: "T", 145: "dev_a", 146: "T", 147: "kafes_b", 148: "K", 149: "gozler_a", 150: "dev_b",
    151: "S", 152: "irmak_a",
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
    tmp = K / "_gecici" / "kart"
    tmp.mkdir(parents=True, exist_ok=True)
    for c, (buyuk, alt, arka) in KART.items():
        if (KL / f"gr_c{c}.mp4").exists():
            continue
        yol = KL / f"px_{arka.split(':')[1]}_{arka.split(':')[2]}.mp4" if arka.startswith("px:") else KL / f"{arka}.mp4"
        if sure(yol) < 4.2:  # kısa Veo parçası: son kare dondurulur (yoksa kart sonunda yapay zemine düşüyordu)
            uzun = tmp / f"_uzun_{yol.stem}.mp4"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(yol), "-vf", "tpad=stop_mode=clone:stop_duration=1.5",
                            *ENC, str(uzun)], check=True)
            yol = uzun
        ga.ust_kart(tmp, buyuk, alt, f"c{c}", uzerine=yol, sure=4.0)
        shutil.copy(tmp / f"gr_c{c}.mp4", KL / f"gr_c{c}.mp4")
        shutil.copy(tmp / f"gr_c{c}_son.png", K / "_gecici" / f"kart_c{c}.png")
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
