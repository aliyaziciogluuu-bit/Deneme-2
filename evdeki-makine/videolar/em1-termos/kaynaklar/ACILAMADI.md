# Açılamayan kaynaklar (2026-12-06, curl -sSL -m 30)
Hata her seferinde: `curl: (56) CONNECT tunnel failed, response 403` (ajan proxy'si alan adını reddetti; engel Evdeki Makine'ye değil oturumun ağ politikasına ait).

| Adres | Hata |
|---|---|
| https://www.britannica.com/technology/vacuum-flask | proxy 403 |
| https://britannica.com/print/article/621382 | proxy 403 |
| https://www.explainthatstuff.com/vacuumflasks.html | proxy 403 |
| https://home.howstuffworks.com/thermos.htm | proxy 403 |
| hyperphysics.phy-astr.gsu.edu, energy.gov, nist.gov, nasa.gov, sciencing.com, consumerreports.org, wirecutter.com, thermos.com, zojirushi.com, stanleybrand.com, sciencedirect.com, mdpi.com, instructables.com, wikibooks.org, api.crossref.org | proxy ile bağlantı kurulamadı (000/403) |

Yalnızca en.wikipedia.org açıldı. Engelli alan adlarına yan yoldan (arşiv/önbellek siteleri) gidilmedi.
Bu kaynaklar senaryo.json "kaynaklar" listesinde duruyor ama AÇILMADI; kural gereği listeden çıkarılmalı (senaryo değiştirilmedi).
