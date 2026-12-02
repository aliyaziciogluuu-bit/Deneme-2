"""TikTok ve Instagram paylaşım paketi (2 Aralık 2026).

Bir Shorts klasöründeki senaryo.json'dan (başlık, kanca, açıklama, sabit yorum) TikTok ve Instagram
açıklamalarını, etiketleri, kapak saniyesini ve paylaşım notlarını üretir; <klasör>/sosyal.txt'ye yazar.
Metin kuralları: .claude/skills/avlu-sosyal-paylasim/SKILL.md

Kullanım:  python3 sosyal_paket.py deneme-3d/z3-kene
"""
import json
import pathlib
import re
import sys

KOK = pathlib.Path(__file__).parent
TIKTOK_SABIT = ["#hayvanlar", "#bilgi", "#keşfet", "#fyp"]
IG_SABIT = ["#hayvanbilgisi", "#reels", "#keşfet"]
YASAK = re.compile(r"(\+?\d[\d\s()-]{8,}\d)|Bakanlığı|Zehir Danışma")


def etiketler(aciklama):
    """Açıklamanın sonundaki hashtag satırından konu etiketlerini alır (#shorts ve kanal etiketi hariç)."""
    bulunan = re.findall(r"#[\wçğıöşüÇĞİÖŞÜ]+", aciklama)
    return [e for e in bulunan if e.lower() not in ("#shorts", "#avludakikomşular")]


def paragraflar(aciklama):
    return [p.strip() for p in aciklama.split("\n\n") if p.strip()]


def kisa(metin, sinir):
    """Metni sınırı aşmayacak kadar TAM cümleyle kısaltır (cümle ortasında kesmez)."""
    out = ""
    for c in re.split(r"(?<=[.!?])\s+", metin):
        if len(out) + len(c) + 1 > sinir:
            break
        out = (out + " " + c).strip()
    return out


def uret(klasor):
    s = json.loads((klasor / "senaryo.json").read_text(encoding="utf-8"))
    baslik = re.sub(r"\s*#shorts\s*", "", s["baslik"]).strip()
    kanca = " ".join(s.get("kanca") or [])
    p = paragraflar(s.get("aciklama", ""))
    soru = p[0] if p else baslik
    govde = next((x for x in p[1:] if not x.startswith("#") and "Kaynak" not in x), "")
    guvenlik = next((x for x in p[1:] if any(k in x for k in ("hekim", "veteriner"))), "")
    paylas = next((x for x in p if "gönder" in x.lower()), "Bir arkadaşına gönder 🙏")
    yorum = (s.get("sabit_yorum") or "").split("?")[0] + "?" if s.get("sabit_yorum") else ""
    konu = etiketler(s.get("aciklama", ""))[:4]

    # güvenlik paragrafından tek kısa cümle (başvuru yönü) seç
    guv_cumle = ""
    for c in re.split(r"(?<=[.!])\s+", guvenlik):
        if "hekim" in c or "veteriner" in c:
            guv_cumle = c.strip()
            break

    tiktok = " ".join(x for x in [baslik, kisa(govde, 150), guv_cumle, paylas] if x)
    tiktok += "\n\n" + " ".join(dict.fromkeys(konu + TIKTOK_SABIT))

    ig = [baslik, "", kisa(govde, 320), ""]
    if guv_cumle:
        ig += [guv_cumle, ""]
    if yorum:
        ig += [yorum.strip() + " Yorumlara yaz 👇"]
    etiketle = re.sub(r"(?i)gönder.*$", "etiketle 👇", paylas) if "gönder" in paylas.lower() else "Arkadaşını etiketle 👇"
    if "arkadaşına" in etiketle.lower():
        etiketle = etiketle.replace("arkadaşına", "arkadaşını").replace("Arkadaşına", "Arkadaşını")
    ig += [etiketle, "", " ".join(dict.fromkeys(konu + IG_SABIT))]
    ig = "\n".join(ig)

    satirlar = [
        f"SOSYAL PAKET – {klasor.name}",
        "",
        "KAPAK: videonun ilk saniyesi (kapak yazısı: " + (kanca or "yok — kanca zorunlu!") + ")",
        "MÜZİK: şarkı ekleme; videonun kendi müziği ve olay sesleri var.",
        "SAAT: akşam 19.00–21.00 (aynı akşam ikinci Zack Shorts paylaşma).",
        "",
        "TIKTOK AÇIKLAMASI", tiktok, "",
        "INSTAGRAM AÇIKLAMASI", ig, "",
        "SORU (soru): " + soru,
    ]
    metin = "\n".join(satirlar) + "\n"
    if YASAK.search(tiktok + ig):
        raise SystemExit("HATA: açıklamada telefon numarası ya da yasak kurum adı var — elle düzelt.")
    (klasor / "sosyal.txt").write_text(metin, encoding="utf-8")
    return metin


if __name__ == "__main__":
    print(uret(KOK / sys.argv[1]))
