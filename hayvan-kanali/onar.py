"""Son kontrolde sorunlu çıkan cümleleri kendiliğinden onarır (30 Kasım).

Akış (en fazla 2 tur):
  1. son_kontrol.py çalışır; ses farkı ikinci dinlemede de süren cümleler son_kontrol_sorunlu.json'a yazılır.
  2. Her sorunlu cümle seslendir_bulut.py --cumle N ile yeniden okunur (en fazla 3 deneme, "fark 0" olana kadar).
  3. Video yeniden kurulur (video.py + efekt_ekle.py) ve son kontrol baştan çalışır.
Kadraj hataları kadraj_kontrol.duzelt ile kendiliğinden düzeltilir (gözü %42 yüksekliğe getiren cy ayarı; baş konumu gerekli).

Kullanım:  python onar.py deneme-3d/g11-sican-gidik
"""
import json
import pathlib
import subprocess
import sys

KOK = pathlib.Path(__file__).parent
PY = sys.executable


def calistir(*arg):
    r = subprocess.run([PY, *arg], cwd=KOK, capture_output=True, text=True)
    return r.stdout + r.stderr


def kur(ad):
    klasor = KOK / ad
    (klasor / "video_efektsiz.mp4").unlink(missing_ok=True)
    print(calistir("video.py", ad).strip().splitlines()[-1])
    print(calistir("efekt_ekle.py", ad).strip().splitlines()[-1])


def main():
    ad = sys.argv[1]
    klasor = KOK / ad
    for tur in (1, 2):
        cikti = calistir("son_kontrol.py", ad)
        kalan = [s for s in cikti.splitlines() if s.startswith("[KALDI]")]
        sorunlu = json.loads((klasor / "son_kontrol_sorunlu.json").read_text()) if (klasor / "son_kontrol_sorunlu.json").exists() else []
        if not kalan:
            print(f"tur {tur}: BÜTÜN TESTLER GEÇTİ")
            return 0
        kadraj = any("Shorts kadrajı" in s for s in kalan)
        if kadraj:  # 30 Kas: kadraj hatası da kendiliğinden düzeltilir (gözü %42 yüksekliğe getiren cy ayarı)
            sys.path.insert(0, str(KOK))
            import kadraj_kontrol
            print(f"tur {tur}: kadraj düzeltildi ({kadraj_kontrol.duzelt(klasor)} uç)")
        if not sorunlu and not kadraj:
            print(f"tur {tur}: kalan testler sesle ya da kadrajla ilgili değil, elle bakılmalı:")
            print("\n".join(kalan))
            return 1
        print(f"tur {tur}: yeniden okunacak cümleler {sorunlu}")
        for i in sorunlu:
            for deneme in range(3):
                s = calistir("seslendir_bulut.py", ad, "--cumle", str(i)).strip().splitlines()
                son = s[-1] if s else ""
                print("  ", son)
                if "fark 0" in son:
                    break
        kur(ad)
    cikti = calistir("son_kontrol.py", ad)
    kalan = [s for s in cikti.splitlines() if s.startswith("[KALDI]")]
    print("SONUÇ:", "BÜTÜN TESTLER GEÇTİ" if not kalan else "\n".join(kalan))
    return 0 if not kalan else 1


if __name__ == "__main__":
    sys.exit(main())
