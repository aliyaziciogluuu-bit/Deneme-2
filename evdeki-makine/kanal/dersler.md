# Evdeki Makine — dersler defteri
Her çalışan ve denetçi işe başlamadan okur. Biçim: tarih · ne oldu · kural. Aynı hata iki kez olursa deftere yazmak yetmez: betik ya da kontrol listesi düzeltilir.
Kaynaklar (ayrıntı için): Avlu `.claude/skills/avludaki-komsular-yeni-video/references/dersler.md`, `zack_tarzi.md`, `buyume_kurallari.md`; ZK `zaman-kapsulu/kanal/dersler.md`, `zaman-kapsulu/README.md`. Bu kanala uymayanlar alınmadı (aşağıda liste).

## 6 Ara — Avlu ve Zaman Kapsülü'nden aktarılanlar (kanal sahibi: "bilgi birikimini ve çalışma şeklini bu ortama aktar")

### İzleyici verisinden (en değerli)
- **İlk kare = olayın kendisi.** Avlu: olayı gösteren ilk kare (dil direğe yapışık) izlemeye devam %71, hazırlık karesi (burnunu tutan adam) %31–59. ZK4: zayıf ilk kare %28. → Bizde ilk kare: kesitin en çarpıcı anı (kaynayan su, buzlanan boru, dönen tambur). Sakin dış görünüş ya da "işte bir buzdolabı" karesi YOK.
- **Büyük kopuş 5–13. saniye** (kanca bitip açıklama başlayınca). 2. cümle açıklama değil, tırmandıran ikinci çarpıcı bilgi ya da "bekle" sözü. "Çünkü…" 3. cümleden sonra ve en çok 1 cümle ≤10 kelime; aynı anda kesitte gösterilir.
- **İlk cümle kapağı tekrar etmez;** üstüne yeni bir ayrıntı koyar. Merak boşluğu: kapak sorar, ilk cümle cevabın yarısını verir, kalanı videoda mutlaka karşılanır.
- **Uzun videoda** ana vaadin ilk kanıtı en geç 0:30–0:40'ta; ilk 2 dakikada ansiklopedik blok (teknik özellik listesi, tarihçe) yok; her 20–40 sn yeni soru ya da "ama"; vaat cümlesi ≤10 sn.
- Shorts hedefi izlemeye devam **%60+**; sürekli %35 altında kalan format bırakılır.

### Kapak ve paketleme
- Kapak yazısı **en çok 2 satır, satır başı ≤10 harf** (uzun satır 3 satıra taşıyor). Yazı ana nesneyi örtmez; çekince korunur (soru ya da "OLABİLİR").
- Başlık: arama sorgusu birebir ("Kombi Basıncı Neden Düşer?") + cevabı vermeyen merak; ≤60 karakter; gerçekçi AI görüntüsünü gerçek olay gibi sunan başlık yok.
- Uzun videoda Test ve karşılaştır için gerçekten farklı 3 küçük resim; kapaktaki cihaz izleyicinin evindekine benzesin (Avlu geko dersi: tanıdık olmayan görünüm tıklanmadı).
- Sabit yorum: konuya bağlı, tek kelimeyle cevaplanan soru ("Seninki kaç bar gösteriyor?"). Açıklamanın 2. satırı (2. videodan itibaren) önceki videoya yönlendirir; Shorts "İlgili video" = aynı cihazın uzun videosu.

### Senaryo ve Türkçe seslendirme
- Rakam yazılmaz, sayılar yazıyla; "ise" kullanılmaz; "haneli" yerine "basamaklı". Yabancı/teknik kelimelerin okunuşu `ses` alanına (eşanjör, kompresör, rezistans, termostat — ilk videoda dinlenip listeye eklenir).
- Birbirine benzeyen iki kelime aynı cümlede art arda gelmez; aynı ifade art arda iki cümlede tekrar edilmez; Shorts cümlesi ≤10 kelime, uzun ≤18.
- Son kontrolde testi geçen 1 kelimelik farklar da okunur; anlam değişirse `--cumle` ile yeniden; 3 denemede olmazsa cümle yeniden yazılır. Puck bazen cümle başında "he he"/nefes artığı üretir: `ses_orijinal/` ilk 1,2 sn'ye bak, ölçmeden kesme.
- Tek geçiş loudnorm (-16…-13 LUFS); sınırlayıcı + çift kodlama konuşmayı bozar.
- Shorts'a kısaltırken çekince ve güvenlik cümlesi korunur; Shorts metni de ayrıca bilgi kontrolünden geçer.

### Bilgi doğruluğu
- Her cümle → kaynak (`kaynak_eslesme.md`). Doğrulanamayan sayı çıkar ("birçok"); açılamayan kaynak listeye yazılmaz. "Nadiren, çoğu, en" gibi nitelemeler kaynakta aynen geçiyorsa.
- Bir cihaz tipinin bilgisi hepsine genellenmez (yoğuşmalı/konvansiyonel kombi, no-frost/statik buzdolabı, inverter/on-off klima ayrı söylenir).
- Bilgi kontrolcüsünün önerisi de doğrulanır.

### Görsel ve klip (AI ile kesit — bu kanalın en zor yanı)
- Görselde **yazı yok**; yazı taşıyan nesnelerde (ekran, manometre kadranı, düğme, etiket, enerji etiketi) nesnenin kendi tarifine "blank dial, no digits, no labels, no brand" yazılır. Yazı çıkan görsel kullanılmaz, yama yapılmaz; gerekirse aynı görsel referans verilip nano-pro ile "yalnız kadranı boşalt".
- Kesit yalnız **basit, büyük** yapılarda güvenilir; ince yapı iki denemede olmazsa makro yakın plan ya da sade şema. Kesit görseli görsel denetçiden ayrıca KABUL alır (parça sayısı, akış yönü fiziğe uygun mu: sıcak su yukarı, soğutucu akışkan döngüsü kapalı).
- Ok, etiket, akış çizgisi, rakam **kurguda** eklenir (video.py `grafik`), yapay zekâya çizdirilmez.
- Düzenleme modeli yanlış şeyi SİLMEKTE iyi, eksik özelliği EKLEMEKTE kötü; kahraman nesneyi büyütüp küçültmek tutmuyor → iki denemede olmazsa sıfırdan üret.
- Kling: bitiş karesi varsayılan = başlangıç görseli (uydurma nesne ve morf önlenir); ilerleyen eylemde istenen son durumun görseli. Her klip 0,5–0,6 sn kare şeridiyle taranır; son kare ilk kareyle karşılaştırılır; temiz aralık `kt`, tekrar kullanımda `klip_bol.py`. İlk klip kontrol edilmeden diğerleri üretilmez.
- Kadraj: ana nesne Shorts'ta altyazının (%70–77) üstünde, kapak yazısının altında; önizleme sayfası her zaman gözle (Read) incelenir.
- Tutarlılık: tekrar eden cihazın rengi/şekli sahneden sahneye kayabilir → ilk onaylı görsel referans (`ref_<cihaz>.jpg`) her çağrıda verilir; son sahne aynı ışık ve stil isteminden.

### Tempo ve ses (Shorts)
- Anlatıcı 0,15 sn'de başlar; ilk saniyede olay sesi (kaynama, tık, vınlama, su sesi); ilk 10 sn'de ≥6–8 ses olayı, her biri ekrandaki olaya bağlı; vurgu kelimesinin ±0,3 sn'sine efekt konmaz.
- Görüntü değişimi ≤1,5 sn (Beluga katmanı: `araclar/beluga_bol.py` + `beluga_ses.py`); kesmeden sonra kare sayfasına bak.
- Efektler yalnız CC0 (Freesound, `hayvan-kanali/sesler/efekt/freesound/KAYNAK.md`). Müzik telifsiz; uzun videoda sakin merak müziği.

### Teknik ve iş akışı
- Uzun işler (klip, ses, video, son kontrol) arka planda, ≥1 saat süre sınırıyla; kesilirse Replicate'teki son işlere bak, tahmin oluştuysa yeniden ödeme yapma.
- `video.py`/son kontrol yalnız `hat.py` ile (tek hat, kilitli; disk ≥5 GB; `_gecici` silinir). Aynı anda iki oluşturma yok — üç kanal aynı hattı paylaşır.
- `senaryo.json` her zaman `"imza"` alanı taşır (Evdeki Makine imzası); yoksa video.py Avlu imzasını ekler. Teslimden önce `grep -c AVLU yukleme.txt` = 0.
- Kredi: büyük harcamadan önce kalan kredi kontrol; 402 = kredi bitti → kanal sahibine söyle.
- Her yeniden üretimden sonra son kontrol baştan; teslim dosyası yeniden kopyalanır ve `cmp` ile doğrulanır; eski sürüm gönderildiyse "eskisini kullanma" denir.
- Kanal sahibine giden her şey Türkçe; görsel istemleri içeride İngilizce kalabilir.

### Politika (YouTube yardım 1311392; yaptırım aynı sahibin bütün kanallarına uzanabilir)
- **İskelet döner (5 tür):** (a) nasıl çalışır / süreç, (b) neden bozulur / belirti, (c) mit–gerçek ("Termos ağzına kadar dolu mu tutar?"), (d) eski–yeni ya da iki tip karşılaştırma, (e) "ya olmasaydı?" (ör. supap olmasaydı). Art arda iki videoda aynı iskelet yok.
- **2. cümle kalıbı ve ara kanca döner** ("Neden mi?" / "Asıl sır şu:" / "Dur, bitmedi."); art arda aynısı yok.
- Doldurmalı başlık şablonu yok ("X Nasıl Çalışır?" tek kelimesi değişen seri); oynatma listesi adı ortak olabilir.
- Anlatıcı "usta/uzman" rolüne girmez; tamir tavsiyesi vermez, kararı "yetkili servis"e bırakır.

## Alınmayanlar (bu kanala uymuyor)
Karamel/adam karakterleri ve insan yüzü tepkileri (yüzsüz, karaktersiz kanal), Zack'in "şok/iğrenç gizli gerçek" konu kuralı (bizde merak + işe yarar bilgi; şok yalnız gerçekse), hayvan kanalına özel kurallar (iNaturalist, tür anatomisi, veteriner), Avlu'nun 14 kişilik tam ofis zinciri ve puan tablosu (ilk 4 videoda hafif zincir; kanal büyüyünce açılır), döngü sonu (Avlu'da da tutmadı), "sakın yapma" başlık kalıbı, Avlu'ya özel disk/kaynak notları.

## Kendi derslerimiz
- (6 Ara, kanal kurulumu) ChatGPT banner'ı 1672×941 verdi (YouTube ≥2048×1152 ister) ve telefon uygulaması kenarları yakınlaştırıp kesti → yazı ve önemli nesneler görselin ortadaki ~%60'ında kalacak şekilde küçültüldü. Kanal görsellerinde her zaman güvenli alan önizlemesi yapılır.
- (6 Ara, Blender termos) Dikey ve yatay kadraj ayrı kurulur; ışıkları zemine yakın koyma (zeminde keskin çizgi); küçük zemin düzlemi ufukta köşe bırakır; ayrıntı `araclar/blender/BLENDER.md`.
- (6 Ara, em1 metin) Bu ağdan pek çok site açılmıyor (Britannica 403, HowStuffWorks boş): kaynak sayfası senaryo yazılmadan ÖNCE açılıp arşivlenir; ipucu cümlesi açık bir sayfada alıntıyla bulunmadan yazılmaz. Gerekirse ağ izni ilk adımda istenir (6 Ara: explainthatstuff.com, howstuffworks.com eklendi).
- (6 Ara, em1 metin) Shorts'ta cevap 6. sn'den önce bitmesin: 2. cümle açık döngü kurar ("Nereden mi? Sonda."), cevap son üç cümlede. Son cümle ile sabit yorum aynı soruyu sorar. Bir nesneye tek ad (kapak/tıkaç karışmasın).
- (6 Ara, em1 metin) Kapak mutlak iddia taşıyorsa ("SOĞUMAZ?") metinde bir çekince cümlesi olur ("yine de sızıyor").
- (6 Ara, em1 video) Kalite kontrol: efektler ve müzik çok kısık kaldı (konuşmanın 25+ dB altı); müzik -21 dB bile alçak. Sonraki videoda başlangıç: muzik_db -17, alt kesme efektleri -15, cümle efektleri -13…-15; efekt sonrası efektli−efektsiz farkı ölçülür (müzik de bu farkın içinde).
- (6 Ara, em1 video) Durağan Blender görselleriyle Shorts: uzun cümlede 3 alt çekim (~1,4 sn) + a/b yakınlaşma yeterli tempo veriyor; aynı sahnenin farklı kadrajları kullanılabilir. Blender'da havada duran parçalar yanıltıcı → nesne ya yerinde ya hiç.
- (6 Ara, em1 video) Yeniden üretimde efekt_ekle.py eski video_efektsiz.mp4'ü kullanır → hat.py'den önce video_efektsiz.mp4 silinir.
- (6 Ara, em1 video) Seslendirmede "kaçağın" 5 denemede "kaçan" okundu → cümle eş anlamlıyla yeniden yazıldı, ilk denemede doğru.
- (7 Ara, em2) Blender cihaz modeli küçük boyutta tanınmalı: imza parça (su ısıtıcıda ağız/gaga) şart; ilk tur "cam kavanoz" dendi. Su gibi sıvılar transmission yüksekken arka plana karışır → koyu renk + ışıklı yüzey çizgisi.
- (7 Ara, em2) Animasyon (2 sn, 48 kare, 720x1280, 24 örnek) ≈20 dk; hareket ilk 0,5 sn'de belirgin olmalı (kabarcık hızı, kamera ilerlemesi ≥%25). t=0 karesi doğrudan yakın kadrajla başlasın (metin editörü).
- (7 Ara, em2) Uzun sürer: tekrar okunan cümleler uzayabilir → toplam 30 sn'yi aşarsa ses_orijinal yedeği + atempo 1,07; sfx zamanları /1,07.
- (7 Ara, em2) Müzik -17 dB bile sidechain yüzünden boşlukta -40 dBFS; -12 dB ile ≈ -35 dBFS (hedef). Yeni varsayılan muzik_db -12. Vurgu kelimesinin (ör. "şıklar") üstüne alt kesme efekti düşmesin; o cümlede alt kesme efekti konmaz.

## em2 v3 dersleri (7 Ara)
- Dış (yapay zekâ 3D) ve iç (Blender) modeli aynı silüet/kapak/sap ile kur; geçişi 0,2–0,3 sn çapraz geçişle bağla.
- Buhar: küre boylarını çeşitlendir, yukarı doğru sol, kapakta ince sütun — "pamuk top" görünmesin.
- Kapak yazısının üst satırı Shorts arayüzüne yakın olmasın (%6+ aşağıdan başla).
- Kesme sonrası tüm ışıklar (LED dahil) sönmeli.
- Ortam değişirse (lacivert stüdyo → mutfak) README kimlik bölümünü aynı gün güncelle.

## em3 dersleri (7 Ara)
- ğ'li kısa kelimeler (buğu, buğuyu) Whisper'da "bu / bu oyu / buuyu" çıkıyor; seslendirme doğru olsa da son kontrolde tutmuyor. Anahtar kelime ğ'li ise sesli cümleyi eş anlamlıyla kur ("terliyor"), kelimeyi kapak/başlık/altyazı/sabit yorumda tut. Bunu metin aşamasında yap.
- Gece sahnesinde saydam (transmission) damla koyu delik/kir gibi görünür. Buğulu camda damla: buğu renginde dolgu + Layer Weight ile koyu kenar + yalnız damlaları aydınlatan küçük ışık (light linking) + çakışmasız yerleşim. Onaydan önce 180x320 "su mu, kir mi" testi.
- Kesit (boolean) çok parçalı küre bulutunu kesmeyebilir: kesilen yarıdaki parçalar havada kalır. Bulutu baştan yalnız görünen yarıya yerleştir.
- Odak dışındaki kameraya yakın nesneler (nem kabarcıkları, kar) ekranı beyaz lekeyle kaplar; kameradan ≥0,3 m uzak tut ya da kaldır.
- Her büyük çizimden önce düşük çözünürlüklü deneme karesine kendim dikkatle bak; denetçiye giden hataları önce ben yakala (em3'te iki tur yeniden çizim bundan çıktı).
- Arka planda uzun çizim: tek betik ≤2 sa; ikinci iş beklerken süre sayar → ikinciyi birincisi bitince başlat.

## em4 dersleri (8 Ara)
- Kesit modelinde her borunun iki ucu bir parçaya bağlı olmalı; kurulumdan sonra yakın kamerayla "açık uç" turu at. Akış noktaları borunun üstünden gitsin; durağan karede akış noktası koyma (havada disk gibi görünür).
- Hareketli parçada (kalkan başlık, açılan kapak) gövdeye bağlı mil/menteşe/yay olsun.
- Konu bir ölçüyse (basınç, sıcaklık) gösterge sahnesi senaryo aşamasında planlanır (rakamsız kadran, renkli bölge, ibre).
- ç-ç kaynaşması ("Basınç çok") ses tanımada bozulur; 2 denemede tutmazsa eş anlamlıyla yeniden kur ("fazla yükselirse").
- "Kaçak" kombi bağlamında gaz kaçağı çağrışımı yapar → su için "sızıntı". Kaynakta olmayan sıralama sözü ("asıl", "en sık") kullanma.
- Detay sahnelerinde karanlık dünya metalleri siyah gösterir; dünya ışığını biraz aç, metalliği 0,6–0,7'ye indir.

## emU1 dersleri (8 Ara, ilk uzun video)
- Uzun videoda her mekanizma cümlesinin öznesi cihaz tipiyle yazılır ("yoğuşmalı", "fanlı", "bazı kombiler"); "kombi" tek başına genelleme yapmaz.
- Kanca vaadindeki her şikâyet videoda cevaplanır; 15–20 sn'den uzun sorusuz dizi olmaz ("Peki …?").
- Başlıkta "İçini açtık" gibi gerçek söküm çağrıştıran söz yok; "3D kesitle" de.
- Bölüm adları izleyiciye görünür: iç terim ("Kanca") yok, arama niyetli ad. hat.py zaman damgalarını yukarı yuvarlıyor → yükleme öncesi gerçek başlangıca (aşağı) çek.
- Kapak şeridi başlığı tekrar etmez; uzun videoda A/B/C kapak (kapak_alternatifler).
- Akış yönü iddia edilen sahnede iki yön de belirgin (iri, ışıklı, farklı renk) + ok; yön nokta takibiyle doğrulanır.
- Yatay için her sahneye yerli yatay kadraj (YATAY_KAM); dikey görseli kırpma.
- Müzikli bitmiş videoda ses tanıma her kurulumda biraz değişir: tutmayan cümle tek tek yeniden okunur; "brülör" gibi kelimede `ses` alanına Türkçe okunuş ("bürülör").
- (8 Ara) Etiketler görselin içine çizilir → çekim planında etiketli görsele yakınlaştırma (kırpma) yapılmaz; yalnız hafif hareket (1.0 → 0.95). Yakın plan gerekiyorsa Blender'da ayrı kadraj (kp_ sahnesi) çizilir.

## Etiket yerleşimi (em4 v2 görsel RET, 08.12.2026)
- Etiket hedef parçanın, başka etiketli parçanın ya da eylemin (damla, ok, ibre, alev) üstüne konmaz. Boş alana konur, parçaya uzun ince çizgiyle bağlanır. Çizgiler birbirini kesmez.
- Dikey Shorts'ta etiket alt %21'e (başlık ve kanal adı alanı) ve sağ %14'e (düğmeler) girmez. Altyazı bandı (%17–33) de boş kalır.
- Dikey kesitte en fazla 4 etiket olur; yalnız anlatılan hikâyenin parçaları etiketlenir. Yatayda 7 etiket sığar.
- kombi_sahne.py içindeki etiketleri_kur aday taraması yapar (engeller, çizgi kesişmesi, mesafe). Sahneye özel eylem noktaları ENGEL sözlüğüne yazılır.
- Uzun videoda bir görüntü 8–10 sn'den uzun durmaz; aynı görsel tekrar edecekse x-ray yakın plan ya da klip ile bölünür (emU1 v2 kalite notu).
- Kapak A/B/C yalnız yazıyla değil görselle de farklı olur; kapak görseli etiketsiz çizilir (`ETIKETSIZ=1`).

## em5/em6 dersleri (9 Ara)
- Animasyonlu parçanın dönme noktası kontrol edilir (kutu() nesnesinin merkezi dünya merkezinde kalabiliyor → `origin_set(ORIGIN_GEOMETRY)`); klipten sonra 6+ karelik şeritle bakılır.
- Soru kapaklı Shorts: 1. cümle cevabın yarısı, 2. cümle açık döngü; kalıp her videoda değişir ("Peki…?" em4 ve em5'te kullanıldı → sıradakinde "Nasıl mı?", "Dur, bitmedi.", "Asıl ipucu şu:").
- Shorts ≤30 sn: ara kanca eklemeden önce süre hesabı (ham ses / atempo + duraklar); `bitis_sn` 0,6'ya inebilir.
- Kapak yazısı sönerken (ilk ≈2 sn) etiketli görüntü konmaz; ilk iki çekim yazısız.
- Dikey ayrıntı sahnelerinde otomatik etiket taraması yetmezse `SERBEST_SABIT` ile elle konum verilir; tek görüntü ≤3,5 sn (yazısız yakın plan kırpmaları kullanılabilir).
- "gaz" gibi kısa anahtar kelimeler müzikle yanlış duyulabilir ("kızın"); large-v3 doğrular, kanal sahibine dinletilir.

## "Herkes Merak Eder mi?" puanları — planlı Shorts (9 Ara)
| Video | Başlık | Puan (ev/tek cümle/şaşırtma/ilk kare/paylaşma) | Öneri |
|---|---|---|---|
| em1 | Termos Çayı Nasıl Sıcak Tutar? | 2/2/1/2/1 = 8 | isteğe bağlı: "Termos Sıcağı da Soğuğu da Nasıl Tutuyor?" (9; videoda soğuk cümlesi var) |
| em2 | Su Isıtıcı Neden Kendiliğinden Kapanır? | 2/2/1/2/1 = 8 | kalsın |
| em3 | Çift Camın Arasında Buğu Varsa Ne Demek? | 1/2/1/2/1 = 7 | yeniden çerçeve: "Çift Cam Neden Buğu Yapar? Yeri Çok Şey Söyler" (9) |
| em4 | Kombi Basıncı Neden Düşer? | 2/2/1/2/1 = 8 | kalsın (arama sorgusu) |
| em5 | Kombide Alev Sönerse Ne Olur? | 2/2/2/1/2 = 9 | kalsın |
| em6 | Yoğuşmalı Kombi Nedir? Farkı Ne? | 1/1/1/1/1 = 5 | → "Yoğuşmalı Kombinin Borusundan Akan Su Nedir? 💧" (metin editörü: kapak YOĞUŞMALI/NEDİR? ile uyum) → 10 Ara: terim çıkarıldı (HM 2. soru) "Kombinin Borusundan Neden Su Akıyor? 💧", kanca BORUDAN SU/NEDEN AKAR? |
- Başlık, kapak ve ilk 10 sn'deki cümle aynı soruyu sorar; başlığın cevabı ilk 8 sn içinde duyulur (metin editörü, 10 Ara).

### em6 v2 dersleri (10 Ara)
- Başlıktan terim çıkarılınca ilk konuşulan cümle, kanca yazısı ve İLK KARE aynı nesneyi (burada boru ve su) göstermeli; kanca değişince çekim planı da yeniden kurulur.
- Karşıt iki cihaz tipinde "burada/bunda" yerine tipin adı; "Bu su" gibi göndermeler başlıkta olmayan kapsama dayanmaz.
- Cümle değiştirirken "ise" ve ≤10 kelime betikle denetlenir; bilgi ve metin istekleri çatışırsa ikisini karşılayan üçüncü ifade aranır.
- Bir model yeniden çizilince bütün türevleri (yazısız, yakın plan) aynı işte yeniden üretilir; dosya tarihleri kontrol edilir.

### emU2 dersleri (10 Ara)
- Uzun videoda arka plan bloğundan önce vaadin ilk kanıtı tek cümleyle verilir (≤0:20); arka plan sonra derinleştirir.
- Çok nesneli sahneler (dengeleme gibi) planlamada 3 yakın plana bölünür; aynı kadraj ≤8 sn, hiçbir zaman ≥12 sn.
- A/B/C kapakları gerçekten farklı kompozisyon olmalı (yalnız yazı değil).
- Buzlu cam içinde küçük parçacıklar kaybolur: alfa ≤0,06, parça yarıçapı ≥0,004, arkadan ışık.
- Döndürülmüş kutu + uygulanmış konum = dünya merkezinde dönen çubuklar; döndürmeden önce konumu nesneye ver.

## em7 dersleri (12 Ara)
- Kapanış sorusu seslendirilmez (README 16g). Ekranda yazı olarak verilir ve son 0,4 sn'de söner, böylece döngü karesi temiz kalır. Aracı: araclar/em7_kapanis_sorusu.py. Okunması için bitis_sn ≈2,2 olmalı.
- Yakınlaşan çekimlerde etiketli görsel kullanılmaz, sN_yazisiz kullanılır. Yoksa etiketler kadraj kenarında kesilir.
- Altyazı bandı (%72–80) etiket yasağı bölgesidir.
- İlk kare adayı, kanca yazısı simülasyonuyla seçilir. Ana nesne yazının arkasında kalmamalı.
- 2. cümle 1. cümleyi tekrarlamamalı, açık döngü kurmalı. "Peki…?" kalıbı dönüşümlü kullanılır.
- Mutlak cevap ("hiçbir yere") yerine kaynağın dili kullanılır ("gidecek yer bulamayınca").
- hat.py yukleme.txt dosyasını yeniden yazar. Sabit yorum ve ayarlar kurgudan sonra eklenir.

### em8 dersleri (12 Ara 2026)
- Blender etiketleri 3D nesne olarak ilk kare kamerasına göre kurulur; kamera hareket eden klipte etiket hedefinden kayar. Hareketli klipler her zaman ETIKETSIZ=1 ile çizilir; etiket yalnız durağan görselde.
- Hareketli klip 720×1280/24 örnek/48 kare, 4 paralel işte çok yavaş (≈4 dk/kare); 540×960/16 örnek/36 kare ≈1 saatte biter.
- İlk kare kurulurken kanca yazısı için üstte ~%28'e kadar boş alan bırakılır (ses halkası, ok gibi anahtar nesne bu çizginin altında).
- "çoğu zaman" gibi koşul sözcüğü bir Shorts'ta en çok iki kez; cümle başı ğ'siz kurulur ("Duyduğun" yerine "Bu tıkırtı").
- Açıklama kaynak listesinde üretici yardım sayfası olabilir, perakendeci (mağaza) sayfası olmaz.
- (14 Ara, kanca doktoru em2 7/10 vs em1 9/10; izlenme oranı %41,8 vs %51,6) İlk kare dış görünüş değil kesit; ilk cümle "Klasik X'ler," gibi konu tanıtımıyla değil tezatla başlar; kapak sorusunun ipucu ilk karede görünür.
