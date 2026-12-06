# kaynak_eslesme.md — z11 donan eli karla ovmak (6 Aralık 2026)

Kaynaklar 2026-12-06'da curl ile açıldı, düz metinleri kaynaklar/*.txt dosyalarına adres ve tarihle kaydedildi; alıntılar bu dosyalardan birebir.
Açılamayanlar (proxy 403 / ağ izni yok; listeye GİRMEZ): Mayo Clinic, MedlinePlus, Merck/MSD, Healthline, Harvard Health, StatPearls (reCAPTCHA), Cleveland Clinic newsroom, Children's Pittsburgh. Bu sitelerin "ovmak ek zarar verir" ifadesini yalnız arama özetinde gördüm; sayfayı açmadığım için senaryoda KULLANILMADI.

- N1 https://www.nhs.uk/conditions/frostbite/ — "Frostbite - NHS" (son gözden geçirme 09 Haziran 2025) — açıldı (kaynaklar/www_nhs_uk_conditions_frostbite_.txt)
- D1 https://www.cdc.gov/winter-weather/prevention/preventing-frostbite.html — CDC "Preventing Frostbite" (yayın 15 Mayıs 2024, gözden geçirme 25 Ağustos 2026) — WebFetch ile açıldı (curl 403); kaynaklar/cdc-preventing.txt özet+alıntı
- C1 https://health.clevelandclinic.org/frostbite-101-video — "Frostbite Can Happen in Minutes" (11 Şubat 2020) — açıldı (kaynaklar/clinic-101.txt)

| No | Cümle | Kaynak | Sayfadaki alıntı | Not |
|---|---|---|---|---|
| 1 | Cevap hayır; ama asıl uyarı sonda. | N1, C1, D1 | N1/C1/D1 "ovma" uyarıları | "Asıl uyarı" c6'da karşılanır. |
| 2 | Donan eli karla ovmak iyi fikir gibi durur, ama ovmamalısın. | D1, N1, C1 | D1 "Do not rub the frostbitten area with snow or massage it at all."; N1 "do not rub the affected area"; C1 "Don't rub or massage the frostbitten skin." | "İyi fikir gibi durur" yorum; "çoğu kişi" çıkarıldı. |
| 3 | Çünkü ovmak donmuş dokuya ek zarar verebilir. | D1 | "Do not rub the frostbitten area with snow or massage it at all. This can cause more damage." | İkinci cümle koordinatör alıntısı; WebFetch özetinde ayrıca görülmedi. Kesitte buz kristali yok. |
| 4 | Dur, bitmedi. Eli ateşe ya da radyatöre de tutma. | N1, D1 | N1 "do not use things like a fire, radiator, hot water bottle or heat lamp to warm the affected area"; D1 "Affected areas are numb and can easily burn" | |
| 5 | Doğrusu hemen içeri girmek ve sağlık yardımı almaktır. | N1, D1 | N1 "go indoors or somewhere sheltered as quickly as possible"; "Get medical help if you think you or someone else has frostbite"; D1 "Seek medical attention as soon as possible." | Su adımı videodan çıktı; açıklamada kaynaklı ve çekinceli. |
| 6 | Ağır donmada doku ölebilir; hekime ya da acile git. | N1, C1 | N1 "It can cause the skin and tissue to die (gangrene)"; "Call 999 or go to A&E if: … have hard, frozen skin"; C1 "Deep frostbite … Go to the emergency room immediately." | |

## Açıklama ve sabit yorum
| İfade | Kaynak | Alıntı |
|---|---|---|
| ateşe, radyatöre ya da ısıtıcıya tutma; uyuşan deri kolay yanabilir | N1, D1 | "fire, radiator, hot water bottle or heat lamp" (ısıtıcı = hot water bottle/heat lamp genellemesi) |
| içeri girmek, ılık sıcak olmayan su | N1 | "go indoors…"; "warm (not hot) water" |
| deri sert ve donmuş, şişlik, his kaybı, kabarcık → hekim/acil | N1 | "have hard, frozen skin / swelling and loss of feeling … / blisters filled with blood or a clear or milky fluid" |

## Zayıf noktalar
- D1 yalnız WebFetch özetiyle açıldı (curl 403); "Do not rub … at all" ve "easily burn" tırnaklı döndü, "This can cause more damage." koordinatör alıntısı. Bilgi kontrol sayfadan yeniden doğrulasın.
- Açıklamadaki ılık su cümlesi: N1 ve D1 "warm, not hot water"; D1 "ilk yardım tıbbi bakımın yerini tutmaz" der, açıklamada yazıldı.
- Buz kristali mekanizması kaynaksız; senaryo ve kesitte yok.
