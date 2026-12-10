#!/usr/bin/env python3
"""Rakip kanal takibi: YouTube'un herkese açık kanal sayfalarından son videoları ve
izlenmeleri çeker, anlık görüntüyü veri/ altına kaydeder, önceki görüntüyle karşılaştırıp
patlayan (kanal medyanının çok üstündeki) ve en hızlı büyüyen videoları rapor eder.
Kullanım: python3 takip.py  ->  veri/YYYY-MM-DD.json ve rapor/YYYY-MM-DD.md"""
import json, re, subprocess, statistics, datetime, pathlib, time, sys

KOK = pathlib.Path(__file__).resolve().parent
VERI = KOK / "veri"; RAPOR = KOK / "rapor"
VERI.mkdir(exist_ok=True); RAPOR.mkdir(exist_ok=True)

def getir(url, dil):
    hl = "tr" if dil == "tr" else "en"
    r = subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0", "-H", f"Accept-Language: {hl}",
                        "--max-time", "30", f"{url}?hl={hl}&gl={'TR' if hl=='tr' else 'US'}"],
                       capture_output=True, text=True)
    return r.stdout

CARPAN = {"b": 1e3, "bin": 1e3, "k": 1e3, "thousand": 1e3, "mn": 1e6, "milyon": 1e6,
          "m": 1e6, "million": 1e6, "mr": 1e9, "milyar": 1e9, "billion": 1e9, "b.": 1e3}

def sayi(metin):
    """'13 B görüntüleme', '1,2 Mn', '13 thousand views', '1.2M views', '843 views' -> int"""
    if not metin: return None
    m = re.search(r"([0-9]+(?:[.,][0-9]+)?)\s*([A-Za-zçğıöşüÇĞİÖŞÜ.]*)", metin)
    if not m: return None
    n, birim = m.group(1), m.group(2).lower().rstrip(".")
    if birim in CARPAN or birim + "." in CARPAN:
        return int(float(n.replace(",", ".")) * CARPAN.get(birim, 1e3))
    return int(n.replace(",", "").replace(".", ""))

def ayristir(html):
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html)
    if not m: return [], None, None
    d = json.loads(m.group(1)); vids = {}
    def gez(o):
        if isinstance(o, dict):
            if "shortsLockupViewModel" in o:
                v = o["shortsLockupViewModel"]
                vid = v.get("onTap", {}).get("innertubeCommand", {}).get("reelWatchEndpoint", {}).get("videoId")
                acc = v.get("accessibilityText", "")
                parca = acc.rsplit(", ", 1)
                baslik = parca[0] if len(parca) == 2 else acc
                izl = sayi(parca[1]) if len(parca) == 2 else None
                if vid: vids[vid] = {"id": vid, "tur": "short", "baslik": baslik, "izlenme": izl}
            if "videoRenderer" in o:
                v = o["videoRenderer"]
                vids[v["videoId"]] = {"id": v["videoId"], "tur": "uzun",
                    "baslik": "".join(r["text"] for r in v["title"]["runs"]),
                    "izlenme": sayi(v.get("viewCountText", {}).get("simpleText")),
                    "sure": v.get("lengthText", {}).get("simpleText"),
                    "yayin": v.get("publishedTimeText", {}).get("simpleText")}
            if "lockupViewModel" in o:
                v = o["lockupViewModel"]
                md = v.get("metadata", {}).get("lockupMetadataViewModel", {})
                rows = md.get("metadata", {}).get("contentMetadataViewModel", {}).get("metadataRows", [])
                parts = [pp.get("text", {}).get("content", "") for r in rows for pp in r.get("metadataParts", [])]
                sure = re.search(r'"thumbnailBadgeViewModel":\{[^{}]*?"text":"([0-9:]+)"', json.dumps(v))
                vid = v.get("contentId")
                if vid and md.get("title"):
                    vids[vid] = {"id": vid, "tur": "uzun", "baslik": md["title"].get("content", ""),
                                 "izlenme": sayi(parts[0]) if parts else None,
                                 "yayin": parts[1] if len(parts) > 1 else None,
                                 "sure": sure.group(1) if sure else None}
            for x in o.values(): gez(x)
        elif isinstance(o, list):
            for x in o: gez(x)
    gez(d)
    abone = re.search(r'"content":"([0-9.,]+\s*[A-Za-zçğıöşü]*)\s*(?:abone|subscribers)', html)
    ad = re.search(r'<meta property="og:title" content="([^"]+)"', html)
    return list(vids.values()), (sayi(abone.group(1)) if abone else None), (ad.group(1) if ad else None)

def kanal_cek(handle, dil):
    tum = {}; abone = ad = None
    for sekme in ("videos", "shorts"):
        v, a, n = ayristir(getir(f"https://www.youtube.com/{handle}/{sekme}", dil))
        abone = abone or a; ad = ad or n
        for x in v: tum.setdefault(x["id"], x)
        time.sleep(1.5)
    return {"handle": handle, "ad": ad, "abone": abone, "videolar": list(tum.values())}

def main():
    bugun = datetime.date.today().isoformat()
    cfg = json.loads((KOK / "rakipler.json").read_text())
    snap = {"tarih": bugun, "kanallar": {}}
    for bizim, c in cfg.items():
        for h in c["rakipler"]:
            try: snap["kanallar"][h] = dict(kanal_cek(h, c["dil"]), bizim=bizim)
            except Exception as e: snap["kanallar"][h] = {"handle": h, "hata": str(e), "bizim": bizim}
    (VERI / f"{bugun}.json").write_text(json.dumps(snap, ensure_ascii=False, indent=1))
    onceki = sorted(p for p in VERI.glob("*.json") if p.stem < bugun)
    eski = json.loads(onceki[-1].read_text()) if onceki else None
    satir = [f"# Rakip takip raporu — {bugun}", ""]
    if eski: satir.append(f"Karşılaştırma: {eski['tarih']} görüntüsüyle.\n")
    for bizim in cfg:
        satir.append(f"## {bizim}\n")
        for h in cfg[bizim]["rakipler"]:
            k = snap["kanallar"][h]
            if "hata" in k or not k.get("videolar"):
                satir.append(f"### {h}\nVeri alınamadı.\n"); continue
            vs = [v for v in k["videolar"] if v.get("izlenme") is not None]
            medt = {t: statistics.median([v["izlenme"] for v in vs if v["tur"] == t])
                    for t in ("short", "uzun") if any(v["tur"] == t for v in vs)}
            ek = eski["kanallar"].get(h) if eski else None
            abone = k.get("abone")
            abone_txt = f"{abone:,}" if isinstance(abone, int) else "?"
            if ek and isinstance(ek.get("abone"), int) and isinstance(abone, int):
                abone_txt += f" ({abone - ek['abone']:+,} önceki görüntüden beri)"
            satir.append(f"### {k.get('ad') or h} ({h})")
            satir.append("Abone: " + abone_txt + " · medyan izlenme: " +
                         ", ".join(f"{t} {int(m):,} ({sum(v['tur']==t for v in vs)} video)" for t, m in medt.items()) + "\n")
            pat = sorted([v for v in vs if medt.get(v["tur"]) and v["izlenme"] >= 3 * medt[v["tur"]]],
                         key=lambda v: -v["izlenme"] / medt[v["tur"]])[:6]
            if pat:
                satir.append("**Patlayanlar (kendi türünün medyanının 3 katı ve üstü):**")
                for v in pat:
                    ek_bilgi = f", {v['sure']}" if v.get("sure") else ""
                    satir.append(f"- {v['baslik']} — {v['izlenme']:,} ({v['izlenme']/medt[v['tur']]:.1f}× medyan, {v['tur']}{ek_bilgi}) https://youtu.be/{v['id']}")
            if ek and ek.get("videolar"):
                eskiv = {v["id"]: v.get("izlenme") for v in ek["videolar"]}
                buy = [(v, v["izlenme"] - eskiv[v["id"]]) for v in vs if eskiv.get(v["id"]) is not None]
                buy = sorted([b for b in buy if b[1] > 0], key=lambda b: -b[1])[:3]
                yeni = [v for v in vs if v["id"] not in eskiv]
                if buy:
                    satir.append("**Bu dönemde en hızlı büyüyenler:**")
                    for v, d in buy: satir.append(f"- {v['baslik']} — +{d:,} https://youtu.be/{v['id']}")
                if yeni: satir.append(f"Yeni video: {len(yeni)}")
            satir.append("")
    (RAPOR / f"{bugun}.md").write_text("\n".join(satir))
    print("\n".join(satir))

if __name__ == "__main__":
    main()
