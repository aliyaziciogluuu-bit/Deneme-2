"""Uzun video için müzik + olay sesi altlığı kurar (25.12.2026, Gustave; kanal sahibi: "orijinaldeki gerilim müziği ve su/metal sesleri").

Kullanım:  python3 ambiyans_kur.py 21-gustave-timsah
- Müzik: senaryo.json "ambiyans_kur": {"muzik": "../sesler/boz_muzik_km.ogg", "muzik_db": -6, "olaylar": [...]}
- Olay: {"cumle": 0, "ad": "freesound/yagmur_gok.mp3", "t": -0.5, "db": -8, "sure": 6}  (t: cümle başına göre sn)
  ya da {"kelime": "kafes", "ad": ..., "en_cok": 4}  → yazısında kelime geçen cümlelere (en çok n kez, aralarında ≥25 sn)
- Çıktı: footage/ambiyans.wav (video uzunluğunda). video.py "ambiyans" alanı bu dosyayı konuşma altında bastırarak çalar.
Cümle zamanları video.py çizelgesinden alınır: ses değişirse yeniden çalıştır (hat.py öncesi).
"""
import json
import pathlib
import subprocess
import sys

KOK = pathlib.Path(__file__).parent
EFEKT = KOK / "sesler" / "efekt"


def main():
    k = KOK / sys.argv[1]
    import video
    cumleler, toplam, _, sen = video.cizelge(k)
    duz = [c["yazi"] for s in sen["sahneler"] for c in s["cumleler"]]
    ay = sen["ambiyans_kur"]
    olaylar = []
    for o in ay.get("olaylar", []):
        if "cumle" in o:
            hedef = [o["cumle"]]
        else:
            hedef, son = [], -99.0
            for i, y in enumerate(duz):
                if o["kelime"].lower() in y.lower() and cumleler[i]["bas"] >= o.get("sonra", 0) and cumleler[i]["bas"] - son >= o.get("aralik", 25):
                    hedef.append(i); son = cumleler[i]["bas"]
            hedef = hedef[: o.get("en_cok", 3)]
            if not hedef:  # 25.12 KK tur 4: 'ırmağ' hiç eşleşmemişti, sessizce geçmesin
                sys.exit(f"HATA: '{o['kelime']}' hiçbir cümleye yerleşmedi ({o['ad']})")
        for i in hedef:
            olaylar.append((o["ad"], max(cumleler[i]["bas"] + o.get("t", 0.0), 0), o.get("db", -10), o.get("sure", 5), o.get("ofs", 0)))
    girdi = ["-stream_loop", "-1", "-i", str((k / ay["muzik"]).resolve())]
    filtre = [f"[0:a]aresample=48000,aformat=channel_layouts=stereo,{ay['muzik_filtre'] + ',' if ay.get('muzik_filtre') else ''}volume={ay.get('muzik_db', -6)}dB,atrim=0:{toplam:.2f}"
              + (f",volume='if(lt(t,{cumleler[-1]['bit']:.2f}),1,min(1+{10 ** (ay['son_db'] / 20) - 1:.3f}*(t-{cumleler[-1]['bit']:.2f})/1.5,{10 ** (ay['son_db'] / 20):.3f}))':eval=frame" if ay.get("son_db") else "")
              + "[m]"]  # son_db: anlatım bitince müzik yükselir (25.12 KK tur 4: final çok kısıktı)
    for j, (ad, t, db, sure, ofs) in enumerate(olaylar, start=1):
        girdi += ["-i", str(EFEKT / ad)]
        ms = int(t * 1000)
        filtre.append(f"[{j}:a]aresample=48000,aformat=channel_layouts=stereo,atrim={ofs}:{ofs + sure},asetpts=PTS-STARTPTS,afade=t=in:d=0.4,"
                      f"afade=t=out:st={max(sure - 1.0, 0)}:d=1.0,volume={db}dB,adelay={ms}|{ms}[e{j}]")
    filtre.append("[m]" + "".join(f"[e{j}]" for j in range(1, len(olaylar) + 1))
                  + f"amix=inputs={len(olaylar) + 1}:duration=first:normalize=0,atrim=0:{toplam:.2f}[a]")
    cikti = k / "footage" / "ambiyans.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *girdi, "-filter_complex", ";".join(filtre), "-map", "[a]", str(cikti)], check=True)
    print(f"{cikti}: {toplam:.0f} sn, {len(olaylar)} olay sesi")
    for ad, t, db, _, _o in olaylar:
        print(f"  {t:7.1f} sn  {ad}  {db} dB")


if __name__ == "__main__":
    main()
