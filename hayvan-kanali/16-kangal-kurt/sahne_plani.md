# 16-kangal-kurt — sahne planı ve maliyet (taslak, 11.12.2026)

Para harcanmadı. Plan cümle numarasına değil CÜMLENİN İLK SÖZCÜKLERİNE bağlıdır (senarist kısaltırken numaralar değişecek). Üretici: `python3 sahne_uret.py --paket A|B|C` (ücretsiz; bu tabloyu ve `cekimler.json` taslağını yeniden yazar; çapası silinen sahne düşer, uzun sahneler uyarılır). Süreler 14,75 dk (kısaltma sonrası hedef) üzerinden tahmindir. Şimdiki senaryo 182 cümle.

## Kurallar (uygulandı)
- Ekranda "Örnek görüntü" etiketi YOK (kanal sahibi). Eşleme kuralı: yabancı gerçek görüntü yalnız yer adı geçmeyen genel cümlelere ya da aynı yeri anlatan cümleye. Betik, Anadolu/Türkiye/Ankara/Nallıhan/Sarıyar/İzmir/Yamanlar/Sivas geçen cümlede ABD/Hindistan görüntüsü olursa UYARI verir (şu an 0 uyarı). Yamanlar cümlesi: fotokapan DEĞİL, harita damgası grafiği (`gr_harita_yamanlar`). Fotokapan (907F) "Kurt çok geniş alana ihtiyaç duyan…" cümlesinde. Hindistan kurdu "Kangal yenilmez değil, kurt da bir canavar değil…" (kapanış). MacNulty yalnız Yellowstone/bizon cümlelerinde. Elk/Standing Her Ground genel av-başarı cümlelerinde. "Wolves in Yellowstone" (leş) plana KONMADI; kare onayı gelirse yedek.
- YZ gece sahnelerinde (3 gece, yürüyen kişi) ekranda küçük "Canlandırma" ibaresi önerilir (senaryo zaten "canlandırma" diyor; "Örnek görüntü" değil). YouTube Studio'da gerçekçi YZ içerik için "değiştirilmiş/sentetik içerik" kutusu işaretlenir.
- Kurt-köpek temas, kan, dövüş yok; gece sahnelerinde kurt yalnız uzak siluet/göz. Kangal anatomisi her istemde sabit (siyah maske, sarkık kulak, açık kahve tüy, kıvrık kuyruk). Köpekler göğüs kesiti ya da uzak; oturan tam boy yok.
- Aynı türden art arda iki sahne yok (betik tablosunda kontrol edildi: CF/CD sahneleri arasına GR ya da CV girer; ardışık Kozan fotoğrafı sahneleri farklı kesit/pan).

## Hat cevapları
1. **Gerçek video nasıl girer:** `video.py` yalnız `klipler/<ad>.mp4` okur (sessiz, 16:9'a doldurur). `gercek_gorsel.py ara --video` yalnız ≥1600 px adayları indirir (MacNulty 320x240 ve 907F 1280x720 elenir) ve `sec` komutu kırpmaz. EKSİK: kırpma/başlangıç–bitiş ve çok alt-klip. Önerilen komut (her alt-klip ayrı dosya, çünkü video.py aynı klip adı için yalnız ilk `kt` aralığını önbelleğe alır): `ffmpeg -ss BAS -to BIT -i kaynak.webm -an -vf "scale=1920:1080:flags=lanczos,fps=24" -c:v libx264 -crf 18 -pix_fmt yuv420p klipler/cv_brol_01.mp4` ve ilk kare: `ffmpeg -ss BAS -i kaynak.webm -frames:v 1 gorseller/cv_brol_01.jpg` (klip bulunamazsa görsel kullanılır; görsel yoksa video çöker). MacNulty için ölçeklemeyi YAPMA (320 px bırak; hat 720p-altı kliplere keskinleştirme uygular): `-vf fps=24`. Her alt-klip çekim süresinden ≥0,7 sn uzun kesilir. Künye: `gercek_kaynaklar.json`'a her kullanılan ad için {baslik,sayfa,yazar,lisans} elle eklenir (`sec` yalnız `ara` adaylarını yazar; elle indirilen dosya için komut YOK → eksik #2).
2. **Grafik kartları:** mevcut araç yoktu (`grafik_katmani` yalnız krom metin). Yazıldı: `hayvan-kanali/grafik_kart.py` + `16-kangal-kurt/grafikler.json` (koyu lacivert, altın rakam; nokta sayacı, büyük rakam, eğri, liste, üç oklu yol haritası, Commons boş harita üstüne nokta). `python3 grafik_kart.py 16-kangal-kurt` → `gorseller/<ad>.png` (2560x1440, ücretsiz); cekimler'de normal görsel gibi yavaş yakınlaşır. Bölüm kartları: boş lacivert + cekimler `baslik` alanı (altın büyük yazı). Örnek çıktılar denendi (nokta, eğri, yol haritası, liste). Animasyon (noktaların dolması, okların kapanması) yok; istenirse PIL kareleri + ffmpeg ile `klipler/<ad>.mp4` (video.py bu mp4'ü klip gibi oynatır). Harita için Commons'tan boş Türkiye ve Namibya haritası gerekir (patron indirir: `gorseller/_harita_turkiye.png`, `_harita_namibya.png`). Siluet/ikon çizilmedi (ölçek kartı rakamla).
3. **Etiket:** `cekimler.json` `etiket` alanı var (sol üstte altın çubuklu kutu). Bu videoda kullanılmıyor (kanal sahibi kararı).
4. **Resim üretimi:** `gorsel.py` yalnız Flux (0,06 $/aday). nano-banana-pro için `nano.py` var ama tek görsel, çıktısı `adaylar/<ad>.jpg` (gorsel.py `--sec` `<ad>_1.jpg` bekler) ve her çağrı için `NANO_MODEL=google/nano-banana-pro NANO_ORAN=16:9`; toplu döngü yok (eksik #3; patron `gorseller.json`'dan döngü kurar, çıktıyı `_1.jpg` yapar).

## BLOKLAYICI: disk
`df`: 5,0 GB boş. `video.py` TÜM klipleri önceden 1080p ham kareye açar (6,2 MB/kare, 24 kare/sn). Tahmin (klipli sahne süreleri): paket A ≈ 28 GB, B ≈ 41 GB, C ≈ 57 GB. 28 Kasım'da 13 klip 12 GB istemişti. Çözüm gerekli ÖNCE üretimden: (a) video.py'ye işçi başına tembel/bölümlü klip açma (peak ≈ 4 klip ≈ 5 GB) ya da (b) videoyu 3–4 bölümde kurup birleştirme, ya da (c) ≥45 GB disk. Bunu çözmeden klip üretme sırası anlamsız.

## Sahne tablosu (şimdiki senaryo, paket B çekim taslağı)
Tür kısaltmaları tabloda açık yazılı. `$`: paket A tutarı (YZ-KLİP = görsel 0,15 + klip 0,35; kapak sahnesi görseli kapak bütçesinde, yalnız klip 0,35). "paket B/C" = o pakette eklenen Kling klibi (+0,35). CV adları: bir alt-klip = bir dosya; Wolf b-roll'dan 12 FARKLI alt-klip gerekir (içerik bilinmiyor: 5:47'yi izleyip ayırmak patron işi; yetmezse YG yedek).

<!-- sahne_uret.py çıktısı; senaryo 182 cümle, 113 sahne, tahmini 14.75 dk. Elle düzenleme: sahne_uret.py içindeki S listesi -->

| Sahne | Cümleler (şimdiki no) | sn | Tür | Kaynak / ad | Özet | $ |
|---|---|---|---|---|---|---|
| 1 | 1–2 | 7 | YZ-KLİP | kapak_kangal_kurt + klip kapak_k | KAPAK sahnesi: siyah zeminde önde kangal göğüs kesiti, arkada karanlıkta iki kurt gözü; ağır yakınlaşma (kapak vaadi = ilk 6 sn) | 0.35 |
| 2 | 3–3 | 3 | YZ-KLİP | goz_gece + klip goz_k | Gece, yalnız bir çift kehribar kurt gözü parlıyor (gövde yok) | 0.50 |
| 3 | 4–4 | 4 | COMMONS-FOTO | foto_p29 + klip foto_p29_k | Kozan fotoğrafı: çoban sırtı dönük yürüyor, kangal yanında (sheet #29) ⚠ BY-SA uyarlama: lisans kararı | 0.00 (paket B) |
| 4 | 5–5 | 3 | COMMONS-DİĞER | cd_havadan_surgu | Commons ara: 'sheep flock steppe aerial', 'drone sheep Turkey' — YEDEK: YG hava_surgu 0,15 | 0.00 |
| 5 | 6–7 | 7 | GRAFİK | gr_yol_haritasi | Harita kartı: sürü simgesi, 3 ok (AĞIL / AÇIK MERA / GERİDE KALAN) | 0.00 |
| 6 | 8–8 | 8 | COMMONS-DİĞER | cd_nallihan | Commons ara: 'Nallıhan', 'Sarıyar Barajı', 'Ankara Nallıhan mountain' — YEDEK: CF foto_p8 | 0.00 |
| 7 | 9–9 | 8 | GRAFİK | gr_nokta_12 | 100 noktadan 12 altın (yüzde 12) / 200 noktadan 7 altın (yüzde 3,5) | 0.00 |
| 8 | 10–11 | 8 | COMMONS-FOTO | foto_p0 + klip foto_p0_k | APHIS sürü + kangal (PD, 5184 px; sheet #0) | 0.00 (paket B) |
| 9 | 12–13 | 9 | COMMONS-FOTO | foto_p30 | Kozan 02: çoban + kangal + keçiler (sheet #30) | 0.00 |
| 10 | 14–15 | 6 | COMMONS-FOTO | foto_p14 + klip foto_p14_k | Kangal baş yakın çekim, siyah maske (brewbooks; sheet #14) ⚠ BY-SA uyarlama: lisans kararı | 0.00 (paket B) |
| 11 | 16–16 | 8 | COMMONS-DİĞER | cd_hitit_arsiv | Commons ara: 'Hittite relief Alaca Höyük', 'Hittite seal'; yalnız künyesi açık, tarihi belli — YEDEK: GR zaman çizgisi (Hitit dönemi → 2004 makalesi) | 0.00 |
| 12 | 17–17 | 5 | COMMONS-DİĞER | cd_bozkir_yayla | Commons ara: 'Central Anatolia steppe', 'Anatolian highland pasture' — YEDEK: CF foto_p8 | 0.00 |
| 13 | 18–19 | 10 | COMMONS-FOTO | foto_p8 | Gölet yamacında kangal + koyun (3258 px; sheet #8) | 0.00 |
| 14 | 20–20 | 6 | COMMONS-FOTO+KLİP | foto_disi + klip foto_disi_k | Commons 'Kangal female.jpg' (CC0, 4560x2992; temas sayfasında yok, kare kontrolü gerek); klip: soluk alma, kulak oynatma — YEDEK: CF foto_p19 | 0.35 |
| 15 | 21–21 | 6 | COMMONS-FOTO | foto_p18 | Kangal köpeği 01 (2250x3346 dikey; sheet #18) yavaş dikey kayma | 0.00 (paket C) |
| 16 | 22–22 | 6 | COMMONS-FOTO | foto_p27 + klip foto_p27_k | Kozan: sakin kangal ve keçiler (sheet #27) ⚠ BY-SA uyarlama: lisans kararı | 0.00 (paket B) |
| 17 | 23–24 | 5 | COMMONS-FOTO | foto_p32 | Kozan 04: çoban + kangal (sheet #32) | 0.00 (paket C) |
| 18 | 25–27 | 12 | COMMONS-DİĞER | cd_coban_portre | Commons ara: 'Turkish shepherd', 'çoban Anadolu yayla'; yaşlı çoban portresi — YEDEK: CF foto_p31 | 0.00 |
| 19 | 28–29 | 4 | GRAFİK | kart_yol1 | Bölüm kartı: '1. YOL' / 'GECE AĞIL' (koyu lacivert, baslik alanı) | 0.00 |
| 20 | 30–31 | 8 | YZ-GÖRSEL | agil_gece_hava + klip agil_gece_hava_k | Havadan alacakaranlık: taş çitli ağıl, sürü, nöbetçi köpek, çoban; ay yok | 0.15 (paket B) |
| 21 | 32–33 | 10 | COMMONS-FOTO | foto_p31 | Kozan 03: çoban + kangal (sheet #31) | 0.00 |
| 22 | 34–34 | 7 | YZ-KLİP | agil_ekip + klip agil_ekip_k | Gece ağıl: çit önünde kangal (çivili tasma), yanında 2. köpek ve çoban sırtı dönük | 0.50 |
| 23 | 35–37 | 12 | YZ-GÖRSEL | tasma_makro + klip tasma_makro_k | Tam kadraj makro: kangalın boynunda geniş çivili tasma (kısa konik çiviler), tüyler, bulanık gece | 0.15 (paket B) |
| 24 | 38–39 | 6 | COMMONS-FOTO | foto_tasma | Commons 'Kangal dog with spikey collar, Turkey' (692x641, DÜŞÜK çözünürlük, kısa ve küçük yakınlaşma) — YEDEK: YG tasma_makro2 0,15 | 0.00 |
| 25 | 40–41 | 9 | COMMONS-VİDEO | cv_brol_01 | Wolf b-roll: kurt yürüyüşü/yan profil (genel; yer adı yok) | 0.00 |
| 26 | 42–43 | 10 | COMMONS-FOTO | foto_p19b | Kangal profil, farklı kesit + tasma (sheet #19 geniş) | 0.00 |
| 27 | 44–45 | 8 | COMMONS-FOTO | foto_p18b + klip foto_p18_k | Kangal köpeği 01 geniş, aslan benzetmesi (sheet #18) ⚠ BY-SA uyarlama: lisans kararı | 0.00 (paket B) |
| 28 | 46–46 | 7 | COMMONS-FOTO | foto_p14b + klip foto_p14b_k | Baş yakın kesit: siyah maske net (sheet #14) ⚠ BY-SA uyarlama: lisans kararı | 0.00 (paket B) |
| 29 | 47–49 | 12 | COMMONS-FOTO | foto_p28 | Doğubayazıt: karlı yamaçta kangal, arkada kale (sheet #28); yer iddiası yok | 0.00 |
| 30 | 50–52 | 12 | GRAFİK | gr_olcek | Büyük altın '74–81 cm' + alt: erkek 50–60 kg, dişi 41–59 kg | 0.00 |
| 31 | 53–53 | 5 | COMMONS-FOTO | foto_p27b | Kozan: kangal yan görünüş (sheet #27) | 0.00 (paket C) |
| 32 | 54–55 | 11 | COMMONS-VİDEO | cv_brol_02 | Wolf b-roll: iri kurt yakın/orta plan | 0.00 |
| 33 | 56–57 | 10 | COMMONS-FOTO | foto_kuzu + klip foto_kuzu_k | Commons 'Kangal and Lamb.jpg' (1242x1178; CC BY-SA 4.0) ⚠ BY-SA uyarlama: lisans kararı | 0.00 (paket B) |
| 34 | 58–59 | 9 | COMMONS-FOTO | foto_6ay | Commons 'Kangal at 6 months old.jpg' (3164 px) | 0.00 |
| 35 | 60–61 | 9 | COMMONS-FOTO | foto_yavrular | Commons 'Kangal puppies.jpg' (1241 px) | 0.00 |
| 36 | 62–62 | 7 | YZ-GÖRSEL | agil_kapali | Gece ağıl çevresi: çit, 3 köpek (biri tasmalı), çoban fenerle; sakin, kapalı çember | 0.15 (paket C) |
| 37 | 63–64 | 10 | COMMONS-VİDEO | cv_brol_03 | Wolf b-roll: otlak/açık alanda yürüyen kurt | 0.00 |
| 38 | 65–66 | 7 | GRAFİK | kart_yol2 | Bölüm kartı: '2. YOL' / 'AÇIK MERA' | 0.00 |
| 39 | 67–68 | 8 | YZ-GÖRSEL | hava_mera + klip hava_mera_k | Havadan gün batımı: açık mera, sürü, kenarda nöbet tutan 2 köpek | 0.15 (paket B) |
| 40 | 69–70 | 12 | COMMONS-FOTO | foto_p24 | Commons 'guarding goats, N. California' (720x540 DÜŞÜK çözünürlük; ABD'de sürü köpeği; yer adı yok) | 0.00 |
| 41 | 71–71 | 5 | COMMONS-FOTO+KLİP | foto_p0e + klip foto_p0e_k | APHIS (PD) sürü içinde kangal; klip: sürü otlarken kangal yavaş yürür | 0.35 |
| 42 | 72–72 | 6 | COMMONS-FOTO | foto_p30b | Kozan 02 farklı kesit | 0.00 (paket C) |
| 43 | 73–75 | 10 | COMMONS-VİDEO | cv_brol_04 | Wolf b-roll: kurt ailesi/yavrular | 0.00 |
| 44 | 76–76 | 7 | GRAFİK | gr_nokta_surusu | 3–5 ve 4–8 altın noktalar (Türkiye derlemesi / Nallıhan dağları) | 0.00 |
| 45 | 77–78 | 8 | COMMONS-DİĞER | cd_dag_orman | Commons ara: 'Turkey mountain forest wolf habitat', 'Köroğlu Dağları' — YEDEK: YG dag_orman 0,15 | 0.00 |
| 46 | 79–79 | 8 | COMMONS-VİDEO | cv_fotokapan | 907F fotokapan (NPS PD; yalnız genel cümle; Yamanlar cümlesine KONMAZ). Süre bilgisi 0,04 sn görünüyor: dosya doğrulanmalı — YEDEK: CV cv_brol_05 | 0.00 |
| 47 | 80–82 | 12 | COMMONS-VİDEO | cv_elk_faceoff | 'Elk faces off against a wolf' (USFWS PD, 1080p); temas yok | 0.00 |
| 48 | 83–83 | 6 | COMMONS-DİĞER | cd_yellowstone | Commons ara: 'Lamar Valley', 'Yellowstone Pelican Valley' — YEDEK: CV cv_brol_06 | 0.00 |
| 49 | 84–84 | 7 | GRAFİK | gr_nokta_14_1 | 100 noktada 14 ve 1 altın (tek kurt, Yellowstone) | 0.00 |
| 50 | 85–85 | 6 | COMMONS-VİDEO | cv_macnulty_a | MacNulty bizon videosu (CC0, 320x240): YALNIZ kovalama kareleri; yakalama/temas/kan kesilir | 0.00 |
| 51 | 86–87 | 7 | COMMONS-FOTO | foto_p29b | Kozan fotoğrafı farklı kesit (Türkiye cümlesine yerli görüntü) | 0.00 (paket C) |
| 52 | 88–88 | 7 | GRAFİK | gr_egri | Başarı eğrisi: geyikte 2–6 kurtta düzleşir, bizonda 9–13 | 0.00 |
| 53 | 89–89 | 7 | COMMONS-VİDEO | cv_macnulty_b | MacNulty bizon videosu 2. aralık (yalnız kovalama) | 0.00 |
| 54 | 90–91 | 12 | COMMONS-VİDEO | cv_standing | 'Standing Her Ground' (USFWS PD): geyik kurda direniyor; temas/kan yok | 0.00 |
| 55 | 92–92 | 3 | COMMONS-FOTO | foto_domuz | iNaturalist yaban domuzu (Türkiye; `gercek_gorsel.py inat ... 'Sus scrofa' --turkiye`) — YEDEK: CD Commons 'wild boar' | 0.00 (paket C) |
| 56 | 93–94 | 12 | GRAFİK | gr_nokta_domuz | 100 noktada 75 ve 68 altın (yaban domuzu payı) | 0.00 |
| 57 | 95–96 | 11 | COMMONS-FOTO | foto_p0b | APHIS sürü + kangal farklı kesit (Ankara cümlesine yerli görüntü) | 0.00 |
| 58 | 97–98 | 7 | YZ-GÖRSEL | kurt_bakis | Gece mavi: uzak çit önünde köpekler, çok uzakta kurt silueti/gözleri bakıyor; ara mesafe geniş | 0.15 (paket C) |
| 59 | 99–99 | 7 | COMMONS-VİDEO | cv_brol_07 | Wolf b-roll: kurt uzaklaşıyor/ormana dönüyor | 0.00 |
| 60 | 100–101 | 10 | COMMONS-VİDEO | cv_brol_08 | Wolf b-roll: genç kurt (kan/temas yok) | 0.00 |
| 61 | 102–102 | 6 | COMMONS-FOTO | foto_p32b | Kozan 04 farklı kesit | 0.00 (paket C) |
| 62 | 103–104 | 13 | YZ-GÖRSEL | kangal_sakin + klip kangal_sakin_k | Göğüs kesiti: kangal sakin, gün batımı, arkada bulanık sürü (kıvrık kuyruk görünmez) | 0.15 (paket B) |
| 63 | 105–106 | 7 | COMMONS-FOTO | foto_p0c | APHIS sürü + kangal 3. kesit | 0.00 (paket C) |
| 64 | 107–108 | 7 | GRAFİK | kart_yol3 | Bölüm kartı: '3. YOL' / 'GERİDE KALAN HAYVAN' + altın 'AÇIK KAPI' | 0.00 |
| 65 | 109–110 | 8 | COMMONS-DİĞER | cd_kayalik | Commons ara: 'rocky hillside Sarıyar', 'kayalık yamaç Ankara' — YEDEK: YG kayalik 0,15 | 0.00 |
| 66 | 111–112 | 11 | YZ-GÖRSEL | gece1 + klip gece1_k | Canlandırma: ağılda tek genç kangal, çit, sakin gece (köpek ayakta önden/göğüs kesiti) | 0.15 (paket B) |
| 67 | 113–113 | 6 | COMMONS-FOTO | foto_6ayb | Genç kangal (6 aylık) farklı kesit | 0.00 (paket C) |
| 68 | 114–115 | 10 | YZ-KLİP | gece2 + klip gece2_k | Canlandırma: çit önünde 3 köpek nöbette, uzakta iki kurt silueti bakıyor; temas yok | 0.50 |
| 69 | 116–116 | 7 | YZ-KLİP | gece3 + klip gece3_k | Canlandırma: kayalık yamaçta geride kalmış kuzu, çok uzakta çoban sırtı dönük; kurt görünmez | 0.50 |
| 70 | 117–117 | 4 | COMMONS-DİĞER | cd_kuzu_kayalik | Commons ara: 'lamb rocky', 'sheep stray hillside' — YEDEK: YG kuzu_kayalik 0,15 | 0.00 |
| 71 | 118–118 | 7 | COMMONS-FOTO | foto_p30c | Kozan 02: çoban+köpek+sürü bir arada | 0.00 (paket C) |
| 72 | 119–119 | 7 | COMMONS-FOTO | foto_p29c | Kozan 01: çoban kangal ile birlikte | 0.00 (paket C) |
| 73 | 120–121 | 10 | COMMONS-DİĞER | cd_kayalik_hava | Commons ara: 'sheep flock aerial rocky', drone — YEDEK: YG kayalik_hava 0,15 | 0.00 |
| 74 | 122–122 | 7 | GRAFİK | gr_yol_sonuc | Harita kartı: AĞIL ve AÇIK MERA soluk/çarpılı, GERİDE KALAN altın açık | 0.00 |
| 75 | 123–123 | 3 | GRAFİK | kart_nasil | Bölüm kartı: 'NASIL BİLİYORUZ?' | 0.00 |
| 76 | 124–124 | 7 | COMMONS-DİĞER | cd_dışkı | Commons ara: 'wolf scat collection', 'scat sampling researcher' — YEDEK: YG disk_toplama 0,15 (eldivenli araştırmacı, patika) | 0.00 |
| 77 | 125–125 | 6 | COMMONS-DİĞER | cd_lab | Commons ara: 'scat analysis laboratory', 'microscope sample' — YEDEK: YG lab 0,15 | 0.00 |
| 78 | 126–127 | 7 | GRAFİK | gr_harita_yamanlar | Harita damgası: Ankara-Nallıhan, İzmir-Yamanlar, Sivas-Kangal noktaları (Commons boş Türkiye haritası üstüne) | 0.00 |
| 79 | 128–129 | 13 | COMMONS-FOTO | foto_p31b | Kozan 03 üstüne büyük altın baslik 'YÜZDE 60–70' (karartılmış) | 0.00 |
| 80 | 130–130 | 6 | GRAFİK | gr_nokta_5 | 5 simge, 4 altın (derleme) | 0.00 |
| 81 | 131–132 | 11 | COMMONS-DİĞER | cd_kuzu_cit | Commons ara: 'lambs fenced pasture', 'sheep electric fence' — YEDEK: YG kuzu_cit 0,15 | 0.00 |
| 82 | 133–134 | 8 | COMMONS-DİĞER | cd_cita | Commons ara: 'cheetah Namibia' (Çita Koruma Vakfı konusu) | 0.00 |
| 83 | 135–135 | 8 | GRAFİK | gr_harita_namibya | Harita: Namibya, kangal simgesi (yıl/sayı yok) | 0.00 |
| 84 | 136–136 | 6 | COMMONS-DİĞER | cd_ccf_kopek | Commons ara: 'Cheetah Conservation Fund Anatolian Shepherd livestock guarding dog' — YEDEK: CF foto_p31c | 0.00 |
| 85 | 137–138 | 9 | COMMONS-FOTO | foto_crufts | Commons Crufts 2019 (CC BY 2.0, 5184 px): ırk gösterisi | 0.00 |
| 86 | 139–139 | 7 | COMMONS-FOTO | foto_working | Commons 'Working Kangals.jpg' (1241 px): çalışan köpekler | 0.00 (paket C) |
| 87 | 140–140 | 5 | COMMONS-FOTO | foto_p28b | Karlı yamaç kangal (düşündürücü, geniş) | 0.00 (paket C) |
| 88 | 141–141 | 3 | GRAFİK | gr_liste | 'Bilmediklerimiz' 3 madde: tasma koruması, tek kurt-tek kangal, Türkiye'de av başarısı | 0.00 |
| 89 | 142–142 | 5 | COMMONS-FOTO | foto_p27c | Kozan kesit | 0.00 (paket C) |
| 90 | 143–144 | 12 | COMMONS-DİĞER | cd_coban_yayla | Commons ara: 'Turkish shepherd flock yayla' — YEDEK: CF foto_p29d | 0.00 |
| 91 | 145–145 | 4 | COMMONS-FOTO | foto_p14c | Kangal portre sakin | 0.00 (paket C) |
| 92 | 146–146 | 8 | GRAFİK | kart_karsilasma | Bölüm kartı: 'GERÇEK BİR KARŞILAŞMA' + altı satır: 'Hayvanları dövüştürmek yasaktır' (5199 s. Kanun m.11, m.28) | 0.00 |
| 93 | 147–148 | 11 | COMMONS-VİDEO | cv_brol_09 | Wolf b-roll: tek kurt, geniş kadraj | 0.00 |
| 94 | 149–150 | 8 | YZ-GÖRSEL | kangal_gece_nobet + klip kangal_gece_nobet_k | Göğüs kesiti: kangal gece, tasmalı, ciddi bakış; arkada bulanık karanlık (temas yok) | 0.15 (paket B) |
| 95 | 151–152 | 8 | COMMONS-FOTO | foto_p27d | Kozan kesit | 0.00 (paket C) |
| 96 | 153–154 | 10 | COMMONS-VİDEO | cv_brol_10 | Wolf b-roll: kurt çifti/küçük sürü | 0.00 |
| 97 | 155–156 | 12 | YZ-GÖRSEL | yuruyen_kisi | Canlandırma: yürüyen kişi arkadan, uzakta yaklaşan sürü köpeği; kişi durup bekliyor | 0.15 |
| 98 | 157–158 | 9 | COMMONS-DİĞER | cd_dag_yolu | Commons ara: 'Turkey mountain road', 'dirt road pasture' — YEDEK: YG dag_yolu 0,15 | 0.00 |
| 99 | 159–160 | 9 | COMMONS-VİDEO | cv_brol_11 | Wolf b-roll: kurt orman kenarı, insandan uzakta | 0.00 |
| 100 | 161–161 | 4 | COMMONS-FOTO | foto_p31c | Kozan 03: çoban ve kangal yan yana (dost) | 0.00 (paket C) |
| 101 | 162–163 | 6 | GRAFİK | kart_korunmali | Bölüm kartı: 'KURT NEDEN KORUNMALI?' | 0.00 |
| 102 | 164–165 | 11 | COMMONS-DİĞER | cd_dag_orman2 | Commons ara: 'Anatolia forest mountain' — YEDEK: YG dag_orman2 0,15 | 0.00 |
| 103 | 166–167 | 8 | GRAFİK | gr_turkiye_bati | Türkiye haritası, Batı Anadolu vurgusu (Commons boş harita) — YEDEK: GR nokta/çubuk kartı | 0.00 |
| 104 | 168–168 | 7 | COMMONS-VİDEO | cv_brol_12 | Wolf b-roll: kurt yan profil, sakin (genel) | 0.00 |
| 105 | 169–169 | 4 | YZ-GÖRSEL | kapak_kangal_kurt | TEKRAR KULLANIM: kapak görseli (ücretsiz), ağır geri yakınlaşma | 0.00 |
| 106 | 170–170 | 7 | YZ-KLİP | kurt_uzaklasir + klip kurt_uzaklasir_k | Siyah arka: yalnız iki kehribar göz karanlıkta yavaşça uzaklaşıp sönüyor; önde bulanık kangal omzu | 0.50 |
| 107 | 171–171 | 8 | COMMONS-FOTO | foto_p0d | APHIS sürü + kangal 4. kesit | 0.00 (paket C) |
| 108 | 172–173 | 14 | GRAFİK | gr_yol_ozet | Yol haritası özeti: 2 ok soluk, 3. ok altın; alt satır boş (animasyonlu klip önerilir) | 0.00 |
| 109 | 174–175 | 9 | COMMONS-FOTO | foto_p19c + klip foto_p19c_k | Kangal profil, tasma ve bakış ⚠ BY-SA uyarlama: lisans kararı | 0.00 (paket B) |
| 110 | 176–176 | 8 | YZ-GÖRSEL | kurt_yan + klip kurt_yan_k | Gri kurt yan profil gün ışığı, ağzı kapalı; uzun bacak, düz sarkık kuyruk, kehribar göz | 0.15 (paket B) |
| 111 | 177–177 | 5 | COMMONS-FOTO | foto_p14d | Kangal portre | 0.00 (paket C) |
| 112 | 178–179 | 13 | COMMONS-VİDEO | cv_song | 'Song by Wolf at Twilight' (CC BY 4.0, Shiv's fotografia; sessiz): alacakaranlıkta uluyan kurt; yer adı yok | 0.00 |
| 113 | 180–182 | 9 | YZ-GÖRSEL | gunbatimi + klip gunbatimi_k | Gün batımı tepe: kangal + sürü + çoban silueti; sağ yarı boş (bitiş ekranı için); 'Komşunu tanı.' | 0.15 (paket B) |

## Özet (113 sahne ≈ 14,75 dk, ortalama ≈ 7,8 sn)
| Tür | Sahne | Birim $ | Not |
|---|---|---|---|
| COMMONS-FOTO | 39 | 0 | ≈14 farklı fotoğraf, farklı kesit/pan |
| COMMONS-FOTO+KLİP | 2 (paket A) | 0,35 | yalnız PD/CC0 kaynak (lisans notu) |
| COMMONS-VİDEO | 16 | 0 | 12 b-roll alt-klip + Elk + Standing + MacNulty×2 + fotokapan + Hint kurdu |
| COMMONS-DİĞER | 18 | 0 | arama terimleri tabloda; indirmeyi patron yapar; bulunamazsa YZ yedek (en çok +2,7 $) |
| YZ-GÖRSEL | 11 (+1 kapak tekrarı) | 0,15 | |
| YZ-KLİP | 6 | 0,50 | görsel + Kling |
| GRAFİK | 20 (14 kart/çizim + 6 bölüm kartı) | 0 | grafik_kart.py |
Görsel üretimi: 19 resim (11 YG + 5 YK + 3 kapak) = 2,85 $.

## Maliyet seçenekleri (Kling klibi sayısına göre)
| Seçenek | Kling klibi | Görsel+klip | Kapak ek 2 | Yeniden üretim payı | Seslendirme | GENEL TOPLAM |
|---|---|---|---|---|---|---|
| A (zorunlu) | 8 | 5,20 | 0,45 (3 kapak) | 1,8 | 1,5 | **≈ 9,0 $** |
| 20 klip | 20 | 9,4 | 0,45 | 2,2 | 1,5 | **≈ 13,6 $** |
| B (önerilen) | 24 | 10,8 | 0,45 | 2,5 | 1,5 | **≈ 15,3 $** |
| 35 klip | 35 | 14,65 | 0,45 | 3,0 | 1,5 | **≈ 19,6 $** (hedef sınırında) |
| C (hepsi) | 45 | 18,15 | 0,45 | 3,5 | 1,5 | ≈ 23,6 $ (hedefi aşar) |
Kapak: 3 görsel = 0,45 $ (kapak A video 0:00'daki görselle AYNI; çifte ödeme yok). Seslendirme tahmini: 182 cümle ≈ 14,75 dk, 08 kurbağa (9 dk) ≈ 0,5 $ ölçeğinden ≈ 1,0–1,5 $; "tahminlerde 0 sayılıyordu" dersi nedeniyle 3 $'a kadar pay bırak. Daha pahalı seçenek disk çözülmeden anlamsız (≈ 57 GB önbellek).
Öneri: B (24 klip) — kancayı (ilk 90 sn: kapak sahnesi, göz, harita) ve 3 gece canlandırmasını canlandırır; kalan bütçe seslendirme düzeltmeleri ve yeniden üretime kalır.

## Kapak istemleri (hepsi: siyah zemin, önde kangal, arkada karanlıkta yalnız kurt gözleri; `gorseller.json` içinde `kapak_kangal_kurt`, `kapak_kangal_tasma`, `kapak_agil_gece`)
Kapak vaadi = videonun ilk sahnesi (sahne 1 aynı görselin klibi; "Başa dönelim" sahnesinde yeniden kullanılır).
- **A (ana, "KİM KAZANIR?" yazı solda):** One seamless continuous pure black backdrop, no horizontal line, no floor. On the RIGHT half a chest-up portrait (bottom edge at the collar line) of an Anatolian Shepherd dog (Kangal): large powerful dog, short dense pale sand-fawn coat, solid black mask over the muzzle and around the eyes, black drop ears hanging down, dark brown eyes, standing facing the camera at a slight angle, head high, calm alert, mouth closed, wearing a wide steel-studded collar with short blunt conical spikes, cold studio rim light from the left. Far behind it in the pitch-black darkness on the left only two small amber-yellow glowing wolf eyes (no head, no body outline). Left 40% empty black. No text, no blood, no teeth, no contact.
- **B ("ÇİVİLİ TASMA", yazı sağda):** Pure black seamless backdrop. LEFT half: full-bleed extreme close-up of a Kangal's neck and shoulder with the spiked collar razor sharp, fur texture, head turned away; far out of focus upper right darkness: two amber wolf eyes as soft bokeh. Right 40% empty black.
- **C ("GECE YARISI", yazı solda):** Pure black night. RIGHT half: chest-up rim-lit Kangal (same fixed description, spiked collar) facing left; behind it a faint rim-lit wooden fence and barely visible sheep silhouettes; beyond the fence in deep darkness only two amber wolf eyes. Left 40% mostly black.
(Tam metinler gorseller.json'da.)

## Dosyalar ve açık noktalar
- `16-kangal-kurt/sahne_uret.py` (plan verisi + üretici), `sahne_plani_tablo.md` (üretilen tablo), `gorseller.json` (19 istem; `stil` fotogerçekçi belgesel), `klipler.json` (24 klip, "paket" alanlı), `grafikler.json`, `cekimler.json` (paket B taslağı; gerçek video/ham görsel dosyaları olmadan video.py çalışmaz), `hayvan-kanali/grafik_kart.py`.
- Kling ile canlandırma BY-SA fotoğrafları "uyarlama" sayılır (ShareAlike). Paket A'daki 2 CFK yalnız PD/CC0 (APHIS, Kangal female). Paket B'deki BY-SA fotoğraf klipleri tabloda "lisans kararı" uyarısı taşır; karar gelene kadar B'de bunları YZ-klip yap ya da çıkar.
- `Kangal female.jpg` (CC0) ve `Kangal at 6 months old`, `Kangal and Lamb`, `Kangal puppies`, `Working Kangals`, Crufts 2019 temas sayfasında yoktu; görsel inceleme gerekir. Temas sayfası #27–28 dosya adlarıyla eşleştirilemedi (sayfa numaraları JSON'dan kaymış); #29–32 = "Goatherd and his dog, Kozan 01–04" olarak varsayıldı.
- `grafik_isaretleri` cümle numaraları eski taslağa göre kaymış (3, 14, 117); plan içeriğe göre konumlandı.
- `gr_egri` yalnız şekil gösterir (eksende rakam yok).
- `gr_harita_*` için Commons boş harita gerekir.
- Fotokapan 907F süresi Commons'ta 0,04 sn görünüyor (ayrıştırma hatası olabilir); indirilince uzunluk doğrulanmalı.
