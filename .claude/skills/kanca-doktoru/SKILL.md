---
name: kanca-doktoru
description: Yayından önce hazır bir videonun ilk 2–3 saniyesini karelere ayırıp puanlar: ilk karede sonuç/tehlike var mı, 0. saniyede hareket var mı, ses/ilk kelime ne zaman başlıyor, ekran yazısı telefonda okunuyor mu, ilk cümle tezat kuruyor mu. 10 üzerinden kanca puanı ve somut düzeltme verir. "Kanca kontrol", "ilk saniye", "açılış iyi mi" dendiğinde kullan. Argüman: video dosyası yolu.
---

# Kanca doktoru

1. Kareler: `ffmpeg -ss 0 -t 3 -i VIDEO -vf fps=4,scale=540:-1 kare_%02d.png` (çalışma klasörü scratchpad). İlk kareyi, 0,5 sn, 1 sn ve 2 sn karelerini incele (görsel olarak oku).
2. Ses: `ffmpeg -i VIDEO -t 3 -af silencedetect=n=-35dB:d=0.15 -f null -` ile ilk sesin başladığı an; senaryo/altyazı dosyasından ilk cümle.
3. Puan (her biri 0–2, toplam 10):
   - **Sonuç ilk karede**: korkulan/şaşırtan sonuç ya da tehlike 0. karede görünüyor mu (logo, siyah ekran, yavaş açılış = 0).
   - **Hareket**: ilk 0,5 sn'de kamera ya da özne hareket ediyor mu.
   - **Ses**: ilk kelime ≤0,3 sn'de mi; sessiz giriş yok.
   - **Yazı**: en fazla 5 kelime, telefonda okunur boyut, güvenli alanda (alt %20 ve sağ şerit dışında).
   - **İlk cümle**: tezat ya da efsane kuruyor mu, başlığı tekrar etmiyor, tamamlıyor mu.
4. Karar: 9–10 yayınla; 7–8 küçük düzeltme; ≤6 yeniden kes (yeniden render/üretim harcama gerektiriyorsa onay).
5. Çıktı: puan tablosu + ilk kare görüntüsünün yolu + en fazla 3 somut düzeltme. Dosya değiştirmez.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.

## Ek kurallar (22.12.2026 23:06)
Avlu için ayrıca oku: `.claude/skills/avludaki-komsular-yeni-video/references/dis_rehberler.md` (kanca B, tempo C, başlık D, Instagram açıklaması E, yorum F, outlier G bölümleri). Kanal kararlarıyla çelişen öneriler orada ayrıca listeli; onları uygulama.
