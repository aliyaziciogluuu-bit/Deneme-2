---
name: cok-dilli-ses
description: Uluslararası departman: Avlu ve Evdeki Makine (gerekirse Zaman Kapsülü) videolarına aynı video üzerine ek dil ses parçası (İngilizce vb.) ve çevrilmiş başlık/açıklama hazırlar; YouTube 'çok dilli ses' ve otomatik dublaj seçeneklerini karşılaştırır. "İngilizce ses", "dublaj", "çok dilli", "yurt dışı" dendiğinde kullan. Argüman: kanal + video.
---

# Çok dilli ses

1. Önce ücretsiz yol: Studio'da otomatik dublaj kanal için açık mı, hangi dillerde? Kullanıcıya kontrol ettir.
2. Elle parça: Türkçe senaryoyu hedef dile çevir (bilgi kontrolünden geçmiş metin; birimleri ve yerel ifadeleri uyarla), süreyi koru (±%5). Ses üretimi para harcar → onay.
3. Ses parçası: kanalın kendi ses aracıyla, aynı süre ve kurgu noktalarına hizalı WAV/MP3; altyazı dosyası (SRT) hedef dilde.
4. Studio > Altyazılar > Dil ekle: çevrilmiş başlık ve açıklama + ses parçası. Ayrı kanal ya da yeniden yükleme yok (özgün olmayan içerik riski).
5. Önce en iyi 3 videoda dene, 30 gün sonra `/yayin-sonrasi-48s` ile ülke kırılımına bak; işe yaramazsa bırak.
6. Ekrandaki Türkçe yazılar varsa not düş: ses değişir, görüntüdeki yazı kalır.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
