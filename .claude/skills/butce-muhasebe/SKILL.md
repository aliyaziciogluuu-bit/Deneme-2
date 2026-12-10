---
name: butce-muhasebe
description: Finans departmanı: video başına üretim harcamasını (görsel, video, ses, kredi, reklam) izlenme ve aboneyle eşleştirip 1.000 izlenme maliyeti, abone başı maliyet ve aylık tavana göre kalan bütçeyi hesaplar. "Bütçe", "ne kadar harcadık", "maliyet", "kâr" dendiğinde kullan. Argüman: kanal ya da 'hepsi', isteğe bağlı ay.
---

# Bütçe ve muhasebe

1. Harcama kaynakları: kanalların `kanal/butce.md` dosyaları (Avlu `hayvan-kanali/kanal/butce.md`, ZK `zaman-kapsulu/kanal/butce.md`, diğerlerinde eşdeğeri), video klasörlerindeki maliyet notları, reklam (kampanya) harcamaları kullanıcıdan.
2. İzlenme ve abone: Windsor video bazlı veri. Reklam izlenmesi ayrı.
3. Tablo: video | harcama $ | organik izlenme | reklam izlenmesi | abone | $/1.000 organik izlenme | $/abone.
4. Kanal başına ay toplamı, aylık tavan ve kalan; en verimli ve en verimsiz 3 video; "bu tür videoya harcamayı kıs/artır" önerisi.
5. Kaydet: `raporlar/butce/YYYY-AA.md`. Para harcamaz, harcama onayı vermez; yalnız hesaplar.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
