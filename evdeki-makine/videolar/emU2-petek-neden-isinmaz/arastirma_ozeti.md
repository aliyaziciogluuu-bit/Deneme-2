# emU2 — Petek Neden Isınmaz? · araştırma özeti (10 Aralık 2026)
Kaynaklar: `kaynaklar/01_…06_*.md` (alıntılar A1…F5 tam metinden betikle birebir doğrulandı) ve `*_tam.txt`. Açılan sayfa: 13 (Wikipedia en ×11, Vikipedi tr ×1, Explain that Stuff ×1). Hepsi genel ansiklopedi/eğitim sayfası; üretici kılavuzu, standart, kamu/enerji kurumu sayfası BU TURDA AÇILAMADI (proxy 403 / 404). README 14c "birincil kaynak" şartı bu yüzden KARŞILANMADI; model kurmadan önce patrondan alan adı izni gerekir (aşağıda).

## 1. Parçalar (kaynaklı)
- Petek: içinde sıcak su dolaşan kapalı içi boş metal kap; su kazandan pompayla gelir, ısı verdikçe soğur, alta çöker ve öbür uçtaki borudan çıkar (01 A1). Isıyı ortama konveksiyonla verir (01 A2, A4).
- Termostatik vana: petek girişinde; içindeki balmumu tıkaç genleşip pimi iter, vana kısılır (05 E1, E2).
- Havalık (purjör): petekte hava çıkış vidası; üstte, giriş borusu tarafında (02 B2). Otomatik purjör havayı kendiliğinden toplar atar (02 B7).
- Sirkülasyon pompası: kapalı devrede suyu dolaştırır (06 F1, F2). Genleşme tankı: aşırı basıncı emer (06 F4).
- Dengeleme/ön ayar: "petekten geçen akışı önceden ayarlamak" (04 D4). "Lockshield" adı kaynakta YOK (aşağıda).

## 2. Isıtma devresinde suyun yolu
Kombi/kazan ısıtır → pompa iter → petekten geçer, ısı verir → soğuyan su kazana döner (ETS: "water flows around a closed loop inside each radiator, entering at one side and leaving at the other"; arşiv em4 01 A4) → aynı su kapalı devrede yeniden ısınır. Havaya ve basınca ilişkin parçalar em4 arşivine bağlıdır.

## 3. Belirti → olası neden → kaynak
| Belirti | Olası neden | Durum | Kaynak |
|---|---|---|---|
| Üst soğuk, alt sıcak | Petekte biriken hava üst bölmeye sıcak suyun girmesini engeller | BULUNDU | 02 B1: "An air bubble trapped within a radiator means that no hot water circulates in the upper part and so the heating power of the radiator is reduced." |
| Alt soğuk, üst sıcak | Korozyon ürünü/tortunun akışı kısması | KISMEN | 03 C1, C2: sistemde birikip akışı kısıtlayan ürünler. "Petek altında birikir", "magnetit" (kara oksit), "çamur" sözleri bu sayfalarda GEÇMİYOR (Wikipedia Magnetite sayfası yalnız mineral; ısıtma bağı yok). Videoda "tortu/korozyon ürünü akışı kısabilir" de; "alt soğuk = çamur" ya "çoğunlukla/genellikle" ya da hiç deme. |
| Tek petek soğuk (öbürleri sıcak) | Termostatik vana kısıyor/takılı kalmış olabilir; ya da o devreye az su gidiyor (dengesizlik) | KISMEN | Vana: 05 E2, E3 (çalışma ilkesi). "Takılı kalması" BULUNAMADI. Dengesizlik: 04 D1, D2, D6 |
| Bazı petekler sıcak, bazıları ılık | Dengesiz akış: pompaya yakın devreler fazla su alır, uzaktakiler az | BULUNDU | 04 D2: "Some circuits (typically those closest to the pump) will be favored by higher than required flows at the expense of other circuits that will have underflows." · 04 D6 |
| Kombiye uzak petek ılık | Uzaktaki cihazda basınç farkı belirginleşir; dengeleme önerilir | KISMEN | 04 D6 (çift borulu sistem için "further the heat transfer device is from the boiler, the more pronounced the pressure difference"); "uzak petek hep daha soğuktur" DEME |
| Hepsi soğuk | Pompa/akış yok ya da kazan ısıtmıyor | KISMEN | Pompa görevi 06 F1; "pompa dursa petekler soğur" doğrudan cümle yok. Kazandaki hava pompa/eşanjörü etkileyebilir: 02 B3. Düşük basınç → petekler soğur: BULUNAMADI |
| Gürültü + soğuk bölge | Hava | BULUNDU | 02 B4 |

## 4. Bulunamayan / kaynaksız kalan iddialar (videoya konmaz ya da çekinceli)
- Termostatik vananın takılı kalması (ör. yaz sonrası): BULUNAMADI. Yalnız çalışma ilkesi var.
- Lockshield (kilitli/ayarlı vana) adı ve işlevi: BULUNAMADI; videoda "petek vanalarındaki ön ayar" de, adı söyleme.
- Power flush / kimyasal temizlik yöntemi ve etkisi: BULUNAMADI (zaten yöntem videoya girmez). İnhibitör: tanım var (03 C3, C4), "bir güç yıkama sonrası eklenir" yok.
- Magnetit, "çamur", "alt soğuk = tortu": doğrudan kaynaksız (yukarı).
- Düşük basınç peteği soğutur / basınç düşünce pompa: BULUNAMADI. Basınç tarafı em4 arşivinde (kapalı devre, doldurma hattı).
- Uzak petek = hep daha soğuk: BULUNAMADI (dengesizliğin "pompaya yakın devre fazla alır" biçimi var).
- Tüm sayılar (kaç derece fark, kaç dakika): yok; sayı kullanma.

## 5. Ders kitabı şemalarındaki yaygın hatalar (NOT: bu bölüm kaynak değil, model yapım uyarısıdır; kaynaklı olanlar işaretli)
1. Petek "kutu içinde duran su" gibi çizilir. Kaynak: su girer-çıkar, alta çöker (01 A1); akış yönü ve giriş-çıkış (iki uç) gösterilmeli.
2. Havanın en üstte toplanması (02 B1, B2: havalık üstte). Hava altta çizilmemeli.
3. Tortunun altta toplanması bu arşivde kaynaklı DEĞİL (yukarı); şemada "alt = tortu" kesinmiş gibi çizme, çekinceli anlat.
4. TRV'nin kazanı ya da pompayı kontrol ettiği sanılır; kaynak: petekten geçen akışı kısar (05 E1). Oda termostatı ayrı cihazdır (em4 arşivi).
5. Tek petek çizilip "dengeleme" anlatılmaz: dengesizlik çok petekli devrede görünür (04 D1, D2).
6. Kazan–petek devresi açık uçlu/su kaybeden çizilir; kapalı döngü olmalı (em4 01 A1).
7. Panel petek ile steam/buhar petek karıştırılır; bu video sıcak su (01 A1).
8. Ok ve etiket yapay zekâya çizdirilmez, kurguda eklenir (dersler.md).

## 6. Güvenlik notu
Petek havası alma, basınç doldurma, vana sökme, güç yıkama, inhibitör ekleme tarifi videoya GİRMEZ. Anlatım: "nasıl çalışır + belirti + kılavuza bak / yetkili servis". Kombi basıncı ve doldurma konusunda em4'teki çekinceli dil geçerli. Kaynak 02 B2 yalnız havalığın NE olduğunu söyler; "nasıl açılır" cümlesi videoya konmaz.

## 7. Şüphe ve izin isteği
- Şüphe: Kaynak tabanı ansiklopedi düzeyinde; en çarpıcı belirti ("alt soğuk, tortu") doğrudan kaynaksız. Bu belirtiyi videonun kalbi yaparsan bilgi kontrolü RET verebilir.
- Patrondan izin istenen alan adları: screwfix.com ve homebuilding.co.uk (403, proxy reddi). Üretici/enerji kurumu sayfaları için (ör. gov.uk, energysavingtrust.org.uk, energy.gov, carbontrust.com) alan adı izni verilirse tortu, dengeleme ve termostatik vana için birincil kaynak aranır.

## Tur 3 (10 Ara) — üretici yardım sayfaları eklendi (07_uretici_petek_soguk.md)
Kanal sahibi ek siteleri izinli listeye ekledi ve "kaynakları onaylıyorum" dedi. Artık KAYNAKLI:
- **Alt soğuk, üst sıcak → tortu/çamur/pas birikimi** (B2, B3, B6, B7, B8; çekince: "most likely", "suggests" → videoda "çoğu zaman", "olabilir").
- **Tek petek soğuk → hava ya da takılı vana** (B4, B9); termostatik vana pimi zamanla takılabilir, özellikle uzun süre kullanılmayınca (B5, B10).
- **Bazı petekler diğerlerinden sıcak → dengeleme sorunu** (B12, B14, B15); dengeleme ile hava almak farklı işlerdir (B16). Lockshield vanası akışı ayarlar (B17).
- **Hava yüksek noktalarda toplanır, sıcak su dağılımını bozar** (B11).
- **Kombi çalışıyorsa sıradaki kontrol basınç** (B13; bar değeri videoya GİRMEZ).
- Termostatik vananın başı oda sıcaklığıyla genleşir (B18).
GÜVENLİK: üretici sayfalarındaki hava alma, sökme, pim yağlama, power flush, basınç artırma ADIMLARI videoya GİRMEZ; yalnız "sebebini yetkili servis bulur / kılavuza bak". Marka adı görünmez.
