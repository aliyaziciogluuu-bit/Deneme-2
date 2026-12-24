---
name: avlu-veri-okuma
description: Avludaki Komşular kanal sahibinin gönderdiği YouTube Studio, TikTok ve Instagram ekran görüntülerini okuyup tek biçimde kaydeder, önceki videolarla karşılaştırır ve "ne tuttu, ne tutmadı, sırada ne var" sonucunu çıkarır. Kanal sahibi ekran görüntüsü gönderdiğinde, "nasıl durum", "kaç izlenme", "tuttu mu", "analiz et" dediğinde kullan.
---

# Avludaki Komşular – veri okuma

Kanal sahibi Türkçe, teknik değil, sonuçları merak ediyor ve emek/bütçe karşılığını görmek istiyor. Dürüst ol: kötü sonucu yumuşatma, iyi sonucu abartma. Tek ölçümden kesin karar verme; karar 24 saat (Shorts) ya da 7 gün (uzun) verisiyle.

## Akış
1. **Oku:** her görüntüden video adı, platform, yayından geçen süre, görüntüleme, beğeni, yorum, (YouTube) ortalama izleme yüzdesi / "izlemeye devam" oranı, sıra (x/10), takipçi/abone.
2. **Kaydet:** `hayvan-kanali/kanal/veri/durum_<YYYY-AA-GG>_<SSDD>.md` (aynı gün yeni ölçüm gelirse aynı dosyaya "## SS:DD güncelleme" ekle). Biçim:
   ```
   ## YouTube | ## TikTok | ## Instagram
   - <video> (<tarz>, <kapak>): <süre>'de <görüntüleme>, <oran>, <beğeni>; <not>
   ## Okuma
   - <karşılaştırma ve sonuç, 2–4 madde>
   ```
   Sosyal paylaşım sayıları ayrıca `kanal/sosyal_plan.md`'ye tek satır. Kaydet ve gönder (commit + push).
3. **Karşılaştır:** aynı platformda aynı süredeki önceki videolarla (aşağıdaki kıyas tablosu). "Son 10 içerikte sıra" YouTube'un kendi kıyasıdır, kullan.
4. **Sonuç yaz (kanal sahibine):** en fazla 3 kısa bölüm: sayılar → ne anlama geliyor → sıradaki adım (ne zaman hangi veriyi göndermeli). Rakamı yorumla (ör. "%66 = 30 sn'nin üçte ikisi izleniyor, Shorts için iyi").
5. **Sistemi güncelle:** kalıcı bir ders çıktıysa (ör. bir değişken üç videoda aynı sonucu verdi) `.claude/skills/avludaki-komsular-yeni-video/references/zack_tarzi.md` "ZORUNLU KURALLAR" ya da `dersler.md`'ye ekle. Tek videodan kural çıkarma.

## Okuma kuralları
- YouTube Shorts: ilk 5 saatin hızı ve izlemeye devam oranı YANILTICI (dil–direk ve hapşırık ilk saatlerde kötü görünüp 14–24. saatten sonra ikinci itişle 1.000+ aldı); hüküm 24 sa ve 72 sa okumasıyla. İzlemeye devam %60+ geniş dağıtımı açıyor.
- YouTube Shorts: ilk saatlerde 500+ ve ortalama izleme %60+ iyi; %50 altı kanca/tempo sorunu → `avlu-analist` ile cümle bazında düşüş ara.
- Uzun videolar organik olarak ≈0 başlıyor (karga 18 saatte 8): uzun video verisini Shorts ile kıyaslama.
- TikTok yeni hesap: ilk 24 saatte 300–400 normal başlangıç; kopma = 1.000+.
- Instagram: 100–160 taban; 1.000+ kopma (şimdiye kadar yalnız şok/parazit konusu).
- Ücretli tanıtım izlenmesi para kazanma şartına sayılmaz (27 Kas kararı: Aralık'ta tanıtım yok).
- Kanal sahibinin telefon/hesap bilgileri ekran görüntüsünde görünse bile kayda geçmez.

## Kıyas tablosu (güncel tut; en iyi sonuçlar)
| Platform | Video | Süre | Sonuç |
|---|---|---|---|
| YouTube | Köpek Melo (kimsesiz köpek, uzatılan el + yemek) | 47 sa | 9,3 B, %76,0, +66 abone |
| YouTube | Kedi Melo (hikâye: anne + yavrular + kapı) | 2 gün | 11,8 B, %70,9, +198 abone (kanal rekoru; 3. itişte saatte ~400) |
| YouTube | Boz ayı Shorts (uzun videodan, 16 Ara) | 26 sa | 2,1 B, +3 abone, kanal Shorts ortalamasının 3,3 katı |
| YouTube | Melo kurt m1b (gerçek görüntü, kadın ses) | 7 sa | 1,1 B, +5 abone, 4,2 kat |
| YouTube | **Kedi Melo "Donmak üzere olan yavrularını…" (gerçek görüntü, Melo hikâyesi)** | 19 sa 52 dk | **3,3 B**, ort. %66,1, 292 beğeni, +38 abone (kanal rekoru; 5 sa'te 126 iken gece ikinci itiş) |
| YouTube | Hapşırık (Zack + Beluga açılışı) | 33 sa | 1,7 B, izlemeye devam %59,1 (1 günde 1,3 B; 84 dk'da yalnız 31!) |
| YouTube | Dil–direk (Zack) | ~2 gün | 1,5 B, ort. %77,2, izlemeye devam %71,3 (kanal rekoru) |
| YouTube | Kedi dili (Zack, yazılı kapak) | 3 sa 16 dk | 1,1 B, %66,4, 1/10 |
| YouTube | Kırlangıç yuvasını bozarsan (eski tarz) | 9 sa 27 dk | 987, %49,8 |
| YouTube | Karga Seni Hatırlar mı? | 4 sa 40 dk | 909 |
| YouTube | Sivrisinek Seni Karanlıkta… | 21 sa 39 dk | 829 (önceki ölçüm 761, %69,2) |
| YouTube uzun | Boz ayı (18:47, A/B/C kapak) | 6 sa | 274, 17,1 sa izlenme, ort. 4:35, TO %2,6, %98 önerilen+göz atma (uzun video rekoru) |
| Instagram | Salyangoz göz sapı parazit | ~1 gün | 1.278 |
| TikTok | Çikolata (Zack, kanca) | ~1 gün | 397 |

Ayrıntılı geçmiş: `hayvan-kanali/kanal/veri/`, `kanal/sosyal_plan.md`, `kanal/ilerleme.md`.

## Ek kurallar (22.12.2026 23:06)
Avlu için ayrıca oku: `.claude/skills/avludaki-komsular-yeni-video/references/dis_rehberler.md` (kanca B, tempo C, başlık D, Instagram açıklaması E, yorum F, outlier G bölümleri). Kanal kararlarıyla çelişen öneriler orada ayrıca listeli; onları uygulama.
