---
name: dw-canli-yayin
description: Dream Window için 7/24 (ya da uzun süreli) canlı yayın planı hazırlar: hangi sahneler döngüde döner, yayın yazılımı (OBS/ffmpeg), sürekli açık kalacak bilgisayar ya da sunucu seçenekleri ve maliyeti, başlık/açıklama, YouTube canlı yayın kuralları ve telif. "Canlı yayın", "7/24", "live stream" dendiğinde kullan.
---

# Dream Window canlı yayın

1. Ön koşul: kanalda canlı yayın özelliği açık mı (telefon doğrulaması, 24 saat bekleme) — kullanıcıya kontrol ettir.
2. İçerik: yalnız kanalın kendi sahneleri (en iyi izlenme oranı olan yağmur/fırtına sahneleri önce), sesler lisanslı; döngü listesi ve sahne başı süre.
3. Altyapı seçenekleri (maliyetiyle, harcama onaya tabi):
   - Kullanıcının bilgisayarında OBS (ücretsiz, bilgisayar sürekli açık kalmalı).
   - Küçük bir bulut sunucuda ffmpeg ile RTMP yayını (aylık ücret; 1080p için yeterli CPU/ bant).
   Yayın anahtarı gizlidir: sohbete yazılmaz, depoya konmaz.
4. Başlık/açıklama (İngilizce): "🔴 24/7 Rainy … | Sleep, Study, Relax"; bölümler yerine sahne listesi; sabit yorum.
5. Kurallar: tekrarlayan içerik riski için yayına özgün değer (sahne geçişleri, saat/hava değişimi) ekle; telifsiz müzik yoksa müziksiz.
6. Ölçüm: eşzamanlı izleyici ve izlenme saati; `/yayin-sonrasi-48s` mantığıyla 7 gün sonra karar.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
