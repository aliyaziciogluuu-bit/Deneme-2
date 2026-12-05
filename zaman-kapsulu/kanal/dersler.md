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
