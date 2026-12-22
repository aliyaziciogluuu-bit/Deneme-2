import json, sys, pathlib
d = pathlib.Path(sys.argv[1]); tarih = sys.argv[2] if len(sys.argv) > 2 else "kanal sahibiyle belirlenecek"
s = json.load(open(d / "senaryo.json"))
kanal = "\n\n🌿 AVLUDAKİ KOMŞULAR\nBu kanalda evinin, bahçenin ve köyünün çevresinde yaşayan ama yanlış tanınan hayvanları anlatıyoruz: efsaneler, gerçekler ve karşılaşınca ne yapman gerektiği. Her bölümde kaynaklarıyla birlikte.\nYeni bölümleri kaçırmamak için abone ol, bildirimleri aç."
kutu = "Hayır" if "yapay zekâ görüntüsü yok" in s["beyan"] else "EVET (yapay zekâ sahneleri var)"
t = f"""BAŞLIK
{s['baslik']}

AÇIKLAMA
{s['aciklama']}

{s['beyan']}{kanal}

ETİKETLER
{', '.join(s['etiketler'])}

NOTLAR (Melo 2.0)
Sabit yorum: {s['sabit_yorum']}
Değiştirilmiş/yapay içerik kutusu: {kutu}
Kategori: Evcil Hayvanlar ve Hayvanlar · Lisans: Standart YouTube Lisansı · Yerleştirmeye izin ver: açık
Yayın: {tarih} (Planla; "Şimdi yayınla" yok)
"""
(d / "yukleme.txt").write_text(t, encoding="utf-8"); print(t)
