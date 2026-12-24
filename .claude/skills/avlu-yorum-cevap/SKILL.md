---
name: avlu-yorum-cevap
description: Avludaki Komşular videolarına gelen YouTube, TikTok ve Instagram yorumlarına cevap taslağı yazar — yorumu doğru okur, videonun gerçekte ne söylediğine bakar, kibar ve soruyla biten, kaynakta olmayan bilgi eklemeyen bir cevap önerir; yorumlardan konu adayı ve yöresel ad toplar. Kanal sahibi yorum ekran görüntüsü gönderdiğinde, "ne cevap verelim", "bu yoruma cevap yaz", "adam ... diyor" dediğinde kullan.
---

# Avludaki Komşular – yorum cevaplama

Yeni kanalda her yorum ve cevap, platforma "bu video konuşturuyor" sinyalidir. Cevabı kanal sahibi yazar; Claude taslak verir. Kanal sahibi Türkçe, teknik değil.

## Akış
1. **Yorumu doğru oku.** Türkçe yorumlarda noktalama çoğu zaman yoktur; cümleyi iki türlü bölmeyi dene ve hangisinin videoya cevap olduğuna bak. (2 Ara dersi: "Kargaların hepsi öyle yeri fark etmez" = "Hangi ülke olursa olsun bütün kargalar böyledir", yani videonun "Türkiye'de yaşamıyorlar" cümlesine itiraz — "hepsi aynı değil" diye okunmamalıydı.) Emin değilsen iki okumayı da söyle, kanal sahibine sor.
2. **Videonun söylediğine bak:** ilgili `senaryo.json` cümleleri (`grep -rl "<başlık>" hayvan-kanali --include=senaryo.json`) ve `kaynak_eslesme.md`. Cevap videoyla çelişmez.
3. **Yorum türünü belirle ve kalıbı uygula:**
   - **Doğru itiraz / kısmen haklı:** hak ver → videonun neyi kapsadığını bir cümleyle söyle → soru. ("Haklı olabilirsin 👍 … Senin çevrende … ?")
   - **Yanlış bilgi iddiası (yorumcu yanılıyor):** kibarca kaynağa dayan, tartışmaya girme; "Kaynakta şöyle geçiyor: … Sen nerede duymuştun?"
   - **Videoda gerçek hata yakaladı:** teşekkür et, kanal sahibine söyle; gerekirse sabit yorumla düzeltme öner (videoyu silme/yeniden yükleme yok).
   - **Kişisel deneyim / hikâye:** teşekkür + merak sorusu.
   - **Yöresel ad:** teşekkür + "başka hangi adlar var?"; adı `hayvan-kanali/kanal/etkilesim.md` "Yöresel adlar" bölümüne ekle.
   - **Tehlikeli durum (ısırık, zehirlenme, yaralı hayvan):** tek kısa yönlendirme — insan için "hemen sağlık kuruluşuna / acil servise", hayvan için "veteriner hekime", yaban hayvanı için "bölgendeki Doğa Koruma ve Milli Parklar şube müdürlüğüne". Telefon numarası, bakanlık adı ve zehir danışma merkezi adı yazılmaz.
   - **Hakaret / spam:** cevap verme; "gizle" ya da "sil" öner.
4. **Taslak ver:** biri normal (2–3 cümle), biri kısa (1–2 cümle). İkisi de soruyla biter, en fazla 1–2 emoji.
5. **Doğrulanmamış bilgi:** kaynağını bu oturumda açıp okumadığın bir bilgiyi cevaba koyacaksan ölçülü yaz ("benzer sonuçlar görüldü") ve kanal sahibine "hafızadan, kaynağını açmadım" de. Şüpheliyse hiç ekleme.
6. **Kaydet:** konu fikri çıkarsa `hayvan-kanali/kanal/fikirler.json`'a değil, `avlu-konu-avcisi` aday listesine (`kanal/konu_adaylari.md`) yorum kaynağıyla ekle. Kaydet ve gönder.

## Kurallar
- Kanal sahibinin kişisel bilgisi (ad, e-posta, telefon) cevaba girmez; yorumcunun kullanıcı adı cevapta tekrarlanmaz.
- Asla küçümseme, alay, "yanlış biliyorsun" yok. Yorumcuya her zaman bir kapı bırak (soru).
- İlk 1–2 saatteki yorumlara hızlı cevap önemli: kanal sahibine "kalp de bırak" hatırlat.
- Detaylı topluluk işi (sabit yorumlar, topluluk gönderileri) için `avlu-topluluk` ajanı kullanılabilir.

## Ek kurallar (22.12.2026 23:06)
Avlu için ayrıca oku: `.claude/skills/avludaki-komsular-yeni-video/references/dis_rehberler.md` (kanca B, tempo C, başlık D, Instagram açıklaması E, yorum F, outlier G bölümleri). Kanal kararlarıyla çelişen öneriler orada ayrıca listeli; onları uygulama.
