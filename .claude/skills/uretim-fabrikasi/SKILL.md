---
name: uretim-fabrikasi
description: Bir kanal için haftalık seri üretim planı kurar: hedef yayın sıklığı, konu havuzundan HM ≥9 konuların sıraya alınması, toplu senaryo/görsel/ses/kurgu aşamaları, kalite kapıları, yayın takvimi ve haftalık bütçe. Düzenli ve yüksek hacimli yayın için. "Üretim planı", "haftalık plan", "daha sık yayın", "fabrika" dendiğinde kullan. Argüman: kanal + haftalık hedef sayı.
---

# Üretim fabrikası

1. Kapasite: kanalın son 4 haftadaki üretim süresi ve video başı maliyeti (`/butce-muhasebe`). Hedef sıklık ile bütçe tavanını karşılaştır; sığmıyorsa sığan sayıyı öner.
2. Hat: Pazartesi konu kilidi (HM ≥9, bilgi kontrolü kaynakları) → toplu senaryo → toplu görsel/3D → toplu ses → kurgu → `/kanca-doktoru` ve `/yayin-oncesi-denetim` → planlı yükleme. Her aşama kanalın kendi üretim skill'i ve görevlileriyle yapılır.
3. Takvim: kanalın yayın kuralları (günde en fazla yayın, uyarı videoları art arda değil, mevsim/gündem tarihleri) ile hafta planı tablosu.
4. Tampon: her zaman en az 3 hazır video; tampon düşerse sıklığı azalt, kaliteyi değil.
5. Haftalık bütçe toplamı kanal sahibinin onayına sunulur; onaysız üretim yok.
6. Çıktı: `KANAL/kanal/uretim_plani_HAFTA.md` (kanal oturumunda) + kullanıcıya özet.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
