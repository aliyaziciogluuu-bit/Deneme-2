"""Melo 2.0 klasörü kurar: python3 kur.py plan.json  (deneme-3d içinde çalıştır)"""
import json, os, pathlib, shutil, sys
p = json.load(open(sys.argv[1]))
eski, yeni = pathlib.Path(p["eski"]), pathlib.Path(p["yeni"])
(yeni / "klipler").mkdir(parents=True, exist_ok=True)
s = json.load(open(eski / "senaryo.json"))
s["sahneler"][0]["cumleler"] = [({"yazi": c} if isinstance(c, str) else c) for c in p["cumleler"]]
for k, v in p.get("senaryo", {}).items():
    s[k] = v
s["melo"] = p["melo"]
s.update({"ara_cumle": 0.15, "giris_sn": 0.1, "bitis_sn": 1.4})
(yeni / "senaryo.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
cek, n = [], 0
for i, cekim in enumerate(p["cekimler"]):
    gor = []
    for j, g in enumerate(cekim):
        kaynak, t0, t1 = g[0], g[1], g[2]
        o = g[3] if len(g) > 3 else {}
        n += 1
        ad = f"o{n}"
        hedef = yeni / "klipler" / f"{ad}.mp4"
        if hedef.is_symlink() or hedef.exists():
            hedef.unlink()
        os.symlink(os.path.relpath((eski / kaynak).resolve(), hedef.parent), hedef)
        d = {"klip": ad, "kt": [t0, t1], "kx": 0.5, "kz": 1.15, "ky": 0.5,
             "zoom": [1.0, 1.05] if j == 0 else [1.1, 1.15]}
        d.update(o)
        gor.append(d)
    cek.append({"n": 1, "kesme": True, "gorseller": gor})
(yeni / "cekimler.json").write_text(json.dumps({"cekimler": cek}, ensure_ascii=False, indent=1), encoding="utf-8")
print("kuruldu", yeni, len(p["cumleler"]), "cümle,", n, "çekim")
