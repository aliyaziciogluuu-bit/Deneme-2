"""cekimler.json'daki klip çekimlerine yakınlaştırma (kz/kx/ky) ve kt sınırı ekler (3 Ara 2026).
Kullanım: python3 yakinlas.py <bölüm> '{"s03": [1.7, 0.65, 0.42], ...}' ['{"s10": 1.4}']  → [kz, merkez_x, merkez_y], ikinci sözlük: kt üst sınırı"""
import json, pathlib, sys
k = pathlib.Path(sys.argv[1]); z = json.loads(sys.argv[2]); ust = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
d = json.loads((k / "cekimler.json").read_text(encoding="utf-8"))
for c in d["cekimler"]:
    for g in c["gorseller"]:
        s = g["gorsel"]
        if s in z:
            kz, cx, cy = z[s]; f = 1 / kz
            g.update(kz=kz, kx=round(min(1, max(0, (cx - f / 2) / (1 - f))), 3), ky=round(min(1, max(0, (cy - f / 2) / (1 - f))), 3))
        if s in ust and g.get("kt"):
            a, b = g["kt"]; tavan = ust[s]
            if b > tavan:  # aralığı tavana sığacak şekilde orantılı daralt
                oran = tavan / max(c2["gorseller"][0]["kt"][1] for c2 in d["cekimler"] if c2["gorseller"][0]["gorsel"] == s)
                g["kt"] = [round(a * oran, 2), round(b * oran, 2)]
(k / "cekimler.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("tamam")
