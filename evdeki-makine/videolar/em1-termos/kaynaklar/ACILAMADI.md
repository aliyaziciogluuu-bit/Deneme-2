# Açılamayan kaynaklar (2026-12-06, curl -sSL -m 30)
Hata her seferinde: `curl: (56) CONNECT tunnel failed, response 403` (ajan proxy'si alan adını reddetti; engel Evdeki Makine'ye değil oturumun ağ politikasına ait).

| Adres | Hata |
|---|---|
| https://www.britannica.com/technology/vacuum-flask | proxy 403; kanal sahibi: Britannica site tarafında 403 veriyor, tekrar denenmedi, dolanılmadı; kaynak listesinden çıkar |
| https://britannica.com/print/article/621382 | proxy 403 |
| https://www.explainthatstuff.com/vacuumflasks.html | ilk denemede proxy 403; izin sonrası AÇILDI (bkz. 02_explainthatstuff_vacuumflasks.md) |
| https://home.howstuffworks.com/thermos.htm, thermos1.htm, thermos2.htm, thermos3.htm | izin sonrası HTTP 202, gövde 0 bayt (iki denemede de boş); içerik gelmedi, AÇILAMADI sayıldı |
| hyperphysics.phy-astr.gsu.edu, energy.gov, nist.gov, nasa.gov, sciencing.com, consumerreports.org, wirecutter.com, thermos.com, zojirushi.com, stanleybrand.com, sciencedirect.com, mdpi.com, instructables.com, wikibooks.org, api.crossref.org | proxy ile bağlantı kurulamadı (000/403) |

Açılanlar: en.wikipedia.org ve (izinle) explainthatstuff.com. Engelli alan adlarına yan yoldan (arşiv/önbellek siteleri) gidilmedi.
Bu kaynaklar senaryo.json "kaynaklar" listesinde duruyor ama AÇILMADI; kural gereği listeden çıkarılmalı (senaryo değiştirilmedi).
