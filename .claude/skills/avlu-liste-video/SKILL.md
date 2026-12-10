---
name: avlu-liste-video
description: Avludaki Komşular liste formatı ("Kirpinin bilmediğin 3 sırrı", "Bahçende görüp korktuğun 5 hayvan") Shorts'u planlar: madde seçimi, her madde için ilk kare ve tezat, sıralama (en şaşırtıcısı sonda değil 1. ve son sırada), süre ve maliyet. Kanal sahibi 2 videoluk deneme onayladı. "Liste videosu", "3 sırrı", "5 hayvan" dendiğinde kullan.
---

# Avlu liste videosu

1. Konu HM ≥9 olmalı; liste başlığı da HM'den geçer. Deneme sayısı: 2 video; üçüncüsü ancak ilk ikisinin 7 günlük sonucu kanal medyanını geçerse.
2. Madde seçimi: 3 madde (≤35 sn) ya da 5 madde (≤55 sn); her madde tek cümlede anlaşılır, her biri bilgi kontrolünden geçer.
3. Sıra: en görsel/şaşırtıcı madde 1. sıraya (ilk kare onun sonucu), ikinci en güçlü son sıraya; son kare ilk kareye döner.
4. Her madde için 2–3 sahne, 2,5–3,3 sn kesme, numara rozeti ekranda.
5. Üretim `avludaki-komsular-yeni-video` hattıyla yapılır; konu ve ≈5 $ harcama üretimden önce kanal sahibine sorulur.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
