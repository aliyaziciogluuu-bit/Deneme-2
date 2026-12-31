# DEVİR – Rogue Frame Studio (eski Evdeki Makine)
Yazan: Avlu 2 oturumu, 29.12.2026 19:24. Kanal sahibi (29.12.2026 19:23): "Evdeki makine ortamına gerekli bilgileri ver, yeni kanalı oradan konuşalım."

## 1. Kanal
- Eski ad Evdeki Makine → **Rogue Frame Studio**, @rogueframestudio, kimlik UCxnjJ7NqMwldxoNyfyQEEHQ. Ad, adres, logo ve açıklama 29.12.2026'da kanal sahibi tarafından değiştirildi.
- Konu: kısa anime aksiyon hikâyeleri, yapay zekâ animasyonu. **Yalnız koala kanalı değil**; her hikâyede yeni kahraman olabilir. Ad koalaya bağlı olmasın ve Türkçe olmasın istendi.
- Dil: başlık, açıklama, yorum **İngilizce**. Kanal sahibiyle konuşma Türkçe.
- Kanal açıklaması: Short anime action stories. New heroes, new worlds, no slow moments. Animations are made with AI.
- Logo, kapak: paket/kanal/logo.png, banner.png (telefonda görünen alan ≈1240x410, yazı buna sığdırıldı; kanal sahibinin yeni kapağı yükleyip yüklemediği bilinmiyor).
- vidIQ'ya bağlı DEĞİL; yüklemeyi kanal sahibi telefondan yapıyor. Eski ev aletleri videoları için öneri: silme, istenirse "Liste dışı" (karar verilmedi).

## 2. Yayındaki video
- **While He Sleeps, His Toy Fights 🐨** · youtube.com/shorts/3mVR7OnoUWQ · 29.12.2026 ≈17:30 · 0:42 · herkese açık, çocuklara özel değil.
- Dosya: kurgu/koala_anime_v4.mp4. Kapak: kaslı koala karesi (paket/kapak_A_EN.jpg).
- Sabit yorum: Who should the koala fight next? 👇
- 1 sa 33 dk sonra: 1 izlenme, 0 beğeni, 1 yorum (bizim), 3 abone. Son 28 gün 10,6 B görüntüleme / 21,3 saat (≈7 sn/görüntüleme, eski videolar).
- **Karar noktası 31.12.2026 akşamı (48 saat).** Birkaç yüz gösterim varsa "İzlemeyi seçenler" oranına bak, düşükse ilk saniyeyi değiştir. Hâlâ gösterilmiyorsa sorun dağıtımda olabilir; yeni kanal seçeneğini kanal sahibiyle konuş. **Bu sonuç gelmeden yeni bölüme para harcamayı önermedik.**
- Videoyu silme, yeniden yükleme.

## 3. Kanal sahibinin istekleri
- "Baya aksiyon dövüş" istiyor; sakin ya da masal gibi olmasın, film gibi akıcı olsun, kesmeler hissedilmesin.
- Gölge çocuğa **uzansın** (dokunmadan). Çocuk **hiç uyanmasın**, uyurken görünsün.
- Örnek kanal: @promptragestudio (arastirma/promptragestudio_analiz.md). Birebir kopya yok; bizim farkımız yeşil ışık, yaprak bıçaklar, tek gözlü şapkalı gölge.
- Karakter kanal sahibinin gönderdiği oyuncak koaladan geldi.

## 4. Karakter ve üretim
- Koala: nane yeşili, sol kulağında çarpı dikişli sarı yama, göğsünde okaliptüs yaprağı. Referans: gorseller/ref_an_koala.jpg. Gölge "Uyku Hırsızı": mürekkep siyahı, yırtık şapka, TEK yuvarlak beyaz göz. Çocuk: gorseller/ref_cocuk.jpg (üretilmiş çizgi karakter).
- Model: Seedance 2.0 (Replicate), 15 sn 720p 9:16 sesli, **parça başı ≈2,70 $**; her parçanın son karesi sonrakinin ilk karesi. İstemler: istemler/. Ana kare: nano-banana-pro ≈0,15 $.
- Kurgu: kurgu/anime_tam4.sh (sarsıntı, flaş, donma, ilk kareye dönen döngü). Sahne listesi: sahne_listesi_anime.md.
- Harcama kaydı: hayvan-kanali/kanal/butce.md içindeki "Evdeki Makine koala" satırları.

## 5. Dersler
- Vuruşun sonucunu kesip atma: "yaratık saldırıyor, birden koala yerde" şikâyeti geldi. Yasak kare varsa rötuşla (kurgu/yara_temizle.py yarayı yeşil ışığa çevirdi).
- Göz ve yama her istemde ayrıntılı tarif edilsin (gözler burnun hemen ÜSTÜNDE, yama kulakta, tek koala); yoksa kayıyor.
- Kling ile tek tek sahne birleştirmek kopuk durdu; Seedance'te 15 sn tek akış çok daha iyi oldu.
- Bilinen zayıflık: ilk 15 sn'de koala daha koyu yeşil, sonra açılıyor. 2. bölümde renk her istemde sabitlensin.
- Müzik geçişlerini kulakla yalnız kanal sahibi dinleyebilir.

## 6. Değişmeyen kurallar
- Her harcamadan önce tam tutar yazılır, kanal sahibinin o tutara onayı beklenir. Bu devir hiçbir harcamaya ya da yayına onay değildir.
- Kanal sahibinin telefonu ve e-postası yazılmaz. Gerçek bebeğin fotoğrafı hiçbir dış servise gitmez; yalnız kırpılmış oyuncak kullanılabilir. Gerçek çocuk görüntüsü yok.
- Kan, yara yok; hasar pamuk ve ışıkla gösterilir. Başkasının videosu indirilmez.
- Yapay zekâ beyanı açıklamada ve YouTube ayarında verilir.
- Göndermeden önce ffprobe ve tam çözme kontrolü; yuv420p, high, faststart.
- Yeni bölümde önce ilk kare ve ilk olay kanal sahibine gösterilir.

## 7. Açık işler
1. Zil simgesindeki okunmamış bildirim ve videoda "Kısıtlama" yazıp yazmadığı (kanal sahibinden istendi).
2. 31.12 akşamı veri: izlenme, "İzlemeyi seçenler / kaydıranlar", tutma grafiği.
3. 2. bölüm fikri: "Will the shadow come back tomorrow?" sorusunun devamı; sabit yoruma gelen isteklerden düşman seçilebilir. Öneri: "Koala vs Shadows" oynatma listesi.
4. Eski ev aletleri videoları: liste dışı mı kalsın mı?
