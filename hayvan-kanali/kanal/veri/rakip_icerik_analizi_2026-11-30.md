# Rakip içerik analizi: hayvan bilgisi Shorts'ları (30 Kasım 2026)

Hazırlayan: araştırma ajanı. Kimin için: Avludaki Komşular kanal yöneticisi ve senaryo ekibi.

## 0. Yöntem ve veri notu (önce bunu okuyun)

- **vidIQ kredisi yoktu.** `vidiq_balance` sonucu: **toplam 1 kredi** (yenilenen 0/150, ek 1/20; yenilenme 25 Ara 2026). Ücretli vidIQ araçlarının her biri en az 5 kredi istiyor (`channel_videos`, `video_transcript`, `get_videos_by_ids` 5'er; `watch_shortform_content` 10). Bu yüzden **vidIQ'da 0 kredi harcandı.** Yalnız ücretsiz `vidiq_get_images` ile 30 Shorts kapağına (dikey ilk kare) bakıldı.
- **Bunun yerine** YouTube'un herkese açık sayfaları kullanıldı (yt-dlp ve RSS, 30 Kas 2026):
  - 13 kanalın **Shorts sekmesinin tamamı** (toplam 4.414 Shorts) ve görüntülemeleri. Bu sayılar YouTube'un yuvarladığı değerler ("7,9 Mn" gibi). Tablolarda `*` ile işaretli.
  - 35 videonun **tam görüntülemesi, süresi** ve 41 videonun **transkripti** (YouTube otomatik/elle altyazı).
  - Her kanalın son 15 yüklemesinin **RSS tarihleri ve saatleri** (yayın sıklığı ve saati için).
- **Eksik:** Ayrıntılı bilgi çekerken YouTube "bot olmadığınızı doğrulayın" engeli koydu. Bu yüzden ilk 10 videoların çoğunda **süre ve tarih yok** ("—"). Engeli aşmaya çalışmadım. vidIQ kredisi yenilenince (25 Ara) `vidiq_get_videos_by_ids` ile 130 videonun eksiği 3 çağrıda (15 kredi) tamamlanabilir.
- Türkçe kanallarda konu ve başlık istatistiği **2.029 Türkçe Shorts'un tamamı** üzerinden yapıldı. Kanal etkisini ayırmak için "göreli" ölçü kullanıldı: videonun görüntülemesi ÷ kendi kanalının ortanca görüntülemesi (1,0 = kanalın sıradan videosu).
- Transkript alıntıları en fazla 2 cümle, otomatik altyazıdan alındı (küçük yazım hataları YouTube'dan gelir).

## 1. En önemli 10 bulgu

1. **Konu, kanalın şu anki ağırlığının tersini gösteriyor.** Türkçe Shorts'larda göreli performans: çiftlik hayvanı (tavuk, inek, koyun, keçi) **2,23**, kedi **1,17**, köpek **1,15**; buna karşılık yılan **0,92**, böcek **0,91**, kuş **0,78**. Kanalın son 3 haftası çoğunlukla kertenkele ve yılan. Aynı sonuç 60 Saniyede'de de görülüyor: son 1 ayda hep yılan yayınlamış ve bu yüklemelerin çoğu 10 binin altında kalmış.
2. **Tekrarlanan seri biçimi en güçlü kaldıraç.** Teoxus 24 Shorts'la 10 tane 1 milyon üstü video çıkardı. Hepsi tek kalıp: "X'teki Hayvanlardan Kurtulma Şansın?" (Haz 2026'da açıldı; 1 numara 5,3 Mn). Kırmızı Pencere'nin "…Size Söylemeyeceği Sırlar" serisi (gelincik 12 Mn ve 8,4 Mn, çita 7,5 Mn, at 6,7 Mn, kirpi 3,8 Mn) kanal ortancasının **5,46 katı**.
3. **Doğrudan hitap kazandırıyor, düz "Neden/Nasıl" kaybettiriyor.** "Sen/siz/sana/kedin/bahçen" içeren başlıklar **1,75**, "Ne olur/olurdu" **2,76**. Düz bilim sorusu biçimindeki başlıklar ise kanal ortalamasının altında: "Nasıl" **0,84**, "Neden" **0,91**, genel olarak "?" **0,90**. 60 Saniyede'nin neredeyse bütün başlıkları "Nasıl/Neden" kalıbında.
4. **En iyi 20 Türkçe hayvan başlığının biçimi:** ortanca **5 kelime, yaklaşık 40 karakter**. Hiçbirinde sayı yok. %15'i soru, %30'u ünlem, %45'inde emoji (sonda 1–2 tane), %30'unda doğrudan hitap var. Büyük harf yalnız bir başlıkta ("ŞOK ETTİ"). Kısa, düz ve somut başlıklar öne çıkıyor.
5. **İlk cümle başlığın sesli hâli ve ilk saniyede başlıyor.** Ayrı bir kapak kartı kullanan büyük Türk kanalı yok. Ses 0. saniyede başlıyor, ilk altyazı da kapak yazısı işini görüyor. Kazanan açılışlar paradoks ("Bu çakal kuşa saldırmıyor…"), senaryo ve hitap ("Diyelim ki kamp yaparken çadırın dışından bir ses geldi.") ya da liste başlığını yüksek sesle okuma. "Bunu biliyor muydun?" diye açılan **hiçbir** en iyi video yok.
6. **Konuşma hızı yüksek.** Türkçe kazananlar saniyede **2,2–2,9 kelime** konuşuyor (Teoxus yaklaşık 2,8; Araştırmacının Günlüğü yaklaşık 2,9; YaVuZ ve Kırmızı Pencere yaklaşık 2,2). Global kanallar saniyede 3,2–3,6. 30 saniyelik bir Shorts için bu yaklaşık **70–85 kelime** demek.
7. **Kişilik ve hafif mizah büyük kanalların ortak noktası.** Teoxus "bu eleman sadece dişini temizler. Tabii seni yedikten sonra" gibi espriler yapıyor. YaVuZ listesini bir şakayla bitiriyor ("…hiç korkmayan köpek kesinlikle Chihuahua"). ANIMALANDIA argo ve alaycı dille 1,6 Mn aboneye çıkmış. Sakin, ansiklopedik anlatım 60 Saniyede'de olduğu gibi küçük kalıyor.
8. **Görüntü türü belirleyici değil, biçim tutarlılığı belirleyici.** Gerçek viral görüntü (YaVuZ, Kırmızı Pencere, Pati vs Pençe, Animal Dose, ANIMALANDIA), 3D animasyon (Türler Alemi), yapay zekâ görseli (Teoxus) ve 2D çizgi skeç (Natural Habitat Shorts, video başı ortalama 18,5 Mn) hepsi milyonlara ulaşıyor. Ortak noktalar: kelime kelime ve tek kelimesi renkli vurgulu altyazı, hayvan yüzüne yakın plan, ilk karede hayvan.
9. **Süre biçime göre ikiye ayrılıyor:** tek şaşırtıcı bilgi ya da hikâye **18–31 sn** (Türler Alemi, Araştırmacının Günlüğü, Kuyruklu Gerçek). Numaralı liste ya da sıralama **45–60 sn** (YaVuZ 60, Teoxus 46–51, FactPaw 45–48); burada her madde yeni bir mini kanca. Kanalın 20–40 sn aralığı tek bilgi için doğru. Liste biçimi ise ayrıca denenmeli.
10. **Yayın saati 18:00–20:00 (TSİ), sıklık günde 1 ya da 2 günde 1.** YaVuZ her gün 18:00, Türler Alemi 2 günde bir 19:00, Pati vs Pençe 2 günde bir 20:00, 60 Saniyede 19:00. Global kanallardan InquietaMentes ve FactPaw her gün yayınlıyor. Kanalın yürüyen 12:00–19:00 saat testi bu veriyle 19:00 yönünde.

Ek: **Halk inanışı ve ev hayvanı çerçevesi Türkçe'de az kullanılmış ama işe yarıyor.** Araştırmacının Günlüğü'nde "Sarıkız Hakkında Bildiğin Her Şey YALAN!" ve "Baykuşların İlginç Özellikleri" 4,0 Mn izlendi. "Neden bütün kuşlar baykuşlardan nefret ediyor?" 3,4 Mn, Kırmızı Pencere'nin "Kirpilerin Size Söylemeyeceği Sırlar" videosu 3,8 Mn. ANIMALANDIA'nın "A farsa da pérola de cobra" (yılan incisi efsanesi) videosu 19 Mn. Kanalın kendi en iyisinin de bir halk inanışı olması ("Baykuş Gerçekten Uğursuz mu?") bu tabloyla uyumlu.

## 2. Kanal özet tablosu (Shorts sekmesi, 30 Kas 2026)

| Kanal | Dil | Shorts sayısı | Ortanca görüntüleme | Ortalama | 1 Mn üstü | Son 30 Shorts ortancası | Tipik süre* | Yayın aralığı (RSS, son 15 yükleme) | Yayın saati (TSİ) |
|---|---|---|---|---|---|---|---|---|---|
| YaVuZ TyLeR | TR | 478 | 151 B | 590 B | 77 | 293 B | 60 sn | her gün | 18:00 |
| Kırmızı Pencere | TR | 406 | 88 B | 630 B | 62 | 119 B | 56–57 sn | ~2 günde 1 | 10:00–15:00 |
| Türler Alemi | TR | 300 | 48 B | 556 B | 40 | 111 B | 18–23 sn | 2 günde 1 | 19:00 |
| Kuyruklu Gerçek | TR | 275 | 39 B | 522 B | 45 | 20 B | 19 sn | ~4 günde 1 | 17:00–18:00 |
| Pati vs Pençe | TR | 357 | 48 B | 421 B | 32 | 175 B | 38 sn | 2 günde 1 | 20:00 |
| Teoxus | TR | 24 | 60 B | 1,37 Mn | 10 | 60 B | 46–51 sn | ~8 günde 1 | 19:00–23:00 |
| Araştırmacının Günlüğü | TR | 114 | 759 B | 1,66 Mn | 48 | 228 B | 24–31 sn | günde 1–2 | 14:00–20:00 |
| 60 Saniyede | TR | 75 | **5,1 B** | 23 B | 0 | 6,3 B | 28–49 sn | ~2 günde 1 | 19:00 |
| Natural Habitat Shorts | EN | 167 | 12 Mn | 20,8 Mn | 164 | 3,75 Mn | 20–59 sn | ~8 günde 1 | 19:00–20:00 |
| InquietaMentes | ES | 588 | 75 B | 1,14 Mn | 101 | 138 B | 74 sn | her gün | 21:00–02:00 |
| FactPaw | EN | 515 | 69 B | 1,13 Mn | 89 | 29 B | 45–48 sn | her gün | 15:00–16:00 |
| Animal Dose | EN | 290 | 241 B | 1,71 Mn | 91 | 2,05 Mn | 39–51 sn | ~6 günde 1 | 17:00 |
| ANIMALANDIA | PT | 525 | 514 B | 1,99 Mn | 209 | 859 B | 73–74 sn | ~3 günde 1 | 22:00–04:00 |

\*Süre: yalnız tam bilgisi çekilebilen ilk 10 videolardan. B = bin, Mn = milyon. Görüntülemeler YouTube'un yuvarladığı değerler.

**Okuma:** Dağılım çok çarpık. YaVuZ'un ortanca videosu 151 B izlenirken en iyi 10'u 4,5 Mn üstünde. Büyüme düzenli birkaç videodan değil, **bir kalıbın tuttuğu anda o kalıbı tekrar tekrar yayınlamaktan** geliyor. 60 Saniyede, biçim olarak bize en yakın kanal. Ortancası 5,1 B ve tek 1 Mn üstü videosu yok. En iyi videoları "avcı + zehir" konulu (sekreter kuşu 526 B, kirpi 307 B). Kirpi videosu bahçeye bağlanınca ("Bahçendeki o sevimli hayvan") kanalın en iyi ikinci videosu oldu.

## 3. Konu analizi

### 3a. Türkçe: hangi hayvan, hangi konu türü

Hayvana göre (2.029 Türkçe Shorts, kanal etkisinden arındırılmış göreli ortanca):

| Hayvan grubu | Video sayısı | Göreli ortanca | Ham ortanca | 1 Mn üstü oranı |
|---|---|---|---|---|
| Gelincik / samur / porsuk | 15 | **5,60** | 176 B | %20 |
| Çiftlik: tavuk, inek, koyun, keçi | 49 | **2,23** | ~300 B | %14–26 |
| Kaplan / aslan / çita | 43 | 1,30 | 109 B | %7 |
| Kedi | 245 | 1,17 | 111 B | %14 |
| Köpek | 259 | 1,15 | 136 B | %19 |
| Balık | 75 | 0,92 | 52 B | %16 |
| Yılan | 55 | 0,92 | 40 B | %7 |
| Böcek / arı / sinek | 47 | 0,91 | 66 B | %15 |
| Kuş (genel) | 82 | 0,78 | 49 B | %11 |
| Kertenkele | 8 | — (az) | 35 B | %13 |

Konu türüne göre (en iyi 10 listeleri ve transkriptlerden; elle sınıflandırma):

| Konu türü | Türkçe örnek (görüntüleme) | Güç |
|---|---|---|
| **Evcil hayvan sıralaması ve "hangisi?"** | Dünya'da sahibini en iyi koruyan köpek cinsleri (11,2 Mn); Sana kedi verdiler (7,6 Mn) | çok yüksek (YaVuZ'un bütün kanalı) |
| **"Size söylemeyeceği sırlar" (sevimli hayvanın gizli yüzü)** | Yavru Gelinciklerin Size Asla Söylemeyeceği Sırlar (12 Mn); Kirpilerin… (3,8 Mn) | çok yüksek |
| **Hayatta kalma şansı ve senaryo** | Kampta Çıkabilecek Hayvanlardan Kurtulma Şansın? (5,3 Mn); Samanlıktaki Hayvanlardan… (3,9 Mn) | çok yüksek |
| **Sevimli ya da komik evcil hayvan hikâyesi** | Kaplanları Büyüten Golden Retriever (12 Mn); Bu Kedi Her Gün Metal Topladı… (8,9 Mn) | yüksek (gerçek görüntü ister) |
| **"Ne olur?" ürperti ve vücut** | Örümcekleri Asla Neden Tuvalete Atmamanızın…(6,3 Mn); Örümcek kulağa girerse ne olur? (3,2 Mn) | yüksek |
| **Tehlike ve zehir** | Arılar soktuktan sonra neden ölür? (7,3 Mn); Petek Balını Sakın Yeme! (2,2 Mn) | orta–yüksek |
| **Yemek ve çiftlik (yiyecek olarak hayvan)** | Dünya'nın eti en güzel olan koyun türleri (5,5 Mn); Tavukla Büyük Balık Yakalama (5,8 Mn) | yüksek (beklenmedik) |
| **Efsane çürütme** | Sarıkız Hakkında Bildiğin Her Şey YALAN! (856 B); Deve Kuşu Kafasını Kuma Gömmez (35 B) | iyi bilinen bir inanışta güçlü, egzotik hayvanda zayıf |
| **Avcı ve zehir bilimi ("nasıl")** | Sekreter Kuşu Yılanı Nasıl Tekmeyle Öldürür? (526 B) | orta (60 Saniyede'nin tavanı) |

**Türkçe dersi:** Kazanan konu "tanıdık hayvan + izleyiciye dokunan bir sonuç". Bu sonuç ya güvenlik (köpek korur, kedi zarar verir mi), ya duygu ("size söylemeyeceği sırlar", sevimlilik) ya da "ben olsam?" sorusu (kurtulma şansı). Egzotik hayvanın bilimsel mekanizması tek başına zayıf kalıyor.

### 3b. Global

| Konu türü | Örnek (görüntüleme) | Kanal |
|---|---|---|
| **Tanıdık hayvanın tuhaf biyolojisi, mizahla** | Axolotls are able to regrow their limbs… (127 Mn); Honey Badgers can sleep off… (123,9 Mn); Owls typically feed their strongest babies first (86,2 Mn) | Natural Habitat Shorts |
| **Dram ve intikam hikâyesi** | Búho Cobra Venganza De Halcón / Baykuş şahinden intikam alıyor (61,6 Mn); The Most Brutal Revenge in the Animal Kingdom (10,7 Mn) | InquietaMentes, Animal Dose |
| **"Kameraya yakalanan" derleme** | Animal Moments That Shouldn't Be Real (35 Mn); Luckiest Animals Caught On Camera! (17,3 Mn) | Animal Dose, FactPaw |
| **Tehlike ve uyarı listesi** | 5 Animals You Should NEVER Make Eye Contact With (20 Mn); Beware of these frogs (20,5 Mn) | Animal Dose, FactPaw |
| **Güzellik ve rekor listesi** | Most unique eggs in the world part 2 (44 Mn); Most beautiful bird nests (33 Mn) | FactPaw |
| **Efsane ve sahtekârlık çürütme** | A farsa da pérola de cobra / Yılan incisi sahtekârlığı (19 Mn) | ANIMALANDIA |
| **Evcil hayvan ve insan etkileşimi** | Por Qué Les Cortan Las Orejas A Los Doberman (15 Mn); Salva la Vida de una Tortuga (14 Mn) | InquietaMentes |
| **Avlanma ve ölüm, mizahla** | Se errar o voo, vira enfeite de árvore (66 Mn); O fim da maior criatura do planeta (29,8 Mn) | ANIMALANDIA |

**Global dersi:** Global kanallarda en sık görülen hayvanlar baykuş, kirpi, porsuk, keseli sıçan, kurbağa, sincap ve tilki. Bunlar "avlu hayvanları"; tutan çerçeveler mizah, dram ve uyarı. Natural Habitat Shorts, konumuza en yakın global kanal: avlu ve orman hayvanlarını anlatıyor, 6,3 Mn abonesi var. Bilgiyi **başlığa tam cümle olarak** yazıyor, videoda ise o bilgiyi komik bir skeçle oynatıyor.

## 4. Başlık kalıpları (en iyi 20)

### 4a. En iyi 20 Türkçe hayvan başlığı

| Görüntüleme | Kanal | Başlık | Kalıp |
|---|---|---|---|
| 12 Mn | Kırmızı Pencere | Yavru Gelinciklerin Size Asla Söylemeyeceği Sırlar 🦦🤫 | "Size söylemeyeceği sır" + hitap |
| 12 Mn | Pati vs Pençe | Kaplanları Büyüten Golden Retriever: Sevginin Tür Tanımayan Gücü | duygusal hikâye |
| 11,2 Mn | YaVuZ | Dünya'da sahibini en iyi koruyan köpek cinsleri | en'ler listesi |
| 10 Mn | Kuyruklu Gerçek | Kedi Tüylerini Temizlemek İçin Özel Cihaz! 😱 | nesne ve merak |
| 10 Mn | Pati vs Pençe | Akvaryumdan Mahalleye! Kurbağa İstilası Başladı! | olay haberi |
| 8,9 Mn | Pati vs Pençe | Bu Kedi Her Gün Metal Topladı… Sonu ŞOK ETTİ! | "Bu X…" + son vaadi |
| 8,4 Mn | Kırmızı Pencere | Gelinciklerin Size Söylemeyeceği Sırları 🦦🤫 | seri tekrarı |
| 8,2 Mn | Kırmızı Pencere | Bal Porsuğunun Sıradan Bir Günü Nasıl Geçiyor? 🤯🦡 | gün-hayat |
| 8,2 Mn | Pati vs Pençe | Köpeğin Gazı Bilimsel Deneye Dönüştü! | mizah |
| 7,9 Mn | YaVuZ | Evde beslemek için süs köpeği cinsleri | ev ve evcil hayvan listesi |
| 7,8 Mn | YaVuZ | Sivas kangaldan korkan köpekler | yerel gurur ve karşılaştırma |
| 7,6 Mn | YaVuZ | Sana kedi verdiler | hitap ve oyun |
| 7,5 Mn | Kırmızı Pencere | Çitaların Size Asla Söylemeyeceği Sırlar! 🐆🤫 | seri |
| 7,3 Mn | Türler Alemi | Arılar soktuktan sonra neden ölür? 🐝💀 | "neden" ve ölüm |
| 7,2 Mn | Pati vs Pençe | 🐱💰 Kedi Tüyünden Milyarder Oldu! | abartı hikâyesi |
| 6,8 Mn | YaVuZ | Hırsız bu köpekleri görse | yarım cümle ve senaryo |
| 6,8 Mn | Kırmızı Pencere | Ördekler Neden Obez Timsahların Arasına Atılıyor? 🦆💪🔥 | tuhaf durum + "neden" |
| 6,7 Mn | YaVuZ | Dünya'nın en güzel kedi cinsleri | en'ler |
| 6,7 Mn | Kırmızı Pencere | Atların Size Söylemeyeceği Sırlar 🐴🤫 | seri |
| 6,5 Mn | Kırmızı Pencere | Kediniz Aslında Kedi Olduğunu Bilmiyor 🐾🤫 | hitap + "aslında" |

**Ölçümler (20 başlık):** ortanca 5 kelime ve yaklaşık 40 karakter. Soru %15, ünlem %30. Emoji %45, hepsi sonda 1–2 tane (biri başta). Sayı %0, BÜYÜK HARF kelime %5, hitap ("size/sana/kediniz") %30. Etiket (#) yalnız Araştırmacının Günlüğü'nde var ve başarıyla ilişkili görünmüyor.

**Tüm Türkçe Shorts'ta göreli performans (2.029 video):**

| Başlık özelliği | Video sayısı | Göreli ortanca |
|---|---|---|
| "Söylemeyeceği sırlar" | 52 | **5,46** |
| "Ne olur / olurdu" | 53 | **2,76** |
| Doğrudan hitap (sen, siz, -ın/-iniz) | 155 | **1,75** |
| Sayı içeren | 165 | 1,11 |
| "En … / Dünya'nın …" | 371 | 1,07 |
| "Aslında / gerçek / yalan" (efsane dili) | 146 | 0,98 |
| Ünlem (!) | 639 | 0,94 |
| Soru (?) | 536 | 0,90 |
| "Neden" | 189 | 0,91 |
| "Nasıl" | 131 | **0,84** |
| Emoji var / yok (ham ortanca) | 969 / 1.060 | 87 B / 81 B (fark küçük) |

### 4b. Global başlıklar

- **Natural Habitat Shorts:** başlık tam bir bilgi cümlesi, 80–100 karakter ("Honey Badgers can sleep off some of the most venomous snake bites because of their thick skin"). Video bilgiyi oynatıyor, başlık bilgiyi veriyor.
- **Animal Dose:** sayı + BÜYÜK HARFLİ yasak ("5 Animals You Should NEVER Make Eye Contact With") ya da "Caught On Camera".
- **FactPaw:** "Most … in the world", "part 2/3" devam serileri, sonda 3 etiket.
- **InquietaMentes / ANIMALANDIA:** kısa hikâye ya da espri cümlesi + 1–2 emoji ("Búho Cobra Venganza De Halcón", "Elegeram o rei errado 🐆").

**Sonuç:** Türkçe'de sayı ve büyük harf işe yaramıyor, globalde yarıyor. Türkçe kazanan, **kısa ve somut bir iddia ya da hitap**. Soru biçimi yalnız **inanış sorusu** olduğunda işe yarıyor ("Baykuş Gerçekten Uğursuz mu?"). Mekanizma sorusu olduğunda ("Nasıl …?") işe yaramıyor.

## 5. Açılış (ilk 1–3 saniye): ilk cümle türleri

| Tür | Örnek ilk cümle (transkript) | Kanal (görüntüleme) |
|---|---|---|
| **Liste başlığını okuma** | "Dünyada sahibini en iyi koruyan köpek cinsleri. 10 numara Cane Corso." | YaVuZ (11,2 Mn) |
| **Seyirciye soru** | "Sizce dünyanın en güzel kedi cinsi hangisi?" | YaVuZ (6,8 Mn) |
| **Senaryo + "sen"** | "Diyelim ki kamp yaparken çadırın dışından bir ses geldi. Dışarıda sizi bekleyen hayvana göre kurtulma şansınız yüzde kaç?" | Teoxus (5,3 Mn) |
| **Senaryo + "sen"** | "Diyelim ki fırtınadan kaçıp mağaraya sığındınız ve çıkış kapandı." | Teoxus (3,4 Mn) |
| **Paradoks (beklenenin tersi)** | "Bu çakal kuşa saldırmıyor çünkü kuşun onunla dalga geçtiğini çok iyi biliyor." | Kırmızı Pencere (6,3 Mn) |
| **Duyusal sahne + hitap** | "Bir atın jelatin gibi yumuşak burnunu ne kadar sıkarsanız sıkın, size asla söylemeyeceği şeyler var." | Kırmızı Pencere (6,7 Mn) |
| **Ürkütücü genelleme** | "Bazı insanların ölünce gözlerini ne kadar kapatmaya çalışırsan çalış kapanmaz." | Türler Alemi (5,4 Mn) |
| **Hikâye girişi** | "Bir adam gitti ve fazla miktarda kurbağa yumurtası topladı." | Pati vs Pençe (10,8 Mn) |
| **"Bu hayvan…" gizemi** | "Bu hayvan zehirli yılanları avlıyor. Ve zehre karşı doğuştan bir direnci var." | 60 Saniyede (307 B) |
| **Doğrudan efsane çürütme** | "Kobra müziğe göre dans etmiyor. Çünkü müziği duyamıyor." | 60 Saniyede (40 B) |
| **Şok sayı + yalan** | "2000 yıldır yalan söyleniyor. Deve kuşu kafasını kuma gömmez, hiç gömmedi." | 60 Saniyede (35 B) |
| **"Sanıyorsun" kalıbı** | "Kartallar balık avlar sanıyorsun. Bu maymun avlıyor." | 60 Saniyede (29 B) |
| **Abartılı üstünlük (global)** | "This is the most brutal revenge in animal history." | Animal Dose (10,7 Mn) |
| **Abartılı üstünlük (global)** | "These animals must be God's favorites." | Animal Dose (17,3 Mn) |
| **Soru + alaycı ton (global)** | "O que acontece quando o maior animal do planeta morre? Ah, meu camarada, o bagulho é bizarro." | ANIMALANDIA (29,8 Mn) |
| **Hikâye (global)** | "Durante el día, un halcón atacó por sorpresa a un búho que descansaba junto a su cría." | InquietaMentes (61,6 Mn) |
| **Skeç diyaloğu (global)** | Bilgi anlatılmıyor, karakterler konuşuyor ("Steven you were supposed to be up 30 minutes ago…") | Natural Habitat Shorts (97 Mn) |

**Gözlemler:**
- **İlk cümle = başlık + bir adım ileri.** YaVuZ ve Teoxus başlığı okuyup hemen ilk maddeye geçiyor. Kırmızı Pencere başlıktaki sırrı ilk cümlede kişiselleştiriyor.
- **Paradoks ve "sen" bir arada en güçlü açılış.** "Bu çakal kuşa saldırmıyor çünkü…" ilk saniyede hem merak hem cevap sözü veriyor.
- 60 Saniyede'nin açılışları aslında güçlü ("2000 yıldır yalan söyleniyor."). Ama hayvan egzotik ve izleyiciye bağlantı yok. Kirpi videosu "Bahçendeki o sevimli hayvan" diye bağlantı kurunca 307 B izlendi, yani kanal ortancasının (5,1 B) yaklaşık 60 katı.
- "Bunu biliyor muydun?" kalıbı en iyi transkriptlerde **yok**. Yalnız ANIMALANDIA bir başlıkta "Sabia que…?" kullanıyor.

## 6. Anlatım şekli

| Kanal | Kelime / video (örnek) | Hız (kelime/sn) | Ton | Yapı | Son cümle |
|---|---|---|---|---|---|
| YaVuZ | 121–135 / 60 sn | ~2,2 | düz, otoriter, kısa yargılar | 10→1 geri sayım, her maddede 1 sıfat | 1 numara + şaka ("kesinlikle Chihuahua") |
| Kırmızı Pencere | 121–131 / 56–57 sn | ~2,2 | samimi, insanlaştıran ("şov yapmayı seviyorlar") | sır → 3–4 bilgi → "en tatlı kısmı" | yumuşak kapanış, çağrı yok |
| Türler Alemi | 37–57 / 18–23 sn | ~2,1–2,5 | soğuk ve tekinsiz | durum → neden → tuhaf son | tuhaf ayrıntı ("cihaz hâlâ çalıyordu") |
| Pati vs Pençe / Kuyruklu Gerçek | 42–82 / 19–38 sn | ~2,2 | masal anlatıcısı, kısa cümle | hikâye → büyüyen sorun → ders | ahlaki son ("kendi düşmanını kendi elleriyle yaptı") |
| Teoxus | 128–146 / 46–51 sn | **~2,8** | esprili, argo ("bu eleman", "lavuk") | senaryo → 5 hayvan, %100'den %0'a | %0 maddesi = espri |
| Araştırmacının Günlüğü | 70–89 / 24–31 sn | ~2,9 | belgesel ve merak | olay → açıklama | soru ("Peki sen bunu denemeye cesaret edebilir miydin?") |
| 60 Saniyede | 53–111 / 28–49 sn | 1,4–2,3 | ciddi, kısa cümle | efsane → çürütme → asıl ilginç gerçek | "Sen de … mı sanıyordun? Yorumlarda." / "Peki … başka neyi saklıyor?" |
| Animal Dose | 137–183 / 39–51 sn | ~3,5 | dramatik, sinema fragmanı gibi | 5→1 ya da üç perdelik intikam | "like and subscribe" ya da vahşi son |
| InquietaMentes | 248 / 74 sn | ~3,4 | gerilimli masal | iki saldırı → plan → intikam | sessiz, görsel son |
| ANIMALANDIA | 255–272 / 73–74 sn | ~3,5 | argo, alaycı, küfürlü | soru → iğrenç ya da tuhaf ayrıntı → evrim sürprizi | espri ("mente continua no modo recreio") |
| FactPaw | 140–148 / 45–48 sn | ~3,2 | düz liste | numaralı 3–5 madde | son madde, çağrı yok |

**Ortak kurallar:**
- Cümleler 4–10 kelime. Bir cümlede tek bilgi.
- **"Sen" ve "siz" çok yaygın.** Teoxus'ta her maddede "sen" var; 60 Saniyede "Bahçende…", "Sen de…" diyor.
- Yapı neredeyse her zaman **sorun/sır → 3–5 kanıt → sürpriz son**. Sürpriz ya espri, ya ters bilgi, ya da duygusal kapanış.
- Son cümle: Türk büyükleri **abone çağrısı yapmıyor**. Yorum sorusu (60 Saniyede, Araştırmacının Günlüğü) ya da espri (Teoxus, YaVuZ) kullanılıyor. Döngü (son cümlenin ilk cümleye bağlanması) bu örneklerde belirgin değil.
- Müzik: altyazılarda "[müzik]" etiketi var (Animal Dose, InquietaMentes, 60 Saniyede, Araştırmacının Günlüğü). Konuşmanın altında düşük seviyede gerilim müziği kullanılıyor.

## 7. Görüntü biçimi (30 kapak + transkript ipuçları)

| Kanal | Görüntü kaynağı | Ekran yazısı | Not |
|---|---|---|---|
| YaVuZ | gerçek fotoğraf ve klip (ırk fotoğrafları) | her maddede **kırmızı çerçeveli beyaz BÜYÜK HARF** "10 · CANE CORSO 🇮🇹 İTALYA", sol üstte logo | aşağıdan yukarı çekim, hayvan heybetli |
| Kırmızı Pencere | viral gerçek klip (yeniden kullanım) | 3–4 kelime, **beyaz BÜYÜK HARF, bir kelime sarı** | altta el yazısı filigran |
| Türler Alemi | **3D animasyon** (yabancı kanallardan seslendirilmiş içerik gibi duruyor) | 2 satır küçük harf, **bir kelime yeşil** | pastel arka plan, karikatür hayvan |
| Pati vs Pençe | viral gerçek klip | 2 satır, **bir kelime yeşil ya da mor kutuda**, üstte pati logosu | sıcak, sevimli |
| Kuyruklu Gerçek | viral gerçek klip | tek kelime, **sarı BÜYÜK HARF** | ürün ve nesne yakın planı |
| Teoxus | **yapay zekâ görseli** (çadır ağzında dinozor vb.) | tek kelime beyaz BÜYÜK HARF | fantastik ve abartılı sahne |
| Araştırmacının Günlüğü | viral gerçek klip + stok görüntü | tek kelime, **sarı ya da yeşil kutu** | makro yakın plan (tarantula) |
| 60 Saniyede | stok fotoğraf ve klip | **kapakta büyük sarı iddia** "2000 YILDIR YALAN SÖYLENİYOR!", sonra sarı küçük altyazı | bize en yakın kanal; kapak iddiası tek başına yetmemiş |
| Natural Habitat Shorts | **2D çizgi skeç** (sade çizim) | kapakta yazı yok | bilgi başlıkta |
| InquietaMentes | gerçek görüntü (yuva kamerası, gece görüşü) | tek kelime beyaz | belgesel ve gerilim |
| FactPaw | gerçek klip (yeniden kullanım) | tek kelime beyaz BÜYÜK HARF, siyah kontur | makro: yumurta, kurbağa |
| Animal Dose | gerçek klip derlemesi | **kırmızı kutuda beyaz kapak yazısı** "Never Make Eye Contact", kırmızı ok | uyarı estetiği |
| ANIMALANDIA | yüksek kaliteli doğa klipleri (drone, makro) | yalnız filigran | kalite ve anlatım öne çıkıyor |

**Ortak kurallar:**
- **Altyazı:** 1–4 kelimelik parçalar, ekranın ortası ya da hemen altında. Kalın, beyaz, siyah konturlu. **Her parçada bir kelime renkli** (sarı, yeşil ya da mor kutu). Türkçe kanalların yarısı büyük harf kullanıyor.
- **İlk kare:** hayvanın yüzü ya da gözü ekranı dolduruyor (at burnu, Malinois, ayakkabıgagalı kuş, deve kuşu). İnsan ve hayvan birlikte olan kareler de sık.
- **Kesme sıklığı (tahmin):** liste videolarında her madde 4–6 sn ve maddede 1–2 çekim. Hikâye videolarında her cümlede yeni bir çekim (yaklaşık 2–3 sn). Kesin sayı için `watch_shortform_content` gerekiyordu, kredi yetmedi.
- **Ayrı kapak kartı:** yalnız 60 Saniyede (sarı iddia) ve Animal Dose (kırmızı kutu) kullanıyor. Büyük Türk kanalları kapağı ayrı bir kart yapmıyor: ilk altyazı ve ilk görüntü aynı anda geliyor.
- **Yapay zekâ görüntüsü sorun değil:** Teoxus (yapay zekâ) ve Türler Alemi (3D) milyonları buluyor. Önemli olan, sahnenin **"izleyici olsa ne görürdü"** sorusunu canlandırması (çadırın içinden dışarı bakış, borunun içindeki örümcek).

## 8. Süre ve yayın sıklığı

- **Süre (ilk 10 videolardan ölçülen 35 video):** tek bilgi ya da hikâye 18–31 sn; avcı ve efsane açıklaması 28–49 sn; liste ve sıralama 45–60 sn; global hikâye ve derleme 39–74 sn.
- **Sıklık:** büyüyen Türk kanalları günde 1 (YaVuZ, Araştırmacının Günlüğü) ya da 2 günde 1 (Türler Alemi, Pati vs Pençe, Kırmızı Pencere, 60 Saniyede); Kuyruklu Gerçek yaklaşık 4 günde 1. Teoxus ayda 3–4 Shorts ile de büyüdü, çünkü her video aynı tutan kalıp.
- **Saat (TSİ, RSS):** 18:00 (YaVuZ, 15 videodan 12'si), 19:00 (Türler Alemi ve 60 Saniyede, neredeyse hepsi), 20:00 (Pati vs Pençe, hepsi), 17:00–18:00 (Kuyruklu Gerçek). Kırmızı Pencere öğleden önce ya da öğlen (10:00–15:00) yayınlayan tek büyük kanal.

## 9. Avludaki Komşular için harmanlanmış formül v3

Kısıtlar: anonim kanal; her bilgi kaynaklı; yapay zekâ görseli ve kısa klip; Puck sesi; ayda yaklaşık 60 $; yalnız Türkçe.

### 9.1 Konu seçimi
1. **Konu karışımı:** %50 evcil hayvan (kedi, köpek), %30 köy ve çiftlik (tavuk, horoz, inek, keçi, eşek, gelincik, tilki), %20 avlu vahşi hayvanı (kirpi, baykuş, yarasa, kertenkele, yılan). Gerekçe: göreli performans çiftlik 2,23 ve kedi/köpek yaklaşık 1,16; yılan, kuş ve böcek 0,78–0,92.
2. **Her konu bir halk inanışına ya da izleyicinin evindeki bir duruma bağlanmalı.** Örnekler: "kara kedi uğursuz mu", "köpek uluyunca", "keneyi yakmak". Mekanizma tek başına konu değil, ancak cevabın içinde yer alır.
3. **Her konuyu üç kapıdan biriyle seç:** (a) güvenlik ("çocuğuma ya da hayvanıma zarar verir mi?"), (b) inanış ("doğru mu?"), (c) senaryo ("ben olsam ne olur?").
4. **Seri kur ve tutanı tekrarla.** İlk 2 haftada 3 seri dene; 24 saatte kanal ortancasının 2 katını geçen seriden haftada 3 tane daha yayınla.
   - Seri A: **"…Gerçekten Uğursuz mu?"** (inanış; mevcut en iyi video bu kalıpta)
   - Seri B: **"…Size Söylemeyeceği Sırlar"** (Kırmızı Pencere kalıbı; avlu hayvanına uygulanır)
   - Seri C: **"Kümeste/Bahçede/Samanlıkta Çıkan Hayvana Göre … Şansı?"** (Teoxus kalıbı; 45–55 sn liste)

### 9.2 Başlık şablonları (4–7 kelime, en fazla 45 karakter, sonda 1–2 emoji, sayı ve büyük harf yok)
- `[Hayvan] Gerçekten [İnanış] mı? [emoji]`: "Kara Kedi Gerçekten Uğursuz mu? 🐈‍⬛"
- `[Hayvan]ların Size Söylemeyeceği Sırlar [emoji]🤫`: "Tavukların Size Söylemeyeceği Sırlar 🐔🤫"
- `[Hayvan]ınız Aslında [şaşırtıcı durum]`: "Kediniz Aslında Sizi Annesi Sanıyor 🐾"
- `[Hayvan]a Sakın [eylem]!`: "Keneyi Sakın Yakarak Çıkarma!" (güvenlik)
- `[Durum] Olursa Ne Olur?`: "Köpeğin Üzüm Yerse Ne Olur? 🍇"
- `[Yer]de Çıkan Hayvana Göre Kurtulma Şansın? [emoji]` (Seri C)
- Kaçın: "X Nasıl Y Yapıyor?" biçiminde düz mekanizma soruları (göreli 0,84).

### 9.3 İlk cümle şablonları (0,0 sn'de başlar, en fazla 12 kelime, başlıktan bir adım ileri)
1. **İnanış ve hüküm:** "Kara kedi önünden geçerse uğursuzluk getirir derler. Bilim başka bir şey söylüyor."
2. **Paradoks:** "Bu tavuk kümesin patronu, ama horoz bunu bilmiyor."
3. **Senaryo + sen:** "Diyelim ki gece kümesten bir ses geldi."
4. **"Sanıyorsun" kalıbı:** "Kedin sana hediye getiriyor sanıyorsun. Aslında seni eğitiyor."
5. **Uyarı + sen:** "Keneyi yakarak çıkarıyorsan, tam tersini yapıyorsun."
6. **Sır + hitap:** "Bir gelinciği ne kadar severseniz sevin, size asla söylemeyeceği bir şey var."
- Kullanma: "Bunu biliyor muydun?", "Merhaba", kanal adı, sessiz ya da yalnız müzikli giriş.

### 9.4 Kanca kapağı (ilk 1,6 sn)
- Kapak yazısı **3–5 kelime**: başlığın daha keskin ve hüküm bildiren hâli ("KARA KEDİ = UĞURSUZ?"). Beyaz, kalın, siyah konturlu yazıda bir kelime sarı.
- **Ses kapakla aynı anda başlamalı.** Kapak sessiz bir kart olmamalı; ilk cümle kapağın üstünden okunmalı. Arkasında **hareket eden** bir yakın plan olmalı (göz, burun, pati). 60 Saniyede ayrı bir iddia kapağı kullanıyor ve küçük kalmış: kapak tek başına yetmiyor, onu dolduran ilk cümle ve hareket gerekiyor.
- Instagram'da yarı izleyicinin 2–3 saniyede geçmesine karşı: 0–3 sn içinde **kapak + ilk cümle + ikinci görüntü kesmesi** olmalı.

### 9.5 Anlatım
- **Süre:** tek bilgi ve inanış 25–35 sn, yani **65–85 kelime**. Seri C listeleri 45–55 sn, yani **120–135 kelime**.
- **Hız:** saniyede yaklaşık 2,4 kelime (Puck hızı yaklaşık %5–10 artırılabilir; kulak testiyle). Cümleler 4–10 kelime.
- **Yapı:** inanış ya da sır (0–3 sn) → "Gerçek şu:" ve 2–3 kaynaklı bilgi (3–25 sn) → sürpriz ya da ters bilgi (25–30 sn) → kapanış sorusu (son 2 sn).
- **Ton:** samimi, en az 2 "sen" hitabı, videoda bir hafif espri ya da insanlaştırma ("bu eleman", "kümesin patronu"). Argo ve küfür yok.
- **Son cümle:** yorum sorusu ("Sizin köyde de böyle denir mi? Yorumlara yaz.") ya da başa bağlanan cümle. Abone çağrısı yok.
- **Kaynak:** ekranda değil açıklamada, ama seslendirmede bir güven cümlesi olsun ("Bir üniversite araştırması bunu ölçtü.").

### 9.6 Görsel kurallar
- İlk kare: hayvanın yüzü ekranın en az %60'ı. Hayvan gözü kameraya bakıyor.
- Görüntü değişimi **2–3 saniyede bir**. Bütçe için aynı sahneden 2 kadraj (geniş ve yakın) ya da yavaş yakınlaşma kullanılabilir.
- "İzleyicinin gözünden" sahneler: kümes kapısının aralığından bakış, yatağın altından bakış. Teoxus ve Türler Alemi'nin işe yarayan hilesi bu.
- Altyazı: 1–3 kelimelik parçalar, orta-alt, bir kelime renkli. Yazı sitili bütün videolarda aynı kalmalı.
- Gerçek görüntü kullanılmıyor, telif riski yok. "Değiştirilmiş veya yapay içerik: Evet" kalmalı.

### 9.7 Yayın saati ve sıklığı
- **Her gün 1 Shorts, 19:00 TSİ** (rakip verisi 18:00–20:00). 12:00 testi sürüyorsa bitsin; 12:00 sonucu çok açık bir farkla öne geçmezse 19:00 kalsın.
- Bütçe: ayda 30 Shorts, 60 $ içinde kalmalı. Shorts başına görsel ve klip maliyeti 2 $ altında tutulmalı; liste videolarında maddeler için fotogerçekçi tek görsel ve hareket efekti yeterli (tahmin).
- **Ölçüm kuralı:** 24 saatte kanal ortancasının 2 katını geçen Shorts'un kalıbından (başlık, açılış, seri) bir hafta içinde 2 yeni örnek yap. Ortancanın yarısının altında kalan kalıbı 2 denemeden sonra bırak.

### 9.8 Yirmi somut Shorts konusu (avlu, ev, köy; evcil hayvan ve inanış ağırlıklı)

Bilgi notları senaryo için yön gösterir; hepsi bilgi kontrolcüsünden geçmeli. "(doğrulanacak)" yazan maddelerin kaynağı özellikle aranmalı.

| # | Konu | Önerilen başlık | Kanca kapağı (≤5 kelime) | Seri | Bilgi yönü |
|---|---|---|---|---|---|
| 1 | Kara kedi inanışı | Kara Kedi Gerçekten Uğursuz mu? 🐈‍⬛ | KARA KEDİ = UĞURSUZLUK? | A | inanışın tarihi; barınaklarda kara kedilerin geç sahiplenildiği iddiası (doğrulanacak) |
| 2 | Kedi bebeğin nefesini çeker mi | Kedi Bebeğin Nefesini Çeker mi? | KEDİ BEBEĞİ BOĞAR MI? | A | halk inanışı; bilimsel karşılığı yok; asıl risk yatakta boğulma (pediatri kaynağı) |
| 3 | Köpek uluması | Köpek Uluyunca Biri Ölür mü? 🐕 | KÖPEK ULUDU… BİRİ ÖLECEK? | A | uluma, iletişim ve siren gibi yüksek seslere tepki |
| 4 | Köpek ot yer | Köpek Ot Yerse Yağmur mu Yağar? 🌧️ | KÖPEK OT YİYORSA… | A | halk inanışı; ot yeme davranışı yaygın, kusturma her zaman amacı değil (veteriner kaynak) |
| 5 | Vakitsiz öten horoz | Vakitsiz Öten Horoz Uğursuz mu? 🐓 | GECE ÖTEN HOROZ = KÖTÜ HABER? | A | horozun iç saati, ışığa ve sese tepkisi (Japon çalışması, doğrulanacak) |
| 6 | Saksağan ve misafir | Saksağan Öterse Misafir mi Gelir? | SAKSAĞAN ÖTTÜ… MİSAFİR? | A | saksağanın ayna testi zekâsı, insan yüzlerini tanıması |
| 7 | Gelincik ve kümes | Gelinciğin Size Söylemeyeceği Sır 🤫 | KÜMESE GİRDİ… HEPSİNİ ÖLDÜRDÜ | B | "artık öldürme" davranışı, gelincik ve sansar (doğrulanacak) |
| 8 | Tavuk dinozor mu | Tavukların Size Söylemeyeceği Sırlar 🐔🤫 | BU TAVUK BİR DİNOZOR | B | T. rex kolajen çalışması (2007), tavuk hiyerarşisi ("gagalama sırası") |
| 9 | Keçi gözü | Keçinin Gözü Neden Dikdörtgen? 🐐 | BU GÖZ KURDU GÖRÜR | B | yatay göz bebeği ve geniş görüş açısı (Banks ve ark. 2015) |
| 10 | İneğin arkadaşı | İneklerin Size Söylemeyeceği Sırlar 🐄🤫 | İNEK ARKADAŞINI ÖZLER | B | tercih ettiği eşle stresin düşmesi (McLennan 2013, doğrulanacak) |
| 11 | Eşek aptal mı | Eşek Gerçekten Aptal mı? 🫏 | EŞEK ATTAN ZEKİ? | A | eşeğin tehlikede donup değerlendirmesi, inatçılık efsanesi |
| 12 | Keneyi yakmak | Keneyi Sakın Yakarak Çıkarma! | KENEYİ SAKIN YAKMA! | güvenlik | Sağlık Bakanlığı'nın KKKA önerisi: cımbızla, sıkmadan çıkar, sağlık kuruluşuna git |
| 13 | Köpeğe üzüm | Köpeğin Üzüm Yerse Ne Olur? 🍇 | BİR AVUÇ ÜZÜM TEHLİKELİ | güvenlik | üzüm ve kuru üzüm köpekte böbrek hasarı yapabilir (veteriner kaynak) |
| 14 | Kediye süt | Kediye Süt Vermek Zararlı mı? 🥛 | KEDİYE SÜT VERME! | güvenlik | yetişkin kedide laktoz intoleransı |
| 15 | Kedinin yedi canı | Kedinin Gerçekten 7 Canı mı Var? | KEDİ 32 KATTAN DÜŞTÜ | A | "yüksekten düşme sendromu" (1987 New York veteriner çalışması, doğrulanacak), refleks |
| 16 | Kuyruk sallayan köpek | Kuyruk Sallayan Köpek Mutlu mu? | KUYRUK SALLAMAK ≠ MUTLULUK | A | sağa ve sola sallama farkı (Quaranta 2007) |
| 17 | Fare ve peynir | Fareler Gerçekten Peynir Sever mi? 🧀 | FARE PEYNİR SEVMEZ! | A | fareler tahılı ve tatlıyı tercih ediyor; efsane çizgi filmlerden |
| 18 | Tilki çığlığı | Gece Bu Sesi Duyarsan Korkma 🦊 | GECE BU ÇIĞLIK… | B | tilkinin çiftleşme dönemindeki çığlığı; köye inme nedeni |
| 19 | Balkondaki güvercin | Balkona Güvercin Yuva Yaparsa Uğur mu? 🕊️ | BALKONDAKİ YUVA = UĞUR? | A | inanış; güvercin yuvası ve dışkı sağlık riski (doğrulanacak) |
| 20 | Kümes senaryosu | Kümese Giren Hayvana Göre Tavuklarının Şansı? 🐔 | GECE KÜMESTEN SES GELDİ | C | sansar, tilki, gelincik, baykuş, köpek, yılan; liste 45–55 sn, %100'den %0'a |

**İlk iki hafta için sıra önerisi:** 1, 12, 7, 2, 20, 16, 5, 13, 8, 3, 17, 14, 15, 4 (seriler karışık sırada). Sonra 9.7'deki ölçüm kuralına göre devam edilir.

## 10. Sınırlar ve sonraki adım

- Konu ve başlık istatistiği **ilişki gösterir, neden-sonuç değil**. Seçilen hayvan ile kanal biçimi iç içe (örnek: çiftlik videolarının çoğu YaVuZ'un "lezzetli koyun" listeleri). Göreli ölçü bu etkiyi azaltıyor ama ortadan kaldırmıyor.
- İlk 10 videoların yaklaşık %70'inde süre ve tarih eksik. Görüntü ritmi (kesme sayısı) tahmin.
- **25 Aralık'ta vidIQ kredisi yenilenince** (150 kredi): `vidiq_get_videos_by_ids` ile 130 videonun eksikleri (3 çağrı, 15 kredi). `vidiq_watch_shortform_content` ile 5 videonun sahne sahne kesme ritmi (Teoxus, Kırmızı Pencere, YaVuZ, 60 Saniyede kirpi ve Natural Habitat Shorts için 50 kredi). Kalan kredi bizim Shorts'larımızın karşılaştırmasına ayrılabilir.

## Ek A: Kanal başına en çok izlenen 10 Shorts

`*` = YouTube'un yuvarladığı görüntüleme (Shorts sekmesi). Tam sayılar ayrıntılı video bilgisinden. "—" = bot engeli nedeniyle çekilemedi. Tarihler video bilgisinden ya da RSS'ten.

#### YaVuZ TyLeR — 478 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Dünya'da sahibini en iyi koruyan köpek cinsleri | 11.228.398 | 60 sn | 2026-05-31 | gcFn0PmvxZs |
| 2 | Evde beslemek için süs köpeği cinsleri | 7,9 Mn * | — | — | 4roLVa3ZItI |
| 3 | Sivas kangaldan korkan köpekler | 7.797.552 | 60 sn | — | LMl0FMoP1eM |
| 4 | Sana kedi verdiler | 7,6 Mn * | — | — | V6QxrcC8QaM |
| 5 | Hırsız bu köpekleri görse | 6,8 Mn * | — | — | gvb7HqASdrE |
| 6 | Dünya'nın en güzel kedi cinsleri | 6.777.870 | 60 sn | — | gbfYyJjreak |
| 7 | Dünya'nın en leziz balık cinsleri | 6,0 Mn * | — | — | xj3VX1P4jFM |
| 8 | Türk Devletlerinin en güçlü köpek cinsleri | 5,9 Mn * | — | — | V3TaHZNuP8M |
| 9 | Dünya'nın eti en güzel olan koyun türleri | 5,5 Mn * | — | — | Wq4_BkThpsc |
| 10 | Sana hediye küçük köpek | 4,5 Mn * | — | — | aG80sfcUJyA |

#### Kırmızı Pencere — 406 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Yavru Gelinciklerin Size Asla Söylemeyeceği Sırlar 🦦🤫 | 12,0 Mn * | — | — | mYXGV6yc460 |
| 2 | Kavun Satıcısının Zekâ Tuzağı Herkesi Şaşırttı! 🍈👴 | 12,0 Mn * | — | — | bG46YfOUBDM |
| 3 | Namaz Kıldığı İçin Maaşından 600 Euro Kesiliyordu ama Sonunda Yaptıkları Herkesi Şok Etti! | 10,0 Mn * | — | — | G9Dbli25GhM |
| 4 | Gelinciklerin Size Söylemeyeceği Sırları 🦦🤫 | 8,4 Mn * | — | — | JtnlYaMzLmQ |
| 5 | Bal Porsuğunun Sıradan Bir Günü Nasıl Geçiyor? 🤯🦡 | 8,2 Mn * | — | — | EoeIK6jmoYo |
| 6 | Çitaların Size Asla Söylemeyeceği Sırlar! 🐆🤫 | 7,5 Mn * | — | — | n0DWUQElWSU |
| 7 | Ördekler Neden Obez Timsahların Arasına Atılıyor? 🦆💪🔥 | 6,8 Mn * | — | — | gpdVT4FkqqU |
| 8 | Atların Size Söylemeyeceği Sırlar 🐴🤫 | 6.707.494 | 56 sn | — | iTChc7Pg0ZU |
| 9 | Kediniz Aslında Kedi Olduğunu Bilmiyor 🐾🤫 | 6,5 Mn * | — | — | QNWzLoUdHGU |
| 10 | Bu Kuş Avcısıyla Kafa Buluyor 🐦🤫 | 6.312.708 | 57 sn | — | R9Udot8aXfY |

#### Türler Alemi — 300 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Küçük Dil Ne İşe Yarar? | 32,0 Mn * | — | — | 5cFj1QsaNXI |
| 2 | Yuvarlak Boruya Ateş Edersen Ne olur? | 9.568.388 | 18 sn | — | Ajszh7ppFI4 |
| 3 | Arılar soktuktan sonra neden ölür? 🐝💀 | 7,3 Mn * | — | — | AV2TnQrfUFM |
| 4 | Örümcekleri Asla Neden Tuvalete Atmamanızın Gerektiğinin Nedeni🕷️😨 | 6,3 Mn * | — | — | RaMcuVL28DM |
| 5 | Bazı İnsanların Gözleri Neden Ölünce Kapanmaz?👁️ | 5.368.653 | 23 sn | — | 6pJB7OzxcRs |
| 6 | Uykuda AirPod Yutarsan Ne Olur? 😳 | 4.651.979 | 18 sn | — | hRubQlAAQ3Y |
| 7 | Bir Sineği Dondurursak Ne Olur? | 4,5 Mn * | — | — | 1ULLYGsa1EM |
| 8 | Örümceğe Lazer Tutarsan Ne olur? | 4,0 Mn * | — | — | SRqZiDUZrSQ |
| 9 | Axolot Uzuvlarını Nasıl Yenileyebiliyor? | 3,9 Mn * | — | — | ferr6ws1iL8 |
| 10 | 🐍 Eğer Canlı Zehirli Yılan Yutsaydın Ne Olurdu? | 3,6 Mn * | — | — | feYkcJTxhmc |

#### Kuyruklu Gerçek — 275 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Kedi Tüylerini Temizlemek İçin Özel Cihaz! 😱 | 10,0 Mn * | — | — | oWhTRswxSOs |
| 2 | Sahip ve hayvanlar Pazar gününü birlikte kutladı | 5,8 Mn * | — | — | xDerGWBVsAY |
| 3 | Hayvanların Koruyucusu İntikam Aldı! 🦁 | 5,1 Mn * | — | — | PPu6iMX80xY |
| 4 | Bugatti Bolide Tanıtıldı! | 4,7 Mn * | — | — | b8SS9btdaKw |
| 5 | Bu Şarkıcı, Seyircilere Pasta Fırlatmasıyla Ünlü! | 4,6 Mn * | — | — | sJO0f9hKgvM |
| 6 | Cybertruck Skandalı! | 4,6 Mn * | — | — | Eh3-ZRHnpSw |
| 7 | Kimse Bunu Beklemiyordu ✨ | 4.422.169 | 19 sn | 2026-03-01 | zPEbZMibZq8 |
| 8 | Baba Motosiklet Oldu, Duman Çıktı 😂💨 | 4,1 Mn * | — | — | yRJ6hjSfx8I |
| 9 | Beklenmedik Bir Ders | 4,1 Mn * | — | — | EEH_XvM0OR8 |
| 10 | En İyi Patates Aslında En Büyük Kurban Çıktı! | 3,7 Mn * | — | — | vdVcwNY3WOg |

#### Pati vs Pençe — 357 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Kaplanları Büyüten Golden Retriever: Sevginin Tür Tanımayan Gücü | 12,0 Mn * | — | — | QIaSuONvTEQ |
| 2 | Akvaryumdan Mahalleye! Kurbağa İstilası Başladı! | 10.829.476 | 38 sn | — | AhsjLbAun0U |
| 3 | Bu Kedi Her Gün Metal Topladı… Sonu ŞOK ETTİ! | 8,9 Mn * | — | — | Q_lra491Rnc |
| 4 | Köpeğin Gazı Bilimsel Deneye Dönüştü! | 8,2 Mn * | — | — | Ej-VnvPUqRs |
| 5 | 🐱💰 Kedi Tüyünden Milyarder Oldu! | 7,2 Mn * | — | — | ei6gUmf80t0 |
| 6 | Bu Minik Kedi Uyurken Kabus Gördü... 😢 | 6,1 Mn * | — | — | nw-ahBF28vE |
| 7 | Balık Koyunca Her Şey Değişti… Ama Sonrası Fena! 🐟😂 | 5,6 Mn * | — | — | PbbhTkkl_A0 |
| 8 | Evdeki Yeni Kedi, Atiba’nın Hayatını Altüst Etti! | 5,0 Mn * | — | — | 9zX0SAOeBoo |
| 9 | 🚨 Kimse İnanmadı… Bu Köpek Tüm Sürüyü Dakikalar İçinde Topladı! 🐕🐑 | 3,9 Mn * | — | — | 843XhKTxciI |
| 10 | “Kimse İnanmadı, Bir Veteriner İnandı… Ve Mucize Oldu 🩺🐱” | 3,7 Mn * | — | — | AHLou0sL-zk |

#### Teoxus — 24 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Kampta Çıkabilecek Hayvanlardan Kurtulma Şansın? 🦊 | 5.322.864 | 49 sn | 2026-10-09 | KVriWw-f4MM |
| 2 | Boks Ringinde Hangi Hayvanı Yenebilirsin? 🥊 | 4,4 Mn * | — | 2026-09-14 | 1DxLCXSkx-s |
| 3 | Mızrak ile Ormandaki Hayvanları Avlama Şansınız? 🦌 | 4.346.398 | 50 sn | 2026-10-02 | QcIluwYi2LE |
| 4 | Samanlıktaki Hayvanlardan Kurtulma Şansınız? 🐍 | 3,9 Mn * | — | 2026-09-21 | 967t5jkwR-E |
| 5 | Mağaradaki Hayvanlardan Kurtulma Şansın? 🕷️ | 3.442.100 | 51 sn | 2026-10-18 | QH-a4mTQbv8 |
| 6 | Oltana Gelen Hayvana Göre Kurtulma Şansın? 🦈🎣 | 3.347.384 | 46 sn | 2026-11-18 | jNqBeB5u3PA |
| 7 | Hayvanat Bahçesindeki Hayvanlara Karşı Yaşama Şansınız? 🦒 | 2,6 Mn * | — | 2026-09-09 | R2pdlAG2Qpg |
| 8 | Avustralya'daki Hayvanlardan Kurtulma Şansınız? 🐨 | 2,0 Mn * | — | 2026-09-28 | pQ_6dUQcTTY |
| 9 | Kardaki Hayvanlardan Kurtulma Şansınız? ❄️🐂 | 1.445.906 | 51 sn | 2026-10-29 | X3iCBRnsVNY |
| 10 | Okyanustaki Hayvanlara Karşı Yaşama Şansınız? 🌊 | 1,0 Mn * | — | 2026-09-07 | vqFqkJpGSLs |

#### Araştırmacının Günlüğü — 114 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Antik şarap şişesini ilk kez açmak😵🥂 #ilginçbilgiler #ilginç #tarih #bilgi #bilim #belgesel #shorts | 14.082.926 | 24 sn | — | lptcBHDiBrg |
| 2 | Doğada petrol bulursan ne yapmalısın ? ⛽🚫💥 #ilginçbilgiler #petrol #viral #bilgi #bilim #ilginç | 11,0 Mn * | — | — | 9iTI4i4b8OU |
| 3 | Yapılan en iyi reklam stratejisi ! #ilginçbilgiler #reklam #pazarlama #bilgi #university #arkadaş | 10.993.380 | 31 sn | — | myCEJGZgMcA |
| 4 | Evsizlere ayrımcılık (Düşmanca Mimari) 🏙️🪑🚫 #ilginçbilgiler #ilginç #mimar #keşfet #shortvideo | 10,0 Mn * | — | — | X_fMM6qVFlw |
| 5 | Gıcık eden "Hareketli Merdiven" nasıl çalışıyor ? ⚙️🚫🧠 #bilgi #ilginçbilgiler #teknologi #shortvideo | 9,0 Mn * | — | — | XHAP6FKk1TI |
| 6 | Çindeki ilginç düğün geleneği👰‍♀️🧧💰 #ilginçbilgiler #kültür #bilgi #belgesel #gelenek #düğün #gelin | 5,9 Mn * | — | — | -BO1tZpKb_A |
| 7 | 10 Yıllık Papağanını Tahnit Sanatıyla Geri Getirdi 🦜💔 | 5,5 Mn * | — | — | 9v3uaglJdm4 |
| 8 | İskoçyadaki gerçek para ağaçları 🌲💰😯 #ilginçbilgiler #bilgi #interesting #shortvideo #para | 5,5 Mn * | — | — | SFyQdzCj810 |
| 9 | Bu aptal kuş neden tüylerini insanlara veriyor ? 🦤#hayvanlar #bilgi #belgesel # #yavruhayvanlar | 5,5 Mn * | — | — | PKX2n2x8b30 |
| 10 | Askerlerin en korktuğu yemek 🥩⚠️😨 | 5,2 Mn * | — | — | BvMV08b5Bx0 |

#### 60 Saniyede — 75 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Sekreter Kuşu Yılanı Nasıl Tekmeyle Öldürür? | 526 B * | — | — | kllyzRFh5O8 |
| 2 | Kirpi Yılan Zehrine Nasıl Dayanıyor? | 306.917 | 44 sn | — | J2HNmwgAgEM |
| 3 | Bal Porsuğu Kobra Zehrinden Nasıl Kurtuluyor? | 176 B * | — | — | G_8cZCr7oHY |
| 4 | Kobra Başı Kesildikten Sonra Nasıl Isırabiliyor? | 78 B * | — | 2026-11-12 | GaM9s8sNfig |
| 5 | Yılanlar Neden Gözü Açık Uyuyor? | 76 B * | — | 2026-11-19 | CA-udPlTN7Y |
| 6 | Kobra Neden Müziğe Göre Dans Ediyor? | 40.290 | 37 sn | — | faQ_qTUP_xM |
| 7 | Köpek Kadar Ama Isırığı Aslandan Güçlü | 39.488 | 49 sn | — | U-Rz0NMPQyk |
| 8 | Köpek Büyüklüğünde Ama Ayıyı Kovuyor | 39 B * | — | — | 3Tawh8ZMfMA |
| 9 | Deve Kuşu Kafasını Kuma Gömmez: Yalanı 2000 Yıl Önce Plinius Başlattı 🦩 | 34.828 | 28 sn | — | bCITDeCZDeQ |
| 10 | Harpi Kartalı Bir Maymunu Nasıl Kapar? | 29.007 | 28 sn | — | 3qsN3VR9QWI |

#### Natural Habitat Shorts — 167 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Axolotls are able to regrow their limbs, tail, gills, brain and heart in just a few weeks | 127,0 Mn * | — | — | OvD30K-KN3k |
| 2 | Honey Badgers can sleep off some of the most venomous snake bites because of their thick skin | 123.873.828 | 59 sn | — | EMlBfpO1DDo |
| 3 | Quokka moms drop their hissing babies from their pouch to distract predators as they escape | 116,0 Mn * | — | — | Inl31uMKDlM |
| 4 | The hognose snake will play dead when threatened. If turned onto its stomach it will flip back over | 97.062.007 | 34 sn | — | ScW4_YOJjmE |
| 5 | Natural Habitat Shorts-Opossums have pouches and can have up to 20 Joeys per litter! | 88.271.368 | 20 sn | — | U33iIVbFmpI |
| 6 | Owls typically feed their strongest babies first. (In reality though it’s usually the older chicks) | 86.151.575 | 24 sn | 2023-05-11 | NDkF47oakuY |
| 7 | Chinchillas take dust baths to clean their fur and get rid of excess moisture | 85.952.091 | 27 sn | — | OnNCOndrUL4 |
| 8 | Cuckoos find host nests and swap an egg for her own. Her chicks push the host chicks out of the nest | 75,0 Mn * | — | — | bYBzmmQhHxs |
| 9 | Porcupines have around 30K quills, with barbs at the tips that make them difficult to remove. 🌵🐖💺 | 75,0 Mn * | — | — | UW37dEq-G5w |
| 10 | Joeys are just about 1 inch long and hairless at birth and stay in their pouches for 8 months | 65,0 Mn * | — | — | YgdXbe9NrRc |

#### InquietaMentes — 588 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Búho Cobra Venganza De Halcón (Owl Takes Revenge on Hawk) | 61.628.223 | 74 sn | — | IoxOJj-ZU5g |
| 2 | Tucan Que Se Encierra Solo En Los Árboles (Toucan That Locks Itself Inside Trees) | 56,0 Mn * | — | — | 3dhW9CoxpcI |
| 3 | Ella No Podía Comer Hace Semanas...Rescate De Leona #usa (She Couldn't Eat For Weeks... Lioness Rescue #usa) | 32,0 Mn * | — | — | T4p-ON0E4OY |
| 4 | Los Nidos Más Hermosos Del Reino Animal (The Most Beautiful Nests in the Animal Kingdom) | 29,0 Mn * | — | — | Y8Sj63XFS50 |
| 5 | Esta Ardilla Se Burló De Esta Serpiente Cascabel 🐿️#usa (This Squirrel Outsmarted This Rattlesnake 🐿️#usa) | 18,0 Mn * | — | — | -sIJAYHo8EI |
| 6 | De Donde Vienen Las Anguilas? 🤔 (Where do eels come from? 🤔) | 17,0 Mn * | — | — | A_q5w2Pmu8A |
| 7 | Por Qué Les Cortan Las Orejas A Los Doberman 🤔#usa (Why Doberman Ears Are Cropped 🤔#usa) | 15,0 Mn * | — | — | 1ygCEeg-AZs |
| 8 | Salva la Vida de una Tortuga y Esta le Agradece 🫨 (Saves a Turtle's Life and It Thanks Him 🫨) | 14,0 Mn * | — | — | v9B_xjCfR2I |
| 9 | No Tenía Fuerzas Pero Lo Hacía Por Ellos...Madre Tigresa 💔🐯 (She Had No Strength Left But She Did It For Th… | 12,0 Mn * | — | — | oXwVMn3pnAg |
| 10 | Mono Espía Con Camara 😧 (Spy Monkey with Camera 😧) | 12,0 Mn * | — | — | XUnf29jFZRI |

#### FactPaw — 515 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Most unique eggs in the world part 2 #facts #animalfacts #wildlife | 44,0 Mn * | — | — | yN7oG5MA8ac |
| 2 | Animals With the Saddest Love Lives #facts #animalfacts #wildlife | 36,0 Mn * | — | — | YtfngilWGpI |
| 3 | Most beautiful bird nests in the world #facts #animals #wildlife | 33,0 Mn * | — | — | iVSuIyfKVcU |
| 4 | These animals escaped from the zoo #facts #animals #wildlife | 31,0 Mn * | — | — | fZKKPC5-g2M |
| 5 | Crocodile Farming in Thailand! #facts #animalfacts #wildlife | 22.836.956 | 45 sn | — | T3Gd9uP6UKY |
| 6 | How different animals react in zero gravity #facts #animals #wildlife | 21,0 Mn * | — | — | ScNBEcVThJo |
| 7 | Beware of these frogs #animalfacts #facts #animals #wildlife | 20.505.641 | 45 sn | — | V_r-H94Q_hk |
| 8 | Animals that cause their own deaths part 2. #facts #animalfacts #wildlife | 14.442.403 | 48 sn | 2025-03-09 | o2PRp02Y0Ng |
| 9 | Animals that cause their own deaths part 3.#facts #animalfacts #wildlife | 12,0 Mn * | — | — | 8QFQTf2yr9Y |
| 10 | Fascinating Animal Facts You Didn't Know!#animalfacts#wildlife#facts | 12,0 Mn * | — | — | KccN6AnX3sI |

#### Animal Dose — 290 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Animal Moments That Shouldn't Be Real | 35,0 Mn * | — | — | xcjCwWiaLwA |
| 2 | The Most Unexpected Animal Moments Caught On Camera | 20,0 Mn * | — | — | NM6f5MixcPY |
| 3 | 5 Animals You Should NEVER Make Eye Contact With #shorts | 20,0 Mn * | — | — | TjXk59Zz5Xg |
| 4 | 5 Deadly Mistakes You Should NEVER Make with Animals #shorts | 18,0 Mn * | — | — | fQs3rbGFRxU |
| 5 | Luckiest Animals Caught On Camera! | 17.284.962 | 51 sn | — | rsU5jDAJPUA |
| 6 | 7 Unexpected Animal Moments Caught on Camera | 15,0 Mn * | — | — | 0TLYHKf3ZH8 |
| 7 | Incredible Animal Moments Caught on Camera | 14,0 Mn * | — | 2026-09-27 | Qg7uwzonot8 |
| 8 | These Animals Did The Unexpected! | 11,0 Mn * | — | — | puuF9Q_w9Uw |
| 9 | Unexpected Animal Moments Caught On Camera | 10,0 Mn * | — | 2026-08-28 | YKycLB-4Xfk |
| 10 | The Most Brutal Revenge in the Animal Kingdom | 10.741.240 | 39 sn | — | O1JvUb--XQs |

#### ANIMALANDIA — 525 Shorts listede

| # | Başlık (orijinal) | Görüntüleme | Süre | Tarih | Kimlik |
|---|---|---|---|---|---|
| 1 | Se errar o voo, vira enfeite de árvore #animais #bichos #curioso #passaros (If you miss your flight, you'll… | 66,0 Mn * | — | — | 5F49CPqvmCA |
| 2 | O segredo é fazer amizade depois do almoço #animais #bichos #curioso #capivara (The secret is to make frien… | 35,0 Mn * | — | — | Jy-loQC1h7Q |
| 3 | O fim da maior criatura do planeta #animais #bichos #curioso (The end of the largest creature on the planet… | 29.840.891 | 74 sn | — | FKxndhRbFA8 |
| 4 | O último foi o pior #animais #bichos #curioso (The last one was the worst #animals #creatures #curious) | 27,0 Mn * | — | — | Jl8oldT7gk4 |
| 5 | Sabia que ele anda na ponta dos pés? #curioso #bichos #animais (Did you know they walk on their tiptoes? #c… | 21.993.203 | 73 sn | 2025-05-28 | oCoLngMVMQ8 |
| 6 | Top 10 reencontros de animais #animais #animals #animal #animaisfofos (Top 10 reencontros de animais #anima… | 21,0 Mn * | — | — | jIbsYOOJCCc |
| 7 | Elegeram o rei errado 🐆 (They elected the wrong king 🐆) | 19,0 Mn * | — | — | Md4aeW7kTlA |
| 8 | A farsa da pérola de cobra #animais #bichos #curioso (The snake pearl hoax #animals #critters #curious) | 19,0 Mn * | — | — | PatPlgnKt3s |
| 9 | Todo folgado encontra sua força centrífuga (Every freeloader meets their centrifugal force) | 17,0 Mn * | — | — | 1k7gKDfNzJE |
| 10 | A natureza jogou sujo com esses três #bichos #animais #curioso (Nature played dirty with these three #anima… | 15,0 Mn * | — | — | tGAd-PV4M1Y |