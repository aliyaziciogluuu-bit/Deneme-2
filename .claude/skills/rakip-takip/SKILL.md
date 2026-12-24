---
name: rakip-takip
description: Dört kanalın (Avludaki Komşular, Zaman Kapsülü, Evdeki Makine, Dream Window) rakiplerini tarar — abone, Shorts/uzun video medyanı, kendi medyanının 3 katını geçen "patlayan" videolar ve önceki taramadan beri en hızlı büyüyenler. Patlamaların ortak sırlarını çıkarır, kanal başına "ne öğrendik" listesi yazar. "Rakipleri tara", "rakip raporu", "kim patladı", "rakip ekle/çıkar" dendiğinde kullan. İsteğe bağlı argüman: kanal adı (yalnız o kanalın rakipleri) ya da "ekle @handle kanal" / "çıkar @handle".
---

# Rakip takip

Araç: `rakip-takip/` klasörü (depo kökünden).
- `rakipler.json`: kanal → dil + rakip handle listesi.
- `takip.py`: YouTube'un herkese açık kanal sayfalarını çeker, `veri/TARİH.json` ve `rapor/TARİH.md` yazar.
- Yalnız `www.youtube.com` erişimi gerekir. Video indirme yoktur (googlevideo.com kapalı).

## Adımlar

1. `git pull` (çalışma dalında), sonra `cd rakip-takip && python3 takip.py`.
   - Aynı gün zaten bir `veri/BUGÜN.json` varsa ve kullanıcı açıkça istemediyse yeniden çalıştırma (aynı günün görüntüsünü ezer); mevcut raporu kullan.
   - Bir handle hata verirse büyük/küçük harfini dene (ör. `@CozyDreamWindow`), düzelince `rakipler.json`'u güncelle.
2. `rapor/BUGÜN.md`'yi oku. Her kanal için:
   - **Patlayanlar**: kendi türünün (Short/uzun) medyanının ≥3 katı olan videolar.
   - **Büyüyenler**: önceki görüntüden beri en çok izlenme kazananlar, abone değişimi, yeni video sayısı.
3. Patlayanların ortak noktasını çıkar ve şu kalıplarla eşleştir:
   - Konu: "Ne olur?" + büyük tehlike/ölçek, ünlü/herkesin bildiği şey, en temel gündelik nesne, duygu/liste, çatışma/hayatta kalma, mevsim/gündem.
   - Paketleme: başlıkta tezat ya da efsane, ilk karede sonuç.
   - "Herkes Merak Eder mi?" testi (5 soru × 0–2): sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma. Kanal sahibinin eşiği ≥9.
4. Kanal başına en fazla 3 somut ders yaz (örnek video + izlenme + neden işe yaradı + bizim kanala uyarlanmış konu önerisi ve HM puanı).
5. `veri/` ve `rapor/` dosyalarını commit et ve push et (çalışma dalına).
6. Kullanıcıya Türkçe, kısa özet ver. Kanal oturumlarına iletmeyi kullanıcı isterse ilet.

## Rakip ekleme / çıkarma

`rakipler.json`'daki ilgili kanalın `rakipler` listesine handle ekle ya da çıkar, kanal sayfasının açıldığını tek bir taramayla doğrula, commit et.

## Kurallar

- Kanal kırmızı çizgileri öneride de geçerli: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması ve gerçek ünlü yok; Evdeki Makine'de gaz/elektrik tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok.
- Rakibin içeriği kopyalanmaz; yalnız kalıp ve teknik uyarlanır.
- Sayılar YouTube'un yuvarladığı değerlerdir; reklamla şişmiş izlenmeleri "konu tuttu" diye yorumlama.
- Video içini izlemek (vidIQ, 10–25 kredi) harcama sayılır: kullanıcıya sormadan yapma.
- Hiçbir kişisel veri dış servise gönderilmez.

## Ek kurallar (22.12.2026 23:06)
Avlu için ayrıca oku: `.claude/skills/avludaki-komsular-yeni-video/references/dis_rehberler.md` (kanca B, tempo C, başlık D, Instagram açıklaması E, yorum F, outlier G bölümleri). Kanal kararlarıyla çelişen öneriler orada ayrıca listeli; onları uygulama.
