---
name: deney-defteri
description: Kanallarda yapılan her denemeyi tek defterde tutar: hipotez, değişken, ölçüt, başlangıç ve karar tarihi, sonuç ve karar (kurala dönüştür / bırak / tekrar et). Yeni deney açar, karar tarihi gelenleri Windsor verisiyle sonuçlandırır. "Deney", "test sonucu", "hangisi tuttu", "deney aç" dendiğinde kullan. Argüman: 'aç <kanal> <hipotez>', 'sonuçlandır', ya da boş (listeyi göster).
---

# Deney defteri

Dosya: `raporlar/deney-defteri.md` (depo kökü). Yoksa oluştur. Her deney bir satır + altında not bloğu:

| No | Kanal | Hipotez | Değişken (A vs B) | Ölçüt | Başlangıç | Karar tarihi | Durum | Sonuç | Karar |
|---|---|---|---|---|---|---|---|---|---|

Bilinen başlangıç deneyleri (yoksa ekle):
- DW: 12 sn döngü Short (1 Oca) vs 48 sn Short (30 Ara) → ortalama izlenme oranı ve izlenme, karar ~15 Oca.
- DW: mevcut 1 saatlik vs 8 saatlik videolar → izlenme süresi/izlenme, karar 23 Ara.
- Avlu: liste formatı 2 video vs kanal Shorts medyanı → 7 günlük izlenme ve abone, karar her videodan 7 gün sonra.
- Tüm kanallar: patlama sırları uygulanan videolar vs önceki 10 video medyanı → izlenme oranı ve izlenme.

**Kurallar**
1. Tek değişken: aynı anda iki şey değişirse sonuç "belirsiz" yazılır.
2. Ölçüt baştan yazılır; sonradan değiştirilmez. Reklam izlenmesi hariç.
3. Küçük örnek uyarısı: 1 videoya 1 video kıyası "işaret"tir, "kanıt" değil; kurala dönüşmek için en az 3 tekrar ya da çok büyük fark (≥2 kat).
4. Sonuçlandırma: Windsor verisini çek, A ve B'yi yan yana yaz, kararı öner. Kurala dönüştürme kararı kanal sahibinindir; kabul edilirse kanal oturumu kendi kural dosyasına işler.
5. Commit + push (çalışma dalına), kullanıcıya kısa özet.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
