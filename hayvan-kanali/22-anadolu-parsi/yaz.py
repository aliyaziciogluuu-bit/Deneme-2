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
"Yeni Asır, 23.08.2026: Mantolu Hasan'ın gölgesinde. https://www.yeniasir.com.tr/pazar/2026/08/23/mantolu-hasanin-golgesinde"]
S=[("Giriş","""Bir pars, karlı dere yatağından bir kadının üstüne atladı.|0
Beypazarı, bin dokuz yüz yetmiş dört.|0,1
Kadının kolu kırıldı; avcılar karda iz sürdü.|0
Vurulan pars kaçmadı, avcının üstüne koştu.|0,1
Herkes aynı şeye inandı: Türkiye'nin son parsı ölmüştü.|0,1
Öyleyse elli iki yıl sonra Sivas'ta kameraya yakalanan neydi?|7"""),
("I. Ala Canavar","""Kadın o sabah inekleri sağmış, geride kalmıştı.|0
Ailesi bahçeye inmiş, o yola tek başına çıkmıştı.|0
Her gün geçtiği toprak yoldu.|0
Yolun birkaç metre aşağısında, dere yatağında pars yatıyordu.|0
Kadın onu gördüğü anda pars havadaydı.|0
Yıllar sonra o anı şöyle anlattı: "Kuş gibi uçtu üstüme."|0
Yüzünü korumak için kaldırdığı kolu iki yerinden kırıldı.|0
Gözünü açtığında pars birkaç metre ötede yatıyordu.|0
Pars neden üstüne dönmedi? Bunu kimse bilmiyor.|
Saldırıyı yukarıdan gören bir köylü bağırmaya başladı: "Ala canavar saldırıyor!"|0
O köyde kurda da canavar denirdi.|0
Fakat bu canavar benek benekti.|0,1
Köylüler böyle bir hayvanı hiç görmemişti.|0
Peki kimin peşine düştüklerini biliyorlar mıydı?|"""),
("II. Kapı","""Hayır. Onu bir kurt sanıyorlardı.|0
Altı yedi avcı araziye dağıldı.|0
İz, komşu köye doğru gidiyordu.|0
Pars orada bir çobanla karşılaştı ve geri döndü.|0
Öğleden sonra kayalıklara çıktı. Orada onu kim bekliyordu?|0
Muhtar, avcıların "kapı" dediği dar geçitteydi.|0
Ve pars o kapıdan göründü.|0
İlk mermi onu yıkmadı.|0
Pars, meşeleri kopararak muhtarın üstüne koştu.|0
Aralarında birkaç metre kalmıştı; tüfekte son mermi vardı.|0
Muhtar içinden tek cümle geçirdi: "Ya o, ya ben."|0
Sonra kayalıklar sustu.|
Muhtar, son nefesini veren parsın başını okşadı.|0
Hayatında ilk kez böyle bir hayvan görüyordu.|0
Vurduğu pars, yıllarca "son pars" diye anılacaktı.|0,1
Peki ölü bir pars, bir kasabaya ne kazandırabilirdi?|"""),
("III. Hoparlördeki Anons","""Parsı Beypazarı'ndaki hastaneye götürdüler.|0,1
Belediye hoparlöründen anons yapıldı.|0,1
Birkaç lira veren, parsı görebilecekti.|0,1
Meraklılar hastaneye akın etti.|1
Bir doktor, parsın postunu istedi. Köylüler vermedi.|0,1
Toplanan parayla hastaneye röntgen cihazı alındı.|0
Kadının kolunu kıran pars, kasabaya röntgen bıraktı.|0
O pars bugün Ankara'da bir müzede duruyor. Peki ya kadın?|0
Kolu yirmi beş gün alçıda kaldı, kurtuldu.|0
Yıllar sonra parsla fotoğraf çektirmesini istediler.|0
Kabul etmedi. Ondan hâlâ korkuyordu.|0
Pars müzeye girdi, defter kapandı.|
Oysa o defterde tuhaf bir not vardı.|"""),
("IV. Kafesten mi Kaçtı?","""Bir iddiaya göre bu pars, dağdan hiç gelmemişti.|2
Ankara'daki hayvanat bahçesinden kaçmış olabilirdi.|2
Bu iddianın kesin cevabı hâlâ yok.|2
Doğruysa, "son pars" aslında bir kaçaktı.|2
Peki dağlardaki parslara ne olmuştu?|"""),
("V. Mantolu Hasan","""Bir zamanlar Ege dağlarında pars geziyordu.|3
Peşlerinde ünlü bir avcı vardı: Mantolu Hasan.|3
Bu adı, omzuna attığı pars postlarından aldığı anlatılır.|9
Otuz yılda on beş pars vurduğu yazıldı.|3
Şimdi şu sayıya bak.|
Beypazarı parsının vurulduğu yıl, bütün Anadolu için tahmin on dört parstı.|2
Tek bir avcı, neredeyse o kadarını vurmuştu.|2,3
Kimi vuruldu, kimi zehirlendi.|3
Sonra pars haberleri kesildi.|2
Dağlar gerçekten boş muydu?|"""),
("VI. Karanlıkta Bir Flaş","""Köylüler ara sıra bir pars gördüğünü söylüyordu.|2
Karda ve çamurda kocaman kedi izleri çıkıyordu.|2
Bu izler bir vaşağa göre fazla büyüktü.|2
İki bin on dokuz yazında, Akdeniz dağlarında bir fotokapan çalıştı.|4
Karede uzun kuyruklu, benekli bir gövde vardı.|4,5
Kırk beş yıldır bitti sanılan hayvan, kameranın önünden geçiyordu.|4,5
Yani Beypazarı parsı son değildi.|2,4
Ama o kareler başka bir sır saklıyordu.|"""),
("VII. Kayıp Dişi","""Dağlara yüzlerce fotokapan kuruldu.|4
Birkaç yıl içinde ülkede on ayrı pars sayıldı.|4
Birinin görüntüsü net değildi.|4
Geriye kalanların hepsi erkekti.|4
Kameralar tek bir dişi bile yakalayamamıştı.|4
Dişi yoksa yavru da yok.|
Üstelik bu parslar durmadan yürüyor.|5
Biri, günde yirmi beş kilometreden uzun bir hattı dolaşıyordu.|5
Bu, her gün bir yarım maratondan fazlası demek.|
Bazıları İran'dan ya da Kafkasya'dan geçip geliyor olabilir.|4
O zaman asıl soru şu: Ev sahibi mi, misafir mi?|
Cevabı, bir dişinin tek karesi verebilir.|4
O gelene kadar her karşılaşma çok değerli.|
Peki bugün bir köylü parsla karşılaşınca ne yapıyor?|"""),
("VIII. Tüfek ve Telefon","""Diyarbakır, iki bin on üç.|0
Çobanların anlattığına göre pars, birine arkadan saldırdı.|0
Kuzeni tüfeği ateşledi. Pars öldü.|0
Sonra şunu söylediler: "Öldürdüğümüze pişman olduk."|0
On iki yıl sonra, bu kez Tunceli.|6
Hayvanlarını otlatan bir köylü, ağaçta tanımadığı bir canlı gördü.|6
O, tüfeğe değil telefona uzandı.|6
Görüntü uzmanlara gitti. Cevap kısaydı: Anadolu parsı.|6
Aynı karşılaşma, aynı şaşkınlık. Ama bu kez pars yaşadı.|6
Ve bir yıl sonra, sıra Sivas'a geldi."""+"|7"),
("IX. Divriği","""Aralık ayının ilk günü, Divriği kırsalı.|7,8
Bir güvenlik kamerası, iri ve benekli bir hayvan kaydetti.|7,8
İlk incelemenin sonucu aynıydı: Anadolu parsı.|7
Bölgeye uzmanlar gitti, yeni fotokapanlar kuruldu.|7
Divriği'nin bir de eski hikâyesi vardı.|2
Köylüler, bin dokuz yüz seksende orada bir pars vurulduğunu anlatmıştı.|2
Yani Beypazarı'ndaki "son pars"tan tam altı yıl sonra.|2
Kanıtı yoktu, kenara yazıldı.|2
Belki de parslar hiç gitmedi.|
Belki biz onları saymayı bıraktık.|"""),
("X. Dere Yatağı","""Şimdi o kış sabahına geri dön.|0
Kadın eve döndü. Pars dönemedi.|0
Biz de ona "son" dedik ve rahatladık.|
Belki şu an karda yeni bir iz var.|
Belki o iz, kayıp dişinin izi.|
Ve belki bu gece, karlı bir dere yatağında bir pars uyuyor olabilir.|
Komşunu tanı. Sıradaki bölüm için abone ol.|""")]
sah=[{"ad":a,"cumleler":[{"yazi":l.rsplit('|',1)[0],"kaynak":[int(x) for x in l.rsplit('|',1)[1].split(',') if x]} for l in t.split('\n')]} for a,t in S]
k=json.load(open('20-kurt/senaryo.json'))
d={"baslik":"Son Parsı Vurdular. 52 Yıl Sonra Kameraya Ne Yakalandı?",
"baslik_secenekleri":["Son Parsı Vurdular. 52 Yıl Sonra Kameraya Ne Yakalandı?","Türkiye'nin Son Parsı 1974'te Öldü Sanıldı. Peki Bu Ne?","Anadolu Parsı: Hepsi Erkek. Peki Dişiler Nerede?"],
"not":"22. video, taslak senaryo 02.01.2027. Yapı: gerçek olay, av, şüphe, kayıp dişi, tüfek/telefon karşıtlığı, aynı dere yatağına dönüş. Kurt dersinden: ilk 8 sn olay, 20 sn'ye kadar tırmanış, tek soru; sayan vaat cümlesi yok. Kadının ve avcının adı anlatımda geçmez. Kan, yara, ölü hayvan gösterilmez.",
"aciklama":"""1974'te Beypazarı'nda vurulan pars, yıllarca Türkiye'nin son parsı sanıldı. 52 yıl sonra Sivas'ta kameraya yakalanan neydi?

Yanlış Tanınan Komşular: hayvanlar hakkında yanlış bilinenleri kayıtlarla anlatıyoruz. Komşunu tanı.

Bu videoda Anadolu parsı (Panthera pardus tulliana): Beypazarı parsı, Mantolu Hasan, fotokapan görüntüleri, neden hep erkek parslar görüntüleniyor, Tunceli ve Sivas kayıtları.

Not: 1974'te vurulan parsın Ankara'daki hayvanat bahçesinden kaçmış olabileceği iddiası bir bilimsel makalede aktarılır, kesinleşmemiştir. 1974'ten sonra da pars kayıtları vardır; 2018 ve 2019'da Cudi Dağı'nda, Ağustos 2019'da Batı Akdeniz'de fotokapan görüntüleri alınmıştır. On pars sayısı Kasım 2024 açıklamasıdır; sonraki kayıtları içermez. 1974 tahmini on üç ile on dört bireydir. Mantolu Hasan'ın vurduğu pars sayısı kaynaktan kaynağa değişir. 1980 Divriği kaydı köylü anlatımıdır, doğrulanmamıştır. Sivas görüntüsü için Doğa Koruma ve Milli Parklar Genel Müdürlüğü ilk incelemede hayvanın Anadolu parsı olduğunu değerlendirmiştir.

Anadolu parsı koruma altındadır; vurmak yasaktır. Karşılaşırsan koşma, üstüne gitme, yavaşça uzaklaş ve bölgendeki Doğa Koruma ve Milli Parklar şube müdürlüğüne haber ver.""",
"yorum_sorusu":"Sen olsan ne yapardın: tüfek mi, telefon mu? Köyünde pars, kaplan ya da canavar hikâyesi anlatılır mıydı? Yaz 👇",
"sabit_yorum":"Köyünde pars, kaplan ya da 'canavar' hikâyesi anlatılır mıydı? Hangi il, kim görmüş? Yaz 👇",
"beyan":"1974 olayına ait sahneler yapay zekâ ile üretilmiş temsilî canlandırmalardır. Gerçek leopar görüntüleri serbest lisanslı arşivlerdendir; anlatılan parslara ait değildir. Seslendirme yapay zekâ sesidir.",
"kaynaklar":K,
"etiketler":["anadolu parsı","anadolu leoparı","son pars","beypazarı pars","mantolu hasan","pars görüntülendi","sivas pars","divriği pars","tunceli pars","fotokapan","nesli tükenen hayvanlar","türkiye yaban hayatı","leopar belgeseli","hayvan belgeseli"],
"kapak":{"gorsel":"kapak_pars","buyuk":["SON","PARS MI?"],"kucuk":"","konum":"sol","gorsel_notu":"Ayı/kurt kalıbı: siyah fon, gerçekçi gravür pars başı, kırmızı göz, 'BİR AVLU BELGESELİ'. Karikatür görünüm yok."},
"ilk_kare":"Karlı dere yatağından sıçrayan pars, kameraya dönük ve büyük; önde kadının arkası, kolu havada, yüz görünmez. Temas ve yara yok.",
"uslup":k["uslup"],"ses_adi":k["ses_adi"],"dogal_akis":True,"bitis_sn":15,"giris_sn":0.25,"filigran":"AVLU","sahneler":sah}
json.dump(d,open('22-anadolu-parsi/senaryo.json','w'),ensure_ascii=False,indent=1)
n=[c["yazi"] for s in sah for c in s["cumleler"]];w=sum(len(x.split()) for x in n)
g=sum(len(c["yazi"].split()) for c in sah[0]["cumleler"]);print(len(n),"cümle",w,"kelime ≈",round(w/2.1/60,1),"-",round(w/1.9/60,1),"dk; giriş",round(g/2.3),"sn; uzun:",[x for x in n if len(x.split())>12])
