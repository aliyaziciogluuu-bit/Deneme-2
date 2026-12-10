---
name: trend-radar
description: Araştırma masası: dört kanal için haftalık gündem, mevsim ve yıl dönümü takvimi çıkarır; YouTube arama önerileri ve rakip patlamalarından konu adayı toplar, HM ≥9 olmayanı eler. "Trend", "gündem", "bu hafta ne çeker", "takvim" dendiğinde kullan. Argüman: kanal adı ya da 'hepsi', isteğe bağlı hafta sayısı.
---

# Trend radarı

1. Önümüzdeki 2–6 haftanın takvimi: resmî/özel günler (yılbaşı, Sevgililer Günü, okul tatili), mevsim olayları (ilk kar, ayaz, bahar, sıcak hava), yıl dönümleri (Zaman Kapsülü için teknoloji/kültür ilkleri — siyaset ve gerçek ünlü yok).
2. YouTube arama önerileri: `https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=tr&q=...` erişilemiyorsa www.youtube.com sonuç sayfasından ytInitialData ile ilk 20 başlığı oku. Tohum kelimeler kanalın konu havuzundan.
3. Son `rakip-takip/rapor/*.md`'deki patlayan videolardan kalıp çıkar (kopyalama değil).
4. Her aday için: yayın penceresi (en geç X tarihinde yayında olmalı → üretime başlama tarihi), HM puanı, hangi patlama sırrına uyduğu.
5. HM < 9 olanları listeden at. Kalanları kanal başına en fazla 5 aday olarak ver; kullanıcı isterse kanal oturumuna ilet.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
