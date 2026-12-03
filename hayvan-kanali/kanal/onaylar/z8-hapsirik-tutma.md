# z8 Hapşırığı tutma — onay kaydı

## Bilgi kontrolü tur 1 (3 Ara gece) — RET (dogruluk 6, guvenlik 8)
- c2 "çatırtı hissetti" yanlış: hasta «popping» hissetti, çıtırtıyı hekim duydu → "patlama hissetti".
- c1 ağız eksik → "Burnunu sıkıp ağzını kapatarak…".
- c7 kip/kişi/ağrı → "Sonra boynun şişerse, ağrırsa ya da zor yutarsan hemen hekime git; sakın tutma."
- Açıklama "İngiltere'de yayımlanan" kaynaksız → "İngiltere'de yaşanan bir vakayı anlatan".
- c6 dirsek: CDC Healthy Habits sayfası eklendi (kaynaklar/cdc_healthy_habits_hapsirik.txt).
- Patron hepsini uyguladı; metin_kontrol 0 hata. Tur 2'ye gönderildi.

## Bilgi kontrolü tur 2 — ONAY (dogruluk 8, guvenlik 9)
- Yeni hata yok. Kanal sahibi (3 Ara): "kaynak işlerini bırak izlenmeye odaklan" → bundan sonra kaynak turu açılmaz, öncelik izlenme (kanca, Beluga katmanı, kapak, ilk itki).

## Görsel giriş denetimi — KABUL (16/16)
- Tur 1: 15 KABUL, s1a RET (tek el, koku jesti gibi). s1a iki elle yeniden üretildi → KABUL. İlk kare s1b (yakın plan, iki el), s1a ikinci çekim.
- Referans ref_adam.jpg'deki kedi kırpıldı (z7 referansında kedi vardı).
- Ses: c6 "hapşırığı" Whisper'da sürekli "hapşırı/apşır" duyuldu → "Tutma, bırak; mendilini ya da dirseğini kullan." (anlam aynı, 0 fark).

## Klip denetimi — 12 KABUL, 2 KIRP → uygulandı
- s1b 1,7 sn sonrası yanak pembe kütleye dönüşüyor → yalnız 0–1,5; c1'in 3. çekimi s1a 1,5–3,0.
- s7a 1,2 sn'de el bulanık kütle → 0–1,0.

## Metin editörü — tur 1 RET (kanca 6, anlatim 7, baslik 8, shorts 6) → tur 2 ONAY (8/8/8/7)
- Süre 29,5 → 25,4 sn; c1 kapağı tekrar etmiyor; son 10 sn tekrarları çıktı; sabit yoruma z7 binge köprüsü.

## Kalite kontrol — tur 1 RET (ses 7, gorsel 7, teknik 6) → tur 2 ONAY (7/8/9)
- "ya da" bölünmesi video.py'de kalıcı düzeltildi (ekran + srt); BASINÇ ARTAR yalnız kesitte; TUTMA, BIRAK! ölçek 1,0; son çekim Karamel + CC0 köpek hapşırığı (#548465).
- ONAY sonrası patron eki: denetçinin "ses kapalı izleyen espriyi kaçırır" notu üzerine son karede gecikmeli "HAPŞUU!" grafiği (video.py "gecikme" alanı). Son kontrol yeniden: BÜTÜN TESTLER GEÇTİ (25,4 sn, -14,6 LUFS, 7/7 cümle).

## Puan: 80/100 → TESLİM (en zayıf: shorts 7, ses 7)
## Beluga ölçümü (kural 8): ilk 10 sn ≈12 ses olayı (+ açılış pop + kesme sesleri), 19 kesme / 20 görsel değişim / 25,4 sn (ort. 1,27 sn), Karamel tepkisi 4, sonda espri karesi. Karşılaştırma: z7 dil–direk (aynı yeni kurallar, Beluga katmanı yok).
## Teslim: teslim/z8-hapsirik-tutma/ (cmp doğrulandı)
- Kanal sahibi düzeltmesi (3 Ara gece): c2 → 'Zor yutar oldu. Neden mi?'; son kontrol yeniden GEÇTİ (25,1 sn); teslim kopyası güncellendi.
