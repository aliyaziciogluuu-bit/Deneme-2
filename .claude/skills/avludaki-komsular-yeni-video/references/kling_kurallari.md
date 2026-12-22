# Avludaki Komşular — Kling hayvan sahneleri için kurallar

Kurallara işlendi: 22.12.2026 23:24 (kanal sahibi onayı: "Evet ikisini de yap"). Bir sonraki yapay zekâ videosunda uygulanır.

Hazırlanma: 22.12.2026 23:21 (İstanbul)
Kapsam: Replicate `kwaivgi/kling-v2.5-turbo-pro`, metinden ya da görselden video, 5 sn ya da 10 sn klip, 9:16. Kanal: Türkçe, yüzsüz, duygusal, gerçekçi hayvan Shorts'u (25–30 sn).
Yöntem: 5 açık kaynak reponun rehber dosyaları yalnızca okundu. Hiçbir şey kurulmadı, hiçbir kod çalıştırılmadı.
İşaretler: **[doğrulandı]** = Replicate'in model şemasından (api.replicate.com/v1/models/kwaivgi/kling-v2.5-turbo-pro, sürüm tarihi 2026-11-10) okundu. **"rehbere göre"** = rehberin iddiası, bizde denenmedi. **[2.5'te olmayabilir]** = Kling 3.0'a ya da Kling uygulamasına özgü bir özellik.

---

## Önce: bizim son denemede (k7) ne ters gitti

| Belirti | Rehberin açıklaması | Kaynak |
|---|---|---|
| İstemler 87–99 kelimeydi ve sahnede 5–6 öğe vardı (kedi, köpek, kapı, paspas, kar, pencere ışığı) | 2.5 Turbo Pro için önerilen: **50–80 kelime, en fazla 3–4 ayrı öğe**. Rehbere göre bundan uzun istemler "eriyen" çıktı verir. | smixs/visual-skills · video/references/kling.md §2, §5 |
| Kedinin deseni ve rengi klipten klibe değişti | Tarifte ayırt edici işaret yoktu ("grey tabby, white paws" çok genel bir tarif). Modelin klipler arasında hafızası yok. Kimlik bloğu her klipte aynen tekrarlanmalı **ve** aynı görsel çapaya bağlanmalı. | visual-skills · universal-rules.md U7; jnMetaCode · templates/pet-lifetime-narrative.md |
| Işık "mavi akşam"dan "sıcak gün batımı"na kaydı | `R` satırında "natural evening light" yazıyordu, 1. klipte "cold blue light", 4. klipte "soft warm light from a window" ve saat de belirtilmemişti. Yani üç farklı ışık tarifi vardı. Rehbere göre ana ışık kaynağı ve yönü her klipte kelimesi kelimesine aynı yazılmalı. | visual-skills · fixes-and-skeletons.md §2 "Lighting drifts between clips" |
| `k7_koklama` istemi tek klipte 3 eylem istiyordu (köpek gelir, eğilir, kedi donar, burun değdirir) | Bir klipte bir ana eylem olmalı, yanına en fazla 1–2 küçük ikincil eylem eklenebilir. | OSideMedia/higgsfield-ai-prompt-skill · skills/higgsfield-prompt/SKILL.md "One Action Per Scene" |
| Pozitif istemde "photorealistic" geçiyordu | Rehbere göre bu bir "güçlendirici" kelime: modeli yapay görünüme iter. Yerine çekim aracını yaz (ör. "handheld phone video"). | visual-skills · image/references/de-slop.md §3–4 (görsel için yazılmış, video için uyarlandı) |

---

## A) Kling istem yapısı

1. **Sıra: özne → eylem → ortam → kamera → ışık → stil.** Kling 1.x–2.x için önerilen formül şu: *özne (ayrıntılı) + tek temiz eylem fiili + sahne (3–5 öğe) + kamera dili + ışık + atmosfer*. İstem etiket listesi gibi değil, akıcı cümlelerle yazılmalı. (kaynak: visual-skills · video/references/kling.md §4)
2. **Ağırlık başta.** Rehbere göre modeller ilk %30–40'lık kısma daha çok dikkat eder. Bu yüzden özne ve eylem başa, stil sona yazılır. (kaynak: visual-skills · universal-rules.md U2)
3. **Uzunluk.** Metinden videoda 50–80 kelime, en fazla 3–4 öğe. Görselden videoda 20–40 kelime yazılır ve yalnız hareket anlatılır. (kaynak: visual-skills · kling.md §5)
4. **Kısaltma sırası** (istem uzarsa en alttakinden başlayarak at): karakter sürekliliği > eylem > ışık > kamera > ses > yorum ve felsefe > fazla sıfat > yönetmen adları. (kaynak: visual-skills · fixes-and-skeletons.md §5)
5. **Tek eylem kuralı.** Her klipte 1 ana eylem olur, yanına en fazla 1–2 küçük ikincil eylem. Karmaşık bir anı ayrı kliplere bölüp kurguda birleştir. (kaynak: higgsfield · higgsfield-prompt/SKILL.md "One Action Per Scene")
6. **Hareket fiilleri somut olmalı.** Duygu adı yazma, bedeni yaz. "Sad kitten" yerine şunları kullan: *trembling, ears flatten, lifts its head, meows once, freezes, stretches its neck up, closes its eyes, leans into*. Bir duygu geçişi için 2–4 gözle görülür işaret yeterli; rehbere göre fazlası abartılı görünür. (kaynak: visual-skills · universal-rules.md U3)
7. **Sonucu yaz.** Rehbere göre eylemin fiziksel sonucunu yazmak işe yarar: "snowflakes settle on its fur", "the kitten's head tilts back under the lick". (kaynak: visual-skills · universal-rules.md U9 "consequence prompting")
8. **Son kareyi adlandır.** Her klip net bir son görüntüyle bitmeli ("Ends on …"). Son klip dışındaki kliplerde bu son kare, bir sonraki klibe geçiş karesidir. (kaynak: visual-skills · universal-rules.md U11)
9. **Klip başına bir kamera hareketi.** Durağan sahnede "camera fixed" ya da "locked static frame" yaz. Rehbere göre yazılmazsa kamera kendiliğinden kayar. (kaynak: visual-skills · universal-rules.md U5, kling.md §11)
10. **Yasak dolgu kelimeleri:** cinematic, epic, stunning, masterpiece, beautiful lighting, 4K, 8K, ultra-realistic, photorealistic. Rehbere göre bunlar ayrıntı eklemez, yer kaplar. (kaynak: visual-skills · README "Banned everywhere", de-slop.md §3; jnMetaCode · cheatsheet.md)
11. **Çelişki olmasın.** Bir istemde iki ayrı ışık ya da hem yakın hem geniş plan yazma. Rehbere göre model en güçlü sinyali izler, çelişki görüntü bozukluğu üretir. (kaynak: visual-skills · universal-rules.md U8)
12. **Negatif istem:**
    - Negatif alana "no X" yazılmaz, yalnız "X" yazılır ("no humans" değil "humans"). (kaynak: visual-skills · kling.md §6; jnMetaCode · templates/negative-prompts.md)
    - **Liste kısa tutulmalı.** Rehbere göre uzun negatif listeler hareketi ve ayrıntıyı azaltır. Kling'in negatif alanı genel "kalite" kelimeleri için değil, kararlılık hataları için kullanılmalı: ayak kayması, fazla uzuv, biçim değiştirme (morphing). (kaynak: visual-skills · kling.md §6; jnMetaCode · README model tablosu)
    - Pozitif istemde istemediğin şeyin adını hiç anma. Rehbere göre adı geçen şey, başında "no" olsa bile görüntüye çağrılır. (kaynak: higgsfield · skills/shared/negative-constraints.md "The words you write are the words you summon")
    - Rehbere göre Kling'in yasaklı kelime süzgeci, tek bir eşleşmede **istemin tamamını** reddeder ve zararsız beden ya da temas kelimelerine bile takılabilir. Bir istem reddedilirse önce kelimeleri yumuşat. (kaynak: jnMetaCode · README model tablosu)

**Bizim için önerilen kısa negatif liste (12 öğe):**
```
extra legs, extra tails, merged bodies, deformed paws, morphing, kitten changing color or markings, humans, text, watermark, cartoon, plastic fur, oversaturated colors
```
Kanal kırmızı çizgisi için `blood, wound` eklenebilir. Rehberin testine göre ("modelin kendiliğinden yaptığı bir hata değilse yasak yazma"; higgsfield · negative-constraints.md) bu sahnelerde gereksiz olabilir. Karar kanalın; denemede ikisi de karşılaştırılmalı.

**Örnek: "karda yavru kedi" (1. klip, metinden video). Eski istem 99 kelimeydi, bu 79 kelime:**
```
A tiny grey tabby kitten with a white chest, white front paws and a thin white stripe down its nose sits alone on a frayed doormat before a closed wooden door, trembling, snowflakes settling on its damp fur. It looks up at the door and meows once. Porch at blue winter dusk, one warm lamp glowing left of the door. Low eye-level close-up, camera fixed. Ends on the kitten's eyes on the door. Handheld phone video, muted natural colors.
```
Neyin değiştiği:
- Öğe sayısı 4'e indi: kedi, kapı ve paspas, kar, lamba.
- Tek eylem var: titrer, başını kaldırır, bir kez miyavlar.
- Kedinin 3 ayırt edici işareti eklendi.
- Tek bir ışık tarifi var ve diğer kliplerde de aynen kullanılacak.
- "photorealistic" çıkarıldı.
- Son kare adlandırıldı.

Not: 79 kelime, sınırın hemen altında. Daha da kısaltmak gerekirse önce "frayed" ve "damp" atılır.

**Örnek: 3. klip, görselden video (`start_image` = 1. klibin son karesi ya da onaylı referans görsel; 48 kelime, rehberin 20–40 hedefinin biraz üstünde):**
```
Preserve the kitten's markings and the dusk lamp light. A large golden retriever with a light-golden coat, darker ears and a plain red collar slowly lowers its head into frame from the right. The kitten freezes, ears forward. Camera fixed at the kitten's eye level. Snow keeps falling.
```
Köpek görselde olmadığı için tarifi yazıldı. Sonraki kliplerde köpek görselde olacağından tarif kısalır ve yalnız hareket yazılır.

---

## B) Duygu taşıyan kamera ve kurgu

1. **Göz hizası = hayvan hizası.** Kamera yere yakın ve hayvanın göz hizasında durur. Rehbere göre alçak açı güç, yüksek açı kırılganlık hissi verir. Yalnızlık planında hafif yüksek açı ve kedinin etrafında boş alan yalnızlığı anlatır. (kaynak: visual-skills · kling.md §3 "Angle carries emotion", dramaturgy.md §6 "Negative space … signals isolation")
2. **Kamera ancak bir şey değişince hareket eder.** Bu Fincher kuralıdır: "Ne değişti?" sorusunun cevabı yoksa kamera sabit kalır. Yavaş itme (slow push-in) ancak değme anında başlar. (kaynak: visual-skills · dramaturgy.md §7)
3. **Tepki çekimi.** Olaydan sonra bakan hayvanın yüzü gösterilir: köpek kadraja girince kedinin donup kulaklarını öne vermesi. Rehberin çekim işlevleri: *Establish, Pressure, Detail, Reaction, Shift, Impact, Aftermath, Exit*. (kaynak: visual-skills · dramaturgy.md §10 Layer 2)
4. **Her plan bir iş yapmalı.** Duygu değiştirmeli, eylemi ilerletmeli ya da baskıyı artırmalı. Bunların hiçbirini yapmayan "güzel" plan kurgudan atılır. (kaynak: visual-skills · dramaturgy.md §3)
5. **Murch'ün altılı kuralı.** Nerede kesileceğine karar verirken öncelik sırası: duygu > hikâye > ritim > göz takibi > ekran düzlemi > 3B mekân. Yalnız tempo için kesme yapılmaz. (kaynak: visual-skills · dramaturgy.md §4)
6. **Ritim merdiveni.** Planlar uzun, sonra daha kısa, sonra daha kısa olur; ardından bir duraklama ve en güçlü an gelir. Rehbere göre en güçlü andan önceki duraklama, kesmelerin hızından önemlidir. (kaynak: visual-skills · dramaturgy.md §10 Layer 3, §12)
7. **Her planda üç ayrıntı.** Bir ortam baskısı (kar, soğuk mavi ışık), bir beden mikro-hareketi (titreme, kulak) ve bir ses ya da görsel motif (kar taneleri, tek miyav). (kaynak: visual-skills · universal-rules.md §1, U12)
8. **Beş çapa.** Bir duygu, bir motif, bir nesne, bir kırılma anı ve bir son görüntü. (kaynak: visual-skills · dramaturgy.md §13)
9. **Sade son.** Patlama, ışık parlaması ya da müzik doruğu yok. Durağan bir son kare uzun tutulur. (kaynak: jnMetaCode · cheatsheet.md "Empty-ending", pet-lifetime-narrative.md)
10. **Klipleri birbirine hareket yönüyle bağla.** Bir klipte sağdan çıkan, bir sonraki klipte sağdan girer. Rehbere göre bu, durağan kareleri eşlemekten daha iyi bağlar. (kaynak: jnMetaCode · cases.md "Two clips don't connect")
11. **Ses kurguda eklenir.** Replicate'teki 2.5 Turbo Pro'da `generate_audio` parametresi "kullanılmıyor" olarak işaretli **[doğrulandı]**. Ses tasarımı (tek miyav, kar çıtırtısı, köpek nefesi) bu yüzden kurgu aşamasında yapılır. Rehbere göre her klip sınırında seste bir şey değişmeli; aynı döngü müziği izleyiciyi kaçırır. (kaynak: visual-skills · retention.md §6; Replicate şeması)

**25–30 sn, 5–6 klipli sahne planı şablonu.** Kling klibi 5 ya da 10 sn üretilir **[doğrulandı: duration ∈ {5,10}]**, kurguda kısaltılır.

| # | Süre (kurguda) | İşlev | Plan / kamera | Eylem (tek) | Üç ayrıntı | Son kare |
|---|---|---|---|---|---|---|
| 1 | 0–4 sn | Kanca: sorun ilk karede | Yakın, göz hizası, sabit | Kedi titrer, bir kez miyavlar | kar, titreme, tek miyav | Kedinin gözü kapıda |
| 2 | 4–8 sn | Baskı | Geniş, hafif yüksek açı, sabit; kedinin etrafı boş | Kar yağar, kedi büzülür | kapalı kapı, boş alan, kar | Küçük kedi büyük kapının önünde |
| 3 | 8–12 sn | Kırılma ve tepki | Yakın, sabit | Köpeğin başı sağdan kadraja girer, kedi donar | lamba ışığı, kulaklar öne, köpeğin soluğu | Kedi yukarı bakıyor |
| 4 | 12–17 sn | En güçlü an (öncesinde yarım saniye duraklama) | Çok yakın, değme anında yavaş itme | Burun buruna değerler | nefes buharı, kar, burun teması | İki burun birbirine değiyor |
| 5 | 17–22 sn | Sonrası | Yakın, sabit | Köpek kedinin başını bir kez yalar, kedi gözlerini kapar | yaş tüy, kapanan gözler, lamba | Kapalı gözler |
| 6 | 22–30 sn (10 sn'lik klip) | Çıkış ve son görüntü | Orta-geniş, kilitli sabit, uzun tut | İkisi uyur, yavaşça nefes alırlar | yağmaya devam eden kar, aynı lamba, aynı paspas | Lamba altında uyuyan ikili |

Bu kurgu için beş çapa:
- Duygu: yalnızlıktan güvene.
- Motif: kar taneleri.
- Nesne: paspas.
- Kırılma: köpeğin eğilmesi.
- Son görüntü: lamba altında uyuyan ikili.

---

## C) Karakter tutarlılığı

1. **Sabit karakter kartı.** Hayvanların tarifi her klipte istemin başına aynen kopyalanır. Kartta yalnız durağan görünüm bulunur. Hareket ve kamera ayrı cümlelerde yazılır. Rehbere göre görünüm ile hareket aynı cümlede karışınca kimlik kayar. (kaynak: visual-skills · universal-rules.md U7; higgsfield · higgsfield-prompt/SKILL.md "Identity vs. Motion Separation Rule")
   - KEDİ: `a tiny grey tabby kitten with a white chest, white front paws and a thin white stripe down its nose`
   - KÖPEK: `a large golden retriever with a light-golden coat, darker golden ears and a plain red collar`
   - IŞIK/SAAT: `blue winter dusk, light snow falling, one warm lamp glowing left of the door`
2. **Ayırt edici işaretler.** Her hayvanda en az 2–3 kolay görülen işaret olmalı. Rehberdeki evcil hayvan örneklerinde bu işaretler aynı zamanda "aynı hayvan" kilidi görevi görür (katlanan kulak ucu, aşınmış tasma vb.). Bizim kanal için yara ya da sakatlık gibi duran işaretler yerine renk ve desen işaretleri seçilmeli. (kaynak: jnMetaCode · templates/pet-lifetime-narrative.md "Why it's built this way", cheatsheet.md "≥2 imperfections")
3. **Negatif alana bir kayma satırı:** `kitten changing color or markings` (ve gerekirse `dog changing breed or color`). (kaynak: jnMetaCode · pet-lifetime-narrative.md, elderly-cat-companion.md)
4. **Işığı ve saati kilitle.** Renk tonu bütün kliplerde aynı kalır. Zaman ya da duygu değişimi renk filtresiyle değil, sahnedeki ışık kaynağıyla gösterilir (ör. lambanın kadraja girmesi). Rehbere göre yapay zekâ videosunun renk bit oranı düşük olduğu için kurguda renk düzeltmesi bantlaşma ve gürültü yapar; ton istemde sabitlenmeli. (kaynak: jnMetaCode · pet-lifetime-narrative.md §3, faq.md "Color grading?", cases.md)
5. **Önce görsel, sonra video.** Önce kedinin sahnedeki referans görseli üretilir (9:16, sade ve eşit ışıkta), ardından görselden video yapılır.
   - **[doğrulandı]** Replicate'te Kling 2.5 Turbo Pro'nun `start_image` (ilk kare) ve `end_image` (son kare) girdileri var. `image` eskimiş, yerine `start_image` kullanılıyor.
   - **Dikkat [doğrulandı]:** `start_image` verilince `aspect_ratio` yok sayılır. Bu yüzden başlangıç görseli zaten 9:16 olmalı.
   - **Dikkat [doğrulandı]:** `seed`, `cfg_scale` ve `mode` parametreleri "kullanılmıyor". Aynı sonucu tohumla sabitlemek mümkün değil.
   - Görselden videoda istem kısa tutulur (20–40 kelime). Görselde görüneni yeniden anlatma, yalnız neyin hareket ettiğini yaz ve "Preserve the kitten's markings and the dusk lamp light" gibi koruma ifadesi ekle. (kaynak: visual-skills · kling.md §10; higgsfield · higgsfield-prompt/SKILL.md "Image-to-Video")
6. **Kimlik ve sahne ayrı üretilebilir.** Kimlik bozulursa önce hayvan sade bir arka planda üretilir, sonra sahne düzenleme adımında eklenir. Rehbere göre her referans için en yakın pozdaki görsel seçilmeli ve istemde yalnız fark yazılmalı. Uzun stil tarifi referansla çatışır. (kaynak: GenielabsOpenSource/style-consistency-ai · character-consistency/SKILL.md, references/approach-2-references.md, approach-4-pipelines-routing.md; yalnız fikir alındı, metin kopyalanmadı)
7. **Son kareyi sonraki klibin başlangıcı yapmak.** Bir klibin son karesi kurguda çıkarılıp sonraki klibe `start_image` olarak verilir. Spark-video projesinin işleyişi de bu fikre dayanıyor: aynı zincirdeki klipler sırayla üretiliyor, önceki klibin son karesi sonrakinin ilk karesi oluyor. İstenirse `end_image` ile hedef kare (ör. burun teması) de verilebilir.
   - Rehberlerde bu zincirlemenin kaç klip sonra bozulduğuna dair bir veri yok. Bunu bizim denememiz göstermeli.
   - `start_image` ile `end_image`'ın birlikte kullanılması **doğrulanmalı**.
   - (kaynak: JohnKeating1997/spark-video · SKILL.md Step 6–7; yalnız fikir alındı)
8. **Önce ilk ve son klibi üret.** Kedinin görünümü ve ışık tonu bu iki klipte kilitlenir, ortadaki klipler sonra doldurulur. Rehbere göre evcil hayvan işlerinde en sık hata, dizinin ortasında hayvanın başka bir hayvana dönüşmesidir. (kaynak: jnMetaCode · pet-lifetime-narrative.md "Usage")
9. **Her klipten sonra kontrol listesi.** Klipleri değerlendirirken önce değişmemesi gerekenler kontrol edilir: desen, renk, bacak ve kuyruk sayısı, ışık. Bunlardan birini tutturamayan klip, ne kadar güzel olursa olsun elenir; kalanlar arasından en iyisi seçilir. Kayma her klipte aynı şekilde oluyorsa sorun istemdedir: bir seferde tek değişken değiştirilir. Kayma her seferinde farklıysa sorun şanstır: istem sabit tutulup yeniden üretilir. (kaynak: higgsfield · higgsfield-prompt/SKILL.md "Batch-and-Select", "The Iteration Rule"; Genielabs · character-consistency/SKILL.md "per-generation loop")
10. **Görsel kalitesiz ise hiç referans verme.** Rehbere göre model referansın tasarımını değil çizim tarzını taklit eder. Referans yalnız gerçekten fotoğraf gerçekliğinde ise kullanılır. (kaynak: jnMetaCode · cheatsheet.md, cases.md "Reference image leaks its art style")

---

## D) Gerçekçilik ve yapay görünümü azaltma

1. **Fazla bacak, kuyruk ya da birbirine kaynamış beden.** Rehbere göre iki özne çok yakın olduğunda ya da poz belirsizken model uzuv uydurur. İstemde "both bodies clearly separate, all four legs visible" gibi pozitif bir ifade kullan. Uyuma sahnesinde "kedi köpeğin ön patilerinin arasında" gibi iç içe pozlar yerine "kedi köpeğin göğsüne yaslanmış" gibi iki bedenin ayrı göründüğü bir poz seç. Negatif alana `extra legs, extra tails, merged bodies, deformed paws` yaz. (kaynak: higgsfield · skills/shared/negative-constraints.md "Body / Motion Artifacts"; visual-skills · kling.md §6)
2. **Kaygan ya da titrek hareket.** Çok eylem istemek salınım yapar; tek ana eylem yeterli. Hızlı hareket bozuluyorsa ağır çekim üretilip kurguda hızlandırılır. Rehbere göre model yavaş harekette biçimi daha iyi korur. Yalama ve yürüme için uygun. (kaynak: higgsfield · higgsfield-prompt/SKILL.md "Fast Motion Trick"; visual-skills · kling.md §11)
3. **Aşırı parlak ve doygun renk.** Pozitif istemde `muted natural colors` yaz, negatif alana `oversaturated colors, plastic fur` (gerekirse `glossy CG render`) ekle. Rehbere göre "ışıltı" ailesi kelimeler (HDR, bloom, glossy) görüntüyü yapay gösterir. (kaynak: jnMetaCode · templates/negative-prompts.md; visual-skills · de-slop.md §6)
4. **Kusurlar yerleriyle yazılsın.** "Gerçekçi" kelimesi yerine yeri belli küçük kusurlar yaz: "damp clumped fur on its back", "frayed doormat edge", "scuffed paint on the door". Rehbere göre kusursuzluk sahte durur. Bizim kanal için kusurlar kir ve yıpranma olmalı; yara ya da sakatlık olmamalı. (kaynak: jnMetaCode · README "Describe imperfections", cheatsheet.md; visual-skills · de-slop.md §5)
5. **Çekim aracını belirt.** "photorealistic" yerine "handheld phone video" yazılır. Rehbere göre çekim aracını adlandırmak dokuyu taşır. Not: Bu ilke rehberde fotoğraf için yazılmış, video için uyarlandı. (kaynak: visual-skills · de-slop.md §4)
6. **Tanecik ya da odak kaçırma kelimesini tek başına ekleme.** Rehbere göre bağlamsız bir "film grain" bütün kareyi yumuşatır. İçerik kusurlu olabilir ama görüntü keskin kalmalı. (kaynak: higgsfield · negative-constraints.md "Whole-Frame Degradation")
7. **Yeniden üretim normaldir.** Rehbere göre aynı istem iki kez farklı sonuç verir. Kolay planlar için birkaç deneme, zor hareketler için çok daha fazlası beklenir. Bütçe klip sayısının birkaç katına göre planlanmalı (rehberdeki sayılar başka bir projenin kendi bildirdiği değerler; bizde ölçülmedi). (kaynak: jnMetaCode · cheatsheet.md, faq.md)
8. **Renk düzeltmesini kurguya bırakma.** Ton istemde sabitlenir. Kurguda yalnız küçük ayarlar yapılır. (kaynak: jnMetaCode · cases.md "Color grade falls apart in post")

---

## E) Kanal kurallarıyla çelişen ya da alınmayan öneriler

| Öneri | Neden alınmadı | Kaynak |
|---|---|---|
| Bir köpeğin ömrü, sonunda boş tasma ve "boş yer" ile biten hikâye | Ölümü ima ediyor; "ölü hayvan yok" kuralının ruhuna aykırı | jnMetaCode · pet-lifetime-narrative.md |
| Yaşlı kadın ve kedi şablonu (insan yüzü, telefon ekranı, torun) | İnsan yüzü yok kuralı; ekranda yazı ve fotoğraf | jnMetaCode · elderly-cat-companion.md |
| Kusur olarak "çentikli kulak", "topallama", "savaş hasarı", "yara izi" | Yara ve sakatlık görüntüsü yok kuralı; yalnız kir ve yıpranma alınacak | jnMetaCode · elderly-cat-companion.md, README |
| Konuşan hayvan selfie vlogu | Gerçekçi değil, çizgi film ve eğlence tarzı | jnMetaCode · templates/animal-vlog.md (yalnız adı okundu) |
| Gerçek sinema kamerası ve film adları (IMAX, ARRICAM, Kodak 35mm) | Kanal kuralına aykırı değil ama bizim "telefon ve ev videosu" gerçekçiliğimizle çelişebilir; varsayılan olarak alınmadı, ayrıca denenebilir | jnMetaCode · README, cheatsheet.md |
| "Breath-like camera float" cümlesinin her isteme eklenmesi | Tek kamera hareketi kuralıyla birlikte değerlendirilmeli; durağan planlarda "camera fixed" tercih ediliyor; isteğe bağlı | jnMetaCode · cheatsheet.md |
| Kling 3.0 çoklu plan (tek üretimde 6 plan), yerleşik ses, dudak senkronu, `[Character A: …]` etiketleri, Elements 3.0 | **[2.5'te olmayabilir]**: Kling 3.0'a özgü; Replicate'teki 2.5 Turbo Pro şemasında yok | visual-skills · kling.md §3, §7 |
| Element Library ve "Bind Elements" (3–4 açıdan referans yükleme), Motion Brush, Motion Control | **[2.5'te olmayabilir]**: Kling uygulamasının özellikleri; Replicate şemasında karşılığı yok | visual-skills · kling.md §7–9 |
| `cfg_scale` ile istem bağlılığı ayarı; `seed` sabitleme | Replicate'teki bu modelde "kullanılmıyor" **[doğrulandı]** | visual-skills · kling.md §3; Genielabs · model-integration/references/replicate.md |
| Viral kapak şablonu (ok, büyük yazı, parlak renk) | Görüntüde yazı ve logo yok kuralı | visual-skills · image/references/characters.md |
| Yazı bindirme şablonları (alt yazı, konuşma balonu) | Görüntüde yazı yok kuralı | higgsfield · templates/text-overlays (yalnız adı okundu) |
| Higgsfield'e özgü Soul ID, Cinema Studio, hazır hareket ayarları | Bizim araç zincirimizde yok | higgsfield · README |
| LoRA eğitimi ve ince ayar | Gereğinden ağır; merdivenin son basamağı | Genielabs · character-consistency/SKILL.md |
| Spark-video'nun kurulum betikleri ve `bl` aracı | Kurulmadı; yalnız fikir (zincirleme ve görsel onay kapısı) alındı; lisans yok | spark-video · README, SKILL.md |
| Kavga, çarpışma ve dönüşüm negatif listeleri | Konu dışı | jnMetaCode · negative-prompts.md |
| Higgsfield'deki kabul oranları ve üretim karşılaştırma sayıları | Başka bir projenin iç verisi; bize aktarılamaz, yazılmadı | higgsfield · higgsfield-prompt/SKILL.md |

---

## F) Lisans ve atıf satırları

- **smixs/visual-skills (CC BY 4.0, atıf şart).** Bu belgedeki dramaturji, Kling sözdizimi ve evrensel kurallar bu kaynaktan uyarlandı. Belgede ya da bundan türeyen bir beceride şu satır korunmalı:
  *Serge Shima — [github.com/smixs/visual-skills](https://github.com/smixs/visual-skills)* (t.me/aimastersme · sergeshima.com · aimasters.me), CC BY 4.0, değiştirilerek uyarlandı.
- **jnMetaCode/ai-shortfilm-prompts (MIT, © 2026 jnMetaCode).** Şablon fikirleri ve negatif liste uyarlandı. Metin aynen alınırsa telif bildirimi korunur. Mx-Shell'in özgün istemleri (prompts/ klasörü) "tüm hakları saklı" olduğu için **kullanılmadı**.
- **GenielabsOpenSource/style-consistency-ai (PolyForm Noncommercial 1.0.0).** Ticari kullanım izinli değil; kanal gelir amaçlı olabileceği için **metin kopyalanmadı**, yalnız genel yöntem fikirleri alındı (en yakın referans, yalnız farkı yazma, iki aşamalı üretim). Bu fikirlerin kendisi lisansa bağlı ifade değil; yine de ayrıntılı uyarlama yapılacaksa lisans sahibine sorulmalı.
- **JohnKeating1997/spark-video (LICENSE dosyası yok: LICENSE, LICENSE.md, LICENSE.txt ve COPYING; main ve master dallarında 404).** Yalnız fikir alındı, metin kopyalanmadı.
- **OSideMedia/higgsfield-ai-prompt-skill (MIT, © 2026 O-Side Media).** Repo kendi THIRD_PARTY_NOTICES.md dosyasında bazı üçüncü taraf içerikleri geri çektiğini ve MIT'in o içeriği kapsamadığını söylüyor. Biz yalnız O-Side'ın kendi metinlerinden (tek eylem, kimlik ve hareketi ayırma, negatif kısıtlar, yineleme kuralı) fikir aldık. README'ye göre repo artık güncellenmiyor.
- **Replicate model şeması** (start_image, end_image, duration 5/10, en-boy oranı, kullanılmayan parametreler) 22.12.2026'da okundu. Sürüm tarihi 2026-11-10. Model güncellenirse yeniden kontrol edilmeli.
