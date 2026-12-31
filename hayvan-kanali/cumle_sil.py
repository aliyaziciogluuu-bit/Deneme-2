"""Seslendirilmiş bir videodan cümle siler, sesi yeniden okutmadan (14 Ara).
Neden: kanal sahibi "akışı bozan her şey çıkar" dedi; dogal_akis'ta sahne kaydı (ses/sahne_NN.wav) kesilmeden
çalındığı için cümleyi yalnız senaryodan silmek yetmez, sahne kaydından da kesilmesi gerekir.
Yaptığı:
  1) silinecek cümlenin sahne kaydındaki yerini video.dogal_yerlesim ile bulur;
  2) cümleyi ve ardındaki duraklamayı (bir sonraki cümlenin başına kadar) sahne kaydından keser;
     sahnenin son cümlesiyse önceki cümlenin bitişinden kendi bitişine kadar keser;
  3) ses/NNN.wav dosyalarını ve ses/rapor.json anahtarlarını yeniden numaralar;
  4) senaryo.json ve cekimler.json'dan o cümleyi çıkarır (n=1 girdisi silinir, n>1 ise n bir azalır).
Sonra `python3 hat.py uret <video>` ile video ve son kontrol yeniden yapılır.
Kullanım: python cumle_sil.py 17-boz-ayi 20 21 22    (Whisper'lı Python gerekmez; numpy + soundfile)
"""
import json, pathlib, sys
import numpy as np, soundfile as sf
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import video

KOK = pathlib.Path(__file__).parent
klasor = KOK / sys.argv[1]
sil = sorted({int(x) for x in sys.argv[2:]})
sen_yol, cek_yol = klasor / "senaryo.json", klasor / "cekimler.json"
sen_ham = sen_yol.read_text(encoding="utf-8")
sen = json.loads(sen_ham)
sayilar = [len(s["cumleler"]) for s in sen["sahneler"]]
bas = np.cumsum([0] + sayilar)
toplam = int(bas[-1])
assert all(0 <= i < toplam for i in sil), "cümle numarası aralık dışında"

# 1-2) sahne kayıtlarından kes (her sahnede ofsetler kesmeden ÖNCE bulunur, sondan başa kesilir)
kesimler = {}
for i in sil:
    sk = int(np.searchsorted(bas, i, side="right") - 1)
    kesimler.setdefault(sk, []).append(i)
for sk, liste in kesimler.items():
    of = video.dogal_yerlesim(klasor, sk, int(bas[sk]), sayilar[sk])
    if of is None:
        # 29 Ara (kurt): bu sahne zaten cümle dosyalarıyla çalınıyor (tek cümle yeniden okutulmuş);
        # sahne kaydı kullanılmadığı için kesmeye gerek yok, yalnız dosyalar ve senaryo güncellenir.
        print(f"sahne {sk}: sahne kaydı kullanılmıyor, kesilmedi (cümle dosyaları kullanılır)")
        continue
    _, ofs = of
    yol = klasor / "ses" / f"sahne_{sk:02d}.wav"
    sahne, sr = sf.read(yol, dtype="float32")
    araliklar = []
    for i in liste:
        j = i - int(bas[sk])
        o, uz = ofs[j]
        if j + 1 < len(ofs):
            a, b = o, ofs[j + 1][0]
        else:
            a, b = (ofs[j - 1][0] + ofs[j - 1][1]) if j > 0 else o, o + uz
        araliklar.append((int(a * sr), int(b * sr)))
    for a, b in sorted(araliklar, reverse=True):
        sahne = np.concatenate([sahne[:a], sahne[b:]])
    sf.write(yol, sahne, sr)
    print(f"sahne {sk}: {len(liste)} cümle kesildi ({sum(b - a for a, b in araliklar) / sr:.1f} sn)")

# 3) ses dosyaları ve rapor
ses = klasor / "ses"
rapor_yolu = ses / "rapor.json"
rapor = json.loads(rapor_yolu.read_text(encoding="utf-8"))
yeni_rapor, yeni_no = {}, 0
for i in range(toplam):
    eski = f"{i:03d}"
    dosyalar = [d for d in ses.glob(f"{eski}.*") if d.suffix != ".json"]
    if i in sil:
        for d in dosyalar:
            d.unlink()
        continue
    if yeni_no != i:
        for d in dosyalar:
            d.rename(ses / f"{yeni_no:03d}{d.suffix}")
    if eski in rapor:
        yeni_rapor[f"{yeni_no:03d}"] = rapor[eski]
    yeni_no += 1
yeni_rapor.update({k: v for k, v in rapor.items() if not k.isdigit()})
rapor_yolu.write_text(json.dumps(yeni_rapor, ensure_ascii=False, indent=1), encoding="utf-8")

# 4) senaryo ve çekim planı
n = 0
for s in sen["sahneler"]:
    kalan = []
    for c in s["cumleler"]:
        if n not in sil:
            kalan.append(c)
        n += 1
    s["cumleler"] = kalan
girinti = 2 if sen_ham.startswith('{\n  "') else 1
sen_yol.write_text(json.dumps(sen, ensure_ascii=False, indent=girinti) + "\n", encoding="utf-8")
cek_ham = cek_yol.read_text(encoding="utf-8")
cek = json.loads(cek_ham)
liste = cek["cekimler"] if isinstance(cek, dict) else cek
yeni, i = [], 0
for e in liste:
    k = e.get("n", 1)
    d = sum(1 for x in range(i, i + k) if x in sil)
    i += k
    if d == k:
        continue
    if d:
        e["n"] = k - d
    yeni.append(e)
if isinstance(cek, dict):
    cek["cekimler"] = yeni
else:
    cek = yeni
cek_yol.write_text(json.dumps(cek, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"silindi: {sil}; şimdi {toplam - len(sil)} cümle, çekim toplamı {sum(e.get('n', 1) for e in yeni)}")
