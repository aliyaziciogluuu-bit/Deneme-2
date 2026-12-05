"""Beluga ses yoğunluğu: alt kesmelere (cekimler.json'daki her alt çekim başı) kısa, alçak olay sesi ekler.
senaryo.json cümle sfx listesine "beluga": true işaretiyle yazar; yeniden çalıştırınca önce eskileri siler.
Kullanım: python3 beluga_ses.py <video klasörü>
"""
import json, pathlib, subprocess, sys

K = pathlib.Path(sys.argv[1])
ARA = 0.3
SESLER = [("freesound/plop.mp3", 0.4), ("freesound/deklansor.mp3", 0.5), ("freesound/cizik.mp3", 0.5),
          ("freesound/kayma.mp3", 0.5), ("freesound/ding.mp3", 0.6), ("freesound/kagit_hisirti.mp3", 0.5)]
sen = json.loads((K / "senaryo.json").read_text(encoding="utf-8"))
plan = json.loads((K / "cekimler.json").read_text(encoding="utf-8"))["cekimler"]
cum = [c for s in sen["sahneler"] for c in s["cumleler"]]


def sure(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


for c in cum:
    c["sfx"] = [e for e in c.get("sfx", []) if not e.get("beluga")]
i, s_i, eklenen = 0, 0, 0
for ci, c in enumerate(plan):
    n = c.get("n", 1)
    D = sum(sure(K / "ses" / f"{k:03d}.wav") for k in range(i, i + n)) + ARA * n
    if ci == len(plan) - 1:
        D += float(sen.get("bitis_sn", 0))
    P = len(c["gorseller"])
    d = D / P
    kayma = 0.0 if ci == 0 else ARA / 2
    hedef = cum[i]
    for j in range(1, P):
        t = round(j * d - kayma, 2)
        if any(abs(e.get("t", 0) - t) < 0.45 for e in hedef["sfx"]):
            continue
        ad, su = SESLER[s_i % len(SESLER)]
        s_i += 1
        hedef["sfx"].append({"ad": ad, "t": t, "db": -23, "sure": su, "beluga": True})
        eklenen += 1
    i += n
(K / "senaryo.json").write_text(json.dumps(sen, ensure_ascii=False, indent=1), encoding="utf-8")
# sayım
olay = [0.0]
bas = 0.0
for k, c in enumerate(cum):
    for e in c["sfx"]:
        olay.append(bas + e.get("t", 0))
    bas += sure(K / "ses" / f"{k:03d}.wav") + ARA
olay += [x for x in []]
print(f"eklenen {eklenen}; ilk 10 sn olay sayısı ≈ {sum(1 for t in olay if t < 10)} (+ cümle arası fısıltılar); toplam ≈ {len(olay)}")
