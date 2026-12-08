# PC'deki Claude için TEK KOMUT (08.12.2026 22:40; 22:52 Drive indirmesi eklendi)

Bu komut ONUNCU–ON BEŞİNCİ komutların hepsinin yerine geçer; onları ayrıca verme. Aşağıdaki kod bloğunu olduğu gibi bilgisayardaki Claude'a yapıştır.

```
YouTube Studio (masaüstü), kanal: Avludaki Komşular. Bütün saatler İstanbul saati.

KESİN YASAKLAR: hiçbir videoyu silme; yayındaki ya da planlı videoyu yeniden yükleme; hiçbir videoda "Şimdi yayınla" yok; planlı videoyu "Herkese açık"a çevirme; aşağıda yazmayan videoların tarihine, başlığına, açıklamasına dokunma. Planlı videolarda yalnız "Ayrıntılar" sekmesini kullan, Görünürlük ekranını açma (yeni yüklemeler hariç).

DOSYALAR (Google Drive'da):
  Drive → teslim → "pc-yukleme-08-aralik" klasörünü aç: https://drive.google.com/drive/folders/14oeFXZ60bOALPygzmnP-qJhhuCSYoFVC
  İçindeki 6 alt klasörü (1-boyun-citlatma, 2-donan-el-kar, 3-mikrodalga-su, 4-horoz-sagir, 5-sivilce-ucgen, 6-yara-yalatma) bilgisayara indir (klasöre sağ tık → İndir; zip gelirse aç).
  Videolar 3 MB'lık parçalar hâlinde (<ad>.mp4.parca01, parca02 ...). Her alt klasörde PowerShell aç ve çalıştır:
     powershell -ExecutionPolicy Bypass -File BIRLESTIR.ps1
  "<ad>.mp4 TAMAM" yazmalı (betik parçaları birleştirir ve SHA-256 özetini doğrular). "BOZUK" ya da "Eksik parca" yazarsa o klasörü Drive'dan yeniden indir ve tekrar çalıştır; yine olmazsa o videoyu atla, raporla.
  Sonuç: sivilce-ucgen.mp4, boyun-citlatma.mp4, donan-el-kar.mp4, horoz-sagir.mp4, mikrodalga-su.mp4, yara-yalatma.mp4
  ve her biri için <ad>_yukleme.txt, <ad>_kapak.jpg, <ad>_sabit_yorum.txt (aynı alt klasörde).
  Bir dosya eksikse o videoyu atla ve raporda yaz.

0) BAŞLAMADAN: İçerikler → süzgeç "Planlandı" → 9 Ara–31 Ara arasının ekran görüntüsünü al.
   Aşağıdaki başlıkları kanalda ara; zaten yüklenmiş olan videoyu TEKRAR YÜKLEME, yalnız tarihini kontrol et ve raporda yaz.

1) YENİ YÜKLEMELER — her birinde:
   başlık / açıklama / etiketler <ad>_yukleme.txt'den (SABİT YORUM bölümü açıklamaya GİRMEZ);
   Kitle: "Hayır, çocuklar için yapılmadı"; Değiştirilmiş/sentetik içerik: EVET; küçük resim seçeneği çıkarsa <ad>_kapak.jpg;
   Görünürlük → Planla → aşağıdaki tarih. Planlamadan önce o gün o saatte başka video var mı bak; varsa PLANLAMA, taslak bırak, raporla.
   a) boyun-citlatma.mp4   "Boynunu Çıtlatma! Nadiren Damar Yırtar 😱"     → 10 Ara 2026 Per 16:00   (ACİL)
   b) donan-el-kar.mp4     "Donan Eli Karla Ovmak Doğru mu? 🤔"            → 14 Ara 2026 Pzt 16:00
   c) mikrodalga-su.mp4    "Suyu Mikrodalgada Sakın Fazla Isıtma! 😨"       → 18 Ara 2026 Cum 18:00
   d) horoz-sagir.mp4      "Horoz Kendi Sesinden Sağır Olur mu? 🤔"         → 19 Ara 2026 Cmt 20:00
   e) sivilce-ucgen.mp4    "Bu Sivilceyi Sıkma! Tehlike Üçgeni 😱"          → 21 Ara 2026 Pzt 16:00
   f) yara-yalatma.mp4     "Köpek Yaranı Yalarsa Ne Olur? 😬"               → 23 Ara 2026 Çar 18:00
   Beklenen mevcut planlar (çakışma değil): 18 Ara 12:00 bahçe yılanı Shorts + 16:00 tavuk; 19 Ara 12:00 Shorts + 18:00 örümcek uzun; 23 Ara 12:00 çıyan Shorts + 19:00 3D seri-2.
   19 Ara için: "Arılar Çiçeğin Adresini Dansla Nasıl Veriyor?" hâlâ 19 Ara 19:00'daysa → Planla ile 18 Oca 2027 19:00 yap; zaten Ocak'taysa dokunma.

2) "SAKIN!" OYNATMA LİSTESİ:
   "Sakın!" adlı liste yoksa aç: Başlık "Sakın! – Yapma, Önce İzle"; Açıklama "Yaptığımız sıradan bir şeyin vücutta ya da evde neye yol açtığını 25 saniyede gösteren Shorts'lar. Kaynaklar her videonun açıklamasında."; Herkese açık.
   Listeye ekle (yayında ya da planlı): Ayazda Demir Direği Sakın Yalama! · Fare Pisliğini Sakın Süpürme! · Hapşırığını Tutma! Boğazın Yırtılabilir · Çamdaki Bu Keseden Köpeğini Uzak Tut! · Boynunu Çıtlatma! Nadiren Damar Yırtar · Bu Sivilceyi Sıkma! Tehlike Üçgeni · Suyu Mikrodalgada Sakın Fazla Isıtma!
   EKLEME: Horoz Kendi Sesinden Sağır Olur mu? · Köpek Yaranı Yalarsa Ne Olur? · Donan Eli Karla Ovmak Doğru mu?

3) YILAN–İNEK (8 Ara 18:00'de yayına girdi):
   a) "Yılan İneği Sağar mı? (Boş Kalan Memenin Şüphelileri)" Herkese açık mı kontrol et; değilse bu maddeyi yapma, raporla.
   b) Kanal adıyla şu yorumu yaz ve SABİTLE:
      Senin köyünde yılan ve inek hakkında neler anlatılır? 🐍🐄 Ahırda hiç yılan gördün mü, sütü kim içiyordu sence? Ahırda yılan görürsen elle yakalamaya çalışma, mesafeni koru; ısırıldıysan hemen sağlık kuruluşuna, hayvanın ısırıldıysa veterinere danış. Yaz, konuşalım 🌿 Sıradaki komşu: yağmurdan sonra çıkan siyah sarı semender.
   c) Şu üç Shorts'ta Ayrıntılar → "İlgili video" = "Yılan İneği Sağar mı? (Boş Kalan Memenin Şüphelileri)" → Kaydet (tarihleri değişmesin):
      "Yılanın Ağzı Süt Emmeye Uygun mu? 🐍" (9 Ara) · "Kirpi İneğin Sütünü Emer mi? 🦔" (10 Ara) · "Boş Kalan Meme: Buzağı mı? 🐄" (15 Ara)
   d) "Kurbağaya Dokunursan Siğil Olur mu? (Elini Yıkaman Gereken Asıl Neden)" → Düzenleyici → Bitiş ekranı: video öğesi "Belirli video" = yılan–inek; abone öğesi kalsın; Kaydet.

4) RAPOR (tek mesaj):
   - 1a–1f: her biri için "Planlandı: <tarih saat>" ekran görüntüsü ya da neden yapılmadığı.
   - 10, 14, 18, 19, 21, 23 Ara'daki bütün planlı yayınların saatleriyle listesi.
   - Arılar videosunun son tarihi.
   - Sakın! listesinin adresi ve içeriği.
   - 3b sabit yorum, 3c üç Shorts'ın İlgili video alanı, 3d bitiş ekranı ekran görüntüleri.

SONRAKİ GÜNLER (şimdi yapma; yayın gününde ayrı iş): her yeni videonun sabit yorumu <ad>_sabit_yorum.txt'den yazılıp sabitlenir — boyun 10 Ara, donan el 14 Ara, mikrodalga 18 Ara, horoz 19 Ara, sivilce 21 Ara, yara yalatma 23 Ara (yayın saatinden sonra).
```
