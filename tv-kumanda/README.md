# 📺 Philips TV Kumandası

Philips **Android TV / Google TV** için telefondan kullanılan kumanda ve Ambilight paneli.

## Neler yapar?

Panel beş sekmeden oluşur:

**🎮 Kumanda**
- Güç, ana ekran, kaynak, yön tuşları, OK, geri, ses (basılı tutunca hızlı), sessiz, kanal, oynat/duraklat,
  rakamlar, renkli tuşlar, altyazı; ses kaydıracı
- **👆 Kaydır modu:** yön tuşları yerine parmağını kaydırarak gezin. Kaydır = yön (kaydırmaya devam ettikçe
  yeni adım), dokun = OK, basılı tut = Geri. Seçim hatırlanır.
- **🖱️ Fare modu:** TV'nin ekranı telefonda görünür (birkaç saniyede bir yenilenir). Görüntüde nereye dokunursan TV'de
  oraya tıklanır; sürükleyince sayfa kayar, basılı tutunca uzun basılır. İstersen TV'de de tıklama noktası görünür.
  Web'de gezinmek için idealdir. Netflix gibi korumalı videolar görüntüde siyah çıkar. **📸** düğmesi o anki TV ekranını
  telefona (İndirilenler) kaydeder. *(ADB gerekir, aşağıya bakın)*
- **⌨️ Yazı yaz:** YouTube/Netflix araması, web adresi ya da şifreyi telefon klavyesiyle yaz; Sil, Temizle, Enter.
  Türkçe harfler TV'ye ş→s, ğ→g, ı→i olarak gider (Android'in yazı komutu yalnızca İngilizce harfleri destekler).
  *(ADB gerekir)*

**✨ Işık (Ambilight)**
- Aç/kapat; videoyu takip et, rahat (göz dostu), canlı, oyun, müziğe göre, ekolayzır, lav, okyanus
- **Hareketli efektler:** gökkuşağı, mum ışığı, gün batımı, nefes (seçili renkle), disko, polis. Efektleri program
  oynatır; program açık kaldıkça sürer, başka bir ışık seçilince durur.
- **Sabit renk:** hazır renkler ya da istediğin renk, parlaklık ayarıyla; beğendiğin renkleri kaydet
  (silmek için renge basılı tut)

**📺 Kanallar** — üstteki seçiciyle **📡 TV kanalları** ya da **🌐 IPTV**

*TV kanalları*
- TV'deki kanal listesi, adla ya da numarayla arama
- ☆ ile favori kanallar; favoriye tek dokunuşla geçiş (çıkarmak için basılı tut)
- TV doğrudan kanal değiştirmeyi kabul etmezse kanal numarası tuşlanarak geçilir

*IPTV*
- Hazır gelen listeler: **Türkiye – ücretsiz kanallar** ve **Türkçe yayınlar – tüm ülkeler**
  ([iptv-org](https://github.com/iptv-org/iptv): kanalların herkese açık, ücretsiz yayınları; ~200+ kanal)
- **＋ Kendi M3U listeni ekle:** operatörünün ya da bir kanalın verdiği M3U/M3U8 bağlantısı (en fazla 10 liste)
- Arama, gruba göre süzme, logolar, ☆ favoriler (sahnelerde de seçilebilir)
- **📅 Yayın akışı:** her kanalın yanında şu an oynayan program (ilerleme çubuğuyla) ve sıradaki program; 📅 ile
  kanalın sonraki programları. XMLTV biçimini kullanır; sırasıyla denenir: listeye senin girdiğin akış adresi
  (**📅 Akış adresi** ya da liste eklerken), listenin kendi içinde yazan adres, hazır ücretsiz Türkiye akışı.
  Kanallar önce kimliğinden, olmazsa adından eşleştirilir ("TRT 1 (1440p)" = "TRT 1"). Akış 6 saatte bir yenilenir.
- **⏪ Son izlenenler:** son açtığın 10 IPTV kanalı (sahneyle açılanlar dahil), tek dokunuşla yeniden aç
- Kanala dokununca yayın **TV'de VLC ile** açılır (TV'de yoksa Play Store'dan ücretsiz VLC kurun). *(ADB gerekir)*
- İsteğe bağlı kilit: PIN belirlersen grubu ya da adı XXX, Adult, Yetişkin, 18+ gibi olan kanallar PIN girilmeden
  gösterilmez. Varsayılan olarak kapalıdır, her şey görünür. PIN dosyada açık yazılmaz (özeti saklanır).
- Yalnızca yasal listeler kullanın: kanalları izinsiz yayınlayan ücretli "IPTV" abonelikleri yasa dışıdır.

**🎬 Sahneler**
- Tek dokunuşla birden çok ayar: Ambilight (stil, renk ya da efekt), ses seviyesi, açılacak uygulama / favori kanal /
  TV yayını ve uyku zamanlayıcısı. TV kapalıysa önce açılır.
- Hazır sahneler: Film gecesi, Maç, Parti, Uyku. **✎ Düzenle** ile değiştir, **＋ Yeni sahne** ile kendi sahneni yap.
- Uygulamalar listesi ve uyku zamanlayıcısı (15 dk – 1,5 saat sonra Ambilight'ı ve TV'yi kapatır)

**🛠️ Araçlar**
- **🔗 Telefondan TV'ye gönder:** YouTube ya da web bağlantısını yapıştırıp TV'de aç; "📋 Kopyaladığım bağlantıyı TV'de aç"
  tek dokunuşla panodaki bağlantıyı gönderir. YouTube'un kısa (youtu.be) ve Shorts bağlantıları TV uygulamasının açtığı
  biçime çevrilir. Web sayfaları için TV'de bir tarayıcı kurulu olmalı. *(ADB gerekir)*
- **📷 Fotoğraf/video:** TV'deki yerleşik Chromecast ile (Google Fotoğraflar → Yayınla) — panelde kısa rehber var.
- **🧹 TV bakımı:** boş depolama, boş bellek ve son yeniden başlatmadan beri geçen süre (gerekirse ipucu verir);
  **Önbelleği temizle** (tüm uygulamaların önbelleği, girişler silinmez), **Arka planı kapat**, **TV'yi yeniden başlat**.
- **📦 Uygulamalar:** büyükten küçüğe boyutlarıyla; **Durdur** ya da **Kapat** (devre dışı bırak, geri açılabilir).
  Philips'in sistem uygulamaları, Play Store, Google hizmetleri ve TV ana ekranı korunur, kapatılamaz. *(ADB gerekir)*

**⚡ Güvenilir açma:** program TV açıkken TV'nin ağ (MAC) adresini bir kez öğrenip kaydeder. TV derin uykudayken güç
düğmesi ya da sahne, önce Wi-Fi üzerinden "uyandırma sinyali" (Wake-on-LAN) gönderip TV ağa dönene kadar dener.
TV'de *Ayarlar → Kablosuz ve ağlar → Wi-Fi ile aç (WoWLAN)* açık olmalı.

Kayıtlı renkler, sahneler, favori kanallar, IPTV listeleri/favorileri ve panelden kapatılan uygulamalar
`philips_kayitlar.json` dosyasında tutulur.

## Gerekenler

- TV ile **aynı Wi-Fi ağına** bağlı bir cihaz. İkisinden biri olabilir:
  - **Bilgisayar** (Windows, Mac ya da Linux), Python 3 kurulu olmalı. Windows'ta Microsoft Store'dan "Python 3" kurun.
  - **Android telefon**, Termux uygulamasıyla (F-Droid'den). Bilgisayar gerekmez.
- Ek bir kütüphane gerekmez.

## Kurulum

### Bilgisayarda

1. `philips_kumanda.py` dosyasını bilgisayara indirin.
2. Dosyanın olduğu klasörde terminal (Windows'ta Komut İstemi) açıp çalıştırın:

   ```
   python3 philips_kumanda.py
   ```

   Windows'ta komut `python philips_kumanda.py` olabilir.
3. Ekranda yazan adresi (ör. `http://192.168.1.20:8000`) **telefonun tarayıcısında** açın.

### Yalnızca Android telefonla (Termux)

1. **Termux**'u [F-Droid](https://f-droid.org/packages/com.termux/)'den kurun (Play Store'daki sürüm eskidir).
2. Termux'u açıp şu satırı yapıştırın ve Enter'a basın (kurulum birkaç dakika sürer, soru sorarsa Enter'a basın):

   ```
   pkg upgrade -y && pkg install -y python android-tools && curl -Lo ~/kumanda.py https://raw.githubusercontent.com/aliyaziciogluuu-bit/Deneme-2/ccr-b1258467-glc2dv/tv-kumanda/philips_kumanda.py && python ~/kumanda.py
   ```

3. Telefonun tarayıcısında `http://localhost:8000` adresini açın.

Program ilk açılışta `kumanda` komutunu kendisi kurar; sonraki seferlerde Termux'u açıp yalnızca `kumanda` yazmanız yeterli.
(`pkg upgrade` önemlidir: atlanırsa ADB aracı eski kütüphanelerle kurulup "CANNOT LINK EXECUTABLE" hatası verebilir.)

### Ana ekrana tek dokunuşluk simge (Termux:Widget)

Program Termux'ta her açıldığında `~/.shortcuts/TV Kumandası` kısayolunu kendisi oluşturur. Bir kez:

1. F-Droid'den **Termux:Widget**'ı kurun (Termux ile aynı yerden).
2. Ana ekranda boş bir yere basılı tutun → **Widget'lar** → **Termux:Widget** → **Termux shortcut** (tek simge)
   → **TV Kumandası**.

Simgeye dokununca program kapalıysa başlar, sonra panel tarayıcıda açılır. Program zaten açıksa doğrudan panel açılır.

### Yazı yazma ve fare için (bir kez, ADB)

Philips'in kumanda arayüzünde yazı gönderme ve ekrana tıklama yok; bunlar Android'in ADB aracıyla yapılır.
Panelde ilk kez kullandığınızda adımlar ekranda çıkar:

1. Termux'ta: `pkg install -y android-tools`
2. TV'de: *Ayarlar → Android ayarları → Cihaz Tercihleri → Hakkında* → **Derleme**'ye 7 kez basın;
   sonra *Geliştirici seçenekleri* → **USB hata ayıklama**'yı açın (varsa **Ağ üzerinden ADB**'yi de). Kablo gerekmez.
3. Panelde **Tekrar dene**'ye basınca TV'de "USB hata ayıklamaya izin verilsin mi?" çıkar:
   **Her zaman izin ver**'i işaretleyip **Tamam**'a basın.

ADB, TV'ye geniş erişim verir; yalnızca kendi telefonunuza izin verin.

**Yeni sürüme güncellemek için:** panelde **⚙️ → 🔄 Güncelleme → Şimdi güncelle**. Program yeni sürümü indirir,
bozuk olmadığını denetler, eskisini `kumanda.py.yedek` olarak saklar ve kendini yeniden başlatır; sayfa kendiliğinden
yenilenir. Panel günde bir kez kendiliğinden denetler; yeni sürüm varsa ⚙️ düğmesinde kırmızı nokta çıkar.
Eşleşme, sahneler, favoriler ve IPTV listeleri korunur.

Güncelle düğmesi olmayan eski bir sürümden geçerken bir kez elle: programı durdurun (Termux'ta **CTRL** sonra **C**,
ya da bildirimi aşağı kaydırıp **Exit**) ve şunu yapıştırın:

```
pkg install -y android-tools && curl -Lo ~/kumanda.py https://raw.githubusercontent.com/aliyaziciogluuu-bit/Deneme-2/ccr-b1258467-glc2dv/tv-kumanda/philips_kumanda.py && python ~/kumanda.py
```
Uyku zamanlayıcısı ya da Ambilight efekti çalışırken program telefonu kendiliğinden uyanık tutar, bitince bırakır
(pil dostu). Ayrıca Ayarlar → Uygulamalar → Termux → Pil → **Kısıtlama yok** seçin.

### İlk eşleştirme (bir kez)

1. TV açık olsun.
2. Sayfada **"Ağda TV ara"**ya basın ve çıkan TV'yi seçin.
   Bulamazsa IP adresini elle girin. TV'de bulmak için: *Ayarlar → Kablosuz ve ağlar → Kablolu veya Wi-Fi → Ağ ayarlarını göster*.
3. TV ekranında 4 haneli bir kod çıkar. Kodu sayfaya yazıp **Eşleştir**'e basın.

Eşleşme `philips_ayar.json` dosyasına kaydedilir; program her açıldığında yeniden eşleştirmek gerekmez.

**İpucu:** Sayfayı tarayıcının menüsünden **"Ana ekrana ekle"** ile telefona uygulama gibi ekleyebilirsiniz.

## Sorun giderme

| Sorun | Çözüm |
|---|---|
| TV bulunamıyor | TV ile cihaz aynı Wi-Fi'da mı? Misafir ağı ya da 5 GHz / 2,4 GHz ayrımı engel olabilir. IP'yi elle girin. |
| TV kapalıyken açılmıyor | TV'de *Ayarlar → Kablosuz ve ağlar → Wi-Fi ile aç (WoWLAN)* seçeneğini açın. |
| "TV bu kumandayı tanımıyor" | ⚙️ Ayarlar → *Başka TV ile eşleştir* ile yeniden eşleştirin. |
| Bir Ambilight stili çalışmıyor | Bazı modellerde her stil bulunmaz; başka bir stil deneyin. |
| Uyku zamanlayıcısı ya da efekt durdu | Programın (bilgisayarda ya da Termux'ta) açık kalması gerekir. |
| IPTV kanalı açılmıyor | "[Not 24/7]" yazanlar gün boyu yayın yapmaz, "[Geo-blocked]" yazanlar yurt dışından açılmaz; başka kanal deneyin. TV'de VLC kurulu olsun. |
| Yayın akışı görünmüyor | Hazır akış kaynağı o an erişilemiyor ya da kanalı tanımıyor olabilir; **📅 Akış adresi** ile başka bir XMLTV adresi girin. |
| IPTV listesi indirilemiyor | Telefonun internet bağlantısını ve liste adresini kontrol edin; ↻ Yenile'ye basın. |
| Kanal listesi boş | TV'de kayıtlı uydu/anten kanalı yoksa liste boş gelir; yalnızca uygulamalardan izliyorsanız normaldir. |
| Efektler kesik kesik | Efekt hızı Wi-Fi'ya bağlıdır; telefonu modeme yaklaştırın. |
| Fare/yazı: "ADB ile bağlanılamadı" | TV'de USB hata ayıklama açık mı? TV yeniden başladıysa izin penceresi tekrar çıkabilir. |
| Fare modunda görüntü siyah | Netflix, Disney+ gibi uygulamalar ekran görüntüsünü engeller; tıklama yine çalışır. |
| Simgeye dokununca panel açılmıyor | Ayarlar → Uygulamalar → Termux → **Diğer uygulamaların üzerinde göster** iznini verin. |

## Güvenlik notu

Panel yalnızca ev ağınızdan açılır ve şifre sormaz: aynı Wi-Fi'daki herkes TV'yi kontrol edebilir.
TV kendi imzaladığı bir sertifika kullandığı için, program yalnızca TV bağlantısında sertifika doğrulaması yapmaz.

Saphi ya da Titan OS çalışan (Play Store olmayan) Philips TV'lerde test edilmedi.
