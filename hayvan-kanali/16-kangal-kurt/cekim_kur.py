"""16-kangal-kurt cekimler.json üreticisi (ÜCRETSİZ). Commons videoları/CD sahneleri hazır klip/görsellerle değiştirildi (12.12.2026).
Çalıştır: python3 cekim_kur.py   (sahne_uret.py artık kullanılmaz: CV/CD sahneleri onda duruyor)
Biçim: (ilk_cümle, son_cümle, görsel | [alt çekimler], seçenekler). Alt çekim: görsel adı ya da (görsel, klip). 1 tabanlı numara."""
import json, pathlib
K = pathlib.Path(__file__).parent
# pan kalıpları (a, b): [merkez_x, merkez_y, genişlik]
P = [([.5, .5, 1.0], [.56, .48, .80]), ([.54, .5, .84], [.46, .5, 1.0]), ([.46, .46, .9], [.58, .52, .74]), ([.5, .54, 1.0], [.44, .46, .78]), ([.58, .5, .78], [.5, .5, 1.0])]
SABIT = ([.5, .5, 1.0], [.5, .5, 1.0])
S = [  # 12 Ara 6. tur: 112 cümle (metin editörü düzeltmeleri; _harita_tur6.json ile eşlendi)
(1, 2, 'kapak_vahsi_A3', {'klip': 'kapak_k'}),
(3, 4, 'gr_yol_haritasi', {}),
(5, 5, 'kurt_bozkir', {}),
(6, 6, 'foto_p32', {}),
(7, 7, 'foto_p0', {'klip': 'foto_p0_k'}),
(8, 8, 'kapak_kangal_tasma', {}),
(9, 9, 'yz_p14', {'klip': 'yz_p14_k'}),
(10, 10, 'kapak_yuzyuze_1', {}),
(11, 11, 'foto_p15', {}),
(12, 12, [('yz_disi', 'yz_disi_k'), 'foto_p15'], {}),
(13, 13, 'yz_p27', {'klip': 'yz_p27_k'}),
(14, 14, 'kangal_sakin', {'klip': 'kangal_sakin_k'}),
(15, 16, 'foto_p27', {}),
(17, 17, 'foto_p31', {}),
(18, 18, 'kart_yol1', {'bas': ('1. YOL', 'GECE AĞIL')}),
(19, 19, 'agil_gece_hava', {'klip': 'agil_gece_hava_k'}),
(20, 20, 'foto_p30', {}),
(21, 21, 'foto_p31', {}),
(22, 22, 'agil_ekip', {'klip': 'agil_ekip_k'}),
(23, 24, 'yz_p19c', {'klip': 'yz_p19c_k'}),
(25, 25, 'tasma_makro', {'klip': 'tasma_makro_k'}),
(26, 27, ['kurt_yan', 'kurt_bakis'], {}),
(28, 28, 'kapak_kangal_tasma', {}),
(29, 29, 'foto_p18g', {}),
(30, 30, 'foto_p18', {'ab': ([0.5, 0.3, 0.9], [0.5, 0.27, 1.0])}),
(31, 31, 'gr_olcek', {}),
(32, 32, 'kurt_yan', {'klip': 'kurt_yan_k'}),
(33, 33, ['agil_kapali', 'agil_ekip'], {}),
(34, 34, ['foto_p0', 'hava_mera'], {}),
(35, 35, 'kurt_uzaklasir', {}),
(36, 36, 'kart_yol2', {'bas': ('2. YOL', 'AÇIK MERA')}),
(37, 37, 'hava_mera', {'klip': 'hava_mera_k'}),
(38, 38, 'foto_p15', {}),
(39, 40, [('kangal_gece_nobet', 'kangal_gece_nobet_k'), 'foto_p18g'], {}),
(41, 41, 'kurt_bozkir', {}),
(42, 42, 'goz_gece', {'klip': 'goz_k'}),
(43, 43, 'gr_nokta_surusu', {}),
(44, 45, ['kurt_bozkir', 'foto_p0'], {}),
(46, 46, 'kurt_iz', {}),
(47, 48, 'gr_nokta_domuz', {}),
(49, 50, ['foto_p19', 'kurt_bakis'], {}),
(51, 51, 'agil_ekip', {}),
(52, 52, ['yuruyen_kisi', 'foto_p32'], {}),
(53, 54, [('kangal_sakin', 'kangal_sakin_k'), 'kurt_yan'], {}),
(55, 55, 'kurt_uzaklasir', {'klip': 'kurt_uzaklasir_k'}),
(56, 56, [('yz_p14b', 'yz_p14b_k'), ('foto_p0e', 'foto_p0e_k')], {}),
(57, 58, 'kart_yol3', {'bas': ('3. YOL – AÇIK KAPI', 'GERİDE KALAN HAYVAN')}),
(59, 59, 'foto_p31', {}),
(60, 60, [('yz_p29', 'yz_p29_k'), 'foto_p28'], {}),
(61, 61, 'agil_gece_hava', {}),
(62, 62, 'gece1', {'klip': 'gece1_k'}),
(63, 63, 'foto_p18', {'ab': ([0.5, 0.28, 1.0], [0.5, 0.3, 0.85])}),
(64, 65, [('gece2', 'gece2_k'), 'kurt_bakis'], {}),
(66, 66, 'gece3', {'klip': 'gece3_k'}),
(67, 67, 'yz_kuzu', {'klip': 'yz_kuzu_k'}),
(68, 68, 'foto_p8', {}),
(69, 69, 'gr_yol_sonuc', {}),
(70, 70, 'kart_nasil', {'bas': ('KÖPEK İŞE YARIYOR MU?', '')}),
(71, 72, ['foto_p31', 'foto_p32'], {'bas': ('YÜZDE 60–70', '1988 çalışmasına dayanılarak aktarılıyor'), 'kr': 0.5}),
(73, 74, 'gr_nokta_5', {}),
(75, 75, ['yz_kuzu', 'foto_kuzu'], {}),
(76, 76, 'nam_cita_savan', {'klip': 'nam_cita_savan_k'}),
(77, 77, 'nam_iz', {'klip': 'nam_iz_k'}),
(78, 78, 'nam_cita_savan', {'ab': ([0.35, 0.62, 0.55], [0.3, 0.6, 0.45])}),
(79, 79, 'nam_kangal_teslim', {'klip': 'nam_kangal_teslim_k', 'kz': 1.7, 'ky': 0}),
(80, 81, 'gr_harita_namibya', {}),
(82, 82, 'nam_cita_savan', {'ab': ([0.6, 0.4, 0.8], [0.5, 0.45, 0.7])}),
(83, 83, 'nam_kangal_nobet', {'klip': 'nam_kangal_nobet_k', 'kz': 1.6, 'ky': 0}),
(84, 84, 'nam_iz', {'ab': ([0.65, 0.7, 0.6], [0.6, 0.65, 0.75])}),
(85, 85, 'nam_kangal_teslim', {'ab': ([0.56, 0.31, 0.46], [0.5, 0.33, 0.52])}),
(86, 86, 'nam_gunbatimi', {'klip': 'nam_gunbatimi_k', 'kz': 1.7, 'ky': 0, 'kx': 0.3}),
(87, 87, 'kapak_kangal_tasma', {}),
(88, 89, ['foto_p29', 'tasma_makro'], {}),
(90, 90, 'kapak_yuzyuze_1', {}),
(91, 91, 'kart_karsilasma', {'bas': ('GERÇEK BİR KARŞILAŞMA', '')}),
(92, 93, [('kangal_gece_nobet', 'kangal_gece_nobet_k'), 'foto_p0e'], {}),
(94, 96, ['foto_p0', 'kurt_cift', 'gece2'], {}),
(97, 97, 'kurt_bakis', {}),
(98, 98, 'kart_korunmali', {'bas': ('KURT NEDEN KORUNMALI?', '')}),
(99, 99, 'yam_dag', {'klip': 'yam_dag_k'}),
(100, 100, 'gr_harita_yamanlar', {}),
(101, 101, 'yam_fotokapan', {'klip': 'yam_fotokapan_k'}),
(102, 102, 'yam_kurt_kamera', {'klip': 'yam_kurt_kamera_k'}),
(103, 103, 'kurt_cift', {}),
(104, 104, 'yam_kurt_kamera', {'ab': ([0.6, 0.55, 0.6], [0.55, 0.5, 0.8])}),
(105, 105, 'yuruyen_kisi', {}),
(106, 106, 'kangal_gece_nobet', {}),
(107, 107, 'kapak_vahsi_A3', {'ab': ([0.62, 0.5, 0.8], [0.5, 0.5, 1.0])}),
(108, 108, [('kurt_uzaklasir', 'kurt_uzaklasir_k'), 'kangal_sakin'], {}),
(109, 109, ['hava_mera', 'agil_kapali'], {}),
(110, 110, 'kurt_yan', {}),
(111, 112, 'gunbatimi', {'klip': 'gunbatimi_k', 'ab': ([0.5, 0.5, 1.0], [0.5, 0.5, 1.0])}),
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
        if o.get("kz"): c["kz"] = o["kz"]; c["ky"] = o.get("ky", 0.5); c["kx"] = o.get("kx", 0.5)  # 12 Ara: klipte yakınlaştırma (köpek karnı kadraj dışı)
        if onceki == ilk: uyar.append(f"art arda aynı görsel {ilk} @cümle {i0}")
        onceki = son
        ns = len(g) if isinstance(g, list) else 1
        sure_e = sure / ns
        lim = 5.7 if t < 125 else 6.0
        if sure_e > lim and not (isinstance(g, str) and g.startswith(("gr_", "kart_"))): uyar.append(f"uzun çekim {sure_e:.1f}sn @{t:.0f}sn cümle {i0}-{i1}")
        if (o.get("klip") or isinstance(g, list)) and sure_e > 5.6: uyar.append(f"klip çekimden kısa (yavaşlar) {sure:.1f}sn cümle {i0}")
        cek.append(c); t += sure
    assert sirasi == len(cum) == 112 and sum(c["n"] for c in cek) == 112
    (K / "cekimler.json").write_text(json.dumps({"not": "cekim_kur.py üretir (12.12.2026): CV/CD yok; klipli çekimde a/b uygulanmaz (video.py), fotoğraf/görselde uygulanır.", "cekimler": cek}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("çekim", len(cek), "n", sum(c["n"] for c in cek), f"tahmini {t/60:.1f} dk")
    for u in uyar: print("UYARI:", u)
main()
