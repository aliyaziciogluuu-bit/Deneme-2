# Evdeki Makine (@evdekimakine)

Türkçe, yüzsüz YouTube kanalı (eski Tezgâh TV kanalı, 6 Ara 2026'da yeniden kuruldu). Söz: **"Evindeki aletin içini gör."**
Her video üç soruya cevap verir: **nasıl çalışır · neden bozulur · nasıl tasarruf edilir / ne zaman servis.** Shorts + uzun video (gelir uzun videodan).
Avludaki Komşular ve Zaman Kapsülü'nden **tamamen ayrı**: aynı video iki kanala gitmez, kanallar birbirine bağlantı vermez, açıklamada başka kanalın imzası olmaz.

## Klasörler
- `DEVAM.md` — devir notu ve bekleyen kararlar (her oturum önce bunu okur)
- `kanal_plani.md` — konumlandırma, ilk 20 konu, video kalıbı, marka
- `kanal_kurulumu.md` — YouTube'da yapılan kurulum (bitti, 6 Ara)
- `butce.md` — harcama kaydı
- `marka/` — profil resmi ve banner (yüklendi)
- `videolar/` — her video bir klasör: `emN-konu` (Shorts), `emUN-konu` (uzun)
- `kanal/dersler.md` — dersler defteri (diğer kanallardan aktarılanlar + kendi derslerimiz)
- `kanal/onaylar/` — video başına onay kaydı · `kanal/veri/` — yayın sonrası veri okumaları
- `araclar/` — kanala özel betikler (Beluga temposu, ZK'dan kopya)
- Üretim adımları: `.claude/skills/evdeki-makine-yeni-video/SKILL.md`

## Kimlik
- **Görünüm:** temiz 3D ürün görselleştirmesi. Cihazın kabuğu yarı saydam ya da kesik, iç parçalar renk kodlu: sıcak = turuncu, soğuk = mavi, su = açık mavi, hava/gaz = beyaz duman. Ortam: cihaz evde nerede kullanılıyorsa orası (kanal sahibi kararı, 7 Ara) — mutfak aletleri mutfak tezgâhında, çamaşır makinesi banyoda, kombi ve petek salonda ya da balkonda, çift cam pencerede. Ortam koyu, lacivert tonlu ve sade; cihaz her zaman öne çıkar. İnsan karakter yok; gerekirse yalnız el ("hand only, nothing above the wrist").
- **Renkler:** lacivert + turuncu (logo, banner, kapak yazısı vurgusu).
- **Ses:** Puck; meraklı, sakin-heyecanlı "bilen komşu". Shorts ×1,08–1,12 hızlandırma denenir (ZK ×1,12).
- **Süre:** Shorts 22–30 sn (6–7 cümle) · uzun 7–10 dk.
- **Kapanış imzası:** son sahnede cihazın kabuğu kapanır (kesit → bütün cihaz), 1 sn. Her videoda aynı poz değil: cihaz değiştiği için kare zaten farklı.

## Kırmızı çizgiler
- Gaz, elektrik, su tesisatında **"kendin sök / tamir et" tarifi yok**; seviye "nasıl çalışır + belirti + yetkili servis/elektrikçi". Kullanıcının yapabildiği işlerde bile "cihazının kılavuzuna bak".
- Kilit: mekanizma anlatılır, açma/aşma yöntemi yok. Güvenlik düzeneğini (supap, termostat, sigorta) devre dışı bırakmayı ima eden hiçbir şey yok.
- **Marka, logo, model adı, üretici görseli, kılavuz sayfası yok**; jenerik cihaz. Markaya kanıtsız olumsuz iddia yok ("X marka çabuk bozulur").
- Korku dili yok; "patlar/zehirler" yalnız kaynaklı ve ölçülü (ör. karbonmonoksit: "yetkili servis + dedektör").
- Fiyat/fatura TL hesabı yok (enflasyon = siyaset riski); tasarruf yüzde ya da "daha az" diye, kaynaklı.
- Telefon numarası, kurum adı yazılmaz (gerekirse "yetkili servis", "elektrikçi", "gaz dağıtım şirketinin acil hattı").
- AI beyanı: gerçekçi görüntüde "Değiştirilmiş/sentetik içerik: Evet". Kitle: çocuklar için değil.

## Disiplin (diğer kanallardan aktarılan KESİN kurallar)
1. **Denetçiye göstermeden hiçbir şey teslim edilmez** (ZK 5 Ara): yeni video, onaylı videoya yapılan her düzeltme, kapak ve kanal görselleri dahil. Görsel/kurgu → kalite kontrol (gerekirse görsel denetçi); metin → metin editörü; bilgi → bilgi kontrol. "Kendim baktım" yetmez.
2. **Bilgi ONAY'ı gelmeden görsele para yok.** Bilgi kontrolcüsünün önerisi de doğrulanır (Avlu "Alo 174" dersi).
3. **İlk kare kapısı:** ilk kare videonun en çarpıcı sonucu/anı olur (kesitte kaynayan su, donan buzdolabı borusu…), hazırlık sahnesi değil. Yazısız ilk kare görsel denetçiye "0,5 sn'de ne görüyorsun?" diye gösterilir; cevap konuyu söylemiyorsa RET, klip parası harcanmaz.
4. **Harcama (8 Ara kanal sahibi kararı):** onay beklemeden yapılır; sınır Shorts ≈5 $, uzun video ≈15 $ (aşarsa önce sorulur). Her harcama `butce.md`ye yazılır ve sonradan bildirilir. Replicate hesabı üç kanalla ortak.
5. **Politika:** her video özce farklı mekanizma; iskelet türü döner; onay dosyasına "Önceki iki videodan farkı:" satırı (yoksa metin editörü RET).
6. **Veri disiplini:** ilk 5 saat yanıltıcı, hüküm 24 ve 72 saatte. 4 video + 72 saat verisi olmadan yön değişmez. Her videoda tek yeni değişken test edilir.
7. Planlı videoda "Şimdi yayınla" yok; yayınlanmış/planlı video silinmez, yeniden yüklenmez.
8. Her değişiklikten sonra commit + push (dal `evdeki-makine`); commit'te model adı yok.

## Strateji ve üretim kuralları (kanal sahibi kararı, 7 Ara 2026)
Kaynak: büyük kanal analizi (Animagraffs, Engineering Mindset, Branch Education, Jared Owen) + strateji oturumu raporu (https://claude.ai/artifact/Rmf3pjLMoJ2gFneWqEWoMS). Kanal sahibi: "önerilerin hepsini kanal kurallarına kaydet".
1. **Kısayol yok, kaliteden ödün yok.** Büyük kanallar nasıl yapıyorsa öyle: her sahne tam Blender animasyonu; "az klip, düşük çözünürlük, fotoğrafla geçiştirme" önerilmez. Seyrek ama çok iyi video (bu türde video başına yüz binler–milyonlar izlenme).
2. **Bir model, çok çıktı.** Bir alet için tam animasyon bir kez kurulur → 1 uzun video + 3–5 Shorts (her Shorts tek alt konu: ör. kombide basınç, vana, ses). Modeller ve ortamlar (pencere, mutfak, banyo, salon) tekrar kullanılır.
3. **Başlık = Türkçe arama cümlesi.** "Kombi basıncı neden düşer?", "Buzdolabı nasıl soğutur?", "Çamaşır makinesi su almıyor". Ustaların telefonla aldığı aramalara animasyonla cevap.
4. **Sorun videosu kalıbı:** sorun → içini göster → neden olur → belirtisi → güvenli kontrol (yalnız kılavuz düzeyinde) → ne zaman yetkili servis. Gaz/elektrik/su tesisatında tamir tarifi YOK (Kırmızı çizgiler aynen).
5. **Kısa "X nedir? / X nasıl çalışır?" Shorts'ları denenir** (Engineering Mindset'in en çok izlenen videosu bir Shorts: 18 Mn).
6. **Yerel konular öncelikli:** duvar tipi kombi, petek, güneş enerjisi tankı, çay makinesi, kireç — İngilizce kanallardan ve otomatik dublajdan ayırır. Mevsime uy (kışın kombi/petek).
7. **Yapılmayacak türler:** "En iyi X 2026" ürün karşılaştırması (marka göstermeden olmaz, elde test yok, satıcı tonu). Markaya özgü hata kodu ("E15") yalnız markadan bağımsız anlatımla ve kaynakla; kod yalnız açıklamada.
8. **Gelir modeli erken planlanır:** TR reklam geliri düşük → kanal üyeliği, eğitim/sponsor seçenekleri ilk 1.000 abone civarında değerlendirilir (karar kanal sahibinin).
9. **Ses:** anahtar kelime ğ'li ve kısaysa (buğu) sesli cümlede eş anlamlı kullanılır (ses tanımada tutmuyor); kelime kapak/başlık/altyazı/sabit yorumda kalır.
10. **Hız:** asıl darboğaz bulutta GPU olmaması. Kanal sahibinin bilgisayarında RTX sınıfı kart olursa işleme orada yapılabilir (şimdilik "Bulutta devam"; GTX 1050 yetersiz). Unreal Engine şu an uygun değil (güçlü GPU şart).
11. **Sohbet:** her cevap 🕒 GG.AA.YYYY SS:DD (İstanbul) ile başlar.
12. **Okunurluk (kanal sahibi geri bildirimi, 8 Ara: "modeller çok düz, ne nedir anlaşılmıyor"):** her videoda (a) anlatılan parçanın Türkçe adı + ince işaret çizgisi (Blender'da, temiz yazı tipi), (b) anlatılan parça öne çıkar, diğerleri yarı saydam/soluk (x-ray), kamera ona gider, (c) parçalar gerçekçi biçimde modellenir (yuvarlatılmış kenar, vida/rakor, gerçek gövde biçimi, gerçekçi malzeme), (d) ince dış çizgi (kontur) ile parçalar ayrışır, (e) yakın planda bulanıklık az. Primitif kutu/silindirle "temsili" parça yok.
13. **Rakip yöntemleri kontrol listesi (kanal sahibi, 8 Ara: "rakiplerin en iyi videolarının yöntemlerini entegre edelim").** Her senaryo ve görsel denetimi bu listeden geçer. 1, 2, 3, 5 ve 6. kurallar zaten listenin parçasıdır. Ek maddeler:
   - (a) **İlk kare = aletin kendisi;** ilk saniyelerde kabuk açılır ve içi görünür.
   - (b) **Uzun anlatım sırası:** ne işe yarar → içinde ne var (kesit) → adım adım nasıl çalışır → neden bozulur, belirtisi ne → ne zaman yetkili servis. Sorun videosunda 4. kural geçerlidir.
   - (c) **Uzun video 4–8 dk** (rakipler 7–25 dk). Kalite hacimden önemlidir.
   - (d) **Her iddiaya birincil kaynak:** üretici kılavuzu, standart, kurum ya da akademik kaynak. Kaynak arşivine kaydedilir.
   - (e) **Ortam yerel olur:** alet Türkiye'de nerede kullanılıyorsa orada gösterilir (duvar tipi kombi, panel petek, çatıda güneş enerjisi tankı).
   - (f) **Açıklamada ileride üyelik veya sponsor satırı için yer düşünülür.** Şimdilik yalnız not; 8. kural geçerlidir.
14. **Araç ve model hattı (rakip araçları: Animagraffs Blender + kendi araç seti, 8 Ara).** Kısa "X nedir / nasıl çalışır" Shorts'u 5. kuralda zaten var. Yeni maddeler:
   - (a) **Ortak Blender kütüphanesi:** `araclar/blender/ortak.py`. Her yeni alette sıfırdan başlanmaz. Kombide kurulanlar (kombi_sahne.py) yeni aletten önce buraya taşınır:
     - parça kaydı (PARCA) ve etiket ile çağrı çizgisi düzeni (etiketleri_kur)
     - x-ray vurgu (vurgula)
     - kontur (Freestyle)
     - kesit (Boolean)
     - su, gaz ve ısı oku ile akış noktaları
     - ışık ve kamera şablonu
   - (b) **Ücretsiz varlık yalnız CC0 ya da lisansı açık olan:** Poly Haven (HDRI, doku). BlenderKit'te yalnız ücretsiz ve lisansı uygun olanlar alınır. Marka ya da logo içeren model alınmaz. Lisans, kaynak arşivine yazılır.
   - (c) **Önce araştırma, sonra model:** model kurulmadan önce şunlar toplanıp kaynak klasörüne konur:
     - üretici kullanım kılavuzu
     - kesit fotoğrafları ve patent çizimleri (parça biçimi ve yerleşimi için)
     Modeldeki her parça bu kaynaklara dayanır. Tamir tarifi yasağı aynen geçerlidir.
     - **Araştırma özeti dosyası:** `videolar/<klasör>/arastirma_ozeti.md`. İçeriği:
       - parçalar ve çalışma sırası
       - kaynaklar (patent numarası, kılavuz, bağlantı)
       - "ders kitabı şemalarındaki yaygın hatalar"
       Özet hazır olmadan modele başlanmaz.
     - **Teknisyen forumları:** yalnız çalışma ilkesini doğrulamak için kullanılır. Videoya iddia olarak birincil kaynak girer. Tamir tarifi alınmaz.
   - (d) **EEVEE denemesi:** GPU'suz bulutta EEVEE yazılımla çalışır, büyük olasılıkla yavaş ya da kalitesiz olur. Bir sahnede Cycles ile karşılaştırılır. Uygunsa ara sahnelerde EEVEE, kahraman karelerde Cycles kullanılır. Sonuç dersler.md dosyasına yazılır.

15. **Konu testi: "Herkes Merak Eder mi?" (kanal sahibi, 9 Ara: "konuyla ilgilenmeyen biri bile merak eder mi, en önemlisi bu").** Her soru 0–2 puan alır, toplam 10:
   1. Konu izleyicinin kendi evine ve gününe dokunuyor mu?
   2. Başlık tek cümle mi, teknik bilmeyen biri de anlar mı?
   3. Şaşırtma var mı? ("Sanıyordun ki X, aslında Y" ya da "Bunu yaparsan ne olur?")
   4. Sonuç ilk karede gösterilebiliyor mu?
   5. Biri bunu ailesine gönderir mi?
   Karar (kanal sahibi, 10 Ara: "puanlamada 9 altında kalanı yapmayalım"): yalnız 9–10 puan alan konu üretilir. 9 altında kalan konuda önce başlık ya da çerçeve yeniden yazılıp tekrar puanlanır. 9 olmuyorsa konu üretilmez; hazır videoda kanal sahibine sorulur. Shorts başlığı merak sorusu olur ("Su ısıtıcının dibindeki beyaz taş zararlı mı?"). Uzun videoda arama başlığı kalır. Puan, onay dosyasına yazılır. Güvenlik kuralları aynen geçerlidir.
16. **Rakip teknikleri (kanal sahibi, 10 Ara: "Hepsini yap").** Kaynak: kare kare analiz (3D kesitli Shorts, 1,4 Mn).
   - (a) **Hareketli kamera:** kliplerde yalnız yavaş zoom kullanılmaz. Orbital dönüş, parçaya yaklaşma ve "kapak açılır, kesit alınır" geçişi kullanılır; sahne 2–3 sn.
   - (b) **Korkulan sahneyle açılış (mit–gerçek Shorts'ları):** ilk ≈1,5 sn'de yaygın korku abartılı gösterilir, sonra kesitle gerçek anlatılır ve rahatlatan bir son cümle gelir. Korku yalnız efsaneyi göstermek içindir; tamir tarifi yoktur, gaz ve elektrikte güvenlik cümlesi kalır. İlk deneme kanal sahibine ayrıca gösterilir.
   - (c) **Anına oturan efekt sesi:** eylem karesinde çalar (vana "klik", alev "püf", su "damla").
   - (e) **Açılış (kanal sahibi, 10 Ara: "Bu hâliyle evet"):** her video şaşırtan bir sonuçla açılır, örneğin "peteğin üstü buz gibi, altı sıcak". Korku sahnesi yalnız gerçek ve yaygın bir efsane varsa kullanılır ve hemen kesitle çürütülür. Gaz, elektrik ve basınçta olmayan bir tehlike gösterilmez.
   - (f) **İlk cümle tezat kurar:** "Peteğin üstü soğuksa, sorun kombide değil, peteğin içinde."
   - (g) **Shorts'ta döngü:** son kare ilk kareye bağlanır. Kapanış sorusu seslendirilmez; ekranda yazı olarak ve sabit yorumda verilir. **Uzun videoda** döngü yoktur, sesli kapanış sorusu kalır.
   - (d) **Renkli vurgu:** zack altyazı stilinde söylenen kelime zaten sarı yanıyor (video.py, (250,204,72)); bu yeterli, ortak betik değiştirilmez.

