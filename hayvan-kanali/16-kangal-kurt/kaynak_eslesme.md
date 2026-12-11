# Kaynak eşleme – 16-kangal-kurt (11.12.2026)

Biçim: cümle no → kaynak → kaynakta geçen ifade (ya da dayanak). 252 cümle, 1 tabanlı; sıra senaryo.json'daki sıradır.
Etiketler: **G** geçiş/soru/kanal sözü/çerçeve (bilgi içermez); **BG** 'Bize göre' çıkarım ya da canlandırma (dayanağı yazılı); **OWN** kendi aramamızın sonucu ('bulamadık' cümleleri; kaynak yok, arama yapıldı); kaynak kısaltmaları aşağıda. **UNOP** = kaynak açılamadı, yalnızca arama özetinden; doğrulanmadan seslendirilmez.

## Kaynaklar

- **DK04** Daşkıran ve Ertuğrul 2004 (YYÜ Fen Bil. Enst. Dergisi 9(1): 36–44) → https://dergipark.org.tr/en/download/article-file/1118937 — açıldı (PDF indirildi, pdftotext ile metin katmanı okundu; alıntılar OCR'lı metinden)
- **PJ19** Mengüllüoğlu ve ark. 2019, PeerJ 7: e7446 → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 — açıldı (PMC tam metni; alıntılar WebFetch ile birebir istendi)
- **OD24** Ölmez ve Demirbaş 2024, UMAGD 16(2): 585–589 → https://dergipark.org.tr/en/download/article-file/3648792 — açıldı (PDF indirildi, pdftotext ile okundu)
- **MN14** MacNulty ve ark. 2014, PLoS ONE 9(11): e112884 → https://pmc.ncbi.nlm.nih.gov/articles/PMC4229308 — açıldı (PMC tam metni)
- **EK17** Eklund ve ark. 2017, Scientific Reports → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 — açıldı (PMC tam metni)
- **WHO** Dünya Sağlık Örgütü, Rabies fact sheet → https://www.who.int/news-room/fact-sheets/detail/rabies — açıldı
- **WKAN** Vikipedi (İngilizce): Kangal Shepherd Dog → https://en.wikipedia.org/wiki/Kangal_Shepherd_Dog — açıldı (11 Ara 2026)
- **WLGD** Vikipedi (İngilizce): Livestock guardian dog → https://en.wikipedia.org/wiki/Livestock_guardian_dog — açıldı (11 Ara 2026)
- **WGW** Vikipedi (İngilizce): Gray wolf → https://en.wikipedia.org/wiki/Gray_wolf — açıldı (11 Ara 2026; sayfa çok uzun, ilk 200.000 karakter okundu)
- **WDC** Vikipedi (İngilizce): Dog collar → https://en.wikipedia.org/wiki/Dog_collar — açıldı (11 Ara 2026)
- **WAS** Vikipedi (İngilizce): Anatolian Shepherd → https://en.wikipedia.org/wiki/Anatolian_Shepherd — açıldı (11 Ara 2026)
- **UNOP** KAYNAK AÇILAMADI, yalnızca arama sonucu özeti → (bağlantı yok) — AÇILMADI, özetten: bilgi kontrolcüsü ya da kaynak arşivcisi doğrulamadan seslendirilmez; doğrulanamazsa cümle çıkarılır

Açılamayan siteler (ağ kısıtı: 'getaddrinfo ENOTFOUND'): cheetah.org, pbs.org, cambridge.org, bioone.org, link.springer.com, agris.fao.org, open.metu.edu.tr, acikerisim.cumhuriyet.edu.tr, vetzoo.lsmuni.lt, eurekalert.org, nature.com, nps.gov, aphis.usda.gov, sanangelo.tamu.edu, irep.ntu.ac.uk, ticino.ch, agrilifeextension.tamu.edu, wilderness-society.org, journals.uair.arizona.edu, alomaliye.com, normkararlarbilgibankasi.anayasa.gov.tr. Bu siteler için başka siteden aynı içerik aranmadı.
Not: Wikipedia sayfaları ikincil kaynaktır; cümlelerde 'Vikipedi'ye göre' ibaresi korundu. Kangal için asıl bilimsel dayanak Türkçe makale (DK04), kurt için PeerJ (PJ19) ve Türkiye derlemesi (OD24).

## ARŞİVCİ DOĞRULAMASI (11.12.2026, kaynak arşivcisi)

Bütün açılan sayfalar curl ile yeniden açıldı ve `kaynaklar/` klasörüne adres, tarih ve başlıkla kaydedildi (11 dosya + ACILAMADI.md). Her alıntı arşivlenmiş metinde aranarak sınandı; birebir çıkmayanlar kaynaktaki cümleyle değiştirildi. DK04 taranmış PDF'tir (OCR); alıntılar sayfa görüntüsünden (s.36, 37, 41) doğrulandı. Kaynak kısaltması WAS (Vikipedi 'Anatolian Shepherd') Kangal Shepherd Dog sayfasına yönlendiren bir adrestir; WKAN ile aynı sayfadır. WGW sayfasının başlığı 'Wolf - Wikipedia'dır. Crossref API'si engelli (403); künye makale sayfasından alındı.

**Durum özeti (TAMAM / KISMEN / YOK):**
- **TAMAM** (alıntı açılan sayfada, sayı birebir): 8-10, 15-16, 18-22, 24-26, 29-30, 35-37, 39-40, 43-45, 47, 52-61, 63-68, 71-72, 74-77, 79-84, 86-90, 93-95, 99-101, 104-107, 121, 124, 128, 136-139, 142-145, 147-150, 152, 154-156, 159-160, 162, 165-167, 174, 176, 191-193, 195-196, 202, 205-206, 217-219, 222, 225-230, 237, 240.
- **KISMEN:** 
  - 207 ('çoğu zaman' → kaynak 'may be preceded', yani 'bazen'): 'Saldırgan davranışlardan önce bazen uzun bir alışma dönemi yaşanıyor' yaz.
  - 161 (80 %'ten fazla çiftlik: yalnızca Vikipedi aktarımı; CCF sayfası açılamadı): 'Vikipedi'nin aktardığına göre' ibaresi kalsın.
  - 142-143 (yüzde altmış-yetmiş: Türk makalesinin 1988 tarihli Coppinger çalışmasına atfı, ikincil): 'bir Türk makalesi ... aktarıyor' çerçevesi korunsun; 183 ('sağlam sayı bulamadık') ile çelişmediğini cümle sırası göstersin.
  - 203 (kuduz konusunda kararı doktor verir: WHO 'seek medical attention' der, 'karar doktor verir' cümlesi sayfada yok): 'sağlık kuruluşuna git' kısmı TAMAM, ikinci yarı kanal çerçevesi.
  - 210 (yavru karıştırma kısmı TAMAM; 'dokunma' önerisi kaynaksız, kanal çerçevesi).
  - 130, 241 ('sonucu belirleyen şey hazırlık ve sayı'): kaynakta bu çıkarım yok; PJ19/WLGD yalnızca ortam bilgisi veriyor. Öneri: 'bize göre' çerçevesi ya da 'sonucu etkileyen şeylerden biri' diye yumuşat.
  - 140, 178 (UNOP'a yaslanan genelleme): EK17 kısmı TAMAM, ikinci yarı için kaynak yok; 178'i yalnızca EK17'ye dayandırıp 'kanıt sınırlı' diye bırak.
  - 36, 37, 119, 121, 128 (Ankara'daki çobanlar): PJ19 çobanların beyanını aktarıyor; 'çobanlara göre' ibaresi korunmalı (korunuyor).
- **YOK (açılan sayfada dayanak yok; UNOP):** 108, 109, 110, 163, 169, 170, 171, 173, 187 ve onlara yaslanan 111, 172. Öneri: hepsi çıkarılsın ya da kaynak patron izniyle açılana kadar seslendirilmesin. 187 (dövüştürme yasağı) güvenlik/hukuk cümlesi: kaynak açılana kadar 'hayvanları birbiriyle dövüştürmek yanlıştır ve yasaklanmıştır' gibi kesin hüküm yerine 'Bu video dövüşü özendirmez' (açıklamadaki çerçeve) kalabilir; yasa maddesini kaynak açılmadan söyleme.
- **YOK (kaynaksız tavsiye/yorum, 'Bize göre' çerçevesinde):** 131 (iyi çoban geceleri sürüyü yalnız bırakmamaya çalışıyor), 197 (veteriner), 199-201 (sürü köpeği yaklaşırsa dur, bağırma, koşma, çobanı ara, geri dön). Öneri: 'Bize göre' çerçevesi korunsun, 'uzmanlar önerir' denmesin; mümkünse açık bir resmî kaynak sonradan eklensin. 131 çıkarılabilir.
- **ARAMA (olumsuz bulgu, kaynak yok):** 31, 49, 91, 180-183, 189, 190, 245. 'Bulamadık' cümlelerinin dayanağı arama kaydıdır; sayfa alıntısı yoktur. 31 DK04 metni okunarak sınandı (sıklık bilgisi yok).
- **G / BG (bilgi içermeyen geçiş ya da yorum):** geri kalan numaralar.

Not (açık kusur): Önceki sürümde 8, 16, 40, 43, 77, 88, 89, 93, 100, 124, 137, 151, 153, 156, 159, 162, 165, 166, 174, 191, 195, 196, 203, 205, 206, 207, 210, 218, 219, 222 numaralı alıntılar birebir değil, çevirili ya da özetlenmişti; bu turda kaynaktaki cümleyle değiştirildi.

## Cümle cümle


### Bölüm 1: Kurt bir sürüye hangi yollardan ulaşır?

1. [G] Kangal kurdu tek hamlede yener, derler.
2. [G] Peki bir kangal kurtla karşılaşırsa kim kazanır?
3. [G] Düşün: karanlıkta bir çift göz parlıyor.
4. [G] Çoban sırtını dönmüş; kangal sürünün önünde bekliyor.
5. [G] Yukarıdan bakınca bozkırda küçük bir sürü.
6. [G] Kurt bu sürüye hangi yollardan ulaşmaya çalışır?
7. [BG] Üç yolu deneyeceğiz; birinin kapısı açık kalıyor. → dayanak/not: yollar: PJ19 (ağıl, geride kalan hayvan), DK04 (açık mera); 'açık kapı' = PJ19 geride kalan hayvan
8. [PJ19] İlk kanıt hemen burada: Ankara'nın Nallıhan ilçesinde bilim insanları kış ve erken bahar aylarında kurt dışkıları topladı. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "Wolf faeces were collected between 2014 and 2017 during winter and early spring seasons ... Our study areas are both located inside the borders of Nallıhan district of Ankara province" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
9. [PJ19] Kurdun kış besininde evcil hayvanın payı bir bölgede yüzde on iki, ötekinde yüzde üç buçuk çıktı. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "Livestock had a higher contribution to wolf diet in the SWPA (12%) compared to livestock in NM (3.5%)." — açıldı
10. [PJ19] Anadolu'da sürüler çoğu zaman kangal ve akbaş gibi köpeklerle korunuyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "in Anatolia, livestock flocks are very often guarded with LGD such as Kangal and Akbaş dogs" — açıldı
11. [G] Bunda köpeklerin payı var mı?
12. [G] Böyle bir yanlışı her hafta düzeltiyoruz.
13. [G] Sıradakini kaçırmamak için abone ol; salı ve cumartesi akşamı yeni komşu geliyor.

### Bölüm 2: Kangal kurt öldürmek için mi yetiştirildi?

14. [G] Kangal kurt öldürmek için mi yetiştirildi?
15. [WKAN] Adını Sivas'ın Kangal ilçesinden alıyor. → https://en.wikipedia.org/wiki/Kangal_Shepherd_Dog → "The breed name derives from that of the town and district of Kangal in Sivas Province" — açıldı
16. [WAS] Vikipedi'ye göre ırkın asıl adı Karabaş. → https://en.wikipedia.org/wiki/Anatolian_Shepherd → "Original name of the breed is Karabash, meaning “blackhead” in Turkish" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
17. [G] Senin yöreni de merak ediyoruz: sizde çoban köpeğine ne derler?
18. [DK04] Türk araştırmacılar ona benzeyen çoban köpeği kalıntılarına Hitit döneminde, üç bin yıldan fazla önce rastlandığını yazıyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Anadolu Çoban Köpeğine (Kangal) benzer kalıntılara ilk olarak Hitit uygarlığı döneminde (M.Ö.2000-1180) rastlamak mümkündür (Kırmızı, 1994)" — açıldı
19. [DK04] Evliya Çelebi de seyahatnamesinde Osmanlı döneminin iki değerli çoban köpeğinden söz ediyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Osmanlı imparatorluğu döneminde iki ayrı çoban köpeğinden bahsedilmektedir ... Evliya Çelebi'nin seyahatnamesinde de bahsedilmektedir" — açıldı
20. [DK04] Bazı araştırmacılar, Avrupa'daki çoban köpeklerinin birçoğunun Anadolu kökenli olduğunu savunuyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Avrupa çoban köpeklerinin bir çoğunun Anadolu orijinli olduğu tezi de savunulmaktadır (Kırmızı, 1994)" — açıldı
21. [DK04] Çoban masrafı da maliyeti artıran bir kalem; nitelikli bir çift çoban köpeği sürünün güvenliğinde önem taşıyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Çoban masrafları söz konusu sektörde maliyetlerin artmasına neden olan bir unsurdur. İşte bu durumda nitelikli bir çift çoban köpeği sürünün güvenliğini sağlamada önem arz etmektedir." — açıldı
22. [DK04] Kangal da çoban köpekleri arasında saygın bir yere sahip. → https://dergipark.org.tr/en/download/article-file/1118937 → "çoban köpekleri içerisinde de saygın bir yere sahip olan Kangal çoban köpeğidir" — açıldı
23. [G] Onu saygın yapan şey kurtla dövüşmesi mi?
24. [DK04] Aynı makaleye göre kangalı tercih edilir yapan şey bu değil. → https://dergipark.org.tr/en/download/article-file/1118937 → "cesur fakat zarar verme özelliğinin düşük olması Kangal köpeğini tercih edilen bir ırk haline getirmektedir" — açıldı
25. [DK04] Koruma güdüsü çok gelişmiş; üstelik cesur olduğu hâlde zarar verme eğilimi düşük. → https://dergipark.org.tr/en/download/article-file/1118937 → "İçgüdüsel olarak koruma güdüsünün gelişmiş olmasının yanı sıra cesur fakat zarar verme özelliğinin düşük olması" — açıldı
26. [DK04] Irk tarifi mizacını şöyle yazıyor: saldırgan olmamakla beraber cesur ve gözü pek. → https://dergipark.org.tr/en/download/article-file/1118937 → "Mizaç: Saldırgan olmamakla beraber sağlam bir yapısı, cesur ve gözü pek bir mizacı vardır." — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
27. [BG] İlk cevap şu: kangal bir dövüşçü olarak değil, bir bekçi olarak seçilmiş. → dayanak/not: DK04 (cesur ama zarar verme eğilimi düşük; saldırgan olmayan mizaç) + WLGD (LGDs seldom kill predators)
28. [G] Köylerde anlatılanlar ne diyor?
29. [DK04] Başka bir söz dolaşıyor: kurt yıkma. → https://dergipark.org.tr/en/download/article-file/1118937 → "Bunun dışında kurt yıkma adı verilen kurtla mücadeleden galip çıktığında; yöre halkı tarafından et veya kuyruk yağı verilerek Kangal köpeği mükafatlandırılır." — açıldı (taranmış PDF; metin katmanı OCR hatalı, alıntı sayfa görüntüsünden doğrulandı; arşiv: kaynaklar/DK04_dasgiran_ertugrul_2004.txt)
30. [DK04] Kurtla mücadeleden galip çıkan köpeğe et ya da kuyruk yağı verilirmiş. → https://dergipark.org.tr/en/download/article-file/1118937 → "Bunun dışında kurt yıkma adı verilen kurtla mücadeleden galip çıktığında; yöre halkı tarafından et veya kuyruk yağı verilerek Kangal köpeği mükafatlandırılır." — açıldı (taranmış PDF; metin katmanı OCR hatalı, alıntı sayfa görüntüsünden doğrulandı; arşiv: kaynaklar/DK04_dasgiran_ertugrul_2004.txt)
31. [OWN] Makale bunun ne sıklıkla yaşandığını yazmıyor. → dayanak/not: DK04 tam metni okundu; sıklık bilgisi yok
32. [G] Köy anlatısıyla bilimsel ölçüm aynı şey değil; ikisine de sırayla bakacağız.

### Bölüm 3: 1. YOL – GECE AĞIL

33. [G] Birinci yol: gece ağıl.
34. [G] Sürü geceyi nerede geçiriyor?
35. [DK04] İç ve Güneydoğu Anadolu'da sürüler kışı ağılda geçiriyor, baharla birlikte yaylalara çıkıyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "İç ve Güneydoğu Anadolu bölgelerimizde kışı ağılda geçiren sürü baharla birlikte yaylalara çıkmaktadır" — açıldı
36. [PJ19] Başta anlattığım gece sahnesi, Ankara'daki çobanlara göre neredeyse hiç yaşanmıyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "shepherds have stated that wolf attacks are almost absent during day time and at livestock corrals at night" — açıldı
37. [PJ19] Çobanlar gündüz de gece ağılda da kurt saldırısının neredeyse hiç olmadığını söylemiş. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "shepherds have stated that wolf attacks are almost absent during day time and at livestock corrals at night" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
38. [BG] Ağılda sürüyü koruyan yalnızca çoban değil. → dayanak/not: PJ19 (2–6 köpek ve çoban)
39. [PJ19] Sarıyar çevresinde bir sürüye sürünün büyüklüğüne göre iki ile altı köpek düşüyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "depending on the flock size 2 to 6 dogs per flock" — açıldı
40. [PJ19] Yanlarında genellikle sürü başına bir çoban da bulunuyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "shepherds (generally one shepherd per flock)" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
41. [BG] Gece sürüyü bekleyen tek bir kangal değil, köpeklerden ve çobandan oluşan bir ekip. → dayanak/not: PJ19
42. [G] Boynundaki çivili tasma süs mü?
43. [WDC] Hayır; ona kurt tasması da deniyor. → https://en.wikipedia.org/wiki/Dog_collar → "Stud collars, also called wolf collars, protection collars, or spiked collars" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
44. [WDC] Vikipedi'ye göre bu tasmaların işi, başka bir hayvanın köpeğin boynunu ısırmasını önlemek. → https://en.wikipedia.org/wiki/Dog_collar → "traditionally prevented another animal from biting the dog's neck" — açıldı
45. [WDC] Aynı sayfa, bu tür tasmaların eski Yunan'a kadar uzandığını yazıyor. → https://en.wikipedia.org/wiki/Dog_collar → "dates back to ancient Greece, when dogs protecting livestock were given nail-studded collars" — açıldı
46. [G] Neden boyun?
47. [WGW] Kurtlar iri avlarda boğaza, başa ve buruna yöneliyor. → https://en.wikipedia.org/wiki/Gray_wolf → "Wolves will tear into the throat, head and nose of large prey" — açıldı
48. [BG] Bize göre tasma, kurdun en çok yöneldiği yeri kapatmaya çalışıyor. → dayanak/not: WDC + WGW
49. [OWN] Çivili tasmanın gerçekte ne kadar koruduğunu ölçen bir çalışma bulamadık. → dayanak/not: Arama yapıldı (Türkçe ve İngilizce); yalnızca satış sayfaları ve genel anlatımlar çıktı
50. [BG] Tasma bir zırh değil; köpeğin de risk altında olduğunun işareti. → dayanak/not: yukarıdaki iki cümle
51. [G] Kangal tam olarak nasıl bir hayvan?
52. [DK04] Bir Türk makalesi kangalın görünüşünü adeta bir aslana benzetiyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Kangal köpeğinin görünümü adeta bir aslanı andırmaktadır." — açıldı
53. [DK04] Kafası iri; göz, kulak ve ağız çevresinden burnunun üstüne kadar inen siyah bir maskesi var. → https://dergipark.org.tr/en/download/article-file/1118937 → "Kafası iri, dudakları sarkıktır. Karakteristik özelliği göz, kulak, ağız etrafı ve burun üstüne kadar siyahlık (Black Mask)" — açıldı
54. [DK04] Zor koşullara, aşırı sıcağa ve soğuğa dayanıklı olduğu yazılıyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Zor koşullara, aşırı sıcak ve soğuk hava şartlarına dayanıklıdır." — açıldı
55. [DK04] Güçlü yapısına rağmen çok hızlı koşabildiği de belirtiliyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Güçlü bir görünümü olup çok hızlı koşma kapasitesi vardır." — açıldı
56. [DK04] Yetişkin kangallar ihtiyatlı oluşlarıyla dikkat çekiyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "ergin hayvanlar ihtiyatlı oluşu ile dikkat çeker" — açıldı
57. [G] Ne kadar iri?
58. [DK04] Irk tarifine göre erkek bir kangal elli ile altmış kilo geliyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Erkek köpeğin ağırlığı 50-60 kg, vücut yüksekliği 74-81 cm dir." — açıldı (taranmış PDF; metin katmanı OCR hatalı, alıntı sayfa görüntüsünden doğrulandı; arşiv: kaynaklar/DK04_dasgiran_ertugrul_2004.txt)
59. [DK04] Omuz yüksekliği yetmiş dört ile seksen bir santimetre arasında. → https://dergipark.org.tr/en/download/article-file/1118937 → "Erkek köpeğin ağırlığı 50-60 kg, vücut yüksekliği 74-81 cm dir." — açıldı (taranmış PDF; metin katmanı OCR hatalı, alıntı sayfa görüntüsünden doğrulandı; arşiv: kaynaklar/DK04_dasgiran_ertugrul_2004.txt)
60. [DK04] Dişiler biraz daha hafif: kırk bir ile elli dokuz kilo. → https://dergipark.org.tr/en/download/article-file/1118937 → "Dişi köpeğin ağırlığı 41-59 kg, vücut yüksekliği 71-79 cm" — açıldı (taranmış PDF; metin katmanı OCR hatalı, alıntı sayfa görüntüsünden doğrulandı; arşiv: kaynaklar/DK04_dasgiran_ertugrul_2004.txt)
61. [OD24] Kurt da küçük bir rakip değil: köpekgiller ailesinin en büyük ve en güçlü üyesi. → https://dergipark.org.tr/en/download/article-file/3648792 → "Canidae familyasının en büyük ve en güçlü üyesi olan kurt" — açıldı
62. [G] Karşı karşıya gelen iki iri ve hazırlıklı hayvan var.
63. [WLGD] Köpeğin bekçilik becerisi büyük ölçüde içgüdüsel; yavruyken sürüye bağlanmasına dayanıyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "Their ability to guard their herd is mainly instinctive, as the dog is bonded to the herd from an early age." — açıldı
64. [WLGD] Uzmanlar yavruların dört beş haftalıkken sürüyle yaşamaya başlamasını öneriyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "Experts recommend that the pups begin living with the herd at 4 to 5 weeks of age." — açıldı
65. [WLGD] Bağlanmanın büyük ölçüde koku yoluyla olduğu düşünülüyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "This imprinting is thought to be largely olfactory" — açıldı
66. [WLGD] Köpeğin sürüye bağlanma dönemi üç ile on altı haftalık arasında. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "This imprinting is thought to be largely olfactory and occurs between 3 and 16 weeks of age." — açıldı
67. [WLGD] Eğitim, mümkünse doğumdan itibaren her gün düzenli ilgi ve yönetim gerektiriyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "Training requires regular daily handling and management, preferably from birth." — açıldı
68. [WLGD] Köpek iki yaşına gelmeden güvenilir sayılmıyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "A guardian dog is not considered reliable until it is at least 2 years of age" — açıldı
69. [BG] Birinci yol kapalı görünüyor: ağılın çevresi köpek, çoban ve tasmayla dolu. → dayanak/not: PJ19 + WDC + WLGD

### Bölüm 4: 2. YOL – AÇIK MERA

70. [G] İkinci yol: açık mera.
71. [DK04] Meraya dayalı yetiştiricilikte sürünün geceyi açık meranın üzerinde geçirmesi yaygın. → https://dergipark.org.tr/en/download/article-file/1118937 → "Meraya dayalı koyun yetiştiriciliğinde sürünün geceyi mera üzerinde geçirmesi yaygın bir uygulamadır" — açıldı
72. [DK04] Sistemin zayıf yanı, sürüyü yırtıcılara karşı güvende tutmak. → https://dergipark.org.tr/en/download/article-file/1118937 → "Sistemin dezavantajı, sürünün yırtıcı hayvanlara karşı güvenliğinin sağlanmasıdır." — açıldı
73. [G] Açık merada nöbet tutan köpek ne yapıyor?
74. [WLGD] Vikipedi'ye göre sürü köpekleri yırtıcıya sesle gözdağı veriyor, havlıyor ve saldırgan bir tavır gösteriyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "confront predators with vocal intimidation, barking and displaying aggression" — açıldı
75. [WLGD] Aynı kaynak, çoğu durumda saldırıların bu gözdağıyla önlendiğini yazıyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "in most cases, predator attacks are prevented by a display of aggressiveness" — açıldı
76. [WLGD] Meranın çevresinde nöbet tutan köpek, saldırmak isteyeni güvenli uzaklıkta tutabiliyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "LGDs that patrol at the edges of a flock or herd are in a position to keep would-be attackers at a safe distance" — açıldı
77. [WLGD] Kangal gibi bazı ırklar meranın çevresini denetliyor; bazıları sürünün yanında yatmayı seçiyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "powerful Pyrenean mastiffs, who prefer to lie close to livestock ... Maremmas or Kangals, who control the perimeter of the pasture" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
78. [G] Karşıdaki kurt ne kadar usta bir avcı?
79. [WGW] Kurt sürüsü dediğimiz şey genellikle bir aile. → https://en.wikipedia.org/wiki/Gray_wolf → "A wolf pack consists of a mated pair accompanied by their offspring." — açıldı
80. [WGW] Bir çift ve yavruları. → https://en.wikipedia.org/wiki/Gray_wolf → "A wolf pack consists of a mated pair accompanied by their offspring." — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
81. [OD24] Türkiye'deki kurtlar için bir derleme, sürülerin genellikle üç ile beş kurttan oluştuğunu yazıyor. → https://dergipark.org.tr/en/download/article-file/3648792 → "Canis lupus genellikle 3 ila 5 bireyden oluşan sürüler halinde Türkiye'nin hemen her bölgesinde yayılış göstermektedir." — açıldı
82. [OD24] Kurt Türkiye'nin hemen her bölgesinde yaşıyor. → https://dergipark.org.tr/en/download/article-file/3648792 → "Türkiye'nin hemen her bölgesinde yayılış göstermektedir" — açıldı
83. [PJ19] Nallıhan dağlarında kurt sürüleri dört ile sekiz kurtluk bulunmuş. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "Wolf pack size (four to eight wolves) were higher in the study area" — açıldı
84. [OD24] Kurt çok geniş alana ihtiyaç duyan, bölge ve eş bulmak için büyük mesafeler kat eden bir hayvan. → https://dergipark.org.tr/en/download/article-file/3648792 → "çok geniş alanlara ve sağlıklı ekosistemlere ihtiyaç duymaktadır ... Gri kurt, bölge ve eş bulmak için büyük mesafelere dağılan oldukça hareketli bir etoburdur" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
85. [G] Kurt ailesi ne kadar başarılı bir avcı?
86. [WGW] Vikipedi'ye göre toynaklı hayvan avlarının çoğu başarısızlıkla bitiyor. → https://en.wikipedia.org/wiki/Gray_wolf → "the majority of hoofed mammal hunts fail" — açıldı
87. [WGW] Kurt, iri avların genellikle en zayıf olanını seçiyor. → https://en.wikipedia.org/wiki/Gray_wolf → "Wolves generally target the most vulnerable individuals of large prey." — açıldı
88. [MN14] Amerika'daki Yellowstone Milli Parkı'nda yapılan bir çalışma av başarısını rakamla ölçmüş. → https://pmc.ncbi.nlm.nih.gov/articles/PMC4229308 → "we use a unique dataset of observations of wolves hunting bison (Bison bison) in Yellowstone National Park (YNP)" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
89. [MN14] Tek bir kurdun geyiği yakalama başarısı yaklaşık yüzde on dört; bizonda yalnızca yüzde bir. → https://pmc.ncbi.nlm.nih.gov/articles/PMC4229308 → "solo bison capture success (0.01) was 93% less than solo elk capture success (0.14; Fig. 3b)" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
90. [MN14] Geyik avında başarı iki ile altı kurt arasında artıyor, sonra artmayı bırakıyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC4229308 → "improvement in elk capture success levelled off at 2–6 wolves" — açıldı
91. [OWN] Türkiye için böyle bir ölçüm bulamadık. → dayanak/not: Arama yapıldı; Türkiye'de kurt av başarısı ölçümü çıkmadı
92. [G] Büyük sürü her zaman daha tehlikeli mi?
93. [WGW] Vikipedi'ye göre tek kurtlar ve çiftler, büyük sürülerden daha yüksek başarı elde edebiliyor. → https://en.wikipedia.org/wiki/Gray_wolf → "Single wolves or mated pairs typically have higher success rates in hunting than do large packs" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
94. [MN14] Yellowstone çalışmasının girişi de büyük grupların küçük gruplardan çoğu zaman daha iyi av yakalamadığını söylüyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC4229308 → "large groups are often no better at capturing prey than are small groups" — açıldı
95. [MN14] Bizon gibi çok zor avlarda başarı dokuz ile on üç kurda kadar artıyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC4229308 → "bison capture success levelled off at 9–13 wolves" — açıldı
96. [G] Rakamlar geyik ve bizon avından; köpekle karşılaşma için ölçüm değil.
97. [BG] Bize göre bu, kurdun her gece başarıyla av yapan bir makine olmadığını gösteriyor. → dayanak/not: WGW (hunts mostly fail) + MN14
98. [G] Ankara'daki çalışmanın yazarları kurtların kışın ne yediğine de bakmış.
99. [PJ19] En çok yaban domuzu yenmiş: kış besininin bir bölgede yüzde yetmiş beşi, ötekinde yüzde altmış sekizi. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "Wild boar was the main prey species and its contribution was 75% in the SWPA and 68% in NM" — açıldı
100. [PJ19] Evcil hayvan bu listede çok geride kalmış. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "Wild boar was the main prey species and its contribution was 75% in the SWPA and 68% in NM ... Livestock had a higher contribution to wolf diet in the SWPA (12%) compared to livestock in NM (3.5%)" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
101. [PJ19] Ankara'daki dışkılarda köpek kalıntısı da çıkmış; payı iki bölgede de yüzde üçü geçmemiş. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "Domestic dog was a common prey, however its percentage did not exceed 3% in neither of the survey areas" — açıldı
102. [BG] Demek ki kurt için köpek bazen av da olabiliyor. → dayanak/not: PJ19 yukarıdaki cümle
103. [G] Kurt bu ekibin karşısında ne yapıyor?
104. [PJ19] Ankara'daki çalışmanın yazarları bir ihtimale dikkat çekiyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "Discussion" — açıldı
105. [PJ19] Kurtlar, yaralanma ve ölme riskine girmek yerine yaban hayvanlarını tercih ediyor olabilir. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "wolves might prefer to prey on them, instead of risking injuries and death" — açıldı
106. [PJ19] Aynı çalışma, kurtların köpekler tarafından sık sık kovalandığını yazıyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "wolves are commonly chased away by LGD" — açıldı
107. [PJ19] Yavru ve genç kurtlar bu karşılaşmalarda doğrudan yaralanabilir ya da ölebilir. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "vulnerable individuals such as pups, juveniles and sub-adults might be injured or killed directly" — açıldı
108. [UNOP] Fransa Alpleri'nde araştırmacılar yıllarca geceleri kurtla sürü köpeği karşılaşmalarını izlemiş. → (bağlantı yok) → "Landry, Borelli, Drouilly (2020) J. Vertebrate Biology 69(3) özeti: 3.300 saat gece gözlemi (arama özetinden; sayfa açılamadı)" — AÇILMADI, özetten
109. [UNOP] Kaydedilen yüz yetmiş beş karşılaşmanın çoğu sürüden yüz metreden fazla uzakta olmuş. → (bağlantı yok) → "175 interactions; 65% occurred at a distance above 100 m from the flock (arama özetinden)" — AÇILMADI, özetten
110. [UNOP] Köpekler de çoğu zaman kurtlardan sayıca fazlaymış. → (bağlantı yok) → "on average involved more LGDs than wolves (arama özetinden)" — AÇILMADI, özetten
111. [BG] Bize göre bu, köpeğin kurdu sürüye varmadan durdurduğu anlamına gelebilir. → dayanak/not: UNOP yukarıdaki üç cümle
112. [BG] Kurt için de bu bir hesap: kazancı küçük, riski büyük olabilir. → dayanak/not: PJ19 hipotezi
113. [G] Kangalın en büyük silahı belki de dişi değil, orada olması.
114. [BG] İkinci yolu da kangal çoğu zaman kapatıyor, ama bu bir kesinlik değil. → dayanak/not: WLGD (in most cases) + EK17 (kanıt sınırlı)
115. [G] İki yolu denedik: ağıl ve açık mera.
116. [BG] İkisinde de kangalın en büyük silahı, orada olması. → dayanak/not: WLGD
117. [G] Üçüncü yolun kapısı başka türlü açılıyor.

### Bölüm 5: 3. YOL – GERİDE KALAN HAYVAN (AÇIK KAPI)

118. [G] Üçüncü yol: sürüden geride kalan hayvan.
119. [BG] Ankara'daki çobanların anlattığı tek zayıf nokta bu. → dayanak/not: PJ19: attacks occur when sheep and goats are left behind in rugged landscape
120. [G] Kurt neden bu yolu seçsin?
121. [PJ19] Saldırılar Sarıyar çevresinde, kayalık arazide geride kalan koyun ve keçilere oluyormuş. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "they occur when some sheep and goats are left behind in rugged landscape in SWPA" — açıldı
122. [BG] Şimdi üç gece düşünelim; bunlar ölçüm değil, bilinenlerden kurduğumuz canlandırmalar. → dayanak/not: canlandırma
123. [BG] Birinci gece: ağılda tek bir genç köpek var, henüz iki yaşında değil. → dayanak/not: WLGD: not reliable until 2 years
124. [WLGD] Vikipedi'ye göre bu yaşa kadar köpeğin gözetim ve düzeltmeye ihtiyacı var. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "Until that time, supervision, guidance, and correction are needed" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
125. [BG] İkinci gece: ağılın önünde birkaç köpek nöbet tutuyor ve kurt çifti uzaktan bakıyor. → dayanak/not: canlandırma (PJ19: iki ile altı köpek)
126. [G] Kurdun önünde riskli bir hesap var.
127. [BG] Üçüncü gece: kayalık arazide bir kuzu sürüden geride kalmış ve çoban onu fark etmemiş. → dayanak/not: PJ19: saldırılar geride kalan hayvanlara
128. [PJ19] Ankara'daki çobanlara göre saldırılar tam böyle anlarda oluyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "they occur when some sheep and goats are left behind in rugged landscape" — açıldı
129. [BG] Bize göre asıl savunma yalnızca köpek değil; çoban, ağıl ve sürünün birlikte durması da. → dayanak/not: PJ19
130. [BG] Üç gecede de sonucu belirleyen şey, köpeğin gücü değil; hazırlık ve sayı. → dayanak/not: canlandırma özeti
131. [BG] İyi bir çoban bu yüzden sürüyü geceleri yalnız bırakmamaya çalışıyor. → dayanak/not: kanalın yorumu; PJ19 (çoban + köpek birlikte)
132. [BG] Bu yol, koruma her zaman işe yaramaz demek. → dayanak/not: PJ19: saldırılar geride kalan hayvanlara
133. [BG] Koruma sürü bir arada ve çoban yanındayken güçlü; kopan hayvan açık kapı. → dayanak/not: PJ19
134. [BG] Haritada kapanmayan tek ok bu; kurt için de en az riskli yol olabilir. → dayanak/not: PJ19 (kurt yaralanma riskinden kaçınıyor olabilir) + yukarıdaki cümleler

### Bölüm 6: Nasıl biliyoruz? Dışkı, kamera ve haber arşivi

135. [G] Bütün bunları kim, nasıl ölçtü?
136. [PJ19] Ankara'daki araştırmacılar kurt dışkılarını, kurtların bölge işaretlediği noktalardan topladı. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "Eighty-one wolf faeces at NM were collected mainly at wolf territorial marking sites" — açıldı
137. [PJ19] Dışkıdan kurdun kışın ne yediği çıkarılıyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "Wolf faeces were collected between 2014 and 2017 during winter and early spring seasons" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
138. [PJ19] Her yöntemin sınırı var: bu veri yalnızca kışın ne yendiğini gösteriyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC6708370 → "our data allow us make statements only on wolf dietary preferences during winter time" — açıldı
139. [OD24] İzmir'deki Yamanlar'da kurtları bir fotokapan kaydetti. → https://dergipark.org.tr/en/download/article-file/3648792 → "fotokapan çalışmasında iki bireysel kurt kaydedilmiş" — açıldı
140. [BG] Köpeklerin etkisine bakan çalışmalar çoğunlukla çiftlik kayıtlarını ve çiftçi anlatımlarını kullanıyor. → dayanak/not: EK17 + UNOP (haber arşivi, çiftçi görüşü); genelleme değil, bu videoda geçen çalışmaların özeti
141. [G] Köpeklerin işe yaradığını bilim ne kadar kanıtlıyor?
142. [DK04] Türk bir makale, çoban köpeklerinin sürü kaybını yüzde altmış ile yetmiş azalttığına dair sonuçlara değiniyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "sürünün yırtıcılara karşı korunmasında çoban köpeklerinin zararı % 60-70 azalttığına ilişkin sonuçlar elde etmişlerdir (Coppinger ve ark., 1988)" — açıldı (taranmış PDF; metin katmanı OCR hatalı, alıntı sayfa görüntüsünden doğrulandı; arşiv: kaynaklar/DK04_dasgiran_ertugrul_2004.txt)
143. [DK04] Makale bu sonuçları Coppinger ve arkadaşlarının bin dokuz yüz seksen sekiz tarihli çalışmasına dayandırıyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "sürünün yırtıcılara karşı korunmasında çoban köpeklerinin zararı % 60-70 azalttığına ilişkin sonuçlar elde etmişlerdir (Coppinger ve ark., 1988)" — açıldı (taranmış PDF; metin katmanı OCR hatalı, alıntı sayfa görüntüsünden doğrulandı; arşiv: kaynaklar/DK04_dasgiran_ertugrul_2004.txt)
144. [DK04] Aynı makale, ülkemizde bu konuda oransal bir bilgi bulunmadığını da yazıyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Oransal olarak her ne kadar ülkemizde bu konuda bir bilgi yoksa da (makale 2004 tarihli)" — açıldı
145. [DK04] Yetiştiriciler çoğu zaman sürülerine iyi ya da kötü birkaç köpek ayırıyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "yetiştirici olanakları ölçüsünde sürüsüne iyi veya kötü birkaç tane çoban köpeği tahsis etmektedir" — açıldı
146. [EK17] Büyük etçillere karşı önlemleri inceleyen geniş bir derleme de var. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "Limited evidence on the effectiveness of interventions to reduce livestock predation by large carnivores" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
147. [EK17] Derleme köpeklerin yanında ağılı, yırtıcıyı uzaklaştırmayı, ses ve görüntüyle ürkütmeyi de inceliyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "changing livestock type, keeping livestock in enclosures, guarding or livestock guarding dogs, predator removal, ... using visual or auditory deterrents to frighten carnivores" — açıldı
148. [EK17] Karşılaştırmalı çalışma tasarımı kullanan çalışmalar azınlıkta: yaklaşık yüzde dört. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "only 21 studies applied a case-control study design (3.7% of reviewed publications)" — açıldı
149. [EK17] Derleme, köpekler için yalnızca beş uygun çalışma bulabilmiş. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "Five studies met our requirements for evaluating the effectiveness of livestock guarding dogs." — açıldı
150. [EK17] Beşten dördü, köpek bulunan yerde koyun kaybı riskinin daha düşük olduğunu gösteriyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "Four studies suggest a lower risk of sheep predation where guarding dogs were present." — açıldı
151. [EK17] Bir çalışmada köpek olan sürülerde kayıp daha yüksek çıkmış. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "increasing depredation losses to coyotes, cougars, and black bears on the herd level (RRcoyote, cougar, black bear depredation = 1.7) when the livestock guarding dog was present" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
152. [EK17] Yazarlar bunu, ölçümün tek tek köpeklere değil sürülere göre yapılmasına bağlıyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "this result was likely due to the insufficient statistical unit (herd) used to measure the effect" — açıldı
153. [EK17] Etki, kuzular çitle çevrildiğinde açık meraya göre daha büyük görünüyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "The effect of the livestock guarding dogs appears greater when lambs were fenced in comparison to open range husbandry" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
154. [EK17] Yazarlar yine de genel olarak kanıtın sınırlı olduğunu söylüyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "there was a general lack of scientific evidence of the effectiveness of any of these interventions" — açıldı
155. [EK17] Aynı yazarlar yöneticileri kanıta dayalı bir yırtıcı yönetimine çağırıyor. → https://pmc.ncbi.nlm.nih.gov/articles/PMC5437004 → "We urge managers and stakeholders to move towards an evidence-based large carnivore management practice." — açıldı
156. [WLGD] Vikipedi'ye göre köpeklerin kaybı azaltma oranı yüzde on bir ile yüz arasında değişiyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "The use of livestock guardian dogs for the protection of herds reduces losses of animals between 11% and 100%" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
157. [BG] Aralığın bu kadar geniş olması, her köpeğin aynı işi görmediğini düşündürüyor. → dayanak/not: WLGD
158. [G] Afrika'da ne oluyor?
159. [WAS] Vikipedi'ye göre kangallar orada yerel sürüleri çitalardan koruyor. → https://en.wikipedia.org/wiki/Anatolian_Shepherd → "Some have been exported to African countries such as Namibia, Kenya and Tanzania, where they successfully protect local flocks from cheetahs" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
160. [WKAN] Çita Koruma Vakfı, bin dokuz yüz doksan dörtten beri Namibya'daki çiftçilere kangal köpekleri veriyor. → https://en.wikipedia.org/wiki/Kangal_Shepherd_Dog → "Since 1994 around 300 Kangal dogs have been given to farmers in Namibia by the Cheetah Conservation Fund" — açıldı
161. [WKAN] Vikipedi'nin aktardığına göre köpeklerin verildiği çiftliklerin yüzde seksenden fazlasında hayvan kayıpları belirgin biçimde azalmış. → https://en.wikipedia.org/wiki/Kangal_Shepherd_Dog → "At more than 80% of the farms where the dogs have been adopted livestock losses have been cut significantly." — açıldı
162. [WKAN] Vikipedi, programın sonradan Kenya'ya da uzandığını yazıyor. → https://en.wikipedia.org/wiki/Kangal_Shepherd_Dog → "that programme has been extended to Kenya" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
163. [UNOP] Namibya'daki değerlendirmelerden birinin başlığı 'algılanan etkinlik'; yani çiftçilerin gördüğünü anlatıyor. → (bağlantı yok) → "Marker, Dickman, Macdonald (2005) Rangeland Ecology & Management 58(4): 'Perceived effectiveness of livestock-guarding dogs placed on Namibian farms' (arama sonucunda başlık; tam metin açılamadı)" — AÇILMADI, özetten
164. [BG] Bize göre amaç çitayı köpekle yenmek değil; çiftçinin yırtıcıyı öldürme ihtiyacını azaltmak. → dayanak/not: WLGD: Unlike trapping and poisoning, LGDs seldom kill predators.
165. [WAS] ABD'de bu köpeklere Anadolu çoban köpeği deniyor; Türkiye'de bu ad bilinmiyor. → https://en.wikipedia.org/wiki/Anatolian_Shepherd → "Anatolian Shepherd Dog is the name used in the United States ... The name Anatolian Shepherd Dog is unknown in Turkey" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
166. [WAS] Amerikalı yetiştiriciler kendi köpeklerini kangal ve akbaştan geliştirmiş. → https://en.wikipedia.org/wiki/Anatolian_Shepherd → "descended from regional Turkish livestock guardian dogs, particularly the Kangal but also the Akbash" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
167. [DK04] Türk makalesi, kangalın yasal olmayan yollarla yurt dışına çıkarıldığını ve adını taşıyan kulüplerin kurulduğunu yazıyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "yasal olmayan yollarla ülke dışına çıkarılmış ve adını taşıyan çeşitli kulüp ve dernekler kurulmuştur" — açıldı
168. [G] Türkiye'de neler buluyorlar?
169. [UNOP] Bir çalışma, Türkiye'de iki yüz otuz dört kurt olayını derlemiş. → (bağlantı yok) → "Ambarlı (2019) Eur J Wildl Res 65(6): 234 incidents 2002–2017 from national media archive and Web of Science (arama özetinden; sayfa açılamadı)" — AÇILMADI, özetten
170. [UNOP] Olaylar iki bin iki ile iki bin on yedi arasında haberlerden ve yayınlardan toplanmış. → (bağlantı yok) → "2002–2017, ulusal medya arşivi ve Web of Science (arama özetinden; sayfa açılamadı)" — AÇILMADI, özetten
171. [UNOP] Çalışmaya göre köpek bulunması, kurt zararının oranını anlamlı biçimde değiştirmemiş. → (bağlantı yok) → "the presence of livestock guarding dogs did not significantly change the wolf depredation rate (arama özetinden)" — AÇILMADI, özetten
172. [BG] Köpeğin işe yaramadığı anlamına gelmez; olaylar haber arşivinden derlenmiş. → dayanak/not: UNOP (veri kaynağı: ulusal medya arşivi); her olay aynı özenle kaydedilmemiş olabilir
173. [UNOP] Konya'daki bir tezde de çobanlar köpeğin sayısından çok kalitesinin önemli olduğunu söylemiş. → (bağlantı yok) → "Tuğ (2005) ODTÜ yüksek lisans tezi, Konya-Bozdağ: the quality of the LGDs not their numbers are more important (arama özetinden; tez açılamadı)" — AÇILMADI, özetten
174. [WLGD] Vikipedi'ye göre ırk standartları görünüşe odaklanıyor, bekçilik becerisine değil. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "The breed standards used by canine organisations in purebred breeding and their selection process are mainly focused on physical characteristics and not on their ability to protect the herd" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
175. [BG] Bize göre bu, güzel bir kangalla iyi bir bekçi kangalın aynı şey olmayabileceği anlamına geliyor. → dayanak/not: WLGD
176. [DK04] Aynı Türk makalesi, kangalın ülkenin gen kaynağı olduğunu ve ayrıntılı bilimsel çalışma gerektirdiğini söylüyor. → https://dergipark.org.tr/en/download/article-file/1118937 → "Kangal köpeği Türkiye'nin gen kaynağı olması nedeniyle de üzerinde detaylı ve bilimsel çalışmaların yapılmasını zorunlu kılmaktadır." — açıldı
177. [G] Yani bilimin cevabı basit bir evet ya da hayır değil.
178. [BG] Köpeğe, sürüye ve çobana göre değişiyor. → dayanak/not: EK17 + UNOP
179. [G] Şimdi dürüst olalım: bilmediklerimizin listesi uzun.
180. [OWN] Çivili tasmanın ne kadar koruduğunu bilmiyoruz. → dayanak/not: arama: ölçüm bulunamadı
181. [OWN] Tek kurtla tek kangalın kimin kazanacağını bilmiyoruz. → dayanak/not: arama: ölçüm bulunamadı
182. [OWN] Türkiye'de kurdun av başarısını ölçen bir çalışmaya rastlamadık. → dayanak/not: arama: ölçüm bulunamadı
183. [OWN] Köpeğin kurt zararını ne kadar azalttığına dair sağlam bir sayı da bulamadık. → dayanak/not: DK04 (oransal bilgi yok, 2004) + EK17 (kanıt sınırlı)
184. [BG] O yüzden 'kangal kurdu yener' sözü bilimsel değil, bir köy cümlesi. → dayanak/not: yukarıdaki dört cümle
185. [BG] Ama köy cümlesi boş da değil; içinde uzun bir çobanlık deneyimi var. → dayanak/not: DK04: Hitit dönemine uzanan köken; kurt yıkma geleneği

### Bölüm 7: Gerçek bir karşılaşmada ne olur?

186. [G] Peki gerçekten karşılaşırlarsa ne olur?
187. [UNOP] Önce bir not: hayvanları birbiriyle dövüştürmek Türkiye'de yasak ve yaptırımı var. → (bağlantı yok) → "5199 Hayvanları Koruma Kanunu m.11/2 'Hayvanları başka bir canlı hayvanla dövüştürmek yasaktır.' (Anayasa Mahkemesi 2022/36 kararı alıntısı, arama özetinden; metin açılamadı)" — AÇILMADI, özetten
188. [G] Bu video bir dövüş hikâyesi değil; bir koruma hikâyesi.
189. [OWN] Tek kurtla tek kangalı karşılaştıran güvenilir bir ölçüm bulamadık. → dayanak/not: Arama yapıldı; bu karşılaştırmayı ölçen çalışma çıkmadı
190. [OWN] Isırma kuvveti diye dolaşan rakamların da güvenilir bir ölçümüne ulaşamadık; o yüzden kullanmıyoruz. → dayanak/not: Arama yapıldı; güvenilir ölçüm çıkmadı, rakam kullanılmadı
191. [WGW] Bildiğimiz şu: kurt köpeği bazen öldürebiliyor. → https://en.wikipedia.org/wiki/Gray_wolf → "Shepherd dogs are sometimes killed by wolves." — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
192. [WLGD] Sürü köpeklerinin yırtıcılarla ölümüne çarpıştığı da biliniyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "LGDs have been known to fight to the death with predators" — açıldı
193. [WLGD] Ama aynı kaynak, tuzak ve zehrin tersine köpeklerin yırtıcıyı nadiren öldürdüğünü yazıyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "Unlike trapping and poisoning, LGDs seldom kill predators." — açıldı
194. [G] Sayılar da sonucu etkiliyor.
195. [WGW] İnsan baskısı olan yerlerde kurtlar genellikle çift ya da küçük sürü hâlinde yaşıyor. → https://en.wikipedia.org/wiki/Gray_wolf → "wolves usually live in pairs or in small packs in areas with high human persecution" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
196. [WGW] Büyük köpek gruplarının karşısında dezavantajlı kalıyorlar. → https://en.wikipedia.org/wiki/Gray_wolf → "giving them a disadvantage when facing large groups of dogs" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
197. [BG] Yaralanan bir sürü köpeği için en doğru adres veteriner hekim. → dayanak/not: kanalın önerisi
198. [G] Karşılaşmalar seni de ilgilendirebilir; çünkü merada yürürken sürü köpeğiyle karşılaşabilirsin.
199. [BG] Bize göre köpek sana doğru gelirse dur, sakin kal ve bağırma. → dayanak/not: kanalın önerisi (kaynak açılamadı)
200. [BG] Koşma, el kol sallayıp tehdit etme; çobanı ara. → dayanak/not: kanalın önerisi (kaynak açılamadı)
201. [BG] Köpek yatışmazsa geldiğin yoldan geri dön. → dayanak/not: kanalın önerisi (kaynak açılamadı)
202. [WHO] Isırık olursa yarayı en az on beş dakika sabun ve suyla yıka. → https://www.who.int/news-room/fact-sheets/detail/rabies → "they should immediately and always wash the wound with water and soap for at least 15 minutes and seek medical attention" — açıldı
203. [WHO] Sonra hemen sağlık kuruluşuna git; kuduz konusunda kararı doktor verir. → https://www.who.int/news-room/fact-sheets/detail/rabies → "wash the wound with water and soap for at least 15 minutes and seek medical attention" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
204. [G] Kurt insandan korkar mı?
205. [WGW] Vikipedi'ye göre kurdun insana tepkisi büyük ölçüde geçmiş deneyimine bağlı. → https://en.wikipedia.org/wiki/Gray_wolf → "How wolves react to humans depends largely on their prior experience with people" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
206. [WGW] İnsanla olumsuz bir deneyimi olmayan ya da yemle alıştırılan kurtlar az korku gösterebiliyor. → https://en.wikipedia.org/wiki/Gray_wolf → "wolves lacking any negative experience of humans, or which are food-conditioned, may show little fear of people" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
207. [WGW] Saldırgan davranışlardan önce çoğu zaman uzun bir alışma dönemi yaşanıyor; kurt insandan korkmayı bırakıyor. → https://en.wikipedia.org/wiki/Gray_wolf → "Predatory attacks may be preceded by a long period of habituation, in which wolves gradually lose their fear of humans" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
208. [BG] Bize göre bu yüzden kurda yem vermemek, çöpü ve hayvan artığını açıkta bırakmamak önemli. → dayanak/not: WGW (food-conditioned) + OD24 (çöplüklere inme)
209. [G] Kurdu uzaktan gördüysen yaklaşma ve hayvana yem verme.
210. [OD24] Çakal ve kurt yavruları sık karıştırılıyor; bulduğun yavruya dokunma. → https://dergipark.org.tr/en/download/article-file/3648792 → "iki taksonun gençleri sıklıkla karıştırılmaktadır" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
211. [G] Karar için bölgendeki Doğa Koruma ve Milli Parklar şube müdürlüğüne danış.

### Bölüm 8: Kurt neden korunmalı?

212. [G] Kangal çobanın dostuysa kurt düşman mı?
213. [G] Burada yanlış tanınan komşuları anlatıyoruz; kangal da kurt da yanlış tanınıyor.
214. [G] Biri yenilmez bir dövüşçü, öteki acımasız bir canavar sanılıyor.
215. [G] İkisi de gerçekte daha karmaşık.
216. [G] Çoban için kayıp gerçek.
217. [WGW] Vikipedi, hayvancılık zararını kurt avının başlıca nedenlerinden biri olarak gösteriyor. → https://en.wikipedia.org/wiki/Gray_wolf → "Livestock depredation has been one of the primary reasons for hunting wolves." — açıldı
218. [WGW] Vikipedi'ye göre kayıpların çoğu yaz otlatma döneminde yaşanıyor. → https://en.wikipedia.org/wiki/Gray_wolf → "The majority of losses occur during the summer grazing period" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
219. [WGW] Vikipedi'ye göre Avrasya'nın bazı yerlerinde kurt toplulukları ağırlıklı olarak çiftlik hayvanı ve çöple geçiniyor. → https://en.wikipedia.org/wiki/Gray_wolf → "In some areas of Eurasia, many wolf populations subsist largely on livestock and garbage, due to lack of wild prey" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
220. [BG] Nallıhan'daki tablo her yerde aynı değil. → dayanak/not: PJ19 + WGW
221. [G] Kurt da doğanın dışında bırakılacak bir hayvan değil.
222. [OD24] Bir derlemeye göre gri kurt Türkiye'de koruma altında ve avı ülke genelinde yasak. → https://dergipark.org.tr/en/download/article-file/3648792 → "C. lupus, Bern Sözleşmesi kapsamında Avrupa’da olduğu gibi Türkiye’de de koruma altında olup, avı ülke genelinde yasaklanmış büyük memeli türleri arasındadır" — açıldı (alıntı kaynakta birebir; arşiv: kaynaklar/ klasörü)
223. [G] Yasal düzenlemeler değişebilir; güncel durum için bölgendeki Doğa Koruma ve Milli Parklar şube müdürlüğüne danış.
224. [G] Kurt neden koruma altında?
225. [OD24] Kurt, ekosistemde besin zincirinin en tepesinde yer alıyor. → https://dergipark.org.tr/en/download/article-file/3648792 → "bulunduğu ekosistemde besin piramidinin en üst seviyesinde yer almakta" — açıldı
226. [OD24] Derlemeye göre omurgalı hayvanların sayısını normal düzeyde tutmakta önemli bir tür. → https://dergipark.org.tr/en/download/article-file/3648792 → "ekosistemlerin sağlığı için omurgalı popülasyonlarını normal seviyelerde tutmakta oldukça önemli türlerdendir" — açıldı
227. [OD24] Aynı yazarlar kurdu 'şemsiye tür' sayıyor: onu korumak, onunla yaşayan doğayı korumak demek. → https://dergipark.org.tr/en/download/article-file/3648792 → "şemsiye gösterge tür olarak değerlendirilen gri kurdun başarılı bir şekilde korunması tüm ekosistemin korunması için gereklidir" — açıldı
228. [OD24] Kurdun Anadolu'nun batısından silindiği biliniyordu. → https://dergipark.org.tr/en/download/article-file/3648792 → "türün Anadolu'daki tarihsel yayılışının batı bölümünden neslinin tükendiği biliniyordu" — açıldı
229. [OD24] Araştırmacılar bu kurtların Batı Anadolu'ya yeniden yerleşmesinde önemli olabileceğini yazıyor. → https://dergipark.org.tr/en/download/article-file/3648792 → "bu bireylerin kurdun Batı Anadolu'ya yeniden yerleşmesinde çok önemli olabileceği bildirilmiştir" — açıldı
230. [OD24] Türkiye'deki kurtlar yüksek genetik çeşitlilik gösteriyor. → https://dergipark.org.tr/en/download/article-file/3648792 → "Türkiye’de kurdun yüksek genetik varyasyon gösterdiğini ortaya koymuştur" — açıldı
231. [OD24] Anadolu kurtlarının Kafkasya ve Doğu Avrupa kurtlarıyla gen akışı yaşadığı düşünülüyor. → https://dergipark.org.tr/en/download/article-file/3648792 → "Kafkas ve Doğu Avrupa kurt popülasyonları ile mevcut ve/veya geçmiş gen akışını önermiştir" — açıldı
232. [OD24] Yine de Türkiye'de kurtla ilgili genetik çalışmalar az ve çoğu yerel. → https://dergipark.org.tr/en/download/article-file/3648792 → "Türkiye'de gri kurtlarla ilgili morfolojik/genetik çalışmalar az ve genellikle bölgeseldir" — açıldı
233. [OD24] Derleme, türün bugünkü ve gelecekteki durumunu izlemek için bilginin yetersiz kaldığını söylüyor. → https://dergipark.org.tr/en/download/article-file/3648792 → "hâlâ türe ait biyoekolojik ve genetik bilgilerin çok sınırlı olduğu ve türün bugünkü ve gelecekteki durumunu göstermede ve izlemede yetersiz kaldığı belirlenmiştir" — açıldı
234. [OD24] Yine de yaşam alanı kaybı ve azalan av kurtlara baskı yapıyor. → https://dergipark.org.tr/en/download/article-file/3648792 → "habitat parçalanması, habitat kaybı, azalan av kaynakları gibi faktörlere bağlı olarak yaşam alanlarının sınırlandığı" — açıldı
235. [OD24] Serbest dolaşan köpeklerle melezleşme de kurtların genetik bütünlüğünü tehdit edebiliyor. → https://dergipark.org.tr/en/download/article-file/3648792 → "çakal ve serbest dolaşan köpekler ... introgresyonlar (hibritleşmeler) kurtların genetik bütünlüğünü tehdit eder niteliktedir" — açıldı
236. [G] Bize göre çözüm kurdu ortadan kaldırmak değil; çobanı da kurdu da hesaba katmak.
237. [WLGD] Köpekler bu yüzden değerli: tuzak ve zehrin tersine yırtıcıyı nadiren öldürüyorlar. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "Unlike trapping and poisoning, LGDs seldom kill predators." — açıldı
238. [BG] Ama tek başlarına yetmeyebilir; kanıt sınırlı, ağıl ve çoban da gerekiyor. → dayanak/not: EK17 + PJ19
239. [G] Başa dönelim: gece yarısı, çitin kenarında kim kazanır?
240. [WLGD] Vikipedi'ye göre çoğu durumda saldırı, köpeğin gözdağıyla önleniyor; yani çoğu zaman kimse dövüşmeden kazanıyor. → https://en.wikipedia.org/wiki/Livestock_guardian_dog → "in most cases, predator attacks are prevented by a display of aggressiveness" — açıldı
241. [BG] Dövüşe varırsa da sonucu belirleyen tek şey güç değil: sayı, hazırlık, çoban ve yaban av da hesaba giriyor. → dayanak/not: yukarıdaki bölümler

### Bölüm 9: Komşunu tanı

242. [G] Özetle: üç yolun ikisi çoğu zaman kapalı; üçüncüsü açık kalıyor.
243. [G] Haritada üç ok vardı: ağıl, açık mera ve kopan hayvan.
244. [G] Kangal bir dövüşçü değil, bir bekçi.
245. [OWN] Çivili tasma boynu korumaya çalışıyor; ne kadar koruduğunu ölçen bir çalışma bulamadık. → dayanak/not: bkz. 1. yol
246. [G] Kurt, çoğu avı başarısız olan ve Ankara'daki çalışmada kışın en çok yaban domuzu yiyen bir avcı.
247. [G] Bilim köpeğin işe yarayabildiğine işaret ediyor; ama kanıt sınırlı.
248. [G] Kangal yenilmez değil, kurt da bir canavar değil.
249. [G] Sen sürü köpeğiyle kurt karşılaşmasını çobanlardan dinledin mi, senin oralarda kangala ve kurda ne derler? Yorumlara yaz.
250. [G] Avludaki Komşular'da, evinin çevresindeki yanlış tanınan komşuları anlatmaya devam edeceğiz.
251. [G] Sıradaki komşuyu yorumlarda sen seç.
252. [G] Komşunu tanı.
