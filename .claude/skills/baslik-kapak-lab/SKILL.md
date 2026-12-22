---
name: baslik-kapak-lab
description: Paketleme stüdyosu: bir video için 10 başlık + 3 kapak/ilk kare fikri üretir; yazar–eleştirmen–puanlayıcı rolleriyle HM testi ve (isteğe bağlı) vidIQ başlık puanıyla eler, YouTube 'Test & Compare' A/B planı çıkarır. "Başlık bul", "kapak fikri", "paketle", "A/B testi" dendiğinde kullan. Argüman: kanal + video konusu/senaryo yolu.
---

# Başlık ve kapak laboratuvarı

Üç rol sırayla çalışır (gerekirse ayrı alt ajan):
1. **Yazar**: 10 başlık. Kalıplar: "X yaparsan ne olur?", tezat ("Sevimli ama…"), uyarı ("Sakın …"), sen/ben ("Evindeki …"), liste ("… 3 sırrı"). Shorts ≤ 50 karakter, tek emoji serbest. Tür adı/teknik terim yok.
2. **Eleştirmen**: Her başlığı HM'nin 5 sorusuyla puanlar; yanıltıcı/clickbait-yalan, kırmızı çizgi ya da kanalın üslubuna aykırı olanı eler. Başlık videonun ilk 3 saniyesinde gerçekten karşılanmalı.
3. **Puanlayıcı**: En iyi 3'ü seçer. Kullanıcı onaylarsa vidIQ `vidiq_score_title` ile puanlat (kredi harcar).

Kapak / ilk kare: 3 fikir; her biri tek sahne, en fazla 3 kelime büyük yazı, sonucu ya da tehlikeyi gösterir, başlığı tekrar etmez, tamamlar. Shorts için kapak = ilk kare.

A/B planı (uzun videolar): YouTube Studio > Test & Compare ile en fazla 3 başlık/küçük resim; karar ölçütü izlenme süresi payı; en az 7 gün bekle.

Çıktı: tablo (başlık, HM puanı, not) + 3 kapak fikri + A/B önerisi. Kanal oturumundaysan `KANAL/kanal/` altındaki paketleme dosyasına ekle.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.

## Ek kurallar (22.12.2026 23:06)
Avlu için ayrıca oku: `.claude/skills/avludaki-komsular-yeni-video/references/dis_rehberler.md` (kanca B, tempo C, başlık D, Instagram açıklaması E, yorum F, outlier G bölümleri). Kanal kararlarıyla çelişen öneriler orada ayrıca listeli; onları uygulama.
