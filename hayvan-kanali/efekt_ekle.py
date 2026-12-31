"""Bitmiş bir Shorts'a sahne geçişlerinde ses efekti ekler (Zack D. Films tarzı tempo).

Kullanım:  python efekt_ekle.py deneme-3d/s3-geko-tavan [--parilti 3,4] [--seviye -14]
- Çekim geçişleri video.py çizelgesinden alınır; her geçişe hafif bir "whoosh" konur.
- --parilti: verilen sahne numaralarının (1'den başlar) başına ince bir parıltı eklenir (röntgen/kesit açılışı).
- Videonun ilk anına kısa bir "pop" konur (kaydırmayı durduran vurgu).
Özgün dosya video_efektsiz.mp4 olarak saklanır; yeniden çalıştırınca her zaman onun üstüne kurulur.
Efektler sesler/efekt/ altında, kanalın kendi sentezi (telifsiz).
"""
import argparse
import pathlib
import shutil
import subprocess

KOK = pathlib.Path(__file__).parent
EFEKT = KOK / "sesler" / "efekt"


def gecisler(klasor: pathlib.Path):
    """Çekim geçiş zamanları, video.py'nin kendi çizelgesinden (geçişler yumuşak olduğu için görüntüden bulunamıyor)."""
    import video
    cumleler, toplam, _, senaryo = video.cizelge(klasor)
    plan = video.cekimleri_kur(klasor, cumleler, toplam)
    basla = [c["bas"] for c in cumleler]  # 1 Ara: cümle başındaki kesme alt çekim sayılmaz (Zack tarzı sert kesmede de efekt/glitch olsun)
    return [(c["bas"], bool(c.get("kesme")) and not any(abs(c["bas"] - b) < 0.45 for b in basla)) for c in plan[1:]]  # kesme: hızlı kurgudaki alt çekim


def main():
    p = argparse.ArgumentParser()
    p.add_argument("klasor")
    p.add_argument("--parilti", default="")
    p.add_argument("--seviye", type=float, default=-14.0, help="efektlerin dB düzeyi (anlatımın altında)")
    p.add_argument("--whoosh", dest="yumusak", action="store_false", help="eski güçlü whoosh (varsayılan: yumuşak fısıltı)")
    p.add_argument("--sert", action="store_true", help="18 Ara Melo 2.0: kesmelerde geçiş sesi yok (yalnız cümle sfx'leri)")
    p.add_argument("--muzik", default=None, help="sesler/muzik/ altındaki altlık (ör. lyria_merak); verilmezse senaryo.json 'muzik' alanı")
    p.add_argument("--muzik-seviye", type=float, default=-21.0, help="müziğin dB düzeyi; konuşma sırasında ayrıca bastırılır")
    p.add_argument("--muziksiz", action="store_true", help="18 Ara: müziksiz kopya (video_MUZIKSIZ.mp4); şarkı YouTube Shorts düzenleyicisinde eklenecek")
    g = p.parse_args()
    k = KOK / g.klasor
    asil, yedek = k / ("video_MUZIKSIZ.mp4" if g.muziksiz else "video.mp4"), k / "video_efektsiz.mp4"
    if not yedek.exists():
        shutil.copy2(asil, yedek)
    # 10.12.2026 (Avlu): hat.py uret durunca eski efektsiz kopyadan efekt basılıp video.mp4'ün tarihi yenileniyor,
    # son_kontrol'ün tazelik testi eski kurguyu yeni sanıyordu. Kurgu girdileri efektsiz kopyadan yeniyse dur.
    girdiler = [k / "senaryo.json", k / "cekimler.json", *(k / "ses").glob("[0-9][0-9][0-9].wav"),
                *(k / "gorseller").glob("*.jpg"), *(k / "klipler").glob("*.mp4")]
    eskimis = [p.name for p in girdiler if p.exists() and p.stat().st_mtime > yedek.stat().st_mtime + 1]
    if eskimis:
        raise SystemExit(f"Efekt eklenmedi: kurgu eski (efektsiz kopyadan sonra değişen: {eskimis[:6]}). Önce python3 hat.py uret {g.klasor}")
    plan = gecisler(k)
    kesimler = [t for t, _ in plan]
    sahne_bas = [0.0] + kesimler
    olaylar = [] if g.sert else [("pop.wav", 0.0, g.seviye + 2)]
    for i, (t, alt) in enumerate(plan):
        if alt or g.sert:  # cümle içindeki sert kesme: efekt yok (28 Kasım); --sert: hiçbir kesmede yok (18 Ara Melo 2.0)
            continue
        if g.yumusak:  # cümle aralarındaki kesmede kısa, alçak "fısıltı"
            olaylar.append(("fisilti.wav", max(t - 0.16, 0), g.seviye - 6))  # konuşma başlamadan biter (kısa ilk kelimeyi maskelemesin)
        else:
            olaylar.append(("whoosh.wav" if i % 2 == 0 else "whoosh_ters.wav", max(t - 0.12, 0), g.seviye))  # konuşma bittikten sonra başlasın (ara/2 = 0,175 sn)
    for n in [int(x) for x in g.parilti.split(",") if x.strip()]:
        if 1 <= n <= len(sahne_bas):
            olaylar.append(("parilti.wav", sahne_bas[n - 1] + 0.1, g.seviye - 4))
    # 1 Ara: cümleye bağlı olay sesleri (Zack tarzı). senaryo.json cümlesinde
    #   "sfx": [{"ad": "freesound/yalama_kisa.mp3", "t": 0.1, "db": -16, "sure": 2.0}]  (t: cümle başına göre sn)
    import json as _json
    import video as _video
    _cumleler, _, _, _sen = _video.cizelge(k)
    _duz = [c for s in _sen.get("sahneler", []) for c in s.get("cumleler", [])]
    for _i, _c in enumerate(_cumleler):
        for _e in (_duz[_i].get("sfx", []) if _i < len(_duz) else []):
            olaylar.append((_e["ad"], max(_c["bas"] + _e.get("t", 0.0), 0), _e.get("db", g.seviye), _e.get("sure")))
    girdiler, filtre, etiketler = ["-i", str(yedek)], [], []
    for j, olay in enumerate(olaylar, start=1):
        dosya, t, db = olay[:3]
        sure_e = olay[3] if len(olay) > 3 else None
        girdiler += ["-i", str(EFEKT / dosya)]
        ms = int(t * 1000)
        kes = f"atrim=0:{sure_e},afade=t=out:st={max(sure_e - 0.25, 0)}:d=0.25," if sure_e else ""
        filtre.append(f"[{j}:a]aformat=channel_layouts=stereo,{kes}volume={db}dB,adelay={ms}|{ms}[e{j}]")
        etiketler.append(f"[e{j}]")
    import json
    muzik = None if g.muziksiz else (g.muzik or json.loads((k / "senaryo.json").read_text(encoding="utf-8")).get("muzik"))
    g.muzik_seviye = json.loads((k / "senaryo.json").read_text(encoding="utf-8")).get("muzik_db", g.muzik_seviye)  # 1 Ara
    ana = "[0:a]"
    if muzik:  # müzik altlığı: döngüde çalar, konuşma varken sidechain ile bastırılır, sonda 1 sn kısılarak biter
        yol = next((KOK / "sesler" / "muzik").glob(muzik + ".*"))
        sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(yedek)],
                                    capture_output=True, text=True, check=True).stdout)
        m = len(girdiler) // 2
        girdiler += ["-stream_loop", "-1", "-i", str(yol)]
        filtre.append("[0:a]asplit=2[konus][anahtar]")
        dongu = bool(json.loads((k / "senaryo.json").read_text(encoding="utf-8")).get("dongu"))  # 26.12: döngülü Shorts'ta müzik sonda kısılmaz (bitti sinyali vermesin)
        solma = "afade=t=in:d=0.03,afade=t=out:st={:.2f}:d=0.03".format(max(sure - 0.03, 0)) if dongu else \
            "afade=t=in:d=0.3,afade=t=out:st={:.2f}:d=1.2".format(max(sure - 1.2, 0))
        if json.loads((k / "senaryo.json").read_text(encoding="utf-8")).get("muzik_dikissiz"):
            # 29.12.2026 (m47): müzik başa kesintisiz döner. Son 1,2 sn, başlangıçtan hemen önceki müziğe geçer;
            # böylece son örnek ile ilk örnek aynı kaydın art arda gelen parçalarıdır, solma gerekmez.
            g_, b_ = 1.2, 4.0  # geçiş süresi, kayıtta başlangıç
            filtre.append(f"[{m}:a]aformat=channel_layouts=stereo,asplit=2[dk1][dk2]")
            filtre.append(f"[dk1]atrim={b_}:{b_ + sure:.4f},asetpts=PTS-STARTPTS,afade=t=out:st={sure - g_:.4f}:d={g_}:curve=qsin[dk3]")
            filtre.append(f"[dk2]atrim={b_ - g_}:{b_},asetpts=PTS-STARTPTS,afade=t=in:d={g_}:curve=qsin,adelay={int((sure - g_) * 1000)}:all=1[dk4]")
            filtre.append("[dk3][dk4]amix=inputs=2:duration=first:normalize=0[dk5]")
            kaynak_m, solma = "dk5", "anull"
        else:
            kaynak_m = f"{m}:a"
        filtre.append(f"[{kaynak_m}]aformat=channel_layouts=stereo,volume={g.muzik_seviye}dB,atrim=0:{sure:.2f},{solma}[muz0]")
        oran = json.loads((k / "senaryo.json").read_text(encoding="utf-8")).get("muzik_oran", 6)  # 18 Ara: Melo gibi duyulur müzik için daha az bastırma
        filtre.append(f"[muz0][anahtar]sidechaincompress=threshold=0.03:ratio={oran}:attack=20:release=350[muz]")
        ana, etiketler = "[konus]", etiketler + ["[muz]"]
    filtre.append(f"{ana}{''.join(etiketler)}amix=inputs={len(etiketler) + 1}:duration=first:normalize=0,"
                  f"loudnorm=I=-14.5:TP=-1.5:LRA=11[a]")
    # 1 Ara: Zack tarzı kısa renk kayması (glitch) cümle geçişlerinde; senaryo.json "glitch": true
    gecis_t = [t for t, alt in plan if not alt]
    # 2 Ara: açılış vuruşu — ilk 0,4 sn görüntü %7 yakından başlayıp normale açılır (akışta parmağı durduran hareket;
    # kedi dili izleyicinin %48,6'sı kaydırıp geçti). Zack stilinde varsayılan; senaryo "acilis_vurus": false kapatır.
    vurus = _sen.get("acilis_vurus", _sen.get("altyazi_stili") == "zack")
    zincir = []
    if _sen.get("glitch") and gecis_t:
        aral = "+".join(f"between(t,{max(t - 0.05, 0):.2f},{t + 0.10:.2f})" for t in gecis_t)
        zincir.append(f"rgbashift=rh=-14:bh=14:enable='{aral}',noise=alls=16:allf=t:enable='{aral}'")
    if vurus:
        zincir.append("scale=w='trunc(iw*if(lt(t,0.4),1.07-0.175*t,1)/2)*2':h=-2:eval=frame,crop=1080:1920")
    # 3 Ara: karanlık açılışı aydınlat — senaryo "acilis_parlak": true → ilk 1,8 sn parlaklık/kontrast/doygunluk artar,
    # sonra 0,4 sn'de normale döner (telefonda karanlık ilk kare kaydırılıyor).
    if _sen.get("acilis_parlak"):
        zincir.append("eq=brightness=0.07:contrast=1.18:saturation=1.3:enable='lt(t,1.8)',"
                      "eq=brightness=0.035:contrast=1.09:saturation=1.15:enable='between(t,1.8,2.2)'")
    if zincir:
        filtre.append(f"[0:v]{','.join(zincir)}[v]")
        video_esle, video_kod = "[v]", ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p"]
    else:
        video_esle, video_kod = "0:v", ["-c:v", "copy"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *girdiler, "-filter_complex", ";".join(filtre),
                    "-map", video_esle, "-map", "[a]", *video_kod, "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    str(asil)], check=True)
    print(f"{len(kesimler)} geçiş bulundu: {', '.join(f'{t:.1f}' for t in kesimler)} sn; {len(olaylar)} efekt eklendi → {asil.name}")


if __name__ == "__main__":
    main()
