---
name: seri-planlayici
description: Format geliştirme: kanal medyanının ≥2–3 katı giden bir videodan 5 bölümlük seri planı çıkarır (konu, başlık, ilk kare, HM puanı, yayın sırası) ve seriyi oynatma listesi + sabit yorum köprüleriyle bağlar. "Seri yap", "devamını getir", "bu tuttu, ne yapalım" dendiğinde kullan. Argüman: kanal + kazanan video.
---

# Seri planlayıcı

1. Kazanan videonun neden kazandığını ayıkla: konu kalıbı, kanca, format, süre (Windsor verisiyle; reklam izlenmesi kazanım sayılmaz).
2. Aynı kalıpla 8 aday üret, HM ile puanla, ≥9 olan en iyi 5'i seç. Aynı hayvan/cihaz/dönem art arda gelmesin; tekrar hissi verme.
3. Her bölüm: başlık, ilk kare, tezat cümlesi, tehlike→çözüm özeti, tahmini maliyet.
4. Bağlama: oynatma listesi adı, her Short'un sabit yorumunda "Sıradaki: …" köprüsü, son ekran yazısı.
5. Yayın sırası: en güçlü bölüm 1. değil 2. sıraya (ilk bölüm kazananın devamı olarak zaten ilgi görür), aralar 2–4 gün.
6. Üretim kararı ve harcama kanal sahibinde; planı kanal oturumuna kullanıcı isterse ilet.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
