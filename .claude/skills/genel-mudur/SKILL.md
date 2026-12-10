---
name: genel-mudur
description: Kanal stüdyosunun genel müdürü: haftada bir dört kanalın durumuna bakar, hangi departman skill'inin hangi kanal için çalışması gerektiğine karar verir, uygun olanları sırayla çalıştırır ve kanal sahibine tek sayfalık karar listesi verir. Departmanları birbirine bağlar. "Genel müdür", "haftalık yönetim", "bu hafta ne yapalım", "her şeye bak" dendiğinde kullan.
---

# Genel müdür

Departman listesi: `.claude/skills/README.md`.

1. **Durum tespiti** (ücretsiz adımlar):
   - `/haftalik-rapor` mantığıyla dört kanalın son 7 günü (Windsor).
   - En son `rakip-takip/rapor/*.md`.
   - `raporlar/deney-defteri.md`'deki açık deneyler ve karar tarihi gelenler.
   - Son 7 günde yayınlanan videolar (her biri için `/yayin-sonrasi-48s` gerekiyor mu?).
2. **Karar tablosu**: her kanal için en fazla 3 öncelik; her biri bir departmana bağlı:
   | Belirti | Departman |
   |---|---|
   | Yeni yayın ≥48 saat | `/yayin-sonrasi-48s` |
   | Tıkanma: izlenme düz, izlenme oranı iyi | `/baslik-kapak-lab`, `/eski-video-yenileme`, `/kanca-doktoru` |
   | Medyanın ≥3 katı video | `/seri-planlayici` |
   | Konu havuzunda HM ≥9 aday < 5 | `/trend-radar`, `/yorum-madenciligi` (EM: `/em-insanlar-ne-soruyor`) |
   | Hazır video tamponu < 3 | `/uretim-fabrikasi` |
   | Shorts var, uzun videoya geçiş yok | `/shorts-uzun-kopru` |
   | Deneyin karar tarihi geldi | `/deney-defteri` |
   | Ay başı | `/butce-muhasebe`, `/para-kazanma-yolu` |
3. **Çalıştırma**: yalnız para harcamayan, dış platformda paylaşım yapmayan ve kanal dosyalarını değiştirmeyen analiz adımlarını kendin çalıştır. Üretim, harcama, Studio değişikliği, paylaşım ve kanal kural değişikliği → karar listesine "kanal sahibi onayı gerekir" olarak yaz.
4. **Kanal oturumlarına iletme**: yalnız kanal sahibi isterse ya da önceden genel izin verdiyse; mesaj "veri ve öneri" olarak yazılır, onay aklanmaz.
5. **Çıktı**: `raporlar/genel-mudur/YYYY-AA-GG.md` + kullanıcıya tek sayfa:
   - 4 kanal × 1 satır durum (izlenme, abone, değişim %)
   - Bu haftanın en fazla 5 kararı (her biri: ne, neden, maliyet, kim onaylar)
   - Biten deneylerin sonucu
6. Commit + push (çalışma dalına).

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
