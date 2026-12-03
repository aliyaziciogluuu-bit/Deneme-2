"""bolum_kur.py'nin _cekim_taslak.json'undan ve ses sürelerinden cekimler.json kurar (3 Ara 2026).
Aynı sahnenin replikleri klibin ardışık parçalarını oynatır (süreleriyle orantılı, en çok 4,95 sn).
Kullanım: python3 cekim_kur.py <bölüm_klasörü>   → ardından hayvan-kanali/klip_bol.py <klasör>"""
import json, pathlib, subprocess, sys
k = pathlib.Path(sys.argv[1])
taslak = json.loads((k / "_cekim_taslak.json").read_text(encoding="utf-8"))
def sure(i):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(k / "ses" / f"{i:03d}.wav")], capture_output=True, text=True).stdout) + 0.3
sureler = [sure(i) for i in range(len(taslak))]
cekimler, i = [], 0
while i < len(taslak):
    adet = taslak[i]["adet"]; grup = sureler[i:i + adet]
    toplam = sum(grup); olcek = min(1.0, 4.95 / toplam); t = 0.0
    for j in range(adet):
        a, b = round(t, 2), round(min(4.95, t + grup[j] * olcek), 2); t += grup[j] * olcek
        s = taslak[i + j]["sahne"]
        cekimler.append({"n": 1, **({"kesme": True} if cekimler else {}), "gorseller": [{"gorsel": s, "klip": s, "kt": [a, b]}]})
    i += adet
(k / "cekimler.json").write_text(json.dumps({"not": "cekim_kur.py ile kuruldu", "cekimler": cekimler}, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(cekimler), "çekim")
