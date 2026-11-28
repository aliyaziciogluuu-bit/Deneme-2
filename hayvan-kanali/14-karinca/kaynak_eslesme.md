# Kaynak eşleme – 14-karinca (73 cümle, 1 tabanlı)

Biçim: `cümle no → kaynak bağlantısı → arşiv dosyası → «kaynakta geçen ifade (özgün dilde)» → durum`. Her ifade `kaynaklar/` altındaki arşiv dosyasında boşluk, noktalama ve büyük-küçük harf yok sayılarak aranır: `python3 -I kaynak_dogrula.py` (bu klasörde) bu dosyayı okuyup her satırı arşivde doğrular; son sonuç en altta. Bütün sayfalar 28 Kasım 2026'da curl ile açılıp kaydedildi; "açıldı" = tam metin arşivde. Vikipedi arşivlerinde dipnot numaraları ([ 12 ] gibi) ve 'değiştir' bağlantıları ayıklandı, metin başka şekilde değişmedi.

Bu ortamdan açılabilen siteler: dergipark.org.tr, en/tr.wikipedia.org, api.inaturalist.org, ipm.ucanr.edu (UC IPM Pest Notes pn7411 ve pn7487). Açılamayan (ağ izin listesi dışı, 403/bağlantı kurulamadı; hiç kullanılmadı): extension.psu.edu, edis.ifas.ufl.edu, royalsocietypublishing.org (Diez ve ark. 2014), ijbs.com (Sun ve Zhou 2013), pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, ncbi.nlm.nih.gov/books (reCAPTCHA), tubitak.gov.tr, antwiki.org, antweb.org, mdpi.com, nature.com, springer, wiley, science.org, nhs.uk, mayoclinic.org, medlineplus.gov, cdc.gov (403). Telefon numarası yok; kurum olarak yalnızca sağlık kuruluşu, acil servis ve hekim anıldı.

## Kaynaklar (arşiv dosyası, durum)

- ANT: https://en.wikipedia.org/wiki/Ant → `en_vikipedi_ant.txt` — açıldı (2026-11-28)
- PH: https://en.wikipedia.org/wiki/Pharaoh_ant → `en_vikipedi_pharaoh_ant.txt` — açıldı (2026-11-28)
- NEC: https://en.wikipedia.org/wiki/Necrophoresis → `en_vikipedi_necrophoresis.txt` — açıldı (2026-11-28)
- FIRE: https://en.wikipedia.org/wiki/Fire_ant → `en_vikipedi_fire_ant.txt` — açıldı (2026-11-28)
- KEK: https://dergipark.org.tr/en/download/article-file/2854599 → `kekillioglu_bicak2022_ejosat.txt` — açıldı (2026-11-28)
- UCRIFA: https://ipm.ucanr.edu/PMG/PESTNOTES/pn7487.html → `uc_ipm_pn7487_rifa.txt` — açıldı (2026-11-28)
- JEM: https://dergipark.org.tr/tr/pub/jemcr/article/1614170 → `sahin_kaban2025_jemcr.txt` — açıldı (2026-11-28)
- LN: https://en.wikipedia.org/wiki/Lasius_niger → `en_vikipedi_lasius_niger.txt` — açıldı (2026-11-28)
- TTERM: https://tr.wikipedia.org/wiki/Termit → `tr_vikipedi_termit.txt` — açıldı (2026-11-28)
- TERM: https://en.wikipedia.org/wiki/Termite → `en_vikipedi_termite.txt` — açıldı (2026-11-28)
- IPM: https://en.wikipedia.org/wiki/Integrated_pest_management → `en_vikipedi_integrated_pest_management.txt` — açıldı (2026-11-28)
- UCANT: https://ipm.ucanr.edu/PMG/PESTNOTES/pn7411.html → `uc_ipm_pn7411_ants.txt` — açıldı (2026-11-28)
- ek arşiv (cümlede doğrudan kullanılmadı): Vikipedi Nuptial flight, Alate, Trophallaxis, Myrmecochory, Formic acid, Solenopsis geminata, Red imported fire ant, Türkçe Vikipedi Karınca ve Formik asit; iNaturalist Türkiye Solenopsis ve Monomorium pharaonis gözlem dökümü (`inat_*.json`); Kekillioğlu ve Bıçak 2022 PDF'i (`kekillioglu_bicak2022_ejosat.pdf`) — açıldı (2026-11-28)

## Cümleler

**1.** Sabah mutfağa giriyorsun ve tezgâhta tek bir karınca görüyorsun.
- 1 → kaynak gerekmiyor → — → sahne kurulumu; bilgi iddiası yok
**2.** Birkaç dakika sonra aynı yerde upuzun bir sıra var.
- 2 → kaynak gerekmiyor → — → sahne kurulumu; kaynak iddiası yok (aşağıdaki iz anlatımı 8–10)
**3.** Karınca ısırır mı?
- 3 → kaynak gerekmiyor → — → başlık sorusu
**4.** Karınca ısırabilir; birçok tür ayrıca sokuyor ya da kimyasal püskürtüyor.
- 4 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «Ants attack and defend themselves by biting and, in many species, by stinging often injecting or spraying chemicals» → açıldı
**5.** Vikipedi'ye göre evlerde sorun çıkaran firavun karıncasının iğnesi işlevsiz.
- 5 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «Pharaoh ant workers have a non-functional stinger used to generate pheromones» → açıldı
- 5 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «Pharaoh ants have become a serious pest in almost every type of building» → açıldı
**6.** Peki tek bir karınca bütün sırayı nasıl çağırdı?
- 6 → kaynak gerekmiyor → — → soru
**7.** Önce sırayı çağıran kokuyu, sonra ölüleri neden taşıdıklarını göreceksin.
- 7 → kaynak gerekmiyor → — → merak vaadi; ilgili cümleler 8–10 ve 19–27
**8.** Grup hâlinde yiyecek toplayan türlerde, yiyeceği bulan karınca dönüşte yere bir iz bırakıyor.
- 8 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «In species that forage in groups, a forager that finds food marks a trail on the way back to the colony» → açıldı
**9.** Bu iz bir koku; diğer karıncalar onu takip ediyor ve yiyecekle dönerken izi güçlendiriyor.
- 9 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «they use the soil surface to leave pheromone trails that may be followed by other ants» → açıldı
- 9 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «this trail is followed by other ants, these ants then reinforce the trail when they head back with food to the colony» → açıldı
**10.** Yiyecek bitince dönenler iz bırakmıyor ve koku yavaş yavaş siliniyor.
- 10 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «When the food source is exhausted, no new trails are marked by returning ants and the scent slowly dissipates» → açıldı
**11.** Peki iz yalnızca "gel" mi diyor?
- 11 → kaynak gerekmiyor → — → soru
**12.** Firavun karıncası, bir yolun işe yaramadığını da koku bırakarak haber veriyor.
- 12 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «it will release this repellent pheromone, which will warn others and cause them to look elsewhere» → açıldı
**13.** Vikipedi'ye göre böyle bir uyarı kokusu kullandığı ilk bulunan karınca bu.
- 13 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «Pharaoh ants were the first species found to use a negative trail pheromone» → açıldı
**14.** Böyle bir yanlışı her hafta düzeltiyoruz; sıradakini kaçırmamak için abone ol.
- 14 → kaynak gerekmiyor → — → kanalın sabit vaadi (buyume_kurallari 13)
**15.** Salı ve cumartesi akşamı yeni komşu geliyor.
- 15 → kaynak gerekmiyor → — → kanalın sabit vaadi (buyume_kurallari 13)
**16.** Karınca eve dönüş yolunu nasıl buluyor?
- 16 → kaynak gerekmiyor → — → soru
**17.** Sahra çölü karıncası, eve dönerken adımlarını sayan bir iç sayaç kullanıyor.
- 17 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «Diurnal desert ants of the genus Cataglyphis such as the Sahara desert ant navigate by keeping track of direction as well as distance travelled» → açıldı
- 17 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «Distances travelled are measured using an internal pedometer that keeps count of the steps taken» → açıldı
**18.** Karınca ölü arkadaşını neden taşır?
- 18 → kaynak gerekmiyor → — → soru (arama sorgusu)
**19.** Plinius, doğa tarihi kitabında karıncaların insandan başka ölülerini gömen tek hayvan olduğunu iddia etmiş.
- 19 → https://en.wikipedia.org/wiki/Necrophoresis → en_vikipedi_necrophoresis.txt → «Pliny making the claim that ants were the only animals other than humans to bury their dead» → açıldı
- 19 → https://en.wikipedia.org/wiki/Necrophoresis → en_vikipedi_necrophoresis.txt → «The Natural History of Pliny» → açıldı
**20.** Karıncanın ölüyü taşıması bir temizlik davranışı; hastalığın koloniye yayılmasını önlüyor.
- 20 → https://en.wikipedia.org/wiki/Necrophoresis → en_vikipedi_necrophoresis.txt → «Necrophoresis is a sanitation behavior found in social insects» → açıldı
- 20 → https://en.wikipedia.org/wiki/Necrophoresis → en_vikipedi_necrophoresis.txt → «in which they carry away the dead bodies of members of their colony from the nest» → açıldı
- 20 → https://en.wikipedia.org/wiki/Necrophoresis → en_vikipedi_necrophoresis.txt → «it acts as a sanitary measure to prevent disease or infection from spreading throughout the colony» → açıldı
**21.** Karıncalar canlıyla ölüyü kokudan ayırıyor.
- 21 → https://en.wikipedia.org/wiki/Necrophoresis → en_vikipedi_necrophoresis.txt → «Differentiating between dead and living insects is accomplished by detecting their chemical signature» → açıldı
**22.** Bazı deneylerde, yağlar bozunurken çıkan oleik ve linoleik asidin bu davranışı başlattığı bulunmuş.
- 22 → https://en.wikipedia.org/wiki/Necrophoresis → en_vikipedi_necrophoresis.txt → «have found that in some cases it is the presence of oleic and linoleic acid, produced by the breakdown of fats» → açıldı
**23.** Bütün karıncalar aynı işarete mi bakıyor?
- 23 → kaynak gerekmiyor → — → soru
**24.** Arjantin karıncasında tersi oluyor: canlıya özgü kokunun yokluğu, ölü taşımayı başlatıyor.
- 24 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «workers of Linepithema humile react to the absence of characteristic chemicals» → açıldı
- 24 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «present on the cuticle of their living nest-mates to trigger similar behaviour» → açıldı
**25.** Ölüyü çoğunlukla bu işe ayrılmış işçiler taşıyor; ya uzak bir noktaya ya yuvaya yakın bir çöplüğe bırakıyor.
- 25 → https://en.wikipedia.org/wiki/Necrophoresis → en_vikipedi_necrophoresis.txt → «Although any member of a colony can carry the bodies, it is usually done by designated 'undertakers'» → açıldı
- 25 → https://en.wikipedia.org/wiki/Necrophoresis → en_vikipedi_necrophoresis.txt → «Corpses will either be taken to a random point a certain distance away from the nest, or placed in a refuse pile closer to the nest» → açıldı
**26.** Ateş karıncası Türkiye'de var mı?
- 26 → kaynak gerekmiyor → — → soru (arama sorgusu)
**27.** Sokması acı veriyor: önce yanma hissi, saatler içinde şişlik, yirmi dört ila otuz altı saatte beyaz kabarcık olabiliyor.
- 27 → https://en.wikipedia.org/wiki/Fire_ant → en_vikipedi_fire_ant.txt → «Fire ant stings are painful, characterised by a local burning sensation, followed by urticaria» → açıldı
- 27 → https://en.wikipedia.org/wiki/Fire_ant → en_vikipedi_fire_ant.txt → «The sting site typically swells into a bump within hours» → açıldı
- 27 → https://en.wikipedia.org/wiki/Fire_ant → en_vikipedi_fire_ant.txt → «The bump may develop into a white pustule within 24–36 hours» → açıldı
**28.** Bir derleme, ateş karıncası denen Solenopsis geminata'nın Türkiye kaydını tartışmalı buluyor.
- 28 → https://dergipark.org.tr/en/download/article-file/2854599 → kekillioglu_bicak2022_ejosat.txt → «Ateş karıncası» → açıldı
- 28 → https://dergipark.org.tr/en/download/article-file/2854599 → kekillioglu_bicak2022_ejosat.txt → «Türkiye’deki kaydı tartışmalıdır» → açıldı
**29.** Aynı derleme, sonraki bir çalışmanın bu türü Türkiye'nin karınca listesinden çıkardığını aktarıyor.
- 29 → https://dergipark.org.tr/en/download/article-file/2854599 → kekillioglu_bicak2022_ejosat.txt → «Kiran & Karaman (2020) yaptıkları çalışmayla türü de Türkiye karınca faunasından çıkardı» → açıldı
**30.** Kırmızı görünen her karınca ateş karıncası değil; kırmızı karınca adı başka cinslere de veriliyor.
- 30 → https://en.wikipedia.org/wiki/Fire_ant → en_vikipedi_fire_ant.txt → «Both Myrmica rubra and Pogonomyrmex barbatus are common examples of non-Solenopsis ants being termed red ants» → açıldı
- 30 → https://en.wikipedia.org/wiki/Fire_ant → en_vikipedi_fire_ant.txt → «None of these common names apply to all species of Solenopsis nor exclusively to species of Solenopsis» → açıldı
**31.** Karınca sokarsa ne yapmalısın?
- 31 → kaynak gerekmiyor → — → soru
**32.** Bize göre sokulan ya da ısırılan yeri sabunlu suyla yıkamak iyi olur.
- 32 → kaynak gerekmiyor → — → 'Bize göre' ihtiyatı (13-ciyan'da aynı kalıp); kaynakta yok, yalnızca genel yara temizliği; tedavi önerisi değil
**33.** Kabarcığı kurcalama; kaşınınca enfekte olabiliyor.
- 33 → https://en.wikipedia.org/wiki/Fire_ant → en_vikipedi_fire_ant.txt → «which can become infected if scratched» → açıldı
**34.** Bazı kişiler ateş karıncası zehrine alerji geliştirebiliyor.
- 34 → https://en.wikipedia.org/wiki/Fire_ant → en_vikipedi_fire_ant.txt → «Some people may become allergic to the venom» → açıldı
**35.** Sokulduktan sonra göğüs ağrısı, nefes darlığı, baş dönmesi, mide bulantısı, ağır şişlik ya da peltek konuşma olursa hemen acil servise git.
- 35 → https://en.wikipedia.org/wiki/Fire_ant → en_vikipedi_fire_ant.txt → «Severe allergic reactions to fire ant stings, including severe chest pain, nausea, severe sweating, loss of breath, serious swelling, and slurred speech can be fatal if not treated» → açıldı
- 35 → https://ipm.ucanr.edu/PMG/PESTNOTES/pn7487.html → uc_ipm_pn7487_rifa.txt → «If a person experiences chest pains, nausea, dizziness, or shock, he or she should seek emergency medical assistance immediately» → açıldı
**36.** Türkiye'de yayımlanan bir olgu sunumu, karınca ısırığından sonra şişen bir çocuğu anlatıp bunu nadir bir durum olarak belirtiyor.
- 36 → https://dergipark.org.tr/tr/pub/jemcr/article/1614170 → sahin_kaban2025_jemcr.txt → «Bu vakada penis ve skrotumu karıncalar tarafından ısırıldıktan sonra anjioödem oluşan bir çocuğu sunduk» → açıldı
- 36 → https://dergipark.org.tr/tr/pub/jemcr/article/1614170 → sahin_kaban2025_jemcr.txt → «karınca ısırığı sonrası anjiödem oluşması nadir rastlanacak bir durumdur» → açıldı
- 36 → https://dergipark.org.tr/tr/pub/jemcr/article/1614170 → sahin_kaban2025_jemcr.txt → «Acil Tıp Olgu Sunumları Dergisi» → açıldı
**37.** Bize göre çocukta ısırıktan sonra şişlik artarsa bir sağlık kuruluşuna başvurmak doğru olur.
- 37 → kaynak gerekmiyor → — → 'Bize göre' ihtiyatı; dayanak: olgu sunumunun sonucu 'Ebeveynler, çocuklarda böcek ısırık/sokmaları sonrası oluşabilecek sorunlar karşında dikkatli olmalıdır'
**38.** Neyin ısırdığına ve nasıl tedavi edileceğine karar vermek sana değil, hekime düşer.
- 38 → kaynak gerekmiyor → — → kanal güvenlik kalıbı (hekime yönlendirme); bilgi iddiası yok
**39.** Bu sıranın arkasındaki kraliçe ne yapıyor?
- 39 → kaynak gerekmiyor → — → soru
**40.** Avrupa'da yaygın kara bahçe karıncasının kraliçesi yuvayı kurarken yemek yemiyor; kanat kaslarının proteinini sindirerek yaşıyor.
- 40 → https://en.wikipedia.org/wiki/Lasius_niger → en_vikipedi_lasius_niger.txt → «which is found across Europe and in some parts of North America» → açıldı
- 40 → https://en.wikipedia.org/wiki/Lasius_niger → en_vikipedi_lasius_niger.txt → «Until the eggs hatch and the larvae grow to maturity, a Lasius niger queen will not eat, relying on the protein of her wing muscles to be broken down and digested» → açıldı
**41.** İlk işçiler çıktığında kraliçe, vücut ağırlığının yaklaşık yarısını kaybetmiş oluyor.
- 41 → https://en.wikipedia.org/wiki/Lasius_niger → en_vikipedi_lasius_niger.txt → «the starved queen, who would have lost around 50% of her body weight» → açıldı
**42.** Bu kraliçe en az on dokuz yıl yaşayabiliyor.
- 42 → https://en.wikipedia.org/wiki/Lasius_niger → en_vikipedi_lasius_niger.txt → «An L. niger queen can live for at least 19 years» → açıldı
**43.** Firavun karıncasının kolonisinde birçok kraliçe var.
- 43 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «This species is polygynous — each colony contains many queens» → açıldı
**44.** Bu yüzden koloni hızla parçalara bölünüp yeni yuvalar kurabiliyor.
- 44 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «This also allows the colony to fragment into bud colonies quickly» → açıldı
**45.** Evde kanatlı karınca gördüysen o ne?
- 45 → kaynak gerekmiyor → — → soru
**46.** Kanatlı olanlar üreyen karıncalar; kraliçelerle erkeklerin çoğunda kanat bulunuyor.
- 46 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «Only reproductive ants ( queens and males ) have wings» → açıldı
- 46 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «In a few species, wingless queens ( ergatoids ) and males occur» → açıldı
**47.** Kraliçe çiftleştikten sonra kanatlarını döküyor ve yeni bir yuva için uygun yer arıyor.
- 47 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «Queens shed their wings after the nuptial flight» → açıldı
- 47 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «Mated females then seek a suitable place to begin a colony» → açıldı
**48.** Termit olabilir mi?
- 48 → kaynak gerekmiyor → — → soru
**49.** Termite akkarınca ya da beyaz karınca da denir; oysa termitler hamamböceği grubunun içinde yer alıyor.
- 49 → https://tr.wikipedia.org/wiki/Termit → tr_vikipedi_termit.txt → «termit ya da akkarınca , beyaz karınca adını alırlar» → açıldı
- 49 → https://en.wikipedia.org/wiki/Termite → en_vikipedi_termite.txt → «however, they are not ants but highly derived cockroaches» → açıldı
**50.** Karıncayı dirsekli anteni ve ince beli ele veriyor; termitin anteni boncuk gibi dizili.
- 50 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «They are easily identified by their geniculate (elbowed) antennae and the distinctive node-like structure that forms their slender waists» → açıldı
- 50 → https://en.wikipedia.org/wiki/Termite → en_vikipedi_termite.txt → «They are distinguished by their beaded (moniliform) antennae» → açıldı
**51.** Karınca bahçende neyin peşinde?
- 51 → kaynak gerekmiyor → — → soru
**52.** Birçok karınca türü, yaprak bitinin salgıladığı tatlı bal özünü topluyor.
- 52 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «Aphids and other hemipteran insects secrete a sweet liquid called honeydew , when they feed on plant sap» → açıldı
- 52 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «The sugars in honeydew are a high-energy food source, which many ant species collect» → açıldı
**53.** Karıncalar sıvı yiyeceği ortak mide denen bir yerde taşıyıp yuvadakilerle ağızdan ağıza paylaşıyor.
- 53 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «This is also how adults share food, stored in the "social stomach"» → açıldı
- 53 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «an ant regurgitates liquid food held in its crop» → açıldı
**54.** Kara bahçe karıncası bitleri yırtıcılardan, örneğin uğur böceğinden uzak tutuyor.
- 54 → https://en.wikipedia.org/wiki/Lasius_niger → en_vikipedi_lasius_niger.txt → «Lasius niger removes predators, such as ladybirds , from the vicinity of black bean aphids thus keeping the aphids safe» → açıldı
**55.** Evde de aynı tatlı arayışı var: Lasius neglectus esas olarak şekerli besinlerle besleniyor ve evlerin içini istila edebiliyor.
- 55 → https://dergipark.org.tr/en/download/article-file/2854599 → kekillioglu_bicak2022_ejosat.txt → «Besleme esas olarak şekerli yiyeceklere (yaprak biti, bal özü, nektar, bitkisel sular) dayanır. Evlerin içini istila edebilir» → açıldı
**56.** Türkçe derleme bu türü İzmir, Muğla, Konya ve Van gibi birçok ilden kayıtlı gösteriyor.
- 56 → https://dergipark.org.tr/en/download/article-file/2854599 → kekillioglu_bicak2022_ejosat.txt → «İzmir, Muğla, Yalova, Burdur, Antalya, Konya, Sinop, Giresun, Malatya, Iğdır, Van illerinden» → açıldı
**57.** Mutfağa gelen karınca hep aynı karınca mı?
- 57 → kaynak gerekmiyor → — → soru
**58.** Türkçe derleme, firavun karıncasının İzmir'den ve Edirne'den kayıtlı olduğunu yazıyor.
- 58 → https://dergipark.org.tr/en/download/article-file/2854599 → kekillioglu_bicak2022_ejosat.txt → «Türkiye`den İzmir`den (Forel 1911), Edirne`den (Aktaç & Kiran 2006, Kiran & Karaman 2012) kayıt bildirmiştir» → açıldı
**59.** Küçük, sarımsı, neredeyse saydam bu karınca banyoda ya da yiyeceğin yakınında dolaşırken görülüyor.
- 59 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «small (2 mm) yellow or light brown, almost transparent ant» → açıldı
- 59 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «In homes, they are often found foraging in bathrooms or near food» → açıldı
**60.** Tropik bir tür; ama ısıtmalı binalarda ılıman bölgelerde bile yaşayabiliyor.
- 60 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «Pharaoh ants are a tropical species, but they also thrive in buildings almost anywhere, even in temperate regions provided central heating is present» → açıldı
**61.** Karıncalar eve girerse ne yapmalısın?
- 61 → kaynak gerekmiyor → — → soru
**62.** Bazı karıncalar saklı yiyeceği basıyor, bazıları su arıyor, bazıları da evin yapısına zarar verebiliyor.
- 62 → https://en.wikipedia.org/wiki/Ant → en_vikipedi_ant.txt → «Some ants will raid stored food, some will seek water sources, others may damage indoor structures» → açıldı
**63.** Önce yiyeceği ve suyu kes: evcil hayvan mamasını da kapalı kapta sakla.
- 63 → https://en.wikipedia.org/wiki/Integrated_pest_management → en_vikipedi_integrated_pest_management.txt → «Sanitation is essential to remove sources of food and water» → açıldı
- 63 → https://en.wikipedia.org/wiki/Integrated_pest_management → en_vikipedi_integrated_pest_management.txt → «store food (including pet food) in sealed containers» → açıldı
- 63 → https://ipm.ucanr.edu/PMG/PESTNOTES/pn7411.html → uc_ipm_pn7411_ants.txt → «Store food in clean, sealed containers» → açıldı
**64.** Kırıntıyı ve dökülenleri süpürüp sil, sızıntıları onar.
- 64 → https://en.wikipedia.org/wiki/Integrated_pest_management → en_vikipedi_integrated_pest_management.txt → «fix leaks» → açıldı
- 64 → https://en.wikipedia.org/wiki/Integrated_pest_management → en_vikipedi_integrated_pest_management.txt → «clean up crumbs and spills by sweeping and washing floors and counters» → açıldı
- 64 → https://ipm.ucanr.edu/PMG/PESTNOTES/pn7411.html → uc_ipm_pn7411_ants.txt → «Clean up crumbs, grease, and spills» → açıldı
**65.** Çatlakları kapat; bitkileri evin temelinden uzak tut.
- 65 → https://en.wikipedia.org/wiki/Integrated_pest_management → en_vikipedi_integrated_pest_management.txt → «seal cracks both indoors and outdoors» → açıldı
- 65 → https://en.wikipedia.org/wiki/Integrated_pest_management → en_vikipedi_integrated_pest_management.txt → «Keep plants and objects clear of the foundation of your house» → açıldı
- 65 → https://ipm.ucanr.edu/PMG/PESTNOTES/pn7411.html → uc_ipm_pn7411_ants.txt → «Caulk cracks and openings that provide entry into buildings» → açıldı
**66.** Firavun karıncası olduğunu düşünüyorsan sprey sıkma; sprey bu türü dağıtıp koloniyi bölebiliyor.
- 66 → https://en.wikipedia.org/wiki/Pharaoh_ant → en_vikipedi_pharaoh_ant.txt → «Attempts to exterminate Pharaoh ants using insecticidal sprays and dusts are usually ineffective because they will cause the pharaoh ants to scatter and colonies to split» → açıldı
**67.** Bize göre bütün önlemlere rağmen karıncalar duvarın içinden gelmeye devam ediyorsa bir uzmandan yardım almak gerekir.
- 67 → kaynak gerekmiyor → — → 'Bize göre' yönlendirme; dayanak: firavun karıncası yuvaları 'wall voids' içinde ve ortadan kaldırması zor (Vikipedi Pharaoh ant); kaynakta uzman önerisi yok, bu yüzden 'Bize göre'
**68.** Özetle karınca ısırabilir; birçok tür sokar ya da kimyasal püskürtür, ama Vikipedi'ye göre firavun karıncasının iğnesi işlevsiz.
- 68 → kaynak gerekmiyor → — → özet (cümle 4 ve 5'in tekrarı)
**69.** Sıra, yiyeceği bulan karıncanın koku izinden doğar; ölü taşımak da bir temizlik davranışıdır.
- 69 → kaynak gerekmiyor → — → özet (cümle 8–9 ve 21)
**70.** Senin yörende karıncaya ne derler, mutfağında ya da bahçende en çok hangisini gördün?
- 70 → kaynak gerekmiyor → — → yorum sorusu
**71.** Avludaki Komşular'da, evinin çevresindeki yanlış tanınan komşuları anlatmaya devam edeceğiz.
- 71 → kaynak gerekmiyor → — → kanal kapanış kalıbı
**72.** Sıradaki komşu için salı ve cumartesi akşamı buradayız.
- 72 → kaynak gerekmiyor → — → belirli konu vaat etmeyen kapanış cümlesi (26 Aralık kış derlemesi karınca videosundan önce yayında); bilgi iddiası yok
**73.** Komşunu tanı.
- 73 → kaynak gerekmiyor → — → kanal sabit kapanışı

## Shorts cümleleri

Shorts cümlelerinin hepsi uzun videodaki cümlelerin kelimesi kelimesine kopyasıdır (`shorts.json` ile `senaryo.json` betikle karşılaştırıldı: `kaynak_dogrula.py`); eşleme uzun video numaralarıyla:

- **s1-olu-tasima**: 20, 21, 22, 23, 24, 'Tam videosu kanalımızda.' (köprü cümlesi)
- **s2-kralice-yemiyor**: 40, 41, 42, 43, 44, 'Tam videosu kanalımızda.' (köprü cümlesi)
- **s3-karinca-sokar-mi**: 4, 5, 34, 35, 'Tam videosu kanalımızda.' (köprü cümlesi)
