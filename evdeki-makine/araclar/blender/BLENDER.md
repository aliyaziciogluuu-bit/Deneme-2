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

## v2 (termos_v2.py) — kanal sahibi: "en iyi şekilde güzelleştir"
- Yöntem: her parça kesit profilinden 270° döndürülüyor (boolean yok → kesit yüzleri temiz, çeyrek boşluk kameraya bakıyor). Katmanlar: çelik gövde + taban halkası, hava boşluğu, çift cidarlı cam şişe (iç yüzler gümüş ayna), cidarlar arası ışıklı mavi vakum, alt mühür ucu + lastik destek, turuncu çay, tıkaç, bardak-kapak + halka.
- Işık: sıcak ana ışık, mavi dolgu, mavi arka kenar ışığı, üst ışık; AgX renk; alan derinliği; 600 birimlik zemin (ufuk kaybolur).
- Kadraj: dikey → termos ortada, üstte kapak yazısı boşluğu; yatay → termos sağda (shift_x), sol yarı ok/etiket için boş.
- Kullanım: `<bpyenv>/bin/python termos_v2.py <çıktı.png> <genişlik> <yükseklik> <örnek>`; önizleme 360×640/32 örnek ≈15 sn, son 1080×1920/128 örnek ≈5 dk.
- Görsel denetçi (6 Ara): 1. tur dikey KABUL, yatay RET (termos küçük, zemin ufku köşeli) → düzeltildi; 2. tur ikisi de KABUL. Notlar: çay üstündeki koyu leke (tıkacın alt yüzü) kurguda etiketle açıklanır; yatayda alt pay dar (~40 px), yakınlaştırmada taban kırpılabilir; ilk kare durağan → videoda buhar/hareket eklenmeli.
- Dersler: (1) dikey ve yatay kadraj ayrı kurulur, aynı kameranın kırpması yatayda ürünü küçültür; (2) alan ışığı zemine yakın konursa arkası ışık vermediği için zeminde keskin çizgi oluşur → ışıkları yüksekte tut; (3) küçük zemin düzlemi ufukta köşe çizgisi bırakır → çok büyük düzlem; (4) çayın aşırı ışıması AgX'te beyaza kaçar → ışıma ≈0,5, koyu amber taban; (5) açıklayıcı videoda vakum katmanı gerçeğinden kalın çizilir (okunurluk), anlatımda "çizim ölçekli değil" gerekmez ama "abartılı" iddia edilmez.
- Sıradaki iyileştirmeler (video için): buhar/ısı dalgası, kabuğun açılma animasyonu (EEVEE ile hızlı), ısı okları kurguda.

## Artı / eksi
- Artı: kesit HER ZAMAN doğru (biz kuruyoruz); aynı cihaz her sahnede aynı (tutarlılık); maliyet 0 $; kamera hareketi, açılan kabuk, akan sıvı gibi animasyonlar kontrol edilebilir; "generic AI içerik" politikasına karşı özgünlük.
- Eksi: modeli kurmak emek ister (basit nesneler kod ile, karmaşık cihazlar için ücretsiz CC0 modeller — Sketchfab/Poly Haven erişimi denenmedi); gerçekçi insan/hayvan zor; render süresi.
- Önerilen karışım: kesit ve mekanizma = Blender; atmosfer, mutfak sahnesi, el = yapay zekâ görseli.

## Diğer kanallara faydası (öneri; o kanalların oturumunda kanal sahibine sunulur, buradan uygulanmaz)
- **Avludaki Komşular:** AI'nın beceremediği iç kesitler (dil kancası, kene ağzı — dersler.md'de "üç denemede yapamadı") için sade 3D anatomi modeli; 3D ekran grafikleri/sayılar. Gerçekçi hayvan modellemek zor → yalnız şema/kesit.
- **Zaman Kapsülü:** kaset, tüplü TV, disket, telefon jetonu gibi 90'lar nesneleri birebir ve yazısız; "ya olsaydı" hesaplarında 3D grafik (para kulesi, kaset yığını) doğru sayıda nesneyle (AI nesne sayısında hata yapıyor). Kapsül karakteri yine AI ile.

## Cam ve pencere (em3 için, 7 Ara)
- Büyük kesit kanalları: Animagraffs Blender kullanıyor (kendi "Blender araçları ve iş akışı" videosu var). Jared Owen ve Branch Education için yazılım bu oturumda doğrulanamadı.
- Pencere basit geometri: kendimiz kuruyoruz (0 $). TRELLIS saydam camda kötü (içi dolu, opak çıkar), kullanma.
- Cam: Principled BSDF Transmission 1, IOR 1.5, Roughness 0–0.05; kalınlık için gerçek iki yüzlü levha (solidify). Buğu: aynı camda pürüzlülük maskesi (noise → roughness 0.35) + geometri düğümleriyle saçılmış küçük yarım küre damlalar. Isı okları: emisyonlu turuncu/mavi oklar.
- Ücretsiz model/doku siteleri (Poly Haven CC0 HDRI ve dokular, Sketchfab, BlenderKit) bu ortamın ağından AÇILMIYOR. Gerekirse alan adı izni kanal sahibine sorulur; şimdilik kendi dokularımız yeterli.

## Büyük kanalların araçları — genel tablo (7 Ara)
- Doğrulanan: Animagraffs → Blender. Diğerleri (Jared Owen, Branch Education, Engineering Mindset, Lesics) bu oturumda doğrulanamadı; sektörde yaygın olanlar: Blender (ücretsiz), Cinema 4D + Redshift/Octane, 3ds Max/Maya (ücretli), SolidWorks/Fusion 360 (mühendislik CAD modeli), After Effects (etiket, ok, yazı), Unreal Engine 5 (gerçek zamanlı, GPU ister).
- Hazır model kaynakları: GrabCAD (ücretsiz mühendislik CAD modelleri, lisans kişisel kullanım — kontrol), Sketchfab, TurboSquid/CGTrader (ücretli), Poly Haven (CC0), BlenderKit, Fab. Bu ortamın ağından hiçbiri açılmıyor (000).
- Yapay zekâ 3D: TRELLIS (kullanıyoruz, ≈0,1 $/model), alternatifler Hunyuan3D, Meshy, Tripo, Rodin — denenmedi.
- Hızlı render: Eevee (gerçek zamanlıya yakın) bu ortamda açılmadı (GPU/libEGL yok). Yazılımsal OpenGL (mesa) kurulursa denenebilir; şimdilik Cycles.
- Yöntemler: patlatılmış görünüm (parçalar ayrılır), çeyrek kesit, yarı saydam (röntgen) kabuk, yavaş kamera dönüşü, renk kodlu akış okları, katman katman kurulum, gerçek görüntüyle karışım.
