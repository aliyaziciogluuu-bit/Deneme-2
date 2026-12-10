# Rakip takip

Dört kanalın rakiplerini YouTube'un herkese açık kanal sayfalarından izler.

- `rakipler.json`: hangi kanalın hangi rakipleri izlendiği.
- `takip.py`: son videoları ve izlenmeleri çeker, `veri/TARİH.json` olarak saklar,
  `rapor/TARİH.md` yazar. Raporda her rakip için abone sayısı, Shorts ve uzun video
  medyanı, kendi medyanının 3 katını geçen "patlayan" videolar ve önceki görüntüden beri
  en hızlı büyüyen videolar bulunur.
- Çalıştırma: `python3 takip.py` (yalnız www.youtube.com erişimi gerekir).

Sayılar YouTube'un yuvarladığı değerlerdir (ör. "1,2 Mn"). Kanal sayfası yalnız son
~30 uzun videoyu ve ~48 Shorts'u gösterir; patlama, bu örnekteki medyana göre hesaplanır.
