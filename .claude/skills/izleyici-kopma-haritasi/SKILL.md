---
name: izleyici-kopma-haritasi
description: YouTube Studio'daki izleyici tutma (retention) grafiğinin ekran görüntüsünü okur, izleyicinin bıraktığı ve geri sardığı saniyeleri senaryo/altyazı satırlarıyla eşleştirir, nedenini bulur ve kanalın kural dosyasına eklenecek ders önerir. "Kopma noktası", "izleyici nerede bırakıyor", "retention grafiği" dendiğinde kullan. Argüman: kanal + video + ekran görüntüsü.
---

# İzleyici kopma haritası

1. Girdi: Studio > İçerik > video > Analytics > Etkileşim > "Kitleyi elde tutma" ekran görüntüsü (Shorts'ta ayrıca "Görüntülendi / Kaydırıldı"). Windsor'da saniye bazlı grafik yok.
2. Grafiği oku: ilk düşüş (0–3 sn), dik düşüşler, düzlükler, tepeler (geri sarma), son yüzde. Shorts'ta %100 üstü döngü demektir (iyi).
3. Eşleştir: videonun senaryo/SRT dosyasından o saniyedeki cümle ve sahne; ffmpeg ile o saniyenin karesi.
4. Neden etiketi: yavaş açılış, bilgi yığını, sahne değişmeyen uzun plan, beklenen cevabın erken verilmesi, ses boşluğu, kapanış uyarısı (izleyici "bitti" sanıyor).
5. Ders: "X saniyede Y oldu → bundan sonra Z" biçiminde en fazla 3 kural; birden çok videoda tekrar eden neden varsa öncelikli.
6. Kanal oturumundaysan `KANAL/kanal/veri/kopma_VIDEO.md`'ye yaz; dersleri kural dosyasına eklemeyi kanal sahibine öner.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
