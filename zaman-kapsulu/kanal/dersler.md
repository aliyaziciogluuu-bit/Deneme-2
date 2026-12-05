# Zaman Kapsülü — dersler defteri
Avlu'nun ortak üretim dersleri (Kling, görsel, ses) için ayrıca bak: .claude/skills/avludaki-komsular-yeni-video/references/dersler.md (özellikle 4 Ara: duman/sigara, delil rengi).

## 5 Ara — Zaman Kapsülü ZK1
- Banknot, tabela, ambalaj gibi "yazı taşıyan nesneler": istemin sonundaki "no numbers, no text" yetmez; nesnenin kendi tarifine "blank pastel paper, empty margins, no digits, no serial numbers" yaz. 5 görselde kenar şeridine "1000/5000" basıldı. Çözüm: aynı görseli referans verip nano-pro ile "yalnız parayı boşalt" düzenlemesi; kompozisyon korunur.
- Satıcı/ikinci kişi "yalnız el" isteniyorsa "nothing above the wrist, no face, no head" yaz; yoksa kenarda yüz profili çıkar.
- Başlangıç+bitiş kareli klipte bitiş karesini başlangıç karesini referans vererek "aynı kare, yalnız şu değişsin" diye üret; ayrı üretilen kare tutarsız olur.
- Kling, karakteri "sevinçle dön" isteminde arkasını döndürür; dönüş istemeyin ya da kt ile ön yüzlü aralığı seçin.
- Yeni kanal videolarında senaryo.json "imza" alanı zorunlu; yoksa video.py Avlu imzasını açıklamaya ekler (iki kanal bağlanır). video.py artık "imza" varsa Avlu imzasını yazmaz.

## 5 Ara — ZK2–ZK4 kurgu
- Saat kadranında marka adı çıkabiliyor: istemde saate "blank dial, no brand, no text" yaz.
- Kapsül'ün gözü görselde yukarıdan yaklaşık %35'te olmalı. %20–25'te kalınca Shorts yazı bandına giriyor; sonradan `cekimler.json` içinde `kz` 1,2–1,45 + `ky 0` ile kurtarıldı (göz yüksekliği ≈ by × kz), ama kadraj daralıyor.
- "Haneli" yerine "basamaklı" de (ses tanıma "haneli"yi sürekli yanlış duyuyor).
- Ses tanıma farkı çıkan cümleyi `seslendir_bulut.py --cumle N` ile yeniden okut; 1–5 denemede fark 0 oluyor. Sonra `ses_orijinal/`e kopyala ve atempo=1.12 uygula.
- Ortam: venv'e `soundfile` da kurulmalı (son_kontrol.py ister).
- Beluga katmanı (5 Ara) ZK'ya başta aktarılmamıştı; kanal sahibi sordu. Artık SKILL.md adım 6b, araçlar `zaman-kapsulu/araclar/beluga_*.py`. Cümle içi kesmelere `efekt_ekle` ses koymaz (28 Kas kararı); Beluga sesi cümle `sfx`'iyle gelir.
- Beluga katmanı videoyu yeniden kurduktan sonra kare sayfasına bak: yakınlaştırma vuruşu (kz+0,3) üstten sabitlenince yüz yazının altında kalıyor.

## 5 Ara — Avlu tecrübelerinden aktarılanlar (kanal sahibinin isteği, Avlu oturumundan)
- **İlk kare kapısı (zorunlu):** ilk kare videonun EN ÇARPICI SONUCU olur ("ya olsaydı" sonucunun kendisi: para yağmuru, kaset kulesi), "eskiden" hazırlık sahnesi değil. Yazı ve ses kapalıyken 0,5 sn'de "ne oluyor" anlaşılmalı; aydınlık, kontrastlı, güçlü duygulu yüz ya da şaşırtıcı nesne. Avlu verisi: olayı gösteren ilk kare %71 izlemeye devam, yalnız yüz + yazı %59, anlamsız ilk kare ilk saatlerde %31. Ses yoğunluğu kötü ilk kareyi kurtarmaz.
  - 4 hazır video kontrolü (5 Ara): ZK1 para yağmuru GEÇER, ZK3 TV'ye şaplak GEÇER, ZK4 kaset kulesi GEÇER, **ZK2 kum saatiyle bekleyen Kapsül ZAYIF** (hazırlık sahnesi). Ücretsiz çözüm önerisi: ilk 1 sn'ye s8'deki "çubuk dolarken çığlık" anını koymak — kanal sahibine soruldu.
- **Veri okuma:** ilk 5 saatin oranı yanıltıcı (Avlu'da 4 videoda 12–24. saatte ikinci itiş). Hüküm 24 sa ve 72 sa okumasıyla. İzlemeye devam %60+ hedef, %70 iyi.
- **Senaryo:** "neden" açıklaması tek cümle (Avlu'da iki cümlelik açıklamada %100 → %60 düşüş). Kancadan hemen sonra (2–4. sn) ikinci çarpıcı bilgi ya da bekleme sözü ("Neden mi?").
- **Döngü:** son kare ilk kareyle aynı kadraja yakın olsun (izleyici başa sarar).
- **Efekt:** ilk cümlede en çok 3 efekt; efekt vurgu kelimesinin ±0,3 sn'sine konmaz, son efekt cümle bittikten sonra.
- **Görsel:** ayna ya da cam sahnesinde "NO mirror, NO reflections" (yansıma fazla el ve yüz üretiyor). Grafik etiket ölçeği ≥1,0. Kapak satırı ~10 harften uzunsa 3 satıra kırılır (ZK4'te yüzü örttü) → kısa tut.
- **Paketleme:** açıklamanın 2. satırına önceki ZK videosuna yönlendirme satırı (seri izletme); sabit yorumun sonuna "…olan arkadaşını etiketle 👇".
- **Süreç:** kaynak sitelerin açıldığını kaynak listesini yazmadan önce dene. Disk 7 GB altına inince hat.py durur (silmek için kanal sahibinin onayı). İki oturum aynı dala yazıyor: push'tan önce `git fetch origin ccr-b8fd9d62-d6a9mx && git merge --no-edit FETCH_HEAD`.
