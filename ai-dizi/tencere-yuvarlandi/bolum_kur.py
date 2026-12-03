"""Tek bir bölüm tasarımından (tasarim.json) senaryo.json, gorseller.json, klipler.json ve cekimler.json kurar (3 Ara 2026, 2. sürüm).
Tasarım: her sahne = mekân + kimler + görsel istemi + klip eylemi + replikler. Konuşan karakterin ağız hareketi klip
istemine otomatik eklenir; sabit mekân görseli her sahneye referans olarak verilir.
Kullanım: python3 bolum_kur.py <bölüm_klasörü>   (sonra: uret_sahne.py, denetim, klip_istem.py zaten içeride çağrılır)"""
import json, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from klip_istem import kur as klip_kur, ISARET

KOK = pathlib.Path(__file__).parent
klasor = pathlib.Path(sys.argv[1])
t = json.loads((klasor / "tasarim.json").read_text(encoding="utf-8"))
b1 = json.loads((KOK / "b01" / "senaryo.json").read_text(encoding="utf-8"))

SES = {"tahsin": ("Algenib", "Old sarcastic Istanbul neighbor, gravelly elderly male voice, dry wit, native Istanbul Turkish"),
       "simit": ("Achird", "Young kind-hearted Turkish man, warm voice, native Istanbul Turkish"),
       "berrin": ("Leda", "Young elegant Turkish woman, soft noble voice, soap-opera heroine, native Istanbul Turkish"),
       "cemile": ("Gacrux", "Dramatic Turkish mother-in-law, loud shrill voice, over-the-top soap opera, native Istanbul Turkish"),
       "kenan": ("Algieba", "Smooth sly Turkish soap-opera villain, velvety low voice, smug, native Istanbul Turkish"),
       "dilek": ("Laomedeia", "Young touchy Turkish woman, quick and emotional, comic, native Istanbul Turkish"),
       "saniye": ("Despina", "Young cunning Turkish woman, sharp sarcastic voice, native Istanbul Turkish")}
TARIF = {
    "simit": "Simit Selim (a golden-brown Turkish simit sesame bagel ring character wearing a red knitted scarf around the lower part of the ring, never over the eyes)",
    "berrin": "Baklava Berrin (a glossy square baklava character with layered golden pastry, green pistachio on top, shiny syrup drops, small gold-leaf tiara on top)",
    "cemile": "Çaydanlık Cemile Hanım (a white enamel Turkish teapot-kettle character with blue flower pattern; her lid IS her blue hairdo bun, only one lid, nothing floating above her head; spout like a nose)",
    "kenan": "Kaşar Kenan (his whole body IS one tall pale yellow kaşar cheese slice with holes, exactly like the reference; his face is on the slice itself; a black vest is painted on the lower part of the slice; thin curled black mustache, half-closed sly eyes; thin cheese-colored arms and legs; no human torso, no shirt collar, no neck, no human skin)",
    "dilek": "Dolma Dilek (a stuffed green bell pepper character with rice peeking from the top and a bright green ribbon bow)",
    "saniye": "Sarma Saniye (a rolled dark green grape-leaf sarma character with visible veins, a bright purple ribbon bow and narrow scheming eyes)",
    "tahsin": "Turşu Tahsin (an old wrinkled pickled cucumber character inside a glass jar of brine, round wire glasses)"}
REF = {k: f"ref_{k}.jpg" for k in TARIF}
STIL = ("Stylized 3D animated soap-opera scene, cinematic dramatic night lighting, expressive adult-drama facial acting "
        "(not babyish), glossy realistic food/object textures, big expressive eyes with eyebrows, small arms and legs. "
        "Vertical 9:16, full-bleed, no black bars. The room is EXACTLY the kitchen from the location reference image "
        "(same refrigerator, countertop, stove, tiles and window).")
SON = ("Keep each character exactly like its reference image (same shape, colors, face and identifying mark). No other characters, "
       "no faces on background objects, faceless glasses and spoons only, no humans, no text, no letters, no logos, "
       "plain featureless shelf rims, blank unlabeled jars.")

(klasor / "gorseller").mkdir(parents=True, exist_ok=True)
(klasor / "adaylar").mkdir(exist_ok=True)
for k in REF.values():
    shutil.copy2(KOK / "karakterler" / k, klasor / "gorseller" / k)
for m in ("mutfak", "buzdolabi", "ocak"):
    shutil.copy2(KOK / "mekan" / "gorseller" / f"{m}.jpg", klasor / "gorseller" / f"mekan_{m}.jpg")

gorseller, klipler, cumleler, cekimler = [], [], [], []
for s in t["sahneler"]:
    ad, kim = s["ad"], s.get("kimler", [])
    if s.get("istem"):
        tarif = " ".join(f"{TARIF[k]}." for k in kim)
        gorseller.append({"ad": ad, "refler": [f"mekan_{s['mekan']}.jpg"] + [REF[k] for k in kim],
                          "istem": f"{s['istem']} Characters: {tarif}"})
    konusan = sorted({r[0] for r in s.get("replikler", []) if r[0] in kim})
    agiz = " ".join(f"{ISARET[k][0]} talks with clearly visible, expressive mouth movement while speaking." for k in konusan)
    gorsel = s.get("gorsel", ad)
    if s.get("eylem"):
        klipler.append({"ad": gorsel, "gorsel": gorsel, "sure": 5, "kimler": kim, "eylem": f"{s['eylem']} {agiz}".strip()})
    n0 = len(cumleler)
    for r in s.get("replikler", []):
        k, yazi = r[0], r[1]
        ses, usl = SES[k]
        c = {"yazi": yazi, "kim": k, "ses_adi": ses, "uslup": r[2] if len(r) > 2 and r[2] else usl}
        if len(r) > 3:
            c.update(r[3])
        cumleler.append(c)
    for j in range(n0, len(cumleler)):  # her replik ayrı çekim; aynı sahnenin replikleri klibin ardışık parçalarını oynatır
        cekimler.append({"n": 1, "sahne": gorsel, "sira": j - n0, "adet": len(cumleler) - n0})

sen = {k: v for k, v in b1.items() if k not in ("sahneler",)}
sen.update({k: t[k] for k in ("baslik", "bolum", "etiketler", "sabit_yorum", "aciklama", "kanca") if k in t})
sen["ara_cumle"] = t.get("ara_cumle", 0.35)  # diyalogda konuşmacı değişimi için nefes payı
sen["sahneler"] = [{"ad": f"Bölüm {t['bolum']}", "cumleler": cumleler}]
(klasor / "senaryo.json").write_text(json.dumps(sen, ensure_ascii=False, indent=1), encoding="utf-8")
(klasor / "gorseller.json").write_text(json.dumps({"stil": STIL, "son": SON, "gorseller": gorseller}, ensure_ascii=False, indent=1), encoding="utf-8")
(klasor / "klipler.json").write_text(json.dumps({"model": "kling", "bitis": "yok", "klipler": [klip_kur(k) for k in klipler]},
                                                 ensure_ascii=False, indent=1), encoding="utf-8")
(klasor / "_cekim_taslak.json").write_text(json.dumps(cekimler, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(gorseller)} görsel, {len(klipler)} klip, {len(cumleler)} replik")
