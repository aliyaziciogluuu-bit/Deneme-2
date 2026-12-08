---
name: evdeki-makine-yeni-video
description: Evdeki Makine (@evdekimakine, ev aletlerinin içini 3D kesitle anlatan Türkçe yüzsüz YouTube kanalı — kombi, buzdolabı, termos, çamaşır makinesi, klima…) için yeni Shorts ya da uzun video üretir — konu seçimi, senaryo, kaynak ve bağımsız bilgi kontrolü, kesit görselleri, Kling klipler, Puck seslendirme, kurgu, son kontrol, denetçi onayı ve teslim. Kanal sahibi "Evdeki Makine", "EM", "yeni makine videosu", "termos/kombi/buzdolabı videosu", "sıradaki alet" dediğinde ya da evdeki-makine klasöründeki bir videonun düzeltilmesini istediğinde kullan. Avludaki Komşular ve Zaman Kapsülü için KULLANMA.
---

# Evdeki Makine — yeni video

**Önce oku:** `evdeki-makine/DEVAM.md` (bekleyen kararlar), `evdeki-makine/README.md` (kimlik, kırmızı çizgiler, disiplin), `evdeki-makine/kanal/dersler.md` (Avlu + ZK'dan aktarılan dersler), `evdeki-makine/kanal_plani.md` (20 konu, kalıp).
Kanal sahibiyle Türkçe, kısa, sade; teknik değil. Kişisel bilgisini hiçbir dış servise, dosyaya, içeriğe koyma. Para harcayan her iş: önce maliyet, sonra açık "evet/başla", sonra `evdeki-makine/butce.md`.
Avlu ve ZK dosyalarına yazma; ortak betikleri (`hayvan-kanali/*.py`) değiştirmeden kullan.

> **Önce oku:** `evdeki-makine/README.md` → "Strateji ve üretim kuralları (7 Ara 2026)": kısayol yok; bir model → uzun video + 3–5 Shorts; başlık = Türkçe arama cümlesi; sorun videosu kalıbı; "en iyi X" yok; ğ’li anahtar kelime sesli cümlede eş anlamlıyla. Ayrıca 12 (okunurluk: etiket, x-ray, ayrıntılı model) ve 13 (rakip yöntemleri kontrol listesi: ilk kare alet + kabuk açılır, anlatım sırası, uzun 4–8 dk, birincil kaynak, yerel ortam) — her senaryo ve görsel denetimine bu iki kural verilir.

## KESİN KURALLAR (diğer kanalların kanal sahibi kararları, buraya da geçerli)
1. **Denetim:** denetçilere göstermeden hiçbir dosya kanal sahibine "taslak" diye bile gönderilmez; onaylı videoya sonradan yapılan her düzeltme dahil. RET → düzelt → yalnız RET verene yeniden göster. En çok 2 tur; sonra kanal sahibine durumu anlat, kararı ona bırak.
2. **Bilgi ONAY'ı olmadan görsele para yok.**
3. **İlk kare kapısı:** ilk kare = kesitin en çarpıcı anı. Yazısız ilk kare görsel denetçiye "0,5 sn'de ne görüyorsun?"; konuyu söylemiyorsa RET; bu kapı geçmeden klip parası yok. En az 2 ilk kare adayı, 180×320 küçük önizlemeyle karşılaştırılır.
4. **Güvenlik:** gaz/elektrik/su tesisatında kendin-tamir tarifi yok; marka/logo yok (README kırmızı çizgiler).
5. **Politika:** iskelet türü (a süreç / b neden bozulur / c mit–gerçek / d karşılaştırma / e ya olmasaydı) son yayınlanandan farklı; onay dosyasına "Önceki iki videodan farkı:" satırı, yoksa metin editörü RET.

## Ofis (hafif zincir — ilk 4 video)
Patron = ana oturum; kanal sahibiyle yalnız patron konuşur. Avlu ajanları ortak kullanılır; her ajana açıkça yaz: **"Bu iş Evdeki Makine kanalı için; kurallar `evdeki-makine/README.md` ve `evdeki-makine/kanal/dersler.md`. Avlu'ya özel kuralları (hayvan, Karamel, veteriner) uygulama."** + video klasörü + Whisper'lı Python yolu + varsa önceki RET maddeleri.

| İş | Ajan |
|---|---|
| Kaynak sayfalarını açıp arşivleme, `kaynak_eslesme.md` | avlu-kaynak-arsivcisi |
| Bilgi ve güvenlik doğrulama (ONAY/RET) | avlu-bilgi-kontrol |
| Görsel/klip giriş denetimi, ilk kare kapısı, kesit fiziği (KABUL/RET) | avlu-gorsel-denetci |
| Son teknik denetim (kare kare, ses, kapak) | avlu-kalite-kontrol |
| Metin, başlık, açıklama, kapak yazısı, politika satırı | avlu-metin-editoru |
| Okunuş (`ses` alanı) ve ses tanıma farkları | avlu-seslendirme-yonetmeni (uzun videoda) |
Senaryo, istemler ve çekim planını patron yazar (ya da avlu-senarist / avlu-yapimci'ye aynı uyarıyla verir). Küçük işte bütün ofisi çalıştırma; yalnız ilgili denetçi. Ajan türü görünmüyorsa `general-purpose` ajana `.claude/agents/<ad>.md` dosyasını okut. Bekleyen ajan sonucunu uydurma.

## Araçlar
Ortak betikler `hayvan-kanali/` içinde, Python: scratchpad venv (`pip install faster-whisper numpy pillow soundfile`), `HF_HUB_DISABLE_XET=1`. Kanal betikleri `evdeki-makine/araclar/`.

**Klasör yolu:** `hayvan-kanali/evdeki-makine` → `../evdeki-makine/videolar` bağlantısı; `hat.py` `evdeki-makine/` önekini tanır (6 Ara, kanal sahibi izni). Komutlarda yol `evdeki-makine/emN-konu`.
**3D kesit (Blender, 0 $):** `evdeki-makine/araclar/blender/BLENDER.md` — kesit ve mekanizma Blender, atmosfer/el yapay zekâ.

| Adım | Komut (hayvan-kanali/ içinde) | Maliyet |
|---|---|---|
| Görsel | `NANO_MODEL=google/nano-banana-pro NANO_COZ=2K NANO_ORAN=9:16 python nano.py evdeki-makine/emN <ad> "<istem>" [ref_<cihaz>.jpg]` → `adaylar/` (uzun videoda `NANO_ORAN=16:9`) | ≈0,15 $ |
| Düzeltme | aynı görsel referans + "keep exactly…, change only…" (silme işlerinde iyi, ekleme/büyütmede kötü) | ≈0,15 $ |
| Klip | `python klip.py evdeki-makine/emN --onay <ad>` — `gorsel_denetim.txt` "ad: KABUL" ister; bitiş karesi varsayılan = başlangıç; her klip ayrı süreçte; ilk klip kontrol edilmeden diğerleri yok | 0,35 $ / 5 sn |
| Ses | `python seslendir_bulut.py evdeki-makine/emN [--cumle i ...]` → `ses_orijinal/`'e kopyala → gerekirse `atempo` | az |
| Beluga (Shorts) | `python3 ../evdeki-makine/araclar/beluga_bol.py ../evdeki-makine/videolar/emN` → `beluga_ses.py` aynı klasör; ses değişirse ikisini yeniden çalıştır | yok |
| Video | `python3 hat.py uret evdeki-makine/emN` → `python efekt_ekle.py evdeki-makine/emN` → `python son_kontrol.py evdeki-makine/emN` | yok |
| Efekt | `python freesound.py ara "q" --sure 0` / `indir id --klasor sesler/efekt/freesound` (yalnız CC0, KAYNAK.md'ye yaz) | yok |
Uzun işler arka planda, ≥1 saat süre sınırıyla. Kesilirse Replicate'teki son işlere bak; tahmin oluştuysa yeniden ödeme yapma.

## Akış ve kapılar
1. **Konu:** `kanal_plani.md` listesi (mevsim + basitten karmaşığa). Kontrol: tek karede çarpıcı kesit anı var mı? AI doğru çizebilir mi (basit, büyük parça)? ≥2 güvenilir kaynak (üretici rehberi okunur ama gösterilmez; ders kitabı/üniversite/kurum sayfası)? Güvenlik sınırı içinde mi?
2. **Senaryo** (`senaryo.json`): Shorts 6–7 cümle ≤10 kelime; 1. cümle cevabın yarısı (kapağı tekrar etmez), 2. cümle ikinci çarpıcı bilgi ya da "bekle" sözü, "çünkü" tek cümle ve kesitte gösterilir, bir "neden bozulur/tasarruf" cümlesi, gerekirse tek kısa güvenlik cümlesi ("Bu noktada servisi ara."), sonda soru. Rakam yok, "ise" yok, teknik kelimelere `ses` alanı. Alanlar: `kanca` (2 satır ≤10 harf), `aciklama` + yorum sorusu, **`imza`** (Evdeki Makine), `beyan`, `kaynaklar`, Türkçe etiketler, cümle başına `sfx`.
3. **Kaynak arşivi + bilgi kontrolü** (paralel değil, sırayla) → ONAY. Shorts metni ayrıca kontrol edilir.
4. **Görsel istemleri:** her istem aynı stil kartıyla: `Clean 3D product visualization, cutaway view of a generic <device> with semi-transparent shell, color-coded internals (hot = orange glow, cold = blue, water = light blue, air = white mist), seamless dark navy studio backdrop, soft studio light, realistic materials, no brand, no logo, no text, no digits, no labels.` Kadran/ekran/düğmeye nesnenin kendi tarifinde "blank". İnsan yalnız el. İlk onaylı cihaz görseli `ref_<cihaz>.jpg` olur, sonraki her çağrıda verilir.
5. **Görsel denetçi KABUL** (ilk kare kapısı + kesit fiziği + yazı/marka taraması) → **klip** → 0,5 sn kare şeridiyle göz kontrolü, son kare ↔ ilk kare.
6. **Ses + çekim planı** (`cekimler.json`; Shorts'ta cümle başına 2 kadraj, sert kesme) → Beluga → video → efekt → **son kontrol BÜTÜN TESTLER GEÇTİ** → kare sayfasıyla gözle bak (ok/etiket nesneyi örtüyor mu, altyazı ana parçaya biniyor mu).
7. **Denetim:** kalite kontrol + metin editörü paralel → ikisi de ONAY. Kayıt `evdeki-makine/kanal/onaylar/emN-konu.md` (tur, kim, karar, "Önceki iki videodan farkı:").
8. **Teslim:** `grep -c AVLU yukleme.txt` = 0; videoyu `emN_<konu>.mp4` olarak kopyala, `cmp` ile doğrula, kanal sahibine gönder; başlık/açıklama/sabit yorum `yukleme.txt`; AI beyanı Evet; kitle "çocuklar için değil"; yayın tarihi önerisi (kanal sahibi onaylar). Kanal ilk 3–4 hazır videoyla açılır, sonra haftada 2–3 Shorts + ayda 1–2 uzun.
9. **Yayın sonrası:** ilk 5 saat yanıltıcı; 24 ve 72 saatte izlemeye devam, kopuş saniyesi → cümleye eşle → `kanal/veri/`'ye yaz; tek değişken kuralı.
10. Dersleri `kanal/dersler.md`'ye ("Kendi derslerimiz"), harcamayı `butce.md`'ye yaz; `DEVAM.md`'yi güncelle; commit + push (`evdeki-makine` dalı, model adı yok).

## Maliyet (Shorts, tahmin)
6–7 görsel × 2 aday ≈ 1,5–2 $ (nano-pro) · 6–8 Kling klibi ≈ 2–3 $ (bazı çekimler durağan görsel + yakınlaşma) · ses ≈ 0,1 $ → **≈ 4–5 $**. Uzun video ≈ 10–15 $ (çoğu çekim durağan kesit + yakınlaşma; klip yalnız kilit anlarda). Kesin rakam üretimden önce kanal sahibine söylenir.

## Blender ile üretim (em1'den, 6 Ara — varsayılan yol)
- **Ortam (kanal sahibi kararı, 7 Ara):** cihaz evde nerede kullanılıyorsa sahne orası — mutfak aletleri mutfak tezgâhı, çamaşır makinesi banyo, kombi/petek salon ya da balkon, çift cam pencere. Koyu, lacivert tonlu, sade; cihaz öne çıkar. Dış görünüş yapay zekâ 3D (TRELLIS) + iç kesit Blender, ikisi aynı silüetle.
1. **Kaynak önce:** konu seçilince kaynak arşivcisi açılabilen sitelerden (Wikipedia, Explain That Stuff…) alıntıları toplar; senaryo yalnız bulunan alıntılarla yazılır.
2. **Sahne betiği:** `evdeki-makine/araclar/blender/` altında cihaz başına bir betik (örnek `termos_sahne.py`: sahne adına göre kamera, ok, parçacık, renk, açık/kapalı parça). Profil döndürme (270° çeyrek kesit), oklar emisyonlu silindir+koni, sıvı rengi sıcak turuncu / soğuk mavi; çay üstündeki oklar sarı-beyaz. Havada duran parça yok.
3. **Önizleme** 270×480/16 örnek (≈5 sn/sahne) → bak → **son** 1215×2160/80 örnek (≈6–7 sn başka iş yokken ≈4 dk, TTS/Whisper ile çakışınca ≈7 dk). Arka planda sırayla.
4. **Çekim planı:** klip yok; `cekimler.json` → her cümlede 2–3 alt çekim `{"gorsel","a":[cx,cy,w],"b":[...]}` (≈1,4 sn), ilk çekim kapak yazısına üstte yer bırakan geniş kare.
5. **Ses/miks başlangıcı:** `muzik_db` -12 (em2 ölçümü), cümle efektleri -13…-15 (cümle sonunda, vurgu kelimesinden uzak), alt kesme efektleri -15; ilk 10 sn ≥6 duyulur olay. Yeniden üretimde önce `video_efektsiz.mp4` silinir.
6. Komutlar (hayvan-kanali/ içinde): `AVLU_PYTHON=<venv>/bin/python HF_HUB_DISABLE_XET=1 python3 hat.py uret evdeki-makine/emN-konu` → `<venv>/bin/python efekt_ekle.py evdeki-makine/emN-konu` → `<venv>/bin/python son_kontrol.py evdeki-makine/emN-konu`.
7. Maliyet: yalnız seslendirme ≈0,1 $.
