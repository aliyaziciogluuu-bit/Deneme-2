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

## 5 Ara — Avlu tecrübelerinden aktarılanlar (yalnız ZK'ya uyanlar; kanal sahibi: "bize faydası olanları yapalım, o ortam farklı içerik yapıyor")
- **İlk kare kapısı (zorunlu):** ilk kare videonun EN ÇARPICI SONUCU olur ("ya olsaydı" sonucunun kendisi: para yağmuru, kaset kulesi), "eskiden" hazırlık sahnesi değil. Yazı ve ses kapalıyken 0,5 sn'de "ne oluyor" anlaşılmalı; aydınlık, güçlü duygulu yüz ya da şaşırtıcı nesne. Avlu verisi: olayı gösteren ilk kare %71 izlemeye devam, yalnız yüz + yazı %59.
  - 4 hazır video (5 Ara): ZK1 para yağmuru, ZK3 TV'ye şaplak, ZK4 kaset kulesi GEÇER; ZK2 kum saatiyle bekleyen Kapsül ZAYIF → ilk 1,3 sn'ye s8'deki "çubuk dolarken çığlık" anı kondu (ücretsiz).
- **Veri okuma:** ilk 5 saatin oranı yanıltıcı; hüküm 24 sa ve 72 sa okumasıyla. İzlemeye devam hedefi %60+.
- **Senaryo:** kancadan hemen sonra (2–4. sn) ikinci çarpıcı bilgi ya da bekleme sözü. "Neden" açıklamasını kısa tut (öneri; nostalji videolarında açıklama işin özü olabilir, zorunlu değil).
- **Efekt:** ilk cümlede en çok 3 efekt; vurgu kelimesinin ±0,3 sn'sine efekt konmaz.
- **Kapak satırı** ~10 harften uzunsa 3 satıra kırılır → kısa tut (ZK4'te yaşandı).
- **Paketleme:** 2. videodan itibaren açıklamanın 2. satırında önceki ZK videosuna yönlendirme; sabit yorumda nostalji etiketleme çağrısı ("Kasetçalarlı arkadaşını etiketle 👇" gibi).
- **Süreç:** iki oturum aynı dala yazıyor: push'tan önce `git fetch origin ccr-b8fd9d62-d6a9mx && git merge --no-edit FETCH_HEAD`.
- Alınmayanlar: döngü (son kare = ilk kare, Avlu'da da tutmadı), "sakın yapma" başlık kalıbı, ayna/cam uyarısı (sahnemiz yok), Avlu'ya özel disk/kaynak notları.
- **Kanal sahibi (5 Ara): "Denetçilere göstermeden bir şey yapmayalım."** Teslim edilmiş/onaylı bir videoda yapılan HER değişiklik (kurgu, kapak, açılış, renk) kanal sahibine gönderilmeden önce kalite kontrole (metin değiştiyse metin editörüne de) gösterilir; "kendim baktım" yetmez.
