# Avludaki Komşular – şirket el kitabı

Kanal sahibinin isteği (19 Kasım 2026): "Büyük bir şirket gibi yönetin, birlikte büyüyelim."

Bu belge şirketin anayasasıdır. Hedefler, göstergeler, organizasyon, çalışma ritmi, yetkiler, bütçe ve riskler burada yazılıdır. Patron (ana Claude oturumu) her ay başında günceller. Ajanlar strateji kararı verirken buna bakar.

---

## 1. Misyon ve vizyon

- **Misyon:** Evin, bahçenin ve köyün çevresinde yaşayan, yanlış tanınan hayvanları doğru, kaynaklı ve merak uyandırıcı biçimde anlatmak. İnsanlar korkudan öldürmek yerine tanıyıp korusun.
- **Vizyon:** Türkiye'nin "doğru bilinen doğa" kanalı olmak. İnsanlar bahçede bir hayvan görünce önce Avludaki Komşular'a baksın.
- **Değerler:**
  1. **Doğruluk izlenmeden önce gelir.** Yanlış bilgiyle büyümeyiz.
  2. **İzleyicinin vakti değerlidir.** Cevap ilk 30 saniyede verilir, dolgu olmaz.
  3. **Her hata bir kurala dönüşür.**

## 2. Hedefler ve göstergeler (OKR)

### Ana hedef: YouTube İş Ortağı Programı
1.000 abone ve son 365 günde 8.000 geçerli saat (1 Şubat 2027 sonrası yeni başvurular; YouTube Yardım 12843009). Erken aşama: 500 abone ve 3.000 saat (hayran desteği, Creator Partnerships, Shopping; şart değişmiyor). **Bütün saat hedefleri organiktir: reklam/tanıtım izlenmesi sayılmaz** (kanal sahibi onayı, 23 Kasım).

| Dönem | Hedef |
|---|---|
| **Aralık 2026 sonu** | 40–50 abone · 50 organik uzun video saati · ortalama izleme (organik) ≥ %25 · 15 uzun video yayında |
| **Mart 2027 sonu** | 500 abone · 3.000 organik saat (erken aşama) |
| **12–24 ay** | 1.000 abone · 8.000 organik saat (para kazanma) |

### Haftalık takip edilen göstergeler

| Gösterge | Şu an | Hedef | Sorumlu |
|---|---|---|---|
| Tıklama oranı (uzun video) | %2,7 (yılan) | %4 | paketleme uzmanı |
| İzleyici tutma, 0:30 | %59 (yılan) | %65 | senarist |
| İzleyici tutma, 1:20 | ~%25 (yılan) | %40 | senarist |
| Ortalama izleme yüzdesi | %20 (yılan) | %35 | senarist, yapımcı |
| Shorts izlemeye devam oranı | %50,5 | %60 | Shorts uzmanı |
| Ofis puanı (son tur) | 80–84 | 85+ | herkes |
| Ofis puanı (ilk tur) | 66–68 | 80+ | çalışanlar |
| İlk turda kapıdan geçme oranı | ölçülmeye başlandı | %80 | üretim müdürü |
| Video başına maliyet | ~5,5–7 $ | ≤ 6 $ | patron |
| Hazır video stoku | 1 (baykuş) | 4 | patron, kanal yöneticisi |

## 3. Organizasyon

```
                    KANAL SAHİBİ (yönetim kurulu)
           son söz · bütçe · takvim onayı · yayınlama · "insan kulağı"
                               │
                    PATRON (genel müdür: ana Claude oturumu)
        iş dağıtır · para harcayan işleri yapar · son onay · kanal sahibine rapor
                               │
        KANAL YÖNETİCİSİ (strateji)        ÜRETİM MÜDÜRÜ (hat, pano, stok)
                               │
   ÜRETİM HATTI          GİRİŞ KALİTE KAPILARI        SON DENETİM          BÜYÜME
   Senarist              Kaynak arşivcisi             Bilgi kontrolcüsü    Paketleme uzmanı
   Yapımcı               Görsel denetçi               Kalite kontrol       Shorts uzmanı
                         Seslendirme yönetmeni        Metin editörü        Veri analisti
                                                                           Topluluk sorumlusu
```

Ajan tanımları `.claude/agents/avlu-*.md`, iş akışı `.claude/skills/avludaki-komsular-yeni-video/SKILL.md`.


### Fabrika düzeni (19 Kasım 2026)

Kanal sahibinin isteği: "Fabrika gibi işlesin, işinde profesyonel çalışanlar al."

- **12 istasyonlu üretim hattı**, her istasyonda bir kalite kapısı (ayrıntı: SKILL.md → "Fabrika hattı"). Durum panosu: `python3 pano.py` → `kanal/uretim_panosu.md`.
- **Tek üretim hattı:** bütün video oluşturma ve testler `python3 hat.py` ile sırayla çalışır (disk ve işlemci çakışması olmaz).
- **Yeni çalışanlar (19 Kasım):**
  - Üretim müdürü: hattı akıtır, darboğaz ve stok.
  - Kaynak arşivcisi: her kaynak açılır, arşivlenir; künye sayfadan.
  - Görsel denetçi: ölçek, tür, anatomi ve klip bozulmaları hattın başında yakalanır.
  - Seslendirme yönetmeni: okunuşlar seslendirmeden önce, dinleme listesi seslendirmeden sonra.
  Neden: 19 Kasım'daki RET'lerin çoğu (dev karga ve kirpi ölçeği, kanat bozulması, çevrilmiş künye, yanlış okunuş alanı) en son denetimde yakalandı ve videoların yeniden oluşturulmasına yol açtı. Hatayı başta yakalamak hem zaman hem para kazandırır.
- **Fabrika göstergesi: ilk turda kapıdan geçme oranı.** Her istasyonda ilk denemede KABUL/ONAY alan iş oranı; hedef %80. Puan tablosundaki "ilk tur" puanı bunun özetidir.

## 4. Çalışma ritmi

| Ne zaman | Ne yapılır | Kim |
|---|---|---|
| **Her gün 09:43: otomatik bekçi turu** (zamanlanmış görev; kanal sahibi 19 Kasım'da istedi) | `otomatik.py kontrol --hepsi --kaynak`, güvenli düzeltmeler, eski video ve eksik seslerin yenilenmesi, pano ve üretim müdürü raporu; kanal sahibine yalnızca yapması gerekenler | patron, üretim müdürü |
| **Her video** | Üretim → otomatik metin denetimi → bilgi kontrolü → üretim → denetim ve puan → yönetici → teslim | bütün ofis |
| **Yayın günü** (20 Kasım'dan beri: uzun video salı, perşembe, cumartesi 18:00; Shorts her gün 12:00) | Sabit yorum, Shorts'lara "İlgili video" bağlantısı, ilk 2 saatte yorumlara cevap | kanal sahibi, topluluk sorumlusu hazırlar |
| **Yayından 3 gün sonra** | İzleyici tutma, tıklama oranı ve Shorts verisinin ekran görüntüleri → analist → ders ve puan kalibrasyonu | kanal sahibi gönderir, analist okur |
| **Her pazartesi 08:39: haftalık yönetim toplantısı** (zamanlanmış görev; kanal sahibi 19 Kasım'da istedi) | Göstergeler tablosu, geçen haftanın dersleri, bu haftanın üretim ve yayın planı, bütçe durumu, öneri kutusundan en fazla 3 fikir | patron hazırlar, kanal sahibi karar verir |
| **Her ay başı: aylık strateji** | Hedeflere göre neredeyiz, konu sırası, yeni içerik biçimi denemeleri, şirket el kitabının güncellenmesi | patron, kanal yöneticisi, analist |

## 5. Yetki kuralları (kim neye karar verir?)

| Karar | Kim karar verir |
|---|---|
| Para harcamak (görsel, klip, seslendirme) | Patron, **onaylı aylık bütçe içinde**. Bütçeyi aşacaksa kanal sahibine sorulur |
| Yayın takvimi, YouTube'a yükleme, silme | Kanal sahibi (patron önerir) |
| Bilgi doğruluğu | Bilgi kontrolcüsü RET verirse kimse aşamaz |
| Teslim | Bütün denetçilerin ONAY'ı ve en az 80 puan. Patron son kararı verir |
| Kural ve eşik değişikliği | Kanal sahibi (ör. 19 Kasım: teslim eşiği 85 → 80) |
| Ortam ve ağ izinleri | Kanal sahibi (onay ekranıyla) |
| Yeni çalışan ve araç | Patron önerir, kanal sahibi onaylar |

## 6. Bütçe

- Kasım'a kadar video başına maliyet: 2,8–4,9 $ görsel (23–25 görsel, 2–3 aday + yeniden üretimler), 2,1–2,5 $ klip (6–7 klip), 0,3–1 $ seslendirme. Toplam **≈ 5,5–7,5 $**.
- **Aralık'tan itibaren tasarruflu üretim (kanal sahibi, 20 Kasım: "haftada 3 video 60 $'a"): video başına tavan 5 $, hedef ≈ 4,5 $.**
  - Görsel: en çok 20 görsel. Hayvanın göründüğü sahnede 2 aday, hayvansız sahnede (insan, manzara, nesne) 1 aday (`"aday": 1`). ≈ 2 $.
  - Zor tür özelliği (yuva biçimi, renk deseni, halka gibi) olan görsel önce TEK aday denenir; tutmazsa istem düzeltilir. İki turda tutmayan görsel düşürülür, cümle mevcut görsellerle anlatılır (üçüncü tur yok).
  - Küçük hatalar yeniden üretim yerine düzenleme modeliyle düzeltilir (0,04 $).
  - Klip: 4 klip (açılış, iki Shorts açılışı, kapanış) ≈ 1,4 $.
  - Seslendirme ve düzeltme payı ≈ 0,6 $.
  - Bir videoda 5 $ aşılacaksa patron durur, yeniden üretim yerine mevcut görselle devam eder.
- Shorts: mevcut görsellerle yapıldığı için yalnızca seslendirme, birkaç kuruş.
- **Aylık bütçe: 60 $** (kanal sahibi 19 Kasım'da onayladı; 20 Kasım'da haftada 3 video da bu bütçeyle istendi). Aralık: 14 yayın günü, 2'si hazır (karga, kırlangıç), 12 yeni video × ≈ 4,5 $ ≈ 54 $ + 6 $ yedek.
- **Karar (20 Kasım, kanal sahibi kararı patrona bıraktı):** Aralık 60 $ tasarruflu düzenle başlar. Ölçüt izlenme: Aralık'ın ilk 4 videosu (kara kurbağası dahil) yayına girip 7 gün dolunca, ilk 30 sn tutma ve ortalama izleme süresi Kasım videolarının ortalamasıyla karşılaştırılır. Tutma 5 puandan fazla düşmüşse klipler 6'ya çıkar (≈ 70 $); kanal sahibine haber verilir. Düşmemişse 60 $ düzeni sürer.
- Ayın ortasında harcama planın önündeyse (15'inde 30 $'ı geçtiyse) patron kanal sahibine haber verir; gerekirse ayın kalanında haftada 2 videoya inilir.
- Harcamalar `kanal/butce.md` dosyasına video video yazılır.

## 7. İçerik stoku ve üretim planı

- **Hedef:** Her an en az **4 hazır video** (iki haftalık yayın) stokta olsun. Hastalık, kredi bitmesi, düzeltme turu gibi aksilikler yayın ritmini bozmasın.
- Yayın ritmi (kanal sahibi, 22 Kasım; 20 Kasım kararının yerine): **uzun video haftada 2 (salı ve cumartesi 18:00)**, Shorts her gün 12:00 (her uzun videodan 3 Shorts, uzun videonun en güçlü bölümlerinden). Gerekçe: büyük kanallar analizi (`reports/Büyük hayvan kanalları analizi.md`) — darboğaz tutma; boşalan zaman senaryo ve paketlemeye. İzleme oranı sürekli %25'i geçerse haftada 3'e dönüş önerilir. Kurallar: `.claude/skills/avludaki-komsular-yeni-video/references/buyume_kurallari.md`.
- Sıradaki üretim: karga → kırlangıç → kara kurbağası → yılan ve süt efsanesi (konu sırası her ay analistin önerisiyle gözden geçirilir; mevsim ve arama ilgisi dikkate alınır).

## 8. Risk listesi

| Risk | Olasılık | Etki | Önlem |
|---|---|---|---|
| Yanlış bilgi (kirpi Alo 174 olayı gibi) | Orta | Çok yüksek | Bağımsız bilgi kontrolü, kontrolcünün önerisi de doğrulanır, kaynak eşleme dosyası, kaynak sitelerine ağ izni |
| Düşük izleyici tutma, YouTube göstermeyi bırakır | Yüksek | Yüksek | Cevap ilk 30 sn'de, otomatik metin denetimi, analist |
| "Seri üretilmiş içerik" sayılıp para kazanmanın reddedilmesi | Orta | Çok yüksek | Her video özgün araştırma ve senaryo; yapay zekâ beyanı; aynı kalıbı tekrar etmeme kontrolü |
| Replicate kredisinin bitmesi, yayın aksar | Orta | Orta | Aylık bütçe, 4 videoluk stok |
| Yapay ses ya da görselin fark edilmesi | Düşük | Orta | Kanal sahibinin dinlemesi, anatomi kontrolü |
| Tek hesaba ve tek telefona bağımlılık | Düşük | Yüksek | İki adımlı doğrulama, kanal sahibinin hesabı güvende tutması |

## 9. Büyüme yol haritası

1. **0–100 abone (şimdi):** ritmi kur, girişi ve Shorts'u veriyle düzelt, her video bir öncekinden iyi olsun.
2. **100–500 abone:**
   - İlk seriler: "Köy efsaneleri" (yılan süt emer mi, kurbağa siğil yapar mı), "Kışın neredeler?".
   - Topluluk gönderileri (500 abonede açılır).
   - Küçük resim A/B testleri.
3. **500–1.000 abone:**
   - En çok izlenen konuların derin ikinci bölümleri.
   - İzleyicinin sorduğu hayvanlar (yorumlardan konu).
   - Uzun derleme videolar ("Evin çevresindeki 5 zararsız hayvan").
4. **1.000+ abone:** para kazanma, sonra bütçe artışıyla haftada üç video.

## Karar (22 Kasım): haftada 2 uzun video, bütçe kalitede
- Aralık: kara kurbağasından sonra 7 yeni uzun video (8, 12, 15, 19, 22, 26, 29 Aralık) × ≈ 5 $ ≈ 35 $. Aylık 60 $ bütçeden artan ≈ 20 $ kaliteye gider: video başı tavan 5 $ → 7 $ (daha çok görsel adayı, 4 → 6 klip, gerçek fotoğraf önceliği sürer), küçük resim için ayrı görsel turu.
- Para kazanma hedefi: 1.000 abone + 8.000 saat (1 Şubat 2027 sonrası yeni başvurular; YouTube Yardım sayfası 12843009 ile doğrulandı, 23 Kasım), takvim 12–24 ay. Ara hedef: 500 abone + 3.000 saat → hayran desteği, Creator Partnerships ve Shopping açılır (bu şart değişmiyor).
- Ücretli tanıtım: "Görüntüleme sayısı" hedefi yok (geko: ₺966 → 0 abone; izlenmeleri şarta sayılmıyor). **Tanıtımla gelen aboneler ve izlenme saatleri para kazanma şartına SAYILMAZ; yalnızca organik aboneler sayılır. İstisna: Kitle büyütme tanıtımının "follow-on" (reklamdan sonra kanalda yapılan organik) görüntülemeleri sayılır. Tanıtım organik erişimi etkilemez.** (YouTube Yardım 12199105 ve 72851, arama özetiyle doğrulandı 25 Kas; sayfa açılamadı.) "Kitle büyütme" hedefi test ediliyor (sağır yılan, 24–27 Kas): 25 Kas ara sonuç ₺51,62 → 13 abone, kanal toplamı 8 → 47. Abone başına < ₺20 sürerse Aralık'ta her yeni uzun videoya küçük bütçe (karar 27 Kas).

## Karar (24 Kasım, kanal sahibi: "hepsini yapalım")
1. **Mevsimlik Shorts:** kış sorularını (kışın kirpi, kışın yarasa vb.) mevcut doğrulanmış içerikten Shorts'a çevirmek.
2. **Öğretmen/veli kitlesi:** açıklamalara "Derste kullanabilirsiniz" notu; kanal sahibine öğretmen tanıdıkları için WhatsApp metni.
3. **Yoruma Shorts ile yanıt:** izleyici sorusu gelince "yoruma video ile yanıt" Shorts'u (bilgi kontrolünden geçmiş bilgiyle).
4. **Konu yelpazesi genişledi:** evde/bahçede görülüp "zehirli mi?" diye aranan böcek ve eklembacaklılar da kanala girer (ev örümceği, çıyan, kırkayak, akrep sanılanlar vb.; "Zehirli Sanılanlar" serisi). Güvenlik kritik konularda (akrep, karadul gibi gerçekten tehlikeli türler) resmi sağlık/kurum kaynağı şart.
5. **Kış derlemesi:** Aralık sonunda "Kışın bahçendeki komşular nerede?" (8–10 dk, mevcut görseller, tamamen yeni anlatım; tekrar eden içerik kuralına dikkat).

## Karar (26 Kasım, kanal sahibi: "ekle") – küçük kanal analizinden Aralık planı
Kaynak: kanal/kucuk_kanallar_2026-11-26.md (vidIQ).
1. **Shorts önce:** "… değildir!" serisi sürer (haftada en fazla 2, ters durum kontrolüyle). Aralık'ta en az 4 Shorts 25 sn altında denenir; izlemeye devam oranı 30–40 sn'lik Shorts'larla karşılaştırılır.
2. **Aylık uzun derleme:** ayda bir 20–40 dk derleme. İlki 26 Aralık: "Kışın Bahçendeki Komşular Nerede?" (mevcut videoların kış bölümleri + yeni bağlantı anlatımı; düşük maliyet). Amaç izlenme saati. → 28 Kas ekip kararıyla ilk derleme kısa (aşağıya bakın).
3. **Tanıtım yerine üretim:** Aralık'ta ücretli tanıtım bütçesi derleme ve Shorts'a gider (27 Kas test sonucu farklı bir şey göstermezse).
4. **Para kazanma için iki yol izlenir:** (a) 1.000 organik abone + 8.000 saat; (b) 1.000 organik abone + 90 günde 20 M geçerli Shorts izlenmesi (1 Şubat 2027 sonrası yeni başvuru; Yardım 12843009, 5 Ara'da okundu). Haftalık raporda ikisi de gösterilir.

## Karar (27 Kasım, kanal sahibi: "1") – ilk 3D uzun video: semender
- Semender (12 Ara) 3D belgesel animasyonu tarzında üretilir; tür tanıtımında 3–4 gerçek fotoğraf kalır. Tahmini maliyet 10–20 $.
- Ölçüt: ortalama izleme yüzdesi ve tıklama oranı önceki uzun videolarla karşılaştırılır (kirpi %25–33, TO %5,8; yarasa TO %6,7). İyiyse sonraki uzun videolar 3D; değilse eski tarza dönülür.
- Shorts tarafında 3D kararı 4 Ara verisine bağlı (ayrı deneme).

## Karar (27 Kasım, kanal sahibi: "Ben tamamen 3D istiyorum, karışık olsun uzun ve Shorts")
- Kanal tamamen 3D'ye geçiyor: uzun videolar ve Shorts 3D animasyon (semender ilk örnek). Gerçek fotoğraflar yalnızca tür tanıtımı/kanıt için kullanılabilir.
- Karışık yayın sürüyor: uzun videolar (izlenme saati, gelir) + Türler Alemi kısalığında 3D Shorts serisi (18–25 sn, "sen" hitabı, herkesin gördüğü bir şeyle açılış, tek benzetme, 2 bilgi, çağrısız döngü bitişi, 2 günde bir 19:00). Konu kimliği korunur: ev çevresindeki hayvanlar, kaynaklı bilgi, güvenlik çekinceleri.
- 4 Aralık 3D değerlendirmesi artık "3D'ye geçilsin mi" değil, "hangi 3D kalıp daha iyi" sorusunu ölçer.
- Bütçe etkisi (tahmin): 3D uzun ≈ 13–15 $/video, 3D Shorts ≈ 3–4 $/adet. Haftada 2 uzun + 2 günde bir Shorts ≈ ayda 150–180 $ (Aralık planı 60 $'ın üstünde; kanal sahibi "para sorun değil" demişti, Replicate bakiyesi izlenecek).
- Ders: semender/kurbağa gibi küt parmaklı hayvanlarda ayak kuralları (dersler.md 27 Kasım) her 3D işte geçerli.

## Karar (27 Kasım 17:20, kanal sahibi: "Günde bir Shorts yapalım")
- 3D Shorts serisi günde 1, her gün 19:00. Gerekçe: ilk 3D Shorts (geko) 76 dakikada 771 görüntüleme, eski tarz Shorts 5 saatte 5.
- Stok hedefi: en az 7 günlük hazır 3D Shorts. Haftada ~7 yeni metin (senarist) → bilgi kontrolü → üretim (Shorts başı ~2–2,5 $; ayda ~70 $).
- Yükleme toplu yapılır (ev bilgisayarı oturumunda bir haftalık paket).

## Karar (27 Kasım, tanıtım testi sonucu)
- Aralık'ta ücretli tanıtım yapılmıyor; büyüme günlük 3D Shorts (19:00) + haftada iki 3D uzun video ile organik.
- Para kazanma yolu: alt kademede 500 abone + 3 Mn geçerli Shorts görüntüleme (90 gün) izlenme saatinden (3.000) çok daha yakın; Shorts serisi önceliklidir.
- 28 Kasım kuralı: Yüklenmiş/planlanmış video asla silinip yeniden yüklenmez; tarih değişikliği Studio'da planlama ayarından yapılır (yarasa s2 yeniden yüklendikten sonra 1,5 saatte 0 görüntüleme).
- 28 Kasım kanal sahibi yönlendirmesi (anlatım tarzı): Shorts'ta "vurucu ama abartısız". Doğru bilginin en çarpıcı söyleyişi; "sen" diliyle mini hikâye (izleyiciyi olayın içine koy, kısa gerilim, sürpriz son); çekince kısa ve cümlenin sonunda; görselde oyuncu benzetme serbest (görsel abartı), sözlü iddiada abartı/şişirme yok (özellikle sağlık, ısırık, zehir). Enerjik ses ve tamamen animasyon test ediliyor.
- 28 Kasım kanal sahibi: 'ekipten büyüme önerisi gelmiyor'. Kural: her pazartesi haftalık raporda en az 3 yeni, veriye dayalı büyüme önerisi (analist + kanal yöneticisi), öneri kutusuna (oneriler.md) yazılır; ayda bir rakip/fırsat taraması (vidIQ).
- 28 Kasım kanal sahibi onayı: (1) 3D Shorts serisinin adı "İçinden Bak" — yeni üretilen 3D Shorts açıklamaları "İçinden Bak:" satırıyla başlar, ayrı "İçinden Bak" Shorts oynatma listesi, sabit vaat "Her akşam 19:00'da yeni bir komşunun içine bakıyoruz." (2) Yayın saati testi 19:00/12:00 (Studio planlamasıyla, silme yok). (3) Halk inancı açılı 3 deneme Shorts (dinî hüküm yok, inanç kökeniyle, bilim tarafı). (4) Çıyandan sonraki uzun video: karınca.

## Karar (28 Kasım, kanal sahibi kararı ekibe bıraktı) – kış derlemesi kısa
- 26 Ara Cmt 18:00 "Kışın Bahçendeki Komşular Nerede?" **≈9 dk** (8:30–9:30). 20–40 dk sürüm yapılmaz.
- Gerekçe: 11 uzun videoda kışla ilgili yalnızca ≈33 onaylı cümle var; uzun sürüm ya tekrar (kural 15 riski) ya çok yeni araştırma demek. Saat katkısı iki seçenekte de küçük (≈2–8 saat); uzun sürümde tutma riski yüksek.
- Omurga: Kasım'dan Mart'a kış takvimi. Bölümler: kanca → kirpi+yarasa → kırlangıç → semender+kara kurbağası → yılan/sağır yılan/geko → örümcek/çıyan/karınca → karga+baykuş → "kışın bir hayvan bulursan ne yapmalısın?" → kapanış "Mart'ta ilk kim uyanır?".
- Özgünlük: cümlelerin en az %60'ı yeni ve kaynaklı; eski cümle birebir kopyalanmaz; her bölümde en az bir yeni bilgi; bilgi kontrolü zorunlu. Mevcut 3D görseller + 6–8 yeni görsel. Maliyet ≈4 $.
- 3 Shorts: 27–28 Ara 12:00 ve 29 Ara. Ölçüt: ort. izleme ≥%35 ise Şubat'ta 20 dk sürüm.
- Takvim: senaryo 29 Kas–2 Ara, bilgi kontrolü 3–8 Ara, ses/video 9–13 Ara, denetim 14–17 Ara, teslim ≤20 Ara. Kanal sahibinden yalnızca başlık/kapak seçimi.

## Karar (28 Kasım, kanal sahibi: "Daha gerçekçi tarz olsun, en iyisi olsun, Zack gibi") – 3D Shorts görsel tarzı
- Tamamen animasyonlu Shorts'lar karikatür/sevimli tarz yerine **fotogerçekçi sinematik 3D render** ile yapılır: makro yakın plan, dramatik ama doğal ışık, Anadolu evi/avlusu mekânları, doğru anatomi; büyük sevimli göz ve insan yüz ifadesi yok.
- Zack D. Films örnek alınır ama kopyalanmaz (kendi mekânlarımız, kendi anlatımımız, kendi altyazı/müzik kalıbımız).
- İlk uygulama: t1–t3 deneme Shorts'ları aynı seslendirmeyle gerçekçi görsellerle yeniden yapılır (tahmini ≈5–7 $). Sonuç iyi olursa yeni Shorts ve 14-karinca gibi uzun videolar da bu tarzda.

## Karar (28 Kasım, kanal sahibi: "senin dediğin gibi olsun") – seslendirme sesi
- Uzun videolar: Charon (16 Kas kör karşılaştırma seçimi) kalır; sakin, uzun anlatıma uygun.
- Shorts: Puck (enerjik, "sen" anlatımı; 28 Kas "Ses 1" seçimi). Yeni 3D Shorts serisi ve bundan sonra üretilecek Shorts'lar Puck ile seslendirilir (senaryoda "ses_adi": "Puck" ve "uslup" alanı).
- Hazır olanlar değişmez: çıyan, karınca ve kış derlemesinin Shorts'ları Charon ile hazırlandı/teslim edildi; yeniden seslendirilmez (no re-upload kuralı ve maliyet).

## Karar (28 Kasım, kanal sahibi: "gerçekçi olsun", "izlenme ne iyiyse öyle yapalım")
- Bundan sonraki bütün Shorts'lar fotogerçekçi sinematik 3D tarzında ve Puck sesiyle üretilir.
- Ölçüm: gerçekçi deneme Shorts'ları t1 ev çıyanı (1 Ara Salı 12:00), t2 yarasa (11 Ara Cuma 12:00), t3 kirpi (19 Ara Cmt 12:00) takvimdeki boş öğle yerlerine; ölçüt "izlemeye devam etti / kaydırıp geçti" oranı, aynı haftalardaki eski 3D Shorts'larla karşılaştırma. Asıl kaldıraç ilk 1–2 saniye; tarz farkı tutmazsa ilk kareye bakılır.
- Yayın öncesi: bilgi kontrolü + yükleme paketi + Drive + bilgisayardaki Claude için planlama komutu.

## Karar (28 Kasım, kanal sahibi: "3 plana da evet, hatta günde 4-5 Shorts bile yapabiliriz") – büyüme planı v2 onaylandı
- Yeni uzun video üretimi 12 Ara'ya kadar durdu (hazırlar yayında kalır).
- Tekrar çekirdekli 4 Shorts silinmeden Studio'da ileri kaydırılır: 1 Ara 20:00 3D baykuş boynu → 26 Ara 19:00; 3 Ara 20:00 3D geko tavan → 27 Ara 19:00; seri-2 kertenkele-kuyruk 18 Ara 19:00 → 28 Ara 19:00; seri-2 kertenkele-düşme 21 Ara 19:00 → 29 Ara 19:00.
- Bütçe: Aralık 60 $ sınırı; ek yükleme bakiye 15 $ altına inerse.
- Sıklık: kanal sahibi günde 4–5 Shorts'a açık. Ekip önerisi: ilk hafta (29 Kas–5 Ara) günde en fazla 2; Shorts başına medyan görüntüleme düşmüyorsa 6 Ara'dan itibaren günde 3–4'e çıkılır. Kısıt: bütçe (gerçekçi Shorts ≈2 $/adet; günde 4 = ≈240 $/ay) ve "seri üretim" izlenimi.
- Yeni gerçekçi Shorts konu kuyruğu ve ölçüm eşikleri: kanal/buyume_plani_v2.md.
- 30 Kasım kanal sahibi kararı: '3. paketi üret, evet' — gerçekçi paket 3 (g9–g12, ≈3 $) kalan krediyle üretilecek; ek kredi yüklemesi yok. Aday konular: karga yüz tanıma, tavuk-dinozor, kedi zifiri karanlık, sıçan gıdıklanma.
- 30 Kasım kanal sahibi kararları: kendi çekim denemesi YOK ('kendi çekim denemesi olmaz'); otomatik kontrol kuruldu (kadraj_kontrol.py + sıkı ses kuralı + onar.py).

## 30 Kasım – Formül v3 (rakip içerik analizi: 13 kanal, 4.414 Shorts, 41 transkript; kanal/veri/rakip_icerik_analizi_2026-11-30.md)
- Konu karışımı: %50 kedi/köpek, %30 köy/çiftlik (tavuk, inek, keçi, eşek, gelincik, tilki), %20 avlu vahşi (kirpi, baykuş, yarasa, kertenkele, yılan). Göreli performans: çiftlik 2,23, kedi 1,17, köpek 1,15; yılan 0,92, böcek 0,91, kuş 0,78.
- Seriler: A "…Gerçekten Uğursuz mu?" (inanış; paket 5), B "…Size Söylemeyeceği Sırlar", C "Kümese Giren Hayvana Göre … Şansı?" (45–55 sn liste). 24 saatte kanal ortancasının 2 katını geçen kalıptan 1 hafta içinde 2 örnek daha; ortancanın yarısının altındaki kalıp 2 denemeden sonra bırakılır.
- Başlık 4–7 kelime, ≤45 karakter, sonda 1–2 emoji, sayı/büyük harf yok, hitap ("sen/kedin") ya da inanış sorusu; "X nasıl Y yapıyor?" yok.
- İlk cümle 0. sn, ≤12 kelime: inanış+hüküm, paradoks, "Diyelim ki…", "…sanıyorsun. Aslında…". "Bunu biliyor muydun?" yok.
- Ton samimi: en az 2 "sen", bir hafif espri. Son cümle yorum sorusu ya da başa dönüş; abone çağrısı yok. Seslendirmede bir güven cümlesi ("bir üniversite araştırması…").
- Görsel: ilk kare hayvan yüzü ekranın ≥%60'ı, 2–3 sn'de bir kesme, izleyicinin gözünden sahneler. Kanca kapağı sesle aynı anda (mevcut).
- Kanal kuralıyla çatışan öneriler uygulanmaz: kurum adı (ör. Sağlık Bakanlığı) yazılmaz; sağlık/güvenlik Shorts'ları (kene, üzüm, süt) yalnız genel "sağlık kuruluşu/hekim/veteriner" diliyle ve bilgi kontrolüyle.
- vidIQ kredisi 1 (yenileme 25 Ara); rakip verisi YouTube açık sayfalarından çekildi, bot engeli aşılmadı.
- 30 Kasım kanal sahibi kararı: 'Evet üret, kedi köpek serisini de yaz' — paket 5 (Halk İnanışı, ≈2,5 $) üretime; paket 6 (kedi-köpek, formül v3) metinleri yazılıyor.
- 30 Kasım kanal sahibi kararı: 'Kedi köpek serisini de üret' — paket 6 (≈2,5 $) üretime; kalan kredi tahminen ≈4,5 $ olacak.

## Karar (1 Aralık, kanal sahibi: "Aynı tarz istiyorum 3d birebir") – Zack tarzı deneme
- Tek deneme Shorts: k5-kedi-dili "Kedinin Dili Neden Zımpara Gibi? 😮" (3D CGI bilim animasyonu stili, her cümlede yeni görüntü, 5 sahnenin 4'ünde hareketli klip, makro/içeriden kamera). Zack'in görsel dili örnek alındı; konu, metin ve kaynak bizim (ADW). Bilgi kontrolü 2. tur ONAY, son kontrol GEÇTİ. ≈1,2 $.
- Yayın sonrası 'izlemeye devam' oranı mevcut gerçekçi Shorts'larla karşılaştırılacak; tutarsa sonraki Shorts'lar bu stile geçer.
- 1 Aralık (devam): kanal sahibi "tam bir Zack tarzı her şeyiyle" istedi ve Zack'in ekran görüntülerini gönderdi. k6-kedi-dili-zack: oyun ara sahnesi gibi gerçekçi CGI (Flux raw kipi + Unreal/Daz tarifi), düz gök mavisi fon, 3D insan karakteri (genç adam), aynı turuncu tekir kedi, her cümlede Kling klibi (akıcı hareket), Freesound CC0 olay sesleri, yalnız büyük beyaz altyazı (üst yazı ve kanca kapağı yok, köşe karartması yok), heyecanlı genç anlatıcı (Puck; kanal sahibi "biraz daha heyecanlı" dedi, onayladı). Müzik konu havasına göre (Zack de öyle yapıyor): merak. Ders: Flux Ultra "3D" kelimesiyle Pixar'a kayıyor; raw kipi + "video game cutscene, Unreal Engine 5, Daz 3D" tarifi Zack görünümünü veriyor. Kontext hareket değiştiremiyor, yalnız küçük düzeltme (saç rengi) yapıyor.
- 1 Aralık (karar): kanal sahibi "farklı olan şeyleri hallet, bütün sistemi böyle yapacağız". k6 ikinci sürüm: her cümlede 2 açı (tepki yakın planları), sert kesme, cümle geçişinde glitch + whoosh, kedi gerçekten tüyünü yalıyor, adam her sahnede aynı. Kesit/3D model sahnesi (dil kancası) 3 denemede olmadı → durma kuralı, makro yakın plan. Zack'te karakterler konuşmuyor (dış ses), dudak eşlemesi gerekmiyor. Kalıp: .claude/skills/avludaki-komsular-yeni-video/references/zack_tarzi.md. Yeni Shorts'lar bu kalıpla; planlı 20 Shorts ve eski stok değişmez (yeniden yükleme yok).
- 1 Aralık akşamı (karar, kanal sahibi: "bir kere bulduk mu sistemimiz o şekilde olacak"; "güvenlik uyarıları izlenmeyi etkiliyor, çok kısa tutalım"): Zack kalıbına zorunlu kurallar eklendi — şok/tehlike konusu, kapak yazısı zorunlu, 25–32 sn, tek ve en kısa güvenlik cümlesi (ayrıntı açıklama/sabit yorumda; tamamen kaldırılmaz), her sahnede olay sesi, 2–4 sn kesme. Dayanak: Instagram salyangoz parazit 1.276 vs Zack kedi dili 120.
- 2 Aralık: büyüme fikirleri onaylandı (1, 2, 4–11; fikir 3 reddedildi) → kanal/buyume_fikirleri_2026-12-02.md

- 5 Ara: ofis toplantısı (rakip yöntemleri + YouTube politika riski) → kanal/toplanti_2026-12-05_rakip.md. Masrafsız kurallar zack_tarzi.md'ye işlendi ("Politika ve çeşitlilik", "Rakip yöntemleri"). Analist uzaklığı hesapladı: Shorts ≈1,2 B/gün; 3 M/90 gün bunun ~27 katı, 20 M/90 gün ~180 katı; uzun video saati 20–50 kat uzak (tahmin). Önerilen gerçekçi ara hedefler (kanal sahibi onayı bekliyor): Ocak sonu 500 abone · Şubat sonu Shorts günlük ortalama 5 B · Mart sonu uzun videodan haftada 10 saat · 3 M kademesi 2027 2. yarı.
- 5 Ara akşam: kanal sahibi toplantının 4 kararını onayladı → Hakkında metni yenilendi (kanal_aciklamasi.md), z11–z12 sözlü yorum sorusu testi, **haftada 3 Zack Shorts, video başı ≈5 $**, z10 ara kanca düzeltmesi.

## Karar (07.12.2026 23:29): rakip analizi önerileri kural oldu
Kanal sahibi: "kanal kuralına kaydet ve hepsini yapmaya başla". Ayrıntı: `.claude/skills/avludaki-komsular-yeni-video/references/zack_tarzi.md` → "Rakip analizi kararları".
- Kobay karakter Necmi (adam karakterine ad), "Sakın …!" alt serisi (yalnız uyarı iskeleti) + "Sakın!" oynatma listesi.
- Sıklık: haftada 3 Zack; son 6 Zack izlemeye devam ≥%55 ve 3 gün ortanca ≥1.500 görüntüleme → günde 1 (≈135 $/ay).
- Her 10 Zack'te karne; ayda bir derleme.
- Ayrı Karamel kanalı, Avlu Sakın serisi istikrarlı 1.500+ alana dek ertelendi.

## 08.12.2026 08:52 – 90 günlük plan kararı (strateji oturumu)
Aralık haftada 4 Shorts, Ocak'tan sonra günde 1 + aylık derleme; Avlu ≈150 $/ay; Karamel kanalı 1.000 aboneye kadar ertelendi. Hedef 8 Mart 2027: 5.000 abone, 28 günde 1 Mn izlenme. Ayrıntı: zack_tarzi.md "90 günlük plan". Açık soru: yayın saati 16:00 mı 18:00–20:00 mı.
