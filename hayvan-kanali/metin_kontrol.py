"""Senaryo ve Shorts metinlerini, ofisin tekrarlanan hatalarına karşı otomatik denetler (para harcamaz, saniyeler sürer).

Kullanım:  python metin_kontrol.py 05-baykus        # senaryo.json + shorts.json
Çıkış kodu: HATA varsa 1 (seslendirmeye geçilmez), yalnızca UYARI varsa 0.

Denetimler (her biri dersler defterindeki bir olaydan doğdu):
  HATA  : uzun videoda sözlü abone çağrısı (son cümle hariç) · "ise" kalıbı · seslendirilen metinde rakam · telefon numarası / "Alo" hattı · Shorts son cümlesi
          "Tam videosu kanalımızda." değil · Shorts'ta uzun videodaki risk grubu uyarısı eksik
  UYARI : 18 kelimeden uzun cümle · art arda aynı kelimeyle başlayan cümle (Ama… Ama…) · art arda iki cümlede aynı
          özel ad ya da içerik kelimesi · ilk soru 10 sn'den geç · ilk 90 sn'de ansiklopedi kalıbı (bilimsel ad,
          santimetre, metre) · Shorts ilk cümlesi soru · küçük resim alt yazısı başlıkta geçiyor · aynı cümlede
          birbirine benzeyen iki özel ad (Athena/Atina) · kaynak künyesinde DOI/bağlantı yok ya da yabancı makalenin
          başlığı Türkçeye çevrilmiş (yarasa, baykuş: uydurma başlık)
Süreler ses/rapor.json'dan alınır; yoksa saniyede 2,3 kelime varsayılır.
"""
import json
import pathlib
import re
import sys

KOK = pathlib.Path(__file__).parent
HIZ = 2.3  # kelime/sn (rapor yoksa)
DURAK = {"bir", "bu", "ve", "da", "de", "ama", "ki", "çok", "daha", "gibi", "için", "o", "en", "ya", "ne", "her",
         "onu", "ona", "sen", "senin", "bile", "kadar", "olan", "olarak", "değil", "var", "yok", "mi", "mı", "mu", "mü",
         "pek", "sonra", "önce", "şu", "hem", "ile", "veya", "çoğu", "zaman", "yani", "hiç", "bazı", "tam", "yaklaşık"}
ANSIKLOPEDI = [r"\bsantimetre", r"\bmetre(ye)? (yüksekliğe|uzunluğ)", r"bilimsel ad", r"bilim dünyasındaki ad",
               r"\b[A-Z][a-z]{3,}(us|is|a|um|on|ops|ix) [a-z]{3,}(us|um|ae|ensis|icus|ica|icum|ii|oides|ata|ina)\b"]
RISK = re.compile(r"(beş yaşından küçük|küçük çocuk|bağışıklığı zayıf|altmış beş)", re.I)

sorunlar = []


def ekle(tur, yer, mesaj):
    sorunlar.append((tur, yer, mesaj))


def kelimeler(m):
    return re.findall(r"[\wçğıöşüÇĞİÖŞÜâîû']+", m.lower())


def cumle_denetle(yer, c, onceki):
    yazi, ses = c["yazi"], c.get("ses", c["yazi"])
    if re.search(r"(?<![\wçğıöşü])ise(?![\wçğıöşü])", ses, re.I):
        ekle("HATA", yer, "\"ise\" kalıbı (seslendirme ve ses tanıma bozuyor)")
    if re.search(r"\d", ses):
        ekle("HATA", yer, "seslendirilen metinde rakam var; sayıyı yazıyla yaz")
    if re.search(r"\b(alo\s*\d|\d{3}[\s-]?\d{3,})", yazi, re.I) or "telefon" in yazi.lower() and re.search(r"\d", yazi):
        ekle("HATA", yer, "telefon numarası ya da hat adı (yasak)")
    k = kelimeler(yazi)
    if len(k) > 18:
        ekle("UYARI", yer, f"{len(k)} kelime (hedef en fazla 18)")
    ozel = re.findall(r"(?<!^)(?<![.!?;:] )\b([A-ZÇĞİÖŞÜ][a-zçğıöşüâî]{3,})", yazi)
    for i, a in enumerate(ozel):
        for b in ozel[i + 1:]:
            if a != b and a[:3].lower() == b[:3].lower():
                ekle("UYARI", yer, f"benzer özel adlar aynı cümlede: {a} / {b} (ses tanıma karıştırıyor)")
    if onceki:
        ok = kelimeler(onceki["yazi"])
        if k and ok and k[0] == ok[0] and k[0] in {"ama", "ve", "yani", "bu", "peki", "oysa", "üstelik"}:
            ekle("UYARI", yer, f"art arda iki cümle \"{k[0].capitalize()}\" ile başlıyor")
        ortak = {w for w in k if len(w) > 4 and w not in DURAK} & {w for w in ok if len(w) > 4 and w not in DURAK}
        ortak = {w for w in ortak if not w.startswith(("kertenk", "baykuş", "kirpi", "yarasa", "yılan", "geko"))}
        if len(ortak) >= 2:
            ekle("UYARI", yer, f"önceki cümleyle tekrar eden kelimeler: {', '.join(sorted(ortak))}")


SOZLU_KAYNAK = re.compile(r"(derleme|makale|araştırma|çalışma|kaynak|rapor|araştırmacı|bilim insan|uzman)\w*\s+göre"
                          r"|\bbir (türk |başka )?(derleme|makale|araştırma|çalışma)(si|sı)?\b"
                          r"|(makale|derleme|bildiri)(si)?\s+(bunu|şunu|bulmuş|yazıyor|yazmıyor)"
                          r"|(kaynak|çalışma)\w*\s+bulamadık"
                          r"|(rehber|servis|biyolog|görevli|uzman)[\w']*\s+göre|garanti etmiyor|şube müdürlüğü"
                          r"|\böner(il)?iyor\b|\bönermiyor\b|\brehber\b|güncel veri eksik|kimse bilmiyor", re.I)  # 14 Ara 00:45 kare taraması  # 23:55 madde 16


def uzun_video(klasor, sen):
    ys = (sen.get("yorum_sorusu") or "").strip()  # 26.12 tekrarlanan kusur: sabit yorum evet/hayır sorusu olmaz
    if ys and re.search(r"\b(mı|mi|mu|mü|mısın|misin|musun|müsün)\s*\?\s*\W*$", ys):
        ekle("HATA", "yorum_sorusu", "sabit yorum evet/hayır sorusu; izleyicinin anısını ya da tahminini sor (dersler 25.12)")
    rapor = {}
    if (klasor / "ses" / "rapor.json").exists():
        rapor = json.loads((klasor / "ses" / "rapor.json").read_text(encoding="utf-8"))
    t, i, onceki, ilk_soru = 0.7, 0, None, None
    son_soru_t, son_soru_i = 0.0, 0  # izleyiciyi tutan son soru ya da "Peki" anı
    for sh in sen["sahneler"]:
        for c in sh["cumleler"]:
            yer = f"uzun {i:03d} ({int(t) // 60}:{int(t) % 60:02d})"
            cumle_denetle(yer, c, onceki)
            soru = c["yazi"].rstrip().endswith("?")
            if ilk_soru is None and soru:
                ilk_soru = t
            if t < 60 and c["yazi"].lstrip().lower().startswith(("birazdan", "bu videoda", "videonun sonunda")) and t > 25:
                ekle("UYARI", yer, f"vaat cümlesi {t:.1f}. saniyede başlıyor (hedef 0:25'ten önce; karga ve kirpide iki tur kaçtı)")
            if soru:
                if t < 180 and t - son_soru_t > 40:
                    ekle("UYARI", f"uzun {son_soru_i:03d}–{i:03d} ({int(son_soru_t) // 60}:{int(son_soru_t) % 60:02d}–{int(t) // 60}:{int(t) % 60:02d})",
                         f"{t - son_soru_t:.0f} sn boyunca soru yok (ilk 3 dakikada hedef: en çok 40 sn; yarasa, kirpi ve kargada izleyici kaybı riski)")
                son_soru_t, son_soru_i = t, i
            son_cumle = i == sum(len(x["cumleler"]) for x in sen["sahneler"]) - 1
            if re.search(r"abone|her hafta düzeltiyoruz", c["yazi"], re.I) and not son_cumle and not pathlib.Path(klasor).name.startswith("00-"):  # 00-fragman: kanal fragmanı, abone çağrısı serbest (14 Ara)
                # 13 Ara kanal sahibi: "kitle burada gider" (videonun ortasındaki çağrı). 13 Ara 18:05: rakip transkriptleri
                # (FAUNABLINK, Paleoz) abone cümlesini yalnız EN SON cümlede söylüyor; kanal sahibi "hiçbir eksik olmasın" → son cümlede serbest
                ekle("HATA", yer, "uzun videoda sözlü abone/vaat çağrısı yasak; yalnız videonun en son cümlesinde olabilir")
            if SOZLU_KAYNAK.search(c["yazi"]):
                # 13 Ara 23:54 kanal sahibi: sözlü kaynak akışı bozuyor (kangal 0:32 "Bir Türk makalesi…" %78→%62); kaynak ekran kartına ve açıklamaya
                ekle("HATA" if t < 120 else "UYARI", yer, "anlatımda sözlü kaynak ya da 'kaynak bulamadık' notu; ekran kartına ve açıklamaya taşı (buyume_kurallari 14)")
            if t < 90:
                for d in ANSIKLOPEDI:
                    if re.search(d, c["yazi"]):
                        ekle("UYARI", yer, "ilk 90 saniyede ansiklopedi bilgisi (yılan videosunda izleyici burada ayrıldı)")
                        break
            sure = rapor.get(f"{i:03d}", {}).get("sure") or len(kelimeler(c["yazi"])) / HIZ
            t += sure + 0.35
            onceki, i = c, i + 1
    # tekrar eden kalıplar (kırlangıç ön denetimi, 20 Kasım): aynı açılış 4'ten, aynı çekince 3'ten fazla olmasın
    tum = [c["yazi"] for sh in sen["sahneler"] for c in sh["cumleler"]]
    from collections import Counter
    acilis = Counter(t.split()[0].lower().strip(",;:") for t in tum if t.split())
    for k, v in acilis.items():
        if v > 4 and k in ("peki", "ama", "ve", "bu", "yani", "ayrıca", "şimdi"):
            ekle("UYARI", "uzun anlatım", f"{v} cümle \"{k}\" ile başlıyor (en çok 4; açılışları çeşitlendir)")
    for kalip in ("sık sık", "kaynaklara göre", "kaynağa göre", "araştırmalara göre", "çalışmalara göre", "aslında"):
        v = sum(t.lower().count(kalip) for t in tum)
        if v > 3:
            ekle("UYARI", "uzun anlatım", f"\"{kalip}\" {v} kez geçiyor (en çok 3; çekince kalıplarını çeşitlendir)")
    if ilk_soru is None or ilk_soru > 10:
        ekle("UYARI", "uzun giriş", f"ilk soru {'yok' if ilk_soru is None else f'{ilk_soru:.0f}. saniyede'} (hedef ilk 10 sn)")
    for j, kay in enumerate(sen.get("kaynaklar", [])):
        if re.search(r"\(\d{4}\)", kay) and not re.search(r"(doi:|doi\.org|https?://|\b[\w-]+\.(org|gov|com|edu|tr|int|uk|cz)\b)", kay):
            ekle("UYARI", f"kaynak {j + 1}", "makale künyesinde DOI ya da bağlantı yok; özgün başlıkla, DOI'yle yaz")
        if re.search(r"\(\d{4}\)\. [^.]*[çğıöşüÇĞİÖŞÜ]", kay) and re.search(r"(Journal|Biology|PNAS|Science|Zoology|Gerontology|Bioinspiration|Evolution)", kay):
            ekle("UYARI", f"kaynak {j + 1}", "yabancı dergi makalesinin başlığı Türkçe görünüyor; künyeye özgün başlık yazılır (uydurma çeviri olmasın)")
    k = sen.get("kapak", {})
    if k.get("kucuk") and k["kucuk"].lower().strip("!?.") in sen.get("baslik", "").lower():
        ekle("UYARI", "küçük resim", f"alt yazı \"{k['kucuk']}\" başlıkta geçiyor; yeni bir vaat taşımalı")
    return any(RISK.search(c["yazi"]) for sh in sen["sahneler"] for c in sh["cumleler"])


def shorts(klasor, risk_uzunda):
    p = klasor / "shorts.json"
    if not p.exists():
        return
    for sh in json.loads(p.read_text(encoding="utf-8"))["shorts"]:
        cc = sh["cumleler"]
        onceki = None
        for j, c in enumerate(cc):
            cumle_denetle(f"Shorts {sh['ad']} {j}", c, onceki)
            onceki = c
        if cc and cc[0]["yazi"].rstrip().endswith("?"):
            ekle("UYARI", f"Shorts {sh['ad']}", "ilk cümle soru; cevapla ya da şaşırtıcı bir bilgiyle aç")
        if cc and not sh.get("dongu") and not cc[-1]["yazi"].rstrip().endswith(  # 25.12 ders: döngülü Shorts sözlü çağrıyla bitmez
            ("Tam videosu kanalımızda.", "Tam hikâye bağlantıda.")):
            ekle("HATA", f"Shorts {sh['ad']}", "son cümle \"Tam videosu kanalımızda.\" ya da \"Tam hikâye bağlantıda.\" ile bitmiyor")
        hijyen = any(re.search(r"(dokun|ellerini yıka|salmonella|kuduz|ısır)", c["yazi"], re.I) for c in cc)
        if risk_uzunda and hijyen and not any(RISK.search(c["yazi"]) for c in cc):
            ekle("HATA", f"Shorts {sh['ad']}", "temas/hijyen anlatılıyor ama uzun videodaki risk grubu uyarısı yok")


IC_NOT = re.compile(r"açıldı|açılamadı|açılmadı|ağ kısıtı|captcha|bilgi kontrolünde|sentezlenecek|koordinatör|patron|ÇIKARIM|\bTODO\b", re.I)  # 3 Ara: kelime sınırı (Notodontidae yanlış alarmı)


def ic_not_denetle(klasor, sen):
    """28 Kas: yükleme metnine ekip notu sızdı (kaynak satırlarında "açıldı/açılamadı", doğa sesinde "sentezlenecek").
    İzleyiciye giden alanlar (açıklama, kaynaklar, doğa sesi kaynağı, Shorts açıklama/kaynakları) ekip notu taşıyamaz."""
    alanlar = [("açıklama", sen.get("aciklama", ""))]
    alanlar += [(f"kaynak {i + 1}", k if isinstance(k, str) else json.dumps(k, ensure_ascii=False)) for i, k in enumerate(sen.get("kaynaklar", []))]
    alanlar.append(("doğa sesi", (sen.get("ambiyans") or {}).get("kaynak", "")))
    sj = klasor / "shorts.json"
    if sj.exists():
        for sh in json.loads(sj.read_text(encoding="utf-8")).get("shorts", []):
            alanlar.append((f"Shorts {sh.get('ad')} açıklama", sh.get("aciklama", "")))
    for yer, metin in alanlar:
        m = IC_NOT.search(metin or "")
        if m:
            ekle("HATA", yer, f"izleyiciye giden metinde ekip notu var (\"{m.group(0)}\"); notu kaynak_eslesme.md'ye taşı")


CAGRI = re.compile(r"(çift tıkla|ekrana (çift )?dokun|beğen(meyi)? unutma|beğeni (at|bırak)|abone ol|bildirimleri aç|kalbe bas)", re.I)


def melo_shorts(klasor, sen):
    """27.12 (kanal sahibi + Studio m34 bulguları): hikâye Shorts'unda izleyici kaybettiren kalıplar otomatik durdurulur."""
    melo = sen.get("melo")
    if not melo:
        return
    cl = [(c.get("yazi") if isinstance(c, dict) else c) or "" for c in sen.get("sahneler", [{}])[0].get("cumleler", [])]
    for i, c in enumerate(cl):
        m = CAGRI.search(c)
        if m:
            ekle("HATA", f"Melo cümle {i + 1}", f"sözlü çağrı (\"{m.group(0)}\"); hikâye Shorts'unda sonda çağrı yok (Studio m34: %53→%34,75)")
    for yer in ("baslik", "aciklama"):
        m = CAGRI.search(sen.get(yer) or "")
        if m and yer == "baslik":
            ekle("HATA", "başlık", f"başlıkta çağrı (\"{m.group(0)}\")")
    # 27.12 (kanal yöneticisi, büyüme kuralı 17): stok hayvanla temsilî hikâyede uydurma süre/sayı söylenmez
    SAYI = re.compile(r"\b(\d+|iki|üç|dört|beş|altı|yedi|sekiz|dokuz|on|yirmi|otuz|kırk|elli|yüz)\s+(gün|gündür|günlük|yıl|yıldır|yıllık|ay|aydır|hafta|haftadır|saat|saattir|kez daha)\w*", re.I)
    for i, c in enumerate(cl):
        m = SAYI.search(c)
        if False and m and not sen.get("gercek_sayi"):  # 27.12.2026 20:20 kanal sahibi kaldırdı: temsilî hikâyede sayı/süre serbest
            ekle("HATA", f"melo cümle {i + 1}", f"temsilî hikâyede uydurma sayı/süre (\"{m.group(0)}\"); kaldır ya da kaynağı 'gercek_sayi' alanına yaz")
    for o in melo.get("ikonlar", []):  # 27.12: ekran yazısı da çağrı taşıyabilir
        if o.get("tur") == "yazi":
            m = CAGRI.search(o.get("e", "")) or re.search(r"(beğen|❤️ bırak|kalp bırak|abone)", o.get("e", ""), re.I)
            if m and not sen.get("deney_cagri"):
                ekle("HATA", "melo ekran yazısı", f"ekranda çağrı yazısı (\"{o.get('e')}\"); yalnız kanal sahibinin onayladığı A/B denemesinde ('deney_cagri') olur")
            elif m:
                ekle("UYARI", "melo ekran yazısı", f"onaylı çağrı denemesi: \"{o.get('e')}\" ({sen.get('deney_cagri')})")
    if melo.get("cta"):
        ekle("HATA", "melo.cta", "ekranda çağrı efekti (cta) var; boş liste olmalı")
    son = melo.get("son")
    if son and son.get("tur") not in ("kalp", None):
        ekle("HATA", "melo.son", f"son efekt '{son.get('tur')}' dokunan el/pati ya da beğeni gösterir (çift tıkla çağrısı gibi okunur); yalnız 'kalp' kullan")
    if son and son.get("tur") is None:
        ekle("HATA", "melo.son", "son efekt türü yazılmamış (varsayılan dokunan el + pati); 'kalp' yaz ya da efekti kaldır")
    if son and cl:
        sonra = len(cl) - 1 - int(son.get("cumle", len(cl) - 1))
        if sonra > 1:
            ekle("HATA", "kurtarma sonrası", f"kurtarma/karşılık cümlesinden ({son.get('cumle') + 1}.) sonra {sonra} cümle var; en çok 1 (Studio m34: merak çözülünce kopma)")
    if cl and re.search(r"(…|\.\.\.)\s*$", cl[-1].strip()):
        ekle("HATA", "son cümle", "son cümle yarım ('…'); döngü kuralı 26.12: son cümle tek başına tam olmalı")
    ys = (sen.get("sabit_yorum") or "").strip()
    if ys:
        ilk = re.split(r"(?<=\?)", ys)[0]
        if re.search(r"\b(mı|mi|mu|mü|mısın|misin|musun|müsün|mıydı|miydi|muydu|müydü)\s*\?", ilk):
            ekle("HATA", "sabit yorum", "sabit yorum evet/hayır sorusuyla başlıyor; anı ya da tahmin sor (hangisi, ne, nasıl, neden)")


def main():
    klasor = KOK / sys.argv[1]
    sen = json.loads((klasor / "senaryo.json").read_text(encoding="utf-8"))
    risk = uzun_video(klasor, sen)
    shorts(klasor, risk)
    ic_not_denetle(klasor, sen)
    melo_shorts(klasor, sen)
    hata = [s for s in sorunlar if s[0] == "HATA"]
    for tur, yer, m in sorted(sorunlar, key=lambda s: (s[0] != "HATA", s[1])):
        print(f"[{tur}] {yer}: {m}")
    print(f"\nSONUÇ: {len(hata)} hata, {len(sorunlar) - len(hata)} uyarı." + (" Seslendirmeye geçme." if hata else ""))
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    main()
