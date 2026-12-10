---
name: model-test-lab
description: Görsel, video ve ses üretim modellerini/araçlarını aylık olarak aynı istemle karşılaştırır (kalite, karakter tutarlılığı, hareket, süre, saniye başı maliyet, lisans) ve her kanal için hangi aracın kullanılacağını önerir. Test üretimi para harcar, önce onay ister. "Model testi", "hangi araç daha iyi", "Kling mi Seedance mi" dendiğinde kullan. Argüman: kanal + karşılaştırılacak araçlar.
---

# Model test laboratuvarı

1. Mevcut durum: kanalın araç listesi (`KANAL/kanal/araclar.md` ya da `araclar/`), video başı maliyet.
2. Test tasarımı: kanalın tipik 1 sahnesi için tek sabit istem (+ referans görsel), 2–4 araç; her araçta aynı süre ve en-boy. Tahmini toplam maliyeti hesapla → kanal sahibinden onay al; onaysız üretim yok.
3. Değerlendirme (0–10): görsel kalite, karakter/stil tutarlılığı, hareket doğallığı, istem sadakati, artefakt, saniye başı maliyet, ticari lisans ve yapay içerik etiketi gerekliliği.
4. Kör karşılaştırma: dosyaları A/B/C diye adlandır, kullanıcıya hangisini beğendiğini sor, sonra eşleştir.
5. Karar: "değiştir / değiştirme / yalnız şu sahne türü için kullan". Değişiklik kanal kural dosyasına kanal oturumu tarafından ve sahip onayıyla işlenir.
6. Kayıt: `raporlar/model-test/YYYY-AA_kanal.md`.

## Ortak bağlam
- Kanallar ve klasörleri: Avludaki Komşular `hayvan-kanali/kanal/`, Zaman Kapsülü `zaman-kapsulu/kanal/`, Evdeki Makine `evdeki-makine/kanal/`, Dream Window `dream-window/kanal/`. Klasör bu dalda yoksa ilgili kanalın dalından (`git fetch` + `git show dal:yol`) oku; yazma işini kanalın kendi oturumuna bırak.
- Canlı veri: Windsor.ai MCP, `youtube` bağlayıcısı. Hesaplar: Avlu 124319, Dream Window 124320, Zaman Kapsülü 173841, Evdeki Makine 173844. Deneme planı yalnız son 30 günü verir; YouTube Analytics 2–3 gün gecikir. `traffic_source` alanındaki ADVERTISING izlenmeleri organik başarı sayılmaz.
- "Herkes Merak Eder mi?" (HM) testi: sen/ben, tek cümle (terimsiz), şaşırtma, görsel kanca, paylaşma; her biri 0–2. Kanal sahibinin eşiği ≥9.
- Patlama sırları: ilk karede sonuç; ilk cümle tezat/efsane; önce tehlike sonra çözüm; 2,5–3,3 sn kesme + hareketli kamera; kelime kelime kalın sarı vurgulu altyazı; son kare ilk kareye döner, kapanış sorusu yalnız ekran yazısı (seslendirilmez).
- Kırmızı çizgiler: Zaman Kapsülü'nde siyaset, fiyat/enflasyon karşılaştırması, gerçek ünlü yok; Evdeki Makine'de gaz/elektrik/basınç tamir tarifi ve yapay tehlike yok; kanallar arası tanıtım yok; kişisel veri dış servise gitmez.
- Para harcayan her adım (görsel/video/ses üretimi, vidIQ kredisi, reklam) kanal sahibinin o işe özel onayını ister. Kanal oturumunun kuralı onayı doğrudan sahibinden istiyorsa onu çiğneme.
- Çıktı dili Türkçe (Dream Window içerik metinleri İngilizce). Kullanıcıya kısa, tablolu özet ver.
