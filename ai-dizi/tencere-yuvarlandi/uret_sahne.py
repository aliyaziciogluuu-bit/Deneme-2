"""Bir bölümün gorseller.json'undaki sahneleri nano.py ile üretir (stil + istem + son birleştirilir).
Kullanım: python3 uret_sahne.py <bölüm_klasörü> [ad1 ad2 ...]   (görsel başına ≈0,04 $)
Adaylar <bölüm>/adaylar/ altına düşer; denetimden KABUL alan gorseller/ altına kopyalanır."""
import json, pathlib, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
bolum = pathlib.Path(sys.argv[1]).resolve()
secim = set(sys.argv[2:])
d = json.loads((bolum / "gorseller.json").read_text())
nano = pathlib.Path(__file__).resolve().parents[2] / "hayvan-kanali" / "nano.py"
def uret(g):
    istem = f"{d['stil']} {g['istem']} {d['son']}"
    r = subprocess.run(["python3", str(nano), str(bolum), g["ad"], istem, *g["refler"]], capture_output=True, text=True)
    return g["ad"], (r.stdout + r.stderr).strip()[-200:]
isler = [g for g in d["gorseller"] if not secim or g["ad"] in secim]
with ThreadPoolExecutor(4) as ex:
    for ad, cikti in ex.map(uret, isler):
        print(ad, cikti, flush=True)
