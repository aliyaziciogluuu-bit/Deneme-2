"""16-kangal-kurt sahne planı üreticisi (ÜCRETSİZ; hiçbir üretim çağırmaz).
Her sahne cümle NUMARASIYLA değil, ilk cümlesinin BAŞ SÖZCÜKLERİYLE (çapa) bağlanır; senarist metni kısaltınca
yeniden çalıştırılır: çapası silinen sahne düşer, önceki sahne uzar, uzun sahneler uyarılır.
  python3 sahne_uret.py [--paket A|B|C]   → sahne_plani.md (tablo + özet) ve cekimler.json (seçilen paketle)
Paket A: yalnız zorunlu klipler; B: + fotoğraf/görsel canlandırmaları (önerilen); C: + 8,5 sn altı her görsel sahnesi.
Eşleme kuralı (kanal sahibi, 11.12): yabancı gerçek görüntü yalnız yer adı geçmeyen genel cümlelere ya da aynı yeri anlatan cümleye;
'yabanci' alanlı sahnede Anadolu/Türkiye/Ankara/Nallıhan/Sarıyar/İzmir/Yamanlar/Sivas/Kangal geçerse betik UYARI verir.
"""
import json, pathlib, re, sys
K = pathlib.Path(__file__).parent
TOPLAM_HEDEF = 14.75 * 60  # sn (senarist kısaltması sonrası ≈14,5–15 dk)
YER = re.compile(r"Anadolu|Türkiye|Ankara|Nallıhan|Sarıyar|İzmir|Yamanlar|Sivas", re.I)
FIYAT = {"YG": 0.15, "YK": 0.15, "CFK": 0.0}  # görsel bedeli; klip ayrıca 0,35
KLIP = 0.35
AD = {"CF": "COMMONS-FOTO", "CFK": "COMMONS-FOTO+KLİP", "CV": "COMMONS-VİDEO", "CD": "COMMONS-DİĞER", "YG": "YZ-GÖRSEL", "YK": "YZ-KLİP", "GR": "GRAFİK"}
# (çapa, tür, ad, özet, seçenekler)  seçenekler: k=klip adı (paket A'da zorunlu), plus=klip adı (B), yab=hint|abd|yer, bas=baslik, kr=karart,
#                                     ab=(a,b), yedek=metin, dusuk=True (düşük çözünürlük)
S = [
("Kangal kurdu tek hamlede", "YK", "kapak_kangal_kurt", "KAPAK sahnesi: siyah zeminde önde kangal göğüs kesiti, arkada karanlıkta iki kurt gözü; ağır yakınlaşma (kapak vaadi = ilk 6 sn)", dict(k="kapak_k", ab=([.62, .5, 1], [.66, .5, .8]))),
("Düşün: karanlıkta", "YK", "goz_gece", "Gece, yalnız bir çift kehribar kurt gözü parlıyor (gövde yok)", dict(k="goz_k")),
("Çoban sırtını dönmüş", "CF", "foto_p29", "Kozan fotoğrafı: çoban sırtı dönük yürüyor, kangal yanında (sheet #29)", dict(plus="foto_p29_k")),
("Yukarıdan bakınca", "CD", "cd_havadan_surgu", "Commons ara: 'sheep flock steppe aerial', 'drone sheep Turkey'", dict(yedek="YG hava_surgu 0,15")),
("Kurt bu sürüye hangi yollardan", "GR", "gr_yol_haritasi", "Harita kartı: sürü simgesi, 3 ok (AĞIL / AÇIK MERA / GERİDE KALAN)", {}),
("İlk kanıt hemen burada", "CD", "cd_nallihan", "Commons ara: 'Nallıhan', 'Sarıyar Barajı', 'Ankara Nallıhan mountain'", dict(yedek="CF foto_p8")),
("Kurdun kış besininde", "GR", "gr_nokta_12", "100 noktadan 12 altın (yüzde 12) / 200 noktadan 7 altın (yüzde 3,5)", {}),
("Anadolu'da sürüler çoğu", "CF", "foto_p0", "APHIS sürü + kangal (PD, 5184 px; sheet #0)", dict(plus="foto_p0_k")),
("Böyle bir yanlışı", "CF", "foto_p30", "Kozan 02: çoban + kangal + keçiler (sheet #30)", {}),
("Kangal kurt öldürmek için mi", "CF", "foto_p14", "Kangal baş yakın çekim, siyah maske (brewbooks; sheet #14)", dict(plus="foto_p14_k")),
("Bir Türk makalesi ona benzeyen", "CD", "cd_hitit_arsiv", "Commons ara: 'Hittite relief Alaca Höyük', 'Hittite seal'; yalnız künyesi açık, tarihi belli", dict(yedek="GR zaman çizgisi (Hitit dönemi → 2004 makalesi)")),
("Bazı araştırmacılar, Avrupa'daki", "CD", "cd_bozkir_yayla", "Commons ara: 'Central Anatolia steppe', 'Anatolian highland pasture'", dict(yedek="CF foto_p8")),
("Onu seçilen bir köpek", "CF", "foto_p8", "Gölet yamacında kangal + koyun (3258 px; sheet #8)", {}),
("Koruma güdüsü çok gelişmiş", "CFK", "foto_disi", "Commons 'Kangal female.jpg' (CC0, 4560x2992; temas sayfasında yok, kare kontrolü gerek); klip: soluk alma, kulak oynatma", dict(k="foto_disi_k", yedek="CF foto_p19")),
("Irk tarifi mizacını", "CF", "foto_p18", "Kangal köpeği 01 (2250x3346 dikey; sheet #18) yavaş dikey kayma", {}),
("İlk cevap şu", "CF", "foto_p27", "Kozan: sakin kangal ve keçiler (sheet #27)", dict(plus="foto_p27_k")),
("Köylerde anlatılanlar", "CF", "foto_p32", "Kozan 04: çoban + kangal (sheet #32)", {}),
("Kurtla mücadeleden", "CD", "cd_coban_portre", "Commons ara: 'Turkish shepherd', 'çoban Anadolu yayla'; yaşlı çoban portresi", dict(yedek="CF foto_p31")),
("Birinci yol: gece ağıl", "GR", "kart_yol1", "Bölüm kartı: '1. YOL' / 'GECE AĞIL' (koyu lacivert, baslik alanı)", dict(bas=("1. YOL", "GECE AĞIL"))),
("Başta anlattığım gece sahnesi", "YG", "agil_gece_hava", "Havadan alacakaranlık: taş çitli ağıl, sürü, nöbetçi köpek, çoban; ay yok", dict(plus="agil_gece_hava_k")),
("Sarıyar çevresinde", "CF", "foto_p31", "Kozan 03: çoban + kangal (sheet #31)", {}),
("Gece sürüyü bekleyen tek", "YK", "agil_ekip", "Gece ağıl: çit önünde kangal (çivili tasma), yanında 2. köpek ve çoban sırtı dönük", dict(k="agil_ekip_k")),
("Boynundaki çivili tasma", "YG", "tasma_makro", "Tam kadraj makro: kangalın boynunda geniş çivili tasma (kısa konik çiviler), tüyler, bulanık gece", dict(plus="tasma_makro_k")),
("Aynı sayfa, bu tür tasmaların", "CF", "foto_tasma", "Commons 'Kangal dog with spikey collar, Turkey' (692x641, DÜŞÜK çözünürlük, kısa ve küçük yakınlaşma)", dict(dusuk=True, yedek="YG tasma_makro2 0,15")),
("Kurtlar iri avlarda", "CV", "cv_brol_01", "Wolf b-roll: kurt yürüyüşü/yan profil (genel; yer adı yok)", dict(yab="abd")),
("Çivili tasmanın gerçekte", "CF", "foto_p19b", "Kangal profil, farklı kesit + tasma (sheet #19 geniş)", {}),
("Kangal tam olarak nasıl", "CF", "foto_p18b", "Kangal köpeği 01 geniş, aslan benzetmesi (sheet #18)", dict(plus="foto_p18_k")),
("Kafası iri", "CF", "foto_p14b", "Baş yakın kesit: siyah maske net (sheet #14)", dict(plus="foto_p14b_k")),
("Zor koşullara", "CF", "foto_p28", "Doğubayazıt: karlı yamaçta kangal, arkada kale (sheet #28); yer iddiası yok", {}),
("Ne kadar iri", "GR", "gr_olcek", "Büyük altın '74–81 cm' + alt: erkek 50–60 kg, dişi 41–59 kg", {}),
("Dişiler biraz daha hafif", "CF", "foto_p27b", "Kozan: kangal yan görünüş (sheet #27)", {}),
("Kurt da küçük bir rakip", "CV", "cv_brol_02", "Wolf b-roll: iri kurt yakın/orta plan", dict(yab="abd")),
("Köpeğin bekçilik becerisi", "CF", "foto_kuzu", "Commons 'Kangal and Lamb.jpg' (1242x1178; CC BY-SA 4.0)", dict(plus="foto_kuzu_k")),
("Bağlanmanın büyük ölçüde", "CF", "foto_6ay", "Commons 'Kangal at 6 months old.jpg' (3164 px)", {}),
("Eğitim, mümkünse", "CF", "foto_yavrular", "Commons 'Kangal puppies.jpg' (1241 px)", {}),
("Ankara'daki çobanlara göre birinci yol", "YG", "agil_kapali", "Gece ağıl çevresi: çit, 3 köpek (biri tasmalı), çoban fenerle; sakin, kapalı çember", {}),
("Vikipedi'ye göre kurtlar çoğunlukla", "CV", "cv_brol_03", "Wolf b-roll: otlak/açık alanda yürüyen kurt", dict(yab="abd")),
("İkinci yol: açık mera", "GR", "kart_yol2", "Bölüm kartı: '2. YOL' / 'AÇIK MERA'", dict(bas=("2. YOL", "AÇIK MERA"))),
("Sistemin zayıf yanı", "YG", "hava_mera", "Havadan gün batımı: açık mera, sürü, kenarda nöbet tutan 2 köpek", dict(plus="hava_mera_k")),
("Vikipedi'ye göre sürü köpekleri yırtıcıya", "CF", "foto_p24", "Commons 'guarding goats, N. California' (720x540 DÜŞÜK çözünürlük; ABD'de sürü köpeği; yer adı yok)", dict(dusuk=True)),
("Meranın çevresinde", "CFK", "foto_p0e", "APHIS (PD) sürü içinde kangal; klip: sürü otlarken kangal yavaş yürür", dict(k="foto_p0e_k")),
("Kangal gibi bazı ırklar", "CF", "foto_p30b", "Kozan 02 farklı kesit", {}),
("Karşıdaki kurt ne kadar", "CV", "cv_brol_04", "Wolf b-roll: kurt ailesi/yavrular", dict(yab="abd")),
("Türkiye'deki kurtlar için", "GR", "gr_nokta_surusu", "3–5 ve 4–8 altın noktalar (Türkiye derlemesi / Nallıhan dağları)", {}),
("Kurt Türkiye'nin hemen", "CD", "cd_dag_orman", "Commons ara: 'Turkey mountain forest wolf habitat', 'Köroğlu Dağları'", dict(yedek="YG dag_orman 0,15")),
("Kurt çok geniş alana", "CV", "cv_fotokapan", "907F fotokapan (NPS PD; yalnız genel cümle; Yamanlar cümlesine KONMAZ). Süre bilgisi 0,04 sn görünüyor: dosya doğrulanmalı", dict(yab="abd", yedek="CV cv_brol_05")),
("Kurt ailesi ne kadar", "CV", "cv_elk_faceoff", "'Elk faces off against a wolf' (USFWS PD, 1080p); temas yok", dict(yab="abd")),
("Amerika'daki Yellowstone", "CD", "cd_yellowstone", "Commons ara: 'Lamar Valley', 'Yellowstone Pelican Valley'", dict(yab="yer", yedek="CV cv_brol_06")),
("Tek bir kurdun geyiği", "GR", "gr_nokta_14_1", "100 noktada 14 ve 1 altın (tek kurt, Yellowstone)", {}),
("Geyik avında başarı", "CV", "cv_macnulty_a", "MacNulty bizon videosu (CC0, 320x240): YALNIZ kovalama kareleri; yakalama/temas/kan kesilir", dict(yab="yer")),
("Türkiye için böyle bir ölçüm", "CF", "foto_p29b", "Kozan fotoğrafı farklı kesit (Türkiye cümlesine yerli görüntü)", {}),
("Vikipedi'ye göre tek kurtlar", "GR", "gr_egri", "Başarı eğrisi: geyikte 2–6 kurtta düzleşir, bizonda 9–13", {}),
("Bizon gibi çok zor", "CV", "cv_macnulty_b", "MacNulty bizon videosu 2. aralık (yalnız kovalama)", dict(yab="yer")),
("Rakamlar geyik ve bizon", "CV", "cv_standing", "'Standing Her Ground' (USFWS PD): geyik kurda direniyor; temas/kan yok", dict(yab="abd")),
("Kurt kışın en çok ne yiyor", "CF", "foto_domuz", "iNaturalist yaban domuzu (Türkiye; `gercek_gorsel.py inat ... 'Sus scrofa' --turkiye`)", dict(yedek="CD Commons 'wild boar'")),
("En çok yaban domuzu yenmiş", "GR", "gr_nokta_domuz", "100 noktada 75 ve 68 altın (yaban domuzu payı)", {}),
("Ankara'daki dışkılarda", "CF", "foto_p0b", "APHIS sürü + kangal farklı kesit (Ankara cümlesine yerli görüntü)", {}),
("Kurt bu ekibin karşısında", "YG", "kurt_bakis", "Gece mavi: uzak çit önünde köpekler, çok uzakta kurt silueti/gözleri bakıyor; ara mesafe geniş", {}),
("Yazarlara göre kurtlar", "CV", "cv_brol_07", "Wolf b-roll: kurt uzaklaşıyor/ormana dönüyor", dict(yab="abd")),
("Aynı çalışma, kurtların köpekler", "CV", "cv_brol_08", "Wolf b-roll: genç kurt (kan/temas yok)", dict(yab="abd")),
("Kurt için de bu bir hesap", "CF", "foto_p32b", "Kozan 04 farklı kesit", {}),
("Kangalın en büyük silahı", "YG", "kangal_sakin", "Göğüs kesiti: kangal sakin, gün batımı, arkada bulanık sürü (kıvrık kuyruk görünmez)", dict(plus="kangal_sakin_k")),
("İkisinde de kangalın", "CF", "foto_p0c", "APHIS sürü + kangal 3. kesit", {}),
("Üçüncü yol: sürüden geride", "GR", "kart_yol3", "Bölüm kartı: '3. YOL' / 'GERİDE KALAN HAYVAN' + altın 'AÇIK KAPI'", dict(bas=("3. YOL – AÇIK KAPI", "GERİDE KALAN HAYVAN"))),
("Kurt neden bu yolu", "CD", "cd_kayalik", "Commons ara: 'rocky hillside Sarıyar', 'kayalık yamaç Ankara'", dict(yedek="YG kayalik 0,15")),
("Şimdi üç gece düşünelim", "YG", "gece1", "Canlandırma: ağılda tek genç kangal, çit, sakin gece (köpek ayakta önden/göğüs kesiti)", dict(plus="gece1_k")),
("Vikipedi'ye göre bu yaşa", "CF", "foto_6ayb", "Genç kangal (6 aylık) farklı kesit", {}),
("İkinci gece: ağılın önünde", "YK", "gece2", "Canlandırma: çit önünde 3 köpek nöbette, uzakta iki kurt silueti bakıyor; temas yok", dict(k="gece2_k")),
("Üçüncü gece: kayalık", "YK", "gece3", "Canlandırma: kayalık yamaçta geride kalmış kuzu, çok uzakta çoban sırtı dönük; kurt görünmez", dict(k="gece3_k")),
("Ankara'daki çobanlara göre saldırılar", "CD", "cd_kuzu_kayalik", "Commons ara: 'lamb rocky', 'sheep stray hillside'", dict(yedek="YG kuzu_kayalik 0,15")),
("Bize göre asıl savunma", "CF", "foto_p30c", "Kozan 02: çoban+köpek+sürü bir arada", {}),
("Üç gecede de sonucu", "CF", "foto_p29c", "Kozan 01: çoban kangal ile birlikte", {}),
("Bu yol, koruma her zaman", "CD", "cd_kayalik_hava", "Commons ara: 'sheep flock aerial rocky', drone", dict(yedek="YG kayalik_hava 0,15")),
("Haritada kapanmayan tek ok", "GR", "gr_yol_sonuc", "Harita kartı: AĞIL ve AÇIK MERA soluk/çarpılı, GERİDE KALAN altın açık", {}),
("Bütün bunları kim, nasıl", "GR", "kart_nasil", "Bölüm kartı: 'NASIL BİLİYORUZ?'", dict(bas=("NASIL BİLİYORUZ?", ""))),
("Ankara'daki araştırmacılar kurt", "CD", "cd_dışkı", "Commons ara: 'wolf scat collection', 'scat sampling researcher'", dict(yedek="YG disk_toplama 0,15 (eldivenli araştırmacı, patika)")),
("Her yöntemin sınırı", "CD", "cd_lab", "Commons ara: 'scat analysis laboratory', 'microscope sample'", dict(yedek="YG lab 0,15")),
("İzmir'deki Yamanlar", "GR", "gr_harita_yamanlar", "Harita damgası: Ankara-Nallıhan, İzmir-Yamanlar, Sivas-Kangal noktaları (Commons boş Türkiye haritası üstüne)", {}),
("Bir Türk makale, çoban köpeklerinin", "CF", "foto_p31b", "Kozan 03 üstüne büyük altın baslik 'YÜZDE 60–70' (karartılmış)", dict(bas=("YÜZDE 60–70", "1988 çalışmasına dayanılarak aktarılıyor"), kr=0.5)),
("Büyük etçillerle ilgili", "GR", "gr_nokta_5", "5 simge, 4 altın (derleme)", {}),
("Beşten dördü, köpek olan", "CD", "cd_kuzu_cit", "Commons ara: 'lambs fenced pasture', 'sheep electric fence'", dict(yedek="YG kuzu_cit 0,15")),
("Afrika'da ne oluyor", "CD", "cd_cita", "Commons ara: 'cheetah Namibia' (Çita Koruma Vakfı konusu)", dict(yab="yer")),
("Vikipedi, köpek verilen", "GR", "gr_harita_namibya", "Harita: Namibya, kangal simgesi (yıl/sayı yok)", {}),
("Bize göre amaç çitayı", "CD", "cd_ccf_kopek", "Commons ara: 'Cheetah Conservation Fund Anatolian Shepherd livestock guarding dog'", dict(yab="yer", yedek="CF foto_p31c")),
("Güzel bir kangal iyi", "CF", "foto_crufts", "Commons Crufts 2019 (CC BY 2.0, 5184 px): ırk gösterisi", {}),
("Bize göre bu, güzel", "CF", "foto_working", "Commons 'Working Kangals.jpg' (1241 px): çalışan köpekler", {}),
("Yani bilimin cevabı", "CF", "foto_p28b", "Karlı yamaç kangal (düşündürücü, geniş)", {}),
("Çivili tasmanın ne kadar koruduğunu bilmiyoruz", "GR", "gr_liste", "'Bilmediklerimiz' 3 madde: tasma koruması, tek kurt-tek kangal, Türkiye'de av başarısı", {}),
("Tek kurtla tek kangalı karşılaştıran bir ölçüm", "CF", "foto_p27c", "Kozan kesit", {}),
("O yüzden 'kangal kurdu yener'", "CD", "cd_coban_yayla", "Commons ara: 'Turkish shepherd flock yayla'", dict(yedek="CF foto_p29d")),
("Peki bilim bunları", "CF", "foto_p14c", "Kangal portre sakin", {}),
("Önce bir not: köpekleri", "GR", "kart_karsilasma", "Bölüm kartı: 'GERÇEK BİR KARŞILAŞMA' + altı satır: 'Hayvanları dövüştürmek yasaktır' (5199 s. Kanun m.11, m.28)", dict(bas=("GERÇEK BİR KARŞILAŞMA", "Hayvanları dövüştürmek yasaktır"))),
("Tek kurtla tek kangalı karşılaştıran güvenilir", "CV", "cv_brol_09", "Wolf b-roll: tek kurt, geniş kadraj", dict(yab="abd")),
("Bildiğimiz şu: kurt köpeği", "YG", "kangal_gece_nobet", "Göğüs kesiti: kangal gece, tasmalı, ciddi bakış; arkada bulanık karanlık (temas yok)", dict(plus="kangal_gece_nobet_k")),
("Ama aynı kaynak, tuzak", "CF", "foto_p27d", "Kozan kesit", {}),
("İnsan baskısı olan yerlerde", "CV", "cv_brol_10", "Wolf b-roll: kurt çifti/küçük sürü", dict(yab="abd")),
("Sen o merada olsan", "YG", "yuruyen_kisi", "Canlandırma: yürüyen kişi arkadan, uzakta yaklaşan sürü köpeği; kişi durup bekliyor", {}),
("Köpek yatışmazsa", "CD", "cd_dag_yolu", "Commons ara: 'Turkey mountain road', 'dirt road pasture'", dict(yedek="YG dag_yolu 0,15")),
("Kurt insandan korkar mı", "CV", "cv_brol_11", "Wolf b-roll: kurt orman kenarı, insandan uzakta", dict(yab="abd")),
("Peki kangal çobanın dostuysa", "CF", "foto_p31c", "Kozan 03: çoban ve kangal yan yana (dost)", {}),
("Çoban için kayıp gerçek", "GR", "kart_korunmali", "Bölüm kartı: 'KURT NEDEN KORUNMALI?'", dict(bas=("KURT NEDEN KORUNMALI?", ""))),
("Kurt da doğanın dışında", "CD", "cd_dag_orman2", "Commons ara: 'Anatolia forest mountain'", dict(yedek="YG dag_orman2 0,15")),
("Kurdun Anadolu'nun batısından", "GR", "gr_turkiye_bati", "Türkiye haritası, Batı Anadolu vurgusu (Commons boş harita)", dict(yedek="GR nokta/çubuk kartı")),
("Bize göre çözüm kurdu", "CV", "cv_brol_12", "Wolf b-roll: kurt yan profil, sakin (genel)", dict(yab="abd")),
("Başa dönelim", "YG", "kapak_kangal_kurt", "TEKRAR KULLANIM: kapak görseli (ücretsiz), ağır geri yakınlaşma", dict(reuse=True, ab=([.66, .5, .8], [.62, .5, 1]))),
("Vikipedi'ye göre çoğu durumda saldırı", "YK", "kurt_uzaklasir", "Siyah arka: yalnız iki kehribar göz karanlıkta yavaşça uzaklaşıp sönüyor; önde bulanık kangal omzu", dict(k="kurt_uzaklasir_k")),
("Dövüşe varırsa da", "CF", "foto_p0d", "APHIS sürü + kangal 4. kesit", {}),
("Özetle: çobanlara", "GR", "gr_yol_ozet", "Yol haritası özeti: 2 ok soluk, 3. ok altın; alt satır boş (animasyonlu klip önerilir)", {}),
("Kangal bir dövüşçü değil", "CF", "foto_p19c", "Kangal profil, tasma ve bakış", dict(plus="foto_p19c_k")),
("Kurt, çoğu avı başarısız", "YG", "kurt_yan", "Gri kurt yan profil gün ışığı, ağzı kapalı; uzun bacak, düz sarkık kuyruk, kehribar göz", dict(plus="kurt_yan_k")),
("Bilim köpeğin işe", "CF", "foto_p14d", "Kangal portre", {}),
("Kangal yenilmez değil", "CV", "cv_song", "'Song by Wolf at Twilight' (CC BY 4.0, Shiv's fotografia; sessiz): alacakaranlıkta uluyan kurt; yer adı yok", dict(yab="hint")),
("Avludaki Komşular'da", "YG", "gunbatimi", "Gün batımı tepe: kangal + sürü + çoban silueti; sağ yarı boş (bitiş ekranı için); 'Komşunu tanı.'", dict(plus="gunbatimi_k")),
]
YEDEK_KLIP_AD = {"foto_p29_k": 1}
def yukle():
    sen = json.loads((K / "senaryo.json").read_text(encoding="utf-8"))
    return [c["yazi"] for s in sen["sahneler"] for c in s["cumleler"]]
def main():
    paket = sys.argv[sys.argv.index("--paket") + 1] if "--paket" in sys.argv else "A"
    cum = yukle(); N = len(cum)
    tahmin = [len(c.split()) / 2.1 + 0.35 for c in cum]
    olcek = TOPLAM_HEDEF / sum(tahmin)
    bas, kal = [], []
    for i, (cap, *_r) in enumerate(S):
        idx = [j for j, c in enumerate(cum) if c.startswith(cap)]
        if not idx:
            kal.append(cap); continue
        bas.append((idx[0], S[i]))
    bas.sort(key=lambda x: x[0])
    assert bas[0][0] == 0, "ilk sahne çapası ilk cümle değil"
    satir, cek, uyar = [], [], []
    t = 0.0
    toplam = {"A": 0, "B": 0, "C": 0}
    sayac = {}
    klip_sn = 0.0
    for n, (i0, (cap, tur, ad, ozet, o)) in enumerate(bas):
        i1 = (bas[n + 1][0] if n + 1 < len(bas) else N) - 1
        sure = sum(tahmin[i0:i1 + 1]) * olcek
        has_k = bool(o.get("k"))
        # paket kararları
        plus = o.get("plus")
        auto_c = tur in ("CF", "YG") and sure <= 8.5 and not o.get("dusuk") and not plus and not o.get("reuse") and tur != "YG_" 
        klip_ad = o.get("k") or (plus if paket in "BC" and plus else None) or (f"{ad}_k" if paket == "C" and auto_c else None)
        maliyet = {"YK": 0.15 + KLIP, "YG": 0.15, "CFK": KLIP}.get(tur, 0.0)
        if o.get("reuse"): maliyet = 0.0
        if tur == "YK" and ad == "kapak_kangal_kurt": maliyet = KLIP  # görsel kapak bütçesinde
        ek = 0.0
        if klip_ad and not has_k: ek = KLIP
        if klip_ad: klip_sn += min(sure, 5.5) if tur in ("YK", "CFK", "CF", "YG") else sure
        if tur == "CV": klip_sn += sure
        # paket maliyetleri (yalnız klip farkı)
        if plus and not has_k: toplam["B"] += KLIP; toplam["C"] += KLIP
        elif auto_c: toplam["C"] += KLIP
        ek_baz = maliyet
        toplam["A"] += maliyet
        sayac.setdefault(tur, [0, 0.0]); sayac[tur][0] += 1; sayac[tur][1] += maliyet
        if tur in ("CF", "CD") and False: pass
        if sure > 13.5: uyar.append(f"uzun sahne {sure:.0f} sn: {cap!r} (böl ya da klip/ikinci görsel ekle)")
        if sure < 2.5 and tur != "GR": uyar.append(f"çok kısa {sure:.1f} sn: {cap!r}")
        yb = o.get("yab")
        if yb in ("abd", "hint") and any(YER.search(cum[j]) for j in range(i0, i1 + 1)):
            uyar.append(f"YER KURALI: yabancı görüntü {ad} yer adı geçen cümlede: {cap!r}")
        pk = ("B" if plus and not has_k else ("C" if auto_c else ""))
        sa = " ⚠ BY-SA uyarlama: lisans kararı" if klip_ad and (ad.startswith("foto_p") and not ad.startswith("foto_p0") or ad in ("foto_kuzu","foto_6ay","foto_yavrular")) else ""
        ozet = ozet + sa
        satir.append(f"| {n+1} | {i0+1}–{i1+1} | {sure:.0f} | {AD[tur]} | {ad}{(' + klip ' + (o.get('k') or plus)) if (has_k or plus) else ''} | {ozet}{(' — YEDEK: ' + o['yedek']) if o.get('yedek') else ''} | {maliyet + (KLIP if (plus and not has_k) else 0):.2f}{(' (+klip paket ' + pk + ')') if pk else ''} |".replace("+klip paket", "paket"))
        c = {"n": i1 - i0 + 1, "gorsel": ad}
        a, b = o.get("ab") or (([.5, .5, 1.0], [.54, .48, .82]) if n % 2 == 0 else ([.52, .5, .86], [.47, .5, 1.0]))
        c["a"], c["b"] = list(a), list(b)
        if klip_ad:
            c["klip"] = klip_ad
        elif tur == "CV":
            c["klip"] = ad
        if o.get("bas"): c["baslik"] = {"buyuk": o["bas"][0], "kucuk": o["bas"][1] or " "}
        if o.get("kr"): c["karart"] = o["kr"]
        cek.append(c)
        t += sure
    gerek = sum(c["n"] for c in cek)
    assert gerek == N, (gerek, N)
    out = [f"<!-- sahne_uret.py çıktısı; senaryo {N} cümle, {len(bas)} sahne, tahmini {t/60:.2f} dk. Elle düzenleme: sahne_uret.py içindeki S listesi -->", "",
           "| Sahne | Cümleler (şimdiki no) | sn | Tür | Kaynak / ad | Özet | $ |", "|---|---|---|---|---|---|---|"] + satir
    (K / "sahne_plani_tablo.md").write_text("\n".join(out), encoding="utf-8")
    (K / "cekimler.json").write_text(json.dumps({"not": f"TASLAK (paket {paket}); sahne_uret.py üretir. Senarist metni bitirince yeniden üret. Gerçek video sahnelerinde 'gorsel' = klipten çıkarılan ilk kare (jpg), 'klip' = kırpılmış mp4.", "cekimler": cek}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"sahne {len(bas)}, cümle {N}, süre {t/60:.2f} dk, düşen çapa {len(kal)}: {kal}")
    print("tür sayıları (paket A):", {k: (v[0], round(v[1], 2)) for k, v in sayac.items()})
    print("klip: A =", sum(1 for c in cek if c.get("klip") and not str(c["klip"]).startswith("cv_")), "(paket", paket, ")")
    for k in "ABC": print(f"toplam YZ+klip $ paket {k}: A + ekler = {toplam['A'] + (toplam[k] if k!='A' else 0):.2f}")
    print("klip önbelleği tahmini (paket", paket, f"): {klip_sn:.0f} sn x 24 x 6,22 MB = {klip_sn*24*6.22/1000:.1f} GB")
    for u in uyar: print("UYARI:", u)
main()
