# Zaman Kapsülü — dersler defteri
Avlu'nun ortak üretim dersleri (Kling, görsel, ses) için ayrıca bak: .claude/skills/avludaki-komsular-yeni-video/references/dersler.md (özellikle 4 Ara: duman/sigara, delil rengi).

## 5 Ara — Zaman Kapsülü ZK1
- Banknot, tabela, ambalaj gibi "yazı taşıyan nesneler": istemin sonundaki "no numbers, no text" yetmez; nesnenin kendi tarifine "blank pastel paper, empty margins, no digits, no serial numbers" yaz. 5 görselde kenar şeridine "1000/5000" basıldı. Çözüm: aynı görseli referans verip nano-pro ile "yalnız parayı boşalt" düzenlemesi; kompozisyon korunur.
- Satıcı/ikinci kişi "yalnız el" isteniyorsa "nothing above the wrist, no face, no head" yaz; yoksa kenarda yüz profili çıkar.
- Başlangıç+bitiş kareli klipte bitiş karesini başlangıç karesini referans vererek "aynı kare, yalnız şu değişsin" diye üret; ayrı üretilen kare tutarsız olur.
- Kling, karakteri "sevinçle dön" isteminde arkasını döndürür; dönüş istemeyin ya da kt ile ön yüzlü aralığı seçin.
- Yeni kanal videolarında senaryo.json "imza" alanı zorunlu; yoksa video.py Avlu imzasını açıklamaya ekler (iki kanal bağlanır). video.py artık "imza" varsa Avlu imzasını yazmaz.

## 5 Ara — ZK2–ZK4 kurgu
- Saat kadranında marka adı çıkabiliyor: istemde saate "blank dial, no brand, no text" yaz.
- Kapsül'ün gözü görselde yukarıdan yaklaşık %35'te olmalı. %20–25'te kalınca Shorts yazı bandına giriyor; sonradan `cekimler.json` içinde `kz` 1,2–1,45 + `ky 0` ile kurtarıldı (göz yüksekliği ≈ by × kz), ama kadraj daralıyor.
- "Haneli" yerine "basamaklı" de (ses tanıma "haneli"yi sürekli yanlış duyuyor).
- Ses tanıma farkı çıkan cümleyi `seslendir_bulut.py --cumle N` ile yeniden okut; 1–5 denemede fark 0 oluyor. Sonra `ses_orijinal/`e kopyala ve atempo=1.12 uygula.
- Ortam: venv'e `soundfile` da kurulmalı (son_kontrol.py ister).
- Beluga katmanı (5 Ara) ZK'ya başta aktarılmamıştı; kanal sahibi sordu. Artık SKILL.md adım 6b, araçlar `zaman-kapsulu/araclar/beluga_*.py`. Cümle içi kesmelere `efekt_ekle` ses koymaz (28 Kas kararı); Beluga sesi cümle `sfx`'iyle gelir.
- Beluga katmanı videoyu yeniden kurduktan sonra kare sayfasına bak: yakınlaştırma vuruşu (kz+0,3) üstten sabitlenince yüz yazının altında kalıyor.

## 5 Ara — Avlu tecrübelerinden aktarılanlar (yalnız ZK'ya uyanlar; kanal sahibi: "bize faydası olanları yapalım, o ortam farklı içerik yapıyor")
- **İlk kare kapısı (zorunlu):** ilk kare videonun EN ÇARPICI SONUCU olur ("ya olsaydı" sonucunun kendisi: para yağmuru, kaset kulesi), "eskiden" hazırlık sahnesi değil. Yazı ve ses kapalıyken 0,5 sn'de "ne oluyor" anlaşılmalı; aydınlık, güçlü duygulu yüz ya da şaşırtıcı nesne. Avlu verisi: olayı gösteren ilk kare %71 izlemeye devam, yalnız yüz + yazı %59.
  - 4 hazır video (5 Ara): ZK1 para yağmuru, ZK3 TV'ye şaplak, ZK4 kaset kulesi GEÇER; ZK2 kum saatiyle bekleyen Kapsül ZAYIF → ilk 1,3 sn'ye s8'deki "çubuk dolarken çığlık" anı kondu (ücretsiz).
- **Veri okuma:** ilk 5 saatin oranı yanıltıcı; hüküm 24 sa ve 72 sa okumasıyla. İzlemeye devam hedefi %60+.
- **Senaryo:** kancadan hemen sonra (2–4. sn) ikinci çarpıcı bilgi ya da bekleme sözü. "Neden" açıklamasını kısa tut (öneri; nostalji videolarında açıklama işin özü olabilir, zorunlu değil).
- **Efekt:** ilk cümlede en çok 3 efekt; vurgu kelimesinin ±0,3 sn'sine efekt konmaz.
- **Kapak satırı** ~10 harften uzunsa 3 satıra kırılır → kısa tut (ZK4'te yaşandı).
- **Paketleme:** 2. videodan itibaren açıklamanın 2. satırında önceki ZK videosuna yönlendirme; sabit yorumda nostalji etiketleme çağrısı ("Kasetçalarlı arkadaşını etiketle 👇" gibi).
- **Süreç:** iki oturum aynı dala yazıyor: push'tan önce `git fetch origin ccr-b8fd9d62-d6a9mx && git merge --no-edit FETCH_HEAD`.
- Alınmayanlar: döngü (son kare = ilk kare, Avlu'da da tutmadı), "sakın yapma" başlık kalıbı, ayna/cam uyarısı (sahnemiz yok), Avlu'ya özel disk/kaynak notları.
- **Kanal sahibi (5 Ara): "Denetçilere göstermeden bir şey yapmayalım."** Teslim edilmiş/onaylı bir videoda yapılan HER değişiklik (kurgu, kapak, açılış, renk) kanal sahibine gönderilmeden önce kalite kontrole (metin değiştiyse metin editörüne de) gösterilir; "kendim baktım" yetmez.

## 5 Ara — YouTube para kazanma politikası (Avlu oturumundan, kanal sahibinin isteğiyle; Yardım 1311392)
Yaptırım "all of your existing channels"a uzanabilir → Avlu ve ZK birlikte etkilenebilir. Riskli: aynı hikâye şablonu ve aynı sonuç, seri üretim izlenimi veren genel AI şablonu, alakasız AI kliplerini şok için birleştirmek, gerçek sanılacak sahte felaket/ölüm, AI karakterin uzman gibi sağlık/hukuk/finans/siyaset tavsiyesi. Kabul: her videonun özü belirgin farklı ve öğretici; aynı giriş/çıkış olabilir; kendi uydurduğun karakter ve anlatım.
ZK için alınan önlemler:
1. **Kalıp dönüşümü:** iskelet türleri — (a) "Ya … olsaydı" hesap, (b) nostalji "neden/nasıl", (c) "bunu bilmiyordun" tek gerçek, (d) eski–yeni karşılaştırma (fiyatsız), (e) Kapsül'ün mini hikâyesi, (f) nasıl çalışırdı (7 Ara'dan itibaren öncelikli). Art arda iki videoda aynı tür yayınlanmaz. Açılış cümlesi "X olsaydı, … olurdu" kalıbı art arda kullanılmaz (ZK1, ZK2, ZK4 aynı kalıp → yayın sırasında araya ZK3 girer, sonraki üretimler b–e'den).
2. **Kapsül her videoda aynı tepkiyi vermez** (hep şaşkın/çığlık değil; gurur, hüzün, espri, merak).
3. **Uzman tavsiyesi yok:** Kapsül para/yatırım, sağlık, hukuk, siyaset tavsiyesi vermez; ZK1 gibi para konuları yalnız tarih + aritmetik.
4. **"Ya olsaydı" kurgu olduğu açık:** başlık ve cümle "olsaydı" ile, açıklamada "yaklaşık hesap"; gerçek sanılacak haber/felaket görüntüsü yok.
5. **Onay dosyasına "Önceki iki videodan farkı:" satırı** (konu, iskelet türü, Kapsül'ün tepkisi). Metin editörü bu satır yoksa RET verir.
6. **Hakkında metni** kanalın gerçek temasını ve AI kullanımını söyler.
YPP: 1 Şub 2027 sonrası yeni başvurular 1.000 abone + 8.000 saat/365 gün ya da 20 M Shorts/90 gün; hayran desteği 500 abone + 3.000 saat ya da 3 M Shorts.
- (6 Ara, ZK5) Puck bazen cümle başında kısa bir "he he"/nefes artığı üretiyor; son_kontrol large-v3 ikinci dinlemeyle geçirebiliyor. İlk dinlemede cümle başında fazladan kelime duyulursa `ses_orijinal/NNN.wav`'ın ilk 1,2 sn enerjisine bak, kelime öncesi patlamayı kes (afade 30 ms), sonra atempo. Kesim yerini ölçmeden tahminle kesme.
- (6 Ara, ZK5) Senaryoya temaya uygun cümle efektlerini (sfx) yazmayı unutma; Beluga sesleri tek başına ilk 10 sn'de 8 olaya yetmiyor.
- (6 Ara, ZK5) Kapak/ilk karedeki "kahraman nesneyi" nano-pro düzenlemeyle büyütmek/küçültmek tutmuyor (ışık topu → tava kapağı). İki denemede olmazsa nesneyi sil ya da sıfırdan üret.

## 6 Ara — Blender (gerektiğinde kullanılacak araç; Evdeki Makine oturumundan, kanal sahibi: "notlara ekle, gerektiğinde kullanalım")
- Ücretsiz 3D program, bu bulut ortamında çalışıyor (0 $). download.blender.org kapalı; PyPI `bpy` (Blender 5.3.0) çalışıyor: `python3 -m venv <scratchpad>/bpyenv && <scratchpad>/bpyenv/bin/pip install bpy` (~1 GB, birkaç dk), ekransız render.
- Hız: 720×1280, Cycles 48 örnek, 4 çekirdek ≈ 41 sn/kare → hareketli çekim yavaş; durağan kare + video.py yakınlaşması (kz/a-b) pratik.
- Ne zaman: nesne sayısı/şekli birebir doğru ve yazısız olmalıysa (kaset kulesi, para yığını, disket, jeton, tüplü TV yakın planı; "ya olsaydı" sayı sahneleri). Karakter (Kapsül) yine AI ile.
- Örnek betik ve ayrıntı: `evdeki-makine` dalında `evdeki-makine/araclar/blender/BLENDER.md`, `termos_deneme.py` (`git fetch origin evdeki-makine && git show origin/evdeki-makine:evdeki-makine/araclar/blender/BLENDER.md`).
- Blender çıktısı da görsel denetçiden geçer (kesin kural).
- (7 Ara) Kapak kadrajını kapak yazısı BÜYÜK hâliyle sığacak şekilde baştan seç (göz ≥ %35, saç tepesi ≥ y 350/1920); sonradan yazıyı küçültmek vuruculuğu düşürüyor. Yeni görsellerde istem: 'top 25% plain background/ceiling for the title'.

## 7 Ara — ElevenLabs denemesi
- Anahtar ortamda kayıtlı (api.elevenlabs.io, başlık xi-api-key; proxy ekliyor, kodda anahtar yok). Hesap: ücretsiz paket, 10.000 karakter/ay.
- Ücretsiz pakette **kütüphanedeki Türkçe sesler API'de kullanılamıyor** (402 paid_plan_required). Kullanılabilen: ElevenLabs'in hazır sesleri (İngilizce kökenli) + `eleven_multilingual_v2`, `language_code: tr`.
- Aday anadili Türkçe ücretsiz-izinli kütüphane sesleri (ücretli pakette): Yunus Q5n6GDIjpN0pLOlycRFT (genç, karizmatik), Fatih Yıldırım 7VqWGAWwo2HMrylfKrcm (enerjik), Arman Yılmazkurt qUGjOGoUuQBTUqwY8n0e (genç, rahat).
- Kör test (7 Ara): kanal/ses_testi/ses_A/B/C.mp3 — ZK5 ilk iki cümlesi; cevap anahtarı kanal sahibi seçtikten sonra açıklanır. Üçü de ses tanımada birebir.
- **Sonuç (7 Ara): kanal sahibi kör testte B'yi seçti = Puck (mevcut ses).** A = ElevenLabs Chris, C = ElevenLabs Liam (hazır sesler, Türkçe okutuldu). Karar: Puck ile devam; ElevenLabs aboneliği yok. Anadili Türkçe kütüphane sesleri (ücretli) test edilmedi; istenirse kanal sahibi sitede ücretsiz dinleyebilir.
- (7 Ara, ZK6) video.py kanca yazısını genişliğe göre kırar (170 px, 930 px sınır): kapak satırını ≤8–9 harf tut ki videodaki kırılım kapakla aynı olsun; kapağı yazmadan önce videonun ilk karesine bak. Disk/saat gibi rakamlı nesnelerde 'no numbers' yetmez; olumlu tarif ('plain blank white circles').
- (08.12.2026 17:06, ZK4 72 sa) Elde tutmada en sert düşüş 3–8 sn, kancadan hemen sonraki hesap cümlesinde (%115 → %68). 'Ya olsaydı' videolarında 2. cümle hesap değil çarpıcı görüntü/olay olsun; sayı tek ve kısa.
- (08.12.2026 17:08) ZK3 (ilk kare olay + merak kapağı, tür b) 22 sa'te izlemeye devam %58,9; ZK4 (durum karesi, bağlamsız kapak, tür a) %29,6. İlk kare kapısı ve 'neden/nasıl' türü işe yarıyor (2 video, güçlü işaret).

## ZK7 klip dersleri (08.12.2026 18:20)
- Kling'de serbest sallanan film şeridi / kurdele + parlak ışık → şerit ışık kurdelesine dönüşüp ele dolanıyor. İstem: "hangs straight, never touching his hands or wrist; the light stays inside the camera"; "pulls the camera back" gibi el hareketi verme.
- Elinde baskı tutan yüz + "shake head / lower prints" → ağız kayboluyor, çene gri lekeye dönüyor; baskılardaki kapalı gözler açılıyor. Yüz sabit, yalnız baskı eğilsin; olumsuza "open eyes on the prints, missing mouth".
- Elden ele nesne geçen klipte 2,5 sn sonrası parmak karışması: kaynak klibi temiz aralığa kırpıp beluga_bol'u öyle çalıştır.
- (08.12.2026 18:50) Kapağı kurgu bittikten sonra videonun gerçek kare 0'ından üret (altyazı 0,15 sn'de başlar, kare 0 temiz). Kancanın görünür olduğu 0–1,9 sn boyunca yazı-saç aralığını ölç: klipteki "push-in" ve Beluga yakın vuruşu kafayı yazıya taşır. Çözüm: ilk alt çekimde üstten kırpma (ky≈0, kz≈1,25), kanca süresince ikinci alt çekim yüzsüz olsun, yakın vuruşu kancadan sonra.
- (08.12.2026 18:50) video.py kanca bandı artık y=0'dan başlıyor (önceden 70 px'ten; açılış vuruşunda üstte açık şerit görünüyordu).
- (08.12.2026 20:21) Yorum cevabı: kanal sahibi ZK3 ilk yoruma cevap yazdı (yorumdaki "telefon" aslında "televizyon" — yazım hatası; cevap: şaplak geleneği + gevşek bağlantı + soru). Ders: yorumu cevaplamadan önce cümle cümle oku, yazım hatası olabilecek kelimeyi bağlama göre düşün.

## Seedance 2.0 A/B testi (08.12.2026 22:25, ZK7 s1a, aynı görsel + istem)
- Seedance KABUL: kamera 5 sn yaklaşıyor, ifade şaşkından çığlığa artıyor, yüz/el tutarlı, duvar saati boşaldı. Kling: sabit kamera, tek ifade, daha keskin (1080p).
- Eksi: 720p (1,5× büyütme, saçta hafif yumuşama), ≈0,90 $/klip (Kling 0,35 $); film şeridi "kameraya akan ışıklı bant"a dönüştü.
- Denetçi puanı 6/10. Öneri: yalnız kanca çekiminde Seedance, gerisi Kling (video başı +0,55 $). Tek klip testi; karar kanal sahibinin.
- (08.12.2026 22:30) Kanal sahibi kararı: yeni videolarda yalnız kanca klibi Seedance 2.0 (araclar/seedance_klip.py), gerisi Kling. ZK1–ZK7 olduğu gibi kalır.
- (09.12.2026 01:02) Kanca puntosu ile ilk çekim kırpmasını baştan birlikte seç: yüz yakın plansa senaryoya "kanca_punto" ≤125–150 ve ilk alt çekimde kz ≥1,25 ky≈0,03; kancanın görünür olduğu 0–1,9 sn'de yakın vuruş yok, yüzsüz ara plan. Kapak = video kare 0.
- (09.12.2026 01:50) Kapsül kameraya bakarken saat SOL bilekte = karenin izleyiciye göre SAĞ tarafı; model ters koyabiliyor (ZK8 s3a, s6a). İstemde "wristwatch on his left wrist, on the viewer's right side of the frame" yaz; yanlışsa görseli yatay çevir (içinde yazı yoksa).
- (09.12.2026 02:30, ZK8) Makro nesne klipleri (Kling) neredeyse durağan çıkıyor: 4 sn'lik çekimde 2 sn'den uzun düşük hareket kalıyor. Makro çekimi ≤3 sn tut ya da araya Kapsül alt çekimi koy; istemde "the camera slowly orbits" gibi kamera hareketi iste.
- (09.12.2026 14:25) hat.py yeniden kurunca yukleme.txt yeniden yazılıyor ve elle eklenen SABİT YORUM bölümü siliniyor (ZK1/2/5/6/7'de oldu, geri eklendi). Yeniden kurulumdan sonra yukleme.txt'yi kontrol et.
- (10.12.2026 09:40) Kanal sahibi (strateji oturumu üzerinden): "Soruyu seslendirmeye koyma." → sözlü çağrı yasağı aynen (README md. 7). Bekleyen kararlar: döngülü son kare, altyazıda sarı anahtar kelime, son saniyede ekran yazısı soru (md. 7 ekranda çağrıyı da yasaklıyor → kanal sahibi onayı gerekir).
- (10.12.2026 11:10, ZK9) Yazılı son soru en az 1,5–1,8 sn ekranda kalmalı (son_soru_sn). Döngü için son klibin bittiği kadraj kare 0 ile aynı kamera açısında olmalı; s6a görselini s1a'dan düzenlemek pozu tutturuyor ama Seedance ilk klibi yaklaştığı için kare 0 ile son kare farklı kalıyor → son klipte de yavaş yaklaşma iste.
- (10.12.2026 21:45, ZK3 72 sa kopma haritası) En güçlü vuruş/komik son 20. sn'den önce; son 6–8 sn'ye açıklama ya da uyarı koyma; güvenlik uyarısı tek kısa cümle. 2. cümlede yeni bilgi kuralı ZK3'te de doğrulandı (%115→%95).
- (14.12.2026 12:44, ZK10) Yazılı son sorunun saça uzaklığını kanca gibi ölç; ama tek karede değil, sorunun bütün süresinde. Son alt-çekimde Beluga yakınlaşması varsa saç yukarı çıkıp yazıya değiyor → son soru sırasında yakınlaşma koyma (son_soru_y ile yazıyı yukarı almak yetmedi).
- (14.12.2026 11:40, ZK10) nano-banana-pro istemindeki "TOP 25% plain background reserved for a title" cümlesi yüzsüz ve geniş sahnelerde sahte düz bant üretiyor. Yüzsüz sahnede bu cümleyi çıkar; insanlı sahnede "upper part naturally shows the room's wall and ceiling, no bands, no seams" yaz. Duvar saati istense bile rakam çıkabiliyor; görsel denetçi her saate yakın kesitle bakmalı.
- (17.12.2026 09:51, strateji oturumu rakip taraması — veri, kural değil) Yılbaşı haftasında mevsimsel nostalji çekiyor (ZK10 28.12 denk). "Sandığın gibi değildi" karşıt kalıbı rakiplerde iki taramadır işe yarıyor. Dolmuş (2.334, %76) "nasıl ulaşırdı/gönderirdi" kalıbını destekliyor → seri adayı. Kural değişikliği için kanal sahibi onayı gerekir.
- (21.12.2026 09:51, strateji oturumu rakip taraması — veri, kural değil) Zack D. Films'te dönüşüm/köken kalıbı ("How X Became Y", +7,5 Mn) en büyük patlama; ZK adayı: "Jeton nasıl kartlı telefona dönüştü?", "Kaset nasıl telefona sığdı?". ZK1 "6 sıfır" %83,5 izlenme oranı ama fiyat/enflasyon kırmızı çizgisine yakın → seri yapılmaması önerildi (karar kanal sahibinde).
- (24.12.2026 09:51, strateji oturumu rakip taraması — veri, kural değil) Kış + tarih birleşimi çalışıyor (Zack "White Death" +4,7 Mn). Aday: "Eskiden kar tatili nasıl duyulurdu?" — radyo anonsu olarak; kurum adı (TRT) kırmızı çizgi, kullanılmaz. "Sandığın gibi değildi" Chloe'da 3 taramadır büyüyor.
- (26.12.2026 00:08, strateji oturumu vidIQ rakip izleme 25.12 — veri, kural değil) Uygulanabilir: (1) modern karşılıkla kanca ("Navigasyon yoktu, yolu böyle bulurduk") — marka adı (WhatsApp vb.) kırmızı çizgi, genel ad kullanılır; (2) video boyunca üstte sabit kanca kutusu (ses kapalı izleyen için) — bizde kanca 1,9 sn'de sönüyor, denenebilir; (3) önce zararsız, sonra "ama asıl…" tırmanışı (Melo köprüsüyle aynı fikir); (4) dönem eşyalarında aşınma/leke (yapay zekâ hissini kırar) — istemlere eklenebilir, ücretsiz; (5) duyguya göre ışık/renk. Gerçek ünlü kullanımı uygulanmaz.
- (28.12.2026 09:51, strateji oturumu rakip takip 28.12 — veri, kural değil) Mevsimlik dönem ziyareti + "sandığın gibi değildi" ters köşesi devam ediyor (Chloe +100 B, What If 1,5 Mn). ZK karşılığı: "90'larda bayram/yılbaşı böyle geçerdi (sandığın gibi değil)"; marka ve ünlü yok.
- (31.12.2026 09:51, strateji oturumu rakip takip 31.12 — veri, kural değil) Yeni patlama yok. Uyarlanabilir kalıp: "bir dönemin son günü" (ör. "Jetonlu telefonun son günü nasıldı?"); kurum, marka, ünlü adı yok.
