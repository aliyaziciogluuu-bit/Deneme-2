# Bağlı araçlar (25 Kasım 2026)

## Windsor.ai (deneme planı)
- YouTube bağlantısı: Avludaki Komşular hesabı (Windsor hesap no 124319) ve Dream Window.
- **Okuma:** günlük görüntüleme, izlenme dakikası, abone kazanç/kayıp, video bazında veri, trafik kaynağı, abone/abone olmayan, izleyici tutma eğrisi, yorumlar, oynatma listeleri. Veri YouTube Analytics API'sinden ~2–3 gün gecikmeli gelir. Gösterim, tıklama oranı, tekil izleyici ve Shorts "izlemeye devam" YOK (bunlar için Studio ekran görüntüsü ya da bilgisayardaki asistan).
- Bir sorguda trafik kaynağı ile abone durumu birlikte istenemez.
- **Yazma (her biri kanal sahibinin o işe açık onayıyla):** yoruma cevap, yorum gizleme/silme, başlık/açıklama/etiket/kategori/görünürlük değiştirme, oynatma listesine ekleme/çıkarma, video yükleme (herkese açık bir URL'den, en fazla 100 MB, publish_at ile planlama).
- Yüklemede "değiştirilmiş/yapay içerik" beyanı, küçük resim, altyazı, bitiş ekranı, kart, A/B testi YOK → yüklemeler bilgisayardaki asistanla sürer.
- Kural: planlı videoların görünürlüğü değiştirilmez; yazma işlemi onaysız yapılmaz.

## vidIQ (ücretsiz plan, 150 kredi/ay)
- Şu an yalnızca Dream Window kanalına bağlı. Avludaki Komşular için kanal sahibinin vidIQ'da bu kanalı da bağlaması gerekir.
- Kullanım: konu seçmeden önce Türkçe anahtar kelime araştırması, nişteki "outlier" videolar, rakip kanal listesi, başlık puanı. Kredi az: video başına en fazla birkaç sorgu.

## İlk Windsor okuması (16–23 Kasım, kanal geneli)
- Görüntüleme: reklam 7.651 · Shorts akışı 3.621 · göz atma (ana sayfa/abonelikler) 554 · önerilen 252 · arama 172 · kanal 28.
- İzlenme dakikası: reklam 15.563 (≈ 259 saat, %92) · diğer her şey ≈ 1.210 (≈ 20 saat).
- Sonuç: 2 haftada organik izlenme ≈ 20 saat. 8.000 saat şartı için organik uzun video izlenmesi asıl darboğaz.

## vidIQ notu (25 Kasım)
- Ücretsiz plan tek kanal bağlıyor; Dream Window bağlı kalır. Araştırma araçları (anahtar kelime, outlier, başlık puanı) kanal bağlamadan da çalışıyor; başlık puanına Avludaki kanal ID'si elle verilebilir.
- İlk deneme (5 kredi): "yılan zehirli mi" TR → çoğu uzun ifade "<750/ay" (veri yok sayılır); geniş terimler: "yılan" ≈ 12.000/ay, "belgesel" ≈ 204.000/ay (%87 TR), "doğa" ≈ 8.000/ay. Türkçe uzun kuyruk verisi zayıf → vidIQ'yu yalnızca geniş terim karşılaştırması ve outlier için kullan, kredi idareli.

## Google Drive (25 Kasım)
- Klasörler: "Avludaki Komşular" (1g6QeyxK0-Dv4JaOawPfyKEx2pWBhjaJv) → "teslim" (1vCvdkb4fHFGOcUo194IYKBL2XkIKtZTX) → "09-yilan-inek" (12eIkfEMuKBhJVHhHOepsY4Ngxgw0gUxy).
- Bağlantı sınırı: istek başına ~4,2 MB (dosya ≈ 3 MB). Çözüm (kanal sahibi 25 Kas: "videoları ben yüklemeyeyim"): `python3 drive_parca.py teslim/<klasör>` → `_drive/` içinde 3 MB'lık parçalar + BIRLESTIR.ps1 (SHA-256 doğrulamalı) + yukle.json. Parçalar `create_file` ile dosya referansı (sha256:<özet>:<yol>) olarak yüklenir; bilgisayardaki Claude klasörü indirip `powershell -ExecutionPolicy Bypass -File BIRLESTIR.ps1` çalıştırır.
- Bir parça referansla gitmezse (09'da p12) parçayı ikiye böl (p12a/p12b), BIRLESTIR.ps1'deki listeyi düzelt, eski betiği çöpe at, yenisini yükle.
- 09-yilan-inek: tamamı Drive'da (11 küçük dosya, 14 Shorts parçası, 59 uzun video parçası, BIRLESTIR.ps1). Birleştirme yerelde sınandı (özet birebir).
- 27 Kasım: `.p12` parçası iki teslimde de (yılan–inek, semender) "can't be sent by reference" ile reddedildi; neden büyük olasılıkla `.p12` uzantısının sertifika dosyası (PKCS#12) sayılması (`.p10` da "pkcs10" etiketi aldı). drive_parca.py artık parçaları `.parcaNN` diye adlandırıyor. Semender teslimi: p12 → p12a/p12b bölündü, BIRLESTIR.ps1 güncellendi, eski kopya çöpe atıldı. Drive klasörü: teslim/10-semender (1ghNy-8erUh11-Zgx6UpQutvnmgUP5qQ6), 64 dosya.
- 27 Kasım: Drive teslim/11-bahce-yilani (1G7Cu4phmTVy7kNYUrXzUGsNRt4LWmaQ2, 59 dosya) ve teslim/3d-seri-1 (1wLLLKmYOVSyeR-ZKbxoyCO3oRziDrN7h, 67 dosya) yüklendi, eksiksiz; .parcaNN adlandırmasıyla hiç red yok.
- 28 Kasım: teslim/3d-seri-2 Drive klasörü 1hJJg3pcBzggorFdRWtISYG_M5_nlHxaW (50 dosya: 10 Shorts × 3–4 parça, yükleme metinleri, BIRLESTIR.ps1, YUKLEME_LISTESI.txt).
- 28 Kasım: teslim/12-ev-orumcegi Drive klasörü 18ezVlEM1xicxQockgFqZ4iNaCkf1DNa3 (61 dosya: video 40 parça, 3 Shorts, 3 kapak, altyazı, yükleme metinleri, BIRLESTIR.ps1, YUKLEME_LISTESI.txt).
- 28 Kasım: teslim/13-ciyan Drive klasörü 1qfpImRQ_gZEM3lgx_Ueq-9_9hafjdMOY (63 dosya: video 43 parça, 3 Shorts (4+4+3 parça), 2 kapak, altyazı, 4 yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; red yok).
- 28 Kasım: teslim/14-karinca Drive klasörü 1kz0irTIt5u-9pWZTMA4eadc3ThTrTf3D (56 dosya: video 37 parça, 3 Shorts (3+3+3 parça), 3 kapak, altyazı, 4 yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; red yok).
- 28 Kasım: teslim/3d-gercekci-test Drive klasörü 1BxNSpKxpuX0gn4kEHXgSL6Gpjozh_S82 (18 dosya: 3 Shorts parçaları, 3 yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt).
- 28 Kasım: teslim/15-kis-derlemesi Drive klasörü 1NddyMTnKiN76e-AoMd2NEH_AsosnS-D7 (102 dosya: video 81 parça, 3 Shorts (4+4+3 parça), 3 kapak, altyazı, 4 yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; red yok).
- 28 Kasım: teslim/3d-gercekci-1 Drive klasörü 1iP3HucAKRtBHdsoa9koJVEZgWNTASFY6 (23 dosya: 4 Shorts parçaları, 4 yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt).
- 29 Kasım: teslim/3d-gercekci-2 Drive klasörü 1clkRyFNxqx9KcfOSOe4R5vUQNQTiaoZu (24 dosya: 4 Shorts 18 parça, 4 yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; red yok).
- 30 Kasım kural hatırlatması: PMC reCAPTCHA verirse adres biçimi değiştirilerek tekrar denenmez (captcha atlatma yok). Bunun yerine NCBI eutils kaydı, Europe PMC ya da başka açık kaynak kullanılır; açılamayan kaynak kullanılmaz. (Paket 3'te senarist ?report=classic ile tekrar denedi; içerik doğru ama yöntem bir daha kullanılmayacak.)
- 30 Kasım: teslim/3d-gercekci-3 Drive klasörü 1b58ukcaKGOsUsLPpBOU44Dto1xo1qZC5 (23 dosya: 4 Shorts 17 parça, 4 yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; red yok).
- 30 Kasım: teslim/3d-gercekci-2-3 (kanca kapaklı 8 Shorts) Drive klasörü '3d-gercekci-2-3-kanca' 1THwdwenyAK4YcfGKfbANWzn_rFpULiGI (45 dosya, red yok). Eski 3d-gercekci-2 ve 3d-gercekci-3 klasörlerinin yerine geçer.
- 30 Kasım: teslim/4-gizli-dunyalar Drive klasörü 1_xMmQmfB49v1rq1TbE_rD0928cPwsc2y (21 dosya, red yok).
- 30 Kasım: teslim/5-halk-inanisi Drive klasörü 1fp4oJZF8eNOoTBD1qqdP699vpfK3VRfc (22 dosya, red yok).
- 30 Kasım: teslim/5-halk-inanisi güncel hâli (karga/kırlangıçta Samsun ifadesi çeşitlendirildi) Drive '5-halk-inanisi-v2' 14aHUTsXjbjGQPnl413eF3Ofa6pTzbLD_ (22 dosya, red yok). Eski '5-halk-inanisi' klasörü KULLANILMAZ.
- 30 Kasım: teslim/6-kedi-kopek Drive klasörü 1ycdcNOiF1lRB7UX2KEHI2HSrNCfqEoL0 (27 dosya, red yok).
- 12.12.2026 08:56: teslim/16-kangal-kurt Drive klasörü 1pPpU0m7DJK_Zy6yYTDvUq0uozadTP8UI (115 dosya: video 108 parça, 3 kapak, altyazı, yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; red yok).
- 12.12.2026 11:15: 16-kangal-kurt **v2** (112 cümle, 7:05) Drive klasörü 16T5vh-lA-OjvqeUAjRGba5nNf_MkzCyn (81 dosya: video 74 parça, 3 kapak, altyazı, yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; eksik yok). 08:56 klasörü (1pPpU0m7…) ESKİ sürüm, kullanılmaz.
- 16.12.2026 00:24: teslim/18-ak-leylek Drive klasörü '18-ak-leylek (PC yükleme)' 1HztnTvBry2VKiumIyebMAxYYFlJSzZXa (68 dosya: video 62 parça (7 MB), 2 kapak, altyazı, yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; eksik/ikili yok). Yerel _drive silindi.
- 16.12.2026 02:24: teslim/19-kirpi-hikaye Drive klasörü '19-kirpi-hikaye (PC yükleme)' 1u3iFyrgqPncoiOmiubZI1P_vtk6sDifl (64 dosya: video 58 parça (7 MB, toplam 405.346.689 bayt = yerel video), 2 kapak, altyazı, yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; hepsi yüklendi). Yerel _drive silindi.
- 16.12.2026 03:57: kirpi v2 (rakip kalıbı, puan 82,6) Drive klasörü '19-kirpi-hikaye v2 (PC yükleme)' 13EfB1XE5Z5SdAu4bh5ecyCeXoDtl7F-c (64 dosya: video 58 parça (7 MB, toplam 399.645.695 bayt = yerel video), 2 kapak, altyazı, yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; hepsi yüklendi). Eski 1u3iFyrg… klasörü 'ESKİ - KULLANMA - 19-kirpi-hikaye' adını aldı (çöpe atmak kanal sahibinin onayına bağlı). Yerel _drive silindi.
- 16.12.2026 08:02: kirpi v3 (rakibe birebir, puan 82,1) Drive klasörü '19-kirpi-hikaye v3 (PC yükleme)' 1Ls2PqIlzwVEl1uXenMG_2abXnt9_kMgU (55 dosya: video 49 parça, toplam 341.817.707 bayt = yerel video). v2 klasörü 13EfB1XE… adı 'ESKİ - KULLANMA - 19-kirpi-hikaye v2' oldu. Yerel _drive silindi.
- 16.12.2026 09:00: kirpi v4 (ekranda ABONE OL düğmesi 0:46 ve 3:53, sağ altta AVLU yazısı geri geldi; puan 82,1) Drive klasörü '19-kirpi-hikaye v4 (PC yükleme)' 1002v7v8T3Gjf5YFgfFndyLvx9g4Swp2P (55 dosya: video 49 parça, toplam 341.988.586 bayt = yerel video; son parça 5.988.586). v3 klasörü 1Ls2Pq… adı 'ESKİ - KULLANMA - 19-kirpi-hikaye v3' oldu. Yerel _drive silindi.
- 16.12.2026 12:21: kanal sahibi "Eski klasörleri sil": 'ESKİ - KULLANMA - 19-kirpi-hikaye' (1u3iFyrg…), '… v2' (13EfB1XE…), '… v3' (1Ls2Pq…) Drive çöpüne atıldı (30 gün içinde geri alınabilir). Geçerli: v4 1002v7v8T3Gjf5YFgfFndyLvx9g4Swp2P.
- 16.12.2026 14:08: kirpi v5 (küçük seçenek: Diken açılış/bahar/son, sonbahar tilki, iki göz, porsuk; puan 83,7) Drive klasörü '19-kirpi-hikaye v5 (PC yükleme)' 1O7j3_rJv9aSFoq1zUds_rgHTlWmtDhba (53 dosya: video 47 parça, toplam 324.822.352 bayt = yerel video; son parça 2.822.352). v4 klasörü 1002v7v8… adı 'ESKİ - KULLANMA - 19-kirpi-hikaye v4' oldu. Yerel _drive silindi.
- 16.12.2026 15:43 Drive: '18-ak-leylek v2 (PC yükleme)' 1uNEtEuC9dK7AomW0B6ieQSVzLkeON74n oluşturuldu (65 dosya). v1 1HztnTvBry2VKiumIyebMAxYYFlJSzZXa → 'ESKİ - KULLANMA - 18-ak-leylek v1'.
- 17.12.2026 13:46: teslim/20-kurt Drive klasörü 1d7S9Oh6CZTyMBJ9QV2oS12NCGg51lbt3 ("20-kurt (PC yükleme)", 103 dosya: video 96 parça 7 MB, 3 kapak, altyazı, yükleme metni, BIRLESTIR.ps1, YUKLEME_LISTESI.txt; red yok, boyut toplamı 665.052.774 doğrulandı).
