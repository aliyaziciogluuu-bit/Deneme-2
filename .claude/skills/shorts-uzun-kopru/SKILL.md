---
name: shorts-uzun-kopru
description: Shorts izleyicisini uzun videoya taşıyan yapıyı kurar: her Short için 'ilgili video' bağlantısı önerisi, oynatma listeleri, kanal ana sayfası bölümleri, kanal fragmanı ve son ekranlar. Para kazanma eşiğindeki izlenme saatini hızlandırır. "Shorts'tan uzuna", "ilgili video", "oynatma listesi", "ana sayfa düzeni" dendiğinde kullan. Argüman: kanal.
---

# Shorts → uzun video köprüsü

1. Envanter: Windsor'dan kanalın Shorts ve uzun videoları (başlık, izlenme, ortalama izlenme oranı).
2. Eşleştirme: her Short için konusu en yakın uzun video (aynı hayvan/cihaz/dönem/sahne türü). Uzun video yoksa "boşluk" listesine yaz → konu havuzuna uzun video adayı.
3. Studio adımları (kullanıcı yapar): Short düzenle → "İlgili video" → eşleşen uzun video. Sabit yorumda tam video bağlantısı.
4. Oynatma listeleri: konu/seri bazlı (ör. "Bahçedeki Tehlikeler", "Kombinin İçi", "Rainy Night Ambience"); her listenin ilk videosu en iyi izlenme oranına sahip olan.
5. Ana sayfa: bölüm sırası (popüler Shorts → seri listesi → uzun videolar), kanal fragmanı önerisi.
6. Uzun videolarda son ekran: bir sonraki uzun video + abone ol.
7. 14 gün sonra Windsor'da uzun videoların trafik kaynağında Shorts payı ölç; kullanıcıya rapor ver.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
