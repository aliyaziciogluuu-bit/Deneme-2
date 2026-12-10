---
name: para-kazanma-yolu
description: Gelir planlama: her kanalın YouTube Partner Programı (YPP) eşiklerine (1.000 abone + 90 günde 10 milyon Shorts izlenmesi ya da 12 ayda 4.000 saat uzun video izlenme süresi; ara seviye 500 abone + 3 yükleme + 3.000 saat / 3 milyon Shorts) uzaklığını Windsor verisiyle hesaplar, mevcut hızla tahmini tarih verir ve en hızlı yolu önerir. "Para kazanma", "YPP", "ne zaman para kazanırız" dendiğinde kullan.
---

# Para kazanma yolu

1. YPP eşiklerini her çalıştırmada YouTube'un resmî yardım sayfasından doğrula (değişebilir); yukarıdakiler varsayılandır.
2. Windsor: abone toplamı, son 30 gün Shorts izlenmesi ve uzun video izlenme süresi (deneme planı 30 gün verir; 90 gün/12 ay için oransal tahmin yap ve bunu açıkça söyle). Reklam izlenmesi Shorts eşiğine sayılsa bile sürdürülebilir değildir; ayrı göster.
3. Kanal başına: eşik | şu an | eksik | mevcut hızla tahmini tarih | hız 2 katına çıkarsa tarih.
4. Hangi yol daha yakın (Shorts mu uzun mu), onu hızlandıracak en fazla 3 hamle (format, sıklık, seri).
5. Gelir tahmini istenirse vidIQ `vidiq_earnings_calculate` (kredi) yerine kaba RPM aralığı ver ve tahmin olduğunu söyle.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
