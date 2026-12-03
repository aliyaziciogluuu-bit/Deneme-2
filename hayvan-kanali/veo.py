"""Google Veo 3.1 ile kilit klip (3 Ara, z7: "Replicate'teki en iyi uygulama"). Kling'den daha canlı hareket; pahalı → yalnız açılış gibi kilit anlar.
Kullanım: python3 veo.py <klasör> <ad> "<istem>" [--sure 4] [--fast] [--coz 1080p]
Başlangıç ve bitiş karesi aynı görsel (gorseller/<ad>.jpg) → uydurma ve morf riski az (Kling end_image dersi).
Kural: gorsel_denetim.txt'de "<ad>: KABUL" yoksa çalışmaz. Ödenmiş işi klipler/_<ad>_veo.txt'deki id ile sürdürür."""
import base64, io, json, pathlib, subprocess, sys, time
from PIL import Image
KOK = pathlib.Path(__file__).parent
a = sys.argv[1:]
klasor, ad, istem = KOK / a[0], a[1], a[2]
sure = int(a[a.index("--sure") + 1]) if "--sure" in a else 4
coz = a[a.index("--coz") + 1] if "--coz" in a else "1080p"
model = "google/veo-3.1-fast" if "--fast" in a else "google/veo-3.1"
den = (klasor / "gorsel_denetim.txt")
if not den.exists() or not any(l.strip().startswith(f"{ad}: KABUL") for l in den.read_text(encoding="utf-8").splitlines()):
    sys.exit(f"{ad}: gorsel_denetim.txt'de KABUL yok")
def uri(p):
    im = Image.open(p).convert("RGB"); im.thumbnail((1080, 1920))
    b = io.BytesIO(); im.save(b, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
def curl(*x):
    r = subprocess.run(["curl", "-sS", "-m", "300", *x], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {"detail": r.stdout[:300]}
(klasor / "klipler").mkdir(exist_ok=True)
kimlik = klasor / "klipler" / f"_{ad}_veo.txt"
if kimlik.exists():
    t = curl(f"https://api.replicate.com/v1/predictions/{kimlik.read_text().strip()}")
else:
    resim = uri(next((klasor / "gorseller").glob(ad + ".*")))
    girdi = {"prompt": istem, "image": resim, "last_frame": resim, "duration": sure, "resolution": coz,
             "aspect_ratio": "9:16", "generate_audio": False,
             "negative_prompt": "morphing, extra limbs, extra fingers, new people, new animals, text, letters, watermark, blood"}
    istek = klasor / "klipler" / f"_{ad}_veo_istek.json"; istek.write_text(json.dumps({"input": girdi}))
    t = curl("-X", "POST", f"https://api.replicate.com/v1/models/{model}/predictions", "-H", "Content-Type: application/json", "-d", f"@{istek}")
    istek.unlink()
    if "id" not in t: sys.exit(f"hata: {t}")
    kimlik.write_text(t["id"])
while t.get("status") not in ("succeeded", "failed", "canceled"):
    time.sleep(8); t = curl(f"https://api.replicate.com/v1/predictions/{t['id']}")
if t["status"] != "succeeded":
    kimlik.unlink(); sys.exit(f"başarısız: {t.get('error')}")
url = t["output"] if isinstance(t["output"], str) else t["output"][0]
subprocess.run(["curl", "-sS", "-m", "300", "-o", str(klasor / "klipler" / f"{ad}.mp4"), url], check=True)
print("hazır:", klasor / "klipler" / f"{ad}.mp4", "| süre:", t.get("metrics", {}).get("predict_time"))
