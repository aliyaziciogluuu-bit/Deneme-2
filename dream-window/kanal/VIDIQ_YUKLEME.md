# Shorts'u vidIQ ile buluttan yükleme (kanal sahibinin isteği, 22 Aralık 2026)

Kanal sahibi "buradan yapabileceğin her şeyi sen yap" dedi. vidIQ'nun yayınlama aracıyla Shorts'lar bulut oturumundan Dream Window kanalına yüklenip planlanır. Bilgisayar paketine yalnızca 4K uzun videolar kalır.

## Adımlar (her Shorts için)

1. Tekrar testi: `python3 kontrol.py <sahne>/<anahtar>.mp4 --sure <süre> --en-az <süre>`. "SORUN" derse yükleme.
2. `vidiq_video_upload` > `localFile` (mutlak yol, bayt, video/mp4). Dönen komutu Bash'te çalıştır, sonra `uploadId` ile çağırıp `ready` gör.
3. `vidiq_social_post_draft_create`:
   - Kanal: Dream Window `UCK2fa4iuXbP4k4eycHs_09w`. Asla "Avludaki Komşular" değil.
   - `title` ve `text`: `<anahtar>_yukleme.txt` içindeki TITLE ve DESCRIPTION, aynen.
   - `privacyStatus: public`, `publishAt: <tarih>T19:30:00+03:00`, `containsSyntheticMedia: false` (kanal sahibinin onayı, 22 Aralık).
4. Taslağı kanal sahibine göster, onay gelince `vidiq_social_post_publish` (postId + son revision). Ücretsiz.
5. `vidiq_social_post_status` ile `completed` ve video kimliğini gör.
6. `kanal/takvim.json`'da o günün `shorts` alanını kaldır, `planli_shorts: true` yap, nota video kimliğini ve İlgili video talimatını yaz.

## Dikkat

- `draft_update` ile tek alan değiştirince `publishAt` silinebiliyor (22 Aralık'ta oldu). Güncellemede `publishAt` ve `privacyStatus`'u her seferinde yeniden gönder ve dönen `scheduledFor`'u kontrol et.
- vidIQ şunları yapamaz, kanal sahibine kalır: İlgili video bağlama, yorum sabitleme, oynatma listesi, bitiş ekranı.
- vidIQ sınırı yaklaşık 4 GB: birleştirilmiş 8 saatlik 4K videolar bilgisayardan yüklenmeye devam eder.

## Yüklenenler

| Tarih | Shorts | YouTube |
|---|---|---|
| 2026-12-31 19:30 | 14-new-year-loft / shorts2 (POV) | qqFI-YXKqtk |
