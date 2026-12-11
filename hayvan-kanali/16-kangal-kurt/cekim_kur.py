"""16-kangal-kurt cekimler.json üreticisi (ÜCRETSİZ). Commons videoları/CD sahneleri hazır klip/görsellerle değiştirildi (12.12.2026).
Çalıştır: python3 cekim_kur.py   (sahne_uret.py artık kullanılmaz: CV/CD sahneleri onda duruyor)
Biçim: (ilk_cümle, son_cümle, görsel | [alt çekimler], seçenekler). Alt çekim: görsel adı ya da (görsel, klip). 1 tabanlı numara."""
import json, pathlib
K = pathlib.Path(__file__).parent
# pan kalıpları (a, b): [merkez_x, merkez_y, genişlik]
P = [([.5, .5, 1.0], [.56, .48, .80]), ([.54, .5, .84], [.46, .5, 1.0]), ([.46, .46, .9], [.58, .52, .74]), ([.5, .54, 1.0], [.44, .46, .78]), ([.58, .5, .78], [.5, .5, 1.0])]
SABIT = ([.5, .5, 1.0], [.5, .5, 1.0])
S = [
(1, 2, "kapak_vahsi_A3", dict(klip="kapak_k")),
(3, 3, "goz_gece", dict(klip="goz_k")),
(4, 4, "yz_p29", dict(klip="yz_p29_k")),
(5, 5, "hava_mera", dict(klip="hava_mera_k")),
(6, 7, "gr_yol_haritasi", {}),
(8, 8, ["foto_p8", "foto_p30"], {}),
(9, 9, "gr_nokta_12", {}),
(10, 10, "foto_p32", {}),
(11, 12, "foto_p0", dict(klip="foto_p0_k")),
(13, 13, "kangal_sakin", dict(klip="kangal_sakin_k")),
(14, 14, "kapak_kangal_tasma", {}),
(15, 15, "foto_p14", {}),
(16, 16, ["foto_p18g", "foto_p19"], {}),
(17, 17, ["foto_p8", "foto_p28"], {}),
(18, 18, "kapak_yuzyuze_1", {}),
(19, 19, "foto_p15", {}),
(20, 20, "yz_disi", dict(klip="yz_disi_k")),
(21, 21, ["foto_p18", ("yz_p14", "yz_p14_k")], {}),
(22, 22, "yz_p27", dict(klip="yz_p27_k")),
(23, 24, "foto_p27", {}),
(25, 25, "foto_p31", {}),
(26, 27, ["foto_p29", "foto_p32"], {}),
(28, 29, "kart_yol1", dict(bas=("1. YOL", "GECE AĞIL"))),
(30, 30, "agil_gece_hava", dict(klip="agil_gece_hava_k")),
(31, 31, "agil_kapali", {}),
(32, 32, "foto_p30", {}),
(33, 33, "foto_p31", {}),
(34, 34, "agil_ekip", dict(klip="agil_ekip_k")),
(35, 36, "yz_p19c", {}),
(37, 37, "tasma_makro", dict(klip="tasma_makro_k")),
(38, 38, "kangal_gece_nobet", {}),
(39, 40, ["kurt_yan", "kurt_bakis"], {}),
(41, 41, "kapak_kangal_tasma", {}),
(42, 43, ["foto_p18g", "yz_p19c"], {}),
(44, 44, "foto_p18", {}),
(45, 45, "yz_p18", dict(klip="yz_p18_k")),
(46, 46, "yz_p14b", dict(klip="yz_p14b_k")),
(47, 48, ["foto_p28", "foto_p27"], {}),
(49, 49, "foto_p14", {}),
(50, 51, "gr_olcek", {}),
(52, 53, ["foto_p15", "foto_p27"], {}),
(54, 54, ["kurt_uzaklasir", "goz_gece"], {}),
(55, 55, "kapak_yuzyuze_1", {}),
(56, 56, "yz_kuzu", dict(klip="yz_kuzu_k")),
(57, 57, "foto_kuzu", {}),
(58, 59, ["foto_p27", "foto_p30"], {}),
(60, 61, ["foto_p18", "foto_kuzu"], {}),
(62, 62, ["agil_kapali", "agil_kapali"], {}),
(63, 63, ["foto_p0", "foto_p30"], {}),
(64, 64, "kurt_uzaklasir", {}),
(65, 65, "kart_yol2", dict(bas=("2. YOL", "AÇIK MERA"))),
(66, 67, ["hava_mera", "foto_p0"], {}),
(68, 68, "foto_p15", {}),
(69, 70, ["foto_p18g", "foto_p0", "foto_p30"], {}),
(71, 71, "foto_p0e", dict(klip="foto_p0e_k")),
(72, 72, "foto_p30", {}),
(73, 73, "kurt_yan", {}),
(74, 75, ["kurt_bakis", "goz_gece"], {}),
(76, 76, "gr_nokta_surusu", {}),
(77, 78, ["foto_p8", "foto_p28"], {}),
(79, 79, "kurt_bakis", {}),
(80, 82, ["kurt_yan", "kurt_uzaklasir", "kurt_bakis"], {}),
(83, 84, "gr_nokta_14_1", {}),
(85, 85, "gr_egri", {}),
(86, 86, "foto_p29", {}),
(87, 87, "kurt_yan", {}),
(88, 89, "gr_egri", {}),
(90, 91, ["kurt_bakis", "kurt_uzaklasir"], {}),
(92, 92, "goz_gece", {}),
(93, 94, "gr_nokta_domuz", {}),
(95, 96, ["foto_p30", "foto_p31"], {}),
(97, 97, "kurt_bakis", {}),
(98, 99, ["foto_p31", "foto_p32"], {}),
(100, 101, ["agil_ekip", "kurt_yan"], {}),
(102, 102, "kurt_uzaklasir", {}),
(103, 105, ["kangal_sakin", "foto_p0", "foto_p0e"], {}),
(106, 107, "kart_yol3", dict(bas=("3. YOL – AÇIK KAPI", "GERİDE KALAN HAYVAN"))),
(108, 108, "foto_p31", {}),
(109, 109, "kurt_yan", {}),
(110, 110, "foto_p31", {}),
(111, 111, "agil_gece_hava", {}),
(112, 112, "gece1", dict(klip="gece1_k")),
(113, 113, "foto_p18", {}),
(114, 115, [("gece2", "gece2_k"), "kurt_bakis"], {}),
(116, 116, "gece3", dict(klip="gece3_k")),
(117, 117, "foto_p31", {}),
(118, 118, "foto_p30", {}),
(119, 119, "foto_p29", {}),
(120, 121, ["foto_p8", "foto_p27"], {}),
(122, 122, "gr_yol_sonuc", {}),
(123, 123, "kart_nasil", dict(bas=("NASIL BİLİYORUZ?", ""))),
(124, 124, ["yuruyen_kisi", "foto_p8"], {}),
(125, 125, "gr_nokta_domuz", {}),
(126, 126, "gr_harita_yamanlar", {}),
(127, 127, "foto_p18g", {}),
(128, 129, ["foto_p31", "foto_p32"], dict(bas=("YÜZDE 60–70", "1988 çalışmasına dayanılarak aktarılıyor"), kr=0.5)),
(130, 130, "gr_nokta_5", {}),
(131, 132, ["yz_kuzu", "foto_kuzu"], {}),
(133, 135, "gr_harita_namibya", {}),
(136, 136, "foto_p31", {}),
(137, 138, ["foto_p19", "foto_p15"], {}),
(139, 139, "foto_p27", {}),
(140, 140, "foto_p28", {}),
(141, 141, "gr_liste", {}),
(142, 142, "foto_p27", {}),
(143, 144, ["foto_p29", "foto_p31"], {}),
(145, 145, "foto_p14", {}),
(146, 146, "kart_karsilasma", dict(bas=("GERÇEK BİR KARŞILAŞMA", "Hayvanları dövüştürmek yasaktır"))),
(147, 148, ["kurt_bakis", "goz_gece"], {}),
(149, 150, [("kangal_gece_nobet", "kangal_gece_nobet_k"), "foto_p0e"], {}),
(151, 152, ["foto_p0", "foto_p30"], {}),
(153, 154, ["gece2", "kurt_bakis"], {}),
(155, 156, ["yuruyen_kisi", "foto_p15"], {}),
(157, 158, ["foto_p8", "foto_p27"], {}),
(159, 159, "kurt_yan", {}),
(160, 160, "kurt_uzaklasir", {}),
(161, 161, "foto_p31", {}),
(162, 163, "kart_korunmali", dict(bas=("KURT NEDEN KORUNMALI?", ""))),
(164, 165, ["kurt_bakis", "foto_p8"], {}),
(166, 167, "gr_turkiye_bati", {}),
(168, 168, "kurt_yan", {}),
(169, 169, "kapak_vahsi_A3", dict(ab=([.62, .5, .8], [.5, .5, 1.0]))),
(170, 170, [("kurt_uzaklasir", "kurt_uzaklasir_k"), "kangal_sakin"], {}),
(171, 171, ["foto_p0", "foto_p31"], {}),
(172, 173, "gr_yol_ozet", {}),
(174, 175, [("yz_p19c", "yz_p19c_k"), "foto_p19"], {}),
(176, 176, "kurt_yan", dict(klip="kurt_yan_k")),
(177, 177, "foto_p14", {}),
(178, 179, ["kurt_yan", "foto_p14"], {}),
(180, 182, "gunbatimi", dict(klip="gunbatimi_k", ab=SABIT)),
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
    assert sirasi == len(cum) == 182 and sum(c["n"] for c in cek) == 182
    (K / "cekimler.json").write_text(json.dumps({"not": "cekim_kur.py üretir (12.12.2026): CV/CD yok; klipli çekimde a/b uygulanmaz (video.py), fotoğraf/görselde uygulanır.", "cekimler": cek}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("çekim", len(cek), "n", sum(c["n"] for c in cek), f"tahmini {t/60:.1f} dk")
    for u in uyar: print("UYARI:", u)
main()
