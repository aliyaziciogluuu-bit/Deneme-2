---
name: kriz-masasi
description: Kanal krizlerinde adım adım ne yapılacağını söyler: telif hakkı şikâyeti (Content ID talebi, kaldırma bildirimi, ihtar), topluluk kuralları uyarısı, para kazanma reddi/kaybı, yaş kısıtlaması, olumsuz yorum dalgası, yanlış bilgi itirazı, hesap güvenliği. "Telif şikâyeti geldi", "uyarı aldım", "video kaldırıldı", "kriz" dendiğinde kullan. Argüman: olay açıklaması ve ekran görüntüsü.
---

# Kriz masası

1. Önce sakinleştir ve bilgi topla: ne geldi (Studio bildirimi ekran görüntüsü), hangi video, tarih. Sohbete şifre, kurtarma kodu ya da kişisel belge yazdırma.
2. Türüne göre yol (her çalıştırmada YouTube Yardım sayfasından güncel adımları doğrula):
   - **Content ID talebi**: ihtar değildir. Kaynağı kontrol et (lisans kaydı). Lisans varsa itiraz; yoksa sesi değiştir/parçayı kes (Studio düzenleyici) ya da talebi kabul et.
   - **Telif kaldırma / ihtar**: 3 ihtar = kanal kapanır. Lisans kanıtı varsa karşı bildirim (yasal süreç, kişisel bilgi gerektirir — kullanıcı kendisi karar verir); yoksa ihtarın 90 gün sonra düşmesini bekle, eğitim kursunu tamamla.
   - **Topluluk kuralları uyarısı**: ilki genelde uyarı; itiraz hakkı. Benzer videoları denetle (`/yayin-oncesi-denetim`).
   - **Para kazanma reddi**: gerekçeyi oku (özgün olmayan içerik vb.), düzeltme planı, 30 gün sonra yeniden başvuru.
   - **Olumsuz yorum dalgası / yanlış bilgi itirazı**: bilgi kontrolüyle doğrula; haklıysa sabit yorumda düzeltme, haksızsa kibar kaynaklı cevap; hakaret ve spam gizle.
   - **Hesap güvenliği**: şifre değişimi, iki adımlı doğrulama, oturumları kapat — kullanıcı yapar.
3. Çıktı: durum özeti, risk düzeyi, sıralı yapılacaklar, son tarih. Resmî/yasal yanıt metinleri taslaktır; kararı ve gönderimi kullanıcı yapar.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
