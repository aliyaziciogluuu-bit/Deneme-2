"""16-kangal-kurt cekimler.json üreticisi (ÜCRETSİZ). Commons videoları/CD sahneleri hazır klip/görsellerle değiştirildi (12.12.2026).
Çalıştır: python3 cekim_kur.py   (sahne_uret.py artık kullanılmaz: CV/CD sahneleri onda duruyor)
Biçim: (ilk_cümle, son_cümle, görsel | [alt çekimler], seçenekler). Alt çekim: görsel adı ya da (görsel, klip). 1 tabanlı numara."""
import json, pathlib
K = pathlib.Path(__file__).parent
# pan kalıpları (a, b): [merkez_x, merkez_y, genişlik]
P = [([.5, .5, 1.0], [.56, .48, .80]), ([.54, .5, .84], [.46, .5, 1.0]), ([.46, .46, .9], [.58, .52, .74]), ([.5, .54, 1.0], [.44, .46, .78]), ([.58, .5, .78], [.5, .5, 1.0])]
SABIT = ([.5, .5, 1.0], [.5, .5, 1.0])
S = [  # 12 Ara 3. tur: 148 cümle (kaynak cümleleri birleştirildi); aynı görsel en çok 4 çekim; gr_ kartları ust_kart kipinde
(1, 2, 'kapak_vahsi_A3', dict(klip='kapak_k')),
(3, 3, 'goz_gece', dict(klip='goz_k')),
(4, 4, 'yz_p29', dict(klip='yz_p29_k')),
(5, 5, 'hava_mera', dict(klip='hava_mera_k')),
(6, 7, 'gr_yol_haritasi', {}),
(8, 8, 'gr_nokta_12', {}),
(9, 9, 'foto_p32', {}),
(10, 10, 'foto_p0', dict(klip='foto_p0_k')),
(11, 11, 'kapak_kangal_tasma', {}),
(12, 12, 'foto_p14', {}),
(13, 13, 'kapak_yuzyuze_1', {}),
(14, 14, 'foto_p15', {}),
(15, 15, 'yz_disi', dict(klip='yz_disi_k')),
(16, 16, ['foto_p18', ('yz_p14', 'yz_p14_k')], {}),
(17, 17, 'yz_p27', dict(klip='yz_p27_k')),
(18, 18, 'kangal_sakin', dict(klip='kangal_sakin_k')),
(19, 20, 'foto_p27', {}),
(21, 21, 'foto_p31', {}),
(22, 23, [('yz_p14b', 'yz_p14b_k'), 'foto_p29'], {}),
(24, 25, 'kart_yol1', dict(bas=('1. YOL', 'GECE AĞIL'))),
(26, 26, 'agil_gece_hava', dict(klip='agil_gece_hava_k')),
(27, 27, 'agil_kapali', {}),
(28, 28, 'foto_p30', {}),
(29, 29, 'foto_p31', {}),
(30, 30, 'agil_ekip', dict(klip='agil_ekip_k')),
(31, 32, 'yz_p19c', {}),
(33, 33, 'tasma_makro', dict(klip='tasma_makro_k')),
(34, 34, 'kangal_gece_nobet', {}),
(35, 36, ['kurt_yan', 'kurt_bakis'], {}),
(37, 37, 'kapak_kangal_tasma', {}),
(38, 39, ['foto_p18g', 'yz_p19c'], {}),
(40, 40, 'foto_p18', {}),
(41, 41, 'gr_olcek', {}),
(42, 42, 'kurt_yan', dict(klip='kurt_yan_k')),
(43, 43, 'kapak_yuzyuze_1', {}),
(44, 44, ['agil_kapali', 'agil_ekip'], {}),
(45, 45, ['foto_p0', 'hava_mera'], {}),
(46, 46, 'kurt_uzaklasir', {}),
(47, 47, 'kart_yol2', dict(bas=('2. YOL', 'AÇIK MERA'))),
(48, 49, [('hava_mera', 'hava_mera_k'), 'foto_p28'], {}),
(50, 50, 'foto_p15', {}),
(51, 52, [('kangal_gece_nobet', 'kangal_gece_nobet_k'), 'foto_p18g'], {}),
(53, 53, 'foto_p0e', dict(klip='foto_p0e_k')),
(54, 54, 'foto_p30', {}),
(55, 55, 'kurt_bozkir', {}),
(56, 57, ['goz_gece', 'kurt_cift'], {}),
(58, 58, 'gr_nokta_surusu', {}),
(59, 59, 'foto_p28', {}),
(60, 62, ['kurt_bozkir', 'foto_p0', 'kurt_iz'], {}),
(63, 63, 'goz_gece', {}),
(64, 64, 'kurt_iz', {}),
(65, 66, 'gr_nokta_domuz', {}),
(67, 68, ['foto_p19', 'kurt_bakis'], {}),
(69, 69, 'agil_ekip', {}),
(70, 70, ['yuruyen_kisi', 'foto_p32'], {}),
(71, 72, [('kangal_sakin', 'kangal_sakin_k'), 'kurt_yan'], {}),
(73, 73, 'kurt_uzaklasir', dict(klip='kurt_uzaklasir_k')),
(74, 74, ['foto_p14', 'foto_p0e'], {}),
(75, 76, 'kart_yol3', dict(bas=('3. YOL – AÇIK KAPI', 'GERİDE KALAN HAYVAN'))),
(77, 77, 'foto_p31', {}),
(78, 78, 'kurt_cift', {}),
(79, 79, 'foto_p29', {}),
(80, 80, 'agil_gece_hava', {}),
(81, 81, 'gece1', dict(klip='gece1_k')),
(82, 82, 'foto_p18', {}),
(83, 84, [('gece2', 'gece2_k'), 'kurt_bakis'], {}),
(85, 85, 'gece3', dict(klip='gece3_k')),
(86, 86, 'yz_kuzu', dict(klip='yz_kuzu_k')),
(87, 87, 'foto_p30', {}),
(88, 88, 'foto_p32', {}),
(89, 90, ['foto_p8', 'foto_p27'], {}),
(91, 91, 'gr_yol_sonuc', {}),
(92, 92, 'kart_nasil', dict(bas=('NASIL BİLİYORUZ?', ''))),
(93, 93, ['yuruyen_kisi', 'kurt_iz'], {}),
(94, 94, 'gr_nokta_domuz', {}),
(95, 95, 'gr_harita_yamanlar', {}),
(96, 96, 'foto_p18g', {}),
(97, 98, ['foto_p31', 'foto_p32'], dict(bas=('YÜZDE 60–70', '1988 çalışmasına dayanılarak aktarılıyor'), kr=0.5)),
(99, 99, 'gr_nokta_5', {}),
(100, 100, ['yz_kuzu', 'foto_kuzu'], {}),
(101, 103, 'gr_harita_namibya', {}),
(104, 104, 'foto_p15', {}),
(105, 106, ['foto_p19', 'foto_p14'], {}),
(107, 107, 'foto_p27', {}),
(108, 108, 'foto_p28', {}),
(109, 109, 'gr_liste', {}),
(110, 110, 'kapak_kangal_tasma', {}),
(111, 112, ['foto_p29', 'tasma_makro'], {}),
(113, 113, 'kapak_yuzyuze_1', {}),
(114, 114, 'kart_karsilasma', dict(bas=('GERÇEK BİR KARŞILAŞMA', 'Hayvanları dövüştürmek yasaktır'))),
(115, 116, [('kangal_gece_nobet', 'kangal_gece_nobet_k'), 'foto_p0e'], {}),
(117, 119, ['foto_p0', 'kurt_cift', 'gece2'], {}),
(120, 120, ['foto_p14', 'agil_kapali'], {}),
(121, 121, 'goz_gece', {}),
(122, 123, ['kurt_bozkir', 'kurt_uzaklasir'], {}),
(124, 125, ['yuruyen_kisi', 'foto_p15'], {}),
(126, 127, ['foto_p8', 'foto_p27'], {}),
(128, 128, 'kurt_bakis', {}),
(129, 130, 'kart_korunmali', dict(bas=('KURT NEDEN KORUNMALI?', ''))),
(131, 132, ['kurt_iz', 'foto_p8'], {}),
(133, 134, 'gr_turkiye_bati', {}),
(135, 135, 'kurt_bozkir', {}),
(136, 136, 'kapak_vahsi_A3', dict(ab=([0.62, 0.5, 0.8], [0.5, 0.5, 1.0]))),
(137, 137, [('kurt_uzaklasir', 'kurt_uzaklasir_k'), 'kangal_sakin'], {}),
(138, 138, ['hava_mera', 'agil_kapali'], {}),
(139, 140, 'gr_yol_ozet', {}),
(141, 142, [('yz_p19c', 'yz_p19c_k'), 'foto_p19'], {}),
(143, 143, 'kurt_yan', dict(klip='kurt_yan_k')),
(144, 144, 'kangal_sakin', {}),
(145, 146, ['kurt_yan', 'foto_p18g'], {}),
(147, 148, 'gunbatimi', dict(klip='gunbatimi_k', ab=SABIT)),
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
    assert sirasi == len(cum) == 148 and sum(c["n"] for c in cek) == 148
    (K / "cekimler.json").write_text(json.dumps({"not": "cekim_kur.py üretir (12.12.2026): CV/CD yok; klipli çekimde a/b uygulanmaz (video.py), fotoğraf/görselde uygulanır.", "cekimler": cek}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("çekim", len(cek), "n", sum(c["n"] for c in cek), f"tahmini {t/60:.1f} dk")
    for u in uyar: print("UYARI:", u)
main()
