# Yapay zekâ ile hayvan hikâyesi Shorts'ları nasıl üretiliyor? (ücretsiz web araştırması)

Kayıt: 27.12.2026 23:10 (İstanbul)
Yöntem: Yalnızca ücretsiz web araması. vidIQ ya da ücretli araç kullanılmadı, video indirilmedi.
Not: Oturumun ağ izni yüzünden birçok sayfa doğrudan açılamadı (magichour.ai, leadstories.com, kapwing.com, blog.fal.ai, flexclip.com, shortsfast.com, npr.org). Bu sayfalardan gelen bilgiler yalnızca arama motorunun özetine dayanıyor, "(özet)" diye işaretlendi. Google, TechCrunch, Google Cloud ve alici.ai sayfaları doğrudan okundu.

---

## ⚠️ En önemli bulgu (önce bunu okuyun)

YouTube, 16 Temmuz 2026'da para kazanma kurallarını netleştirdi. "Rahatsız edici / itici içerik" sınıfına verdiği örnek tam olarak bizim türümüz: **sıkıntıdaki bir hayvan ve sonra birinin gelip onu kurtarması.** YouTube'un güven ve güvenlik başkanı Matt Halprin bu örneği verdi. TechCrunch'a göre bu içeriğe ayrılmış kanallar, içeriği yapay zekâ yapmış olsun olmasın, Partner Programı'ndan (YPP) çıkarılıyor.
- https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/ (doğrudan okundu)

YouTube'un kendi yardım sayfasında "izin verilmeyen" örnekler arasında şu var: **"hayvanları abartılı sıkıntı ya da tehlike içinde gösteren, tekrar eden senaryolar dizisi"**.
- https://support.google.com/youtube/answer/1311392?hl=en (doğrudan okundu)

Aynı sayfadaki **izin verilen** örnekler:
- Yalnızca şok etkisine dayanmayan, bütünlüklü bir hikâye
- Popüler bir biçime kişisel yorum katmak
- Yapay zekâyı, yaratıcının kendi uydurduğu bir karakteri ve hikâyeyi canlandırmak için kullanmak

Kısacası: "çaresiz yavru → kurtarma" kalıbını aynen ve her videoda tekrarlamak, kanalın para kazanmasını doğrudan tehlikeye atar. Bu bulgu aşağıdaki önerilerin hepsini etkiliyor.

---

## 1. Tutarlılık (aynı hayvanın her sahnede aynı görünmesi)

**Veo 3.1 – "Ingredients to Video" (malzemeden videoya)**
- En fazla 3 referans görsel verilebiliyor. Google, karakterin ortam değişse de tanınır kaldığını söylüyor. Referans görselleri Nano Banana Pro ile üretmeyi öneriyor. Ocak 2026 güncellemesiyle dikey 9:16 çıktı ve ses de geldi.
  - https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/
  - https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/
- Üçüncü taraf rehber: referansları farklı açılardan verin (önden ve yandan). Her referansa ayrı bir iş verin (biri karakter, biri mekân, biri eşya), model hangisinin önemli olduğunu tahmin etmek zorunda kalmasın. (özet)
  - https://docs.magnific.com/api-reference/reference-to-video/veo-3-1/overview
  - https://www.media.io/video-tips/veo-3-1-ingredients-to-video.html
- Google'ın istem rehberi: aynı referansları her istemde yeniden kullanmak, karakteri sahneden sahneye tutarlı tutar.
  - https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 (doğrudan okundu)

**İlk-son kare sabitleme ve uzatma (Veo 3.1)**
- Flow'da ilk ve son kare seçilip aradaki hareket yazılıyor. Klip uzunlukları 4, 6 ya da 8 sn.
  - https://blog.google/technology/ai/veo-updates-flow/
  - https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- "Uzatma" klibin son saniyesinden devam ediyor. Vertex AI'da her uzatma 7 sn ekliyor ve çıktı 720p. Flow'da yalnızca Veo ile üretilmiş klip uzatılabiliyor (dışarıdan video yüklenemiyor). (özet)
  - https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/extend-a-veo-video
- Yaygın zincirleme yöntemi: bir klibin son karesini bir sonraki klibin ilk karesi yapmak. (özet)
  - https://dev.to/nahianbinrahman/master-the-art-of-consistent-characters-in-veo-3-for-long-form-videos-2d9p

**Kling 3.0 – Elements ve Multi-Shot**
- "Elements" ile karakter için referans görsel ya da video klip yükleniyor. Omni sürümünde çoklu görsel referansı ve video öğe referansı da var. (özet)
  - https://kling.ai/blog/kling-video-3-omni-reference-workflows-multi-element
- Çıktı en fazla 15 sn. Üçüncü taraf kaynaklara göre tek üretimde en fazla 6 çekim. Kling'in kendi notlarında 6 sayısını göremedim, **doğrulanamadı**. (özet)
  - https://kling.ai/release-note/release-notes/whbvu8hsip?type=dialog
  - https://www.magnific.com/kling-3-0
- Rehberlerin önerisi: "karakter kilidi" metnini her üretimde harfi harfine aynı bırakın. Yeniden yazarsanız karakter kaymaya başlıyor. (özet)
  - https://www.atlascloud.ai/blog/guides/how-to-use-kling-3.0-for-character-consistency

**Seedance 2.0 (ByteDance)**
- Aynı anda en fazla 9 görsel, 3 video ve 3 ses referansı alıyor. Her dosyaya @ ile görev veriliyor (ör. "bu fotoğraf karakter", "bu video hareket"). Tek üretimde 15 sn'ye kadar çok çekimli, sesli video yapıyor. Yerel çözünürlük 480p/720p.
  - https://seed.bytedance.com/en/blog/seedance-2-0-official-launch
  - https://arxiv.org/pdf/2604.14148
  - https://dreamina.capcut.com/seedance/seedance-2-1
- Çekimler arası tutarlılık için bağımsız bir test bulamadım. Tutarlılık iddiaları üreticinin kendisine ait, **doğrulanamadı**.

**MiniMax/Hailuo S2V-01 (özne referansı)**
- Tek referans görselden yüz ya da karakter kimliğini koruyan eski bir model. Bir kaynağa göre yerini MiniMax-H3 aldı. ComfyUI'de bu düğüm kapalı görünüyor. Bugün kullanılabilir olup olmadığı **doğrulanamadı**.
  - https://www.minimax.io/news/s2v-01-release
  - https://docs.comfy.org/tutorials/partner-nodes/minimax/minimax-s2v-01

**Runway Gen-4 (Referanslar)**
- Runway'e göre tek bir referans görselle, farklı ışık ve mekânlarda tutarlı karakter üretilebiliyor, ince ayar gerekmiyor.
  - https://runwayml.com/research/introducing-runway-gen-4
  - https://petapixel.com/2025/04/01/runways-new-ai-video-model-gen-4-promises-character-consistency/

**Karakter sayfası (önden/yandan görünümler)**
- Hayvanın birkaç açıdan görünümünü ve yakın yüz görüntüsünü aynı sayfaya koyup saklamak, sonra her çekimi bu sayfayla (yüz, renk, desen) karşılaştırmak öneriliyor. Bu yardımcı oluyor ama aynılığı garanti etmiyor. Tekrar üretmeye hazır olun. Önce her sahneyi durağan görsel olarak hazırlayıp sonra ilk kare olarak kullanmak da yaygın bir yöntem. (özet)
  - https://shortsfast.com/blog/keep-a-character-consistent-in-ai-cat-stories/
  - https://openart.ai/blog/how-to-make-ai-animation/
  - https://www.medeo.app/blog/how-to-make-ai-cat-videos
- Karakteri düz yeşil ya da beyaz zemin üzerinde üretip her çekimde ilk kare olarak kullanmak. (özet)
  - https://technave.com/gadget/How-to-get-consistent-characters-with-Google-Veo-3-and-Flow-43421.html

## 2. Gerçekçilik ("yapay zekâ belli olmasın")

**Kullanılan istem kalıpları (rehberlerden)**
- "Handheld" (elde çekim): telefonla ya da el kamerasıyla çekimdeki titremeyi taklit eder. Belgesel hissi verir. (özet)
  - https://www.tomsguide.com/ai/ai-image-video/these-simple-prompt-tweaks-made-my-ai-videos-look-way-better-try-them-yourself
  - https://www.veed.io/learn/veo-3-1-prompts
- Gren için film adı vermek: "shot on 35mm film with natural grain", "16mm documentary style". Gerçek kamera/lens adı ve doğal ışık yazmak ("documentary footage shot on Sony FX3, 24mm…, natural handheld movement…"). (özet)
  - https://lumalabs.ai/news/prompt-realistic-ai-videos
  - https://aifreeforever.com/blog/15-pro-tips-for-creating-photorealistic-videos-with-google-veo-and-sora-ai
- Google'ın kendi örneklerinde "slightly grainy", "photorealistic" gibi ifadeler var. Ayrıca "istemediğinizi değil, istediğinizi yazın" diyor (ör. "bina yok" yerine "boş, ıssız arazi").
  - https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- Aynı istemde birden fazla kamera hareketi (kaydırma + yakınlaşma + takip) görüntüyü bozuyor. Tek hareket yazın. (özet)
  - https://www.lilachbullock.com/veo-prompts-for-cinematic-shots/
- "Shot on iPhone" ifadesinin Veo'da ne işe yaradığını anlatan bir kaynak bulamadım, **doğrulanamadı**.

**Modellerin bozulduğu sahneler**
- Hayvanlar üst üste bindiğinde ya da birbirinin önünden geçtiğinde: ağızda bir şey taşıma da buna giriyor (ağız ile eşya üst üste biniyor). (özet)
  - https://www.kapwing.com/resources/best-ai-video-models-for-realistic-animals/
- Eşyalarla etkileşim: model, nesne ile çevresi arasındaki ilişkiyi koruyamayınca hata çıkıyor. Kalabalık sahne, ayrıntıların kayması için daha çok fırsat demek. Çekimi sade tutun. (özet)
  - https://www.itechguides.com/how-to-fix-ai-video-artifacts-character-drift-and-bad-lip-sync/
- İzleyicinin yapay zekâyı fark ettiği işaretler: fazla bacak, eriyen pati, kareden kareye kayan vücut, insanınkine benzer kocaman gözler, aniden değişen mekân (ör. buzlu gölün birden tipiye dönmesi). (özet)
  - https://www.four-paws.org.au/our-stories/publications-guides/how-to-spot-ai-generated-animal-scams-on-social-media
  - https://a-z-animals.com/articles/are-those-viral-animal-videos-real-tell-tale-signs-of-ai/
  - https://leadstories.com/hoax-alert/2026/05/fact-check-fake-video-shows-person-rescuing-a-submerged-wolf-that-was-trapped-under-ice.html
- Kapı açma ve insan eli ile hayvanın teması için özel bir test bulamadım, **doğrulanamadı**. Genel ilke aynı: temas ve üst üste binme ne kadar azsa hata o kadar az.

**Yerine ne yapılıyor (kaynaklardan çıkan genel ilke)**
- Bir çekimde bir hayvan ve bir hareket. Taşıma ya da temas anını göstermeyip öncesi ve sonrası iki ayrı çekim olarak kesmek (ör. kedi yavruya eğilir → kesme → yavru artık sıcak yerde). Bu bir çıkarımdır, kaynaklar "sade çekim" diyor, bu kesme tekniğini doğrudan anlatan bir kaynak bulmadım.

## 3. Kurgu

- **Tek üretimde çok çekim:** Veo 3.1'de zaman damgalı istem kullanılıyor ([00:00-00:02] çekim 1, [00:02-00:04] çekim 2 …). 8 sn içinde 4 çekim, her biri 2 sn. Kling 3.0'da "Multi-Shot" var (15 sn'ye kadar). Seedance 2.0 da 15 sn'ye kadar çok çekim yapıyor.
  - https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
  - https://www.cined.com/kling-3-0-ai-video-model-introduced-native-4k-enhanced-photorealism-multi-shot-sequencing-and-integrated-audio/
  - https://seed.bytedance.com/en/blog/seedance-2-0-official-launch
- **Klip uzunluğu:** Veo 4/6/8 sn, Kling 3.0 ve Seedance 2.0 en fazla 15 sn (yukarıdaki kaynaklar).
- **Ses:** Veo 3.1 sesi metinden üretiyor. Ses efekti "SFX: …", ortam sesi "Ambient noise: …" diye ayrı etiketle yazılıyor. Kling 3.0'da da yerleşik ses var.
  - https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- **Ses seviyeleri (bir rehberden):** konuşma -6/-3 dB, müzik -18/-12 dB, efekt -12/-6 dB. (özet, satıcı blogu)
  - https://www.opus.pro/blog/ideal-youtube-shorts-length-format-retention
- **Kesme sıklığı:** Kaynaklar birbirini tutmuyor: 2–3 sn, 2–4 sn ya da 5–7 sn diyenler var. Hiçbiri veri göstermiyor. Okuduğum gerçek bir örnekte (donmak üzere sokak kedisi, ~50 sn) 7 bölüm vardı, yani ortalama ~7 sn'de bir sahne değişiyordu. Videoda konuşma, yazı ve dış ses yoktu.
  - https://ytshark.com/how-to-edit-youtube-shorts/
  - https://alici.ai/formulas/media/feral-scope/587c7489-a171-5d4f-8034-85acf01bdda7-freezing-stray-cat-rescue-ai-video-feral-scope (doğrudan okundu)
- Uzunluk: bir rehbere göre 30–60 sn ideal. (özet, satıcı blogu)
  - https://www.medeo.app/blog/how-to-make-ai-cat-videos

## 4. Hikâye

- **Tekrar eden kalıp:** 0–3 sn'de çaresizlik ("yağmurdaki üzgün yavru", sargılı yavru = savunmasızlık işareti) → yardım → umutsuzluktan rahatlığa geçiş → mutlu son. Kaynaklar bu yapıya "başı, ortası, sonu olan mini film" diyor. (özet, çoğu satıcı ya da vaka sitesi, ölçülmüş veri yok)
  - https://alici.ai/formulas/media/kittistan/27d99422-a292-5cfb-aea4-24928603ff4a-abandoned-puppy-rescued-by-cats-ai-story
  - https://alici.ai/formulas/media/catpawsai4/30ddaed8-d2d7-5ae1-970d-702f2c8c0721-catpawsai4-cat-rescue-story-ai-animation
  - https://filmora.wondershare.com/trending-topic/ai-cat-sad-story.html
- **Gerçek örnek (donmak üzere sokak kedisi, ~50 sn):** 0–5 sn kedi arabanın ön camına atlar (olayla açılış) → hemşire durur → kediyi ceketine sarar → arabada ısıtır → veterinere götürür → kedi iyileşir, yemek yer, sarılma. İnsan + hayvan, konuşma yok.
  - https://alici.ai/formulas/media/feral-scope/587c7489-a171-5d4f-8034-85acf01bdda7-freezing-stray-cat-rescue-ai-video-feral-scope
- **Kurtaran hayvan (insansız) türü:** "Kediler terk edilmiş yavru köpeği kurtarıyor" gibi. Birçok yapay zekâ kedi sayfasında hiç insan yok. (özet)
  - https://alici.ai/formulas/media/kittistan/27d99422-a292-5cfb-aea4-24928603ff4a-abandoned-puppy-rescued-by-cats-ai-story
  - https://www.tomsguide.com/au/ai/ai-image-video/ai-cat-videos-are-suddenly-everywhere-heres-why-the-internet-cant-stop-watching
- **Başlık ve açıklama kalıpları:** Bulduğum örnek: "They couldn't leave him out there alone... 😿". Başlık kalıplarını sistemli inceleyen bir kaynak bulamadım, **doğrulanamadı**.
- **Dizi biçimi:** aynı kedi, aynı müzik tarzı, aynı yapı ile tekrarlanabilir dizi. (özet, satıcı blogu) ⚠️ Bu öneri YouTube'un "aynı karakteri aynı durumda aynı sonuçla tekrar tekrar göstermek" yasağıyla çatışıyor (bkz. Riskler).
  - https://www.medeo.app/blog/how-to-make-ai-cat-videos

## 5. Riskler

**a) "Değiştirilmiş ya da sentetik içerik" beyanı**
- Gerçekçi görünen ve "gerçekte olmamış gerçekçi bir sahne" üreten içerik beyan edilmek zorunda. Gerçekçi yapay zekâ hayvan kurtarma videosu bu tanıma giriyor (sayfada hayvan geçmiyor ama tanım açık). Gerçekçi olmayan içerik (ör. tek boynuzlu ata binmek) beyan gerektirmiyor.
- Studio'da "Ayrıntılar → Değiştirilmiş içerik → Evet" seçiliyor.
- **Beyan etmek erişimi azaltmıyor, para kazanmayı da etkilemiyor.** Sürekli beyan etmeyenlere YouTube kendisi etiket koyabiliyor, içeriği kaldırabiliyor ya da kanalı YPP'den askıya alabiliyor.
  - https://support.google.com/youtube/answer/14328491?hl=en (doğrudan okundu)
  - https://blog.youtube/news-and-events/disclosing-ai-generated-content

**b) YPP "özgün olmayan içerik" (eski adı "tekrarlayan içerik")**
- 15 Temmuz 2025'te adı değişti. 16 Temmuz 2026'da üç sınıf netleştirildi: (1) şablonla, yapay zekâyla, az farkla seri üretilmiş içerik, (2) itici ya da rahatsız edici içerik, (3) hassas konularda (sağlık, hukuk, finans) yapay zekâ kişileri.
  - https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
  - https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows
- Yardım sayfasındaki yasaklar: aynı karakterleri aynı durumda aynı sonuçla tekrar tekrar göstermek; şablon hikâyeler; hayvanları abartılı sıkıntı içinde gösteren tekrar eden senaryolar; şok etmek için birbirine eklenmiş tutarsız yapay zekâ klipleri.
- İzin verilenler: her videonun kendi hikâyesi ya da odağı olan, tekrar eden karakterli diziler; bütünlüklü hikâye; kendi uydurduğunuz karakter ve hikâye için yapay zekâ kullanmak.
- İnceleyenler kanalın videolarına, kanal açıklamasına ve başlıklarına birlikte bakıyor. Arka arkaya birkaç video izleyince şablon gibi duruyorsa sorun çıkıyor.
  - https://support.google.com/youtube/answer/1311392?hl=en (doğrudan okundu)

**c) Toplum tepkisi ve sahte kurtarma algısı**
- 26 hayvan koruma örgütünden oluşan koalisyon (SMACC), 6 haftada 1.000'den fazla sahte kurtarma videosu ve toplam 572 milyondan fazla izlenme buldu. YouTube 2021'de gerçek hayvanlarla sahnelenen sahte kurtarmaları yasakladı. Bu yasak gerçek hayvanlar için; yapay zekâ videolarına nasıl uygulandığı **doğrulanamadı**.
  - https://worldanimalprotection.org/latest/news/fake-animal-rescues
  - https://vegnews.com/2021/4/youtube-bans-fake-animal-rescue-exploitation-videos
- Bağış toplayan sahte sayfalar da var. Bu yüzden izleyiciler ve doğruluk kontrolü siteleri bu türe şüpheyle bakıyor.
  - https://hoax-alert.leadstories.com/2026/08/prebunk-videos-of-rescued-dogs-dont-track-with-reality.html

**Takılmamak için ne yapılıyor (kaynaklardan)**
- Gerçekçi her videoda Studio'da yapay zekâ beyanını açmak (zararı yok, para kazanmayı etkilemiyor).
- Her videoya kendi katkınızı koymak: kendi uydurduğunuz karakter, her bölümde farklı hikâye ve sonuç. (özet)
  - https://www.medeo.app/blog/how-to-make-ai-cat-videos
- Kurgu metni (fiction) etiketi: Lead Stories'e göre kurt videosunu paylaşan kanal içeriğini "kurgu ve yapay zekâ" diye etiketlemişti. (özet)

---

## Bizim için 5 somut öneri

1. **Açılış "olay" olsun, "işkence" olmasın.** İlk saniyede hareketli bir tehlike anı gösterin (ör. kar kalkar, yavru kayar, anne kedi koşar). CLAUDE.md'deki kural bunu zaten istiyor. Ama acıyı uzatmayın ve "abartılı sıkıntı"ya kaçmayın: 2026 YPP kuralları "sıkıntıdaki hayvan → kurtarma" kalıbını açıkça hedef alıyor. Çaresizlik en fazla ilk 2–3 sn, sonra hikâye çözüme ilerlesin.
2. **Her bölümde farklı hikâye ve farklı sonuç.** Aynı ana karakter (bizim kedimiz) dizi olarak dönebilir; yardım sayfası buna izin veriyor. Ama durum ve sonuç her bölümde değişsin (kar, sel, kaybolma, yeni dost, komik son). Aynı kurtarma senaryosunu tekrarlamayın; başlıklar da birbirinin kopyası olmasın.
3. **Karakter kilidi:** Kedi için önden, yandan ve yüz yakın planlı bir karakter sayfası üretin, saklayın, hep aynı 2–3 referansı kullanın (Veo 3.1 en fazla 3, Seedance 9 kabul ediyor). Karakter tarifini harfi harfine aynı tutun. Her çekimi karakter sayfasıyla karşılaştırın.
4. **Modelin bozulduğu anları göstermeyin, kesin.** Ağızda yavru taşıma, kapı açma, insan elinin hayvana dokunması, iki-üç hayvanın üst üste binmesi riskli. Çekim başına bir hayvan ve bir hareket kullanın; taşıma anı yerine "önce / kesme / sonra" verin. İstemde tek kamera hareketi, "handheld, natural light, slight film grain" yazın. Ses için "Ambient noise:" ve "SFX: kitten meows" etiketlerini ayrı yazın.
5. **Her gerçekçi videoda Studio'da "Değiştirilmiş içerik = Evet" seçin, açıklamaya "yapay zekâ ile üretilmiş kurgu hikâye" yazın.** Bu erişimi ve geliri düşürmüyor; beyan etmemek ise YPP'den askıya alınma riski taşıyor. Bağış ya da "gerçek kurtarma" izlenimi veren hiçbir ifade kullanmayın.
