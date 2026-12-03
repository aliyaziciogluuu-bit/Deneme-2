"""Çok sesli dizi bölümünde replik seslerini aynı yüksekliğe getirir (3 Ara 2026; b01 kalite kontrolü: anlatıcı Tahsin
bağıran karakterlerden 8–10 LU kısık çıkıyordu — TTS seviyeleri sesten sese farklı).
Her ses/NNN.wav ölçülür, HEDEF LUFS'a kazanç uygulanır (en çok ±10 dB; tepeler -1,5 dBFS'te sınırlayıcıyla tutulur).
Özgünler ses/_ham/ altına bir kez kopyalanır; betik her çalıştığında _ham'dan başlar (tekrar çalıştırmak güvenli).
Kullanım: python3 ses_dengele.py <bölüm_klasörü> [hedef_lufs=-18]   → ardından video.py ile yeniden kurgu."""
import json, pathlib, re, shutil, subprocess, sys

klasor = pathlib.Path(sys.argv[1]) / "ses"
HEDEF = float(sys.argv[2]) if len(sys.argv) > 2 else -18.0
ham = klasor / "_ham"
ham.mkdir(exist_ok=True)

def olc(yol):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(yol), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    j = json.loads(re.findall(r"\{[^{}]*\}", r.stderr)[-1])
    return float(j["input_i"]), float(j["input_tp"])

for wav in sorted(klasor.glob("[0-9][0-9][0-9].wav")):
    kaynak = ham / wav.name
    if not kaynak.exists():
        shutil.copy2(wav, kaynak)
    i, tp = olc(kaynak)
    kazanc = max(-10.0, min(10.0, HEDEF - i))
    # tepe kırpılmasın: kazanç kısılmaz, tepe sınırlayıcı (-1,5 dBFS) kullanılır
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(kaynak), "-af",
                    f"volume={kazanc:.2f}dB,alimiter=limit=0.84:attack=2:release=50:level=disabled", str(wav)], check=True)
    print(f"{wav.name}: {i:6.1f} LUFS → {olc(wav)[0]:6.1f}  ({kazanc:+.1f} dB)")
