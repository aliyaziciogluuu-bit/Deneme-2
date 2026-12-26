---
name: dream-window-yeni-sahne
description: Dream Window (uyku/ortam YouTube kanalı) için yeni bir sahneyi baştan sona üretir. Bir ChatGPT görselinden canlandırılmış 8 saatlik 4K video, iki Shorts, B/C/D küçük resimler, öykülü yükleme metinleri, 4K paket, 5 dilde çeviriler üretir. Hepsini tekrar testinden ve ofis onay zincirinden (kalite kontrol, metin editörü, kanal yöneticisi) geçirip takvim önerisiyle teslim eder. Kullanıcı yeni bir sahne görseli gönderdiğinde mutlaka bu skill'i kullan. Görsel çoğu zaman yalnızca bir numarayla gelir ("21", "22.png"). "Yeni sahne", "bu görseli canlandır", "bundan video yap", "yeni görseller gönderiyorum" gibi ifadelerde de kullan. Görsel ChatGPT istemi yazmak, toplu görsel üretmek (toplu.py) ya da var olan bir sahneyi yeniden üretmek için de kullan.
---

# Dream Window – yeni sahne üretimi

Dream Window, yüzsüz ve anonim bir uyku/ortam kanalı. Kullanıcının hedefi para kazanmak; kanalın para kazanabilmesi için her videonun özgün, kusursuz ve tekrarsız olması gerekiyor. Kod `dream-window/` klasöründe, Türkçe adlandırılmış Python betikleri olarak duruyor.

**Kullanıcıyla iletişim:** Kullanıcı Türkçe konuşuyor ve teknik değil. Her zaman Türkçe, kısa ve net yaz. Kod, dosya yolu ve terim yığma; ne yaptığını ve ondan ne beklediğini söyle. Kullanıcının adını ve hesap bilgilerini hiçbir dış servise gönderme.

## Neden bu kadar dikkat?

Bir keresinde kuzey ışıkları her 8,5 saniyede bir tekrar ediyordu ve bunu kullanıcı yakaladı. Kullanıcı "Lütfen böyle bir hata daha yapma, sana güveniyorum" dedi. O günden beri şu söz verildi: **her video gönderilmeden önce tekrar testinden geçer.** Bu skill'deki kontroller ve ofis onayı bu sözü tutmak için var. Hiçbirini kısaltma.

## Dersler defteri

Ofisin hafızası `references/dersler.md` dosyasında. İşe başlamadan önce oku; çalışanlara ve denetçilere de okutulur.

Her onay turundan sonra patron deftere yeni dersleri ekler:
- RET nedenleri
- patronun kendi yakaladığı hatalar
- kullanıcının fark ettiği sorunlar
- çalışanların raporlarındaki işe yarar öneriler

Aynı hata iki kez yaşanırsa yalnızca deftere yazmakla kalma. Kontrol listesini ya da betiği düzelt, o hata bir daha olamasın.

## Süre: 8 saat, yalnızca 4K (kanal sahibinin kararı, 25 Kasım)

Uzun videolar artık 8 saatlik (onaylanan öneri Y9; 4.000 saat izlenme hedefinin en hızlı yolu). `yeni_sahne.py uret` varsayılan olarak `--dakika 480` kullanır: 1080p sürüm üretmez, yalnızca 4K paket (`paket_<ad>_4K`, bilgisayarda birleştirilir), `yukleme_8saat.txt` ve "8 HOURS" etiketli B/C/D küçük resimleri üretir. Yükleme bilgisayardaki Claude ile haftalık paketle yapılır (`haftalik.py`, `plan.json` > `yalnizca_4K`). Örnek: `29-fjord-christmas-cabin`.

- Başlık (onaylanan öneri Y10): **insanların aradığı bir ifadeyle başlar**, sahne adı sonra gelir. Kalıp: `<Aranan ifade> 4K <emoji> <Ad> 8 Hours <öğeler>`, ör. "Rain Sounds for Sleeping 4K 🌧️ Rainy Bookshop 8 Hours with Crackling Fireplace". Aranan ifade sahnede gerçekten olan sese uymalı. Aynı açılış ifadesi kanalda art arda kullanılmasın.
- Açıklamada maddelerden sonra "Sleep timer" başlıklı 8 saatlik bölüm listesi (0:00:00 … 7:00:00, sahneye özgü adlar).
- `kanal/baslik_4k.json`'daki girdi TITLE ile aynıdır. Çevirilerde TITLE ve TITLE_4K aynıdır.
- Aşağıdaki "3 saatlik" adımlar eski videolar ya da `--dakika 180` ile istenen kısa sürüm içindir.
- **Süre dönüşümü (kanal sahibinin kararı, 15 Aralık):** Rakibin milyonluk hitlerinin ikisi 1,5 ve 3 saatlik, bizim 8 saatlik deniz feneri zayıf başladı. Bu yüzden yeni sahneler sırayla **3 saat** (`--dakika 180`) ve **8 saat** üretilir; ilk 3 saatlik sahne 33'tür. Aynı görselin iki süresi yüklenmez (özgünlük kuralı). Karar ~15 Ocak'ta 48 saatlik ortalama izlenme süresi ve abone dönüşümüne göre gözden geçirilir.

## Görsel tarzı (kanal sahibinin kararı, 22 Kasım)

Kanal sahibi, 400 bin+ izlenen rakip kanalı ("Cozy Dream Window") inceledikten sonra "bundan sonraki videoları böyle yapalım" dedi. Yeni sahnelerin ChatGPT istemlerine şu ışık tarzı eklenir:

- **Karanlık, düşük anahtarlı ışık:** tavan ya da ana lamba yok. Oda yalnızca mumlar, küçük peri ışıkları, (varsa) ağaç ışıkları ve ateşle aydınlanır.
- **Tek sıcak renk:** derin kırmızı-amber parıltı, derin gölgeler.
- **Soğuk dışarı:** pencerenin dışı lacivert-mavi gece (kar, yağmur, ay). İçerinin sıcaklığıyla karşıtlık kurar.
- **Az eşya:** sade, sakin kompozisyon; göz dinlensin. Kalabalık masa ve süs yığını yok.
- **Neden:** Uyku izleyicisi videoyu bütün gece açık bırakır; karanlık ekran odayı aydınlatmaz. Atmosfer de daha "güvende ve sıcak" hissettirir.

İsteme eklenecek İngilizce satır:
> Very dark, low-key cinematic lighting: no ceiling lights, the room is lit only by candles, tiny fairy lights and the fire, creating a deep warm red-amber glow with soft deep shadows. Outside the window, a cool deep-blue night for contrast. Calm, minimal, uncluttered composition.

### Rakip hitlerinin görüntü tarzı (kanal sahibinin kararı, 15 Aralık)

vidIQ ile baştan sona izlenen 3 hit (1,27 Mn, 963 B, 160 B) aynı görüntü dilini kullanıyor. Yeni görsel istemleri buna göre yazılır:

- **Geniş, sabit, alçak kamera:** oturma yüksekliğinden geniş açı; kamera hareketi ve sahne değişimi yok.
- **Büyük pencere ortada:** pencere karenin yaklaşık yarısını kaplar; dışarıda **yoğun kar** (ya da sağanak yağmur), karlı köy ışıkları, göl ya da dağ.
- **İçeride az ama sıcak öğe:** yanında şömine ya da soba; önünde kalın beyaz battaniyeli yatak ya da koltuk; alçak masada mumlar ve buharı tüten içecek; mevsimindeyse ışıklı küçük Noel ağacı.
- **Canlandırma:** kar fırtınası için `sahne.json` > `"kar_yogunluk": 1.8–2.5` ve `"kar_ruzgar": 1–2` (varsayılan 1 ve 0; döngü kusursuz kalır). Mum titremesi, ağaç pırıltısı ve göl dalgası varsa eklenir.
- **Video içinde yazı ve logo yok;** siyahtan açılış ve sonda yavaş kısılma (bizde zaten var).

İsteme eklenecek ikinci İngilizce satır:
> Wide static shot from a low seated eye level. A large window fills the center of the frame, showing heavy snowfall over a snowy village with warm lit windows (or a frozen lake and mountains). Inside: a fireplace beside the window, a bed or sofa with thick white blankets, a low table with candles and a steaming mug.

Küçük resimde rakip kanallar yazı kullanmıyor. Her uzun video için `kapak.py` artık yazısız **D** seçeneğini de üretir; YouTube'un "Test et ve karşılaştır" testinde B, C ve D birlikte denenir.

## Ön kontrol (her seferinde)

1. `df -h /`: en az 5 GB boş yer olmalı (bir sahne yaklaşık 1,5 GB kullanır; 10 saatlik videolar için 10 GB). Disk dolunca son birleştirme yarıda kesilir ve bozuk dosya kalır. Yer yoksa önce büyük, gereksiz dosyaları sil (eski `_gecici*` klasörleri, kullanılmayan önbellekler).
2. `pgrep -af "uret.py|shorts.py"`: başka ağır iş çalışıyorsa bekle. Bellek sınırı yaklaşık 8 GB. İki ağır iş birlikte çalışınca biri öldürülür.
3. Sıradaki numarayı bul (`ls -d dream-window/[0-9][0-9]-*`). Klasör adı: `NN-ingilizce-kisa-ad` (örn. `21-snowy-observatory`).

## 1) Taslak

Görselden şunlara karar ver:
- **yağış:** `kar` ya da `yagmur`
- **ateş:** şömine/soba var mı (`--ates var|yok|oto`)
- **Noel:** süs, ağaç ya da yılbaşı ışıkları varsa `--noel`

Ateş klibi para gerektirmez: var olan bir sahnenin klibi yeni ocağa oturtulur (`--ates-klip`).

| Ocak türü | Klibi kullanılabilecek sahneler |
|---|---|
| Açık taş şömine | 03, 05, 07 |
| Camlı döküm soba | 06, 08, 09 |

```bash
cd dream-window
python3 yeni_sahne.py taslak 21-ad gorsel.png --yagis kar --ad "English Name" [--noel] [--ates var] [--ates-klip 05-snowy-library]
```

Sonra `algilama.jpg` ve `onizleme.jpg` dosyalarını Read ile **mutlaka gözünle incele**. Otomatik algılamanın sık yaptığı hatalar:

- **Ateş kutusu yanlış yerde:** lambaya, masaya, koltuğa ya da fenere oturmuş.
- **Pencere kaçırılmış:** çok koyu pencere hiç bulunmamış.
- **Pencere kutusu taşmış:** mobilyayı ya da duvarı içine almış.
- **Pırıltı yanlış yerde:** masadaki nesnelere düşmüş.

Düzeltmeleri `sahne.json`'da elle yap, sonra `taslak <klasor> --yeniden` ile önizlemeyi yenile ve tekrar bak. Hangi anahtarın neyi düzelttiği `references/sahne-ayarlari.md` dosyasında. Kutu ya da maske düzeltmeden önce bu dosyayı oku.

Sahneye göre ekleyebileceğin canlandırmalar:
- **Buhar:** fincan ya da çaydanlık üstüne.
- **Su:** göl ya da gölet.
- **Sallantı ve tren sesi:** tren sahnelerinde.
- **Pırıltı:** yalnızca yılbaşı ışıkları ve havai fişeklerde.

## 2) Metinler (üretim sürerken de yazılabilir)

`yeni_sahne.py uret` metin şablonlarını oluşturur; öyküler `[ÖYKÜ]` ve `[KISA ÖYKÜ]` olarak boş kalır. Onları sen yazarsın.

**Uzun video başlığı:**
- Kalıp: `3 Hours <Ad> <2 emoji> <öğeler> for <kullanım>`.
- **En fazla 95 karakter** (Python `len`). YouTube'un sınırı 100 ve uzun başlık yüklemede hata verir.

**Öykü (açıklamadaki ilk paragraf):**
- 3–4 cümlelik kısa bir sahne öyküsü.
- Hayalî ama somut bir yer adı olsun (Silverfrost Wood, Hartwell Garden gibi).
- Duyulara hitap etsin, sakin ve sıcak olsun.
- Her sahnenin öyküsü farklı olmalı. YouTube'un "seri üretilmiş, özgün olmayan içerik" kuralına karşı kanalın en önemli savunması bu öyküler.

**Açıklamada kalması gereken satırlar:**
- "The scene is an AI-generated illustration animated for this video." satırı açıklamada kalır.
- **Ses kaynakları satırları**, `sahne.json` > `ses` içinde gerçekten kullanılan dosyalarla eşleşmeli:

| Ses dosyası | Kaynak satırı |
|---|---|
| `ses_kaynak/ates.ogg` | "Campfire sound ambience" by Glaneur de sons, CC BY 3.0 (Wikimedia). Atıf zorunlu. |
| yağmur `ses_kaynak/yagmur*` | "Falling Rain SFX 1" by valvalion, CC BY 3.0 (Wikimedia). Atıf zorunlu. |
| `../sesler/*.mp3` | Pixabay. Atıf gerekmez ama "additional ... sounds from Pixabay" yazılabilir. |

Bağlantılar için var olan bir sahnenin `yukleme_3saat.txt` dosyasından kopyala.

**Shorts metinleri (`shorts_yukleme.txt`, `shorts2_yukleme.txt`):**
- İlki sahnenin adıyla.
- İkincisi "POV: ..." kancasıyla.
- Kancalar kanaldaki diğer Shorts'larla aynı olmamalı. Kontrol için: `grep -h -A1 TITLE dream-window/*/shorts*_yukleme.txt`.

**Kanal dosyaları:**
- `kanal/kapak_metinleri.json`: `"21-ad": ["BÜYÜK BAŞLIK", "Alt yazı & Öğe"]`. Sonra `python3 kapak.py 21-ad` B ve C küçük resimlerini üretir.
- `kanal/baslik_4k.json`: 4K başlık. Kalıp `<Ad> 4K <emoji> 3 Hours <öğeler> for <kullanım>`, en fazla 95 karakter.
- `kanal/ceviriler/21-ad.txt`: 5 dil (Deutsch, Español, Português, Français, 日本語). Her dil `=== Dil ===`, `TITLE`, `TITLE_4K`, `DESCRIPTION` bölümlerinden oluşur.
  - Ses kaynakları, bağlantılar, hashtag satırı ve "Dream Window" adı İngilizce kalır.
  - Biçim için var olan bir dosyaya bak.

## 3) Üretim

Üretim saatler sürer ve çalışma ortamı her an yeniden başlayabilir. Bu yüzden:

```bash
cd dream-window
nohup setsid python3 yeni_sahne.py uret 21-ad > _log_21.txt 2>&1 < /dev/null &
```

- Bitmesini bir arka plan bekleme döngüsüyle izle: "RAPOR" ya da "Hata" satırı, işin durması ya da 1,5 GB'ın altına düşen boş yer.
- Tek bekleme en fazla 2 saat sürebilir, süre dolunca yeniden kur.
- Ortam yeniden başlarsa iş ölür. Aynı komutu tekrar çalıştır; biten parçalar (`_gecici_*` içindeki acilis/dongu/kapanis ve hazır mp4'ler) yeniden kullanılır.
- Birden fazla sahne varsa hepsini **tek bir sıralı betikte** art arda çalıştır, asla paralel çalıştırma.

## 4) Yapımcının kendi kontrolü

Ofise göndermeden önce şunları kendin doğrula:

- Rapor satırları: 3 saatlik video, `shorts`, `shorts2` ve 4K paket "TAMAM" olmalı.
  - Uzun videoda döngü 96 saniye civarında ("her 96.0 sn'de bir başa dönüyor (sınır 60 sn)").
  - Shorts'ta "24 sn içinde birebir tekrar yok".
- `ffprobe` ile süreler:
  - Uzun video en az 10800 sn.
  - Shorts 48 sn.
- Dosya boyutları: Video 400 MiB'ı aşarsa sohbetle gönderilemez. Bu durumda sesi `uret.py <sahne> --sesdegistir --cikti video_3saat.mp4 --ses-kbps 72` ile küçült.
- Görsel kontrol:
  - Shorts'lardan 1. ve 24. saniyede kare çıkarıp bak.
  - Yazı okunuyor mu, ateş doğru yerde mi, kadraj güzel bir yerden açılıyor mu?
  - Her Shorts'un `alt` yazısındaki her öğe (soba, tramvay, kule…) o Shorts'un 1. ya da 24. saniye karesinde görünüyor mu? Bir Shorts'un yazısı düzelince öbürünü de aynı turda kontrol et (21 ve 30'da iki kez kaçtı).
  - Shorts'ta ilk saniye izleyiciyi tutar; en etkileyici kareyle (genelde karlı/yağmurlu pencere) başlamalı.

## 5) Ofis – kim ne yapar, onay zinciri

Kullanıcı, işin "farklı ajanlar ve yöneticiler birbirinin onayını alarak" teslim edilmesini istedi. **Patron sensin** (ana oturum). Kullanıcıyla yalnızca patron konuşur. Ekibin tanımları `.claude/agents/` klasöründe:

```
                    PATRON (ana Claude oturumu)
        iş dağıtır · son onayı verir · kullanıcıya teslim eder
                               │
                    KANAL YÖNETİCİSİ (kanal-yoneticisi)
       denetçi raporlarını okur · strateji ve takvim · patrona öneri
                               │
       ┌───────────────┬───────┴───────┬───────────────┐
  SAHNE YAPIMCISI  METİN YAZARI   KALİTE KONTROL   METİN EDİTÖRÜ
  (sahne-yapimcisi)(metin-yazari) (kalite-kontrol) (metin-editoru)
  taslak, düzeltme öykü, başlık,  tekrar testi,    başlık, öykü,
  üretim           çeviri         süre, kare, ses  kaynak, çeviri
```

**Akış:**
1. Patron görseli yapımcıya verir (adım 1 ve 3). Aynı anda metin yazarına da görev verir (adım 2). Yazar, sahne adı ve `sahne.json` > `ses` belli olunca başlayabilir.
2. Üretimi patron izler (bekleme döngüsü). Bittiğinde adım 4'ü yapımcıya yaptırır ya da kendisi yapar.
3. Kalite kontrol ve metin editörü **aynı anda** incelemeye başlar.
4. İkisi bitince kanal yöneticisi iki raporu okur ve patrona öneri sunar.
5. Patron son kararı verir. Kararını vermeden kendisi de önizlemelere hızlıca bakar.

**Ajanlar nasıl çalıştırılır:**
- Bu ajan türleri listede görünüyorsa adlarıyla çalıştır.
- Görünmüyorsa (oturum, ajan dosyaları eklenmeden önce başladıysa) `general-purpose` ajana `.claude/agents/<ad>.md` dosyasındaki talimatı aynen ver.
- Her ajana şunları yaz:
  - sahne klasörü (`dream-window/21-ad`)
  - günlük dosyasının yolu
  - neyin teslim edileceği
  - varsa önceki turun RET maddeleri

**Kurallar:**
- Denetçiler son satıra `KARAR: ONAY` ya da `KARAR: RET`, yönetici `ÖNERİ: ONAY` ya da `ÖNERİ: RET` yazar. Denetçiler ve yönetici dosya değiştirmez.
- RET gelirse:
  - Patron düzeltmeyi ilgili çalışana verir: teknik sorun yapımcıya, metin sorunu yazara.
  - Sonra yalnızca RET veren denetçiye ve yöneticiye yeniden gönderir.
- En fazla 2 tur. Hâlâ RET varsa teslim etme. Kullanıcıya durumu açıkça anlat ve kararı ona bırak.
- Onay kayıtlarını `dream-window/kanal/onaylar/21-ad.md` dosyasına kısaca yaz: kim, hangi tur, karar, düzeltilenler.
- Tur bitince `references/dersler.md` dosyasını güncelle: yeni hatalar, yeni kurallar, işe yarar ders önerileri.
- **Öneri kutusu:** Ajanların "yeni fikir"lerini `dream-window/kanal/oneriler.md` dosyasındaki "Bekleyen" bölümüne ekle. Yönetici değerlendirsin.
  - "Sun" kararı alan en iyi 1–3 fikri teslim raporunda kullanıcıya sade bir dille sun: ne, neden, maliyeti.
  - Kullanıcının kararını dosyaya işle. Onaylanan fikri uygula ya da plana al. Reddedileni gerekçesiyle kaydet.
  - Kullanıcıyı fikir yağmuruna boğma. Az ama değerli sun.
  - Ofisin elemek istediği fikirleri de tek satırla ve gerekçesiyle göster. Kesin eleme kullanıcının onayıyla olur.
- **Maliyet:** Her ajan kullanım hakkından yer. Küçük işlerde (tek bir başlık düzeltmesi, bir Shorts'un yeniden üretimi) bütün ofisi çalıştırma. Yalnızca ilgili denetçiyi çalıştır, patron onayı yeterli.

## 6) Teslim

1. `gunluk.py` içindeki `AD` (klasör → dosya adı) ve `TR` (dosya adı → Türkçe ad) sözlüklerine sahneyi ekle.
2. Takvim önerisi:
   - Uzun videolar haftada 2 (genelde salı ve cumartesi) 20:00'de, boşluklara yerleşir.
   - Birinci Shorts uzun videodan 2–3 gün önce çıkar (uzun video günü İlgili video olarak bağlanır).
   - POV Shorts 1–2 gün sonra çıkar (yüklerken bağlanır). Shorts saati 19:30.
   - Noel ve yılbaşı sahnelerini Aralık sonuna denk getir.
   - **Takvime yazmadan önce kullanıcıdan onay al.** Onaylayınca `kanal/takvim.json`'a ekle.
   - Günlük hatırlatma görevinin bitiş tarihi yeni tarihlerden önceyse uzat.
3. Kullanıcıya Türkçe ve kısa bir rapor gönder:
   - Sahne, süre, boyut ve test sonuçlarını içeren bir tablo.
   - Ofis onay özeti ("Kalite kontrol ✅ · Metin editörü ✅ · Yönetici ✅").
   - Küçük resim ve Shorts önizleme sayfası.
   - Tarih önerisi.
4. Commit at ve oturum talimatındaki dala push'la. Commit mesajında model adı geçmesin.

## Kanal kuralları – rakip analizi (kanal sahibinin onayı, 7 Aralık 2026)

1. **Marka işareti:** Her küçük resmin sağ üst köşesinde lacivert-altın pencere logosu durur (`kapak.py` > `marka()`; C'de başlık sağ üstteyse sol üst). 4K etiketi logonun hemen solundadır (`kapak4k.py`). Sebep: adı bize çok benzeyen "Cozy Dream Window" kanalı (9 bin abone, günde 1 video, aynı Noel/kar teması); izleyici bizi bir bakışta ayırsın.
2. **"No Ads" başlığı (kanal sahibinin kararı, 7 Aralık):** 8 saatlik videoların başlığı "No Ads " + arama ifadesiyle başlar (ör. "No Ads Rain Sounds for Sleeping 4K 🌧️ …"), ≤95 karakter; çevirilerde yerel karşılığı (Ohne Werbung / Sin anuncios / Sem anúncios / Sans pub / 広告なし). Etiketlerde "no ads". **Vaat doğru kalmalı:** kanal para kazanmaya başladığında bu videolarda reklamlar kapalı tutulur ya da başlıktan "No Ads" kaldırılır; hangisi olacağını kanal sahibine sor (8 saatlik videoların geliri ara reklamlardan gelir).
3. **Müziksizlik ayırt edicidir:** Müzik yoksa başlık ya da açıklama bunu dürüstçe söyleyebilir ("Rain & Café Sounds Only", "no music").
4. **Kalıcı arama başlıkları:** Uyku sorununu hedefleyen, yıllarca aranacak ifadeler seç ("Rain on Window for Sleep", "Fireplace Sounds for Sleeping"); vidIQ ile ölç (Y10).
5. **Özgünlük:** Aynı görsel farklı süre ya da adla yeniden yüklenmez (ör. 06 kafe 8 saatlik yapılmaz; yeni bir kafe görseli gerekir). Her sahnenin kendi öyküsü olur.
6. **Mevsim takvimi:** Noel'e kadar Noel/kar; Ocak–Şubat kış ve yağmur; Mart–Nisan bahar (kiraz çiçeği); Eylül–Ekim sonbahar kafe ve kulübe. Fikirler `kanal/fikirler.json`'da `mevsim` alanıyla.
7. **Rakip takibi:** Ayda bir Cozy Dream Window ve büyük ambiyans kanallarına bak (`kanal/rakip_analizi.md`).
8. **Kazanan videoya köprü (kanal sahibinin kararı, 23 Aralık):** Uzun sürümü henüz yayında olmayan kış (kar) Shorts'unun İlgili videosu geçici olarak 1 saatlik Cozy Winter Cabin olur; uzun sürüm çıkınca ona çevrilir. Uzun videoların bitiş ekranında da bu video durur. Sebep: 14 günde 10 bin dakikayla kanalın motoru (`kanal/analiz/2026-12-23_8saat_1saat.md`).
9. **Ocak teması:** Ocak'ta yalnızca kar + kulübe + ateş. Fırtına, orman gibi farklı konular Şubat'a (yağmur dönemi). Sebep: deniz feneri ve karlı orman 8 saatlikleri zayıf kaldı, Noel kulübesi kalıbı güçlü.
10. **Süre kararı:** 3 saat / 8 saat karışık plan 28 Ocak seri değerlendirmesine kadar sürer; kalıcı karar o gün kanal sahibiyle verilir.
11. **Shorts yüklemesi vidIQ ile buluttan (22 Aralık):** Akış `kanal/VIDIQ_YUKLEME.md`'de. Her toplu gönderimden önce kanal sahibine liste gösterilir, onayla gönderilir.
8. **Rakip hitlerinin yöntemleri (kanal sahibinin onayı, 8 Aralık; vidIQ 7 Aralık).** Her yeni başlık, küçük resim ve sahne şu listeden geçer:
   - **Başlık:** Aranan ifade gerekirse "[hava] [mekân] Ambience" biçiminde olur (ör. "Rainy Café Ambience"), ardından ses öğeleri ve kullanım ("for Sleep", "for Study") gelir.
   - **Ses:** En çok izlenen birleşim yağmur ya da fırtına ile şömine çıtırtısı; mekân olarak kulübe, kafe ve pencere önü. Fikir seçerken bu birleşime öncelik ver.
   - **Sahneye özel gerçek sesler:** freesound.org'dan uzak tramvay, gök gürültüsü, kafe uğultusu gibi kayıtlar eklenebilir. Yalnızca CC0 ya da CC BY kullan; CC BY ise atıfı açıklamaya ve `KAYNAKLAR.md`'ye yaz.
   - **Küçük resim:** Yazısız ya da az yazılı; içeride sıcak ışık, dışarıda soğuk mavi; pencere manzarası açık ve aydınlık; marka logosu sabit.
   - **ChatGPT istemine iki satır:** "Behind the window there are bright points of light (street lamps, city lights or a reflected lamp), so the raindrops on the glass catch the light." ve "Keep the window and the main subject near the center of the frame, so a vertical 9:16 crop still shows them."
   - **Az ama emekli:** Hız için kaliteden ödün verme. Kısa klibi (6–10 sn) art arda tekrarlayan rakip yöntemini kullanma; 96 sn'lik karışık döngü ve tekrar testi bu yüzden var.
9. **"No Ads" kaldırma kararı (kanal sahibi, 8 Aralık):** Para kazanma açılınca "No Ads" başlıklardan, çevirilerden ve etiketlerden kaldırılır (2. maddedeki soru yanıtlandı).
10. **Fikir puanı (kanal sahibinin kararı, 10 Aralık):** Her yeni sahne fikri, görsel istenmeden önce 10 üzerinden puanlanır. Soru şu: "Ambiyans izlemeyen biri bile bu başlığı ve küçük resmi görünce 'uyurken bunu açarım' ya da 'orada olmak isterim' der mi?" Evrensel ihtiyaçlar uyku, odaklanma, sakinleşme ve kış ya da yağmur hissidir; niş mekân ancak bunlardan birine bağlanırsa puan alır. **9'un altında kalan fikir üretilmez.** Puan ve gerekçe `kanal/fikirler.json`'da `puan` alanına yazılır.

11. **Rakip videoları izlendikten sonraki kararlar (kanal sahibi, 15 Aralık: "hepsini uygula").** Ayrıntı: `kanal/analiz/2026-12-15_rakip_izleme.md`.
   - **Müzik:** Yeni sahnelerin **yarısında** (dönüşümlü, 33'ten başlayarak) şömine/yağmurun altında hafif piyano ya da ninni müziği olur (`sahne.json` > `ses` > `muzik`, bkz. dersler "Müzikli sahne (35)"). Başlık "Soft Piano" der; müziksiz sahnelerde 3. madde geçerli. Aynı parçalar her videoda dönmesin: `sesler/` altında en az 6 parça olana kadar kanal sahibinden Pixabay'dan yeni parça iste; her parçanın atıf satırı açıklamaya ve `KAYNAKLAR.md`'ye yazılır.
   - **Başlıkta duygu kancası:** "No Ads" ardından kısa, dürüst bir duygu cümlesi gelebilir: "Put This On Tonight", "You Deserve a Peaceful Night", "Finally Home", "Let the Snow Carry You to Sleep". Aranan ifade (ör. "Fireplace Sounds for Sleeping") yine başlığın ilk 70 karakterinde kalır; ≤95 karakter. **Yasak:** süre ya da yüzde vaadi ("in 3 Minutes", "99%"), "Guaranteed", "Instantly", "Cure Insomnia". Aynı kanca art arda iki videoda kullanılmaz.
   - **Kazananı seri yapma:** Kanalın kazanan kalıbı "kulübe + karlı köy manzarası + şömine" (1 saatlik iki kulübe videosu izlenme süresinin %58'i). Ocak–Şubat'ta bu kalıpta yeni görsellerle **"Cozy Winter Cabin"** serisi yapılır: başlıklar bu ifadeyi taşır, her sahnenin kendi yeri ve öyküsü olur, hepsi aynı oynatma listesine girer, bitiş ekranı serinin önceki videosunu gösterir. Aynı görsel tekrar yüklenmez.
   - **Süre:** 3 ve 8 saat dönüşümlü (yukarıda "Süre dönüşümü").
   - **Görüntü:** "Rakip hitlerinin görüntü tarzı" bölümü.
   - **Kullanılmayacak:** Rakibin "[No AI]" etiketi. Görüntülerimiz yapay zekâyla üretiliyor ve açıklamada bunu söylüyoruz.

## Hatırlanması gerekenler

- Gerçekten 4K yüklenmeyen videoya "4K" yazma; izleyiciyi yanıltır.
- Bir siteyi korumasını aşarak (Cloudflare vb.) ses ya da görsel indirmeye çalışma. Pixabay sesleri kullanıcı kendisi indirir.
- Kullanıcıdan sohbete şifre ya da API anahtarı yapıştırmasını isteme.
- Toplu görsel üretimi (`toplu.py gorseller`) para harcar. Maliyeti göster ve `--onay` olmadan çalıştırma.
