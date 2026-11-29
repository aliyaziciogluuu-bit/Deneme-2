# 📺 Philips TV Kumandası

Philips **Android TV / Google TV** için telefondan kullanılan kumanda ve Ambilight paneli.

## Neler yapar?

Panel dört sekmeden oluşur:

**🎮 Kumanda**
- Güç, ana ekran, kaynak, yön tuşları, OK, geri, ses (basılı tutunca hızlı), sessiz, kanal, oynat/duraklat,
  rakamlar, renkli tuşlar, altyazı; ses kaydıracı
- **Dokunmatik yüzey:** yön tuşları yerine parmağını kaydırarak gezin. Kaydır = yön (kaydırmaya devam ettikçe
  yeni adım), dokun = OK, basılı tut = Geri. Seçim hatırlanır.

**✨ Işık (Ambilight)**
- Aç/kapat; videoyu takip et, rahat (göz dostu), canlı, oyun, müziğe göre, ekolayzır, lav, okyanus
- **Hareketli efektler:** gökkuşağı, mum ışığı, gün batımı, nefes (seçili renkle), disko, polis. Efektleri program
  oynatır; program açık kaldıkça sürer, başka bir ışık seçilince durur.
- **Sabit renk:** hazır renkler ya da istediğin renk, parlaklık ayarıyla; beğendiğin renkleri kaydet
  (silmek için renge basılı tut)

**📺 Kanallar**
- TV'deki kanal listesi, adla ya da numarayla arama
- ☆ ile favori kanallar; favoriye tek dokunuşla geçiş (çıkarmak için basılı tut)
- TV doğrudan kanal değiştirmeyi kabul etmezse kanal numarası tuşlanarak geçilir

**🎬 Sahneler**
- Tek dokunuşla birden çok ayar: Ambilight (stil, renk ya da efekt), ses seviyesi, açılacak uygulama / favori kanal /
  TV yayını ve uyku zamanlayıcısı. TV kapalıysa önce açılır.
- Hazır sahneler: Film gecesi, Maç, Parti, Uyku. **✎ Düzenle** ile değiştir, **＋ Yeni sahne** ile kendi sahneni yap.
- Uygulamalar listesi ve uyku zamanlayıcısı (15 dk – 1,5 saat sonra Ambilight'ı ve TV'yi kapatır)

Kayıtlı renkler, sahneler ve favori kanallar `philips_kayitlar.json` dosyasında tutulur.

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
   pkg update -y && pkg install -y python && curl -Lo ~/kumanda.py https://raw.githubusercontent.com/aliyaziciogluuu-bit/Deneme-2/ccr-b1258467-glc2dv/tv-kumanda/philips_kumanda.py && echo "alias kumanda='python ~/kumanda.py'" >> ~/.bashrc && python ~/kumanda.py
   ```

3. Telefonun tarayıcısında `http://localhost:8000` adresini açın.

Sonraki seferlerde Termux'u açıp yalnızca `kumanda` yazmanız yeterli.

**Yeni sürüme güncellemek için:** çalışan programı durdurun (Termux bildiriminde **Exit**), Termux'u yeniden açıp
şunu yapıştırın. Eşleşme, sahneler ve favoriler korunur:

```
curl -Lo ~/kumanda.py https://raw.githubusercontent.com/aliyaziciogluuu-bit/Deneme-2/ccr-b1258467-glc2dv/tv-kumanda/philips_kumanda.py && python ~/kumanda.py
```
Program arka planda çalışırken Android'in onu kapatmaması için Termux bildirimindeki "Acquire wakelock"
kendiliğinden açılır; ayrıca Ayarlar → Uygulamalar → Termux → Pil → **Kısıtlama yok** seçin.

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
| Kanal listesi boş | TV'de kayıtlı uydu/anten kanalı yoksa liste boş gelir; yalnızca uygulamalardan izliyorsanız normaldir. |
| Efektler kesik kesik | Efekt hızı Wi-Fi'ya bağlıdır; telefonu modeme yaklaştırın. |

## Güvenlik notu

Panel yalnızca ev ağınızdan açılır ve şifre sormaz: aynı Wi-Fi'daki herkes TV'yi kontrol edebilir.
TV kendi imzaladığı bir sertifika kullandığı için, program yalnızca TV bağlantısında sertifika doğrulaması yapmaz.

Saphi ya da Titan OS çalışan (Play Store olmayan) Philips TV'lerde test edilmedi.
