# Zaman Kapsülü (@zamankapsulu90)

Türkçe, yüzsüz YouTube Shorts kanalı. Söz: **"Geçmişin bilmediğin sırları ve 'ya öyle olsaydı' soruları."**
Avludaki Komşular'dan **tamamen ayrı** bir kanal: aynı video iki kanala gitmez, kanallar birbirine bağlantı vermez, açıklamada Avlu imzası olmaz.

## Klasörler
- `videolar/` — her video bir klasör (`zkN-konu`). Ortak araçlar bunu `hayvan-kanali/yeni-kanal/` bağlantısıyla görür (komutlarda yol: `yeni-kanal/zkN-konu`).
  - `kanal-gorselleri/` profil resmi (seçilen: `profil_1.jpg`, Kapsül kapsülden çıkıyor)
  - `a1-koltuk/`, `zk1-kaset/` — arşiv (eski yön / bırakılan taslak, yayınlanmaz)
- `kanal/analiz/` — format analizi (ANALIZ.md: şartlı evet + kurallar)
- `kanal/onaylar/` — video başına onay kaydı
- `kanal/butce.md`, `kanal/dersler.md`, `kanal/gecmis.md` (kanalın açılış ve yön geçmişi)

## Kimlik
- Sunucu: **Kapsül** — 30'lu yaşlarda Türk erkek, kıvırcık koyu saç, ince bıyık, yuvarlak kaplumbağa kabuğu gözlük, hardal örgü yelek, beyaz gömlek, siyah dijital saat. Referans: `videolar/zk1-sifir/gorseller/ref_kapsul.jpg`.
- Ev kartı: Türk 90'ları (dantel, tüplü TV, vitrinli büfe, kırmızı halı, duvar saati).
- Ses: Puck, ×1,12 hızlandırılmış (orijinaller `ses_orijinal/`).
- Süre: nostalji 18–24 sn, ya olsaydı 24–30 sn. Kanca iddia; kapak yazısı başlıkla aynı kelimeleri taşımaz.

## Kırmızı çizgiler
Deprem/afet, sağlık, siyaset/seçim/enflasyon yorumu, terör, ünlüye ölüm/suç, markaya kanıtsız olumsuz iddia; logo, gerçek ünlü, gerçek banknot deseni, eski müzik/görüntü yok. AI beyanı her videoda "Evet". "Ya olsaydı" hesapları "yaklaşık/tahmin".

## Disiplin
**KESİN KURAL (kanal sahibi, 6 Ara): İlk kare ve kapak ilgi çekici olmalı; birinci hedef izlemeye devam oranı.** İlk kare yalnız "anlaşılır" değil, kaydırmayı durduracak kadar çarpıcı olur: büyük, net nesne (180×320 px küçük önizlemede okunur), güçlü duygulu yüz, hareket/an (havada uçan nesne, abartılı durum). Kapak ilk kareyle aynı karedir; yazı en çok 2 kısa satır, yüze/saça değmez. Her videoda en az 2 ilk kare adayı üretilir ve görsel denetçiye küçük önizlemeyle karşılaştırmalı gösterilir; "orta güçte" denen ilk kare kullanılmaz. Klip parası ilk kare + kapak ONAY'ından sonra harcanır. Ölçüt: izlemeye devam %60+ (ZK4: %28 → ilk saniye sorunu).
**KESİN KURAL (kanal sahibi, 5 Ara): Denetçilere göstermeden hiçbir şey kanal sahibine teslim edilmez ve yayına hazır sayılmaz.** Yeni video, onaylı videoya sonradan yapılan her değişiklik (kurgu, açılış, kapak, renk, ses, metin), kanal görselleri dahil. Görsel/kurgu → kalite kontrol (gerekirse görsel denetçi); metin → metin editörü; bilgi → bilgi kontrol. "Kendim baktım" yetmez. Denetim sürerken dosya kanal sahibine "taslak" diye bile gönderilmez.
4 video + 72 saat verisi olmadan yön değişmez. İlk 4 videonun medyan izlemeye devam oranı <%45 ise önceden yazılı yeniden değerlendirme.

Üretim adımları: `.claude/skills/zaman-kapsulu-yeni-video/SKILL.md`.
