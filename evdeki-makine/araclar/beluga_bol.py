"""Evdeki Makine (ZK kopyası) videolarına Beluga temposu: her çekimi ≤1,45 sn alt çekimlere böler, dönüşümlü yakınlaştırma vuruşu.
Kullanım: python3 beluga_bol.py <video klasörü>
cekimler_beluga_oncesi.json yedeğinden okur (yoksa oluşturur); klipler/<ad>__<a>_<b>.mp4 alt klipleri üretir.
"""
import json, math, pathlib, shutil, subprocess, sys

K = pathlib.Path(sys.argv[1])
MAX = 1.45
ARA = 0.3
yedek = K / "cekimler_beluga_oncesi.json"
if not yedek.exists():
    shutil.copy(K / "cekimler.json", yedek)
plan = json.loads(yedek.read_text(encoding="utf-8"))
sen = json.loads((K / "senaryo.json").read_text(encoding="utf-8"))
gj = json.loads((K / "gorseller.json").read_text(encoding="utf-8"))
bas = {g["ad"]: g.get("bas") for g in (gj["gorseller"] if isinstance(gj, dict) else gj)}
ozel = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}  # {"klip": {"q": 3, "bas": 1.0}}


def sure(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


sesler = [sure(K / "ses" / f"{i:03d}.wav") for i in range(len(list((K / "ses").glob("0*.wav"))))]
i = 0
yeni = []
for ci, c in enumerate(plan["cekimler"]):
    n = c.get("n", 1)
    D = sum(sesler[i:i + n]) + ARA * n + (float(sen.get("bitis_sn", 0)) if ci == len(plan["cekimler"]) - 1 else 0)
    i += n
    G = c["gorseller"]
    P = max(len(G), math.ceil(D / MAX))
    q = [ozel.get(g.get("klip"), {}).get("q") for g in G]
    kalan = P - sum(x for x in q if x)
    bos = [j for j, x in enumerate(q) if not x]
    for k, j in enumerate(bos):
        q[j] = kalan // len(bos) + (1 if k < kalan % len(bos) else 0)
    P = sum(q)
    d = D / P
    alt = []
    for g, qq in zip(G, q):
        if not g.get("klip"):
            alt += [dict(g)] * qq
            continue
        kaynak = K / "klipler" / f"{g['klip']}.mp4"
        L = sure(kaynak)
        a0 = ozel.get(g["klip"], {}).get("bas", (g.get("kt") or [0])[0])
        bkz, bkx, bky = g.get("kz", 1.0), g.get("kx", 0.5), g.get("ky", 0.5)
        b = bas.get(g["gorsel"])
        for j in range(qq):
            a = round(min(a0 + j * d, max(0.0, L - d - 0.02)), 2)
            e = round(min(a + d + 0.2, L), 2)
            ad = f"{g['klip']}__{a:g}_{e:g}".replace(".", "p")
            hedef = K / "klipler" / f"{ad}.mp4"
            if not hedef.exists():
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(e), "-i", str(kaynak),
                                "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-an", str(hedef)], check=True)
            s = {"gorsel": g["gorsel"], "klip": ad}
            if j % 2 == 0:
                if bkz > 1.0:
                    s.update(kz=bkz, kx=bkx, ky=bky)
            else:  # yakınlaştırma vuruşu
                kz = round(bkz + 0.3, 2)
                if b:
                    by = b[1]
                    ky = by - (0.38 - by) / (kz - 1)
                    ky = round(min(max(ky, 0.0), 1.0), 3)
                    s.update(kz=kz, kx=round(b[0], 3), ky=ky)
                else:
                    s.update(kz=round(bkz + 0.25, 2), kx=0.5, ky=0.5)
            alt.append(s)
    yc = {k: v for k, v in c.items() if k != "gorseller"}
    yc["gorseller"] = alt
    yeni.append(yc)
    print(f"çekim {ci + 1}: {D:.2f} sn → {P} parça × {d:.2f} sn")
(K / "cekimler.json").write_text(json.dumps({"cekimler": yeni}, ensure_ascii=False, indent=1), encoding="utf-8")
