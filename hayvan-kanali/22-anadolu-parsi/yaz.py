import json
K=["Gökhan Tan, 'Leoparın Son Tanığı', Atlas, Aralık 2006; yeniden yayım 05.11.2013. https://www.habervesaire.com/leoparin-son-tanigi/",
"Hürriyet, 27.06.2023: Ankara'nın son parsı. https://www.hurriyet.com.tr/yerel-haberler/ankara/ankaranin-son-parsi-42290618",
"Başkaya ve ark. (2022), The European Zoological Journal 89(1): 991-1001. https://doi.org/10.1080/24750263.2022.2105963",
"Hürriyet, 17.06.2002: Anadolu leoparının fotoğrafı çekildi mi? (pars kayıtları dökümü). https://www.hurriyet.com.tr/gundem/anadolu-leoparinin-fotografi-cekildi-mi-38388258",
"DHA, 25.11.2024: Türkiye'de 10 Anadolu parsı görüntülendi; hepsi erkek. https://www.dha.com.tr/yerel-haberler/antalya/antalya-turkiyede-10-anadolu-parsi-goruntulen-2538095",
"NTV/DHA, 03.06.2023: Anadolu leoparı yeniden görüntülendi. https://www.ntv.com.tr/turkiye/anadolu-leopari-yeniden-goruntulendi-efsane-bu-kadim-topraklarda,MzyCvDQ1h0m4k-SXp9ykdg",
"Habertürk/DHA, 11.12.2025: Anadolu parsı, Tunceli kırsalında ağaçta görüntülendi. https://www.haberturk.com/anadolu-parsi-tunceli-kirsalinda-agacta-goruntulendi-3844684",
"NTV/DHA, 04.12.2026: Anadolu parsının görüldüğü bölgede uzman ekip görevlendirildi. https://www.ntv.com.tr/gundem/anadolu-parsinin-goruldugu-bolgede-uzman-ekip-gorevlendirildi-fotokapan-sayisi-artirildi-1753907",
"Cumhuriyet, Aralık 2026: 'Anadolu Parsı' Sivas'ta görüntülendi. https://www.cumhuriyet.com.tr/turkiye/anadolu-parsi-sivas-ta-goruntulendi-dkmp-den-aciklama-geldi-2561926",
"Yeni Asır, 23.08.2026: Mantolu Hasan'ın gölgesinde. https://www.yeniasir.com.tr/pazar/2026/08/23/mantolu-hasanin-golgesinde",
"NTV: Leoparı öldüren çobana ceza. https://www.ntv.com.tr/turkiye/leopari-olduren-cobana-434-lira-ceza,wbPvW-IcNUmaq_cF99Bepg",
"ABD Milli Park Servisi: Mountain Lion Safety (puma için genel büyük kedi önerisi). https://www.nps.gov/lavo/learn/nature/cougar.htm",
"Cumhuriyet: Cudi eteklerinde Anadolu parsından 3 fotoğraf. https://www.cumhuriyet.com.tr/haber/cudi-eteklerinde-yok-oldugu-dusunulen-anadolu-parsindan-3-fotograf-1835402",
"Milliyet, 2022: Nesli tükendi sanılan Anadolu parsı Türkiye'de görüntülendi. https://www.milliyet.com.tr/gundem/nesli-tukendi-sanilan-anadolu-parsi-turkiyede-goruntulendi-6764501",
"Hürriyet: Anadolu parsına zarar verme cezası 45 milyon TL. https://www.hurriyet.com.tr/gundem/anadolu-parsina-zarar-verme-cezasi-45-milyon-tl-43080183"]
S=[("Giriş","""Bir pars, karlı dere yatağından bir kadının üstüne atladı.|0
Kadının kolu kırıldı, oracıkta bayıldı.|0
Beypazarı'nda avcılar karda parsın izine düştü.|0
Vurulan pars kaçmadı, muhtarın üstüne koştu.|0,1
Yıllarca onu Türkiye'nin son parsı sandık.|0,1
Öyleyse elli iki yıl sonra Sivas'ta kamera ne gördü?|7,8"""),
("I. Ala Canavar","""Pars, yolun birkaç metre altında yatıyordu.|0
İnekler yüzünden geciken kadın, oradan tek başına geçiyordu.|0
Gördüğü an pars havadaydı: "Kuş gibi uçtu üstüme."|0
Kadın gözünü açtı, pars hâlâ birkaç metre ötedeydi.|0
Derken bir çocuk yaklaştı, pars onu görünce kaçtı.|1
Saldırıyı yukarıdan gören bir kadın çoktan bağırmıştı: "Ala canavar saldırıyor!"|0
O köyde kurda da canavar denirdi.|0
Avcılar karda bir kurdun izini sürdüklerini sanıyordu.|0
Peki karşılarına çıkacak hayvanı tanıyacaklar mıydı?|"""),
("II. Kapı","""İz, komşu köye gidiyordu.|0
Pars orada bir çobana rastladı ve geri döndü.|0
Öğleden sonra kayalıklara tırmandı.|0
Muhtar tam orada, avcıların "kapı" dediği dar geçitte bekliyordu.|0
Ve pars o kapıdan göründü.|0
İlk mermi onu yıkmadı.|0
Pars, meşeleri kopara kopara muhtarın üstüne koştu.|0
Aralarında birkaç metre, tüfekte tek mermi kalmıştı.|0
Muhtarın içinden tek cümle geçti: "Ya o, ya ben."|0
Kayalıklar sustu.|
Muhtar, son nefesini veren parsın başını okşadı.|0
Ömründe ilk kez böyle bir hayvan görüyordu.|0
Peki ölü bir pars, bir kasabaya ne kazandırabilirdi?|"""),
("III. Hoparlördeki Anons","""Belediye hoparlöründen duyuruldu: Pars hastanedeydi.|0,1
Birkaç lira veren onu görebilecekti.|0,1
Bir doktor postunu istedi, köylüler vermedi.|0,1
Toplanan parayla hastaneye röntgen cihazı alındı.|0
Kadının kolunu kıran pars, kasabaya röntgen bırakmıştı.|0
O pars bugün Ankara'da bir müzede duruyor.|0
Kadın iyileşti ama onu bir daha görmek istemedi.|0
Üstelik bu parsın dağdan geldiği bile kesin değil.|2
Bir iddiaya göre, Ankara'daki hayvanat bahçesinden kaçmıştı.|2
Öyleyse dağlardaki parslar neredeydi?|"""),
("IV. Karanlıkta Bir Flaş","""Yıllar sonra araştırmacılar, dağda kocaman kedi izleri buldu.|2
Bu izler vaşağınkinden büyüktü.|2
İki bin on dokuz yazında, Akdeniz dağlarında bir fotokapan çalıştı.|4
Karede uzun kuyruklu, benekli bir pars vardı.|4,5
Dağların boş olmadığını artık bir kamera da söylüyordu.|4,5
Peki koca Anadolu'da parsları bu kadar azaltan neydi?|"""),
("V. Mantolu Hasan","""Ege'nin ünlü bir pars avcısı vardı: Mantolu Hasan.|3,9
Postları pelerin gibi omzuna atardı.|9
Otuz yılda on beş pars vurduğu yazıldı.|3
İnönü'nün ona tüfek verip tek şey istediği anlatılır: Pars vurma.|9
Ama pars o yıllarda zararlı hayvan sayılıyordu.|9
Kimi parsı kurşun, kimini zehir bitirdi.|3
O pars vurulduğunda, Anadolu'da on üç, on dört pars kaldığı tahmin ediliyordu.|2
Bugün kaç tane var?|"""),
("VI. Kayıp Dişi","""Bunu öğrenmek için dağlara yüzlerce fotokapan kuruldu.|4
İki bin yirmi dört sonbaharına dek, on kadar ayrı pars görüntülenmişti.|4
Cinsiyeti seçilebilenlerin hepsi erkekti.|4
Ama dişiler de bir yerlerde olmalıydı.|4
Nitekim Şırnak'ta yavrulu bir parsın görüldüğü anlatılıyor.|13
Toplam kaç pars var, henüz sayılamadı.|4
Üstelik parslar yerinde durmuyor.|5
Biri, günde yarım maratondan uzun bir hattı dolaşıyordu.|5
Bazıları İran'dan ya da Kafkasya'dan girip çıkıyor olabilir.|4
Yani gördüğümüz parslar ev sahibi mi, misafir mi?|"""),
("VII. İki Karşılaşma","""İki bin on üç, Diyarbakır. Çobanların önüne bir pars çıktı.|0
Pars birine arkadan saldırdı, kuzeni tüfeği ateşledi.|0,10
Pars öldü. Çobanlar sonra şöyle dedi: "Pişman olduk."|0
On iki yıl sonra, Tunceli.|6
Hayvan otlatan bir köylü, ağaçta tanımadığı bir canlı gördü.|6
Cebinden telefonunu çıkardı ve onu çekti.|6
Uzmanların cevabı kısaydı: Anadolu parsı.|6
Bu kez ölen olmadı.|6
Bir zamanlar zararlı sayılan parsın tazminatı artık kırk beş milyon liraydı.|14
Bir yıl sonra sıra Sivas'taki bir kameradaydı.|7"""),
("VIII. Divriği","""Divriği'de bir firmanın güvenlik kamerası açıktı.|8
Kadraja iri, benekli bir hayvan girdi.|8
Görüntü hızla uzmanlara ulaştı.|7
İlk incelemenin sonucu: Anadolu parsı.|7
Bölgeye ekip gönderildi, yeni fotokapanlar kuruldu.|7
Ama Sivas bu hayvanla ilk kez karşılaşmıyordu.|2
Bin dokuz yüz doksan üçte, Gemerek ilçesinde bir adama pars saldırmıştı.|2
Adam ağır yaralandı ama yaşadı.|2
Yani "son pars"tan on dokuz yıl sonra, Sivas'ta bir pars vardı.|2"""),
("IX. Dere Yatağı","""O kış sabahı kadın eve döndü, pars dönemedi.|0
Bu gece, karlı bir derede yine bir pars yatıyor olabilir.|
Ve belki bu kez yanında yavrusu var.|
Komşunu tanı. Bir sonraki videoyu kaçırmamak için abone ol.|""")]
sah=[{"ad":a,"cumleler":[{"yazi":l.rsplit('|',1)[0],"kaynak":[int(x) for x in l.rsplit('|',1)[1].split(',') if x]} for l in t.split('\n')]} for a,t in S]
k=json.load(open('20-kurt/senaryo.json'))
d={"baslik":"Son Parsı Vurduk Sandık. 52 Yıl Sonra Kamera Ne Gördü?",
"baslik_secenekleri":["Son Parsı Vurduk Sandık. 52 Yıl Sonra Kamera Ne Gördü?","Görülen Parslar Hep Erkek. Peki Dişiler Nerede?","Türkiye'nin Son Parsı 1974'te Öldü Sanıldı. Peki Bu Ne?"],
"not":"22. video, taslak senaryo 02.01.2027. Yapı: gerçek olay, av, şüphe, kayıp dişi, tüfek/telefon karşıtlığı, aynı dere yatağına dönüş. Kurt dersinden: ilk 8 sn olay, 20 sn'ye kadar tırmanış, tek soru; sayan vaat cümlesi yok. Kadının ve avcının adı anlatımda geçmez. Kan, yara, ölü hayvan gösterilmez.",
"aciklama":"""1974'te Beypazarı'nda vurulan Anadolu parsı, yıllarca Türkiye'nin sonuncusu sanıldı. 52 yıl sonra Sivas'ta kameraya yakalanan neydi?

Yanlış Tanınan Komşular: hayvanlar hakkında yanlış bilinenleri kayıtlarla anlatıyoruz. Komşunu tanı.

Bu videoda Anadolu parsı (Panthera pardus tulliana): Beypazarı parsı, Mantolu Hasan, fotokapan görüntüleri, neden hep erkek parslar görüntüleniyor, Tunceli ve Sivas kayıtları.

Not: 1974'te vurulan parsın Ankara'daki hayvanat bahçesinden kaçmış olabileceği iddiası bir bilimsel makalede aktarılır, kesinleşmemiştir. 1974'ten sonra da pars kayıtları vardır; 2018 ve 2019'da Cudi Dağı'nda, Ağustos 2019'da Batı Akdeniz'de fotokapan görüntüleri alınmıştır. On pars sayısı Kasım 2024 açıklamasıdır; sonraki kayıtları içermez. 1974 tahmini on üç ile on dört bireydir. Mantolu Hasan'ın vurduğu pars sayısı kaynaktan kaynağa değişir. 1993 Sivas Gemerek saldırısı, adamı tedavi eden hekimin bilgisiyle bilimsel makalede doğrulanmış kayıt olarak geçer. Sivas görüntüsü için Doğa Koruma ve Milli Parklar Genel Müdürlüğü ilk incelemede hayvanın Anadolu parsı olduğunu değerlendirmiştir.

Anadolu parsı koruma altındadır; vurmak yasaktır. Karşılaşırsan koşma, üstüne gitme, yavaşça uzaklaş ve bölgendeki Doğa Koruma ve Milli Parklar şube müdürlüğüne haber ver.""",
"yorum_sorusu":"Sen olsan ne yapardın: tüfek mi, telefon mu? Köyünde pars, kaplan ya da canavar hikâyesi anlatılır mıydı? Yaz 👇",
"sabit_yorum":"Köyünde pars, kaplan ya da 'canavar' hikâyesi anlatılır mıydı? Hangi il, kim görmüş? Yaz 👇",
"beyan":"1974 olayına ait sahneler yapay zekâ ile üretilmiş temsilî canlandırmalardır. Gerçek leopar görüntüleri serbest lisanslı arşivlerdendir; anlatılan parslara ait değildir. Seslendirme yapay zekâ sesidir.",
"kaynaklar":K,
"etiketler":["anadolu parsı","anadolu leoparı","son pars","beypazarı pars","mantolu hasan","pars görüntülendi","sivas pars","divriği pars","tunceli pars","fotokapan","nesli tükenen hayvanlar","türkiye yaban hayatı","leopar belgeseli","hayvan belgeseli"],
"kapak":{"gorsel":"kapak_pars","buyuk":["HÂLÂ","BURADA?"],"kucuk":"","konum":"sol","gorsel_notu":"Ayı/kurt kalıbı: siyah fon, gerçekçi gravür pars başı, kırmızı göz, 'BİR AVLU BELGESELİ'. Karikatür görünüm yok."},
"ekran_yazisi":[{"cumle_metni":"Cebinden telefonunu çıkardı ve onu çekti.","yazi":"GÖRÜRSEN KOŞMA · YAVAŞÇA GERİ ÇEKİL","kaynak":11},{"cumle_metni":"Bir pars, karlı dere yatağından bir kadının üstüne atladı.","yazi":"BEYPAZARI · 1974"}],
"ilk_kare":"Karlı dere yatağından sıçrayan pars, kameraya dönük ve büyük; önde kadının arkası, kolu havada, yüz görünmez. Temas ve yara yok.",
"uslup":k["uslup"],"ses_adi":k["ses_adi"],"dogal_akis":True,"bitis_sn":15,"giris_sn":0.25,"filigran":"AVLU","sahneler":sah}
json.dump(d,open('22-anadolu-parsi/senaryo.json','w'),ensure_ascii=False,indent=1)
n=[c["yazi"] for s in sah for c in s["cumleler"]];w=sum(len(x.split()) for x in n)
g=sum(len(c["yazi"].split()) for c in sah[0]["cumleler"]);print(len(n),"cümle",w,"kelime ≈",round(w/2.1/60,1),"-",round(w/1.9/60,1),"dk; giriş",round(g/2.3),"sn; uzun:",[x for x in n if len(x.split())>12])
