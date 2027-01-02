# Öneri kutusu

Ofisteki herkes kanalı büyütecek fikirleri buraya önerir: çalışanlar, denetçiler ve yönetici. Fikirler değerlendirilip kanal sahibine sunulur. Son kararı kanal sahibi verir.

## Nasıl çalışır?

1. **Öneri:** Her ajan raporunun sonunda kendi alanından fikir önerir:
   - görsel, hareket, ses
   - başlık, öykü, SEO
   - kalite, iş akışı
   - strateji, yeni içerik türü
   Patron her fikri aşağıdaki "Bekleyen" bölümüne ekler.
2. **Değerlendirme:** Kanal yöneticisi bekleyen fikirleri puanlar:
   - **Etki:** izlenme, abone ya da gelire katkı (1–5)
   - **Emek:** ne kadar iş (1–5, düşük iyi)
   - **Maliyet:** para harcar mı?
   - **Risk:** kanal kuralları, özgünlük, yanıltıcılık
   Gerekçeli bir öneri yazar: "sun", "beklet" ya da "ele".
3. **Sunum:** Patron en iyi 1–3 fikri kanal sahibine kısa ve anlaşılır bir dille sunar. Bu, teslimlerle birlikte ya da kullanıcı sorduğunda olur.
4. **Karar:** Ofisin elemek istediği fikirler de kanal sahibine tek satırla gösterilir; kesin eleme kanal sahibinin onayıyla olur. Kanal sahibinin kararı "Onaylanan" ya da "Reddedilen" bölümüne yazılır. Reddedilen fikir gerekçesiyle kalır, aynı fikir tekrar önerilmez.

---

## Bekleyen

- **K1 – Uyku sonunda yumuşak iniş: son 20–30 dakikada ses kısılır (kalite kontrol):** etki 2–3. Yönetici kararı BEKLET.
  - Önce K3'ten gelecek tutma verisine bakılacak.

- **Y7 – Para kazanmaya başlayınca orta reklamları kapatıp başlığa "No Mid-Roll Ads" (patron, rakip analizi 22 Kasım):** Rakiplerin en güçlü tıklama kancalarından biri "reklamsız" vaadi. Bizde ancak İş Ortağı Programı'na girince ve orta reklamlar gerçekten kapalıysa dürüstçe yazılabilir.
  - Değerlendirme: etki 3, emek 1, maliyet: orta reklam gelirinden vazgeçmek. Şimdilik beklet.
- **Y8 – 8 saatlik dosyaları Gumroad/Etsy'de satmak (patron, rakip analizi 22 Kasım):** Bazı kanallar kişisel kullanım için ~9 $'a satıyor. Önce ses kaynaklarının lisansı (CC BY, Pixabay) satışa izin veriyor mu, incelenmeli.
  - Değerlendirme: etki 2, emek 2, risk: lisans. Beklet.

## İç işler (patron uygular, kanal sahibine sunulmaz)

- **E1 – Vaat denetimi betiği (metin editörü, 19 Kasım):** Yükleme metnindeki kelimeleri (waves, wind, thunder, sounds, BGM, lofi, music, sweeps, drifts) `sahne.json` > `ses` ve hareket listesiyle otomatik karşılaştırıp uyarı veren betik. K2 `onay.py` içine katılacak.
- **M1 – Doğrulanabilir öğe listesi (metin yazarı, 19 Kasım):** Her sahne için nesne, konum, hareket var/yok ve ses var/yok listesi. Yapımcı taslaktan sonra çıkarır, metin yazarı ona bakarak yazar.

- **K2 – `onay.py`:** tek komutlu yayın öncesi otomatik kontrol (kalite kontrol). Etki 3.
  - Ek (kalite kontrol, 19 Kasım): `--titreme` seçeneği mum ve fener bölgelerinin parlaklık aralığını ölçüp "flicker" iddiasını rakamla doğrular.
  - Ek (kanal yöneticisi, 19 Kasım): Shorts için `bas` ve `son` kadrajlarının iki küçük kırpım karesini üretsin. Böylece yazıdaki öğenin iki uçta da görünüp görünmediğine bakılır.
- **Y3 – Shorts kancalarını çeşitlendirme ve deneme (metin yazarı):** POV'un yanında soru, talimat ve rakam kalıpları denenecek, sonuçlar `ilerleme.md`'de izlenecek. Ekran yazısıyla uyum kuralı korunacak.
- **P1 – Shorts sonuna "Full 3-hour version on the channel" yazısı (yapımcı):** Yalnızca İlgili video bağlı 2–3 Shorts'ta pilot. Sağ alt köşe kullanılmayacak.

## Sunulan (kanal sahibinin kararı bekleniyor)

_(şu an yok)_

## Onaylanan

- **Y9 – Yeni sahneler 3 yerine 8 saatlik (patron, 25 Kasım):** 4.000 saat hedefinin en hızlı yolu. Uyku izleyicisi videoyu bütün gece açık bırakır; rakiplerin en çok izlenenleri 8 saatlik. Yalnızca yeni sahneler için (aynı görüntüyü uzatıp yeniden yüklemek yok, özgün olmayan içerik riski). 4K paket ~600 MB, üretim ~1,5 saat. Etki 4–5. **Kanal sahibi 25 Kasım'da onayladı**; yayınlanmamış 18 uzun video (09–28) da 8 saate çevriliyor, eski 3 saatlik 1080p kopyaları kanal sahibinin onayıyla silindi.
- **Y10 – Başlıkların başına aranan ifade (patron, 25 Kasım):** Aramadan gelen izlenme çok az. YouTube arama önerilerinde çıkan ifadeler ("rain sounds for sleeping", "fireplace sounds 8 hours", "christmas ambience") başlığın ilk kelimelerine konur, sahne adı ikinci sıraya geçer. Önce yayınlanmamış videolarda denenir. Etki 3. **Kanal sahibi 25 Kasım'da onayladı**; 18 videonun başlıkları yenileniyor (28 hariç: Y4 deneyi sürüyor).
- **Y11 – Yükleme saatini izleyicinin saatine göre ayarlama (patron, 25 Kasım):** 20:00 Türkiye, ABD'de öğlen. Studio > Analytics > Kitle > "İzleyicilerinizin YouTube'da olduğu zamanlar" verisine göre seçilir. Kanal sahibinin ekran görüntüsü gerekir. Etki 2–3. **Kanal sahibi 25 Kasım'da onayladı.** 25 Kasım: Studio kartı "yeterli veri yok" diyor (6 abone). Saat şimdilik 20:00/19:30 kalıyor; abone sayısı birkaç yüze çıkınca ya da kart dolunca yeniden bakılacak.
- **Y2 – "Christmas Sleep Windows 🎄" oynatma listesi (metin yazarı).** Kanal sahibi 18 Kasım'da onayladı. Liste metni `kanal/noel_listesi.md` dosyasında. Aralık'taki Noel videolarının günlük talimatlarına "listeye ekle" notu kondu.
- **K3 – Haftalık tutma verisi (kalite kontrol).** Kanal sahibi 18 Kasım'da onayladı. Her çarşamba günlük talimatta hatırlatılıyor. Veri `ilerleme.md` dosyasındaki tutma tablosuna işlenir.

- **Başlık ve küçük resimde "4K" etiketi.** Önerisi kanal sahibinden geldi (18 Kasım). Uygulandı.
- **5 dilde başlık ve açıklama çevirisi.** Uygulandı. Etkisi birkaç hafta sonra Analytics > Coğrafya'da ölçülecek.
- **Çeşitli sahneler (21–28).** Önerisi kanal yöneticisinden geldi: Ocak'ta üç yağmur + soba videosu art arda geliyordu. Uygulandı.

- **E2 – Deniz ve fırtına sahnelerine gerçek dalga sesi (metin editörü).** Uygulandı (19 Kasım): 09 ve 23'e ayrı dalga katmanı eklendi; kanal sahibi dinleyip "duyuluyor" dedi.
- **Y4 – Uzun video başlık kalıbını çeşitlendirme (kanal yöneticisi).** Kanal sahibi 19 Kasım'da onayladı. 28 çay evinin başlığı tek kancalı yapıldı ("Spring Rain on the Cherry Blossoms 🌸 3 Hours in a Quiet Japanese Tea House with Irori Embers"). 13 Şubat'ta yayınlanacak; 27 Şubat'ta tıklama oranı öteki videolarla karşılaştırılacak. Eski başlık: "3 Hours Cherry Blossom Tea House 🌸🌧️ Spring Rain, Sakura & Irori Embers for Sleep & Study" (değişiklik 19 Kasım). Karşılaştırırken gösterimin nereden geldiğine de (arama / önerilen) bakılacak; yeni başlıkta "Sleep" yok. Sonuç zayıfsa yedek: "3 Hours Spring Rain on Cherry Blossoms 🌸 Quiet Japanese Tea House & Irori Embers for Sleep".
- **Y5 – Yağmur oynatma listesi.** Kanal sahibi "Rain & Fireplace Sounds for Sleep" listesini zaten açmıştı. 22, 23, 24, 25 ve 28'in yayın günü talimatına "listeye ekle" notu kondu.
- **Y6 – "Japan at Night 🏯" oynatma listesi (kanal yöneticisi).** Kanal sahibi 19 Kasım'da onayladı. Liste metni `kanal/japon_listesi.md` dosyasında. 5 Aralık'ta (Japon bahçesi) açılacak; 22, 26 ve 28'in yayın günlerine "listeye ekle" notu kondu.

- **P2 – 8 saatlik Noel videosu (yapımcı).** Kanal sahibi 22 Kasım'da onayladı (rakip kanalın 8 saatlik videosu 6 günde 262 bin izlendi). Var olan görüntü kullanılmayacak; tamamen yeni bir sahne (Norveç fiyordu kulübesi) yeni karanlık ışık tarzıyla yapılacak. İstem: `kanal/noel_8saat_istemi.md`.
- **Yeni görsel tarzı ve yazısız küçük resim (D).** Kanal sahibi 22 Kasım'da "bundan sonraki videoları böyle yapalım" dedi. Kurallar SKILL.md > Görsel tarzı bölümünde.

- **10 Aralık – dört deneme (kanal sahibi: "Hepsi evet"):**
  - **Kısa Shorts (12–15 sn):** `shorts.py` artık `"sure": 12` kabul ediyor; video bu sürede kusursuz döner. İlk örnek: `15-rainy-bookshop/shorts3.mp4` (12 sn, yağmurlu pencere ilk karede, tekrar testi TAMAM). Kanal sahibi 10 Aralık akşamı 1 Ocak 19:30'u onayladı (takvimde). İzlenme ve "izlemeye devam" oranı 48 sn'lik Shorts'larla karşılaştırılacak.
  - **8 saat mı 1 saat mi:** Kanal sahibi 10 Aralık akşamı karar verdi: aynı sahnenin 1 saatlik sürümü YAPILMAZ (kural 5), yalnızca var olan videolar karşılaştırılır. 2 hafta beklenir; 23 Aralık'ta Windsor'dan (hesap 124320) izlenme süresi karşılaştırılır.
  - **Piyano testi:** 35 karlı gece yatak odası kanalın tek yumuşak piyanolu videosu olur (Pixabay, kanal sahibi indirir). O videoda "No Music" yazılmaz.
  - **Sevgililer Günü sahnesi:** `fikirler.json` > 36-valentines-candlelit-window (puan 9), yayın 7 Şubat civarı.

## Reddedilen

- **P3 – Aynı görüntüden farklı ses varyantlarıyla ayrı videolar (yapımcı).** Ofis eledi, kanal sahibi de 18 Kasım'da eledi.
  - Neden: YouTube'un yeniden kullanılmış / tekrarlayan içerik kuralı ve İş Ortağı incelemesi için çok yüksek risk. Kazancı küçük, kayıp bütün hedef olabilir.
- **Y1 – Shorts açıklamasına ve yorumuna bağlantı (metin yazarı).** Ofis eledi, kanal sahibi de 18 Kasım'da eledi.
  - Neden: Shorts'taki bağlantılar tıklanamıyor. Tek köprü "İlgili video", o da zaten kullanılıyor. Yararlı kısmı Y3'e katıldı.

- 3 Aralık 2026 (aylık rapor önerisi, kanal sahibi 'yapılması gereken her şeyi yap' dedi): Kanal ana sayfası düzenlendi: abone olmayanlara fragman (Noel kulübesi 1 sa), abonelere öne çıkan (Noel arifesi 4K), bölümler Christmas Sleep Windows / Popüler / Shorts / Japan at Night. Etkisi 1 Ocak aylık raporunda 'kanal sayfası → abone' ile ölçülecek. 8 saatlik videolar yayınlanınca '8 Hour Sleep' oynatma listesi kurulacak.

## Onaylanan – rakip analizi önerileri (7 Aralık 2026, kanal sahibi: "kanal kurallarına kaydet ve hepsini yapmaya başla")
Kurallar SKILL.md > "Kanal kuralları – rakip analizi" bölümünde. Yapılanlar: küçük resimlere sabit marka logosu (yayınlanmamış 14–28 yenilendi; 09, 11, 13, 29 zaten YouTube'a yüklendi, dokunulmadı), 4K etiketi logonun soluna taşındı, fikirler.json'a yeni yağmurlu gece kafesi (8 saat) ve iki sonbahar sahnesi eklendi. "No Ads" şimdilik yok (gerekçe kuralda).

### Bekleyen (7 Aralık, sahne yapımcısı – sahne 30)
- **Taslakta POV Shorts'u otomatik farklılaştır:** `yeni_sahne.py taslak` shorts2 için farklı `yakin`/yol üretsin, POV başlığının ilk harfini büyük yazsın (25 ve 30'da elle düzeltildi). Maliyet: küçük kod işi.
- **Tramvay geçişi (30):** Pencerede tramvayı çok yavaş kaydıran bir ek klip + uzaktan tramvay çanı sesi. Sahnenin imza öğesi; ama gerçekçi yapılamazsa yapılmamalı, öyküde de ancak uygulanırsa yazılır. Maliyet: orta (maske + hareket denemesi).

## Onaylanan – rakip videoları izlendi (15 Aralık 2026, kanal sahibi: "hepsini uygula ve görüntü tarzlarını da uygulasak")
1. Müzik: yeni sahnelerin yarısı hafif piyano/ninni (33'ten başlayarak dönüşümlü). Pixabay'dan en az 4 yeni parça gerekli.
2. Başlıkta dürüst duygu kancası ("Put This On Tonight" vb.); süre/yüzde vaadi yasak.
3. "Cozy Winter Cabin" serisi: kulübe + karlı köy + şömine kalıbında yeni görseller (33, 34, 36), tek oynatma listesi.
4. Süre: 3 ve 8 saat dönüşümlü (33: 3 sa, 34: 8 sa, 36: 3 sa); ~15 Ocak'ta gözden geçir.
5. Görüntü tarzı: geniş sabit alçak kamera, ortada büyük pencere, yoğun kar, beyaz battaniye, mum ve içecek; `kar_yogunluk`/`kar_ruzgar` ayarları uret.py'ye eklendi.
İstemler: `kanal/chatgpt_komutlari_2026-12-15.txt`. Kurallar: SKILL.md > Kanal kuralları 11 ve "Rakip hitlerinin görüntü tarzı".
