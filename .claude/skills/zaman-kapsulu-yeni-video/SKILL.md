---
name: zaman-kapsulu-yeni-video
description: Zaman Kapsülü (@zamankapsulu90, Türkçe nostalji + "ya olsaydı" Shorts kanalı, sunucu karakter Kapsül) için yeni Shorts üretir — konu seçimi, senaryo, bağımsız bilgi kontrolü, nano-banana-pro görseller, Kling klipler, Puck seslendirme, kurgu, son kontrol, ofis onayı ve teslim. Kanal sahibi "Zaman Kapsülü", "ZK", "yeni kapsül", "ya olsaydı", "nostalji videosu" ya da zaman-kapsulu klasöründeki bir videonun düzeltilmesini istediğinde kullan. Avludaki Komşular videoları için KULLANMA.
---

# Zaman Kapsülü — yeni Shorts

Önce oku: `zaman-kapsulu/README.md` (kimlik, kırmızı çizgiler), `zaman-kapsulu/kanal/analiz/ANALIZ.md` (format kuralları), `zaman-kapsulu/kanal/dersler.md`. Ortak Kling/görsel dersleri: `.claude/skills/avludaki-komsular-yeni-video/references/dersler.md` (4 Ara).
Kanal sahibiyle Türkçe, kısa konuş; her cevabın başına İstanbul saatiyle tarih ve saat yaz (`TZ=Europe/Istanbul date`). Kişisel bilgilerini hiçbir dış servise gönderme. Para harcayan işler kanal sahibinin "başla/yap"ı ile; maliyeti söyle, `kanal/butce.md`'ye yaz.

## KESİN KURAL — ilk kare ve kapak (izlemeye devam)
**KESİN KURAL (kanal sahibi, 6 Ara): İlk kare ve kapak ilgi çekici olmalı; birinci hedef izlemeye devam oranı.** İlk kare yalnız "anlaşılır" değil, kaydırmayı durduracak kadar çarpıcı olur: büyük, net nesne (180×320 px küçük önizlemede okunur), güçlü duygulu yüz, hareket/an (havada uçan nesne, abartılı durum). Kapak ilk kareyle aynı karedir; yazı en çok 2 kısa satır, yüze/saça değmez. Her videoda en az 2 ilk kare adayı üretilir ve görsel denetçiye küçük önizlemeyle karşılaştırmalı gösterilir; "orta güçte" denen ilk kare kullanılmaz. Klip parası ilk kare + kapak ONAY'ından sonra harcanır. Ölçüt: izlemeye devam %60+ (ZK4: %28 → ilk saniye sorunu).

## KESİN KURAL — denetim
Denetçilere (kalite kontrol / metin editörü / bilgi kontrol / görsel denetçi, işe göre) göstermeden hiçbir dosya kanal sahibine gönderilmez, yayına hazır denmez. Onaylı videoya sonradan yapılan her düzeltme, kapak ve kanal görselleri dahil. Denetim RET verirse düzelt ve yeniden göster.

## Para kazanma politikası (zorunlu; ayrıntı `kanal/dersler.md` 5 Ara)
Konu seçerken iskelet türünü (a ya olsaydı / b nostalji neden / c bilmiyordun / d eski–yeni / e Kapsül hikâyesi) son yayınlanan videodan farklı seç; Kapsül'ün tepkisini değiştir; uzman tavsiyesi yok. Onay dosyasına "Önceki iki videodan farkı:" satırı yazılır, metin editörü yoksa RET verir.

## Format kuralları (7 Ara, zorunlu)
README "Format kuralları" bölümünü uygula: tür f "nasıl çalışırdı" öne; Kapsül "Kapsül 1994'te" serisinde birinci ağızdan konuşan dönem vlogcusu; 1–2 sn'de hareket; başlık 3–5 kelime + 1 emoji; tür döngüsü a–f.

## Kanal ayrımı (zorunlu)
- Dosyalar yalnız `zaman-kapsulu/` altında. Avlu'nun `hayvan-kanali/kanal/` dosyalarına ZK kaydı yazma.
- `senaryo.json` her zaman `"imza"` alanı taşır (Zaman Kapsülü imzası); yoksa video.py Avlu imzasını açıklamaya ekler. Teslimden önce `grep -c AVLU yukleme.txt` = 0.
- Aynı video iki kanala gitmez; Avlu'da ZK tanıtımı yok.

## Araçlar
Ortak betikler `hayvan-kanali/` içinde; ZK klasörleri onlara `yeni-kanal/zkN-konu` yoluyla görünür (bağlantı). Python: scratchpad venv (faster-whisper), `HF_HUB_DISABLE_XET=1`.

| Adım | Komut (hayvan-kanali/ içinde) | Maliyet |
|---|---|---|
| Görsel | `NANO_MODEL=google/nano-banana-pro NANO_COZ=2K NANO_ORAN=9:16 python nano.py yeni-kanal/zkN <ad> "<istem>" ref_kapsul.jpg` → `adaylar/` | ≈0,15 $ |
| Düzeltme | aynı görseli referans verip nano-pro "keep exactly…, change only…" (Kontext ağız/yazı işlerinde güvenilmez) | ≈0,15 $ |
| Klip | `python klip.py yeni-kanal/zkN --onay <ad>` — her klip AYRI süreçte paralel; `gorsel_denetim.txt` "ad: KABUL" ister; yalnız cekimler.json'da kullanılan klip üretilir; `"bitis": "ayni"/"yok"/<görsel>` | 0,35 $ |
| Ses | `python seslendir_bulut.py yeni-kanal/zkN [--cumle i ...]`, sonra `ses_orijinal/`'e kopyala ve `atempo=1.12` | az |
| Nesne (isteğe bağlı) | Blender `bpy` (yazısız, sayısı birebir nesne; ayrıntı `kanal/dersler.md` 6 Ara) | 0 $ |
| Video | `python3 hat.py uret yeni-kanal/zkN` → `python efekt_ekle.py yeni-kanal/zkN` → `python son_kontrol.py yeni-kanal/zkN` | yok |
| Efekt | `python freesound.py ara "q" --sure 0` / `indir id --klasor sesler/efekt/freesound` (yalnız CC0; KAYNAK.md'ye yaz) | yok |

## Akış ve kapılar
0. **HERKES MERAK EDER Mİ? TESTİ (10.12.2026, zorunlu):** README md. 15 — 5 soru × 0–2; yalnız 9–10 üret, 6–8 yeniden çerçevele, 0–5 üretme; puanı onay kaydına yaz.
1. **Konu:** `kanal/analiz/3_elestiri_konu_havuzu.md`. Nostaljide "bilmiyordum testi" (30+ yaş 3 kişiden ≥2'si bilmiyor) + ≥1 güvenilir kaynak. Enflasyon/fiyat karşılaştırması = siyaset riski, seçme.
2. **Senaryo** (`senaryo.json`, örnek `videolar/zk1-sifir`): 7–8 cümle, ≤10–12 kelime, yazi'da rakam ve "ise" yok, kanca iddia, son cümle farklı bir espri; `kanca` başlığı tekrar etmez; `aciklama` + yorum sorusu; `imza`; `beyan`; `kaynaklar`; Türkçe etiketler.
3. **Bilgi kontrolü** (avlu-bilgi-kontrol ajanı): ONAY gelmeden görsele para yok. "Ya olsaydı" hesapları en düşük ve en yüksek girdiyle denenir; çekinceler ("yaklaşık", "çoğu zaman").
3b. **İLK KARE KAPISI (zorunlu, Avlu verisi):** ilk sahnenin görseli videonun en çarpıcı SONUCU olur, hazırlık sahnesi değil. Görsel denetçiye YAZISIZ ilk kare gösterilir: "0,5 sn'de ne görüyorsun?" Cevap konuyu söylemiyorsa RET; bu kapı geçilmeden klip parası harcanmaz. İlk kareden tek bakışta gösterilemeyen konu seçilmez. Ayrıntı: `kanal/dersler.md` 5 Ara (Avlu aktarımı).
3g. **DÖNGÜ + VURGU + YAZILI SORU (10.12.2026):** senaryo.json'a "vurgu_kelimeler" (her cümleden bir anahtar kelime, küçük harf) ve "son_soru" (≤5 kelime, ör. "Sizin evde de var mıydı?") yazılır; son klip ilk kareyle aynı kadraj/poza dönecek şekilde istenir ("ends in the same pose and framing as the first shot, looking into the camera, a small silent wink"). Seste soru yok. README md. 16.
3f. **SON KARE + SABİT YORUM (09.12.2026):** son sahnenin klip istemine "in the last second he looks into the camera and gives a small wink and a tiny wave" eklenir (sessiz, yazısız); yukleme.txt SABİT YORUM ikinci satırı "Kapsül her Pzt-Çar-Cum 19:00'da yeni bir 90'lar sırrıyla geliyor ⏳". Yüklerken "İlgili video" = bir önceki kapsül (README md. 14).
3e. **KANCA KLİBİ SEEDANCE 2.0 (08.12.2026 22:30, kanal sahibi "evet yap"):** ilk çekimin Kapsül'lü klibi `python3 zaman-kapsulu/araclar/seedance_klip.py zaman-kapsulu/videolar/zkN s1a --onay` ile üretilir (≈0,90 $, 720p); kalan klipler Kling (`klip.py`). İstemde serbest nesneler için "stays still, does not move toward the camera" yaz (A/B'de film şeridi kameraya akan banda dönüştü). Görsel denetçi kanca klibini ayrıca KABUL eder. Video bütçesi ≈ +0,55 $.
3d. **KARAKTER REFERANSLARI (08.12.2026, denetçi KABUL):** Kapsül'lü her görselde nano.py'ye sırayla `ref_kapsul.jpg`, `kapsul_yuz.jpg` (ön nötr + gülen + şaşkın, kırpılmış), gerekirse `kapsul_govde.jpg` (tam boy ön/3-4/yan) verilir; dosyalar `kanal/karakter/` → video klasörünün `gorseller/`ine kopyalanır. Tam yüz sayfasındaki yan portre ve sağ alttaki eğik yüz referans DEĞİL (gözlük kayması, uzun çene).
3c. **RAKİP KONTROL LİSTESİ (08.12.2026):** metin editörü ve görsel denetçiye README "Rakip yöntemleri kontrol listesi"nin 9 maddesini tek tek işaretlemeleri söylenir (özellikle: kapanışta sözlü çağrı yok, son cümle en büyük sonuç; her bilgi cümlesinde `dayanak`; 4–5 bilgi videosunda bir mini hikâye).
4. **Görsel** → **görsel denetçi** (avlu-gorsel-denetci): yazı taşıyan nesnelerde (banknot, ekran, takvim, devre kartı, ambalaj) nesnenin kendi tarifine "blank, no digits, no labels"; ikinci kişi yalnız "hand, nothing above the wrist". Başlangıç/bitiş kareli klipte bitiş karesi başlangıç karesi referans verilerek üretilir.
5. **Klip** → saniyede 2 kare sayfasıyla kontrol; dönüş/arka çevirme varsa `kt` ile ön yüzlü aralık.
6. **Ses + çekim planı** (cekimler.json: cümle başına bir çekim, ilk cümlede 2 görsel). Espri kelimesinin üstüne efekt koyma (≤-20 dB ya da kelimeden sonra).
6b. **Beluga temposu (5 Ara, kanal sahibi: "Belugayı videolara ekle" — ZORUNLU):** ses ve çekim planı bitince `python3 zaman-kapsulu/araclar/beluga_bol.py zaman-kapsulu/videolar/zkN [JSON özel]` (her çekim ≤1,45 sn alt çekim, dönüşümlü kz+0,3 yakınlaştırma vuruşu; yedek `cekimler_beluga_oncesi.json`; özel ör. `'{"s8":{"q":3,"bas":0.8}}'` = o klibe 3 parça, 0,8 sn'den başla) → `python3 zaman-kapsulu/araclar/beluga_ses.py zaman-kapsulu/videolar/zkN` (her alt kesmeye -23 dB kısa olay sesi, `"beluga": true`; hedef ilk 10 sn ≥8 ses olayı). Son kuyruk `bitis_sn` 1,3 = Kapsül tepki karesi. Ses dosyası değişirse ikisini yeniden çalıştır. Kurallar: Avlu `references/zack_tarzi.md` "Beluga katmanı" madde 1–2, 4 (birebir taklit yok).
7. **Video + son kontrol** BÜTÜN TESTLER GEÇTİ; kare sayfasıyla gözle bak.
8. **Denetim (kanal sahibi kuralı: denetçiye göstermeden hiçbir değişiklik teslim edilmez; onaylı videoya sonradan yapılan küçük düzeltmeler dahil):** avlu-kalite-kontrol + avlu-metin-editoru paralel → ikisi de ONAY. Kayıt `kanal/onaylar/zkN-konu.md`.
8b. **Paketleme:** açıklamanın 2. satırı önceki ZK videosuna yönlendirme; sabit yorum "…olan arkadaşını etiketle 👇" ile biter. Veri: ilk 5 saat yanıltıcı, hüküm 24/72 sa.
9. **Teslim:** videoyu `zkN_<konu>.mp4` olarak kopyala, kanal sahibine gönder; başlık/açıklama `yukleme.txt`; AI beyanı Evet; kitle "çocuklar için değil". Yayın: kanal 4 hazır videoyla açılır, sonra haftada 2–3.
10. Dersleri `kanal/dersler.md`'ye, harcamayı `kanal/butce.md`'ye yaz; commit + push.
