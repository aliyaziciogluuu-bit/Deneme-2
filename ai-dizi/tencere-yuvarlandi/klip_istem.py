"""klipler.json'daki her klibin "eylem" + "kimler" alanından Kling istemini ve olumsuz istemini kurar (3 Ara 2026).
Ders (b01 kare taraması): ortak istem tüm karakterlerin işaretlerini saydığında Kling işaretleri karakterler arasında
taşıdı (Simit'e taç, Berrin'e gözlük...). Bu yüzden: olumlu istemde yalnız sahnedeki karakterlerin işareti,
sahnede olmayanların işaretleri olumsuz istemde ("olumsuz" alanı; klip.py bunu Kling'e gönderir).
Kullanım: python3 klip_istem.py <bölüm_klasörü>"""
import json, pathlib, sys

ISARET = {
    "simit": ("Simit", "a red knitted scarf around the lower part of his ring"),
    "berrin": ("Berrin", "a small gold-leaf tiara"),
    "cemile": ("Cemile", "a blue flower enamel pattern and a single blue hairdo lid attached to her head"),
    "kenan": ("Kenan", "a thin curled black mustache and his cheese-slice body"),
    "dilek": ("Dilek", "a green ribbon bow"),
    "saniye": ("Saniye", "a purple ribbon bow"),
    "tahsin": ("Tahsin", "round wire glasses"),
}
YASAK = {"berrin": ["crown", "tiara"], "tahsin": ["glasses", "spectacles"], "simit": ["scarf"],
         "cemile": ["blue flowers", "flower pattern"], "kenan": ["mustache"],
         "dilek": ["ribbon", "bow"], "saniye": ["ribbon", "bow"]}
TEMEL = ("extra limbs, mutated anatomy, morphing, melting, text, letters, watermark, humans, human hands, "
         "new characters, duplicated characters, faces on background objects, accessories moving between characters")

def kur(k):
    kim = k.get("kimler", [])
    poz = " ".join(f"{ISARET[x][0]} keeps {ISARET[x][1]}." for x in kim)
    k["istem"] = (k["eylem"] + " Smooth fluid natural animation, stylized 3D soap-opera style, each character keeps exactly "
                  "the same shape, colors, face and accessories as in the image. " + poz +
                  " No new characters, no humans, no morphing, no text.").replace("  ", " ")
    serbest = {w for x in kim for w in YASAK.get(x, [])}
    yasak = sorted({w for x, v in YASAK.items() if x not in kim for w in v} - serbest)
    k["olumsuz"] = TEMEL + (", " + ", ".join(yasak) if yasak else "")
    return k

if __name__ == "__main__":
    yol = pathlib.Path(sys.argv[1]) / "klipler.json"
    d = json.loads(yol.read_text(encoding="utf-8"))
    d["klipler"] = [kur(k) for k in d["klipler"]]
    yol.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(d["klipler"]), "klip istemi kuruldu")
