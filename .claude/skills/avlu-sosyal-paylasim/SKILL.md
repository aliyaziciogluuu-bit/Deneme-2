---
name: avlu-sosyal-paylasim
description: Avludaki Komşular Shorts'larını TikTok ve Instagram'da paylaşmak için paket hazırlar — açıklama, etiketler, kapak saniyesi, paylaşım saati, sabit yorum ve paylaşım sonrası takip. Kanal sahibi "TikTok/Instagram açıklaması", "açıklama yaz", "video ve açıklama at", "paylaşacağım", "sosyalde paylaş" dediğinde ya da bir Shorts teslim edildiğinde kullan.
---

# Avludaki Komşular – TikTok ve Instagram paylaşımı

Kanal sahibi Türkçe konuşur ve teknik değildir: her zaman Türkçe, kısa ve net yaz. TikTok ve Instagram hesaplarını kanal sahibi elle yönetir (anonim hesaplar; vidIQ/Windsor bağlantısı istemedi — bağlamayı önerme). Paylaşımı Claude yapmaz; paketi hazırlar, dosyayı gönderir, sonrasını takip eder.

## Akış
1. **Paket:** `cd hayvan-kanali && python3 sosyal_paket.py deneme-3d/<klasör>` → `<klasör>/sosyal.txt` (taslak).
2. **Elden geçir** (araç taslak üretir, son metni Claude yazar):
   - TikTok: 1 kanca cümlesi (başlık) + en çarpıcı 1 bilgi + tek kısa güvenlik cümlesi + paylaşma çağrısı + 6–8 etiket. Latince ad, parantez ve uzun açıklama yok; ~300 karakteri geçme.
   - Instagram: başlık, boş satır, 2–3 kısa cümle bilgi, güvenlik cümlesi, yorum sorusu ("Yorumlara yaz 👇"), paylaşma çağrısı, 6–8 etiket.
   - Her iddia senaryodaki onaylı metinden gelir; yeni bilgi ekleme (bilgi kontrolünden geçmemiş olur).
3. **Gönder:** `SendUserFile` ile `video.mp4` (kapak yazılı sürüm) + açıklamaları mesajda kod alıntısı olarak ver (telefondan kopyalanır).
4. **Kaydet:** `hayvan-kanali/kanal/sosyal_plan.md` sonuna tarih-saat, video, platformlar satırı. Kaydet ve gönder (commit + push).
5. **Takip:** paylaşımdan ~1 saat ve 24 saat sonra kanal sahibinden profil ekran görüntüsü iste; `avlu-veri-okuma` becerisiyle kaydet.

## Sabit kurallar
- **Kapak:** videonun ilk saniyesi (kanca yazısı görünsün). Yazısız kapak kullanılmaz (1 Ara verisi: yazısız Zack kedi IG 120, yazılı parazit 1.276).
- **Müzik:** şarkı eklenmez; videonun kendi müziği ve olay sesleri var (telif riski yok).
- **Saat:** akşam 19.00–21.00. Aynı akşam iki Zack Shorts paylaşılmaz (birbirinin dağıtımını keser). Gece 23.00 sonrası paylaşım düşük başlar (çikolata ilk saat TikTok 33).
- **Sıra:** YouTube'dan önce ya da aynı gün TikTok/IG'de yayınlamak serbest; YouTube planlı videolara dokunulmaz ("Şimdi yayınla" yok).
- **Güvenlik dili:** tek kısa cümle; kurum adı yalnız genel ("veteriner hekim", "hekim", "sağlık kuruluşu", yaban hayvanı için "bölgendeki Doğa Koruma ve Milli Parklar şube müdürlüğü"). Telefon numarası, bakanlık adı ve zehir danışma merkezi adı yazılmaz (araç bunları yakalayıp durur).
- **Kişisel bilgi:** kanal sahibinin adı, e-postası, telefonu hiçbir metne girmez.

## Testler (2 Ara onayı)
- **TikTok düşük sesli trend sesi (fikir 19):** TikTok'ta paylaşırken uygulamanın kendi kütüphanesinden popüler bir ses eklenir, ses düzeyi en düşüğe (≈%1–5) çekilir, orijinal ses %100 kalır. Yalnız TikTok; YouTube/IG sürümüne girmez. Önce tek videoda dene, aynı haftanın sessiz TikTok'larıyla 24 saatte karşılaştır; `sosyal_plan.md`'ye "trend sesi: evet/hayır" yaz.
- **Instagram etiketle çağrısı (fikir 13):** paylaşma satırı "… sahibi arkadaşını etiketle 👇".

## Etiket havuzu
- Genel TikTok: #hayvanlar #bilgi #keşfet #fyp
- Genel Instagram: #hayvanbilgisi #reels #keşfet
- Konu etiketleri senaryo açıklamasının etiket satırından gelir (#köpek, #kalpkurdu, #kene…). #shorts ve #avludakikomşular TikTok/IG'de kullanılmaz.

## Veriden öğrenilenler (güncel tut)
- Instagram'da kazanan: şok/iğrenç gizli gerçek + büyük kapak yazısı (salyangoz parazit 1.278). Görüntü tarzı tek başına yetmez (Zack kedi dili IG 120).
- TikTok yeni hesapta her videoya benzer başlangıç veriyor (313–397 bandı, 2 Ara); kopma için 24–72 saat bekle.
- YouTube'da Zack görüntüsü + yazılı kapak hızlı açılıyor (kedi dili 3 sa 1,1 B, %66,4).
