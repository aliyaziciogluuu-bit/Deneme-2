"""Veo (Replicate google/veo-3.1-fast) ile başlangıç görselinden tek klip üretir (3 Ara 2026, deneme).
Kullanım: python3 veo_dene.py <bölüm_klasörü> <görsel_adı> <çıktı_adı> <süre 4|6|8> <sesli 0|1> "<istem>"
Çıktı: <bölüm>/klipler/<çıktı_adı>.mp4. Fiyat API'den okunamıyor; harcamayı butce.md'ye elle yaz."""
import base64, io, json, pathlib, subprocess, sys, time
from PIL import Image

MODEL = "google/veo-3.1-fast"
bolum, gorsel, ad, sure, sesli, istem = sys.argv[1:7]
bolum = pathlib.Path(bolum)
im = Image.open(bolum / "gorseller" / f"{gorsel}.jpg").convert("RGB")
w, h = im.size
hedef_h = round(w * 16 / 9)  # 9:16'ya ortadan kırp
if h > hedef_h:
    ust = (h - hedef_h) // 2
    im = im.crop((0, ust, w, ust + hedef_h))
im = im.resize((720, 1280), Image.LANCZOS)
b = io.BytesIO(); im.save(b, "JPEG", quality=92)
girdi = {"prompt": istem, "image": "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode(),
         "duration": int(sure), "aspect_ratio": "9:16", "resolution": "1080p", "generate_audio": sesli == "1",
         "negative_prompt": "text, letters, subtitles, watermark, humans, human hands, new characters, morphing, extra limbs"}
(bolum / "klipler").mkdir(exist_ok=True)
istek = bolum / "klipler" / f"_{ad}_istek.json"
istek.write_text(json.dumps({"input": girdi}))
def curl(*a):
    r = subprocess.run(["curl", "-sS", "-m", "300", *a], capture_output=True, text=True)
    return json.loads(r.stdout)
t = curl("-X", "POST", f"https://api.replicate.com/v1/models/{MODEL}/predictions", "-H", "Content-Type: application/json",
         "-H", "Prefer: wait=60", "-d", f"@{istek}")
while t.get("status") not in ("succeeded", "failed", "canceled"):
    if "id" not in t:
        sys.exit(f"hata: {t}")
    time.sleep(5); t = curl(f"https://api.replicate.com/v1/predictions/{t['id']}")
istek.unlink(missing_ok=True)
if t["status"] != "succeeded":
    sys.exit(f"başarısız: {t.get('error')}")
url = t["output"] if isinstance(t["output"], str) else t["output"][0]
cikti = bolum / "klipler" / f"{ad}.mp4"
subprocess.run(["curl", "-sS", "-m", "300", "-o", str(cikti), url], check=True)
print("hazır:", cikti, "| süre(sn):", t.get("metrics", {}).get("predict_time"))
