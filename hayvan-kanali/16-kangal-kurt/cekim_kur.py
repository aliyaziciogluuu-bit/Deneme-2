"""16-kangal-kurt cekimler.json üreticisi (ÜCRETSİZ). Commons videoları/CD sahneleri hazır klip/görsellerle değiştirildi (12.12.2026).
Çalıştır: python3 cekim_kur.py   (sahne_uret.py artık kullanılmaz: CV/CD sahneleri onda duruyor)
Biçim: (ilk_cümle, son_cümle, görsel | [alt çekimler], seçenekler). Alt çekim: görsel adı ya da (görsel, klip). 1 tabanlı numara."""
import json, pathlib
K = pathlib.Path(__file__).parent
# pan kalıpları (a, b): [merkez_x, merkez_y, genişlik]
P = [([.5, .5, 1.0], [.56, .48, .80]), ([.54, .5, .84], [.46, .5, 1.0]), ([.46, .46, .9], [.58, .52, .74]), ([.5, .54, 1.0], [.44, .46, .78]), ([.58, .5, .78], [.5, .5, 1.0])]
SABIT = ([.5, .5, 1.0], [.5, .5, 1.0])
S = [  # 12 Ara 2. tur: 153 cümle (kuru bloklar kesildi); aynı gerçek fotoğraf en çok 4 çekim; gr_ kartları ust_kart kipinde
(1, 2, "kapak_vahsi_A3", dict(klip="kapak_k")),
(3, 3, "goz_gece", dict(klip="goz_k")),
(4, 4, "yz_p29", dict(klip="yz_p29_k")),
(5, 5, "hava_mera", dict(klip="hava_mera_k")),
(6, 7, "gr_yol_haritasi", {}),
(8, 8, ["foto_p8", "foto_p30"], {}),
(9, 9, "gr_nokta_12", {}),
(10, 10, "foto_p32", {}),
(11, 11, "foto_p0", dict(klip="foto_p0_k")),
(12, 12, "kapak_kangal_tasma", {}),
(13, 13, "foto_p14", {}),
(14, 14, "kapak_yuzyuze_1", {}),
(15, 15, "foto_p15", {}),
(16, 16, "yz_disi", dict(klip="yz_disi_k")),
(17, 17, ["foto_p18", ("yz_p14", "yz_p14_k")], {}),
(18, 18, "yz_p27", dict(klip="yz_p27_k")),
(19, 19, "yz_p18", dict(klip="yz_p18_k")),
(20, 20, "kangal_sakin", dict(klip="kangal_sakin_k")),
(21, 22, "foto_p27", {}),
(23, 23, "foto_p31", {}),
(24, 25, [("yz_p14b", "yz_p14b_k"), "foto_p29"], {}),
(26, 27, "kart_yol1", dict(bas=("1. YOL", "GECE AĞIL"))),
(28, 28, "agil_gece_hava", dict(klip="agil_gece_hava_k")),
(29, 29, "agil_kapali", {}),
(30, 30, "foto_p30", {}),
(31, 31, "foto_p31", {}),
(32, 32, "agil_ekip", dict(klip="agil_ekip_k")),
(33, 34, "yz_p19c", {}),
(35, 35, "tasma_makro", dict(klip="tasma_makro_k")),
(36, 36, "kangal_gece_nobet", {}),
(37, 38, ["kurt_yan", "kurt_bakis"], {}),
(39, 39, "kapak_kangal_tasma", {}),
(40, 41, ["foto_p18g", "yz_p19c"], {}),
(42, 42, "foto_p18", {}),
(43, 43, "gr_olcek", {}),
(44, 44, "kurt_yan", dict(klip="kurt_yan_k")),
(45, 45, "kapak_yuzyuze_1", {}),
(46, 46, ["agil_kapali", "agil_ekip"], {}),
(47, 47, ["foto_p0", "hava_mera"], {}),
(48, 48, "kurt_uzaklasir", {}),
(49, 49, "kart_yol2", dict(bas=("2. YOL", "AÇIK MERA"))),
(50, 51, [("hava_mera", "hava_mera_k"), "foto_p28"], {}),
(52, 52, "foto_p15", {}),
(53, 54, [("kangal_gece_nobet", "kangal_gece_nobet_k"), "foto_p18g"], {}),
(55, 55, "foto_p0e", dict(klip="foto_p0e_k")),
(56, 56, "foto_p30", {}),
(57, 57, "kurt_bozkir", {}),
(58, 59, ["goz_gece", "kurt_cift"], {}),
(60, 60, "gr_nokta_surusu", {}),
(61, 61, "foto_p28", {}),
(62, 64, ["kurt_bozkir", "foto_p0", "kurt_iz"], {}),
(65, 65, "goz_gece", {}),
(66, 66, "kurt_iz", {}),
(67, 68, "gr_nokta_domuz", {}),
(69, 70, ["foto_p19", "kurt_bakis"], {}),
(71, 71, "agil_ekip", {}),
(72, 73, ["yuruyen_kisi", "foto_p32"], {}),
(74, 75, [("kangal_sakin", "kangal_sakin_k"), "kurt_yan"], {}),
(76, 76, "kurt_uzaklasir", dict(klip="kurt_uzaklasir_k")),
(77, 77, ["foto_p14", "foto_p0e"], {}),
(78, 79, "kart_yol3", dict(bas=("3. YOL – AÇIK KAPI", "GERİDE KALAN HAYVAN"))),
(80, 80, "foto_p31", {}),
(81, 81, "kurt_cift", {}),
(82, 82, "foto_p29", {}),
(83, 83, "agil_gece_hava", {}),
(84, 84, "gece1", dict(klip="gece1_k")),
(85, 85, "foto_p18", {}),
(86, 87, [("gece2", "gece2_k"), "kurt_bakis"], {}),
(88, 88, "gece3", dict(klip="gece3_k")),
(89, 89, "yz_kuzu", dict(klip="yz_kuzu_k")),
(90, 90, "foto_p30", {}),
(91, 91, "foto_p32", {}),
(92, 93, ["foto_p8", "foto_p27"], {}),
(94, 94, "gr_yol_sonuc", {}),
(95, 95, "kart_nasil", dict(bas=("NASIL BİLİYORUZ?", ""))),
(96, 96, ["yuruyen_kisi", "kurt_iz"], {}),
(97, 97, "gr_nokta_domuz", {}),
(98, 98, "gr_harita_yamanlar", {}),
(99, 99, "foto_p18g", {}),
(100, 101, ["foto_p31", "foto_p32"], dict(bas=("YÜZDE 60–70", "1988 çalışmasına dayanılarak aktarılıyor"), kr=0.5)),
(102, 103, "gr_nokta_5", {}),
(104, 104, ["yz_kuzu", "foto_kuzu"], {}),
(105, 107, "gr_harita_namibya", {}),
(108, 108, "foto_p15", {}),
(109, 110, ["foto_p19", "foto_p14"], {}),
(111, 111, "foto_p27", {}),
(112, 112, "foto_p28", {}),
(113, 113, "gr_liste", {}),
(114, 114, "kapak_kangal_tasma", {}),
(115, 116, ["foto_p29", "tasma_makro"], {}),
(117, 117, "kapak_yuzyuze_1", {}),
(118, 118, "kart_karsilasma", dict(bas=("GERÇEK BİR KARŞILAŞMA", "Hayvanları dövüştürmek yasaktır"))),
(119, 120, [("kangal_gece_nobet", "kangal_gece_nobet_k"), "foto_p0e"], {}),
(121, 123, ["foto_p0", "kurt_cift", "gece2"], {}),
(124, 124, ["foto_p14", "agil_kapali"], {}),
(125, 125, "goz_gece", {}),
(126, 127, ["kurt_bozkir", "kurt_uzaklasir"], {}),
(128, 129, ["yuruyen_kisi", "foto_p15"], {}),
(130, 131, ["foto_p8", "foto_p27"], {}),
(132, 132, "kurt_bakis", {}),
(133, 134, "kart_korunmali", dict(bas=("KURT NEDEN KORUNMALI?", ""))),
(135, 136, ["kurt_iz", "foto_p8"], {}),
(137, 138, "gr_turkiye_bati", {}),
(139, 139, "kurt_bozkir", {}),
(140, 140, "kapak_vahsi_A3", dict(ab=([.62, .5, .8], [.5, .5, 1.0]))),
(141, 141, [("kurt_uzaklasir", "kurt_uzaklasir_k"), "kangal_sakin"], {}),
(142, 142, ["hava_mera", "agil_kapali"], {}),
(143, 144, "gr_yol_ozet", {}),
(145, 146, [("yz_p19c", "yz_p19c_k"), "foto_p19"], {}),
(147, 147, "kurt_yan", dict(klip="kurt_yan_k")),
(148, 148, "kangal_sakin", {}),
(149, 150, ["kurt_yan", "foto_p18g"], {}),
(151, 153, "gunbatimi", dict(klip="gunbatimi_k", ab=SABIT)),
]
def main():
    s = json.load(open(K / "senaryo.json", encoding="utf-8"))
    cum = [c["yazi"] for sh in s["sahneler"] for c in sh["cumleler"]]
    r = json.load(open(K / "ses/rapor.json"))
    d = [r["%03d" % i]["sure"] + 0.35 for i in range(len(cum))]
    cek, sirasi, t, uyar = [], 0, 0.0, []
    onceki = None
    for i0, i1, g, o in S:
        assert i0 == sirasi + 1, (i0, sirasi)
        sirasi = i1
        n = i1 - i0 + 1
        sure = sum(d[i0 - 1:i1])
        a, b = o.get("ab") or P[len(cek) % len(P)]
        c = {"n": n}
        if isinstance(g, list):
            alt = []
            for j, x in enumerate(g):
                ad, kl = (x, None) if isinstance(x, str) else x
                pa, pb = P[(len(cek) + j + 1) % len(P)]
                e = {"gorsel": ad, "a": pa, "b": pb}
                if kl: e["klip"] = kl
                alt.append(e)
            c["gorseller"] = alt
            ilk, son = alt[0]["gorsel"], alt[-1]["gorsel"]
            for x, y in zip(alt, alt[1:]):
                if x["gorsel"] == y["gorsel"] and x["gorsel"] != "agil_kapali": uyar.append(f"alt çekim aynı görsel {x['gorsel']} @cümle {i0}")
        else:
            c["gorsel"] = g; c["a"], c["b"] = list(a), list(b)
            if g.startswith("gr_"):  # 12 Ara: kart küçülüp üste; yakınlaştırma rakamı kesmesin, altyazı alt şeride
                c["kip"] = "ust_kart"; c["a"], c["b"] = [.5, .5, 1.0], [.5, .5, .97]
            if o.get("klip"): c["klip"] = o["klip"]
            ilk = son = g
        if o.get("bas"): c["baslik"] = {"buyuk": o["bas"][0], "kucuk": o["bas"][1] or " "}
        if o.get("kr"): c["karart"] = o["kr"]
        if onceki == ilk: uyar.append(f"art arda aynı görsel {ilk} @cümle {i0}")
        onceki = son
        ns = len(g) if isinstance(g, list) else 1
        sure_e = sure / ns
        lim = 5.7 if t < 125 else 6.0
        if sure_e > lim and not (isinstance(g, str) and g.startswith(("gr_", "kart_"))): uyar.append(f"uzun çekim {sure_e:.1f}sn @{t:.0f}sn cümle {i0}-{i1}")
        if (o.get("klip") or isinstance(g, list)) and sure_e > 5.6: uyar.append(f"klip çekimden kısa (yavaşlar) {sure:.1f}sn cümle {i0}")
        cek.append(c); t += sure
    assert sirasi == len(cum) == 153 and sum(c["n"] for c in cek) == 153
    (K / "cekimler.json").write_text(json.dumps({"not": "cekim_kur.py üretir (12.12.2026): CV/CD yok; klipli çekimde a/b uygulanmaz (video.py), fotoğraf/görselde uygulanır.", "cekimler": cek}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("çekim", len(cek), "n", sum(c["n"] for c in cek), f"tahmini {t/60:.1f} dk")
    for u in uyar: print("UYARI:", u)
main()
