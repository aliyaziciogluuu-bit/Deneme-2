# kaynak_eslesme.md — z9 sivilce tehlike üçgeni (5 Aralık 2026, ağ izni sonrası yeniden kuruldu)

Açılan kaynaklar (kaynaklar/ içinde, adres + tarih + başlıkla; açılış 2026-12-05):
- C1 `cleveland_danger_triangle.txt` — https://health.clevelandclinic.org/danger-triangle — sayfa başlığı (title): "What Is the Danger Triangle on the Face?"; sayfa başlığı (h1): "What Is the ‘Danger Triangle of the Face’?", 25 Şubat 2022, Dr. Alok Vij (dermatolog). KÜNYE DÜZELTME: senaryo.json'daki "Danger Triangle of the Face: Why You Shouldn't Pop Pimples There" sayfada YOK (alt başlık: "Why you shouldn’t pop a pimple on your nose or near your mouth").
- C2 `cleveland_pimple_popping.txt` — https://health.clevelandclinic.org/pimple-popping-101-how-to-safely-zap-your-zits — "Pimple Popping: Is It Ever OK To Do It?"
- C3 `cleveland_acne.txt` — https://my.clevelandclinic.org/health/diseases/12233-acne — "Acne: Types, Causes, Treatment & Prevention"
- A1 `aad_deep_pimple.txt` — https://www.aad.org/public/diseases/acne/diy/treat-deep-painful-pimple — "Tips to treat a deep, painful pimple" (sayfa içi başlık: "Treating deep, painful pimples: Dermatologist tips"). KÜNYE/ADRES DÜZELTME: senaryo.json'daki "How to treat a deep, painful pimple" ve adres (everyday-care/...) yok/404.
- W1 `wikipedia_danger_triangle.txt` — "Danger triangle of the face - Wikipedia" (ikincil)
- W2 `wikipedia_cavernous_sinus_thrombosis.txt` — "Cavernous sinus thrombosis - Wikipedia" (ikincil)
- W3 `wikipedia_furuncle.txt` — "Boil - Wikipedia" (ikincil, çıban)
- N1 `nhs_eye_pain.txt` — NHS "Eye pain" (https://www.nhs.uk/symptoms/eye-pain/). NHS'nin kavernöz sinüs trombozu sayfası YOK (adres bu sayfaya yönlendi). NHS "Acne" da açıldı (`nhs_acne.txt`, "Acne - NHS").
- Açılamayan: StatPearls (reCAPTCHA), Healthline, Henry Ford, National Geographic; Mayo (denenmedi, izin dışı). Bunlar listeye girmez.

## Güncel 6 cümle

| No | Cümle | Kaynak | Sayfadaki alıntı (birebir) | Durum | Öneri (≤10 kelime) |
|---|---|---|---|---|---|
| 1 | Buraya yüzün tehlike üçgeni deniyor. | C1; W1 | C1: "The section of your face from the bridge of your nose to the corners of your mouth is sometimes known as the “danger triangle of the face,” or even the “triangle of death.”" W1: "consists of the area from the corners of the mouth to the bridge of the nose, including the nose and maxilla." | TAMAM | (gerek yok) |
| 2 | Nadir ama buradaki sivilce gözünü tehlikeye atabilir. Neden mi? | C1; W2 | C1: "In very rare cases, an infection of the face can lead to septic cavernous sinus thrombosis, a blood clot in your cavernous sinus." / "Don’t panic: You’re probably not going to die from popping a pimple on your nose. But technically speaking, it’s possible." W2: "decreased visual acuity and blindness may occur from venous congestion within the retina." | KISMEN | "Çok nadir ama ciddi enfeksiyon yayılabilir." Not: C1 komplikasyon listesinde GÖRME KAYBI yok (beyin apsesi, menenjit, inme, göz kası felci "paralysis of your eye muscles"); görme kaybı yalnızca Wikipedia'da. "Gözünü" yerine "beynini" ya da "göz kaslarını". |
| 3 | Çünkü buradaki damarlar gözün arkasına bağlanır; mikrop yayılabilir. | C1; W1 | C1: "your cavernous sinus, a network of large veins located behind your eye sockets." / "has a small but not impossible chance of traveling from your face right to your brain". W1: "veinous communication (via the ophthalmic veins) between the facial vein and the cavernous sinus." | TAMAM (gözün arkası = "behind your eye sockets", yani göz çukurlarının arkası; damarlar "göz damarlarıyla" sinüse bağlanıyor). "Mikrop yayılabilir" TAMAM. Çekince: W1 "only severe facial infections (e.g., nasal abscess) can lead to a deeper central nervous system infection complication." | İsteğe bağlı: "göz çukurunun arkasına" |
| 4 | Sıkma; ılık bez koy, geçmezse dermatoloğa git. | A1; C1; C2 | A1: "Hands off — do not try to pop a deep, painful pimple." / "Apply a warm, damp washcloth to try to bring a pimple to a head." / "If your deep, painful pimple doesn’t go away after following these tips, or if you develop multiple deep, painful pimples, partner with the acne expert, a board-certified dermatologist." C1: "Apply a warm compress." / "See a dermatologist." | TAMAM (sıkma, ılık bez, dermatolog). Çekince: A1 "derin, ağrılı sivilce" için; C1 üçgen için aynı öneriyi veriyor (C1 "hot (not scalding) water … 10 to 15 minutes"; A1 "10-15 minutes, three times daily"). Cümlede süre yok, sorun yok. | (gerek yok) |
| 5 | Göz çevresi şişerse ya da ateşlenirsen beklemeden hekime git. | W2; C1; N1 | W2: "Classic presentations are abrupt onset of unilateral periorbital edema, headache, photophobia, and bulging of the eye (exophthalmos)." / "Fever, tachycardia and sepsis may be present." / "This infection is life-threatening and requires immediate treatment". C1: "you may start to feel more systemically ill — a fever, shaking, chills. If this starts to happen, see a doctor as soon as you can for diagnosis and treatment." N1 (göz ağrısı genel): "changes to your vision, like blurring, how you see colour or loss of vision" | TAMAM (şişlik W2; ateş W2 ve C1; "doctor as soon as you can" C1). KISMEN yalnız açıklamadaki "şiddetli baş ağrısı" ve "görme değişikliği": W2 "headache", "decreased visual acuity"; "şiddetli" kaynakta yok. NHS kavernöz sinüs sayfası yok; senaryo.json "NHS … belirtileri" dayanağı DOĞRULANAMADI. | Açıklamada "şiddetli baş ağrısı" yerine "baş ağrısı". Dayanağı W2 + C1 yaz, NHS çıkar. |
| 6 | Erken fark edilirse tedavisi var; en kolayı hiç sıkmamak. | C1 | "Septic cavernous sinus thrombosis used to be an almost certain death sentence, but thanks to antibiotics, it’s now typically treatable as long as it’s caught in time." | TAMAM ("zamanında yakalanırsa genelde tedavi edilebilir"). "En kolayı hiç sıkmamak" bilgi değil tavsiye; C1: "Honestly, you should always avoid popping pimples". Çekince: W2 "mortality rate of less than 20% in areas with access to antibiotics" → "tedavi edilebilir ama ölüm riski sıfır değil" kapak/yorumda "garanti" izlenimi verilmemeli. | (gerek yok) |

## Açıklama ve künye cümleleri

| Cümle (açıklama) | Kaynak | Alıntı | Durum | Öneri |
|---|---|---|---|---|
| "Sağlık kaynaklarında 'yüzün tehlike üçgeni' diye anılan bu bölge" | C1 | "sometimes known as the “danger triangle of the face,”" | TAMAM | — |
| "göz damarları üzerinden gözlerin arkasındaki kavernöz sinüs denen damar ağına bağlanır" | W1, C1 | W1 "(via the ophthalmic veins) between the facial vein and the cavernous sinus"; C1 "a network of large veins located behind your eye sockets" | TAMAM | — |
| "Sivilceyi sıkmak mikrobu derinin içine itebilir" | C1, A1, W3 | C1: "whenever there’s a violation of the skin and interaction with bacteria, there’s always a possibility for infection". A1: "picking at or squeezing an acne nodule or cyst can make it more noticeable and increase your risk of infection, discoloration, and scarring". W3: "squeezing or cutting should not be attempted at home, as this may further spread the infection." | KISMEN: "mikrobu içeri itmek" birebir hiçbir sayfada yok. | "Sıkmak enfeksiyon riskini artırır." (A1) |
| "çok nadiren enfeksiyon … gözün arkasına ulaşıp pıhtıya yol açabilir" | C1 | "In very rare cases, an infection of the face can lead to septic cavernous sinus thrombosis, a blood clot in your cavernous sinus." | TAMAM (pıhtı, çok nadir); "gözün arkasına" C1 "behind your eye sockets" | — |
| "Bugün antibiyotiklerle tedavi edilebilir ama erken fark etmek önemlidir." | C1 | "thanks to antibiotics, it’s now typically treatable as long as it’s caught in time." | TAMAM | "genelde tedavi edilebilir" çekincesi eklenebilir |
| "ellerini yüzünden uzak tut" | A1 | "Hands off — do not try to pop a deep, painful pimple." | TAMAM (mecazi "hands off") | — |
| "Ilık ıslak bez koy; geçmeyen ya da ağrılı sivilce için dermatoloğa git" | A1 | "Apply a warm, damp washcloth…" / "doesn’t go away … partner with the acne expert, a board-certified dermatologist." | TAMAM | — |
| "sivilcenin çevresinde artan kızarıklık ve şişlik" | C1 | "The infection may start to get bigger, spreading to cover more of an area" | KISMEN ("kızarıklık" yok; "enfeksiyon büyüyebilir, daha geniş alana yayılabilir") | "Enfeksiyon büyüyüp yayılırsa" |
| "kararı hekim verir" | — | — | Kaynak gerekmez (çekince). | — |

## Özet bulgular
- Kritik düzeltme: kavernöz sinüs "gözün arkası" Cleveland Clinic'te var ("behind your eye sockets"), önceki KARŞILIK YOK kalktı. Dermatolog ve ılık kompres artık TAMAM (C1, A1).
- Hâlâ zayıf: (a) "görme kaybı" yalnızca Wikipedia'da (C1 listesinde yok); (b) "sıkmak mikrobu içeri iter" birebir yok, alternatif "enfeksiyon riskini artırır"; (c) NHS CST sayfası yok, "NHS belirtileri" dayanağı doğrulanamadı; (d) tüm sayfa künyeleri `senaryo.json`'da düzeltilmeli.

## Senaryo.json kaynaklar listesi için güvenli öneri (yalnız açılanlar, künye sayfadan)
- Cleveland Clinic, "What Is the Danger Triangle on the Face?" (25 Şubat 2022): https://health.clevelandclinic.org/danger-triangle
- American Academy of Dermatology, "Tips to treat a deep, painful pimple": https://www.aad.org/public/diseases/acne/diy/treat-deep-painful-pimple
- Cleveland Clinic, "Pimple Popping: Is It Ever OK To Do It?": https://health.clevelandclinic.org/pimple-popping-101-how-to-safely-zap-your-zits
- Wikipedia (ikincil), "Danger triangle of the face" ve "Cavernous sinus thrombosis"
- ÇIKAR: Healthline, Henry Ford, National Geographic (açılmadı), NHS "Cavernous sinus thrombosis" (sayfa yok).
