"""google/nano-banana ile karakter referansından sahne üretir (1 Ara; Zack kalıbı karakter tutarlılığı).
Kullanım: python3 nano.py <klasör> <çıktı_adı> "<istem>" ref1.jpg [ref2.jpg ...]   (≈0,04 $)"""
import base64, json, pathlib, subprocess, sys, time
KOK = pathlib.Path(__file__).parent
API = "https://api.replicate.com/v1"
klasor = KOK / sys.argv[1]; ad = sys.argv[2]; istem = sys.argv[3]; refler = sys.argv[4:]
def uri(p):
    from PIL import Image
    import io
    im = Image.open(klasor / "gorseller" / p).convert("RGB")
    im.thumbnail((1536, 1536) if MODEL.endswith('-pro') else (1024, 1024))
    b = io.BytesIO(); im.save(b, "JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
import os
girdi = {"prompt": istem, "aspect_ratio": os.environ.get("NANO_ORAN", "9:16"), "output_format": "jpg"}  # 2 Ara: NANO_ORAN=16:9 / 1:1 ile değiştirilebilir
# 3 Ara (z7, "Replicate'teki en iyi uygulama"): NANO_MODEL=google/nano-banana-pro ile pro model; NANO_COZ=1K/2K/4K
MODEL = os.environ.get("NANO_MODEL", "google/nano-banana")
if MODEL.endswith("-pro"):
    girdi["resolution"] = os.environ.get("NANO_COZ", "2K")
    girdi["safety_filter_level"] = "block_only_high"
if refler:
    girdi["image_input"] = [uri(r) for r in refler]
def curl(*a):
    for bekle in (10, 20, 40, 0):
        r = subprocess.run(["curl", "-sS", "-m", "300", *a], capture_output=True, text=True)
        try:
            j = json.loads(r.stdout)
        except Exception:
            j = {"detail": r.stdout[:200]}
        if "throttled" in str(j.get("detail", "")) and bekle:
            time.sleep(bekle); continue
        return j
istek = klasor / "adaylar" / f"_{ad}_istek.json"
istek.write_text(json.dumps({"input": girdi}))
t = curl("-X", "POST", f"{API}/models/{MODEL}/predictions", "-H", "Content-Type: application/json", "-H", "Prefer: wait=60", "-d", f"@{istek}")
while t.get("status") not in ("succeeded", "failed", "canceled"):
    if "id" not in t:
        sys.exit(f"hata: {t}")
    time.sleep(3); t = curl(f"{API}/predictions/{t['id']}")
if t["status"] != "succeeded":
    sys.exit(f"başarısız: {t.get('error')}")
url = t["output"] if isinstance(t["output"], str) else t["output"][0]
hedef = klasor / "adaylar" / f"{ad}.jpg"
subprocess.run(["curl", "-sS", "-m", "120", "-o", str(hedef), url], check=True)
print("hazır:", hedef)
