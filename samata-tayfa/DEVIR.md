# Şamata Tayfa – devir dosyası (01.01.2027 21:50)

"Avlu 2" sohbetinden devredildi. Kanal sahibi: "Samataya ayrı bir ortam aç, gerekli bilgilerin hepsini bildir" (21:46). Bundan sonra bu kanal kendi sohbetinde yürür. Avludaki Komşular ve Rogue Frame Studio ayrı sohbetlerde, onlara karışma.

## Kanal
- YouTube: **Şamata Tayfa**, kullanıcı adı **@samatatayfasi** (1 Ocak 2027'de kuruldu). Instagram aynı adla açılacak, henüz yok.
- "Cümbüş Tayfa" YouTube'da reddedildi. Terlik/Hayda/AI Stüdyo elendi: kanal tek konuya bağlanmasın (kanal sahibi).
- Kimlik: sempatik karakterler + komik sesler + türkü. Ana seri **Uzaylı Zırt**; ileride kedi düğünü/korosu, konuşan eşyalar. İlk 8–10 video yalnız Zırt.
- Açıklama, metinler, profil, banner: `hayvan-kanali/deneme-3d/zirt-kanal/` (metinler.md, profil.png, kapak.jpg, kapak_nb.py).
- **Banner ölçüsü:** Studio uygulaması 3:1 kesiyor. 2560x1440 içinde yazı ve yüzler x 646–1914, y 508–931 alanına sığacak.
- Kanal vidIQ'ya ve Windsor'a bağlı değil: videoyu kanal sahibi telefondan yükler, veriyi ekran görüntüsüyle gönderir.

## Bölümler (hepsi `hayvan-kanali/deneme-3d/` altında, ayrıntı konu.md'lerde)
| Bölüm | Klasör | Durum |
|---|---|---|
| 1 Düşüş ("Kontrol ettim.") 27 sn | d4-zirt-1 | hazır, yayınlanmadı |
| 2 "Terliksiz mi geldin?" 17 sn | d5-zirt-2 | **1 Ocak 21:37'de yayında**, ilk 8 dk: 96 izlenme, 1 beğeni, 1 abone |
| 3 "Kapıda Vedalaşma" 18 sn | d6-zirt-3 | hazır (video.mp4, 01.01.2027 22:09), kanal sahibinin yorumu bekleniyor, yayın onayı yok |
| d2-kaptas | kedi düğünü | **yayınlanmaz**: Kaptaş ezgisinin anonimliği doğrulanmadı |

Sıradaki fikirler: dondurma kutusundan dikiş malzemesi çıkması; "Ben yemek yemem" (güneşle çalışan Zırt); kumandayı ele geçirme; duygusal bölüm (Zırt evini özler, nine patik örer).
- 2. bölümün sabit yorumu: "Zırt'a ne yedirelim? 👇 En çok yazılanı bir sonraki bölümde nine pişirsin 😄" → gelen cevaplardan bölüm çıkar.
- 2 Ocak 21:40: 2. bölümün 24 saat verisini iste (izlenme, ortalama izlenme yüzdesi, kaydırmayıp izleyenler).

## Karakterler ve sesler
- **Zırt:** turkuaz uzaylı, kasket/yelek; robotik ses (Chimera 'child', ücretsiz). Altyazı şart. Sözü: "Kontrol ettim."
- **Nine:** boncuklu yazma, gözlük, mor hırka; Gemini TTS sesi **Gacrux** (nineA/C/D.wav). Zırt'a torunu gibi davranır.
- **Dede:** kasket, bıyık, baston; **Algenib** (dedeA.wav). Huysuz ama sevimli, az konuşur.
- **Komşu kadın:** pembe yazma, yeşil hırka; **Laomedeia** (komsu.wav).
- Ses tarifleri: `samata-tayfa/ses_uret.py`. Maliyet ≈0,03 $ / 30 sn (Replicate `google/gemini-3.8-flash-tts`, anahtar proxy'de).
- **Türkü:** `d5-zirt-2/turku.py` ninenin konuşmasını kendi ezgimize oturtur. Hece zamanları elle ölçülür (formant/enerji), 9 vuruş, B=.5. Heceler bağlı olmalı: kanal sahibi "kesik kesik" dedi, düzeltildi. Gerçek türkü ancak anonimliği doğrulanınca.
- İmza: her bölümde bir yerde terlik.

## Üretim
1. `samata-tayfa/kur.sh` (Blender modülü, ses araçları, Chimera). Betikler `/tmp/claude-0/s/300773791732/scratchpad` yolunu kullanır; kur.sh orayı kurar.
2. `muzik.py` → ses.wav + olay.json (bütün zamanlar buradan) → `film.py` sahneler → `on.sh "kareler" 25 sütun satır` önizleme → `cizdir.sh` (arka planda; 4 işçi, %62 boy, 4 örnek, ≈17–20 dk) → altyazı (yazi.py), birleştirme, ffprobe.
3. Denetim: kare sayısı, çözülme, −11…−12 LUFS, tepe ≤ −1 dB, Whisper ile sözler, kare tablosu gözle, `kanca-doktoru` ≥9.
4. Yükleme paketi: başlık, açıklama, etiket, sabit yorum, ayarlar (çocuklara özel: Hayır; değiştirilmiş içerik: Hayır, çizgi film; kategori Komedi; Türkçe).

Bölüm formülü: 12–18 sn, tek şaka, ilk karede Zırt büyük ve olay var, ilk cümle ≤12 kelime, ortada kısa türkü nakaratı, son kare ilk kareye döner.

## Kurallar
- CLAUDE.md geçerli: her cevabın ilk satırı İstanbul saati, açılış ve kitle tutma kuralları. Avlu'ya özel "konu kartı" ve "günde 1 video" kuralları Avlu içindir; yine de günde 1'i geçme.
- Kanal sahibine yalnız Türkçe, kısa, teknik olmayan dil. Zayıf yanları dürüstçe söyle. Duyamadığını, sesi ölçtüğünü söyle.
- **Harcama, yükleme, yayın yalnız kanal sahibinin açık onayıyla; tutar önceden yazılır, her onay yalnız o tutar içindir.**
- Kişisel bilgi (e-posta, telefon) hiçbir yere yazılmaz. Başka kanalların karakteri, görüntüsü, sesi kopyalanmaz (@ayi_qrupu yalnız tarz ilhamı).
- Gece yarısından sonra yayın yok. Yayındaki video silinip yeniden yüklenmez. 2 başarısız denemeden sonra dur ve sor.
- Commit'lere model adı yazılmaz, PR açılmaz, 100 MB üstü dosya konmaz.
- Harcama kaydı: `hayvan-kanali/kanal/butce.md` içindeki eski kayıtlar; yenileri `samata-tayfa/butce.md`.

## Ortam kaydı
- 01.01.2027 21:53: araçlar yeni ortamda kuruldu ve denendi (2. bölümün 5. ve 200. kareleri çizildi, Zırt sesi üretildi). kur.sh'e eksik iki paket eklendi: scikit-image, setuptools<81. 2. bölüm verisi için 2 Ocak 21:40 hatırlatması kuruldu.

## Koro bölümü (01.01.2027 23:32)
- `hayvan-kanali/deneme-3d/d7-koro/`: video.mp4 hazır (17,4 sn, 02.01.2027 09:46), kanal sahibine gösterildi, yayın onayı yok. Ses: bolum_ses.py, görüntü: film.py, tam çizim: cizdir.sh (~15 dk), ayrıntı: konu.md.
