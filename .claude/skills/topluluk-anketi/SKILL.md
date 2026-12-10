---
name: topluluk-anketi
description: YouTube Topluluk sekmesi için anket ve gönderi hazırlar: sıradaki konuyu izleyiciye seçtirme (HM ≥9 olan 2–4 aday), yayın öncesi merak gönderisi, quiz. Sonuçları konu sırasına işler. "Anket", "topluluk gönderisi", "izleyiciye sor" dendiğinde kullan. Argüman: kanal.
---

# Topluluk anketi

1. Ön koşul: kanalda Topluluk gönderileri açık mı (kullanıcı kontrol eder).
2. Anket: HM ≥9 olan 2–4 aday; her seçenek ≤ 65 karakter, merak uyandıran tek cümle, tür adı/teknik terim yok. Görsel: adaylardan birinin ilk karesi.
3. Diğer gönderiler: yayından 2–3 saat önce "Bugün 18:00'de: …?" merak gönderisi; quiz ("Sence hangisi doğru?") — cevap videoda.
4. Dil ve kurallar: kanal üslubu; kırmızı çizgiler; kanallar arası tanıtım yok.
5. 72 saat sonra sonuç (kullanıcı ekran görüntüsü) → kazanan konu üretim sırasının başına, "Siz seçtiniz" ifadesi videonun sabit yorumuna.
6. Gönderiyi kullanıcı paylaşır; bu skill paylaşım yapmaz.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
