# Avludaki Komşular: dış rehberlerden çıkan kurallar

Hazırlandı: 22.12.2026 23:02 · Kurallara işlendi: 22.12.2026 23:06 (kanal sahibi onayı: "Evet bulduklarının hepsinden işimize yarayanları ekle"). Çelişki bölümündeki iki karar (sabit yorumda tek çağrı, başlık değişikliği zamanı) kanal sahibine soruldu; cevap gelene kadar mevcut kural geçerli.

Kaynak kısaltmaları:
- **CY**: AgriciDaniel/claude-youtube (`skills/claude-youtube/references/*.md`, `sub-skills/*.md`)
- **YTA**: Jakeschincariol/youtube-agent-skill (`skills/yt-*/`)
- **IGA**: Jakeschincariol/instagram-agent-skill (`skills/ig-*/` ve README)
- **VH**: rediumvex/viral-hooks-skill (`hooks-database.md`)

Okuma notu: Sayıların hepsi rehberlerin kendi verdiği, üçüncü taraf çalışmalardan aktardığı rakamlardır (Focus Digital, Retention Rabbit, vidIQ vb.). Biz doğrulamadık; bu yüzden hepsi **"rehbere göre"** diye işaretli. Rehberler kendi aralarında da çelişiyor. Örneğin Shorts için "en iyi süre" bir yerde 15–30 sn, bir yerde 15–60 sn, bir yerde de "13 ya da 60 sn" olarak geçiyor. Bu sayılar karar için değil, karşılaştırma için kullanılmalı.

Burada yalnız mevcut kurallarımızda (dersler.md Melo bölümleri, baslik-kapak-lab, kanca-doktoru) **olmayan** maddeler var.

---

## A) Shorts algoritması ve ölçütler

1. **Akışta asıl ölçü "Görüntülenen / Kaydırılan" (Viewed vs Swiped Away).** Shorts akışında tıklama oranı neredeyse rol oynamıyor; video otomatik başladığı için izleyicinin kaydırıp kaydırmadığına bakılıyor. Rehbere göre %75 ve üstü iyi, %60'ın altı "açılışı hemen değiştir", %50'nin altı "kanca bozuk" sayılıyor. 48 saat raporunda bu oran ilk satıra yazılmalı. (kaynak: CY/shorts-playbook.md "Signal Hierarchy", "The 60% Rule")
2. **Ortalama izlenme oranı %100'ü geçerse video döngüye giriyor demektir** (izleyici baştan tekrar izliyor). Rehbere göre bu "viral kalite" işareti. 25–30 sn'lik Melo'larda %100'ü geçenleri ayrı işaretle; kalıbı onlardan çıkar. (kaynak: CY/shorts-playbook.md "Key Analytics")
3. **Sinyal sırası (rehbere göre):** 1) izlenme tamamlama, 2) döngü ya da tekrar izleme, 3) yorum ve paylaşım (beğeniden ağır), 4) Görüntülenen/Kaydırılan oranı. Tek tek eylemler içinde en güçlüsü **paylaşım**. Sabit yorumdaki "annene gönder" çağrısı bu yüzden beğeni çağrısından değerli. (kaynak: CY/shorts-playbook.md, CY/algorithm-guide.md "Satisfaction Signals")
4. **Eşikler (rehbere göre, doğrulanmadı):** tamamlama %70 ve üstü olunca "agresif tanıtım" başlıyormuş. Kanalın kendi ortalama izlenme oranını %15 ve üstü geçen video 2,3 kat daha fazla gösteriliyormuş. Pratik kullanım: her videonun izlenme oranını **kanalın kendi medyanıyla** karşılaştır; mutlak sayıya bakma. (kaynak: CY/shorts-playbook.md, CY/retention-scripting-guide.md "Algorithmic Promotion Thresholds")
5. **Mart 2025'ten beri her oynatma 1 izlenme sayılıyor, döngüler de ek izlenme yazıyor.** Rehbere göre bu toplamları yaklaşık %30 şişiriyor. Rakiple ya da eski videoyla karşılaştırırken mümkünse **"Etkileşimli görüntüleme" (engagedViews)** kullan. (kaynak: CY/shorts-playbook.md "View Counting", CY/analytics-guide.md)
6. **Tazelik:** rehbere göre Eylül 2025'ten beri 28–30 günden eski Shorts geri plana itiliyor. Bir Melo'nun başlığını ya da kapağını kurtarma işi ilk 4 haftada yapılmalı; daha sonra yapılan değişikliklerden az şey bekle. (kaynak: CY/shorts-playbook.md, CY/algorithm-guide.md "Algorithm Timeline")
7. **Bildirim sınırı:** rehbere göre aboneler 24 saatte en fazla 3 yükleme bildirimi alıyor. Günde 2 yayın (18:00 + 21:00) bu sınırın içinde kalıyor; 4. bir yayın eklenirse bildirimi gitmez. (kaynak: CY/algorithm-guide.md "Upload Cadence")
8. **Düzen sıklıktan önemli:** rehbere göre (vidIQ, 5,08 milyon kanal) düzenli takvim, aralıklı toplu yüklemeden iyi sonuç veriyor. Sabit 18:00/21:00 saatleri korunmalı; kaçan günü ertesi gün 3 videoyla telafi etme. (kaynak: CY/algorithm-guide.md)
9. **Başka platformun logosu ya da filigranı olan dosya yükleme.** Rehbere göre YouTube bunu bastırıyor. YouTube'a ve Instagram'a her zaman **temiz ana dosya** yüklenmeli; Instagram'dan indirilen kopya YouTube'a yüklenmemeli. (kaynak: CY/shorts-playbook.md "Repurposing")
10. **Müzik ve gelir payı (para kazanmaya geçince geçerli):** rehbere göre Shorts gelir havuzunda müzikli videonun payı bölünüyor (1 parça kullanılırsa yaklaşık yarısı). YPP'ye girmeden önce YouTube'un resmi sayfasından doğrulanmalı. Şimdilik kural değil, bilgi notu. (kaynak: CY/shorts-playbook.md "Monetisation")

## B) İlk 3 saniye kancası

**Temel kural:** Kanca iki ayrı cümleden oluşur. **Sesli cümle** yaklaşık 2 saniyede söylenir. **Ekran yazısı** 1. karede görünür, en fazla 5–6 kelimedir ve sesli cümleden **farklı, daha kısa ve daha sert** olur, çünkü yazı sesten önce okunur. (kaynak: IGA/skills/ig-reel/hooks.json "note", "rules")

**Kalıplar.** Hepsi üçüncü şahısla yazıldı ve duygusal hayvan formatına uyarlandı. Sayı, zaman ya da yer **yalnız görüntüde ya da belgelenmiş olayda gerçekse** kullanılır.

| # | Kalıp | Sesli cümle (örnek) | Ekran yazısı (örnek) | Kaynak |
|---|---|---|---|---|
| 1 | Somut yalnızlık (yer + süre) | "Bu yavru kedi karda tek başınaydı ve kimse durmuyordu." | KARDA TEK BAŞINA 🥺 | VH 081 "Specificity"; IGA README (ölçülen tek ayırt edici özellik: somutluk) |
| 2 | Olumsuzlama | "Hasta değil. Sadece annesini arıyor." | HASTA DEĞİL… | VH 071 "Not [common belief]" |
| 3 | Ortadan başlama | "…ve o andan sonra anne köpek yavrusunu bir daha bırakmadı." | BİR DAHA BIRAKMADI | IGA ig-reel #21 "Mid-Sentence Start"; VH 061 |
| 4 | Önce / sonra (görüntüyle) | "Bir ay önce yürüyemiyordu. Şimdi şuna bakın." | O ZAMAN / ŞİMDİ | IGA #13 "Before And After"; YTA hooks "the-before-after" |
| 5 | "Bakın" daveti (ayrıntıya) | "Annesi yalarken bu yavrunun gözlerine bakın." | GÖZLERİNE BAKIN 🥺 | IGA #18 "Cold Open Demo"; VH 055 "Is this you?" |
| 6 | Neden sorusu | "Bu köpek neden her akşam aynı kapının önünde bekliyor?" | NEDEN HEP BURADA? | VH 051/053; YTA "the-question" |
| 7 | İlk kez | "Bu köpek hayatında ilk kez bir yatağa uzandı." | İLK KEZ BİR YATAK | VH 067 (üçüncü şahsa çevrildi) |
| 8 | Gerçek sayı | "Bu kedi barınakta tam dört yıl sahiplenilmeyi bekledi." | 4 YIL BEKLEDİ | YTA "the-statistic"; IGA #23 (yalnız kaynaklı sayı) |
| 9 | Ayrılmaz ikili | "Bir kedi ve bir ördek. Kimse bu ikisini ayıramıyor." | AYIRAMIYORLAR | YTA "the-comparison"; IGA #17 (çatışmasız uyarlama) |
| 10 | Duyguya sesleniş | "Birini hiç çok özlediyseniz, bu köpeği izleyin." | ÖZLEMEK BÖYLE BİR ŞEY | VH 040 "If you've ever felt…"; IGA #10 |
| 11 | Bakış açısı (POV) | "Barınakta kimsenin seçmediği köpek olduğunuzu düşünün." | KİMSE SEÇMEDİ | VH 068 "POV" |
| 12 | Kimsenin görmediği an | "Kapı kapanınca anne kedi bakın ne yaptı." | KAPI KAPANINCA… | IGA #3 "Nobody Tells You"; VH 001 (uyarlama) |
| 13 | Son şans / kısıt (yalnız gerçekse) | "Bu yavrunun annesini bulmak için yalnızca bir gecesi vardı." | TEK BİR GECE | YTA "the-clock"; VH 061 |
| 14 | Küçük beden, büyük iş | "Bu minik kedi, kardeşini sırtında taşıdı." | KARDEŞİNİ TAŞIDI | YTA "the-superlative" (somut iş göstererek) |

**Kalıp seçimi:** İki aday yazılacaksa ikisini **farklı kategorilerden** seç: biri kaydırmayı durduran (olumsuzlama, somutluk, soru), biri izleyiciyi tutan (ortadan başlama, duygu, POV). (kaynak: VH/hooks-database.md "Workflow tip")

**Kancayı öldüren hatalar** (kanca-doktoru'nda olmayanlar):
- **Selam, kanal adı ya da tanıtım:** "Merhaba…", "Avludaki Komşular'da bugün…". Video, normalde 6. saniyede gelecek cümleyle başlamalı. (kaynak: CY/retention-scripting-guide.md "Never open with"; IGA ig-reel "Cut the intro")
- **Hazırlık cümlesi:** "Size bir hikâye anlatacağım…", "Bu hikâye çok duygusal." Ortadan başla. (kaynak: CY/sub-skills/hook.md "in medias res"; VH 070 kalıbının tersi)
- **Bir kancada iki vaat:** "Hem kurtarıldı hem de bir arkadaş buldu." Tek vaat. (kaynak: YTA/yt-script/hooks.json "One idea")
- **Bulanık sıfat:** "inanılmaz", "çok tatlı", "duygulandıran bir an". Yerine somut ayrıntı: kar, üç gün, kör göz. IGA'nın kendi ölçümünde vurucu kancayı zayıftan ayıran tek özellik somutluk çıkmış. (kaynak: IGA README "What I actually measured"; YTA hooks "Specific beats big")
- **Her kanala uyan kanca:** Cümle başka bir hayvan kanalında da aynen kullanılabiliyorsa o videonun kancası değildir; videoya özel ayrıntı ekle. (kaynak: IGA/ig-reel/hooks.json "rules")
- **Ekran yazısının sesli cümlenin aynısı olması:** İki kanca yeri boşa gider. (kaynak: IGA hooks.json "rules")
- **Uydurma sayı ya da sahte aciliyet:** "Son 1 saati kalmıştı" gerçek değilse bir sonraki kancaya da güven kalmaz. Görüntüdeki zaman ile anlatılan zaman tutmalı. (kaynak: YTA hooks "the-deadline", "the-clock"; IGA #19 "trap")
- **Vaadin geç karşılanması:** Kancanın söz verdiği şeyin ilk parçası (biri fark etti, yavru annesini gördü) **videonun yarısından önce** ekranda görünmeli. Ortadan başlama kalıbında (#3) eksik kalan arka plan en geç 8. saniyede verilmeli. (kaynak: IGA hooks.json "Deliver it before the halfway mark", #21 "trap")
- **Puanlama aracına güvenip izleyici verisini atlamak:** IGA'nın kanca puanlayıcısı kötü kancayı iyi yakalıyor (AUC 0,83), ama aynı kanalın iki iyi kancasından hangisinin tutacağını bilemiyor (AUC 0,56, yazı tura düzeyi). Puanlama yalnız zayıfı elemek için kullanılmalı; kararı gerçek izleyici grafiği verir. (kaynak: IGA README "What I actually measured")

## C) Anlatım temposu ve tutma

1. **4 saniyeyi geçen tek çekim olmasın.** Kesme, yakınlaşma, ikon ya da altyazı rengi değişimi gibi bir değişim gelmeli. Rehbere göre Shorts'ta her 2–3 sn'de bir görsel değişim öneriliyor; IGA'nın zamanlama aracı 4 sn'yi aşan her bölümü işaretliyor. "Yavaş tempo duygu taşır" kuralımızla çelişmez: kamera yavaş kalabilir, ama çerçevede bir şey değişmeli. (kaynak: CY/retention-scripting-guide.md "Pattern Interrupts"; IGA/ig-reel SKILL.md "Time it")
2. **Duygu doruğundan hemen önce kısa bir duraklama** koy (yaklaşık 0,5–0,8 sn sessizlik ya da yalnız müzik). Örnek: anne ile yavrunun kavuştuğu karenin hemen öncesi. Rehberde hikâye anlatımı için "Strategic Pauses" deseni olarak geçiyor. Süre bizim önerimiz, rehberde sayı yok. (kaynak: CY/retention-scripting-guide.md "Energy Patterns")
3. **Enerji eğrisi "yavaşlayarak bitiş" (Gradual Slowdown):** güçlü açılış, sona doğru sakinleşen anlatım. Rehbere göre kısa ve etkili içerikte en iyi desen; sıcak mutlu son yapımıza uyuyor. (kaynak: CY/retention-scripting-guide.md "Energy Patterns")
4. **Ölü an listesi:** sabit çekimde yeni bilgi vermeyen cümle, aynı duyguyu ikinci kez söyleyen cümle ("çok üzgündü… gerçekten çok üzgündü"), kavuşmadan sonra uzayan kapanış görüntüsü. Bunlar kurgu aşamasında **kesilerek** düzeltilir, cümle yeniden yazılarak değil. (kaynak: YTA/yt-retention SKILL.md "SLIDE … The fix is cutting, not rewriting"; CY "Ruthless Pacing")
5. **Döngü sözcüğü:** Sabit kapanış cümlesinden ("Ekrana çift tıkladığınızdaysa bir pati çıkar.") hemen önceki cümle, **kancadaki bir kelimeyi tekrar etmeli** (ör. kanca "karda tek başınaydı", sondan bir önceki cümle "artık karda tek başına değil"). Tekrar izlemede baş ile son birbirine bağlanır. (kaynak: IGA/ig-reel SKILL.md "THE LOOP: echo one word from the hook"; CY/sub-skills/shorts.md "Loop setup")
6. **Grafikteki yükselen tepeler, tekrar izlenen anlardır.** Hangi sahnede tepe çıktığını not et ve sonraki videolarda o tür anı (ör. yavrunun ilk adımı) bilerek koy. (kaynak: CY/retention-scripting-guide.md "Retention Graph Diagnosis: Spikes/bumps")
7. **Grafik okumada tek düzeltme kuralı:** En büyük tek kaybı bul ve bir değişiklik öner, beş değil. İlk 3 saniyede kayıp düşük ve grafiğin ortası düzse video iyidir; sorun paketlemededir (başlık ya da ilk kare). (kaynak: YTA/yt-retention SKILL.md "What to hand back")
8. **Ekran yazısı güvenli alanı (1080×1920):** yazı üstte y=230'un üstüne ve altta y=1440'ın altına taşmamalı; sağdan 230 piksel boş kalmalı. Kanca yazısı hiçbir zaman alt bölgeye konmaz, çünkü orayı açıklama kapatıyor. Bu, kanca-doktoru'ndaki "alt %20 + sağ şerit" kuralını hem üstü de kapsayacak hem de daha sıkı biçimde netleştiriyor. (kaynak: IGA/ig-reel SKILL.md "On-screen text is a separate script")

## D) Başlık ile kapak/ilk kare birlikte

1. **Telefonda görünen yaklaşık 40 karakter.** Rehbere göre mobil akış başlığı ~40 karakterde, masaüstü ~60 karakterde kesiyor. **Duygu kelimesi ve hayvan ilk 40 karakterde** olmalı; emoji ve #shorts sona gider. Kendi örneğimiz: "Annesi Yalarken Bu Yavrunun Gözlerine Bakın" 43 karakter, yani telefonda "Bakın" kesilebilir. Seçenek: "Bu Yavrunun Gözlerine Bakın 🥺 Annesi Yalarken…". (kaynak: YTA/yt-package SKILL.md "60 … 40"; CY/shorts-playbook.md "~40 characters visible")
2. **Üç yüzey, üç farklı söz, tek vaat:** başlık, ilk kare ekran yazısı ve ilk sesli cümle aynı kelimeleri tekrar etmemeli. Kapak–başlık kuralımız vardı; **ilk sesli cümle de** bu teste girmeli. (kaynak: YTA/yt-package "ONE unit"; IGA hooks.json "Write the spoken line and the on-screen line separately")
3. **Belirsizlik testi:** Başlıkta en az bir somut öğe olmalı: bir sayı, bir yer ya da görünen bir ayrıntı ("karda", "barınakta 4 yıl", "tek gözüyle"). Rehbere göre her sıfattan güçlü. Yalnız sıfat taşıyan başlık ("Çok Duygusal Bir An 🥺") elenir. (kaynak: YTA/yt-package SKILL.md "A number, a name or a date beats every adjective")
4. **En fazla 2 kelime tamamen büyük harf** (başlıkta). Fazlası spam gibi okunuyor. (kaynak: YTA/yt-package SKILL.md)
5. **Vaat görüntüde karşılanmalı.** Rehbere göre YouTube (Gemini) başlık ve kapaktaki iddiayı videonun içeriğiyle karşılaştırıyor ve tutmayanı bastırıyor. Başlıktaki her iddia ("annesini buldu") videoda **görünmeli**; temsilî hikâyede yapay zekâ sahnesi beyanı açık kalmalı. (kaynak: CY/thumbnail-ctr-guide.md "Clickbait suppression is now AI-enforced"; CY/seo-playbook.md)
6. **Shorts aramada da çıkıyor.** Rehbere göre YouTube aramasında ve Google mobilde görünüyor. Bu yüzden başlıkta ya da anlatımda insanların arayacağı bir öbek **doğal biçimde** geçmeli ("anne kedi", "sokak köpeği", "yavru kedi kurtarma"). Anlatıcı bu öbeği **sesli de söylemeli**, çünkü rehbere göre YouTube sesi yazıya döküp arama sinyali olarak kullanıyor. (kaynak: CY/shorts-playbook.md "SEO & Discovery"; CY/seo-playbook.md "Say target keywords naturally")
7. **YouTube açıklamasının ilk ~125 karakteri** önizlemede görünüyor (rehbere göre). İlk satıra hikâyenin tek cümlesi ve arama öbeği konmalı. Etiket 1–5 tane; ilk 3'ü başlığın üstünde çıkıyor; 15'i geçerse hepsi yok sayılıyor. (kaynak: CY/shorts-playbook.md; CY/seo-playbook.md "Hashtags")

## E) Instagram Reels açıklaması

1. **Akışta yalnız ilk ~125 karakter görünüyor**, gerisi "…devamı"nın arkasında kalıyor. Görünen kısım cümle ortasında kesilmemeli; 125 karakteri sayarak yaz. (kaynak: IGA/ig-caption SKILL.md; IGA README "WHAT THE FEED SHOWS")
2. **Bizim Reels "A işi":** kancayı video zaten yapıyor. Açıklama ikinci bir kanca değil. İlk satırın görevi **tek çağrıyı ve onu anlamlı kılan bağlamı** vermek. Örnek: "Annesinden ayrılan bu yavru için tek bir şey yapabilirsiniz: bu videoyu annenize gönderin." (kaynak: IGA/ig-caption "Job A")
3. **İlk karakter emoji, etiket ya da selam olmamalı.** (kaynak: IGA/ig-caption "The shape")
4. **Tek çağrı.** İki çağrı, hiç çağrı olmamakla aynı sonucu veriyor. Önerimiz: **"gönder"**. Rehbere göre "gönderme" ve "kaydetme" erişimi en çok artıran iki eylem; "etiketle" ikinci çağrı olarak eklenmemeli. (kaynak: IGA/ig-caption "One ask"; IGA/ig-reel/hooks.json #9 "best_for: Saves and sends")
5. **Arama kelimeleri etiketten önemli.** Rehbere göre Instagram araması açıklama metnini okuyor. Gövdeye 2–3 arama öbeği **normal cümle içinde** konmalı ("anne kedi yavrusunu yalıyor", "sokak köpeği kurtarma"); etiket yığını yerine bu tercih edilmeli. (kaynak: IGA/ig-caption "Search terms matter more than hashtags now")
6. **En fazla 5 etiket**, en altta, konu etiketi olarak. Rehbere göre Instagram 18.12.2025'te etiket sınırını 5'e indirdi. #viral, #fyp, #keşfet, #explorepage hiçbir şey anlatmadığı için kullanılmaz. (kaynak: IGA/ig-caption "Hashtags, honestly")
7. **Açıklamaya bağlantı konmaz** (tıklanmıyor). Gerekirse bağlantı profile ya da ilk yoruma gider. (kaynak: IGA/ig-caption "No link in the caption")
8. **Emoji noktalama yerine kullanılır, süs olarak değil:** 100 karakterde en fazla 4. (kaynak: IGA/ig-caption "Rules")
9. **Uzunluk:** sınır 2.200 karakter ama gerekmiyor. Görünen 125 karakter + 2–4 kısa paragraf yeterli. (kaynak: IGA/ig-caption "The shape")
10. **Sabit yorum (Instagram):** açıklamadaki çağrıyı tekrar etmez. Soru + aynı tek çağrı yeterli. (kaynak: IGA/ig-caption "Write the first comment separately"; uyarlama)

## F) Yorum yönetimi

1. **Önce ayıkla, sonra yaz.** Yorumları dört öbeğe ayır ve her öbekte kaç yorum olduğunu yaz: **Soru**, **Düzeltme**, **Övgü**, **Trol/yem**. (kaynak: YTA/yt-comment SKILL.md "Triage first")
2. **Cevap sırası:** önce sorular (tekrar edenler sonraki videoların konusu, not al), sonra düzeltmeler, sonra birkaç övgü. Trol/yem yorumlara **cevap yok**, laf sokma cevabı hiç yazılmaz. (kaynak: YTA/yt-comment)
3. **Düzeltme yorumu ("bu kurgu", "bu gerçek değil"):** haklıysa açıkça kabul et ve teşekkür et (ör. "Evet, temsilî hikâye; açıklamada yazıyor, teşekkürler"). Doğrulayamadığın bir bilgi üzerine tartışma. (kaynak: YTA/yt-comment "Corrections")
4. **Cevap 30 kelimeyi geçmesin**; sorunun cevabı ilk cümlede verilsin. Herkese aynı "teşekkürler 🥰" cevabını yazma, makine işi gibi görünür; yorumdan somut bir ayrıntı al. **Söz verilmemiş videoyu vaat etme** ("Yakında bunun videosunu yaparız" deme). (kaynak: YTA/yt-comment "Writing the reply")
5. **Kalp cömertçe verilir.** Maliyeti yok ve herkes görüyor. (kaynak: YTA/yt-comment "The heart and the pin")
6. **Sabitleme ölçütü:** en güzel yorum değil, **en çok kişinin sorduğu soru**. Kendi sabit yorumumuzu koruyacağız (kanal sahibi kararı). Aynı soru çok tekrar ederse ("gerçek mi?", "şimdi nasıl?") cevabı **kendi sabit yorumumuzun metnine ekle**; sabit yorumu değiştirme. Bu bir uyarlamadır. (kaynak: YTA/yt-comment)
7. **İlk saatler:** Rehbere göre yorumlara yayından sonraki ilk 2 saatte cevap vermek erişimi artırıyor. Rehberdeki eşik 50+ yorum ve %15–20 artış; bizim yorum sayımız bu eşiğin altında olduğu için sayıyı değil alışkanlığı al. Uygulama: 18:00 ve 21:00 yayınlarından sonraki 2 saat içinde bir kez yorumlara bak. (kaynak: CY/algorithm-guide.md "Engagement Signals"; YTA/yt-comment "Replies in the first few hours")

## G) Kendi ortalamasını aşan video (outlier) bulma

1. **İzlenme sayısıyla değil, kanalın kendi medyanına oranla sırala.** 2 milyon aboneli bir kanalın 400 B izlenmesi sıradan bir gündür; 4 B aboneli bir kanalın 400 B izlenmesi bir şey bulduğunu gösterir. Ölçü: **video izlenmesi ÷ aynı kanalın Shorts medyanı**. (kaynak: YTA/yt-viral SKILL.md; IGA README "Raw views are not evidence")
2. **Kanal başına en az 4 video** olmadan medyan hesaplanmaz; o kanal atlanır. (kaynak: YTA/yt-viral "at least four videos per channel")
3. **Eşik:** 2,0 kat ve üstü aday sayılır (YTA aracındaki varsayılan `--min 2.0`). Bizim rakip-takip skill'imizde eşik 3 kat; 2–3 kat arası "izle" listesine alınabilir. (kaynak: YTA/yt-viral)
4. **Aynı yaşta karşılaştır:** yeni videoyu medyanla aynı yaştaki (ör. 48 sa) değerlerle karşılaştır, mümkünse etkileşimli görüntüleme ile. Bu madde bizim uyarlamamız; dayanağı izlenme sayımının değişmesi ve tazelik. (kaynak: CY/shorts-playbook.md "View Counting", "Freshness"; uyarlama)
5. **Instagram'da izlenme yerine "erişim başına gönderme"** ile sırala. (kaynak: IGA README "/ig-audit … sends per reach, not views")
6. **Kalıp etiketi bir tahmindir.** Bir videoya "ortadan başlama kancası" gibi etiket koymak başlık ya da kanca hakkında bir yargıdır, videonun **neden** tuttuğunun kanıtı değildir; raporda böyle yazılmalı. (kaynak: YTA/yt-viral "Reading the output")
7. **Rapor biçimi:** en iyi 5 aday (kat değeri + kalıp) ve hepsinin paylaştığı **tek** yapısal özellik. Ardından zor soru: "Bunlardan hangisini bu hafta, kendi sesimizle ve elimizdeki yasal görüntüyle yapabiliriz?" (kaynak: YTA/yt-viral "What to hand back")
8. **Küçük kanallara bak:** rehbere göre en öğretici örnekler, normalin 10–1000 katı izlenen küçük kanal videoları. (kaynak: CY/retention-scripting-guide.md "Outlier Analysis Method")
9. **Toplama yalnız herkese açık listeden yapılır.** Hiçbir hesapla giriş yapılmaz, kanal sahibinin şifresi kullanılmaz. (kaynak: YTA/yt-viral "Read, do not scrape")

## H) Social Media Skills eklentisinden (22.12.2026)

Hazırlandı: 22.12.2026 23:37 (İstanbul). Kaynak: social-media-skills eklentisi, 6 beceri (youtube-shorts, short-form-video-script, hook-writer, kling, storytelling-and-narrative, viral-reverse-engineering), yalnız SKILL.md ve references/*.md okundu. Kaynak kısaltması **SMS**. Metin kopyalanmadı, Türkçe özetlendi. A–G bölümlerinde ve kling_kurallari.md'de zaten olan maddeler alınmadı. Sayılar rehberin aktardığı üçüncü taraf rakamlarıdır, doğrulanmadı.

### H1) Shorts / algoritma

1. **Kaydırma oranı teşhisi:** Rehbere göre kaydırıp geçme oranı %10–30 sağlıklı, %40 üstü alarm. Kaydırma yüksek ama kalanların izleme grafiği iyiyse sorun hikâyede değil, **ilk karede ve kanca yazısındadır**; o durumda yalnız açılışı değiştir, gövdeye dokunma. (kaynak: SMS/youtube-shorts/shorts-algorithm-2026.md)
2. **Format sabit, açı yeni:** Rehbere göre YouTube'un tekrar karşıtı sistemi şablonla üretilmiş, birbirine benzeyen yapay zekâ Shorts'larını bastırıyor ve "yeni bilgi" bekliyor. Melo yapısı aynı kalır; ama her videoda o hayvana özgü, ekranda görünen **en az bir yeni an** (önceki Melo'larda hiç olmamış bir davranış) bulunmalı ve kancada o kullanılmalı. (kaynak: SMS/youtube-shorts/the-retention-ladder.md "Rung 3")
3. **Hacim yenilik getirmez:** Rehbere göre yenilik taşımayan ek video "nötr" değil, eksi sinyaldir. Günde 3'e geçiş kararında (~28 Ara) ölçüt sayı değil, üçüncü videonun da tamamen yeni hikâye ve yeni an taşıyabilmesi olmalı. (kaynak: SMS/youtube-shorts/shorts-algorithm-2026.md "Novelty is now mandatory")
4. **Hikâye ölçüsü beğeni değil:** Duygusal hikâyede başarı; paylaşım, yorum **uzunluğu** ve profil ziyaretiyle ölçülür. 48 saat raporuna "ortalama yorum uzunluğu (kelime)" ve "profil/kanal ziyareti" satırı ekle; beğeni sayısı sona yazılır. (kaynak: SMS/storytelling-and-narrative/references/storytelling-2026-reality.md "Serialize + measure")
5. **Rakamı uydurma, oranı doğal kaynaktan oku:** Kaydırma oranı, ortalama izlenme yüzdesi ve etkileşimli görüntüleme yalnız YouTube Studio'dan okunur; ekran görüntüsü yoksa raporda "veri yok" yazılır, tahmin yazılmaz. (kaynak: SMS/youtube-shorts/references/publishing-funnel-and-tools.md)

### H2) Senaryo yapısı

6. **Satır testi (kes-testi):** Gövdedeki her cümle üç işten birini yapmalı: dikkati tutmak, olayı ilerletmek ya da sonraki anı hazırlamak. Hiçbirini yapmayan cümle silinir; 8 cümlelik Melo'da her cümle bu testten tek tek geçirilir. (kaynak: SMS/short-form-video-script/references/script-anatomy-and-templates.md "The cut-test")
7. **Üç izli satır biçimi:** Senaryo düz metin olarak değil, her cümle için **[süre] · görüntü · ekran yazısı/ikon · anlatım** satırı olarak yazılır. Böylece sessiz izleyicinin göreceği hâl ve hangi çekimin nereye düştüğü yazarken ortaya çıkar. (kaynak: SMS/short-form-video-script/references/script-anatomy-and-templates.md "The script format")
8. **Sessiz izleme testi:** Rehbere göre izleyicinin büyük kısmı (~%80–85) sessiz izliyor. Yayından önce videoyu bir kez sesi kapalı izle: görüntü + altyazı + ikonlar hikâyeyi tek başına anlatıyor mu? Kanca sessizde oturmuyorsa ekran yazısı değişir. (kaynak: SMS/short-form-video-script/references/the-watch-framework.md "T — Two tracks")
9. **Durgun ilk yarım saniyeyi kes:** Açılışın ilk ~0,5 sn'si hareketsiz ya da boşsa kurguda kırpılır; rehbere göre tek başına tutmayı belirgin artırıyor. (kaynak: SMS/youtube-shorts/references/hooks-retention-and-captions.md "Retention tactics")
10. **Görsel CTA kısa kalır:** Rehbere göre 30 sn'lik Short'ta 3 sn'lik çağrı videonun ~%10'u eder. Ortadaki görsel abone+beğeni CTA'sı ekranda **en fazla ~2 sn** kalır ve anlatımı durdurmaz. (kaynak: SMS/youtube-shorts/references/hooks-retention-and-captions.md; SMS/short-form-video-script/references/the-watch-framework.md "H")
11. **Grafikte sondaki yükseliş = döngü çalıştı:** İzleme grafiğinin son saniyelerinde yükseliş varsa döngü sözcüğü (C-5) işe yaramıştır; o videonun kanca–kapanış eşleşmesini örnek olarak deftere yaz. (kaynak: SMS/short-form-video-script/references/script-anatomy-and-templates.md "Reading the retention curve")

### H3) Kanca

12. **5–10 aday, farklı mekanizmalar:** Kanca tek seferde yazılmaz. 5–10 aday, her biri farklı bir mekanizmadan (merak, somutluk, ortadan başlama, olumsuzlama, kimlik, dönüşüm…) yazılır; çoğunun elenmesi beklenir. Bu, B'deki "iki aday" kuralının genişletilmiş hâlidir. (kaynak: SMS/hook-writer/references/scoring.md "The method")
13. **Altı boyutlu puan, iki eleme kapısı:** Her aday 0–2 ile puanlanır: Boşluk, Somutluk, Doğruluk, Sığma (ilk 3 sn), Ses (kanal dili), Çekim ("yabancı biri sonraki anı görmek zorunda mı?"). **Doğruluk = 0 ya da Çekim = 0 olan aday puanı ne olursa olsun elenir.** (kaynak: SMS/hook-writer/references/scoring.md "The rubric")
14. **Hızlı eleme sırası:** 1) Yabancı biri devamını ister mi? 2) Video bunu karşılıyor mu? 3) Somut mu? 4) Kanalın sesi mi? Herhangi birinde "hayır" çıkarsa aday ya düzeltilir ya atılır. (kaynak: SMS/hook-writer/references/scoring.md "A fast scoring pass")
15. **Kanca videodan çıkarılır:** Önce görüntünün en güçlü öğesi bulunur (en şaşırtıcı an, en yüksek risk, en somut ayrıntı, en tanıdık an); kanca bu öğeden yazılır. Öğe zayıfsa sorun kancada değil, klip seçimindedir: daha güçlü bir an aranır. (kaynak: SMS/hook-writer/SKILL.md "Step 2", "Edge cases")
16. **Görüneni adlandırmak kanca değildir:** "Bu bir yavru kedi" gibi gözün zaten gördüğünü söyleyen açılış boşluk açmaz. Anlatım görüneni anlatır ama ilk cümle görünen ayrıntıdan bir gerilim çıkarır ("Bu yavru üç gündür aynı kapının önünde."). (kaynak: SMS/hook-writer/references/scoring.md "Describing the asset")
17. **Sonucu kancada verme:** İlk cümle kendi sorusunu cevaplarsa ("…ve sonunda annesini buldu") izlemenin nedeni kalmaz. Kavuşma, kurtuluş ya da komik dönüş kancada açıklanmaz, yalnız sezdirilir. (kaynak: SMS/hook-writer/references/scoring.md "Giving away the payoff")
18. **Kimlik çağrısı kalıbı (B tablosuna ek):** Kancayı belli bir kişiye seslendir: "Evinde yaşlı bir köpek varsa bunu izle." Rehbere göre kişi kendisiyle ilgili olana hemen dikkat ediyor ve bu kalıp paylaşımı ("bu tam sen") besliyor, yani tek çağrımız "gönder" ile uyumlu. "Herkes" gibi geniş seslenme yasak. (kaynak: SMS/hook-writer/references/mechanisms.md "5. Identity / callout", "Choosing a mechanism")
19. **Amaca göre mekanizma:** Erişim/paylaşım hedefleniyorsa hikâye, tanıdık somut an ve kimlik; yorum hedefleniyorsa soru. Melo'da hedef paylaşım olduğu için soru kalıbı (B-6) ikinci tercih kalır. (kaynak: SMS/hook-writer/references/mechanisms.md "Choosing a mechanism")

### H4) Hikâye

20. **Her videoda tek duygu hedefi:** Yazmadan önce videonun tek ana duygusu seçilir (ör. rahatlama, ait olma, gurur, gülme) ve plana yazılır. Komik an bu duyguya hizmet eder; iki ayrı ana duygu yarışmaz. (kaynak: SMS/storytelling-and-narrative/references/the-beats-framework.md "T — Tune the emotion")
21. **Doruk yüksek uyarılmalı duygu olsun:** Rehbere göre (Berger & Milkman) hayranlık, gülme, coşku, ilham gibi bedeni harekete geçiren duygular paylaşılır; hafif hüzün ve sakin memnuniyet az paylaşılır. Melo'nun hüzünlü başı yalnız giriştir; doruk anı (kavuşma, ilk adım, komik dönüş) mutlaka yüksek uyarılmalı bir duyguya çıkmalı. (kaynak: SMS/viral-reverse-engineering/references/why-things-spread.md)
22. **Paylaşım tetikleyicisini plana yaz:** Her plan "izleyici bunu kime, neden gönderir?" sorusuna tek cümle cevap içermeli (ör. "kedisi olan arkadaşına: bu tam onun kedisi"). Cevap yoksa video izlenir ama yayılmaz. (kaynak: SMS/viral-reverse-engineering/references/why-things-spread.md "Using the triggers")
23. **Seriyi başlamadan bitir:** Tutan videodan seri çıkarılacaksa bölümlerin başı, ortası ve sonu yayından önce takvime yazılır; rehbere göre plansız seriler 2. bölümden sonra sönüyor. (kaynak: SMS/storytelling-and-narrative/references/arcs-formats-and-specifics.md "Serialized storytelling")

### H5) Kling

24. **Kalabalık sınırı:** Rehbere göre 5–6 özneden fazlası bulanıklaşıyor. Kling sahnesinde en fazla 3 hayvan; daha kalabalık yavru grubu (ör. 6 yavru) gerekiyorsa gerçek çekimden alınır. (kaynak: SMS/kling/references/kling-2026-capabilities.md "Honest weaknesses")
25. **Sıvı, duman ve su zayıf:** Rehbere göre su, duman, sıvı fiziği güvenilmez. Banyo, yağmurdan ıslanma, süt içme gibi anlar Kling'e verilmez; gerekiyorsa gerçek görüntü bulunur. İnsan eli kareye girecekse yakın plan yapılmaz (parmaklar bozuluyor). (kaynak: SMS/kling/references/kling-2026-capabilities.md; SMS/kling/references/scope-and-tools.md)
26. **Zincir uzunluğu:** Rehbere göre ardışık eklenen kliplerde kalite ~30–60 sn sonra bozuluyor. Son kareyi sonraki klibin başlangıcı yapma zinciri (Kling C-7) en fazla 3 klip sürsün; daha uzunsa zincir onaylı referans görselden yeniden başlatılır. (kaynak: SMS/kling/references/kling-2026-capabilities.md "Extension drift")
27. **Yeniden üretim bütçesi:** Rehbere göre üretimlerin %40–60'ı yeniden üretim isteyebiliyor. Maliyet onayı istenirken Kling satırı "klip sayısı × ~1,5–2" ile hesaplanır (klip ≈0,35 $). (kaynak: SMS/kling/references/kling-2026-capabilities.md)
28. **Sahne yapısı için 6 vuruş:** Rehbere göre Kling'in çok çekimli kancası şu sırayı kullanıyor: ortam → ayrıntı → açığa çıkış → tepki → doruk → kapanış. Kling B tablosundaki 6 klibi planlarken bu sıraya göre her klibe bir işlev adı ver. (kaynak: SMS/kling/references/motion-and-multishot-recipes.md "Recipes")

### H6) Viral çözümleme (rakip ve kendi videolarımız)

29. **Videoyu bağlantıdan izlediğini varsayma:** Çözümleme yalnız eldeki gözlenebilir veriyle yapılır: döküm (transkript), kare görüntüleri, ekran yazısı, görünen sayılar, kanal büyüklüğü, en beğenilen yorumlar. Görülmeyen kare ya da cümle uydurulmaz; raporda "göremediğim katman" ayrıca yazılır. (kaynak: SMS/viral-reverse-engineering/references/sourcing-the-content.md)
30. **Yedi katman, her birine etiket:** Kanca, duygu, tutma yapısı, paketleme, konu/açı, paylaşım tetikleyicisi ve dağıtım etkenleri tek tek yazılır. Her katman şöyle etiketlenir: **SÜRÜCÜ**, **DESTEK**, **ETKİSİZ** ya da **KARIŞTIRICI** (kanal büyüklüğü, tek seferlik olay, şans). (kaynak: SMS/viral-reverse-engineering/references/deconstruction-framework.md)
31. **Karşı-olgu testi:** Her öğe için "Bunu çıkarsam video yine tutar mıydı?" diye sorulur. Çıkınca videoyu çökerten öğe sürücüdür; genellikle yalnız 1–2 tanedir (çoğu zaman kanca + duygu). Müzik ya da konu gibi yüzeysel öğeler kopyalanmaz. (kaynak: SMS/viral-reverse-engineering/references/deconstruction-framework.md "Isolate the real driver")
32. **Paylaşım nedeninin en iyi kanıtı yorumlardır:** Rakibin tutan Melo'sunda en çok beğenilen yorumlar okunur; insanlar paylaşma nedenini çoğu zaman açıkça yazar ("annemle izledik", "bizim kedi de böyle"). (kaynak: SMS/viral-reverse-engineering/references/sourcing-the-content.md "Top comments")
33. **Hayatta kalan yanılgısı:** Yalnız tutan videolara bakılmaz. Aynı kalıbı taşıyıp tutmayan rakip videolarına da bakılır; kalıp onlarda da varsa sürücü o değildir. Tek tutan video bir hipotezdir; kural için en az 10 örnekte tekrar etmesi gerekir. (kaynak: SMS/viral-reverse-engineering/references/replicability-and-application.md)
34. **Yöntem evet, kopya hayır:** Melo biso'dan alınan şey mekanizmadır (kanca türü, duygu sırası, efekt dili). Onun hikâyesi, cümlesi ya da sahne sırası "seri numarası kazınmış" biçimde alınmaz. Çıktımız belli bir Melo videosu olarak tanınabiliyorsa geri dön. (kaynak: SMS/viral-reverse-engineering/references/replicability-and-application.md "The ethics line")

### H-alınmadı

- **"İlk 30–60 dakika videonun kaderini belirler":** Kanalın kendi verisi tersini gösteriyor (ilk saatler yanıltıcı, geç gelen itişler: boz ayı, 19.12 durum notu). Alınmadı. (SMS/youtube-shorts/shorts-algorithm-2026.md)
- **Haftada 3–7 Short ve "az ama keskin":** Kanal sahibinin kararı günde 2 yayın (18:00/21:00). Sayı alınmadı; yalnız "yenilik" ilkesi H1-3 olarak alındı. (SMS/youtube-shorts/SKILL.md)
- **İki kipli uzunluk (<30 sn ya da 50–60 sn), 15–35 sn tatlı nokta:** 25–30 sn kararı sabit. (SMS/youtube-shorts/shorts-algorithm-2026.md)
- **Altyazı biçimi "2 satır, satır başı 32–42 karakter" ve "4–7 kelimelik öbek":** Melo kelime kelime büyük altyazı kullanıyor; format değişmez. (SMS/youtube-shorts/hooks-retention-and-captions.md; SMS/short-form-video-script/the-watch-framework.md)
- **Kaydet/paylaş/takip için sesli CTA, "kaydet bunu" çağrısı:** Tek çağrı "gönder", sesli çağrı yok. (SMS/short-form-video-script/the-watch-framework.md "H")
- **Shorts → uzun video köprüsü, sabit yorumda uzun videoya yönlendirme:** Melo kanalında uzun video yönlendirmesi yok, sabit yorum tek çağrıya ayrılmış. (SMS/youtube-shorts/the-retention-ladder.md "Rung 4")
- **Hikâyenin sonunda "evrensel anlam" cümlesi (izleyicinin kendini gördüğü ders):** Anlatım yalnız görüneni anlatır ve kapanış cümlesi sabit; yorum/ders cümlesi alınmadı. (SMS/storytelling-and-narrative/the-beats-framework.md "T")
- **StoryBrand (müşteri kahraman, marka rehber), BAB, Kahramanın Yolculuğu:** Marka hikâyesi çerçeveleri; Melo iskeleti zaten sabit. (SMS/storytelling-and-narrative/arcs-formats-and-specifics.md)
- **Kamera karşısı konuşan, kişilik/kırılganlık odaklı TikTok çerçevesi:** Yüz gösterme ve kamera karşısı insan yok. (SMS/storytelling-and-narrative/arcs-formats-and-specifics.md "Platform framing")
- **Zıt görüş (contrarian) ve "hata/itiraf" birinci şahıs kancaları:** Üçüncü şahıs, duygusal format; "büküm/izleyiciyi suçlama yok" kararıyla çelişiyor. (SMS/hook-writer/mechanisms.md 2, 7)
- **Zamanlılık/FOMO kancası, trend sesi çözümlemesi:** Trend sesi ve telifli müzik yok; sahte aciliyet zaten B'de yasak. (SMS/hook-writer/mechanisms.md 10; SMS/viral-reverse-engineering/examples.md 2)
- **Kling 3.0 Multi-Shot (6 kesme tek klip), 4K/60fps, Elements (9 görsel), Draft Mode, Avatar 2.0, yerleşik ses:** Replicate'teki Kling 2.5 Turbo Pro'da yok ya da kanala gereksiz. Yalnız 6 vuruş sırası H5-28 olarak alındı. (SMS/kling/kling-2026-capabilities.md)
- **Kling'in kare içi yazı üretimi (marka, fiyat, başlık):** İngilizce yazı/logo yok kuralı. (SMS/kling/the-cuts-framework.md "U")
- **Motion Control (başka videodaki hareketi aktarma):** 2.5'te yok; başka bir kaynağın hayvan videosundan hareket aktarmak izin/telif sorunu doğurur. (SMS/kling/scope-and-tools.md)
- **WoopSocial ile planlama/yayın:** Kanal vidIQ + Studio planlama kullanıyor; harcamasız kural. (SMS/youtube-shorts/publishing-funnel-and-tools.md)
- **Ekranda "AI-generated" etiketi:** Ekranda beyan yazısı yok; beyan açıklamada "temsilî hikâye" + Studio'da "Değiştirilmiş/sentetik içerik: Evet" kutusuyla zaten yapılıyor. (SMS/kling/scope-and-tools.md "Disclosure")
- **İçerik tanımı 1 dakikayı geçen Shorts'ta Content ID engeli:** 25–30 sn ve CC0 müzikle ilgisiz. (SMS/youtube-shorts/publishing-funnel-and-tools.md)

Kısmen social-media-skills eklentisinden (MIT, © 2026 Frank Heijdenrijk) uyarlanmıştır.

---

## Çelişiyor, alınmadı (ya da kanal sahibinin kararı gerekiyor)

- **Ortada abone/beğeni çağrısı, "ikili CTA" (1. dk ve 4. dk), "aileye katıl" çağrısı:** ilk başta alınmadı; KARAR 22.12.2026 23:13: kanal sahibi Shorts için ortada tek görsel abone+beğeni çağrısını onayladı (dersler.md). (CY/retention-scripting-guide.md "CTA Placement")
- **Kapakta yüz (+%20–30 TO), yüz ifadesi:** yüzsüz kanal, alınmadı. (CY/thumbnail-ctr-guide.md "Face Thumbnails")
- **"Yapay zekâ anlatım tutmayı %70 düşürür":** kaynağı belirtilmemiş bir iddia ve kanalın anlatıcı kararıyla çelişiyor, alınmadı. Kanıt bizim verimizden gelir (yapay zekâ anlatımlı m2b 16,9 B). (CY/retention-scripting-guide.md)
- **"13 sn ya da 60 sn; 30–45 sn ölü bölge":** aynı repo başka bir dosyada 15–30 sn öneriyor, IGA 15–45 sn diyor. Rehberler çelişiyor ve bizim 25–30 sn kararımız kendi verimize dayanıyor. Alınmadı. (CY/sub-skills/shorts.md adım 5; CY/retention-scripting-guide.md; IGA/ig-reel)
- **"Shorts 4. gün bile açılabilir":** 24 saatte tutmayanın başlığını değiştirme kuralımızla gerilim var. Bizim kural kendi kanıtımıza dayanıyor (m14 başlık değişince saatte 103). Alınmadı, yalnız not: 24 saatte değişen başlığın etkisini 4. güne kadar izle. (CY/shorts-playbook.md)
- **Açık döngü köprüsü ("suspension bridge", "ama asıl…"):** Melo 2.0'da "Ama asıl" köprüsü kaldırılmıştı; KARAR 22.12.2026 23:13: kanal sahibi geri aldı, ~1/3'te tek merak köprüsü (dersler.md). (CY/retention-scripting-guide.md)
- **Cevapta "yalnız gerçekten varsa bir soru sor":** avlu-yorum-cevap'taki "soruyla biten cevap" kuralıyla kısmen çelişiyor. Bizim kural korunur; kanal sahibine sorulabilir. (YTA/yt-comment)
- **"Emoji yalnız kullanıcı kendi cevaplarında kullanıyorsa":** kanalımız emojili, çelişki yok ama kural gereksiz; alınmadı. (YTA/yt-comment)
- **Sabit yorumda iki çağrı (gönder + etiketle):** KARAR 22.12.2026 23:10: kanal sahibi tek çağrıyı (gönder) seçti; E-4 kural oldu.
- **"500 abone altındaki kanallara ek tanıtım", "Hype" özelliği:** 774 abone, eşiğin üstünde; ilgisiz. (CY/algorithm-guide.md)
- **İngilizce başlık/kanca kalıpları, para/ürün/ajans örnekleri, "itiraf / ben denedim" birinci şahıs kalıpları:** dil ve format uymuyor, alınmadı. Yalnız yapıları üçüncü şahıs Türkçeye çevrildi (B tablosu).
- **Uzun video kuralları** (8 dk orta reklam, bölümler, A/B testi): Shorts'ta geçersiz, alınmadı (rehbere göre Test & Compare Shorts'ta yok). (CY/thumbnail-ctr-guide.md, CY/seo-playbook.md)
- **Python araçları (hookscore.py, title.py, caption.py, beats.py, swipe.py):** görev gereği indirilmedi, çalıştırılmadı. Kuralları metinden alındı.

## Lisans

Dört reponun dördü de **MIT Lisansı** ile yayınlanmış. Bu taslak kod ya da metin kopyalamıyor; kuralları Türkçe olarak özetleyip uyarlıyor. Yine de atıf satırları korunmalı:

- AgriciDaniel/claude-youtube: MIT, "Copyright (c) 2025 Daniel Agrici". Atıf: *Kısmen AgriciDaniel/claude-youtube (MIT, © 2025 Daniel Agrici) rehberlerinden uyarlanmıştır.*
- Jakeschincariol/youtube-agent-skill: MIT, "Copyright (c) 2026 Jake Schincariol". Atıf: *Kısmen Jakeschincariol/youtube-agent-skill (MIT, © 2026 Jake Schincariol) rehberlerinden uyarlanmıştır.*
- Jakeschincariol/instagram-agent-skill: MIT, "Copyright (c) 2026 Jake Schincariol". Atıf: *Kısmen Jakeschincariol/instagram-agent-skill (MIT, © 2026 Jake Schincariol) rehberlerinden uyarlanmıştır.*
- rediumvex/viral-hooks-skill: MIT, "Copyright (c) 2026 Roman Knox". hooks-database.md'nin kendisi de jakeolschewski/social-media-hooks-database'den (MIT) uyarlandığını yazıyor. Atıf: *Kanca kalıplarının bir kısmı rediumvex/viral-hooks-skill (MIT, © 2026 Roman Knox) ve onun dayandığı jakeolschewski/social-media-hooks-database (MIT) derlemesinden uyarlanmıştır.*

Not: Bu dosyalardan herhangi biri birebir (ya da büyük ölçüde) kopyalanıp skill klasörüne konursa, MIT gereği ilgili LICENSE metni de yanına eklenmelidir.
- social-media-skills eklentisi (H bölümü): MIT, "Copyright (c) 2026 Frank Heijdenrijk". Atıf: *Kısmen social-media-skills eklentisinden (MIT, © 2026 Frank Heijdenrijk) uyarlanmıştır.*
