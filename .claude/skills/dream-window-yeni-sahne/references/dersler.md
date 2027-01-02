# Ofisin dersler defteri

Bu defter ofisin hafızası. **Her çalışan ve denetçi işe başlamadan önce okur.** Patron her onay turundan sonra yeni dersleri ekler:
- RET nedenleri
- patronun kendi yakaladığı hatalar
- kullanıcının fark ettiği sorunlar

Amaç aynı hatanın ikinci kez olmaması ve her videonun bir öncekinden iyi olması.

Biçim: tarih ve sahne · ne oldu · bundan sonraki kural · sorumlu.

## Kullanıcının yakaladığı hatalar (en ağır dersler)

- **Kasım 2026, 11 Kuzey ışıkları iglo:** Kuzey ışıkları her 8,5 saniyede tekrar ediyordu ve bunu kullanıcı fark etti.
  - **Kural:** Her videoda `dongu_sn: 96`. Gökyüzü ve deniz gibi klipler `zaman_bukme` ya da `karisik` ile oynatılır.
  - Her video gönderilmeden önce `kontrol.py` testinden geçer.
  - Sorumlu: yapımcı ve kalite kontrol.

## Ofis içinde yakalanan hatalar

- **18 Kasım, 20 göl kulübesi (kalite kontrol RET):** 4K etiketli küçük resimler (`_4K.jpg`) üretilmemişti.
  - **Kural:** Üretim bitince yapımcı `python3 kapak.py <sahne>` ve `python3 kapak4k.py <sahne>` komutlarını çalıştırır.
  - Teslim listesinde altı küçük resim olmalı: A, B, C ve üçünün `_4K` sürümü.
  - Sorumlu: yapımcı.
- **18 Kasım, 25/27/28 (patron yakaladı):** Metin yazarı, yapımcı `sahne.json`'u son hâline getirmeden yazdı. Shorts başlıkları ekrandaki yazılarla tutmadı.
  - **Kural:** Metin yazarı, yapımcının raporu gelmeden ya da `sahne.json` > `shorts`/`shorts2` > `baslik`/`alt` kesinleşmeden Shorts metni yazmaz.
  - Yazdıktan sonra her Shorts başlığını ekran yazısıyla karşılaştırır. POV kancası aynı olmalı.
  - Metin editörü de bunu ayrıca kontrol eder.
  - Sorumlu: metin yazarı ve metin editörü.
- **18 Kasım, 27/28 (patron yakaladı):** Küçük resim alt yazısında "Crackling Fireplace" yazıyordu. Oysa sahnede soba (27) ya da yalnızca kor (28) vardı.
  - **Kural:** Metindeki her öğe görselde gerçekten olan şeyi anlatır: şömine mi, soba mı, kor mu, ateş yok mu?
  - Sorumlu: metin yazarı.
- **18 Kasım, 23 (sistem durdurdu):** Yapımcı ücretli API çağrısı (Kling) yapmaya çalıştı ve izin sistemi engelledi.
  - **Kural:** Para harcayan çağrıları yalnızca patron yapar, o da kullanıcının doğrudan onayıyla.
  - Çalışan, ücretli bir işe ihtiyaç görürse durur ve gerekçesiyle patrona bildirir.
  - Sorumlu: herkes.
- **18 Kasım, 27/28 (yapımcı yakaladı):** Kullanıcının gönderdiği iki görselin dosya adları karışıktı.
  - **Kural:** Görsel numarasına güvenme. Görseli Read ile aç ve içeriğin istenen sahne olduğunu doğrula.
  - Sorumlu: yapımcı.

- **18 Kasım, 21 Paris (patron ve kalite kontrol yakaladı):** Shorts ekran yazısı, Shorts'un kendi kadrajında görünmeyen bir şeyi vaat ediyordu.
  - Birinci Shorts'ta "Crackling Fireplace" yazıyordu ama şömine kadraja hiç girmiyordu.
  - İkinci Shorts'ta "the Eiffel Tower is sparkling" yazıyordu ama kule açılış karesinde yoktu.
  - **Kural:** Shorts yazısındaki her öğe Shorts'un kendi kadrajında görünür. Yazıda adı geçen öğe tercihen açılış karesinde (`bas`) olur.
  - Yapımcı `bas`/`son` noktalarını seçerken kaynak görselden kırpıp bakar. Metin yazarı da yazıyı bu kadraja göre yazar.
  - Aynı sahnenin iki Shorts'u farklı karelerle açılır (örneğin biri ateşle, diğeri pencereyle ya da `yakin` ile).
  - Sorumlu: yapımcı ve metin yazarı.

- **18 Kasım, 22 Tokyo (metin editörü işaretledi, patron düzeltti):** Başlıkta "Lofi Chill" yazıyordu ama videoda müzik yok. Öyküde de "a pot of green tea" geçiyordu, oysa görselde tek bir fincan var.
  - **Kural:** Başlık, etiket ve açıklama videoda olmayan bir şeyi vaat etmez. "Lofi", "music", "piano" gibi kelimeler müziksiz videoda kullanılmaz. Müzik bekleyen izleyici hemen çıkar ve izlenme süresi düşer.
  - Öyküdeki nesnelerin türü ve sayısı (fincan mı, çaydanlık mı) `onizleme.jpg` açılarak görselle karşılaştırılır.
  - Öyküdeki hareket ve ses iddiaları (sallanan fener, geçen tren, uğuldayan rüzgâr) videoda ya da `sahne.json` > `ses` içinde gerçekten olmalı. Olmayanlar sabit bir betimlemeye çevrilir ("parlıyor", "duruyor"). Kalite kontrol 22'de yakaladı.
  - Sorumlu: metin yazarı.

- **19 Kasım, 23 deniz kulübesi (iki denetçi RET):**
  - Fener ışını "dönüyor" (sweeps) diye anlatıldı, oysa videoda sabit. Bu, Shorts ekran yazısında da vardı ve Shorts'un yeniden çizilmesi gerekti.
  - Pusula ve harita öyküde yanlış yerdeydi.
  - Öyküde 09 deniz feneri sahnesiyle aynı kalıplar vardı.
  - Ses listesinde dalga sesi yokken "storm sounds" etiketleri kullanıldı.
  - **Kural:**
    - Metin yazarı her cümlenin fiilini `sahne.json`'daki hareket listesiyle (ateş, yağış, buhar, su, sallantı, ek klip) ve `onizleme.jpg` ile eşleştirir. "sweeps, drifts, swings, sways, boils, hums" gibi fiillere özellikle dikkat eder.
    - Aynı temadaki eski sahnenin öyküsünü yan yana açıp kalıpları karşılaştırır.
    - "sounds" kelimesi yalnızca ses listesinde gerçekten olan şeyler için kullanılır.
  - 24–28'deki benzer hatalar bu ders sayesinde üretimden önce düzeltildi (25: "Jungle Sounds" → "Misty Jungle").
  - Sorumlu: metin yazarı.

- **18 Kasım, ilk fikir toplantısı (patron yakaladı):** İki fikir, Shorts açıklamasına ve yorumuna tıklanabilir bağlantı konabileceğini varsaydı.
  - **Kural:** YouTube bu yüzeylerde bağlantıları tıklanabilir göstermiyor. Shorts'tan uzun videoya tek köprü "İlgili video".
  - Bir yönlendirme fikri önermeden önce o yüzeyde bağlantının gerçekten çalışıp çalışmadığını doğrula.
  - Sorumlu: herkes.
- **18 Kasım, fikir toplantısı:** Aynı görüntünün farklı ses karışımlarıyla ayrı videolar olarak yayınlanması önerildi.
  - **Kural:** Bu yapılmaz. Yeniden kullanılmış içerik riski taşır ve İş Ortağı Programı başvurusunu tehlikeye atar.
  - Sorumlu: herkes.

## Tekrarlayan teknik hatalar (dikkat listesi)

- **Ateş kutusu yanlış yere oturuyor.** Bu dizide altı kez oldu:
  - 19'da koltukta, 20'de fenerde, 26'da mumda, 28'de kâğıt fenerde.
  - 27'de kutu camın yalnızca bir kısmını kaplıyordu.
  - **Kural:** Otomatik ateş kutusuna asla güvenme. Her zaman algılama görseline bak, gerekirse kutuyu yalnızca alevlerin üstüne elle çiz.
- **Pencere kutusu taşıyor:** Masa, minder ya da yastık kutunun içine giriyor.
  - **Kural:** Taşan bölümleri `haric` ile çıkar, öndeki bitkileri ve mobilyayı da.
- **Işık noktaları yanlış nesnelere düşüyor:** Zemin yansımaları, kitap sırtları, metal parlamaları.
  - **Kural:** Işık listesini tek tek gözden geçir.
- **Disk doldu, son birleştirme yarıda kesildi (20, 16 Kasım).**
  - **Kural:** İşe başlamadan boş yere bak. Biriken eski dosyaları temizle.
- **Başlık 100 karakteri aştı (13–20).**
  - **Kural:** Her başlık en fazla 95 karakter olmalı. Python `len()` ile ölç.
- **B küçük resmindeki "3 HOURS" etiketini YouTube'un süre yazısı kapattı.**
  - **Kural:** Sağ alt köşeye yazı ya da etiket koyma.
- **Shorts sade bir kareyle açılıyordu** (koltuk, yorgan).
  - **Kural:** Shorts'un ilk saniyesi en etkileyici manzarayla başlar (`bas` noktası).
- **Ses kaynağı satırları:** Kaynak satırı her zaman `sahne.json` > `ses` içinde gerçekten kullanılan dosyalara göre yazılır. Örneğin 21'de yalnızca Pixabay sesleri vardı, Wikimedia atfı gerekmedi. Klasörde duran ama kullanılmayan dosya atıf gerektirmez. Kaynak satırını yazmadan önce `sahne.json` > `ses` yollarını tek komutla listele; klasördeki dosyalara bakma.

## Kalite çıtası: "en iyisi" ne demek?

- Açılış karesi ve küçük resim, bir telefonda kaydırırken insanı durduracak kadar güzel olmalı.
- Sahnedeki her hareket doğal olmalı: ateş, kar, yağmur, buhar, su. Abartılı ya da yanlış yerde hareket, hiç hareket olmamasından kötüdür.
- Her video kanaldaki diğerlerinden ayırt edilebilmeli: farklı mekân, farklı öykü, farklı kanca.
- Bir şeyden emin değilsen raporunda açıkça yaz. Saklanan bir şüphe, sonradan kullanıcının yakaladığı bir hataya dönüşür.

- **"Sahibi sobayı yakar, çaydanlık üstte" kalıbı yasak (24 tekne evi RET'i).** "Its owner lights the (little iron) stove, sets the kettle on top" ve "When the rain(s) come/arrive, its owner lights…" kanalın klişesi oldu (15, 18, 20, 24, 25'te geçti). Öykü yazmadan önce eski öykülerin ilk iki cümlesini `grep -h -A3 DESCRIPTION dream-window/*/yukleme_3saat.txt` ile karşılaştır; kimsenin bir şey yaktığını/hazırladığını anlatmak yerine sahnedeki sesi ve ışığı (yağmur, çıtırtı, yansıma, buhar) öznesi yap.
- **Shorts'un `son` karesi de yazıdaki öğeyi içermeli (24 tekne evi notu).** shorts 1. saniyede sobayla açılıyordu, ama 24. saniyede soba kadrajdan çıkıyordu ve "Wood Stove" yazısı yalnızca açılışta doğruydu. **Kural:** `bas` ve `son` seçerken iki kadrajı da sahne.png üzerinde hesapla (h = H/yakin, w = h·1080/1920); yazıdaki öğe iki uçta da görünsün. Denetimde 1. ve 24. saniye kareleri birlikte zorunlu.
- **Bir sahnenin iki Shorts'u aynı yolu ters yönde gezmemeli (25 ağaç ev).** shorts 1380→700, shorts2 700→1380 ayarlanmıştı; iki Shorts aynı karelerden oluşuyordu, yalnızca yön farklıydı. Bu "yeniden kullanılmış içerik" izlenimi verir. **Kural:** shorts2 farklı bir yakınlıkla (`yakin` 1.4–1.5) ve farklı bir yolla gezer; iki Shorts'un `bas`/`son` değerlerini yan yana yazıp karşılaştır.
  - **Patron açıklaması (26 dağ tapınağı):** Tek öğeli yazı ("the tea is still warm") iki uçta da görünmeli. İki öğeli alt yazıda ("Snowfall & Crackling Fire") ve yol pencereden ocağa uzanıyorsa öğelerden biri açılış karesinde, öteki dönüş karesinde (24. sn) görünebilir; izleyici ikisini de aynı Shorts'ta görür. Açıklamadaki öğeler de Shorts boyunca bir uçta görünmeli. Kadraj genişliği iki öğeyi tek karede almaya yetmiyorsa bu kabul edilir; açılış karesinde yazıdaki öğelerden hiçbiri yoksa kabul edilmez.
- **Ödünç ateş klibinin zemini (tuğla, cam) yeni ocağa taşıyordu (26 dağ tapınağı RET'i).** 03'ün şömine klibi irori'ye kondu; alevin çevresinde tuğla duvarlı dikdörtgen bir levha seçiliyordu. 720p'de zor fark ediliyordu, Shorts yakın planında ve 4K'da açıkça görünüyordu. **Kural:** Ödünç klip kullanılan her sahnede, üretimden önce ateş bölgesini 3× büyütülmüş tek kare olarak çıkar ve bak (`dream-window/araclar_test_ates.py <sahne> <etiket> <x> <y>`). Zemin taşıyorsa `sahne.json` > `ates_klip.parlak_esik: [alt, üst]` aç (26'da [0.5, 0.8]); maske yalnızca parlak alevi geçirir. Sığ ocakta eşik alevi de silebilir; 28'de [0.38, 0.62] gerekti.
- **Sığ ocakta ödünç klip yama bırakabilir (28 çay evi RET'i).** `parlak_esik` 28'in sığ irori'sinde tuğlayı sildi, ama Shorts yakın planında düz kenarlı, leylak renkli, yarı saydam bir yama bıraktı. Yama klibin kendisinden geliyordu. **Kural:** Kor ağırlıklı, alçak ocaklarda (irori, mangal) ödünç klip kullanma; sahnenin kendi közlerini klipsiz ateş yoluyla canlandır. Ödünç klip yalnızca görselde gerçek bir alev bölgesi olan şömine ve sobalarda kullanılır. Kontrolü Shorts dönüş kadrajı ölçeğinde de yap.
- **Küçük resim yazısı ateşi örtmemeli (26, 28).** Alt yazı "Fire" ya da "Embers" diyorsa ateş küçük resimde görünür kalmalı. Ateş kutusu yazı bloğunun altına düşüyorsa `sahne.json` > `kapak_yazi` (`sol_ust` / `sag_ust`) ile yazıyı taşı.
- **Küçük resim tıklama oranı verisi (19 Kasım, Studio).** Kış kulübesi %7,0 ve Noel kulübesi %6,5: aydınlık karlı pencere, ay, küçük yazı. Kış kütüphanesi %4,6: koyu kutulu yazı. Yağmurlu kulübe %3,0: yazı pencerenin önünde, sahne koyu; en uzun izlenen video olduğu hâlde gösterimleri 2. günden sonra durdu. **Kural:** Küçük resimde pencere manzarası açık ve aydınlık kalmalı; yazı manzaranın önüne gelmemeli, köşeye ya da alta yerleşmeli. Teslim raporunda her video için bu kurala en uygun seçenek (genelde B) önerilir.
- **Kontrol kırpımında koordinat ölçeği (kalite kontrol, 19 Kasım, sahne 28):** `sahne.json`'daki kutular kaynak görsel pikselindedir (çoğu zaman 1672 px). 3 saatlik video 1280 px geniştir. Videodan bölge kırparken koordinatları önce çıktı çözünürlüğüne çevir (1280/1672 ≈ 0,766), yoksa yanlış yere bakılır.

## Eğik pencere kenarı ve Shorts yakınlaştırması (29, Kasım 2026)

Kuzey ışığı klibinin çokgeninin üst kenarını yatay çizgi olarak (y=34) vermiştik, ama görseldeki camın üst kenarı eğikti (solda y≈105, sağda y≈35). Yeşil ışık pencerenin üstündeki tahta kirişe taştı. Tam karede zor seçiliyordu, Shorts'ta yakınlaştırınca açıkça göründü. Ders: `ek_klipler` çokgenlerini çizmeden önce görselin o bölgesini ızgarayla büyütüp camın ve dağ sırtının gerçek çizgisini oku. Çokgeni görselin üstüne çizip kontrol et. Shorts karelerinde kenarları ayrıca yakından incele.

## Uzun seste parça geçişleri (29, Kasım 2026)

8 saatlik ses 3 parça hâlinde üretilip çapraz geçişle birleşiyor. Kalite kontrol, geçiş noktalarında (9600 ve 19200 sn) 10 sn'lik RMS'de 6–8 dB'lik bir çukur ölçtü. Kopma değildi ve doğal dalgalanmanın içinde kalıyordu. Doğrusal (`tri`) geçiş, birbirinden bağımsız iki gürültüde ortada gücü düşürür. Bu yüzden `qsin`'e (eşit güç) geçildi. 8 saatlik paketlerde geçiş noktalarında RMS'i ölç; 5 dB'den büyük çukur varsa geçişi incele.

## Biçim değişince her yeri tara (8 saate çevirme, Kasım 2026)

18 video 3 saatten 8 saate çevrildiğinde takvimde POV Shorts günlerinde 17 not hâlâ "… 3 saatlik videosunu seç" diyordu; kanal yöneticisi yakaladı. Ders: bir sahnenin süresi ya da biçimi değişince aynı turda `kanal/takvim.json` notlarını, küçük resim etiketini (`sure_etiket`), `baslik_4k.json`'u, çevirileri ve `PC_YUKLEME.md`'yi tara. Ses kontrolünde ekleme noktasının yanında aynı uzunlukta ekleme dışı bir pencereyi de ölç; böylece ekleme çukuru ile kaynak sesin doğal sessizliği ayrılır (21'deki 5–10 dB'lik inişler ateş kaynağının kendisindendi).

## Bir Shorts yazısı düzelince hepsini tara (30 İstanbul kafe, Aralık 2026)

Shorts 1'deki "Fireplace" yazısı "Wood Stove" diye düzeltildi. Shorts 2'nin "the stove is warm" yazısına ise kimse bakmadı, oysa o yakın kadrajda soba hiç görünmüyordu. İki denetçi de RET verdi. Bu, 21 Paris'teki hatanın ikinci kez yaşanması. Ders: `sahne.json` > `shorts*` > `alt` yazılarını yan yana koy. Her öğeyi o Shorts'un 1. ve 24. sn karesinde işaretle. Yakın kadrajda (`yakin` ≥1,4) kenardaki öğeler kaybolur. Yazı değişince `shorts*_yukleme.txt` açıklamasını aynı turda eşitle. Kontrol listesine (SKILL.md, adım 4) eklendi.

## Kısa Shorts (12–15 sn) nasıl yapılır (10 Aralık)
- `sahne.json` > `shortsN` içine `"sure": 12` yaz; `tur` yerine geçer, bütün hareketler 12 sn'de kusursuz başa döner.
- Kontrol: `kontrol.py <video> --sure 12 --en-az 12`. İlk kare yağmurlu/karlı pencere olmalı; yazı ilk saniyede okunmalı.

## Görseldeki sabit olaylar canlandırılmalı ya da silinmeli (11 Aralık, 14 yılbaşı çatı katı)
Kanal sahibi, görsele çizili havai fişeklerin videoda kıpırdamadan durduğunu yakaladı. Video ve Shorts zaten planlanmıştı, yeniden üretildi. Eskiler silinmedi, "Özel" yapıldı.
- **Kural:** Taslakta görseldeki "olay" öğelerini (havai fişek, şimşek, kayan yıldız, uçan kuş, duman) ara. Her biri ya canlandırılır ya da `inpaint` ile silinir. Hareketsiz bir olay yapay görünür.
- **Havai fişek:** `sahne.json` > `havai_fisek` (`tip: "renkli"`) çizili fişeği siler ve döngüye uyan gerçek patlamalar çizer. Ayarları `14-new-year-loft/sahne.json` dosyasında.
- **Kanal sahibinin isteği:** büyük, renkli ve doğal fişek. Kalın çizgi ve neon renk "yapay" bulundu. İnce iz, parlayan uç, hafif duman ve renkli gök parlaması beğenildi.
- **Karıncalanma:** Kıvılcımın parlaklığı her karede rastgele değişirse ya da ince çizgiler pikselden piksele atlarsa görüntü titrer. Parıltı yavaş bir sinüsle yapılır, çizim 2 kat büyük yapılıp küçültülür.
- **Ölçüm:** titreşim kar kapalıyken ölçülür. Eski ayarlarla 0,77, yenilerle 0,29.

## Müzikli sahne (35 piyano denemesi, 14 Aralık)
- `sahne.json` > `ses` > `muzik` (dosya listesi), `muzik_oran` (soba/zemin sesine göre düzey, 0.8), `muzik_ara` (parçalar arası sessiz boşluk, sn), `muzik_bas`. Shorts da `ses_kur` kullandığı için Shorts'ta da müzik çalar; yazara bunu baştan söyle.
- Ses kaynağı satırı yazmadan önce `ses` içindeki her dosyayı tek tek işaretle; satır sayısı dosya sayısıyla tutsun (ikinci piyano parçası unutulmuştu, metin editörü RET verdi). Sonradan parça eklenirse daha önce üretilmiş Shorts'ta o parça yoktur: Shorts satırını dosya zamanına göre yaz.
- `muzik_ara` üst sınırı parçaların sessiz giriş/kuyruğu yüzünden ~40 sn uzun ölçülür (150 → ~190 sn).
- Tek seferlik deneyin başarı ölçütünü (ilk 48 saat ort. izlenme süresi, hangi videoyla karşılaştırılacağı) takvim notuna önceden yaz.
- Otomatik taslak `shorts2` için "POV: <ad> on a snowy night" gibi bozuk başlık ve `shorts` ile aynı yolu ters yönde üretiyor: her taslaktan sonra iki Shorts'u elle ayarla.

## Üç kardeş sahne aynı anda (33/34/36 Cozy Winter Cabin, 16 Aralık)
- **Ekran yazısı render'dan önce dolu olmalı:** 34'ün Shorts'ları `sahne.json` > `shorts*` > `baslik/alt` hâlâ "[METİN]" iken üretildi ve yeniden üretilmesi gerekti. Bu, otomatik taslak yazılarıyla yaşanan sorunun ikinci kez yaşanması. Artık `yeni_sahne.py uret`, yazıda "[" ya da "METİN" varsa Shorts'u üretmeden durur.
- **Kardeş sahneleri yan yana oku:** Aynı gün yazılan sahnelerin öykülerini, Shorts açıklamalarını ve madde işaretlerini yan yana koy. Yalnızca eski sahnelerle karşılaştırmak yetmiyor. 36'nın Shorts 2 açıklaması 34'ünkiyle, 33'ün piyano cümlesi ise 35'inkiyle neredeyse aynıydı; metin editörü RET verdi. "for deep sleep…", "plays now and then" ve "waits beside the window" gibi şablon cümleler de kopyalanıyor.
- **Uzunluğu dosyaya yazdıktan sonra ölç:** Başlık ve çeviri uzunluklarını dosyaya yazdıktan sonra tek bir `len()` döngüsüyle doğrula. 33'ün başlığı 97 karakter olarak dosyaya girmişti.
- **Kar sesi yok, dürüst yaz:** "hours of snowfall … sounds" ifadesi kar sesi varmış izlenimi veriyor. Bunun yerine "falling snow and the sound of a crackling fireplace" yaz.
- **Tipi görüntüyü büyütür:** `kar_yogunluk` 2.2 ile 3 saatlik 720p yedek 64 kbps seste bile 400 MiB'ı aştı. Yedek videonun ses adımlarına 48 kbps eklendi. Asıl yükleme 4K paket ve 128 kbps; yedekte 8 kHz üstü kayboluyor, kabul edildi.
- **8 saatlik paketin ses süresi:** ADTS (`ses_N.aac`) dosyalarında ffprobe süreyi yanlış tahmin ediyor (27825 sn gösterdi, gerçek 28800 sn). Süreyi `ffmpeg -i ses_N.aac -f null -` ile çözerek ölç.
- **Alt yazı ile parlak öğe:** 36'nın Shorts 1'inde ay, alt yazının arkasına denk geldi. Yazı okunuyordu ama taslakta açılış karesindeki ay ya da fener gibi parlak öğelerin yazı bandına düşüp düşmediğine bak.
- **Takvimde benzer sahneler:** Yeni sahneyi takvime koyarken aynı hafta benzer bir sahne var mı bak. 36 donmuş göl kulübesi (14 Ocak) ile 20 göl kulübesi (16 Ocak) iki gün arayla düşmüştü; bunu yönetici yakaladı.

## Dış mekân TV Art sahneleri (37–39, 24 Aralık)
- Pencere yoksa taslak `cam` kutusunu bütün kare yapar; doğru. Otomatik `isiklar` pencerelere oturuyor: sokak lambalarına elle taşı.
- Ampul zincirli sahnelerde pırıltıyı `yol`/`cokgen` ile sınırla (bkz. sahne-ayarlari). İki kare farkını görüntüleyip yalnızca ışıkların değiştiğini doğrula.
- (39, kalite kontrol RET) Pırıltının 14 px hücreleri büyük parlak alanlarda (yıldız, ışıklı kar) kare yamalar yaptı; fark görüntüsü bunu göstermedi. Çözüm: `pirilti` > `bilesen: true` (her ampul tek parça yanıp söner), `nokta_max` ile büyük lekeleri dışarıda bırak, kar için `sicak` ≥0.2. Kontrol: yıldız ve en parlak alanları 4 farklı saniyede 2× büyütüp bak.
- Dış mekân TV Art'ta resmedilmiş baca dumanı ve patenciler sabit kalabilir (patron kararı, 39): resim tablo gibi izleniyor, metin onları hareketli anlatmıyor.
- Çevirilerde Portekizce = Brezilya Portekizcesi (Inscreva-se, tela, vitrine).

## Content ID: Pixabay piyano parçaları (25 Aralık 2026)
- 39 Noel TV Art yayına girer girmez 3 parçaya telif hak talebi geldi: "Moonrise" (Clavier), "Gentle Lullaby Dream" (Birthday PAPA) ve "evening glow" (Clavier, Bogdan). YouTube "videonuz etkilenmedi" diyor, ama para kazanma açılınca bu videoların geliri hak sahibine gider.
- **Kural:** `piyano_moonrise`, `piyano_lullaby_dream` ve `piyano_evening_glow` yeni videolarda KULLANILMAZ. Bunları kullanan sahneler: 33, 35 ve 39.
- **Yeni parça seçerken:** Pixabay'da sanatçının sayfasında "Content ID" uyarısı ya da dağıtıcı (DistroKid, CD Baby gibi) izi varsa o parçayı alma. Shorts'ta deneyip 24 saat hak talebi gelmezse uzun videoya koy.
- İtiraz etme. Reddedilirse, itirazın da reddi sonrasında kanal uyarı (strike) alabilir.

## Yağmur sesi yedeği (1 Ocak 2027)
- Wikimedia yağmur kaydı (valvalion) 429 yüzünden haftalardır indirilemiyor. 15 kitapçının 8 saatlik 4K paketi ve Shorts'ları `sesler/yagmur_duzenli.mp3` (Pixabay, donrain) zeminiyle üretildi; açıklamalardan valvalion satırı çıkarıldı.
- **Kural:** Bir ses kaynağı iki günden uzun inmiyorsa beklemeden Pixabay kütüphanesindeki eşdeğeriyle üret ve kaynak satırlarını o gün düzelt. Takvimdeki uzun videonun paketi bir gün önceden hazır mı, günlük kontrolde yarını da denetle.
