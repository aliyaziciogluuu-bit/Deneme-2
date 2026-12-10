---
name: yayin-sonrasi-48s
description: Performans masası: bir video yayınlandıktan ~48 saat (ve 7 gün) sonra Windsor verisiyle izlenme, ortalama izlenme oranı, abone dönüşümü ve trafik kaynağını kanal medyanıyla karşılaştırıp karar önerir (başlık/kapak değiştir, sabit yorum, Short'u yeniden kes, seriye çevir, dokunma). "Video nasıl gitti", "48 saat raporu", "yayın sonrası" dendiğinde kullan. Argüman: kanal ve video adı ya da 'hepsi' (son 7 günde yayınlananlar).
---

# Yayın sonrası 48 saat

1. Windsor'dan ilgili kanalın son 30 günlük video bazlı verisini çek (video başlığı, yayın tarihi, views, averageViewPercentage/averageViewDuration, subscribersGained, traffic_source kırılımı).
2. Hedef videoyu kanalın kendi türündeki (Short/uzun) son 10 videonun medyanıyla karşılaştır. Reklam izlenmelerini ayır.
3. Teşhis tablosu:
   | Belirti | Olası neden | Önerilen hamle |
   |---|---|---|
   | Az gösterim, iyi izlenme oranı | Konu dar ya da paket zayıf (HM düşük) | Başlık/kapak değiştir; konu havuzunda HM'yi yeniden puanla |
   | Çok gösterim, düşük izlenme oranı | İlk 2 sn kanca zayıf | İlk kareyi sonuçla değiştirip Short'u yeniden kes (onaylı) |
   | İyi izlenme, abone yok | Seri/kimlik eksik | Sabit yorumda seri sorusu, devam videosu planla (`/seri-planlayici`) |
   | Medyanın ≥3 katı | Kazanan | `/seri-planlayici` ile 5 bölüm; aynı kalıbı konu havuzuna ekle |
4. Kaydırıp geçme oranı Windsor'da yok: kullanıcıdan Studio > Analytics > "Görüntülendi / Kaydırıldı" ekran görüntüsü iste.
5. Sonucu `KANAL/kanal/veri/yayin_sonrasi_TARİH.md`'ye yaz (kanal dalındaysan) ve kullanıcıya en fazla 3 hamle öner. Studio'da değişikliği kullanıcı yapar.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
