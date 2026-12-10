---
name: zk-karakter-tutarlilik
description: Zaman Kapsülü'nün sunucu karakteri Kapsül'ün her videoda aynı görünmesini denetler: karakter sayfası (zaman-kapsulu/kanal/karakter/) ile sahne görsellerini karşılaştırır, renk/oran/yüz/aksesuar sapmalarını işaretler, üretim istemlerine sabit karakter tanımı ve referans görsel ekler. "Kapsül tutarlılık", "karakter değişmiş", "karakter denetimi" dendiğinde kullan. Argüman: video klasörü.
---

# Kapsül karakter tutarlılığı

1. Referans: `zaman-kapsulu/kanal/karakter/` içindeki onaylı karakter sayfası ve tanım metni.
2. Videodaki her sahne görselini (ya da karelerini ffmpeg ile çıkarıp) referansla karşılaştır: gövde rengi ve biçimi, göz/yüz ifadesi tarzı, boy oranı, ayırt edici aksesuarlar, çizim stili.
3. Tablo: sahne | sapma | ciddiyet (kritik/orta/küçük) | düzeltme (istemi güncelle / referans görsel ekle / yeniden üret).
4. Yeniden üretim para harcar → kanal sahibine sor. Kalıcı çözüm olarak üretim istem şablonuna sabit karakter paragrafı ve referans görsel kullanımını öner.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
