# Deneme 2 – Kaptaş, köçek kedi
01.01.2027 16:53–17:08, kanal sahibi Kaptaş'ın 1 dakikalık ekran kaydını gönderdi (16:58). Format denemesi, Avlu için değil. 0 $.

- 18 sn, 9:16: etekli köçek kedi, davulcu, zurnacı, gelin, teyze.
- Şaka: köçek gitgide hızlı döner → pervane gibi havalanır → herkes yukarı bakar, sessizlik → düşer, eteği başına geçer → "dum-tek" ile etek iner, gözler fırıl, yıldızlar.
- Ezgi kayıttan yalnız NOTA olarak çıkarıldı (3 tekrar üst üste, ölçü 1,1776 sn = 8 birim). Kaydın sesi, fotoğrafı ve sözleri kullanılmadı.
- **YAYINDAN ÖNCE:** ezginin anonim olduğu doğrulanacak (kaydın adı: Fahrettin Korkmaz, "Kaptaş (Full)", Subaşı Yapım 2022). Doğrulanmadan yayın yok.
- Sesler: Freesound CC0 730100, 730098 (Sadiquecat), 828045 (AlexisAndrews).

## Söz söyleyen sesler (01.01.2027 17:17, kanal sahibi: "Sesler böyle olsa güzel olmaz mı", @ayi_qrupu röportaj videosu)
- Miyav yerine söz: espeak-ng (ücretsiz, bilgisayarda çalışır) Türkçe cümleyi söyler → WORLD ile perde ezgiye oturtulur, ünlüler uzatılır, kedi gibi inceltilir. Kod: muzik.py `sarki()` ve `konus()`.
- Sözler: ilk dize türküden ("Kaptaşın altı bayır"), kalanı bizim. Köçek başrol, gelin ve teyze karşılık verir. Ekranda altyazı (renk = kim söylüyor).
- Ölçüm (Whisper): konuşma anlaşılıyor, şarkı bölümü tek başına tam anlaşılmıyor → altyazı şart.
- **01.01.2027 17:27 – Chimera çalıştı** (kanal sahibi: "o program … çalıştır", 17:25). github.com/jamesondh/chimera-vocal-synth, sürüm 15fe6d2, MIT. Derleme: `cargo build --release -p chimera-cli`; `chimera render notes dosya.json çıktı child|female|male` (lang "tr", '-' = ünlü sonraki notada sürer) ve `chimera render turkish`. Şarkı ve konuşmalar artık bununla; espeak sürümü bırakıldı. Ölçülebilen notalarda perde hedefle aynı. Köçek=male, gelin=child, teyze=female.
- 01.01.2027 17:43: video bitti (20,5 sn), kanal sahibine gönderildi; kararı bekleniyor.
