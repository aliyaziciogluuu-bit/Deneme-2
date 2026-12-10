---
name: eski-video-yenileme
description: Yayında olan eski videolar arasından 'iyi izlenen ama az gösterilen' adayları bulur (yüksek ortalama izlenme oranı, düşük izlenme), yeni başlık/kapak ve ilgili video önerir, değişiklik sonrası 14 gün takip eder. "Eski videoları canlandır", "başlık yenile", "ikinci şans" dendiğinde kullan. Argüman: kanal.
---

# Eski video yenileme

1. Windsor: kanalın son 30 gün video verisi (deneme planı); daha eski videolar için kullanıcıdan Studio listesi. Reklam izlenmesini ayır.
2. Aday ölçütü: izlenme oranı kanal medyanının üstünde, organik izlenme medyanın altında, yayından ≥14 gün geçmiş. Salyangoz (%97 izlenme oranı, 70 izlenme) gibi videolar tipik aday.
3. Her aday için `/baslik-kapak-lab` mantığıyla 3 yeni başlık (HM ≥9) + kapak/ilk kare fikri; konu HM'de 9'u geçemiyorsa yenilemeye değmez, "bırak" de.
4. Kural: bir videoda 14 günde en fazla 1 değişiklik; eski başlık ve tarih kaydedilir (`KANAL/kanal/veri/yenileme_kaydi.md`). Videoyu silip yeniden yükleme yok.
5. Studio değişikliğini kullanıcı yapar. 14 gün sonra önce/sonra karşılaştırması.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
