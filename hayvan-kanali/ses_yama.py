"""Tek cümleyi yeniden seslendirip SAHNE KAYDINA yamalar (13 Ara).
Neden: dogal_akis'ta sahne kaydı (ses/sahne_NN.wav) kesilmeden çalınır. `seslendir_bulut.py --cumle i` yalnız NNN.wav'ı
yeniler; sahne kaydında eski okuma kalır ve o sahne eski (kesik) yönteme düşer. Bütün sahneyi yeniden okutmak ise
başka cümlelerde yeni hatalar doğuruyor (boz ayı: 4 tur). Bu betik eski cümlenin sahne kaydındaki yerini bulur,
cümleyi tek başına yeniden okutur ve yeni sesi sahne kaydında eskisinin yerine koyar (öncesi ve sonrasındaki nefesler kalır).
Kullanım: python ses_yama.py 17-boz-ayi 103 204   (Whisper'lı Python ile)
"""
import json, pathlib, subprocess, sys
import numpy as np, soundfile as sf
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import video

KOK = pathlib.Path(__file__).parent
klasor = KOK / sys.argv[1]
hedefler = [int(x) for x in sys.argv[2:]]
sen = json.loads((klasor / "senaryo.json").read_text(encoding="utf-8"))
sayilar = [len(s["cumleler"]) for s in sen["sahneler"]]
bas = np.cumsum([0] + sayilar)
yer = {}
for i in hedefler:
    sk = int(np.searchsorted(bas, i, side="right") - 1)
    of = video.dogal_yerlesim(klasor, sk, int(bas[sk]), sayilar[sk])
    if of is None:
        raise SystemExit(f"{i}: sahne {sk} kaydında cümleler bulunamadı (zaten tek başına okunmuş olabilir)")
    yer[i] = (sk, of[1][i - bas[sk]])  # dogal_yerlesim (sahne, [(ofset, süre)]) döndürür
subprocess.run([sys.executable, str(KOK / "seslendir_bulut.py"), sys.argv[1], "--cumle", *map(str, hedefler)], check=True)
rapor_yolu = klasor / "ses" / "rapor.json"
rapor = json.loads(rapor_yolu.read_text(encoding="utf-8"))
for i in sorted(hedefler, reverse=True):  # sondan başa: önceki ofsetler kaymasın
    sk, (o, uz) = yer[i]
    yol = klasor / "ses" / f"sahne_{sk:02d}.wav"
    sahne, sr = sf.read(yol, dtype="float32")
    yeni, sr2 = sf.read(klasor / "ses" / f"{i:03d}.wav", dtype="float32")
    assert sr == sr2, "örnekleme hızı farklı"
    a, b = int(o * sr), int((o + uz) * sr)
    sf.write(yol, np.concatenate([sahne[:a], yeni, sahne[b:]]), sr)
    rapor[f"{i:03d}"].pop("tek_basina", None)
    rapor[f"{i:03d}"]["yama"] = f"sahne_{sk:02d}.wav içine yamandı ({o:.2f} sn)"
    print(f"{i:03d}: sahne {sk} kaydına yamandı ({o:.2f}–{o + uz:.2f} sn → {len(yeni) / sr:.2f} sn), uygun={rapor[f'{i:03d}']['uygun']}")
rapor_yolu.write_text(json.dumps(rapor, ensure_ascii=False, indent=1), encoding="utf-8")
