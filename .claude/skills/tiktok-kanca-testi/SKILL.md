---
name: tiktok-kanca-testi
description: Aynı videonun 2–3 farklı açılışını (ilk kare + ilk cümle + ekran yazısı) önce TikTok ve Instagram Reels'te dener, 48 saatlik izlenme ve izlenme oranı sonucuna göre kazanan açılışı YouTube'a önerir. "Kanca testi", "TikTok'ta dene", "hangi açılış" dendiğinde kullan. Argüman: kanal + video.
---

# TikTok/Reels kanca testi

1. Ön koşul: kanalın TikTok/Instagram hesabı var mı (Avlu'da `avlu-sosyal-paylasim` skill'i). Yoksa hesap açmayı kullanıcıya bırak; hesap bilgisi istenmez, sohbete yazılmaz.
2. Varyantlar: en fazla 3 açılış; yalnız ilk 2–3 saniye farklı, gövde aynı. Her biri `/kanca-doktoru`'ndan ≥8 almalı. Yeniden kesim ücretsizse yap, üretim gerekiyorsa onay.
3. Yayın planı: varyantlar aynı platformda farklı günlerde aynı saatte, ya da iki platforma bölünmüş; kullanıcı yükler (bu skill paylaşım yapmaz). Platform kuralları: aynı videonun tekrar paylaşımı spam sayılabilir, açıklamayı ve kapağı değiştir.
4. 48 saat sonra kullanıcıdan analitik ekran görüntüsü iste: izlenme, ortalama izlenme süresi, tamamlama oranı. Kazanan = en yüksek tamamlama oranı (izlenme sayısı ikincil).
5. YouTube'a kazanan açılışla yükleme önerisi + dersi kanalın kural dosyasına eklenmek üzere kanal oturumuna iletme önerisi.
6. Kanallar arası tanıtım yok; TikTok açıklamasında başka kanal anılmaz.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
