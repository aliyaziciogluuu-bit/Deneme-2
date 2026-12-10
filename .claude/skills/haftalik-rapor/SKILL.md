---
name: haftalik-rapor
description: Veri departmanı: dört kanalın son 7 gününü Windsor'dan çekip önceki haftayla ve rakip raporuyla karşılaştırır; abone, izlenme, izlenme süresi, en iyi/en kötü video, reklam payı ve 'bu hafta ne öğrendik' raporu yazar. "Haftalık rapor", "kanallar nasıl", "genel durum" dendiğinde kullan.
---

# Haftalık rapor

1. Windsor: her hesap için son 14 gün, günlük kırılım (views, estimatedMinutesWatched, subscribersGained, subscribersLost) ve video bazlı kırılım. Hesaplar ortak bağlamda.
2. Bu 7 gün vs önceki 7 gün: değişim yüzdesi. Reklam (ADVERTISING) izlenmesini ayrı satırda göster.
3. Kanal başına: en iyi 2 ve en kötü 2 video (izlenme + izlenme oranı + abone), her biri için tek cümlelik "neden" (HM ve patlama sırları diliyle).
4. En son `rakip-takip/rapor/` ile karşılaştır: rakipler hangi kalıpla büyüdü, biz neyi denemedik.
5. Rapor: `raporlar/haftalik/YYYY-AA-GG.md` (depo kökü), commit + push (çalışma dalına). Kullanıcıya 4 kanal × 3 satır özet + gelecek hafta için en fazla 3 karar önerisi.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
