# Zack tarzı Shorts kalıbı (1 Aralık 2026; kanal sahibi: "bütün sistemi böyle yapacağız")

## ZORUNLU KURALLAR (1 Aralık akşamı veriyle güncellendi; kanal sahibi: "bir kere bulduk mu sistemimiz o şekilde olacak")
Kanıt: Instagram'da "Göz sapında parazit titriyor!" (şok edici gizli gerçek + büyük kapak yazısı) 1.276; Zack görüntülü, yazısız, bilinen bilgi (kedi dili) 120. Kazanan değişken görüntü tarzı değil, KONU + KAPAK YAZISI. Küçük kanal taraması (kanal/veri/kucuk_kanal_analizi_2026-12-01.md) aynı yönde.
1. **Konu:** şok edici, iğrendiren ya da tehlikeli bir gizli gerçek ("…yerse ne olur?", "…içinde ne oluyor?", parazit, zehir, hayvanın gizli silahı). Herkesin bildiği bilgi (kedi dili pürüzlü) seçilmez. **Konu seçimi kuralı (2 Ara, kanal sahibi: "bundan sonraki konuları buna göre seçelim"):** her konu `avlu-konu-avcisi` becerisiyle, izlenme + tıklanma olasılığına göre seçilir — ya viral olmuş (aynı konuda ≥ 2 video, küresel ≥ 1 M / Türkçe ≥ 100 B) ya da en az 3 viral sinyali gerekçelendirilmiş; tıklanma testinden geçmeyen konu üretilmez.
2. **Kapak yazısı (kanca) ZORUNLU:** ilk 1,6 sn, 3 kısa satır, 170 px, sert soru ya da iddia (ör. "ÇİKOLATA / KÖPEĞİ / ÖLDÜRÜR MÜ?", "GÖZ SAPINDA / PARAZİT / TİTRİYOR!"). Yazısız deneme yapılmaz.
3. **Süre 22–26 sn** (2 Ara, kanal sahibi onayı: izlenmeler ~1.100'de takılıyor; kısa video = yüksek izleme oranı + tekrar izleme). 6 cümle (en fazla 7), her cümle ≤ 10 kelime. 28 sn üstü teslim edilmez. Kene (34 sn) kontrol grubu: sonraki kısa videoyla karşılaştırılır.
3b. **Açılış (2 Ara verisi: kedi dili izlemeye devam %51,4 / kaydırıp geçti %48,6 — tavanın asıl nedeni açılış):** anlatıcı 0,15 sn'de başlar (zack stilinde video.py otomatik; eski 0,7 sn sessizlik kaldırıldı). İlk kare hareketli ve şok edici (yakın plan + belirgin hareket), kapak yazısı ilk karede okunur, ilk cümle kapağı tekrar etmez. Hedef: izlemeye devam ≥ %70.
3c. **Açılış beşlisi (2 Ara, kanal sahibi onayı; izlemeye devam %70+ hedefi):**
   1. **İlk kare = en şok kare:** videonun en çarpıcı görüntüsü (solucanlı kalp, şişmiş kene…) ilk çekimdir; hikâye sonra başa döner. Sakin/uyuyan açılış yok.
   2. **Kapak yazısı 2 satır, daha büyük:** ≤ 2 satır, satır başı ≤ 2 kelime, yarım saniyede okunur ("KALBİNDE / SOLUCAN!", "KENE SENİ / ISIRDI MI?"). Kaynaktaki çekince korunur (soru ya da "OLABİLİR").
   3. **İlk saniyede güçlü olay sesi:** c1 `sfx` t=0'da (kalp atışı, vızıltı, çatırtı), -16/-18 dB.
   4. **İlk klipte belirgin hareket:** ilk klip istemine "sudden fast motion in the first second (quick camera push-in / the animal flinches / the creature darts)" eklenir; yavaş açılış klibi kullanılmaz.
   5. **Merak boşluğu:** kapak sorar, ilk cümle cevabın yarısını verir, kalanını saklar ("Cevap evet, ama asıl tehlike başka."); saklanan kısım videoda mutlaka karşılanır.
   Otomatik olanlar (video.py / efekt_ekle.py): anlatıcı 0,15 sn'de başlar; ilk 0,4 sn %7 yakınlaşma vuruşu.
4. **Güvenlik cümlesi tek ve en kısa** ("Yediyse beklemeden veterinere götür."). Ayrıntılı uyarılar (evde yapılmayacaklar, miktar) açıklamaya ve sabit yoruma gider. Tamamen kaldırılmaz (izleyici güvenliği ve YouTube sağlık kuralları).
5. **Her sahnede olay sesi** (`sfx`): çiğneme, kırılma, kalp atışı, soluma, inleme… (sesler/efekt/freesound/, CC0).
6. **Kesme her 2–4 sn:** uzun cümlede 2 çekim; aynı klibin farklı aralıkları kullanılacaksa önce `python3 klip_bol.py <klasör>` (video.py önbellek hatası).
7. **Açıklama sonu ve sabit yorumda paylaşma çağrısı** ("… sahibi bir arkadaşına gönder").
8. Disk: Shorts kurgusu `_gecici` için ~4,5 GB ister; kurgudan sonra `_gecici` silinir.

Örnek ve referans: `hayvan-kanali/deneme-3d/k6-kedi-dili-zack` (Kedinin Dili Neden Zımpara Gibi?). Kanal sahibinin gönderdiği Zack D. Films karelerinden (karga sayıyor, tukana yapay gaga) çıkarıldı. Zack'in görsel dili örnek alınır; konusu, karakterleri, sahneleri ve şarkıları kopyalanmaz.

## Görüntü
- **Görünüm:** oyun ara sahnesi gibi gerçekçi 3D CGI (Unreal Engine 5 + Daz 3D karakterler). Pixar ya da çizgi film değil; gerçekçi oranlar, normal göz boyu, hafif "plastik" CGI ten.
- **gorseller.json:** üst düzeyde `"raw": true` (Flux 1.1 Pro Ultra raw kipi, Pixar'a kaymayı önler). Her görselde `"tohum": 777`.
  - Her istem şu açılışla başlar: `A video game cutscene screenshot rendered in Unreal Engine 5 with realistic Daz 3D characters: ...`
  - `stil`: `Seamless plain sky-blue studio backdrop, soft even light, slight bloom, slightly wide-angle lens, vertical frame. Realistic CGI, natural proportions, normal-sized eyes, not Pixar, not cartoon, not cute. No text...`
  - Ders: raw olmadan ve "3D CGI / Pixar-quality" kelimeleriyle Flux iki turda da Pixar'a kaydı.
- **Fon:** her videoda tek baskın renk. Düz, kesintisiz stüdyo fonu (gök mavisi) ya da tek renkli bir mekân (Zack'in mavi laboratuvarı gibi). Az eşya.
- **Karakter kartı:** her videoda bir insan (ör. genç adam, kısa koyu saç, hafif sakal, lacivert tişört, gri eşofman) ve bir hayvan. Tarif her istemde kelimesi kelimesine aynı. Saç rengi kayarsa Kontext ile yalnız saç düzeltilir (0,04 $). Kontext hareket ya da poz değiştiremez.
- **İnsan yüzü:** CGI karakterin yüzü görünür (gerçek kişi değil). Yüz tepkileri (gülme, şaşkınlık, eller yanakta) Zack'in imzasıdır.
- **Her cümlede 2 çekim:** olay ve tepki ya da yakın plan; `cekimler.json` → `"gorseller": [ {..., "klip": ...}, {..., "klip": ...} ]`. Cümle içinde süre eşit bölünür.
- **Sert kesme:** ilk cümle dışındaki her çekimde `"kesme": true`. Zack'te geçişler birbirine karışmaz.
- **Hareket:** her çekim Kling 2.5 Turbo Pro (`klipler.json` → `"model": "kling"`; 5 sn 0,35 $, 10 sn 0,70 $). Wan akıcı değil, kullanılmaz.
  - Uzun bir klip iki cümlede `kt` ile bölünebilir (ör. 10 sn klip: c1 `[0, 2.5]`, c6 `[6, 9]`).
  - Klip istemlerinin sonuna şu eklenir: `Smooth, fluid, natural motion, realistic movement, consistent anatomy throughout, the cat and the man keep exactly the same look, no morphing, no extra limbs or fingers, no text.`
- **Kesit ve 3D model sahneleri:** Zack'in imzası, ama Flux bunu dil kancası gibi ince yapılarda üç denemede de yapamadı (solucan ya da takma diş çıktı). Basit nesnelerde (iskelet, organ, alet) dene; iki denemede olmazsa makro yakın plan kullan.

## Ekran
- `"altyazi_stili": "zack"`: 1–3 kelimelik gruplar, hepsi beyaz, kalın siyah kontur, 132 px, `"altyazi_y": 0.70`. Renkli kelime vurgusu yok.
- **Kaldırılanlar:** üst yazı (`ust_yazi`) ve kanca kapağı (`kanca`) yok. Köşe karartması yok (zack stilinde otomatik kalkar).
- `"glitch": true`: cümle geçişlerinde 0,15 sn renk kayması ve gürültü (efekt_ekle.py; videoyu yeniden kodlar).

## Ses
- **Anlatıcı:** `"ses_adi": "Puck"`, uslup "Highly energetic viral animated science Shorts storyteller ... genuinely excited and amazed ... tiny suspense pause right before each surprising fact ... not shouting". Kanal sahibi "biraz daha heyecanlı" dedi ve onayladı.
- **Olay sesleri:** her cümlede `"sfx": [{"ad": "freesound/<ad>.mp3", "t": <cümle başına göre sn>, "db": -14, "sure": 2.0}]`. Dosyalar `hayvan-kanali/sesler/efekt/freesound/`; hepsi CC0, kaynak listesi `KAYNAK.md`.
  - Yeni ses Freesound API'sinden aranır (`license:"Creative Commons 0"` süzgeci, proxy anahtarı ekler) ve `cdn.freesound.org` önizlemesi indirilir.
- **Müzik:** konunun havasına göre. Zack de öyle yapıyor: sır ya da keşif hikâyesinde gerilim (`lyria_gerilim`), eğlenceli merak konusunda merak (`lyria_merak`), içi ısıtan hikâyede sakin müzik. Telifli şarkı yok.

## Metin
- **Anlatım:** hikâye gibi. Bir olayla başlar ("Kedin elini yaladığında zımpara gibi gelmesinin bir nedeni var."), sonra bilgi adım adım açılır, sonda tepki ya da espri gelir.
- **Kurallar sürer:** her iddia kaynakla eşlenir, bilgi kontrolü yapılır, 2× "sen" kullanılır, sonda yorum sorusu olur.

## Maliyet (Shorts başına, tarz oturduktan sonra)
- 6–7 görsel × 2 aday ≈ 0,8 $
- 10–12 Kling klibi (bazıları paylaşılan 10 sn klip) ≈ 3,5–4 $
- Kontext düzeltmeleri ≈ 0,1 $
- **Toplam ≈ 4,5–5 $.** Aralık tavanı 100 $ (3 Ara kararı, iki kanal ortak). Daha fazlası kanal sahibinin bütçe kararıdır.

## Denetim sırası
1. Senaryo, `metin_kontrol`, bilgi kontrolü ONAY.
2. Görseller → görsel denetçi KABUL. El ile hayvanın değdiği yerlerde kesit alınır: ten ve tüy "kaynaması" en sık hata.
3. Kling (klip.py KABUL olmadan para harcamaz) → 0,5 sn kare şeridiyle göz kontrolü.
4. Seslendirme, `video.py`, `efekt_ekle.py`, `onar.py` → BÜTÜN TESTLER GEÇTİ.
5. 1 saniyede bir kare sayfasıyla son göz kontrolü.

## Karakter tutarlılığı, grafikler, tempo (1 Aralık, z2 kalp kurdu)
- **Karakter kartı + nano-banana:** önce Flux raw ile tek karakter referansı (ör. Karamel: karamel tüy, beyaz göğüs lekesi, beyaz kuyruk ucu, sarkık kulak, kırmızı tasma + gümüş künye — ayırt edici küçük işaretler şart). Sonra her sahne `python3 nano.py <klasör> <ad> "<istem>" ref_karamel.jpg [ref_adam.jpg]` (google/nano-banana, ≈0,04 $). İstemin sonuna "Keep the dog exactly identical to the reference: …" eklenir. Kontext yalnız küçük düzeltme (saç, künye, yazı silme).
- **3D ekran grafikleri:** cümleye `"grafik": {"metin": "3–5 YIL", "renk": "krom|kirmizi|yesil|sari", "isaret": "onay|carpi", "y": 0.30, "olcek": 1.0, "sure": 99}`. Kırmızı zemin (kalp) üstünde sarı ya da krom kullan; yüz olan sahnede y 0,15 ve ölçek 0,7; grafik yalnız ilgili çekimde kalsın (`sure`).
- **Tempo:** zack stilinde cümle arası 0,2 sn, kuyruk 1,2 sn (video.py otomatik). Müzik `"muzik_db": -25`, olay sesleri -19/-22 dB.
- **Kling uydurmaları:** klip ortasında yeni hayvan/insan/nesne beliriyor (damar içinde köpek, kalbin yanında insanlar, sivrisinek topa dönüşüyor). Her klip 0,6 sn şeritle taranır, temiz aralık `kt` ile alınır; tekrar kullanımda `klip_bol.py`.
- **Kapak sahnesi:** gözler kapak yazısının altında kalsın (kz 1,25–1,3, ky 0). Açılışta karakterin parlak yakın planı + bir "ileriye atlama" şok karesi (ör. solucanlı kalp).

## Dersler (2 Aralık, z3 kene)
- **Süre ve onar.py:** onar.py sorunlu cümleleri yeniden okutunca okumalar uzayabilir (34 → 36 sn). Süre sınırdaysa: önce kısa ve hatasız okumayı seç (aynı cümleyi 3 kez okut, `rapor.json` hata 0 olan en kısasını tut), sonra onar yerine `video.py` + `efekt_ekle.py` + `son_kontrol.py` çalıştır.
- **Grafik yerleşimi:** yüz olan çekimde hiçbir y değeri boş kalmıyorsa grafiği kaldır (bilgi zaten seste ve altyazıda). Grafik ana nesneyi (kene) örtmesin; koyu zeminde krom okunmuyor → sarı.
- **Küçük hayvan anatomisi:** kene gibi küçük nesneler Kling'de böceğe dönebilir (çizgili gövde, 6 bacak). Kadraj yakınlaştırması (kz) kusuru büyütür; klip şeridinde ana nesneyi kırpıp büyüterek bacak say.
- **Ana nesne altyazının üstünde:** altyazı y 0,77; küçük nesne alt çeyrekteyse kz/ky ile yukarı al ya da başka çekim seç.
- **nano-banana güvenlik süzgeci:** "biting into skin, head buried", "barbed… embedded in skin tissue" gibi istemler engellenir; "sitting on the forearm", "3D educational anatomy model" ile geçer.

## Büyüme kuralları (2 Aralık, kanal sahibi onayı; kanal/buyume_fikirleri_2026-12-02.md)
- **Döngü sonu:** son cümle ilk cümleye anlamca bağlanır (ör. son: "…işte bu yüzden" → ilk: "Kene seni ısırdığında fark etmeyebilirsin."); son kare ile ilk kare görsel olarak yakın olsun. Video tekrar izlenir.
- **Açılışta "bekle" sözü:** ilk 2 cümleden birinde sonu merak ettiren ifade ("Sondaki en tehlikelisi."), sonda mutlaka karşılanır.
- **Kanal imzası:** her video Karamel'in aynı 1 sn'lik tepkisiyle biter (kafasını yana yatırıp kısa havlama; aynı klip/görsel tekrar kullanılabilir).
- **Karamel dizisi:** espri kapanışı Karamel'le; açıklamaya "#karamelinmaceralari"; uygun konularda "2. bölüm" kancası.
- **Sabit yorumda sonraki konu sorusu:** "Bir sonraki videoda neyi merak ediyorsun?" eklenir; cevaplar `avlu-konu-avcisi` listesine.
- **Instagram:** paylaşma çağrısı "… sahibi arkadaşını etiketle 👇".
- **Fikir 16–20 reddedildi (2 Ara):** cevabı sabit yorumda bırakma, bölümlü seri, haber yakalama, TikTok trend sesi, saat testi yok; soru videoda cevaplanır.
- **İlk cümle kapağı tekrar etmez (2 Ara IG verisi, kalp kurdu):** izleyicinin yarısı ~3. sn'de gidiyor; kapak "KALBİNDE SOLUCAN OLABİLİR!" derken ilk cümle de aynı şeyi söylüyordu. İlk cümle kapağın üstüne yeni bir şok ayrıntı ya da "bekle" sözü koyar.

## Dersler (2 Aralık, z4 karbonmonoksit — yeni kuralların ilk uygulaması)
- **Kapak sığması:** 2 satır kuralında her satır ≤ 10 harf olmalı; "ZEHİRLENİR MİSİN?" 3 satıra taştı → "SESSİZ / KATİL!". Kapak değişince başlık, ilk_kare ve c1 aynı turda yeniden okunur.
- **Kling son saniye morfu:** hayvan yüzü/kulağı klibin son 1–2 sn'sinde değişebiliyor (s7a: sarkık kulak → dik, tilki yüzü). Her klibin son karesi ilk karesiyle yan yana karşılaştırılır; imza/son kare için denetimden geçmiş DURAĞAN görsel (a/b yakınlaşma) güvenli.
- **Açılış hareketi:** kamera ilerleyen klipte hayvan kadrajdan çıkabiliyor; ilk çekim için hayvanın yerinde kalıp belirgin hareket ettiği klip seç (başını çevirme, irkilme). Durağan yakın plan açılış için zayıf.
- **Döngü ışığı:** son sahne ile ilk sahne aynı ışıkta (gece–gece) planlanır; gündüz son sahne döngüyü görsel olarak koparır.
- **Grafik süresi:** etiket yalnız ilgili çekimde kalsın (`sure`), sonraki çekime taşmasın (DEDEKTÖR fener sahnesine taştı).
- **Görünmez gaz:** metafor olarak gri gaz gösterilebilir, ama anlatı "görünmez/kokusuz" demeli (c1).

## Video modeli testi (3 Aralık) — Kling bitiş karesi
Aynı imza sahnesi (z4 s7a, Karamel kafa yatırma) dört yolla üretildi (`deneme-3d/test-video-modelleri/karsilastirma.mp4`):
1. Eski Kling (yalnız başlangıç karesi): 2. sn'de kulaklar dikleşip pembeleşiyor (morf) ve öyle kalıyor.
2. **Kling 2.5 Turbo Pro + bitiş karesi (`end_image` = başlangıç görseli): kulak hafif kalkıp geri iniyor, yüz korunuyor, son kare = ilk kare. Fiyat aynı (0,35 $/5 sn).**
3. Veo 3.1 Fast (başlangıç + son kare, 4 sn, 720p, sessiz): en canlı hareket (başını kaldırıp havlıyor), yüz ve kulak tutarlı; 51 sn'de hazır. Fiyat panelden teyit edilecek.
4. Seedance 2.0 (başlangıç + son kare, 5 sn, 720p, sessiz): doğal kafa yatırma, kulak ve yüz tutarlı. Fiyat panelden teyit edilecek.
**KALICI KURAL (kanal sahibi onayı, 3 Ara):** klip.py Kling kliplerinde bitiş karesini **varsayılan olarak** başlangıç görseliyle aynı verir (`end_image`); klipler.json'a bir şey yazmak gerekmez. İlerleyen eylemlerde (kapı kapanıyor, gaz yayılıyor) bitiş yok ya da istenen son durumun görseli (`"bitis": "<görsel adı>"`). Döngü sonu için son çekimin bitiş karesi = açılış görseli.
- **Kanıt (z5 fare, 3 Ara):** bitiş karesi kapatılan 5 klibin 5'inde de 1,2–2,4 sn'de uydurma köpek/insan belirdi; bitiş kareli 7 klip temiz. İlerleyen eylemde de bitiş karesi kapatılmaz: ya başlangıç görseli (hareket geri döner) ya da **istenen son durumun görseli** (ör. kızarmış akciğer) verilir; "yok" yalnız mecburen ve kısa `kt` ile.
- **Merak boşluğu (z5 metin editörü dersi):** kapak bir uyarıysa ("SAKIN SÜPÜRME!") c1 nedenin yalnız yarısını verir ve bir söz bırakır ("asıl tehlike sonda"); sürpriz ayrıntı (ör. "belirtiler haftalar sonra") sonda karşılanır. Altyazı gruplarında "ya da" gibi ikili kalıplar bölünmez.
- **Tutarlılık notu (z5 kalite kontrol):** sarı eldiven gibi tekrar eden nesnelerin rengi sahneden sahneye kayabiliyor; final/imza sahnesi diğerleriyle aynı ışık ve stil isteminden üretilsin (z5 s7a daha çizgi film çıktı).

## İlk kare kuralı (3 Aralık, kanal sahibi onayı — hedef izlemeye devam %70+)
- **Aydınlık ve kontrastlı ilk kare:** gece/karanlık sahneyle açılmaz; mecbursa senaryoya `"acilis_parlak": true` (efekt_ekle ilk 1,8 sn'yi aydınlatır). Kedi dili (aydınlık açılış) 1,1 B; karanlık açılışlar test ediliyor.
- **Göz teması:** ilk karede kameraya bakan bir göz (Karamel ya da adam) ya da çarpıcı nesne yakın planı; yüz kapak yazısının altında kalır (ilk çekimde göz y ≥ 0,32).
- **İlk cümle ≤ 6 kelime** ve cevabın yalnız yarısını verir (merak boşluğu).
- Uygulandı: kalp kurdu artık solucanlı kalple açılıyor; karbonmonoksit açılışı aydınlatıldı.

## Veri döngüsü ve "ikinci kanca" kuralı (3 Ara, Windsor YouTube verisi)
- Kanalın 9 Shorts'u konudan bağımsız 958–1.468 görüntülemede durdu (ilk deneme kitlesi); kalma oranı (engaged/views) %29–49. Tavanı kıran Shorts'larda tipik %60–70.
- Tutma eğrisi: büyük kopuş **5–13. saniye** (kanca bitip açıklama başlayınca). Göreli tutma bu aralıkta 0,15–0,46.
- KURAL: 2. cümle (2–4. sn) açıklama değil, **tehlikeyi tırmandıran en çarpıcı ikinci bilgi** olur ("Sert çekersen dilinin bir parçası direkte kalabilir"). "Çünkü…" açıklaması 3. cümleden sonra. Çözüm ve döngü sonda.
- KURAL: her video yayından 3 gün sonra Windsor'dan (youtube connector, account 124319) views, engaged_views, average_view_percentage ve audience_watch_ratio/relative_retention_performance çekilir; kopuş saniyesi cümleye eşlenir, bir sonraki videoda o nokta değiştirilir, sonuç kanal/veri/'ye yazılır. Ekran görüntüsü beklenmez.
- Veo 3.1 dersi (z7): kilitli başlangıç/bitiş karesine rağmen "dil direğe yapışık kalsın" kısıtını bozdu (dil 0,5–3 sn arası ayrıldı). Fiziksel temas gereken sahnede Kling + end_image.

## Teslim kuralı (3 Ara, kanal sahibi: "hiç hata yapma")
- Video kanal sahibine **onay zinciri bitmeden gönderilmez**: bilgi kontrol ONAY → görsel denetçi KABUL → son_kontrol GEÇTİ → kalite kontrol + metin editörü ONAY. Hız baskısı istisna değildir (z7'de zincir teslimden sonra tamamlandı — tekrarlanmayacak).
- Veri okuması takvimde: 9 Ara 10:07 (TR) kene ↔ karbonmonoksit A/B (Windsor). Her yeni yayından 3 gün sonra aynı okuma.

## Beluga katmanı (3 Ara, kanal sahibi: "kullandığı yöntemleri uygulayalım") — z6'dan itibaren ZORUNLU
Analiz: `hayvan-kanali/kanal/veri/beluga_analizi_2026-12-03.md`. Amaç: 5–13 sn kopuşunu kapatmak, genç kitleyi tutmak. Birebir taklit YOK (sohbet ekranı, kedi memesi, onların karakterleri kullanılmaz); yalnız tempo ve yapı.
1. **Ses yoğunluğu:** ilk 10 sn'de en az 6 ses olayı (5 Ara: 8'den 6'ya; Beluga ölçüsü uzun videodan, hapşırık tam sesle bile %59; her ses ekrandaki olaya bağlı, ölçülür); sonrasında her 1,5 sn'de en az 1 (geçiş fısıltısı + cümle `sfx`). Her cümleye en az 1 `sfx` (senaryo.json). Kütüphane: `sesler/efekt/freesound/` (plop, ding, boing, cizik, gerilim, yutkunma, havlama_kucuk, soru, dusus_duduk, deklansor, tiktak, hata, nefes_kesik, vurus_stinger, kayma + eskiler). Konuşmayı örtmesin: -16…-22 dB, kelime üstüne vurgu sesi değil kelime arasına.
2. **Görüntü değişimi ≤ 1,5 sn:** her cümlede en az 2 kadraj (a/b çekim ya da aynı klipte kz yakınlaştırma vuruşu); 25 sn videoda ≥ 16 görüntü değişimi.
3. **Karamel = komik tepki karakteri:** her videoda en az 2 kısa Karamel tepkisi (şaşkın kafa eğme + `soru`, korkup geri kaçma + `havlama_kucuk`, yutkunma + `yutkunma`). Adam = "bunu yapan saf karakter". Kişilikler: Karamel akıllı ve uyarıcı (ASLA kurban değil, acı çekmez); adam her videoda aceleci DEĞİL — 5 Ara politika kuralına bak (5 videonun en az 2'sinde kötü sonuç yaşamaz).
4. **Ters köşe son (punchline):** son cümleden sonra 1–1,5 sn sessiz espri karesi (Karamel'in tepkisi) + video başına dönen döngü; güvenlik cümlesi yine son cümlede kalır.
5. ~~Sabit iskelet~~ **5 Ara'da KALDIRILDI** (YouTube "aynı durum, aynı sonuç" politikası): iskelet artık 5 türden döner, aşağıdaki "Politika ve çeşitlilik" bölümüne bak. Tempo ve ses yapısı aynı kalabilir; hikâye şablonu aynı kalamaz.
6. **Kitlenin dünyası:** konu avcısındaki GENÇ KİTLE ŞARTI; mümkünse sahne gencin hayatından (okul, telefon, kulaklık, oyun gecesi, kamp).
7. **Binge köprüsü:** sabit yorumda ve açıklamanın ilk satırında bir sonraki/önceki Zack videosuna yönlendirme; Shorts "İlgili video" = aynı seriden bir video.
8. **Ölçüm:** son_kontrol sonrası `ses olayı sayısı (ilk 10 sn / toplam)` ve `görüntü değişimi sayısı` teslim notuna yazılır.

## İLK KARE KAPISI (4 Ara, zorunlu — hapşırık %31,2 dersi)
Hapşırık (Beluga sesleri tam, ilk kare = burnunu tutan adam) izlemeye devam %31,2; aynı kitlede dil–direk (ilk kare = dil direğe yapışık) %52,1. Ses yoğunluğu anlamsız ilk kareyi kurtarmaz.
**5 Ara teyidi (24–48 sa):** dil–direk izlemeye devam %71,3 (kanal rekoru), hapşırık %59,1. Erişimi hapşırık daha çok aldı (konu + Beluga), ama ilk saniye tutuşunu olay gösteren ilk kare kazandı. Kanal sahibi sordu: "ilk karede olay sürekli gözüksün mü?" → evet, her Zack Shorts'ta.
1. İlk kare = videonun EN ÇARPICI SONUCU (yapışık dil, solucanlı kalp, şişmiş boyun), asla hazırlık/sebep sahnesi (burnunu tutmak, süpürge tutmak, oda içi).
2. Yazı ve ses kapatılınca 0,5 sn'de "ne oluyor" anlaşılır; iki farklı anlama (ör. "kötü koku") açık değildir.
3. Aydınlık ve kontrastlı; karanlık/dumanlı açılış yok.
4. Güçlü duygu taşıyan İNSAN yüzü (dehşet, acı) ya da iğrenç/şaşırtıcı nesne yakın planı; Karamel karede olabilir ama yalnız şaşkın/uyarıcı, acı çeken değil (5 Ara politika kuralı).
5. Kapı: görsel denetçiye yazısız ilk kare gösterilir, "0,5 sn'de ne görüyorsun?" diye sorulur; cevap videonun konusunu söylemiyorsa RET. Bu kapı geçilmeden klip parası harcanmaz.
6. Konu seçimi: sonucu tek karede şok edici gösterilemeyen konu Zack Shorts olmaz.

## Politika ve çeşitlilik (5 Ara, ofis toplantısı — ZORUNLU)
Kaynak: `kanal/toplanti_2026-12-05_rakip.md`, `kanal/veri/rakip_analizi_zack_beluga_2026-12-05.md`, `kanal/veri/genel_buyume_arastirmasi_2026-12-05.md`.
Neden: YouTube para kazanma politikası (yardım 1311392, 5 Ara'da okundu) şunları para kazanılamaz sayıyor: "characters put in the same situation over and over again with the same outcome", "a series showing repetitive scenarios of animals in exaggerated distress or peril", "An AI 'doctor' providing ... health advice". Yaptırım sahibin BÜTÜN kanallarına uzanabilir (Zaman Kapsülü dahil). Kabul edilen: "the substance of each video should be materially varied", "using AI to visualize a unique character and narrative you invented".
1. **İskelet döner (5 tür):** uyarı ("Sakın …") / mit çürütme (doğru sanılan yanlış) / süreç (içeride ne oluyor) / iyi sonuç (doğru yapınca ne olur) / karaktersiz (yalnız hayvan ya da kesit). Art arda iki Shorts'ta aynı iskelet olmaz.
2. **Adamın sonucu değişir:** her 5 videonun en az 2'sinde adam kötü sonuç yaşamaz (doğru yapan o olur ya da hiç görünmez). Son espri karesi her videoda aynı poz olmaz (z9 ve z10'da ikisinde de "ellerini kaldıran adam" vardı).
3. **Karamel acı çekmez:** kan, gözyaşı, yatan/kıvranan hayvan yok; zararlı madde (çikolata, zehir) hayvanla aynı karede ağızda gösterilmez; Karamel uyarır, şaşırır, kaçar. Acıyı (gerekirse) insan karakter yaşar.
4. **Karakter doktor değildir:** karakterler tedavi/ilaç önermez, kesin hüküm vermez. Anlatıcı kaynaklı bilgiyi verir, kararı "hekime/veteriner hekime danış" ile bırakır. Ev tedavisi tarifi (ılık bez vb.) yerine "hekime git" tercih edilir.
5. **Üretim notu:** her yeni Shorts'un onay dosyasına tek satır: "Önceki iki videodan farkı: iskelet …, ara kanca …, adamın sonucu …, özü farklı olan şey …". Bu satır yoksa metin editörü RET verir.
6. **Doldurmalı seri şablonu yok** — İSTİSNA 07.12.2026: "Sakın …!" alt serisi (aşağıda "Rakip analizi kararları"). "Karamel … yerse?" gibi öteki tek kelimesi değişen şablonlar yine kullanılmaz.
7. ~~Adama ad verilmez~~ — DEĞİŞTİ 07.12.2026: adamın adı **Necmi** (kobay karakter, aşağıda). İzleyiciye yine "sen" diye hitap edilir. Görünümü sabit: `ref_adam` her görsel çağrısında verilir.

## Rakip yöntemleri (5 Ara, Zack D. Films analizi — ZORUNLU)
1. **Açıklamayı göster:** "çünkü" bölümü en çok 1 cümle ve ≤10 kelime; aynı çekimde iç kesit ya da makro yakın plan, hemen ardından görünür sonuç. Dil–direk bu bölümde (0:07–0:13) %100→%60 kaybetti.
2. **İç kesit çekimi:** Shorts başına 1 (en çok 2), mevcut bir çekimin yerine. Yazısız "3D educational anatomy model" tarzı, düz arka plan, önce durağan görsel + yavaş yakınlaşma. Yalnız basit, büyük nesneler (kıymık, iğne, kene başı); ince yapı (damar, dil) iki denemede olmazsa makro yakın plana dön. Görsel denetçi kesiti ayrıca KABUL eder.
3. **2. cümle kalıbı döner (3 tür):** yaygın yanlışı söyle ve "Ama" ile kır ("Eğer …-sen, çoğu kişi … Ama …") / sonucu söyle nedeni sakla / tehlikeyi tırmandır. Art arda iki videoda aynı kalıp olmaz.
4. **Ara kanca döner:** "Neden mi?" / "Asıl sorun şu:" / "Dur, bitmedi." Art arda aynısı olmaz. Ara kanca sonrası cümle yeni bilgi getirir.
5. **Konu kovası:** "insan eylemi + (ev hayvanı) + vücutta sonuç" en güçlü kova (Zack en iyi 100'ün %29'u vücut/tıp; Türkçe benzer kanallarda insan eylemli konular saf davranış bilgisinin katlarca üstünde). Her 5 Shorts'un en çok 2'si bu kovadan (çeşitlilik). Konu puanına "izleyici bir şey yapıyor mu?" +2.
6. **Süre:** 22–26 sn varsayılan; bir kez 32–38 sn "derin" Shorts denenir (ölçüt ortalama izlenme % ve izlenme dakikası).
7. **Başlık:** ≤60 karakter, kalıp "Boynunu Çıtlatırsan Ne Olur? 🤔"; 😱 art arda kullanılmaz; parantez etiketi yok.
8. **Sabit yorum:** konuya bağlı, tek kelimeyle cevaplanan evet/hayır sorusu; bağlantı yok (Shorts'ta tıklanmıyor).
9. **İlgili video = aynı vaat:** hayvan Shorts'u → ilgili hayvan belgeseli; insan sağlığı Shorts'u → aynı seriden bir Shorts (ya da aynı konuda uzun video). Shorts'ta tıklanan tek bağlantı budur.
10. **Maliyet hedefi ≈5 $:** 12 çekimin 4–5'i durağan görsel + yakınlaşma olabilir; ilk iki çekim ve en şok an her zaman Kling; iki durağan çekim üst üste gelmez; klip.py tek seferde çalışır (çakışma yasağı). İlk klip 0,6 sn şeritle kontrol edilmeden diğerleri üretilmez.
11. **Yayın sıklığı:** haftada 3 Zack Shorts. Sorun adet değil izlemeye devam; sıklık artışı ancak izlemeye devam düzelirse ve kanal sahibi bütçeyi onaylarsa.
12. **Test disiplini:** her videoda tek yeni değişken; 24 ve 72 saatte okunur; ±10 puandan küçük fark "kanıt yok"; aday kural eşiği 5–13 sn kaybı ≥15 puan azalır ve izlemeye devam ≥%60; kural olması için ikinci videoda tekrarlanır.

## Kanal sahibi onayları (5 Ara akşam — 4 kararın hepsi onaylandı)
1. Hakkında metni güncellendi (`kanal/kanal_aciklamasi.md` "GÜNCEL" bölümü); Studio'ya kanal sahibi yapıştırır.
2. **Sözlü yorum sorusu testi:** z11'de son cümle en büyük sonuç + güvenlik (≤10 kelime), sözlü yorum sorusu YOK; soru yalnız ekranda yazı ve sabit yorumda. z12 aynı kuralla (ikinci tekrar). Ölçüt: tekrar izleme (eğrinin başı), ort. izlenme %, son 3 sn tutma; z9/z10 kontrol grubu. Test bitene kadar öteki videolarda "sonda yorum sorusu" kuralı sürer.
3. **Yayın sıklığı:** haftada 3 Zack Shorts, video başı tavan ≈5 $ (maliyet kuralları yukarıda).
4. **z10 boyun:** ara kanca "Neden mi?" → "Asıl sorun şu:" (z9'la art arda aynı olmasın); sivilceden en az 3 gün sonra yayın. Son kare zaten z9'dan farklı (omuz çeviren adam + Karamel), yeni klip gerekmedi.

## Blender ile iç kesit (6 Ara, kanal sahibi onayı: "gerekince kullanalım")
- Ne zaman: iç kesit/makro çekimi nano-banana ile **iki denemede** olmazsa (şekil, sayı, yapı yanlış) ya da ekranda birebir doğru sayı/şema gerekiyorsa. Karamel ve adam her zaman yapay zekâ ile kalır.
- Nasıl: bulutta `python3 -m venv <scratchpad>/bpyenv && <scratchpad>/bpyenv/bin/pip install bpy` (Blender 5.3, ≈1 GB; download.blender.org kapalı, PyPI açık). Ekransız Cycles; 720×1280, 48 örnek ≈41 sn/kare → **durağan kare + video.py yakınlaşması**, hareketli çekim yok.
- Tarz: sade "3D eğitim modeli" kesiti (yazısız, jenerik), sahne ışığı ve renkleri Zack karelerine yakın. Görsel denetçiden yine KABUL alınır.
- Örnek betik ve notlar: `evdeki-makine` dalı → `evdeki-makine/araclar/blender/BLENDER.md`, `termos_deneme.py` (`git fetch origin evdeki-makine && git show origin/evdeki-makine:evdeki-makine/araclar/blender/BLENDER.md`).
- Maliyet 0 $; yalnız disk (≈1 GB) ve zaman. Kurmadan önce `df -h /` ≥ 6 GB.

## Rakip analizi kararları (07.12.2026 23:29, kanal sahibi: "kanal kuralına kaydet ve hepsini yapmaya başla") — ZORUNLU
Kaynak: "YouTube kanalları stratejisi" oturumu raporu (https://claude.ai/artifact/Rmf3pjLMoJ2gFneWqEWoMS), `kanal/oneriler.md` 7 Ara kaydı.
1. **Kobay karakter Necmi:** Zack'in deney karakteri gibi her şeyi deneyen saf ama sevimli adam; görünüm `ref_adam` (kısa koyu saç, hafif sakal, lacivert tişört, gri eşofman). Anlatıcı adını en çok bir kez söyler ("Necmi yine …"), ilk 3 sn'de değil (ilk cümle iddia kalır). Karamel akıllı uyarıcı, Necmi deneyen. Politika güvencesi sürer: her 5 videonun en az 2'sinde Necmi kötü sonuç yaşamaz (doğru yapan o olur ya da hiç görünmez); son poz her videoda farklı; Necmi doktor değil, tavsiye vermez. Rakip karakterin adı, görünüşü, sözleri kopyalanmaz.
2. **"Sakın …!" alt serisi:** yalnız **uyarı** iskeletindeki videolar "Sakın …!" başlığı/kancasıyla açılır ve "Sakın!" oynatma listesine girer. İskelet dönüşü sürer (art arda iki uyarı yok), bu yüzden seri en çok her 2 videoda 1. Her bölümün özü farklı olur (onay dosyasındaki "Önceki iki videodan farkı" satırı zorunlu).
   - Seri satırı (09.12.2026 14:15, kanal sahibi onayı): her Sakın! videosunun yükleme açıklamasının ilk satırı ve sabit yorumunun son satırı `📺 Sakın! serisinin tüm bölümleri: https://www.youtube.com/playlist?list=PLBs6tbr7KouY`. Videoda sözlü abone çağrısı yine yok. Ücretli tanıtım (Kitle büyütme) açılmaz.
3. **2. cümle "Çoğu kişi … Ama …":** uyarı ve mit çürütme iskeletinde varsayılan; "Neden mi?" ara kancası açıklamadan hemen önce (döngü kuralı sürer: art arda aynı ara kanca yok). "Çünkü" tek cümle + tek iç kesit (Rakip yöntemleri 1–2).
4. **10 videoda bir karne:** her 10 Zack Shorts'ta izlemeye devam, ort. izlenme %, 3 günlük görüntüleme tablosu (`kanal/veri/zack_karnesi.md`); Necmi'li ve Sakın'lı bölümler ayrıca işaretlenir.
5. **Sıklık merdiveni:** şimdi haftada 3 Zack (16:00). Son 6 Zack'in izlemeye devam ortalaması ≥%55 **ve** 3 günlük görüntüleme ortancası ≥1.500 olursa günde 1'e çıkılır (≈4,5 $ × 30 ≈ 135 $/ay; çıkmadan önce Replicate bakiyesi kontrol edilir ve kanal sahibine tutar söylenir).
6. **Aylık derleme:** her ay bir uzun Shorts derlemesi (büyüme fikri 2) — yeni üretim yok, izlenme saati.
7. **Karamel kanalı ertelendi:** Avlu "Sakın" serisi 3 günde istikrarlı 1.500+ görüntüleme almadan ayrı Karamel kanalı açılmaz.
8. **Beluga notu:** Beluga'da abone artışı 0 (format yoruluyor) → Beluga katmanı korunur ama tek başına büyütülmez; ses yoğunluğu ilk kareyi kurtarmaz.

## 90 günlük plan (08.12.2026 08:52, kanal sahibi strateji oturumunda onayladı; doc "4 Kanal: Alanında 1 Numara Planı")
- Sıklık: Aralık haftada 4 Shorts; Ocak'tan sonra günde 1 Shorts + ayda bir 8–10 dk Shorts derlemesi. (Önceki "haftada 3 + sıklık merdiveni" kuralının yerini alır; merdiven eşikleri artık takip eşiği olarak kalır.)
- Bütçe: Avlu ≈150 $/ay (video başına ≈5 $), toplam plan ≈215 $/ay, Replicate ortak hesap. Her harcamadan önce maliyet söylenip onay alınmaya devam.
- Karamel kedi kanalı: Avlu 1.000 aboneyi geçene kadar ertelendi; hazırlık dosyaları silinmez, arşivde kalır.
- Hedefler (8 Mart 2027): 5.000 abone, 28 günde 1 Mn izlenme. Ara taşlar: 15 Ara "Sakın …!" seri adı + kapak şablonu; 31 Ara haftada 4 düzeni + ilk derleme; 15 Oca 1.000 abone; 31 Oca günde 1 Shorts ve 28 günde 300 B; 28 Şub 700 B.
- Kalıp: ilk karede olay; 2. cümle "Çoğu kişi… Ama…"; "çünkü" tek cümle + tek iç kesit; başlık 5–6 kelime + tek emoji; her 5 videonun en çok 2'si aynı kalıp.
- Yayın saati: 08.12.2026 09:10 kanal sahibi kararı — yeni Shorts 18:00 (aynı saatte uzun video varsa 20:00); önceden planlananlar 16:00da kalır.
- Takip eşiği: 3 video üst üste izlemeye devam %45 altı → kalıp/ilk kare değişir; haftalık 28 günlük izlenme kilometre taşının %50 altındaysa kanal sahibine bildir.

## Rakip yöntemleri kontrol listesi — eksik kalan maddeler (08.12.2026 21:42, "YouTube kanalları stratejisi" oturumu; kanal sahibi 8 Ara: "rakiplerin en iyi videolarının yöntemlerini entegre edelim") — ZORUNLU
Listenin geri kalanı yukarıda zaten var (konu kovası, ilk kare kapısı, 2. cümle ve ara kanca dönüşü, "çünkü" tek cümle + iç kesit, süre, döngü, başlık, Sakın serisi + Necmi, 18:00–20:00). Yalnız eksikler:
1. **1. cümle izleyiciye:** c1 "sen" hitabıyla ya da izleyicinin yaptığı eylemle kurulur ("Köpeğin yaranı yalarsa…", "Suyu fazla ısıtırsan…"). "Bunu biliyor muydun?" türü açılış yok.
2. **Kapak kartı yok:** kanca yazısı ayrı bir kart/ekran değildir; olay ya da sonuç karesinin ÜSTÜNE biner (İlk kare kapısı).
3. **Tempo ölçüsü:** anlatım saniyede 2,2–2,9 kelime (son kontrol çıktısındaki kelime / süre ile metin editörü ölçer); her cümlede ekranda yeni bir aşama; kamera ya da nesne her 1–2 sn'de hareket eder (durağan çekim yakınlaşmalı, iki durağan üst üste yok).
4. **Kapanışta sözlü abone çağrısı yok;** video en büyük sonuçta/güvenlik cümlesinde kesilir, son kare ilk kareye döner.
5. **Başlık verisi:** "…rsa/…rsan Ne Olur?" kalıbı rakip kanal ortancasının ≈2,8 katı; düz "Neden/Nasıl" başlıklar ortancanın altında → başlık 5–6 kelime + sonda tek emoji, eylem + sonuç sorusu tercih edilir ("Ne olur" da 5 videoda en çok 2 kez, çeşitlilik kuralı).
6. **Kopya yok:** rakibin metni, karakteri, sahnesi, kurgusu birebir kullanılmaz; yalnız yöntem alınır. Her iddia kendi kaynağına dayanır (kaynak_eslesme.md).
Not (çakışma çözümü): "2. cümle Çoğu kişi… Ama…" ve "Neden mi?" varsayılan kalıplardır ama **art arda iki videoda aynısı kullanılmaz** (Politika ve çeşitlilik + 08.12.2026 z14 metin editörü RET'i). Süre: 18–31 sn izinli aralık, varsayılan 22–26 sn.
Denetim: senarist taslakta, metin editörü RET gerekçesi olarak, görsel denetçi ilk kare ve hareket maddeleri için bu bölümü kullanır.

## Rakip araç ve çizim teknikleri (08.12.2026 21:51, "YouTube kanalları stratejisi" oturumu; Zack'in araç listesi açıklanmamış, Blender + Mixamo + Character Creator tahmini doğrulanmamış)
Zaten var: her istemde ref_adam / ref_karamel referansı; ilk kare küçük resim gibi tasarlanıp image-to-video (Kling başlangıç + bitiş karesi); tek baskın fon + gerçekçi 3D stil bloğu; çekim geçişlerinde yumuşak whoosh (efekt_ekle.py); Freesound CC0.
Yeni:
1. **Yakın çekim stil eki:** yakın/makro çekim istemlerine sabit ek: `macro close-up, shallow depth of field, soft studio key light, hyper-realistic 3D render` (stil bloğuna ek, Pixar'a kaymayı önleyen "not Pixar, not cartoon" ifadesi kalır). Tek ana özne; arka plan sade.
2. **Karakter sayfası (ön, yan, 3/4):** ÜRETİLDİ (08.12.2026 22:08, kanal sahibi onayı, ≈0,30 $): `hayvan-kanali/deneme-3d/_karakter/gorseller/sayfa_karamel.jpg`, `sayfa_necmi.jpg`. Sıradaki videodan itibaren ref_karamel / ref_adam ile birlikte her görsel çağrısına referans verilir.
3. **Ses lisansı:** varsayılan CC0. CC-BY ses yalnız `sesler/efekt/freesound/KAYNAK.md`'ye yazar + lisans + bağlantı ile kaydedilip videonun açıklamasına atıf satırı eklenirse kullanılır.
Uygulanmayan: "her kesmeye efekt sesi" — kanal sahibi 28 Kasım'da cümle içi sert kesmelerdeki efektleri "rahatsız edici" bulduğu için yalnız cümle geçişlerinde yumuşak whoosh kalır.

## Veri döngüsü kararı (09.12.2026 10:10, Windsor tutma eğrisi; ayrıntı kanal/veri/tutma_egrisi_2026-12-09.md)
1. **3–8. saniye = ikinci, daha kötü sonuç (tırmanma).** Kancadan sonraki cümle mekanizma, sayı ya da bilgi vermez; ilk sonucun daha kötüsünü gösterir (dil–direk: "Sert çekersen dilinin bir parçası direkte kalabilir" → 3–7 sn kayıpsız). Hapşırık, fare ve karbonmonoksitte bu aralıkta "çünkü"/bilgi cümlesi geldi; her birinde 0,4–0,5 kayıp.
2. **"Çünkü" en erken 7. saniyede** başlar (mevcut "tek cümle ≤10 kelime + iç kesit" kuralı aynen kalır). "Neden mi?" sorusu da bu yüzden 7. sn'den önce gelmez.
3. **Beluga katmanı:** ilk saniyede ölçülebilir kazanç yok (3. sn eğrisi ve kalma Beluga'sız videolarla aynı). Kalıp korunur, ek maliyet ya da süre gerektiren parçaları zorunlu değil; öncelik 1. ve 2. maddede.
4. Denetim: metin editörü 2. cümleye bakar; mekanizma/sayıysa RET.

## Rakip döküm kuralları (10.12.2026 10:24, kanal sahibi onayı "Hepsini onaylıyorum"; ayrıntı kanal/veri/hapsirik_rakip_karsilastirma_2026-12-10.md)
1. **İlk kare = korkulan ya da şaşırtan sonuç.** Eylem değil sonucu göster (rakip: hapşırırken gözler yuvadan fırlıyor; bizim z8: yalnız burnu sıkan adam). Efsane konusunda abartılı efsane görüntüsü ilk karede olabilir, çözüm sonra gelir.
2. **Efsane konusunda ilk cümle tezat:** "…denir" / "…sanılır" kalıbıyla efsane söylenir, video gerçeği gösterip rahatlatıcı ya da şaşırtıcı cevapla biter (tehlike → çözüm eğrisi).
3. **Kelime kelime renkli altyazı:** altyazı konuşulan kelimeyle birlikte ilerler; kalın, siyah konturlu; o an söylenen kelime sarı vurgulu. Uygulama: senaryo.json `"kelime_vurgu": true` (video.py, z6 ve sonrası zorunlu).
4. **Son kare ilk kareye döner:** son çekimin bitiş karesi ilk karenin kadrajına/konusuna bağlanır (kusursuz döngü).

## Patlamanın sırları (10.12.2026 14:02, kanal sahibi doğrudan onayı "Evet, hepsini onaylıyorum"; strateji oturumu iletti) — ZORUNLU
1. İlk kare korkulan/şaşırtan sonucu gösterir, bilgi sonra (İLK KARE KAPISI ile aynı yönde).
2. İlk cümle tezat ya da efsane kurar ("Bu sevimli hayvan zehirli yılan avlıyor", "… denir").
3. Önce korku/tehlike, sonra çözüm: mini gerilim eğrisi.
4. Sahne ortalama 2,5–3,3 sn'de kesilir; her çekimde kamera hareketi (zoom, kaydırma, dönüş). Yapımcı cekimler.json'da çekim sürelerini buna göre böler.
5. Altyazı kelime kelime, kalın + kontur, konuşulan kelime sarı: senaryo.json'a `"kelime_vurgu": true` (video.py destekliyor).
6. Son kare ilk kareye bağlanır (döngü). Günlük hayattan soru varsa yalnız ekran yazısıyla. Ses kuralları aynen; 28 Kas "cümle içi kesme efekti yok" kararı sürer.
- Konu sırları: "ne olur?" + büyük tehlike/ölçek; çatışma ve hayatta kalma (kirpi–yılan, kedi–yılan); insan bedeni; duygu. Not (metin editörü, z16): "Ne Olur" başlık kalıbı art arda kullanılmaz.
- **Liste formatı denemesi:** 2 video (ör. "Kirpinin Bilmediğin 3 Sırrı"); her biri ≈5 $, konu ve harcama üretimden önce kanal sahibine ayrıca sorulur. Ölçüt: aynı haftanın Zack Shorts'larına göre izlemeye devam ve görüntüleme; iyi giderse devam.
- Bilgi kontrolü, HM ≥9 eşiği ve harcama onayı aynen geçerli. "Hapşırığını Tutma!" – Türler Alemi karşılaştırması: kanal/veri/hapsirik_rakip_karsilastirma_2026-12-10.md (aynı gün yapıldı).

- 12.12.2026 16:35 (kanca doktoru, boyun 8/10): Shorts'un ilk kelimeleri çekince olmaz ("Çok nadir de olsa…"). İddia önce, çekince cümlenin sonunda. İlk 0,5 sn'de kamera ya da özne hareket eder.
