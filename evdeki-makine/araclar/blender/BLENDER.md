# Blender — ücretsiz 3D çizim programı (6 Ara 2026 denemesi)

## Ne
Blender: ücretsiz, açık kaynak 3D modelleme ve render programı (film, oyun, ürün görselleştirmede kullanılıyor; Jared Owen gibi kesit kanallarının aracı). Lisans ücreti yok, ticari kullanım serbest; ürettiğimiz görüntü bizim.

## Bu ortamda çalışıyor (doğrulandı)
- download.blender.org proxy'de kapalı → PyPI'deki `bpy` paketi (Blender 5.3.0, Python modülü) kullanıldı; ekran gerekmez.
- Kurulum: `python3 -m venv <scratchpad>/bpyenv && <scratchpad>/bpyenv/bin/pip install bpy` (≈1 GB disk, birkaç dakika). Scratchpad oturum sonunda silinebilir → her oturumda yeniden kurulur.
- Çalıştırma: `<scratchpad>/bpyenv/bin/python evdeki-makine/araclar/blender/termos_deneme.py <çıktı.png>`
- Hız: 720×1280, Cycles 48 örnek, 4 çekirdek CPU → 41 sn/kare. Hareketli çekim (5 sn × 24 kare) ≈ 1,5 saat; daha hızlısı için EEVEE motoru ya da durağan kare + yakınlaşma (video.py zaten yapıyor).

## İlk deneme (termos_deneme_1.png) — kaba
- Doğru: katman sırası fiziğe uygun (dış çelik → boşluk [mavi] → cam → çay); çeyrek kesit; marka/yazı yok; koyu lacivert fon banner'la uyumlu.
- Düzeltilecek: çayın parlaması fazla (beyaza kaçıyor), kapak kutu gibi, boşluk katmanı belirsiz, ısı oku/akış yok (kurguda eklenecek), malzemeler sade.

## Artı / eksi
- Artı: kesit HER ZAMAN doğru (biz kuruyoruz); aynı cihaz her sahnede aynı (tutarlılık); maliyet 0 $; kamera hareketi, açılan kabuk, akan sıvı gibi animasyonlar kontrol edilebilir; "generic AI içerik" politikasına karşı özgünlük.
- Eksi: modeli kurmak emek ister (basit nesneler kod ile, karmaşık cihazlar için ücretsiz CC0 modeller — Sketchfab/Poly Haven erişimi denenmedi); gerçekçi insan/hayvan zor; render süresi.
- Önerilen karışım: kesit ve mekanizma = Blender; atmosfer, mutfak sahnesi, el = yapay zekâ görseli.

## Diğer kanallara faydası (öneri; o kanalların oturumunda kanal sahibine sunulur, buradan uygulanmaz)
- **Avludaki Komşular:** AI'nın beceremediği iç kesitler (dil kancası, kene ağzı — dersler.md'de "üç denemede yapamadı") için sade 3D anatomi modeli; 3D ekran grafikleri/sayılar. Gerçekçi hayvan modellemek zor → yalnız şema/kesit.
- **Zaman Kapsülü:** kaset, tüplü TV, disket, telefon jetonu gibi 90'lar nesneleri birebir ve yazısız; "ya olsaydı" hesaplarında 3D grafik (para kulesi, kaset yığını) doğru sayıda nesneyle (AI nesne sayısında hata yapıyor). Kapsül karakteri yine AI ile.
