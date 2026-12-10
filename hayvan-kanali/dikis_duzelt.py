"""Görsel ve kliplerin üstündeki düz gök/fon bandının sert dikişini giderir (10.12.2026, z6 KK RET).

nano-banana-pro "üst %24 boş" istemlerinde dikey kareye düz renkli bir şerit yapıştırıyor; altındaki
görüntüyle arasında sert yatay çizgi kalıyor. Bu betik dikişi bulur (0,17–0,27 yükseklikte, sütunların
çoğunda ani renk sıçraması), bandı alttaki gök renginden tepeye doğru koyulaşan tek parça gradyanla
doldurur ve dikişin altındaki gök piksellerini yumuşak geçişle karıştırır.

Kullanım:  python dikis_duzelt.py deneme-3d/z6-cam-kese-bocegi        # gorseller/s*.jpg ve klipler/*.mp4
Özgün dosyalar gorseller/_dikisli/ ve klipler/_dikisli/ altına saklanır (yeniden çalıştırınca onlardan kurulur).
"""
import pathlib, shutil, subprocess, sys, json
import numpy as np
from PIL import Image

ARALIK, ESIK = (0.17, 0.27), 0.38

def dikis_bul(a):
    a = a.astype(np.int32); h = a.shape[0]; l, u = int(h * ARALIK[0]), int(h * ARALIK[1])
    d = np.abs(a[l + 1:u] - a[l:u - 1]).sum(2); o = (d > 9).mean(1); i = int(o.argmax())
    return (l + i + 1) if o[i] >= ESIK else None

def gok_mu(px):
    r, g, b = px[..., 0], px[..., 1], px[..., 2]
    return (b > r + 15) & (b > g) & (b > 80)

def doldur(a, s, gecis=40):
    h, w, _ = a.shape; f = a.astype(np.float32)
    satir = f[min(s + 6, h - 1):min(s + 30, h)].reshape(-1, 3); m = gok_mu(satir)
    kenar = np.median(satir[m], 0) if m.mean() > 0.05 else np.median(f[min(s + 6, h - 1)], 0)
    t = (np.arange(s) / max(s, 1))[:, None, None] ** 1.3
    out = f.copy(); out[:s] = kenar * 0.86 * (1 - t) + kenar * t
    for i in range(gecis):
        y = s + i
        if y >= h: break
        al = (i + 1) / (gecis + 1)
        out[y] = np.where(gok_mu(f[y])[:, None], f[y] * al + kenar * (1 - al), f[y])
    return np.clip(out, 0, 255).astype(np.uint8)

def gorsel(p, yedek):
    kaynak = yedek / p.name if (yedek / p.name).exists() else p
    a = np.asarray(Image.open(kaynak).convert("RGB")); s = dikis_bul(a)
    if s is None: return None
    if kaynak == p: yedek.mkdir(exist_ok=True); shutil.copy2(p, yedek / p.name)
    Image.fromarray(doldur(a, s)).save(p, quality=95)
    return round(s / a.shape[0], 3)

def klip(p, yedek):
    kaynak = yedek / p.name if (yedek / p.name).exists() else p
    bilgi = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height,r_frame_rate", "-of", "json", str(kaynak)], capture_output=True, text=True).stdout)["streams"][0]
    w, h, fps = bilgi["width"], bilgi["height"], bilgi["r_frame_rate"]
    ham = subprocess.run(["ffmpeg", "-v", "error", "-i", str(kaynak), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    kareler = np.frombuffer(ham, np.uint8).reshape(-1, h, w, 3)
    ss = [dikis_bul(k) for k in kareler]
    bulunan = [i for i, s in enumerate(ss) if s is not None]
    if len(bulunan) < 0.6 * len(kareler): return None
    for i in range(len(ss)):  # bulunamayan karede en yakın bulunan değer (titreme olmasın)
        if ss[i] is None: ss[i] = ss[min(bulunan, key=lambda j: abs(j - i))]
    if kaynak == p: yedek.mkdir(exist_ok=True); shutil.copy2(p, yedek / p.name)
    gecici = p.with_suffix(".tmp.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
        "-r", fps, "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", str(gecici)],
        stdin=subprocess.PIPE)
    for k, s in zip(kareler, ss): enc.stdin.write(doldur(k, s).tobytes())
    enc.stdin.close(); enc.wait(); gecici.replace(p)
    return round(float(np.median(ss)) / h, 3), len(bulunan), len(kareler)

if __name__ == "__main__":
    k = pathlib.Path(__file__).parent / sys.argv[1]
    for p in sorted((k / "gorseller").glob("s*.jpg")):
        r = gorsel(p, k / "gorseller" / "_dikisli")
        if r: print("görsel", p.name, "dikiş", r)
    for p in sorted((k / "klipler").glob("*.mp4")):
        r = klip(p, k / "klipler" / "_dikisli")
        if r: print("klip", p.name, "dikiş", r)
