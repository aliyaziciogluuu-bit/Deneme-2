---
name: em-insanlar-ne-soruyor
description: Evdeki Makine için insanların ev aletleri hakkında Google ve YouTube'da en çok sorduğu soruları toplar (otomatik tamamlama önerileri, 'insanlar şunu da sordu' kalıpları), güvenlik kuralına ve HM testine göre eleyip konu adayı yapar. "İnsanlar ne soruyor", "cihaz soruları", "arama soruları" dendiğinde kullan. Argüman: cihaz adı ya da 'hepsi'.
---

# Evdeki Makine: insanlar ne soruyor

1. Tohumlar: cihaz adı + "neden", "nasıl çalışır", "içinde ne var", "normal mi", "ses yapıyor", "su akıyor" (kombi, buzdolabı, çamaşır makinesi, bulaşık makinesi, mikrodalga, klima, termosifon, su ısıtıcı, sigorta, ütü…).
2. Öneri kaynakları: YouTube arama sonuç sayfası (www.youtube.com, ytInitialData) ve erişilebiliyorsa arama öneri uç noktası. Erişim yoksa kullanıcıdan Google arama ekranı görüntüsü iste.
3. Ele: tamir/söküm tarifi gerektiren sorular ("kendim nasıl tamir ederim", gaz/elektrik müdahalesi) konu olmaz; "neden/nasıl çalışır" açısına çevrilebiliyorsa çevir, gerekirse "yetkili servis" notu.
4. Her soru: kesitle gösterilebilir mi (3D model var mı → `/em-model-kutuphanesi`), efsane var mı, HM puanı.
5. HM ≥9 olan en fazla 10 aday, cihaz başına gruplanmış.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
