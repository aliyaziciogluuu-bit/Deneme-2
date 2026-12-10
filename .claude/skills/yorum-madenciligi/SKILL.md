---
name: yorum-madenciligi
description: Kendi ve rakip videolarımızın yorumlarından izleyicinin sorduğu soruları ve 'peki ya…' merakını toplar, kümeler ve HM testinden geçirip konu adayı yapar. "Yorumlardan konu", "izleyici ne soruyor", "yorum analizi" dendiğinde kullan. Argüman: kanal, isteğe bağlı video listesi.
---

# Yorum madenciliği

1. Kaynak: kendi videolarımız (Windsor YouTube bağlayıcısında yorum alanı yoksa kullanıcıdan Studio > Yorumlar ekran görüntüsü) ve `rakip-takip` raporundaki patlayan rakip videolar. vidIQ `vidiq_video_comments` / `vidiq_comment_insights` kredi harcar → önce sor.
2. Ayıkla: soru cümleleri, "peki ya…", "ben de gördüm", "hiç bilmiyordum", itiraz/yanlış bilgi düzeltmeleri.
3. Kümele: aynı merakı soran yorumları grupla; küme boyutu = talep.
4. Her küme için konu cümlesi, HM puanı, kanal kırmızı çizgisi kontrolü. HM ≥9 olanlar aday.
5. Bonus: izleyicinin yanlış bildiği ve sık tekrar eden şey → "efsane" kancası.
6. Çıktı: kanal başına en fazla 5 aday (örnek yorumlar anonim, kullanıcı adı yazılmaz). Kişisel veri saklanmaz.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
