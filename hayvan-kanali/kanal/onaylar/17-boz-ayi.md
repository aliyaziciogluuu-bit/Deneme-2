# 17-boz-ayi – onay kaydı

12.12.2026 20:44 Kanal sahibi: "büyük düşünelim, artık bir şey atlama, görüntülenme istiyorum". Konu: "Türkiye'nin En Büyük Yırtıcısıyla Karşılaşırsan Kaçmalı mısın?" (HM 10/10; örnek kanalın 103 B 'Bir Kutup Ayısıyla Neden Asla Karşılaşmak İstemezsin' videosunun Türkiye karşılığı). Yeni biçim: gerçek hareketli çekim, 12–15 dk.

## Atlanmayacak kapılar (her biri işaretlenmeden sonraki adım yok)
- [ ] 1. Senaryo – metin_kontrol 0 HATA; ilk 60 sn abone yok
- [ ] 2. Kaynak arşivcisi – her kaynak açılmış, kaynak_eslesme tam
- [ ] 3. Bilgi kontrolü ONAY (güvenlik bilgisi kurumsal kaynakla)
- [ ] 4. Görüntü – her çekim indirilmiş, lisansı (Pexels/Commons) kayıtlı, görsel denetçi KABUL (temas/kan/saldırı yok)
- [ ] 5. **İlk 1 dakika örneği kanal sahibine** – beğenmezse dur
- [ ] 6. Ses – seslendirme yönetmeni, 0 HATA
- [ ] 7. Video – hat.py, son kontrol tam GEÇTİ; görüntü ≤10 sn'de değişiyor (kare sayfası)
- [ ] 8. **Kapak telefon boyunda (168×94) okunur** – yüz büyük, ≤3 kelime
- [ ] 9. **2 Shorts köprüsü yayından önce hazır** (İlgili video = uzun)
- [ ] 10. KK + metin editörü ONAY, yönetici ÖNERİ ONAY, puan ≥80
- [ ] 11. Teslim + telefon rehberi; yayın günü en fazla 2–3 yayın
- [ ] 12. Yayından 48 sa sonra tıklama oranı + ilk 30 sn tutma okunur, ders yazılır

12.12.2026 20:48 Kanal sahibi: 'anlatım dili ve ses bu işin neresinde'. Karar: ilk 1 dakika örneği **iki sesle** yapılacak (A: Charon, belgesel sakin – kanalın sesi; B: Puck, heyecanlı hikâyeci – Zack Shorts sesi), kanal sahibi kulakla seçer (≈0,2 $). Anlatım: ilk 8 sn'de mekanizma/bilgi cümlesi yok (tutma eğrisi 09.12: kopuş 4–8 sn bilgi cümlesinde); önce olay/hikâye, sonra bilgi. FAUNABLINK'in anlatım metni alınamadı (YouTube bot doğrulaması) — onların sesi hakkında iddia yok.

12.12.2026 20:55 Senaryo hazır (195 cümle ≈12 dk, metin_kontrol 0 HATA; kapı 1 ✓). Kör ses yarışması 6 aday kanal sahibine gönderildi (anahtar 17-boz-ayi/ses_yarisma/ANAHTAR.md).

12.12.2026 21:00 Kanal sahibi kör ses yarışmasında **3 numarayı** seçti = Gemini Algenib, gerilimli belgesel üslubu. senaryo.json ses_adi/uslup yazıldı.

12.12.2026 21:12 Kaynak arşivcisi: 14 kaynak (NPS 8 sayfa) açıldı; 12 düzeltme senaristçe uygulandı (205 cümle ≈13:17). Bilgi kontrolü tur 1: **RET** (doğruluk 7, güvenlik 6): saldırı anı talimatı yarım, 197 yanlış atıf, ağırlık cümlesi yok, mesafe uyarısı yok, 'en büyük yabani hayvan' kapsam dışı, yerel veriler genellenmiş, Shorts 1 sesli çekincesiz. 19 madde senariste verildi; başlık patron kararıyla 'Bir Boz Ayıyla Karşılaşırsan Kaçmalı mısın?'.

12.12.2026 21:15 Senarist tur 2: RET 19 maddeden 18i uygulandı (212 cümle ≈13:56, metin_kontrol 0 HATA). 19. madde (172–173 ek kaynak) açılamadı → "deniyor" çekincesiyle, eşlemede KISMEN. Başlık parantezsiz bırakıldı (patron kararı). Bilgi kontrolü tur 2 başladı (son tur; RET olursa kanal sahibine sorulur).

12.12.2026 21:18 Bilgi kontrolü tur 2: **ONAY** (doğruluk 8, güvenlik 8; tur 1: 7/6). Kapı 3 ✓. Patron 7 küçük öneriyi kaynak alıntısını kendisi bulup uyguladı (çığlık, "bazıları", hemen kalkma uyarısı, larva çekincesi, "tutunmayabiliyor", "ayrıntısı", "adres"). Öneri 4 alıntısı kaynak dosyasında bulunamadı → uygulanmadı. 213 cümle, metin_kontrol 0 HATA.

12.12.2026 21:18 Kanal sahibi ses tur 2den **15 ve 18**i seçti (15 Gemini Enceladus belgesel; 18 Gemini Algenib "ünlü TV belgesel sesi" üslubu). Karar: ilk 1 dakika iki sesle yapılır, kanal sahibi videonun içinde dinleyip tekini seçer. Varsayılan senaryo.json = 18.

12.12.2026 21:19 Kanal sahibi (tekrar): "videoyu birebir aynı planda yapıyoruz" (FAUNABLINK planı). Kural: yapay zekâ çizimi YOK; her cümlede gerçek hareketli görüntü ya da 2D bilgi kartı; büyük hayvan, 12–15 dk, büyük net kapak. Görüntü toplama başladı (Commons, lisanslı; ilk 22 cümle).

12.12.2026 21:28 Kanal sahibi: "kapak da aynı tarz" + "bilgi kartları daha özenli, rakibi incele". Rakip kare sayfası (Kongo videosu) incelendi: rakam gerçek görüntü üstünde, simgeli yol kartı, dar kalın yazı. Yeni araçlar: grafik_kart2.py (yol_ikon, mevsim, ust_rakam), kapak2.py (Anton kırmızı + SEN oku), fontlar/Anton-TR.ttf (OFL). Kapak görseli nano-banana-pro 2 adet ≈0,30 $. 3 kapak + kart örneği kanal sahibine gönderildi.

12.12.2026 21:31 Kanal sahibi: "KAÇ MI ne demek" (anlaşılmadı). Kapak yazısı değişti: A/C "KAÇMALI MISIN?" (başlıkla aynı), B "KAÇ MI, DUR MU?". Ders: kapak yazısı tek başına okununca anlamlı tam soru olmalı; kısaltma için anlam feda edilmez.

12.12.2026 21:32 Kanal sahibi kapak **A**yı seçti (koşan ayı + KAÇMALI MISIN? + SEN oku) → kapak.jpg. B/C yedek (Test ve karşılaştır için).

12.12.2026 21:33 Kanal sahibi: "bunu da ben söyledim, aynı yap diyorum". Patron kusuru kabul etti; 17-boz-ayi/faunablink_birebir.md listesi açıldı, rakibin her tekniği sorulmadan uygulanacak.

12.12.2026 21:50 Kanal sahibi: "Storyblocks yapalım". Patron: satın alma ve indirme kanal sahibinde (giriş bilgisi sohbete istenmez; Storyblocks abonelere API vermiyor). Önerilen akış: patron klip listesini bağlantıyla verir → kanal sahibi telefondan indirir → Google Drive klasörüne kaydeder → patron Drive bağlantısından alır. Kanal sahibinin onayı bekleniyor.

12.12.2026 21:54 Pexels: yeni API anahtarı verilmiyor ("New API key issuance is currently paused", kanal sahibinin ekran görüntüsü). Storyblocks reddedildi (indirmeyi kanal sahibi yapmak zorunda kalırdı). Kalan otomatik yol: Wikimedia Commons + ABD kamu kurumu (NPS/USFWS) kamu malı videolar; Commons indirmeleri 429 (Retry-After 600) nedeniyle yavaş, yalnız bekleniyor.

## 12.12.2026 22:18 – Kapak seri imzası
- Kanal sahibi "Ekle" dedi: kapak A sol altına "BİR AVLU BELGESELİ" (AVLU altın). kapak2.py --imza. kapak.jpg güncellendi. Kaynak: kanal/veri/paleoz_analizi_2026-12-12.md

## 12.12.2026 22:32 – Paleoz + FAUNABLINK birleşimi
- Kanal sahibi: "İkisinin de iyi yönlerini uygula". Roma rakamlı bölümler, bölüm kartları, İLK AKLA GELEN/DERLEMEYE GÖRE kartları (cümle 43, 155), kapak imzası, Karşılaşırsan serisi adayları. metin_kontrol 0 hata 0 uyarı. Ayrıntı faunablink_birebir.md 16–21.

## 12.12.2026 22:27 – Gerçek olaylı açılış: BULUNAMADI (2 tur)
- Haber siteleri ağda kapalı; update_environment servis tarafından reddedildi. Dergipark/PMC/doi taramasında Türkiye tek olay yok (yalnız ölüm vakası toplamları). Uydurulmadı; senaryo değişmedi. Karar kanal sahibinde.

## 12.12.2026 22:33 – Paleoz tarzı kapak P
- Kanal sahibi: "Paleoz kapakları daha çok izlenmeye yarayacaksa öyle yapalım". Gravür ayı (nano-banana-pro 2K, ≈0,15 $), beyaz KAÇMALI + kırmızı MISIN? + BİR AVLU BELGESELİ → kapak_P.jpg. Kırmızı göz/diş/kan yok. Öneri: YouTube Test ve karşılaştır ile A (kapak.jpg) – P. senaryo.json kapak_v2 senarist işi bitince işlenecek.

## 12.12.2026 22:50 – Senarist tur 4: ABD gerçek olaylı açılış
- Olay: Glacier MP, Highline Trail, 19 Eyl 2024 (NPS bildirisi). Giriş 14 cümle, VII bölümüne 3 sonuç cümlesi. Alıntılar patron grep ile doğruladı. grafik_isaretleri ve karşılaştırma kartı cümle numaraları kaydırıldı. metin_kontrol 0/0. Sıradaki: bilgi kontrolü (yalnız değişen cümleler).

## 12.12.2026 22:36 – Kapak P2 (Paleoz birebir) seçildi
- Kanal sahibi: "Tekrar söylüyorum aynı Paleozdaki gibi yap". Kırmızı gözlü gravür ayı (nano-banana-pro 2K ≈0,15 $) → kapak_P2.jpg = kapak.jpg. Kan yok. A test seçeneği.

## 12.12.2026 22:41 – Bilgi kontrolü tur 3: ONAY (doğruluk 9, güvenlik 9)
- Uygulanan öneriler: cümle 2 (tek yürüyüşçü şaşırttı), cümle 14 kısaldı, VII "Bildiri, grubun kaçıp kaçmadığını yazmıyor.", açıklamaya sprey çekincesi, eşlemede grizzly=boz ayı KISMEN. metin_kontrol 0/0. Kanca önizlemeleri 14 cümleyle yeniden seslendiriliyor (15 ve 18).

## 12.12.2026 22:46 – Kapak P3 (Paleoz her ayrıntı) + başlık kalıbı
- Kanal sahibi: "Paleoz un kapağındaki her ayrıntıyı yap". 17 Paleoz kapağı incelendi; ayrıntılar kapak_paleoz.py başında. P3: yazı solda dikey ortada, eşit genişlikte iki satır (beyaz KÖYDEKİ / kırmızı DEV), harf aralıklı imza, ok yok, kapak yazısı başlıktan farklı. kapak.jpg = P3.
- Başlık Paleoz kalıbına: "Karşılaşırsan Kaçmalı mısın? | Boz Ayı" (eski başlık seçeneklerde). metin_kontrol 0/0.

## 12.12.2026 22:58 – Kanca önizleme v2 (ABD açılış) hazır
- 15 ve 18 seslerle 14/14 cümle birebir (18: 1 rakam yazım farkı large-v3 doğruladı). Cümle 2 "bir boz ayıyı" yapıldı (ses tanıma "Bozay" duyuyordu). Süre 18: 63,9 sn, 15: 61,5 sn. Kanal sahibine gönderildi.

## 12.12.2026 23:15 – Nefes kesintisi düzeltmesi
- Kanal sahibi: "geçişlerde nefes kesintisi mi oluyor, bir gariplik var". Ölçüm: cümle kesimlerinde yarım nefes (bazı cümle başı/sonu -29…-39 dB, 0 pay) + cümle 2 ayrı okuma. Çözüm: video.py "dogal_akis" (sahne kaydı kesilmeden çalınır, cümle yerleri çapraz ilintiyle). 17-boz-ayi ve önizlemelerde açık. Açılış iki seste tek okumayla yeniden seslendiriliyor.
- Yürüyüşçü görüntüsü: Commons adayları görüntü ajanına verildi (Commons 429, bekleniyor).

- 12.12.2026 23:32 — Kanca v3 (ses 15 ve 18): dogal_akis (sahne kaydı kesilmeden), tek seferde seslendirme, NPS yürüyüşçü açılışı. son_kontrol 14/14, 0/110. Kanal sahibine gönderildi; ses seçimi bekleniyor. Görüntü ajanı: NPS grizzly ve kovan parçaları footage/ içinde (cümle 12,13,16,20,22,23).

- 13.12.2026 01:10 — Tam seslendirme (Algenib/18): 213/220 uygun. Okunuş için metin düzeltmesi (anlam aynı): 031 beslenmeyi, 033 "Ona dokunan ayı, düşük gerilimle uyarılıyor.", 122 virgül, 196 olduğunu, 216 "Sen hiç boz ayı gördün mü?" (yorum_sorusu da), 035 sonuna "ama yetiyor mu?" (soru boşluğu uyarısı). metin_kontrol 0/0. Bölüm 1, 4, 7 yeniden seslendiriliyor.

- 13.12.2026 06:38 — Görüntü: 120 dolu, 43 grafik, 57 boş. Kanal sahibi "karışık yol" seçti: önce Commons + NPS (ücretsiz), kalan köy/yayla/arıcı boşluklarına yapay zekâ görseli (≈30 × 0,15 $ ≈ 4,5 $ onaylı). Commons 06:37 itibarıyla 200.
- 13.12.2026 06:39 — Kanal sahibi düzeltti: YALNIZ ÜCRETSİZ. Yapay zekâ görseli yok; boşluklar Commons/NPS ve mevcut parçaların farklı aralıklarıyla dolacak.
- 13.12.2026 07:55 — Tam video v1 kuruluyor: 33 yeni bilgi kartı (g3_*, alıntı/rakam/liste/ikili/bölge), 7 bölüm kartı görüntü üstüne basıldı, cekimler.json 220 cümle (0–13 onaylı kanca birebir). Disk dar: video.py KLIP_DOGRUDAN=1 (önbelleksiz klip okuma) eklendi.
- 13.12.2026 08:30 — Tam video v1: son_kontrol 217/220 (055 sorunlu→sorumlu, 111 geceleyin→geceliğin, 193 söyledi→söylüyor). Metin düzeltildi (anlam aynı), bölüm 2, 3, 7 yeniden seslendiriliyor. 203 ayısı grizzly (omuz kamburu).
- 13.12.2026 09:22 — Yeniden seslendirme: 055/111 düzeldi; 193 yine "söylüyor", 190 "kaçmalamasın", 105 "bozayı". Metin: 190 "Başa dönelim. Boz ayıyla karşılaşırsan kaçmalı mısın?", 193 "Park biyoloğuna göre grup hazırlıklı ve soğukkanlıydı.", 105 "Rehbere göre boz ayı zeki, meraklı ve yiyecek bulmakta usta." Bölüm 3 ve 7 yeniden; hepsi uygunsa video kurulacak.
- 13.12.2026 10:10 — HATA bulundu ve düzeltildi: seslendir_bulut.py birden çok denemede sahne_NN.wav'ı SON denemeden, cümleleri EN İYİ denemeden saklıyordu → o sahnede dogal_akis başarısız, eski kesik yönteme düşüyordu (v1 videoda bölüm 3 ve 7). Artık sahne kaydı da en iyi denemeden. Yeni araç ses_yama.py: tek cümleyi yeniden okutup sahne kaydına yamalar (bütün sahneyi okutmak yeni hatalar doğuruyordu). Metin: 103 "Böcek ve leşle de besleniyor.", 204 "Rehbere göre boz ayı saldırırsa: çanta sırtta, yüzüstü yat."
- 13.12.2026 10:50 — Bölüm 3 ve 7 düzeltilmiş programla okundu; kalan 101 (metin: "Rehbere göre boz ayı karışık beslenen bir hayvan.") ve 193 ses_yama.py ile tek tek okutulup sahne kaydına yamandı. 220/220 uygun, 8/8 bölüm doğal akış tamam. Video kuruluyor.
- 13.12.2026 11:30 — Tam video v2 (15:06): son_kontrol 219/220 (088 "mezralara"→"mezarlara", large-v3 de birebir değil). Metin: "ayının mevsimlik yerleşimlere ve köylere itilmesiyle" (kaynak: mevsimsel kullanılan bölgeler/mezralar). Kare sayfası temiz. Video 543 MB, gönderim sınırı 500 MB → izleme kopyası (3,2 Mbps) hazırlanıyor.
- 13.12.2026 12:00 — Kanal sahibi: "çok çiçek böcek gökyüzü boş görsel var, birebir aynı mı yaptık?" Sayım: 220 cümlede 93 ayı, 41 kart, 86 genel doğa → FAUNABLINK değil. Kurulum durduruldu. Düzeltme: (1) görüntü ajanı genel doğa parçalarını NPS ayı aralıklarıyla değiştiriyor (hedef kartsız cümlelerin ≥%75 ayı), (2) gerilim müziği bütün videoya (eskiden ilk dakika dışında kuş ambiyansı 0,05 vardı; FAUNABLINK #10 kaçmıştı).
- 13.12.2026 11:55 — Kanal sahibi: "Yine abone ol geçiyor, kitle burada gider diye konuşmadık mı." 070 (vaat) ve 071 (abone ol, 3:56) çıkarılacak; görüntü ajanı bitince ses+çekim+plan numaraları birlikte kaydırılacak. metin_kontrol artık uzun videoda her abone/vaat cümlesine HATA veriyor.
- 13.12.2026 12:01 — Kanal sahibi: "Eksik ne varsa aynısını yap, kavga videosu dahil." Karar: (1) ayı–ayı kavga görüntüsü serbest (kanal sahibi kararı; yalnız kanlı/yaralı yakın plan yok — YouTube yaş sınırı), (2) yeni sahne "VII. Ayılar birbiriyle kavga edince" 50–60 cümle → video ≈18–19 dk (rakip 18–27), (3) kapanışta gün batımı siluet, (4) gerilim müziği bütün video, (5) konu hayvan oranı ≥%75, (6) sözlü abone yok. Senarist ve görüntü ajanı çalışıyor; sonra bilgi kontrolü → yeni sahne seslendirme → kurulum.
- 13.12.2026 12:07 — Kanal sahibi: "Eksik var mı rakiplerle alakalı?" Analizle karşılaştırma: harita/yol kartı ✔, altın rakam kartları ✔ (40), numaralı bölüm kartı ✔. Eksik: gece kamera tuzağı, havadan çekim, araştırmacı sahneleri, arşiv fotoğrafı/gravür → görüntü ajanına eklendi. Çok dilli dublaj ve haftada 4 uzun video: kanal sahibine soruldu.
- 13.12.2026 12:12 — Bilgi kontrolü (VII kavga sahnesi): tur 1 RET (8 madde: Katmai/Brooks çerçevesi düşmüş genellemeler, çiftleşme tarihi VI. sahneyle çelişki, "rehber" atıf karışıklığı, "çok nadir"), patron düzeltti; tur 2 ONAY, dogruluk 9, guvenlik 9. 070/071 (vaat+abone) çıkarıldı, sahne_02 kaydından 115,57–128,51 sn kesildi; ses yeniden numaralandı (toplam 279 cümle). VII seslendiriliyor.
- 13.12.2026 12:16 — Kanal sahibi: "Paleozdan eksik var mı?" Var olanlar: yer+zaman soğuk açılış, Roma rakamlı bölüm kartı, SANILAN/GERÇEK (karsilastir), gravür kapak + imza, gömülü altyazı. Eklenen: sağ altta "AVLU" köşe imzası (video.py filigran), merak uyandıran bölüm adları (I. Bal Kokusu … VII. Şelale Kavgası, Epilog · Patikaya Dönüş; eski soru adları ad_soru alanında), yer/isim alt bandı ve açıklama şablonu (merak paragrafı + BÖLÜMLER + gruplu kaynak) kurulumda. 4K yok: kaynak görüntü 1080p, disk yetmez.
- 13.12.2026 12:26 — Kanal sahibi (teyit): "Her şey iki kanala göre eksiksiz, kitleyi kaybedecek şeyleri çıkar." Metin editörüne izleyici kaybı denetimi verildi: atıf yükü (≈80 "rehbere göre/yazıyor/diyor/derleme"), tekrar, tempo, çekince cümleleri, bölüm köprüleri, rakip anlatım teknikleri. Çıkan metin değişiklikleri bilgi kontrolünden geçip ses_yama ile tek tek seslendirilecek.
- 13.12.2026 12:30 — Metin editörü (izleyici kaybı denetimi): RET, kanca 6, anlatım 6 (99 atıflı cümle, tekrarlar, kapanışta özet, 84 anlamsız cümle, 3 bölümde 40 sn+ soru boşluğu, bölüm köprüleri eksik). Patron tabloyu uyguladı: 73 cümle silindi, ≈60 sadeleşti (eski_yazi alanında), 4 köprü soru eklendi; çekinceler açıklamaya taşınacak. Sonuç ≈13 dk → rakip süresi (18–27) için yeni sahne "VIII. Gerçek Karşılaşmalar" (FAUNABLINK "Yedi Gerçek Karşılaşma" kalıbı) yazdırılıyor; sadeleşen cümleler bilgi kontrolünde. Sahne sırası değişmedi (kanca "kovana neden yürüyor?" ile I. bölüme bağlanıyor). Seslendirme bütün metin bitince tek seferde yapılacak; VII seslendirmesi durduruldu.
- 13.12.2026 12:36 — Bilgi kontrolü (sadeleşen cümleler): RET (dogruluk 7, guvenlik 6) — silme turu "Amerikan rehberi / garanti yok / kime başvurmalı" çerçevesini videodan düşürmüş, ≈10 cümle atıfla birlikte çekincesini kaybetmiş (Şavşat, bazı ayılar, Amerikan parkları, mısır). Patron 15 maddenin hepsini uyguladı: çerçeve cümlesi + yerel adres cümlesi geri geldi, çekince kelimeleri eklendi. metin_kontrol 0/0.
- 13.12.2026 12:37 — Bilgi kontrolü tur 2: ONAY (dogruluk 9, guvenlik 9). Yol/baraj tekrarı giderildi.
- 13.12.2026 12:41 — Senarist: "VIII. Gerçek Karşılaşmalar" (70 cümle, 8 NPS olayı). Türkiye olayları yazılamadı: aa.com.tr, trthaber.com, dha.com.tr vb. ortamın ağ izninde yok (403). VII sonu köprüsü "Gerçek karşılaşmalarda insanlar ne yaptı, ayılar ne yaptı?" oldu (Montana sorusu VIII sonunda). Toplam 276 cümle, tahmini ≈20,7 dk. VIII bilgi kontrolünde.
- 13.12.2026 12:44 — Bilgi kontrolü VIII tur 1: RET (dogruluk 7, guvenlik 6): derece kaymaları (known/seriously/significant/pawed), doğrulanmamış post iddiası, sprey iki hikâyede de işe yaramamış gibi. Patron hepsini uyguladı + sprey önerisi cümlesi; tur 2 gönderildi.
- 13.12.2026 12:45 — Bilgi kontrolü VIII tur 2: ONAY (dogruluk 9, guvenlik 8 → grup önerisi cümlesi eklendi, kaynak Yellowstone 2020 bildirisi). Metin tamam: 10 sahne, 277 cümle, metin_kontrol 0/0. Bütün video (kanca hariç, kanca onaylı kayıt korundu) tek seferde seslendiriliyor.

- 13.12.2026 13:03 · Kanal sahibi: "Evet ikinci kapağı yap, Shorts kalsın". kapak_F.jpg (FAUNABLINK tarzı, gerçek ayı + NPS yürüyüşçü dekupesi, KAÇMA! / AT KADAR HIZLI) yapıldı; telefon boyu okunuyor. A/B: P3 – F. 2 Shorts plandan çıkmadı.

- 13.12.2026 13:13 · Kanal sahibi: "O kapağı yapay zekayla yapıyordu birebir aynı özelliklerde yap". nano-banana-pro 2 aday (≈0,30 $): F1 koşan ayı + kaçan yürüyüşçü → kapak_F.jpg (KAÇMA! + SEN oku); F2 yedek. Gerçek görüntülü sürüm kapak_F_gercek.jpg olarak saklandı. A/B: P3 – F.

- 13.12.2026 13:15 · Kanal sahibi: "Kapak güzel ama yazıda aynı metot olsun". Rakibin 25 kapağı indirildi, ölçüldü (gölgesiz düz kırmızı/beyaz, ortalı 1–2 satır, büyük harf ≈%12–15, özne kelimesi beyaz, ince ok). kapak_fb.py yazıldı; kapak_F.jpg = beyaz SAKIN + kırmızı KAÇMA! + ince ok.

- 13.12.2026 13:39 · Görüntü ajanı VII–VIII için 114/114 parça getirdi (6 kavga, 2si gerçek şelale kavgası; kan yok). 76 parça lisansı şüpheli (BSCH 30, LCCOAST 40, GTSH 6: jenerikte dış katkı). Kanal sahibi kararı: "Kullan". Açıklamaya film katkı kredileri eklendi; şikâyet gelirse sahne kısaltılır. cekimler.json v3 kuruldu (278 cümle, ub_/uy_ kartları).

- 13.12.2026 13:52 · 70 yeni parçada sinema bandı bulundu, 16:9a kırpıldı; kartlar yeniden basılıyor.

- 13.12.2026 14:32 · Metni değişen cümlelerin kartları tarandı: g3_051 ve g3_198 kaynak etiketi derleme→NPS rehberi (kaynak_eslesme N2), g3_119 "VERİ YOK"→"VERİ EKSİK", g3_210 "YALNIZCA" kaldırıldı. Kartlar yeniden basıldı.

- 13.12.2026 14:40 · Kaynak arşivcisi Tur 7: 278/278 eşlendi (213 TAMAM, 12 KISMEN, 0 YOK). SORUNLU 7 madde → 10 cümle düzeltmesi hazır (19, 81, 101, 113, 131, 132, 136, 153, 155, 203 + g3_176 kartı); seslendirme bitince uygulanıp ses_yama ile okutulacak.

- 13.12.2026 14:47 · Seslendirme 2 saat sınırına takılıp durdu (0–7 bitti, 8 yarıda). Bilgi düzeltmeleri uygulandı (19, 81, 101, 113, 131, 132, 136, 153, 155, 203; metin_kontrol 0/0). seslendir_bulut.py --sahne seçeneği eklendi. ses_yama: 19 31 81 95 101 113 131 132 136 146 153 155 164 178; ardından --sahne 8 9.

- 13.12.2026 16:59 – Son kontrol 1. tur: 2 KALDI (açıklama 8617 karakter; 67, 84, 205, 238 okuma farkı). Açıklama 4879 karaktere indirildi (kaynaklar adres odaklı kısaltıldı, tam liste senaryo.json kaynaklar_tam; eski açıklama aciklama_eski_uzun). 4 cümle ses_yama ile fark 0. Video yeniden kuruluyor.

- 13.12.2026 18:11 — Kanal sahibi: "eksiksiz bütün metni bu şekilde yaz" (rakip transkriptleri: kanal/veri/rakip_anlatim_2026-12-13.md). Senarist v4: 154 cümle, 2133 kelime, ort. 13,9 kelime, "Düşün" 1, ";" 1, nefes 2. Giriş kanal sahibinin onayladığı metin. Kapanış FAUNABLINK+Paleoz (halka, yorum sorusu, kangal son ekran yönlendirmesi, bahçe yılanı, en son cümle abone). metin_kontrol abone kuralı: yalnız son cümlede serbest. 0 HATA, 1 UYARI (ilk soru 26. sn — onaylı giriş, kabul). Eski metin senaryo_v3.json, eski sesler ses_v3/, eski çekim planı cekimler_v3.json; çekimler boz5_remap.py ile taşındı (154 çekim, 284 alt çekim; açılış ayı yüzü px_yuz_b, abone cümlesi gün batımı). Müzik: kanal sahibi incompetech.com iznini verdi → Kevin MacLeod 'Deep Haze' + 'Despair and Triumph' (Paleoz'un parçaları, CC BY 4.0, atıf açıklamada). Seslendirme ve bilgi kontrolü paralel başladı.

## 13.12.2026 18:15 – v4 metin, bilgi kontrolü 1. tur: RET
- 11 madde geldi: kıl örneği yılı yanlıştı (2018 yayın yılı, örnekler 2008–2014), "bu yüzden / yani / sonuç olarak / çünkü" bağlarında kaynakta olmayan nedensellik vardı, tasma atfında fiil kaymıştı, 600 kg kapsamı ve "burun buruna" abartı bulundu.
- Patron 13 cümleyi düzeltti: 1, 2, 3, 4, 19, 21, 36, 39, 51, 55, 62, 113, 148.
- metin_kontrol: 0 HATA. Değişen cümleler seslendirme bitince ses_yama ile yeniden okunacak.
- 2. tura gönderildi.

## 13.12.2026 18:16 – v4 metin, bilgi kontrolü 2. tur: ONAY
- Puanlar: doğruluk 9, güvenlik 9.
- [39] için gelen küçük öneri uygulandı ("açıklanabilir" kalıbı).
- Yükleme listesine not: bitiş ekranına kangal–kurt videosu eklenmezse [151] yanlış olur.

## 13.12.2026 18:40 – Giriş "çarpıcı" sürüm (kanal sahibi: "Evet çarpıcı ol")
- [3]: "…yürüyüşçü grubundaki bir adam, patikada böyle bir ayıyı çok yakından şaşırttı. Ayı onu dizinin altından ısırdı."
- [140]: "…ayı spreyiyle uzaklaştırdı, sonra yaralı arkadaşlarının kanamasını durdurdular."
- Patron ikisini de kaynaklar/nps_glacier_highline_2024.txt ile birebir doğruladı: "surprised a bear at close range", "bitten below the knee", "used bear spray", "able to stop the bleeding".
- Yeniden okunacak cümleler: 1, 2, 3, 4, 19, 21, 36, 39, 51, 55, 62, 113, 140, 148.

## 13.12.2026 21:12 – Yayın öncesi ölçü kontrolü (kanal sahibi: "ölçülere uymayan varsa yayından önce çözelim")
- İzleme süresi: altyazıdan ölçüldü, 13,5–18,4. dakika arası 5 dakika hiç soru yoktu (VIII. bölüm, art arda 6 olay).
  - 117, 122, 128 ve 133. cümlelerin başına merak sorusu eklendi. Hepsinin cevabı devamındaki cümlelerde var, yeni iddia yok.
  - Bu 4 cümle ses_yama ile yeniden okunuyor. Önceki kurulum durduruldu, video yeniden kuruluyor.
- Tıklama oranı: F kapağındaki "SAKIN KAÇMA!" başlıktaki sorunun cevabını veriyor. Kangal kalıbında üçüncü seçenek K2 eklendi: "KAÇARSAN NE OLUR?" + "Ağaca çıkmak kurtarır mı?". Test ve karşılaştır: P3 – F – K2.
- İlk 30 sn: konuşma 0,7. saniyede başlıyor, ilk karede ayı yüzü var, rakamlar sayarak çıkıyor, 17. saniyede tarihli olay geliyor. Değişiklik gerekmedi.

## 13.12.2026 22:26 – Kanal sahibi: "sürekli video içerikleri aynı olsun", "açılış kuvvetli mi, hoş geldin rakiplerde var mı?"
- Kanal selamı ("Avludaki Komşular'a hoş geldin") açılıştan çıkarıldı. FAUNABLINK ilk 2 dakikada kanal adını hiç söylemiyor. Kural 2a/5 de güncellendi.
- Görüntü–anlatım denetimi yapıldı (154 cümle). Uyuşmayan sahneler:
  - koşucular (117–120)
  - kovan ve arıcı (11–22)
  - çit (19–20)
  - bekçi köpeği (21)
  - mısır tarlası (45–46)
  - bahçe ve çiftçi (37–42)
  - yayla sofrası (60–65)
  - Karadeniz ormanı (6, 41, 52)
- Bu sahneler için Pexels'ten yeni görüntü aranıyor. Kurulum durduruldu, eski izleme kopyası silindi (kanal sahibinde var).

## 14.12.2026 11:26 – v11 kuruldu
- 7 cümle silindi (cumle_sil.py), 5 cümle yeniden okundu, 3 çekim değişti, g3_206 kartı temizlendi. son_kontrol 15/15 (147/147 cümle, 9/1921 kelime farkı, -15,5 LUFS, açıklama 4970).
- Kare kontrolü: kesik yerleri (141, 196, 808, 886 sn), yeni klipler (980, 992 sn) ve rehber kartı (1065 sn) temiz.
- Shorts metni: metin editörüne verildi (puan için shorts ölçütü).
- 14.12.2026 11:27 Shorts metin editörü tur 1: s1 8, s2 6 → RET (s2 başlık/üst yazı mutlak, ilk cümle zayıf). Düzeltildi: s2 başlık "Dev Ayılar Şelalede Nasıl Anlaşıyor?", ilk cümle işaret dili; s1 3 cümle kısaldı. Tur 2 gönderildi.
- 14.12.2026 11:29 Shorts tur 2: ONAY (shorts 8). s2 kulak/üfleme cümleleri 3. sıraya alındı (editör notu).
- 14.12.2026 11:29 Puan: 81/100 TESLİM (doğruluk 9, güvenlik 9, kanca 8, anlatım 7, başlık 8, shorts 8, ses 8, görsel 7, teknik 8). teslim.py: 6 dosya cmp doğrulandı (disk eşiği HAT_EN_AZ_GB=2.5; 3,6 GB boş). Teslim B/C kapakları karar gereği F ve K2 ile değiştirildi (cmp). Yayın 15 Ara Salı 18:00.
- 14.12.2026 12:41 Yükleme videosu 400 MB gönderim sınırı için 1080p iki geçişli yeniden kodlandı (2,55 Mbit/sn, 365 MB, 1126 sn) ve kanal sahibine gönderildi.
- 14.12.2026 13:52 Kanal sahibi sordu: 'Kavga videosu yok mu şelale'. s2 ilk karesi yn_177 (tek ayı) → yn_166_kavga_baslangic (Brooks Şelalesi'nde iki ayı somon için yüz yüze); c1 yn_154_kavga_hucum, c8 yn_175_kavga_cene. Dikey kadrajda soldaki ayının başı üst yazı bandına yakın: gerçek önizlemede bakılacak.
- 14.12.2026 13:53 Kanal sahibi: 3. bölümdeki 'Düşün:' açılışı **kalsın**.
- 14.12.2026 15:06 v12: kanal sahibi "şelalede kavga eden ayı yok" dedi. Kavga NPS Brooks Camp Bear School 101 (429,6–435,3 sn) ağır çekim (0,6×, ara kare) yn_kavga_yavas_a/b olarak 78. cümlenin 2. yarısı + 79. cümleye kondu (≈9,5 sn kesintisiz; 606–615 sn). son_kontrol 15/15. İki Shorts kuruldu: s1 33,4 sn, s2 38,8 sn, ikisi de 15/15, 0 kelime farkı. Shorts görsel yedekleri klip karelerinden üretildi (bekçi görsel yok HATA'sı). teslim.py 10 dosya; B/C = F/K2; Shorts tarihleri 16 ve 17 Ara 18:00 yazıldı.
- 14.12.2026 15:33 v12 yükleme videosu (1080p, 365 MB, 1126 sn) kanal sahibine gönderildi; eski v11 dosyası kullanılmayacak.

- 14.12.2026 21:19 PC komutu (kanal/pc_komut_boz_ayi.md) hazır. Dosyalar Drive teslim/"17-boz-ayi-v12 (PC yükleme)" klasörüne 70 dosya olarak yüklendi (video 55 × 7 MB parça + Shorts 3+3 parça, BIRLESTIR.ps1 SHA-256 doğrulamalı); klasör sayımı 70, eksik/çift yok, parça boyutları toplamı dosya boyutlarını tutuyor.
- 14.12.2026 21:37 PC yüklemesi: uzun taslak (15 Ara 18:00 bahçe yılanıyla çakıştı), 2 Shorts planlı (16/17 Ara 18:00). Hata: Shorts açıklamalarında eski başlık "Bir Boz Ayıyla Karşılaşırsan Kaçmalı mısın?" kalmıştı (başlık teslimde değişmiş, Shorts metinleri güncellenmemiş) → shorts.json, shorts/*/senaryo.json, yukleme.txt ve teslim kopyaları düzeltildi.
- 14.12.2026 21:41 Kanal sahibi: uzun 15 Ara 15:00. PC 2. komut yazıldı (planlama + Shorts açıklama düzeltmesi + yayın sonrası).
- 14.12.2026 21:42 Kanal sahibi yılanı erteledi: boz ayı 15 Ara 18:00, yılan 17 Ara 15:00. 3. PC komutu (2. iptal).
- 14.12.2026 21:49 PC: boz ayı 15 Ara 18:00 PLANLANDI, Shorts açıklamaları düzeltildi. Yayın sonrası işler (sabit yorum, İlgili video, A/B/C kontrol) bekliyor.
- 15.12.2026 13:14 Kanal sahibi "Sil" (ham görüntüler): footage'ın 1,06 GB'ı klipler/ bağlantılarının hedefi (videonun parçaları) olduğu için silinmedi; bağlantısız 23 ham dosya (55 MB) silindi. Scratchpad'deki boz ayı geçici yedekleri de silindi. Disk 2,9 GB.
- 15.12.2026 15:08 Kanal sahibi onayı ("Evet yayından sonra sil"): teslim/17-boz-ayi (682 MB) ve teslim/16-kangal-kurt (188 MB) 15 Ara 18:20 hatırlatmasında silinecek.
- 15.12.2026 18:22 Yayından sonra (onay 15:08): teslim/17-boz-ayi ve teslim/16-kangal-kurt içindeki videolar (uzun + 2 Shorts + kangal, 908 MB) silindi; küçük metin/kapak dosyaları kaldı. Disk: 3.8G boş.
- 15.12.2026 18:36 Studio (kanal sahibi): boz ayı ilk 36 dk 0 görüntüleme, 0 beğeni, 0 yorum; listede 5/10; küçük resimde 3 kapak (A/B/C testi başlamış). Kanal 432 abone; son 28 gün 45,8 B görüntüleme, 382 saat. Karşılaştırma: kangal ilk 5 dk 1, 3 sa 5 görüntüleme (103 gösterim, TO %1,0); buzağı Shorts 6,5 sa 740.
- 15.12.2026 18:42 Kanal sahibi telefondan sabit yorumu yazıp sabitledi ("Senin oralarda ayıya ne derler?"). Görev 6a tamam; 6b (Shorts İlgili video) ve 6c (A/B/C kontrol; 18:36 ekranında 3 kapak görünüyor) PC'de kaldı.
- 15.12.2026 20:16 vidIQ (5 kredi, saatlik): boz ayı 20:05'te 50 görüntüleme, 1 beğeni, 1 yorum, VPH 48 (yayından ≈2 sa sonra). Karşılaştırma: kangal 3 sa'te 5 görüntüleme → yaklaşık 10 kat hızlı.
- 15.12.2026 20:40 vidIQ kanal denetimi (10 kredi) → kanal/veri/vidiq_kanal_denetimi_2026-12-15.md. Boz ayı başlığı YouTube'da 'Ayı Saldırısı: Efsaneler ve Milli Parklardan Gerçek Anılar' görünüyor (oEmbed); kanal sahibine soruldu.
- 15.12.2026 20:40 Kanal sahibi: başlığı vidIQ önerisiyle kendisi değiştirdi → 'Ayı Saldırısı: Efsaneler ve Milli Parklardan Gerçek Anılar'. 48. saatte tıklama oranı ve tutma eski başlıkla (ilk 2,5 sa 85 görüntüleme, 27×) karşılaştırılacak. Shorts açıklamalarındaki 'Tam video' başlığı güncellenmeli (öneri: vidIQ ile, 2×5 kredi, onay bekliyor).
- 15.12.2026 20:45 vidIQ ile (10 kredi, kanal sahibi onayı "Evet değiştir"): iki boz ayı Shorts açıklamasındaki eski başlık → 'Ayı Saldırısı: Efsaneler ve Milli Parklardan Gerçek Anılar' (yalnız description; ikisi de private/planlı). Not: Shorts 1'in YouTube başlığı artık 'Boz Ayı Hakkında Bildiğin Her Şey Yanlış! 🐻 #shorts #gerçekler' (kanal sahibi değiştirmiş). Yerel shorts.json/yukleme.txt güncellendi.
- 16.12.2026 09:49 YAYINDA: uzun video (GsSjruMpXZ4) yayında; Shorts 1 16 Ara 18:00, Shorts 2 17 Ara 18:00 YouTube'a yüklü ve planlı. Bekçi yeniden üretmez; yüklenmiş dosyalar değişmez.
