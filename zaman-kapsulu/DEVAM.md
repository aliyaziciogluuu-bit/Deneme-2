# Zaman Kapsülü – devir notu (5 Aralık 2026)

Bu dosya, Zaman Kapsülü işinin Avlu sohbetinden ayrı, yeni bir sohbette sürmesi için yazıldı.
Önce `zaman-kapsulu/README.md`, `.claude/skills/zaman-kapsulu-yeni-video/SKILL.md` ve `zaman-kapsulu/kanal/dersler.md` dosyalarını oku.

## Kanal
- Ad: **Zaman Kapsülü**, kullanıcı adı @zamankapsulu90 (eski @SahibimBilmesin). Profil resmi: `videolar/kanal-gorselleri/profil_chatgpt_yuz2.jpg` (yayında, denetim ONAY). Banner: `banner_2560.jpg` (yayında, ONAY).
- Avludaki Komşular ile hiçbir bağ kurulmaz: Avlu imzası, Avlu tanıtımı, aynı video iki kanalda olmaz. `senaryo.json` içindeki `"imza"` alanı Avlu imzasını engeller.
- Kanal sahibine her zaman Türkçe, kısa ve sade yaz.

## Video durumu
| Video | Durum |
|---|---|
| ZK1 `zk1-sifir` (Ya 6 sıfır atılmasaydı) | BİTTİ, onaylı. 200 TL kontrolü yapıldı (5 Ara, kanal sahibi), yayına hazır. |
| ZK2 `zk2-cevirmeli` | BİTTİ, onaylı (28 sn). Teslim `zk2_cevirmeli.mp4`. Kanal sahibi "kilobitti"yi dinlesin. |
| ZK3 `zk3-tuplu-tv` | BİTTİ, onaylı (29 sn). Teslim `zk3_tuplu_tv.mp4`. Bilmiyordum testi hâlâ bekleniyor. |
| ZK4 `zk4-kaset` | BİTTİ, onaylı (25 sn). Teslim `zk4_kaset.mp4`. |
| ZK5 `zk5-dolmus` | BİTTİ, onaylı. Teslim `zk5_dolmus.mp4` + kapak. Cum 11 Ara. |
| ZK6 `zk6-cevirmeli-telefon` | BİTTİ, onaylı. Teslim `zk6_cevirmeli_telefon.mp4` + kapak. Çar 16 Ara. |
| ZK7 `zk7-film-makinesi` | BİTTİ, onaylı (24 sn, 08.12.2026 18:55). Teslim `zk7_film_makinesi.mp4` + `kapak_yazili.jpg`. Cum 18 Ara. |

## Sıradaki işler
Yayında: ZK4 (5 Ara), ZK3 (7 Ara 19:00 planlı). Hazır: ZK2, ZK5, ZK1 (sıra bu; art arda iki "ya olsaydı" yok). Ölçüm: ZK4 72 sa 8 Ara 14:30, ZK3 24 sa 8 Ara 19:00.

## (Eski) ZK2–ZK4 adımları — tamamlandı
1. Kliplerden kare sayfası çıkar ve gözle bak: dönme, şekil bozulması, yazı, duman, kıvılcım.
2. Gerekirse `cekimler.json` içinde `kt` aralığını ayarla. ZK2 s8 için `kt [1.2, 5.0]` gibi bir aralık düşün; çubuğun boşalması ve çığlık, yaklaşık 2,5 sn'lik yerine sığmalı.
3. Videoyu `hayvan-kanali/` içinde kur: `python3 hat.py uret yeni-kanal/<klasör>`.
4. Sonra `python efekt_ekle.py yeni-kanal/<klasör>` ve `python son_kontrol.py yeni-kanal/<klasör>` çalıştır. KALDI çıkarsa düzelt. `grep -c AVLU yukleme.txt` 0 olmalı.
5. Kare sayfalarına gözle bak. Kalite kontrol ve metin editörünü paralel çalıştır. RET varsa düzelt (en fazla 2 tur).
6. Onay kayıtlarını yaz, `kanal/butce.md` dosyasını güncelle (25 klip ≈ 8,75 $, son görsel düzeltmeleri ≈ 1,05 $), `kanal/dersler.md` dosyasına yeni dersleri ekle:
   - saat kadranında marka çıkıyor;
   - göz yukarıdan yaklaşık %35'te olmalı;
   - "haneli" yerine "basamaklı" denmeli.
7. Son mp4'leri kanal sahibine gönder, commit at ve push'la.

## Teknik notlar
- Python ortamı: scratchpad'e venv kur (`pip install faster-whisper numpy pillow`), çalıştırırken `HF_HUB_DISABLE_XET=1` ver. `hat.py` için PATH'in başına venv'in bin klasörünü ekle.
- `hayvan-kanali/yeni-kanal` bir kısayol, `../zaman-kapsulu/videolar` klasörüne gider. Komutlarda `yeni-kanal/zkN-...` yazılır.
- Görsel: `NANO_MODEL=google/nano-banana-pro NANO_COZ=2K NANO_ORAN=9:16 python nano.py yeni-kanal/zkN <ad> "<istem>" ref.jpg` (≈0,15 $). Düzeltme için "Edit the reference image: keep exactly… change only…" kalıbı iyi çalışıyor.
- Klip: `python klip.py yeni-kanal/zkN --onay <ad>` (Kling, 0,35 $). Önce `gorsel_denetim.txt` içinde "ad: KABUL" yazmalı.
- Ses: `seslendir_bulut.py yeni-kanal/zkN [--cumle i j]` (ses: Puck). Çıktıyı `ses_orijinal/` klasörüne kopyala, sonra `ffmpeg -filter:a atempo=1.12` ile `ses/` klasörüne yaz.
- Ses efekti: `freesound.py`, yalnız CC0. İndirilen her sesi `sesler/efekt/freesound/KAYNAK.md` dosyasına yaz.

## 90 günlük plan (08.12.2026 onaylı)
Haftada 3 Shorts 19:00 (Pzt/Çar/Cum), ayda bir derleme, ≈55–65 $/ay. Hedef 8 Mart 2027: 2.000 abone, izlemeye devam ortancası %55+. Ayrıntı ve takvim: kanal/plan_90gun.md.

## Kesin kurallar
- **Format kuralları (7 Ara):** "nasıl çalışırdı" türü öne, Kapsül dönem vlogcusu ("Kapsül 1994'te", birinci ağız), 1–2 sn'de hareket, başlık 3–5 kelime + 1 emoji, tür döngüsü. Ayrıntı README "Format kuralları".
- **Kanal sahibi (7 Ara): her cevabın başına İstanbul saatiyle tarih ve saat yaz** (ör. "🕒 7 Ara 2026, 17:20"). Saati `TZ=Europe/Istanbul date` ile al, tahmin etme.
- **KESİN KURAL (kanal sahibi, 6 Ara): İlk kare ve kapak ilgi çekici olmalı; birinci hedef izlemeye devam oranı.** İlk kare yalnız "anlaşılır" değil, kaydırmayı durduracak kadar çarpıcı olur: büyük, net nesne (180×320 px küçük önizlemede okunur), güçlü duygulu yüz, hareket/an (havada uçan nesne, abartılı durum). Kapak ilk kareyle aynı karedir; yazı en çok 2 kısa satır, yüze/saça değmez. Her videoda en az 2 ilk kare adayı üretilir ve görsel denetçiye küçük önizlemeyle karşılaştırmalı gösterilir; "orta güçte" denen ilk kare kullanılmaz. Klip parası ilk kare + kapak ONAY'ından sonra harcanır. Ölçüt: izlemeye devam %60+ (ZK4: %28 → ilk saniye sorunu).
- **Denetçilere göstermeden hiçbir şey kanal sahibine teslim edilmez** (her değişiklik, küçük de olsa; kanal görselleri dahil).
- Kullanıcının e-postası ve telefonu hiçbir yere yazılmaz.
- Videoda ve görselde İngilizce yazı olmaz.
- Enflasyon ve fiyat karşılaştırması yapılmaz (siyaset riski).
- Kurumlar genel adla anılır. Telefon numarası yazılmaz.
- Her değişiklikten sonra commit at ve `ccr-b8fd9d62-d6a9mx` dalına push'la. Commit mesajında model adı geçmez.
- Planlı videolarda "Şimdi yayınla" denmez. Yayınlanmış ya da planlanmış video silinmez.
- Dosya silmek için kanal sahibinin açık onayı gerekir.
- 4 video hazır olmadan yayına başlanmaz.
