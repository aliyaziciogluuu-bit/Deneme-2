---
name: yayin-oncesi-denetim
description: Hukuk ve güvenlik departmanı: yayından önce videoyu ve yükleme metnini denetler — YouTube 'değiştirilmiş/yapay içerik' bildirimi, müzik ve görsel telifi (Content ID), gelir politikasındaki 'özgün olmayan/tekrarlayan içerik' riski, yanıltıcı başlık, çocuklara yönelik içerik ayarı, kanal kırmızı çizgileri ve güvenlik (tehlikeli tavsiye). "Yayın öncesi kontrol", "denetle", "telif", "yayınlayabilir miyim" dendiğinde kullan. Argüman: video klasörü yolu.
---

# Yayın öncesi denetim

Kontrol listesi (her madde GEÇTİ / DÜZELT / SOR):
1. **Yapay içerik bildirimi**: Gerçekçi görünen yapay kişi, yer ya da olay varsa Studio'da "Değiştirilmiş veya yapay içerik" kutusu işaretlenmeli. Belirgin çizgi film/3D animasyon genellikle gerekmez; şüphede işaretle.
2. **Telif**: Müzik ve ses efektlerinin kaynağı ve lisansı kayıtlı mı (Pixabay, Freesound lisansı, kendi üretim)? CC-BY ise açıklamada atıf var mı? Rakip görüntüsü/sesi yok.
3. **Özgünlük / tekrar**: Aynı görsel farklı süreyle yeniden yüklenmiyor mu, şablon dışında her videoda yeni anlatım/değer var mı (YPP 'özgün olmayan içerik' kuralı)?
4. **Başlık–içerik uyumu**: Başlık ve kapak videoda karşılanıyor mu; yalan vaat yok.
5. **Bilgi doğruluğu**: Kanalın bilgi kontrolü onayı var mı (yoksa yayın yok).
6. **Güvenlik**: Tehlikeli tavsiye yok (Evdeki Makine: tamir tarifi yok, "yetkili servis" notu; Avlu: hayvana dokunma/öldürme teşviki yok).
7. **Kırmızı çizgiler** (ortak bağlam) ve kanallar arası tanıtım yok.
8. **Ayarlar**: "Çocuklar için yapılmadı" (aksi kararlaştırılmadıysa), dil, kategori, sabit yorum metni hazır.

Çıktı: tablo + DÜZELT maddeleri için somut öneri. Bu skill dosya değiştirmez; düzeltmeyi kanal oturumu yapar.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
