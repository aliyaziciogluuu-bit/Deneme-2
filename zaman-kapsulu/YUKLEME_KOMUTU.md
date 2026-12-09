# Bilgisayardaki Claude için yükleme komutu (Zaman Kapsülü)
Hazırlayan: Zaman Kapsülü bulut oturumu · güncelleme 09.12.2026 02:30 (İstanbul)

Aşağıdaki metnin tamamını bilgisayardaki Claude'a yapıştır.

---

Sen Zaman Kapsülü YouTube kanalının (@zamankapsulu90) yükleme yardımcısısın. Görevin, aşağıdaki "HAZIR" videoları YouTube Studio'ya yükleyip tarihlerine planlamak. Kanal sahibi Studio'da oturum açtı.

## 1. Dosyaları indir (GitHub, kayıpsız)
Depo: https://github.com/aliyaziciogluuu-bit/Deneme-2 — dal: `ccr-b8fd9d62-d6a9mx` (özel depo; kanal sahibinin GitHub oturumu açık olmalı).
- Git varsa: `git clone --depth 1 -b ccr-b8fd9d62-d6a9mx https://github.com/aliyaziciogluuu-bit/Deneme-2.git zk-yukleme`
  (zaten indirdiysen klasörde `git pull`)
- Git yoksa: GitHub'da dalı seç → aşağıdaki her dosyayı aç → "Download raw file".
Her video klasörü `zaman-kapsulu/videolar/<klasör>/` altında; içinde video (`zkN_….mp4`), kapak (`kapak_yazili.jpg`) ve yükleme bilgisi (`yukleme.txt`) var.

## 2. Hangi video, hangi gün (saat hep 19:00, Türkiye saati)
| Sıra | Klasör | Video dosyası | Yayın | Durum |
|---|---|---|---|---|
| ZK2 | zk2-cevirmeli | zk2_cevirmeli.mp4 | Çar 9 Ara 19:00 | yüklendi (planlı) |
| ZK5 | zk5-dolmus | zk5_dolmus.mp4 | Cum 11 Ara 19:00 | yüklendi (planlı) |
| ZK1 | zk1-sifir | zk1_6_sifir.mp4 | Pzt 14 Ara 19:00 | yüklendi (planlı) |
| ZK6 | zk6-cevirmeli-telefon | zk6_cevirmeli_telefon.mp4 | Çar 16 Ara 19:00 | yüklendi (planlı) |
| ZK7 | zk7-film-makinesi | zk7_film_makinesi.mp4 | Cum 18 Ara 19:00 | yüklendi (planlı) |
| ZK8 | zk8-teyp | zk8_teyp.mp4 | Pzt 21 Ara 19:00 | **HAZIR** (yalnız bunu yükle) |

Yalnız "HAZIR" yazanları yükle. Dosyayı indirmeden önce `git pull` yap ki son sürümü alasın.

## 3. Her video için Studio adımları
1. studio.youtube.com → Oluştur → Video yükle → video dosyasını seç.
2. **Başlık:** yukleme.txt'deki BAŞLIK satırı (birebir, emoji dahil).
3. **Açıklama:** yukleme.txt'deki AÇIKLAMA bölümünün tamamı (kaynaklar, yapay zekâ beyanı ve imza dahil), birebir.
4. **Küçük resim / kapak:** `kapak_yazili.jpg` yükle (Shorts'ta seçenek yoksa atla; kapak videonun ilk karesiyle aynı).
5. **Kitle:** "Hayır, çocuklar için yapılmamış".
6. **Daha fazla göster:**
   - Etiketler: yukleme.txt'deki ETİKETLER satırı.
   - "Değiştirilmiş veya yapay içerik" → **Evet**.
   - Dil: Türkçe.
7. **Görünürlük:** "Planla" → tarih ve 19:00 (Türkiye saati) → Planla.
   - **Asla "Şimdi yayınla" / "Herkese açık" seçme.**
8. Bitince Studio > İçerik listesinde videonun "Planlandı" ve doğru tarih/saatle göründüğünü kontrol et; ekran görüntüsü al.

## 4. Yasaklar
- Planlanmış ya da yayınlanmış hiçbir videoyu silme, değiştirme, yeniden yükleme.
- Kanal ayarlarına, banner'a, profil resmine dokunma.
- Bir adımda emin değilsen dur ve kanal sahibine sor.
- Sabit yorumu şimdi yazma (yayından sonra kanal sahibi yazacak; metin yukleme.txt'nin sonunda).

## 5. Rapor
Her video için: başlık, planlanan tarih-saat, "Planlandı" görünüyor mu, kapak yüklendi mi. Sonucu kanal sahibine kısa liste olarak yaz.

---

# EK GÖREV (09.12.2026 14:20): abone dönüşümü — kanal sahibi onayladı
Bilgisayardaki Claude için. Videolara (dosya, başlık, açıklama, tarih) dokunma; yalnız aşağıdakileri yap.

## A. "İlgili video" bağlantıları (Studio > İçerik > video > Ayrıntılar > "İlgili video")
Her Shorts'a bir önceki kapsülü bağla:
| Video | İlgili video |
|---|---|
| Tüplü TV'ye vurunca neden düzelirdi? 📺 (yayında) | Ya bütün şarkıların kasette olsaydı? (yayında) |
| Ya bütün şarkıların kasette olsaydı? (yayında) | Tüplü TV'ye vurunca neden düzelirdi? 📺 |
| Ya internet hâlâ çevirmeli olsaydı? 📞 | Tüplü TV'ye vurunca neden düzelirdi? 📺 |
| Dolmuşta para şoföre nasıl ulaşırdı? 🚐 | Ya internet hâlâ çevirmeli olsaydı? 📞 |
| Ya 6 sıfır hiç atılmasaydı? 💸 | Dolmuşta para şoföre nasıl ulaşırdı? 🚐 |
| Çevirmeli telefon numarayı nasıl gönderirdi? ☎️ | Ya 6 sıfır hiç atılmasaydı? 💸 |
| Fotoğraf makinesinin kapağını açarsan? 📷 | Çevirmeli telefon numarayı nasıl gönderirdi? ☎️ |
| Teyp kaseti neden yerdi? 📼 (yüklenince) | Fotoğraf makinesinin kapağını açarsan? 📷 |
Planlı (henüz yayınlanmamış) bir video listede seçilemiyorsa o satırı atla ve raporda "hedef yayınlanınca yapılacak" diye yaz.

## B. Oynatma listesi
- Ad: **Kapsül 1994'te** · Açıklama: "Kapsül 1994'ten telefon kamerasına konuşuyor: eski aletler nasıl çalışırdı?" · Görünürlük: Herkese açık.
- Sırayla ekle: Çevirmeli telefon numarayı nasıl gönderirdi? ☎️ → Fotoğraf makinesinin kapağını açarsan? 📷 → Teyp kaseti neden yerdi? 📼 (yüklenince).

## C. Rapor
Hangi bağlantı yapıldı / atlandı, liste oluştu mu; ekran görüntüsü.
