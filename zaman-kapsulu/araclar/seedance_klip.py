"""ZK kanca çekimi için Seedance 2.0 klibi (08.12.2026, kanal sahibi: "evet yap" — yalnız açılış klibi Seedance, gerisi Kling).
Kullanım: python3 seedance_klip.py <video klasörü> <klip adı> --onay
klipler.json'daki aynı ad girdisinin gorsel/istem/olumsuz alanlarını kullanır; 5 sn, 720p, 9:16, sessiz.
Maliyet ≈ 0,90 $ / klip (Replicate, ≈0,18 $/sn). Çıktı: klipler/<ad>.mp4 (varsa önce klipler/ret/<ad>_onceki.mp4'e taşınır).
API anahtarı ağ geçidince eklenir; bu betikte anahtar yoktur.
"""
import base64, io, json, pathlib, shutil, subprocess, sys, time
from PIL import Image

K = pathlib.Path(sys.argv[1]); AD = sys.argv[2]
if "--onay" not in sys.argv:
    sys.exit(f"{AD}: Seedance 2.0 5 sn ≈ 0,90 $. Harcama yapılmadı; onaylıyorsan --onay ekle.")
k = next(c for c in json.loads((K / "klipler.json").read_text(encoding="utf-8"))["klipler"] if c["ad"] == AD)
yol = next((K / "gorseller").glob(k["gorsel"] + ".*"))
im = Image.open(yol).convert("RGB"); im.thumbnail((1536, 1536)); b = io.BytesIO(); im.save(b, "JPEG", quality=90)
girdi = {"prompt": k["istem"] + " Avoid: " + k.get("olumsuz", ""), "image": "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode(),
         "duration": 5, "resolution": "720p", "aspect_ratio": "9:16", "generate_audio": False}
istek = K / "klipler" / f"_{AD}_seedance_istek.json"
istek.write_text(json.dumps({"input": girdi}))
def curl(*a):
    return json.loads(subprocess.run(["curl", "-sS", "-m", "120", *a], capture_output=True, text=True).stdout)
t = curl("-X", "POST", "https://api.replicate.com/v1/models/bytedance/seedance-2.0/predictions",
         "-H", "Content-Type: application/json", "-H", "Prefer: wait=60", "-d", f"@{istek}")
while t.get("status") not in ("succeeded", "failed", "canceled"):
    if "id" not in t:
        sys.exit(f"hata: {t}")
    time.sleep(6); t = curl(f"https://api.replicate.com/v1/predictions/{t['id']}")
if t["status"] != "succeeded":
    sys.exit(f"başarısız: {t.get('error')}")
url = t["output"] if isinstance(t["output"], str) else t["output"][0]
hedef = K / "klipler" / f"{AD}.mp4"
if hedef.exists():
    (K / "klipler" / "ret").mkdir(exist_ok=True); shutil.move(hedef, K / "klipler" / "ret" / f"{AD}_onceki.mp4")
subprocess.run(["curl", "-sS", "-m", "180", "-o", str(hedef), url], check=True)
print("hazır:", hedef, t.get("metrics", {}).get("predict_time"))
