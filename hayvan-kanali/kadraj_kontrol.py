"""Shorts kadraj denetimi (30 Kasım; kalite kontrolün iki pakette elle yakaladığı kusur için).

Dikey videolarda üst yazı ekranın üst ~%17'sini kaplar. Hayvanın başı/gözü o bandın altında kalmalı.

Nasıl çalışır:
  - gorseller.json'daki her görsele görsel denetçinin KABUL sırasında verdiği baş konumu yazılır:
      "bas": [x, y_goz, y_tepe]   (0–1; gözün yeri ve başın en üst noktası: ibik, kulak ucu; ör. [0.45, 0.33, 0.22])
      y_tepe isteğe bağlı; başsız sahnede "bas": null
  - Her çekimin (alt çekimler dahil) başlangıç, orta ve bitiş kadrajı video.py'nin kamera hesabıyla aynı
    biçimde hesaplanır; başın ekrandaki yüksekliği bulunur.
  - Göz ekranda görünüyor ve yüksekliği %22'nin üstündeyse (yazı bandı + pay) → HATA.
    Başın tepesi (ibik, kulak ucu) %12'nin üstünde → yalnız UYARI (göz yakın planında kulak kesilmesi bilinçli olabilir).
    Baş kadrajın biraz üstünde (yarım görünüyor, -%10..0) → HATA. Baş tamamen dışarıdaysa sorun yok
    (ör. yalnız tüy yakın planı).
  - Klipli çekimde yalnız ilk kare denetlenir (kz/ky); hareketi kare sayfasından göz kontrol eder.
  - Ayrıca her cümlenin başı/ortası/sonundan kare alan, yazı bandını kırmızı çizgiyle gösteren
    kadraj_kontrol.jpg üretir (teslimden önce bir kez bakılır).

Kullanım:  python kadraj_kontrol.py deneme-3d/g9-tavuk-dinozor [--duzelt]  (--duzelt: hatalı a/b kadrajlarını gözü %42 yüksekliğe getirir)
"""
import json
import pathlib
import subprocess
import sys

from PIL import Image, ImageDraw

KOK = pathlib.Path(__file__).parent
BANT = 0.22        # baş bu yüksekliğin üstündeyse yazının altına girer
YARIM = -0.10      # baş bu kadar dışarıdaysa "yarım görünüyor" sayılır
BANT_KANCA = 0.35  # 7 Ara: kanca 70 px aşağı indi (video.py) → kanca kapağı (ilk 1,6 sn) ekranın üst ~%30'unu kaplar; ilk çekimin başında göz bunun altında olmalı
TEPE = 0.12        # başın tepesi (ibik, kulak ucu) bunun üstündeyse yazıya değer → uyarı
VARSAYILAN_UST = ([0.5, 0.5, 1.0], [0.5, 0.5, 0.85])
VARSAYILAN_ALT = ([0.5, 0.5, 0.92], [0.5, 0.5, 0.74])
G, Y = 1080, 1920


def _bas_ekranda(gen_g, yuk_g, cx, cy, w, bx, by):
    oran = G / Y
    gen = min(w, 1.0) * min(gen_g, yuk_g * oran)
    yuk = gen / oran
    x0 = min(max(cx * gen_g - gen / 2, 0), gen_g - gen)
    y0 = min(max(cy * yuk_g - yuk / 2, 0), yuk_g - yuk)
    return (bx * gen_g - x0) / gen, (by * yuk_g - y0) / yuk


def denetle(klasor):
    klasor = pathlib.Path(klasor)
    if not (klasor / "cekimler.json").exists() or not (klasor / "gorseller.json").exists():
        return [], [], []
    plan = json.loads((klasor / "cekimler.json").read_text(encoding="utf-8"))["cekimler"]
    gj = json.loads((klasor / "gorseller.json").read_text(encoding="utf-8"))
    gorseller = {g["ad"]: g for g in (gj["gorseller"] if isinstance(gj, dict) else gj)}
    hatalar, uyarilar, eksik = [], [], set()
    sen_yol = klasor / "senaryo.json"
    kanca_var = sen_yol.exists() and bool(json.loads(sen_yol.read_text(encoding="utf-8")).get("kanca"))
    for i, c in enumerate(plan):
        liste = c.get("gorseller") or [c]
        alt_mi = bool(c.get("gorseller"))
        for j, g in enumerate(liste):
            g = {"gorsel": g} if isinstance(g, str) else g
            ad = g.get("gorsel")
            tanim = gorseller.get(ad, {})
            if "bas" not in tanim:
                eksik.add(ad)
                continue
            if tanim["bas"] is None:  # başsız sahne (ayak, fosil, sürü, manzara)
                continue
            yol = klasor / "gorseller" / f"{ad}.jpg"
            if not yol.exists():
                continue
            gen_g, yuk_g = Image.open(yol).size
            bx, by = tanim["bas"][0], tanim["bas"][1]
            bt = tanim["bas"][2] if len(tanim["bas"]) > 2 else None
            yer = f"çekim {i + 1}" + (f".{j + 1}" if alt_mi else "") + f" ({ad})"
            if g.get("klip"):
                kz, kx, ky = max(1.0, g.get("kz", 1.0)), g.get("kx", 0.5), g.get("ky", 0.5)
                ey = by * kz - (kz - 1) * ky
                ex = bx * kz - (kz - 1) * kx
                anlar = [("klip ilk kare", ex, ey, None if bt is None else bt * kz - (kz - 1) * ky)]
            else:
                va, vb = VARSAYILAN_ALT if alt_mi else VARSAYILAN_UST
                a, b = g.get("a", va), g.get("b", vb)
                anlar = []
                for etiket, p in (("başlangıç", 0.0), ("orta", 0.5), ("bitiş", 1.0)):
                    cx, cy, w = (u + (v - u) * p for u, v in zip(a, b))
                    ex, ey = _bas_ekranda(gen_g, yuk_g, cx, cy, w, bx, by)
                    et = None if bt is None else _bas_ekranda(gen_g, yuk_g, cx, cy, w, bx, bt)[1]
                    anlar.append((etiket, ex, ey, et))
            for etiket, ex, ey, et in anlar:
                if not (0 <= ex <= 1):
                    continue
                if kanca_var and i == 0 and j == 0 and etiket in ("başlangıç", "klip ilk kare") and BANT <= ey < BANT_KANCA:
                    hatalar.append(f"{yer} {etiket}: göz ekranın %{ey * 100:.0f} yüksekliğinde, kanca kapağı yazısının altında kalıyor (sınır %{BANT_KANCA * 100:.0f})")
                if et is not None and 0 <= ey and YARIM <= et < TEPE:
                    uyarilar.append(
                        f"{yer} {etiket}: başın tepesi (ibik/kulak) ekranın %{max(et, 0) * 100:.0f} yüksekliğinde, yazıya biniyor")
                if 0 <= ey < BANT:
                    hatalar.append(f"{yer} {etiket}: baş ekranın %{ey * 100:.0f} yüksekliğinde (yazı bandı %{BANT * 100:.0f})")
                elif YARIM <= ey < 0:
                    hatalar.append(f"{yer} {etiket}: baş kadrajın üstünden yarım taşıyor")
    return hatalar, uyarilar, sorted(eksik)


def duzelt(klasor, hedef=0.42):
    """Hatalı a/b kadrajlarında yakınlaştırma merkezini (cy) gözü ekranın `hedef` yüksekliğine getirecek biçimde ayarlar.
    Yalnız baş konumu (bas) bilinen, klipsiz alt çekimlere dokunur; genişlik (w) korunur. Değişen uç sayısını döndürür."""
    klasor = pathlib.Path(klasor)
    plan_yol = klasor / "cekimler.json"
    veri = json.loads(plan_yol.read_text(encoding="utf-8"))
    gj = json.loads((klasor / "gorseller.json").read_text(encoding="utf-8"))
    gorseller = {g["ad"]: g for g in (gj["gorseller"] if isinstance(gj, dict) else gj)}
    oran = G / Y
    degisen = 0
    for c in veri["cekimler"]:
        alt_mi = bool(c.get("gorseller"))
        liste = c.get("gorseller") or [c]
        for g in liste:
            if isinstance(g, str) or g.get("klip"):
                continue
            tanim = gorseller.get(g.get("gorsel"), {})
            if not tanim.get("bas"):
                continue
            yol = klasor / "gorseller" / f"{g['gorsel']}.jpg"
            if not yol.exists():
                continue
            gen_g, yuk_g = Image.open(yol).size
            bx, by = tanim["bas"][0], tanim["bas"][1]
            va, vb = VARSAYILAN_ALT if alt_mi else VARSAYILAN_UST
            for anahtar, vars_ in (("a", va), ("b", vb)):
                cx, cy, w = g.get(anahtar, vars_)
                _, ey = _bas_ekranda(gen_g, yuk_g, cx, cy, w, bx, by)
                if ey >= BANT + 0.03:
                    continue
                gen = min(w, 1.0) * min(gen_g, yuk_g * oran)
                yuk = gen / oran
                y0 = min(max(by * yuk_g - hedef * yuk, 0), yuk_g - yuk)
                yeni_cy = round((y0 + yuk / 2) / yuk_g, 3)
                if abs(yeni_cy - cy) > 1e-3:
                    g[anahtar] = [cx, yeni_cy, w]
                    degisen += 1
    plan_yol.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
    return degisen


def kare_sayfasi(klasor):
    """Her cümlenin başı/ortası/sonundan kare; yazı bandı kırmızı çizgiyle. kadraj_kontrol.jpg"""
    klasor = pathlib.Path(klasor)
    video = klasor / "video.mp4"
    if not video.exists():
        return None
    sys.path.insert(0, str(KOK))
    import video as vmod
    zaman, _, _, _ = vmod.cizelge(klasor)
    anlar = []
    for c in zaman:
        anlar += [c["bas"] + 0.1, (c["bas"] + c["bit"]) / 2, max(c["bit"] - 0.1, c["bas"] + 0.1)]
    kg, ky = 180, 320
    sutun = 9
    sayfa = Image.new("RGB", (sutun * (kg + 4), -(-len(anlar) // sutun) * (ky + 4)), (20, 20, 20))
    gecici = klasor / "_kadraj.jpg"
    for n, t in enumerate(anlar):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1", str(gecici)], check=True)
        k = Image.open(gecici).convert("RGB").resize((kg, ky))
        d = ImageDraw.Draw(k)
        d.line([(0, int(ky * 0.17)), (kg, int(ky * 0.17))], fill=(255, 40, 40), width=2)
        d.text((3, ky - 14), f"{n // 3 + 1}.{n % 3 + 1}", fill=(255, 255, 0))
        sayfa.paste(k, (n % sutun * (kg + 4), n // sutun * (ky + 4)))
    gecici.unlink(missing_ok=True)
    cikti = klasor / "kadraj_kontrol.jpg"
    sayfa.save(cikti, quality=85)
    return cikti


if __name__ == "__main__":
    k = KOK / sys.argv[1]
    if "--duzelt" in sys.argv:
        print("düzeltilen kadraj ucu:", duzelt(k))
    h, u, e = denetle(k)
    for s in h:
        print("HATA:", s)
    for s in u:
        print("UYARI:", s)
    if e:
        print("baş konumu (bas) yazılmamış görseller:", ", ".join(e))
    print("kare sayfası:", kare_sayfasi(k))
    print("SONUÇ:", "temiz" if not h else f"{len(h)} kadraj hatası")
