---
name: avlu-yayin-takvimi
description: Avludaki Komşular YouTube yayın takvimini yönetir — yeni Zack Shorts'larına tarih seçer, aynı güne yığılan eski planlı Shorts'ları seyreltme listesi çıkarır (günde en fazla 2–3), kanal sahibine ya da bilgisayardaki Claude'a Studio'da uygulanacak planlama komutunu yazar. Kanal sahibi "ne zaman yayınlayalım", "takvim", "planla", "bugünkü plan", "çok fazla Shorts var", "seyrelt" dediğinde ya da bir video teslim edildiğinde kullan.
---

# Avludaki Komşular – yayın takvimi

Kanal sahibi Türkçe, teknik değil; Studio'da planlamayı kendisi ya da bilgisayarındaki Claude (bkz. `hayvan-kanali/kanal/pc_komutu.md`) yapar. Bu beceri planı ve komutu hazırlar; YouTube'a doğrudan dokunmaz.

## Değişmez kurallar (kanal sahibi kararları)
- Planlı videoda asla "Şimdi yayınla" yok. Yayınlanmış ya da planlı video silinmez, yeniden yüklenmez; tarih yalnız Studio planlamasıyla değişir. Ölü Shorts en fazla "Liste dışı" yapılır.
- Günde en fazla 2–3 YouTube yayını (Shorts + uzun). Aynı gün iki Zack Shorts yok.
- Zack Shorts'ları 16:00 (YouTube'da en hızlı açılış: kedi dili 2 Ara 16:00 → 3 sa 1,1 B). Eski planlı seri Shorts'lar 12:00 / 19:00 / 20:00 yuvalarında.
- Bir Shorts'un "İlgili video"su, ait olduğu uzun video yayına girdikten sonra doldurulur.
- Windsor yazma işlemleri yalnız kanal sahibinin açık onayıyla.

## Saat testi (fikir 20, 2 Ara onayı)
- Zack Shorts'ları sırayla 16:00 → 12:00 → 19:00 yuvalarına dağıt (her saatte en az 2 video), aynı gün iki Zack yok.
- Ölçüt: ilk 3 saat görüntüleme + 24 saat ortalama izleme yüzdesi (`avlu-veri-okuma` kaydından). 6 video sonra kazanan saat varsayılan olur.
- Başlangıç: kedi dili 16:00 → 3 sa 1,1 B, %66,4.

## Akış
1. **Güncel durumu topla:** yerel kayıtlar eskiyebilir. Önce şunları oku:
   - `hayvan-kanali/kanal/shorts_plani.md` (tablo + tarihli notlar; en son not geçerli)
   - `hayvan-kanali/kanal/sosyal_plan.md`, `kanal/ilerleme.md`
   - `hayvan-kanali/deneme-3d/*/yukleme.txt` ve teslim edilip henüz planlanmamış Zack Shorts'ları (onay kaydı `kanal/onaylar/`)
   Emin olamadığın tarihler için kanal sahibinden Studio → İçerikler → "Planlandı" süzgecinin ekran görüntüsünü iste (tahmin yazma).
2. **Gün gün tablo çıkar:** önümüzdeki 14 gün; her gün için saat, video, tür (uzun / Zack Shorts / eski Shorts / 3D seri), durum (planlı / yüklenecek).
3. **Çakışma ve yığılma bul:** 3'ten fazla yayın olan günler; aynı gün iki Zack; aynı konunun art arda günleri; uzun video gününe denk gelen 3+ Shorts.
4. **Öneri yaz:**
   - Yeni Zack Shorts'ları boş ya da hafif günlere 16:00.
   - Seyreltme: yığılan günlerdeki eski seri Shorts'ları ileri tarihlere kaydır (silme yok); ölü/zayıf eski Shorts için "Liste dışı" yalnız kanal sahibi isterse.
   - Her değişiklik için gerekçe tek satır.
5. **Komut:** kanal sahibi elle yapacaksa kısa Türkçe adım listesi (video adı → yeni tarih/saat). Bilgisayardaki Claude yapacaksa `kanal/pc_komutu.md`'ye "Görev N" olarak yaz: her satırda video başlığı, eski tarih, yeni tarih, doğrulama ("Planlandı: <tarih saat>" ekran görüntüsü). Silme, yeniden yükleme ve "Şimdi yayınla" yasak maddesini komuta ekle.
6. **Kaydet:** `shorts_plani.md` sonuna tarihli not (öneri ve uygulanan karar ayrı). Kaydet ve gönder (commit + push).

## Güncel bilinen plan (2 Ara 2026; değişince güncelle)
- 3 Ara 16:00 yarasa (kanal sahibi kaydırdı).
- Zack Shorts YouTube: çikolata 4 Ara 16:00, kalp kurdu 5 Ara 16:00, kene 6 Ara 16:00 (kanal sahibi planlayacak; yazılı kapak karesi küçük resim).
- TikTok/IG: kalp kurdu 2 Ara akşam paylaşıldı; kene 3 Ara akşam.
- Eski planlı seriler: 3d-seri-1 (30 Kas–14 Ara 19:00), 3d-seri-2 (17–29 Ara 19:00), uzun videolar ve 12:00 Shorts'ları — ayrıntı `shorts_plani.md`.
- Bekleyen iş: eski planlı Shorts'lar için seyreltme listesi (Zack günlerinde 19:00 seri Shorts'u ileri kaydırma).
