"""Aynı klip birden çok çekimde farklı 'kt' aralıklarıyla kullanılıyorsa her aralığı ayrı dosyaya böler (1 Aralık).

video.py klip önbelleğini klip adına göre tuttuğu için aynı klibin ikinci kullanımı da ilk 'kt' aralığını oynatıyordu
(k6'da c3 ve c6). Bu betik klipler/<ad>__<bas>_<bit>.mp4 dosyalarını üretir ve cekimler.json'da o çekimlerin 'klip'
adını değiştirip 'kt'yi kaldırır. Tek kullanımlı kliplere dokunmaz.
Kullanım: python3 klip_bol.py deneme-3d/k6-kedi-dili-zack
"""
import collections, json, pathlib, subprocess, sys

KOK = pathlib.Path(__file__).parent
klasor = KOK / sys.argv[1]
yol = klasor / "cekimler.json"
veri = json.loads(yol.read_text(encoding="utf-8"))
cekimler = [g for c in veri["cekimler"] for g in (c.get("gorseller") or [c]) if isinstance(g, dict) and g.get("klip")]
kullanim = collections.defaultdict(set)
for g in cekimler:
    kullanim[g["klip"]].add(tuple(g["kt"]) if g.get("kt") else None)
degisen = 0
for g in cekimler:
    if len(kullanim[g["klip"]]) > 1 and g.get("kt"):
        a, b = g["kt"]
        yeni = f"{g['klip']}__{a:g}_{b:g}".replace(".", "p")
        hedef = klasor / "klipler" / f"{yeni}.mp4"
        if not hedef.exists():
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", str(klasor / "klipler" / f"{g['klip']}.mp4"),
                            "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-an", str(hedef)], check=True)
        g["klip"] = yeni
        g.pop("kt")
        degisen += 1
yol.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
print("bölünen çekim:", degisen)
