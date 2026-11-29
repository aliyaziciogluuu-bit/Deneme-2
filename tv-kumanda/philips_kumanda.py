#!/usr/bin/env python3
"""
Philips Android TV Kumandası
============================

Philips Android TV / Google TV'ler için telefondan kullanılan kumanda ve Ambilight paneli.

Çalıştırma (bilgisayarda veya Android telefonda Termux ile, TV ile AYNI Wi-Fi ağında):

    python3 philips_kumanda.py

Sonra telefonun tarayıcısında ekranda yazan adresi açın (ör. http://192.168.1.20:8000).
İlk açılışta TV'yi bulup eşleştirirsiniz; TV ekranında çıkan 4 haneli kodu girmeniz yeterli.

Yalnızca Python 3'ün kendi kütüphanelerini kullanır, ek kurulum gerekmez.
"""

import argparse
import base64
import colorsys
import copy
import datetime
import gzip
import hashlib
import hmac
import io
import ipaddress
import json
import math
import os
import random
import re
import shlex
import shutil
import socket
import ssl
import string
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

AYAR_DOSYASI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "philips_ayar.json")
KAYIT_DOSYASI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "philips_kayitlar.json")
TV_PORTU = 1926
ADB_PORTU = 5555
TERMUX = "com.termux" in os.environ.get("PREFIX", "")
BU_DOSYA = os.path.abspath(__file__)
GUNCELLEME_ADRESLERI = [
    "https://raw.githubusercontent.com/aliyaziciogluuu-bit/Deneme-2/ccr-b1258467-glc2dv/tv-kumanda/philips_kumanda.py",
    "https://raw.githubusercontent.com/aliyaziciogluuu-bit/Deneme-2/main/tv-kumanda/philips_kumanda.py",
]
API_SURUMU = 6

# Philips JointSpace eşleştirmesinde kullanılan, tüm istemcilerin paylaştığı herkese açık anahtar.
PAYLASILAN_ANAHTAR = base64.b64decode(
    "ZmVay1EQVFOaZhwQ4Kv81ypLAZNczV9sG4KkseXWn1NEk6cXmPKO/MCa9sryslvLCFMnNe4Z4CPXzToowvhHvA=="
)


class TvHatasi(Exception):
    """Kullanıcıya gösterilecek Türkçe hata mesajı."""


class AdbHatasi(TvHatasi):
    """ADB (yazı yazma / fare) hatası; `tur` panelde hangi kurulum adımının gösterileceğini belirler."""

    def __init__(self, tur, mesaj, ayrinti=""):
        super().__init__(mesaj)
        self.tur = tur  # "adb-yok", "adb-bozuk", "kapali", "izin", "hata"
        self.ayrinti = ayrinti  # ADB'nin kendi çıktısı (sorun gidermek için)


class BilinmeyenIslem(Exception):
    """Panelden bilinmeyen bir API yolu istendi."""


# --------------------------------------------------------------------------- TV istemcisi


class PhilipsTv:
    def __init__(self, adres, cihaz_kimligi=None, yetki_anahtari=None):
        self.ip, self.port = adres_ayir(adres)
        self.cihaz_kimligi = cihaz_kimligi
        self.yetki_anahtari = yetki_anahtari
        self._eslesme_zamani = None

    @property
    def taban(self):
        return f"https://{self.ip}:{self.port}/{API_SURUMU}/"

    def _acici(self):
        # TV kendi imzaladığı bir sertifika kullanır; yalnızca evdeki TV'ye bağlandığımız için
        # sertifika doğrulaması bu bağlantıda kapatılır.
        baglam = ssl.create_default_context()
        baglam.check_hostname = False
        baglam.verify_mode = ssl.CERT_NONE
        # Eski (2016-2019) Philips TV'ler, yeni OpenSSL sürümlerinin varsayılan olarak reddettiği
        # şifreleme ayarlarını kullanabilir; uyumluluk için gevşetilir.
        try:
            baglam.set_ciphers("DEFAULT:@SECLEVEL=0")
        except ssl.SSLError:
            pass
        try:
            baglam.minimum_version = ssl.TLSVersion.TLSv1
        except (ValueError, AttributeError):
            pass
        isleyiciler = [
            urllib.request.ProxyHandler({}),  # TV ev ağında; sistem proxy'sini atla
            urllib.request.HTTPSHandler(context=baglam),
        ]
        if self.cihaz_kimligi and self.yetki_anahtari:
            sifreler = urllib.request.HTTPPasswordMgrWithDefaultRealm()
            sifreler.add_password(None, f"https://{self.ip}:{self.port}/", self.cihaz_kimligi, self.yetki_anahtari)
            isleyiciler.append(urllib.request.HTTPDigestAuthHandler(sifreler))
        return urllib.request.build_opener(*isleyiciler)

    def istek(self, yol, veri=None, zaman_asimi=6):
        govde = json.dumps(veri).encode() if veri is not None else None
        istek = urllib.request.Request(
            self.taban + yol,
            data=govde,
            method="POST" if govde is not None else "GET",
            headers={"Content-Type": "application/json"},
        )
        try:
            with self._acici().open(istek, timeout=zaman_asimi) as yanit:
                icerik = yanit.read()
        except urllib.error.HTTPError as h:
            if h.code == 401:
                raise TvHatasi("TV bu kumandayı tanımıyor. Ayarlar'dan yeniden eşleştirin.") from h
            if h.code == 404:
                raise TvHatasi("Bu özellik TV'nizde desteklenmiyor.") from h
            raise TvHatasi(f"TV isteği reddetti (HTTP {h.code}).") from h
        except (urllib.error.URLError, socket.timeout, OSError) as h:
            raise TvHatasi(
                "TV'ye ulaşılamadı. TV açık mı ve aynı Wi-Fi ağında mı? "
                "(TV kapalıyken uzaktan açmak için: TV Ayarları > Kablosuz ve ağlar > "
                "'Wi-Fi ile aç (WoWLAN)' seçeneğini açın.)"
            ) from h
        if not icerik.strip():
            return {}
        try:
            return json.loads(icerik)
        except ValueError:
            return {}

    # ---- eşleştirme

    def _cihaz(self):
        return {
            "device_name": "telefon",
            "device_os": "Android",
            "app_name": "Philips Kumanda",
            "app_id": "app.id",
            "id": self.cihaz_kimligi,
            "type": "native",
        }

    def eslesme_baslat(self):
        self.cihaz_kimligi = "".join(random.choices(string.ascii_letters + string.digits, k=16))
        self.yetki_anahtari = None
        yanit = self.istek("pair/request", {"scope": ["read", "write", "control"], "device": self._cihaz()})
        if yanit.get("error_id") != "SUCCESS":
            raise TvHatasi(f"TV eşleşmeyi başlatmadı ({yanit.get('error_id', 'bilinmeyen yanıt')}).")
        self.yetki_anahtari = yanit["auth_key"]
        self._eslesme_zamani = yanit["timestamp"]

    def eslesme_bitir(self, pin):
        if self._eslesme_zamani is None:
            raise TvHatasi("Önce eşleştirmeyi başlatın.")
        pin = str(pin).strip()
        imza = hmac.new(
            PAYLASILAN_ANAHTAR, (str(self._eslesme_zamani) + pin).encode(), hashlib.sha1
        ).hexdigest()
        veri = {
            "auth": {
                "auth_AppId": "1",
                "pin": pin,
                "auth_timestamp": self._eslesme_zamani,
                "auth_signature": imza,
            },
            "device": self._cihaz(),
        }
        try:
            yanit = self.istek("pair/grant", veri)
        except TvHatasi as h:
            raise TvHatasi("Kod kabul edilmedi. Kodu kontrol edip tekrar deneyin. " + str(h)) from h
        if yanit.get("error_id", "SUCCESS") != "SUCCESS":
            raise TvHatasi(f"Kod kabul edilmedi ({yanit['error_id']}).")
        self._eslesme_zamani = None

    # ---- komutlar

    def tus(self, tus_adi):
        self.istek("input/key", {"key": tus_adi})

    def ses_oku(self):
        return self.istek("audio/volume")

    def ses_ayarla(self, seviye=None, sessiz=None):
        simdiki = self.ses_oku()
        if seviye is not None:
            enaz, encok = simdiki.get("min", 0), simdiki.get("max", 60)
            simdiki["current"] = max(enaz, min(encok, int(seviye)))
        if sessiz is not None:
            simdiki["muted"] = bool(sessiz)
        self.istek("audio/volume", {"muted": simdiki.get("muted", False), "current": simdiki.get("current", 0)})
        return simdiki

    def guc_durumu(self):
        return self.istek("powerstate").get("powerstate", "Bilinmiyor")

    def guc(self, durum):
        try:
            self.istek("powerstate", {"powerstate": durum})
        except TvHatasi:
            if durum == "Standby":
                self.tus("Standby")
            else:
                raise

    def ambilight_ac_kapat(self, acik):
        try:
            self.istek("ambilight/power", {"power": "On" if acik else "Off"})
        except TvHatasi:
            if acik:
                self.ambilight_stil("FOLLOW_VIDEO", "STANDARD")
            else:
                self.istek("ambilight/currentconfiguration", {"styleName": "OFF", "isExpert": False})

    def ambilight_stil(self, stil, ayar):
        self.istek("ambilight/mode", {"current": "internal"})
        self.istek(
            "ambilight/currentconfiguration",
            {"styleName": stil, "isExpert": False, "menuSetting": ayar},
        )

    def ambilight_renk(self, r, g, b):
        try:
            self.istek("ambilight/power", {"power": "On"})
        except TvHatasi:
            pass
        self.istek("ambilight/mode", {"current": "manual"})
        self.istek("ambilight/cached", {"r": int(r), "g": int(g), "b": int(b)})

    def uygulamalar(self):
        liste = self.istek("applications", zaman_asimi=10).get("applications", [])
        sonuc = []
        for uygulama in liste:
            if uygulama.get("label") and uygulama.get("intent"):
                sonuc.append({"ad": uygulama["label"], "intent": uygulama["intent"]})
        sonuc.sort(key=lambda u: u["ad"].casefold())
        return sonuc

    def uygulama_ac(self, intent):
        self.istek("activities/launch", {"intent": intent})

    def kanallar(self):
        db = self.istek("channeldb/tv", zaman_asimi=10)
        sonuc, gorulen = [], set()
        for liste in db.get("channelLists") or []:
            liste_kimligi = liste.get("id")
            if not liste_kimligi:
                continue
            try:
                veri = self.istek(f"channeldb/tv/channelLists/{liste_kimligi}", zaman_asimi=20)
            except TvHatasi:
                continue
            surum = veri.get("version", liste.get("version", 1))
            for k in veri.get("Channel") or []:
                ccid = k.get("ccid")
                if ccid is None or str(ccid) in gorulen:
                    continue
                gorulen.add(str(ccid))
                no = str(k.get("preset", ""))
                sonuc.append({
                    "ccid": ccid,
                    "no": no,
                    "ad": (k.get("name") or "").strip() or f"Kanal {no}",
                    "liste": {"id": liste_kimligi, "version": surum},
                })
        sonuc.sort(key=lambda k: (0, int(k["no"]), "") if k["no"].isdigit() else (1, 0, k["ad"].casefold()))
        return sonuc

    def kanal_ac(self, kanal):
        try:
            self.istek("activities/tv", {
                "channel": {"ccid": kanal["ccid"], "preset": kanal.get("no", ""), "name": kanal.get("ad", "")},
                "channelList": kanal.get("liste") or {"id": "allter", "version": 1},
            })
            return
        except TvHatasi:
            no = str(kanal.get("no", ""))
            if not no.isdigit():
                raise
        # Yedek yol: TV yayınına geçip kanal numarasını tuşla
        self.tus("WatchTV")
        time.sleep(1.0)
        for rakam in no:
            self.tus("Digit" + rakam)
            time.sleep(0.25)
        self.tus("Confirm")


def adres_ayir(adres):
    adres = str(adres).strip()
    if adres.count(":") == 1:
        ip, port = adres.split(":")
        return ip.strip(), int(port)
    return adres, TV_PORTU


# --------------------------------------------------------------------------- ağ taraması


def yerel_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))  # paket gönderilmez, sadece çıkış arayüzü seçilir
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


def tv_ara():
    ip = yerel_ip()
    ag = ipaddress.ip_network(f"{ip}/24", strict=False)

    def dene(aday):
        aday = str(aday)
        try:
            with socket.create_connection((aday, TV_PORTU), timeout=0.6):
                pass
        except OSError:
            return None
        ad = "Philips TV"
        try:
            bilgi = PhilipsTv(aday).istek("system", zaman_asimi=3)
            ad = bilgi.get("name") or ad
        except TvHatasi:
            pass
        return {"ip": aday, "ad": ad}

    with ThreadPoolExecutor(max_workers=64) as havuz:
        bulunanlar = [b for b in havuz.map(dene, ag.hosts()) if b]
    return bulunanlar


# --------------------------------------------------------------------------- uygulama durumu


class Durum:
    def __init__(self):
        self.kilit = threading.Lock()
        self.tv = None
        self.ad = ""
        self.eslesmis = False
        self.uyku_bitis = None
        self.uyku_zamanlayici = None
        self.uygulama_onbellek = []
        self.kanal_onbellek = []
        self.mac_listesi = []  # TV'nin ağ kartları; uyandırma (Wake-on-LAN) sinyali için
        self.mac_denendi = 0
        self.iptv_onbellek = {}  # liste adresi → (zaman, kanallar, listedeki yayın akışı adresleri)
        self.epg_onbellek = {}  # yayın akışı adresi → (zaman, (programlar, adlar) ya da None, hata)
        self.epg_kilit = threading.Lock()
        self.bekleyen = None  # eşleştirmesi süren (tv, ad)
        self.yukle()

    def yukle(self):
        try:
            with open(AYAR_DOSYASI, encoding="utf-8") as f:
                ayar = json.load(f)
            self.tv = PhilipsTv(ayar["adres"], ayar["cihaz_kimligi"], ayar["yetki_anahtari"])
            self.ad = ayar.get("ad", "Philips TV")
            self.mac_listesi = [m for m in ayar.get("mac", []) if MAC_DESENI.match(str(m))]
            self.eslesmis = True
        except (OSError, ValueError, KeyError):
            pass

    def kaydet(self):
        ayar = {
            "adres": f"{self.tv.ip}:{self.tv.port}",
            "ad": self.ad,
            "cihaz_kimligi": self.tv.cihaz_kimligi,
            "yetki_anahtari": self.tv.yetki_anahtari,
            "mac": self.mac_listesi,
        }
        with open(AYAR_DOSYASI, "w", encoding="utf-8") as f:
            json.dump(ayar, f, ensure_ascii=False, indent=2)

    def sifirla(self):
        self.uyku_iptal()
        EFEKT.durdur()
        self.tv, self.ad, self.eslesmis, self.uygulama_onbellek = None, "", False, []
        self.kanal_onbellek, self.mac_listesi = [], []
        try:
            os.remove(AYAR_DOSYASI)
        except OSError:
            pass

    def eslesmis_tv(self):
        if not self.eslesmis or self.tv is None:
            raise TvHatasi("Önce TV'yi eşleştirin.")
        return self.tv

    # ---- uyku zamanlayıcısı

    def uyku_kur(self, dakika):
        self._uyku_durdur()
        if dakika > 0:
            self.uyku_bitis = time.time() + dakika * 60
            self.uyku_zamanlayici = threading.Timer(dakika * 60, self._uyku_vakti)
            self.uyku_zamanlayici.daemon = True
            self.uyku_zamanlayici.start()
        uyaniklik_guncelle()

    def uyku_iptal(self):
        self._uyku_durdur()
        uyaniklik_guncelle()

    def _uyku_durdur(self):
        if self.uyku_zamanlayici:
            self.uyku_zamanlayici.cancel()
        self.uyku_zamanlayici, self.uyku_bitis = None, None

    def _uyku_vakti(self):
        self.uyku_zamanlayici, self.uyku_bitis = None, None
        uyaniklik_guncelle()
        tv = self.tv
        if not tv:
            return
        EFEKT.durdur()
        try:
            if tv.guc_durumu() == "On":
                try:
                    tv.ambilight_ac_kapat(False)
                except TvHatasi:
                    pass
                tv.guc("Standby")
        except TvHatasi as h:
            print("Uyku zamanlayıcısı TV'yi kapatamadı:", h)

    def uyku_kalan(self):
        if self.uyku_bitis is None:
            return None
        return max(0, int(self.uyku_bitis - time.time()))

    # ---- adla / kimlikle bulma

    def uygulama_bul(self, tv, ad):
        for yenile in (False, True):
            if yenile or not self.uygulama_onbellek:
                self.uygulama_onbellek = tv.uygulamalar()
            for u in self.uygulama_onbellek:
                if u["ad"].casefold() == str(ad).casefold():
                    return u
        raise TvHatasi(f"'{ad}' uygulaması TV'de bulunamadı.")

    def kanal_bul(self, tv, ccid):
        for yenile in (False, True):
            if yenile or not self.kanal_onbellek:
                try:
                    self.kanal_onbellek = tv.kanallar()
                except TvHatasi:
                    return None
            for k in self.kanal_onbellek:
                if str(k["ccid"]) == str(ccid):
                    return k
        return None


# --------------------------------------------------------------------------- Ambilight efektleri
# Her efekt (geçen süre, seçili renk, efektin kendi durumu) alır; (r, g, b) ve bir sonraki
# kareye kadar beklenecek süreyi döndürür. Kareler TV'ye "manual" Ambilight rengi olarak gönderilir.


def _efekt_gokkusagi(t, renk, durum):
    r, g, b = colorsys.hsv_to_rgb((t / 20) % 1, 1, 1)
    return (r * 255, g * 255, b * 255), 0.3


def _efekt_mum(t, renk, durum):
    durum["p"] = durum.get("p", 0.8) * 0.5 + random.uniform(0.45, 1.0) * 0.5
    p = durum["p"]
    return (255 * p, 105 * p, 15 * p), 0.15


def _efekt_gunbatimi(t, renk, durum):
    duraklar = [(255, 90, 0), (255, 40, 70), (150, 0, 130), (60, 0, 160), (255, 40, 70), (255, 90, 0)]
    konum = (t / 60) % 1 * (len(duraklar) - 1)
    i = int(konum)
    f = konum - i
    a, b = duraklar[i], duraklar[i + 1]
    return tuple(a[k] + (b[k] - a[k]) * f for k in range(3)), 0.5


def _efekt_nefes(t, renk, durum):
    p = 0.08 + 0.92 * (0.5 - 0.5 * math.cos(2 * math.pi * t / 6))
    return tuple(c * p for c in (renk or (0, 90, 255))), 0.2


def _efekt_disko(t, renk, durum):
    r, g, b = colorsys.hsv_to_rgb(random.random(), 1, 1)
    return (r * 255, g * 255, b * 255), 0.5


def _efekt_polis(t, renk, durum):
    return ((255, 0, 0) if int(t / 0.4) % 2 == 0 else (0, 0, 255)), 0.4


EFEKTLER = {
    "gokkusagi": _efekt_gokkusagi,
    "mum": _efekt_mum,
    "gunbatimi": _efekt_gunbatimi,
    "nefes": _efekt_nefes,
    "disko": _efekt_disko,
    "polis": _efekt_polis,
}


class EfektMotoru:
    def __init__(self):
        self._kilit = threading.Lock()
        self._dur = None
        self._is = None
        self.ad = None

    @staticmethod
    def _kare(fonk, t, renk, parlaklik, durum):
        rgb, aralik = fonk(t, renk, durum)
        return [max(0, min(255, round(c * parlaklik))) for c in rgb], aralik

    def baslat(self, tv, ad, renk=None, parlaklik=1.0):
        fonk = EFEKTLER[ad]
        self.durdur()
        durum = {}
        rgb, aralik = self._kare(fonk, 0, renk, parlaklik, durum)
        tv.ambilight_renk(*rgb)  # TV'ye ulaşılamıyorsa hata hemen kullanıcıya döner
        dur = threading.Event()
        is_ = threading.Thread(
            target=self._dongu, args=(tv, fonk, renk, parlaklik, durum, aralik, dur), daemon=True
        )
        with self._kilit:
            self._dur, self._is, self.ad = dur, is_, ad
        is_.start()
        uyaniklik_guncelle()

    def _dongu(self, tv, fonk, renk, parlaklik, durum, aralik, dur):
        t0 = time.time()
        hata = 0
        while not dur.wait(aralik):
            rgb, aralik = self._kare(fonk, time.time() - t0, renk, parlaklik, durum)
            try:
                tv.istek("ambilight/cached", {"r": rgb[0], "g": rgb[1], "b": rgb[2]}, zaman_asimi=4)
                hata = 0
            except TvHatasi:
                hata += 1
                if hata >= 5:  # TV kapandı ya da ağdan çıktı
                    break
        with self._kilit:
            if self._dur is dur:
                self._dur, self._is, self.ad = None, None, None
        uyaniklik_guncelle()

    def durdur(self):
        with self._kilit:
            dur, is_ = self._dur, self._is
            self._dur, self._is, self.ad = None, None, None
        if dur:
            dur.set()
        if is_ and is_ is not threading.current_thread():
            is_.join(timeout=5)  # son kare, sonraki komutun üstüne yazmasın
        if dur:
            uyaniklik_guncelle()


class UyanikKilit:
    """Termux'ta telefonu yalnızca uyku zamanlayıcısı ya da efekt çalışırken uyanık tutar (pil dostu)."""

    def __init__(self):
        self._kilit = threading.Lock()
        self.aktif = False

    def ayarla(self, gerekli):
        if not TERMUX:
            return
        with self._kilit:
            if gerekli == self.aktif:
                return
            komut = "termux-wake-lock" if gerekli else "termux-wake-unlock"
            if shutil.which(komut):
                try:
                    subprocess.run([komut], check=False, timeout=10)
                except (OSError, subprocess.TimeoutExpired):
                    return
            self.aktif = gerekli


UYANIK = UyanikKilit()


def uyaniklik_guncelle():
    UYANIK.ayarla(DURUM.uyku_bitis is not None or EFEKT.ad is not None)


# --------------------------------------------------------------------------- ADB: yazı yazma ve fare

_TR_SADE = str.maketrans("çÇğĞıİöÖşŞüÜ", "cCgGiIoOsSuU")


def turkce_sadelestir(metin):
    """Android'in `input text` komutu yalnızca ASCII yazabilir: ş→s, ğ→g, ı→i…"""
    metin = unicodedata.normalize("NFKD", str(metin).translate(_TR_SADE)).encode("ascii", "ignore").decode()
    return "".join(c for c in metin if 32 <= ord(c) < 127)


class Adb:
    def __init__(self):
        self._kilit = threading.Lock()

    def _calistir(self, *args, zaman_asimi=10, ikili=False):
        adb = shutil.which("adb")
        if not adb:
            raise AdbHatasi("adb-yok", "ADB kurulu değil. Termux'ta bir kez şunu çalıştırın: pkg install android-tools")
        try:
            r = subprocess.run([adb, *args], capture_output=True, timeout=zaman_asimi)
            hata_metni = r.stderr.decode("utf-8", "replace")
            if "CANNOT LINK EXECUTABLE" in hata_metni or "cannot locate symbol" in hata_metni:
                # Termux'ta android-tools, güncellenmemiş eski kütüphanelerle kurulmuş
                raise AdbHatasi("adb-bozuk", "Telefondaki ADB aracı çalışmıyor; Termux paketlerinin güncellenmesi gerekiyor.",
                                re.sub(r"\s+", " ", hata_metni).strip()[:160])
        except OSError as h:
            raise AdbHatasi("adb-bozuk", "Telefondaki ADB aracı çalıştırılamadı.", str(h)[:160])
        except subprocess.TimeoutExpired:
            raise AdbHatasi("kapali", "TV, ADB bağlantısına yanıt vermedi.", "zaman aşımı: " + " ".join(args)[:80])
        if ikili:
            return r.stdout, r.returncode
        return (r.stdout + r.stderr).decode("utf-8", "replace").strip(), r.returncode

    def hazirla(self, ip):
        hedef = f"{ip}:{ADB_PORTU}"
        with self._kilit:
            cikti, _ = self._calistir("-s", hedef, "get-state", zaman_asimi=6)
            if cikti.strip() == "device":
                return hedef
            baglan, _ = self._calistir("connect", hedef, zaman_asimi=12)
            cikti, _ = self._calistir("-s", hedef, "get-state", zaman_asimi=6)
            if cikti.strip() == "device":
                return hedef
            metin = f"{baglan} {cikti}".lower()
            if "unauthorized" in metin or "authenticat" in metin:
                raise AdbHatasi(
                    "izin",
                    "TV ekranındaki 'USB hata ayıklamaya izin verilsin mi?' penceresinde "
                    "'Her zaman izin ver'i işaretleyip Tamam'a basın, sonra tekrar deneyin.",
                )
            ham = re.sub(r"\s+", " ", baglan).strip()[:160]
            if "refused" in ham.lower():
                neden = "TV bağlantıyı reddetti: ağ üzerinden ADB kapalı."
            elif any(x in ham.lower() for x in ("timed out", "no route", "unreachable", "zaman")):
                neden = "TV yanıt vermedi: TV açık ve aynı ağda mı?"
            else:
                neden = "TV'ye ADB ile bağlanılamadı."
            raise AdbHatasi("kapali", neden + " TV'de 'USB hata ayıklama' açık mı?", f"{hedef} → {ham or 'yanıt yok'}")

    def kabuk(self, ip, komut, zaman_asimi=15):
        hedef = self.hazirla(ip)
        cikti, kod = self._calistir("-s", hedef, "shell", komut, zaman_asimi=zaman_asimi)
        if kod != 0:
            raise AdbHatasi("hata", "TV komutu çalıştırmadı. " + cikti[:200])
        return cikti

    def ekran(self, ip):
        hedef = self.hazirla(ip)
        veri, kod = self._calistir("-s", hedef, "exec-out", "screencap", "-p", zaman_asimi=20, ikili=True)
        if kod != 0 or not veri.startswith(b"\x89PNG"):
            raise AdbHatasi("hata", "TV'nin ekran görüntüsü alınamadı.")
        return veri


ADB = Adb()


# --------------------------------------------------------------------------- IPTV

IPTV_VARSAYILAN = [
    {"ad": "Türkiye – ücretsiz kanallar (iptv-org)", "url": "https://iptv-org.github.io/iptv/countries/tr.m3u"},
    {"ad": "Türkçe yayınlar – tüm ülkeler (iptv-org)", "url": "https://iptv-org.github.io/iptv/languages/tur.m3u"},
]
YAYIN_DESENI = re.compile(r"^(https?|rtmp|rtsp)://\S+$", re.I)
VLC_PAKETI = "org.videolan.vlc"
# İsteğe bağlı kilit: kullanıcı PIN belirlerse, grubu ya da adı bunlara uyan kanallar PIN girilmeden gösterilmez
YETISKIN_DESENI = re.compile(r"(?<![\w])(xxx|adults?|yeti[sş]kin|18\+|erotik|erotic|porn\w*|nsfw)(?![\w])", re.I)


def yetiskin_mi(kanal):
    return bool(YETISKIN_DESENI.search(f"{kanal.get('grup', '')} {kanal.get('ad', '')}"))


def pin_ozeti(pin):
    return hashlib.sha256(("tv-kumandasi:" + str(pin)).encode()).hexdigest()


def pin_dogru(k, pin):
    return bool(k.yetiskin_pin) and hmac.compare_digest(k.yetiskin_pin, pin_ozeti(pin or ""))


def m3u_indir(url):
    if not re.match(r"^https?://\S+$", url or ""):
        raise TvHatasi("Liste adresi http:// ya da https:// ile başlamalı.")
    istek = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Linux; Android 9) TVKumandasi/1.0"})
    try:
        with urllib.request.urlopen(istek, timeout=25) as yanit:
            veri = yanit.read(30_000_001)
    except (urllib.error.URLError, socket.timeout, OSError, ValueError) as h:
        raise TvHatasi("Liste indirilemedi. Telefonun internet bağlantısını ve liste adresini kontrol edin.") from h
    if len(veri) > 30_000_000:
        raise TvHatasi("Liste çok büyük (30 MB üstü).")
    return veri.decode("utf-8", "replace")


def m3u_ayristir(metin):
    """M3U/M3U8 çalma listesini [{ad, grup, logo, url}] listesine çevirir."""
    kanallar, bilgi = [], None
    for satir in metin.splitlines():
        satir = satir.strip().lstrip("\ufeff")
        if not satir:
            continue
        if satir.upper().startswith("#EXTINF"):
            ozellik = dict(re.findall(r'([\w-]+)="([^"]*)"', satir))
            yalin = re.sub(r'([\w-]+)="[^"]*"', "", satir)  # tırnak içindeki virgüller adı bölmesin
            ad = yalin.split(",", 1)[1].strip() if "," in yalin else ""
            bilgi = {
                "kimlik": ozellik.get("tvg-id", "")[:80],
                "ad": (ad or ozellik.get("tvg-name") or "Adsız kanal")[:80],
                "grup": (ozellik.get("group-title") or "").split(";")[0].strip()[:40],
                "logo": ozellik.get("tvg-logo", "") if ozellik.get("tvg-logo", "").startswith("http") else "",
            }
        elif satir.upper().startswith("#EXTGRP:") and bilgi is not None:
            bilgi["grup"] = bilgi["grup"] or satir[8:].strip()[:40]
        elif satir.startswith("#"):
            continue
        elif bilgi is not None:
            if YAYIN_DESENI.match(satir) and len(satir) <= 3000:
                bilgi["url"] = satir
                bilgi["yetiskin"] = yetiskin_mi(bilgi)
                kanallar.append(bilgi)
            bilgi = None
    return kanallar


def m3u_epg_adresleri(metin):
    """#EXTM3U satırındaki x-tvg-url / url-tvg yayın akışı adresleri."""
    for satir in metin.splitlines()[:5]:
        satir = satir.strip().lstrip("\ufeff")
        if satir.upper().startswith("#EXTM3U"):
            adresler = []
            for _, deger in re.findall(r'(x-tvg-url|url-tvg)="([^"]*)"', satir, re.I):
                adresler += [a.strip() for a in deger.split(",") if re.match(r"^https?://\S+$", a.strip())]
            return adresler
    return []


def iptv_kanallari(d, url, yenile=False):
    zaman, kanallar, _ = d.iptv_onbellek.get(url, (0, None, []))
    if yenile or kanallar is None or time.time() - zaman > 3600:
        metin = m3u_indir(url)
        kanallar = m3u_ayristir(metin)
        d.iptv_onbellek[url] = (time.time(), kanallar, m3u_epg_adresleri(metin))
    return kanallar


# --------------------------------------------------------------------------- IPTV yayın akışı (XMLTV)

# Liste için ne kullanıcı adresi ne listenin kendi adresi varsa denenecek ücretsiz Türkiye yayın akışı
VARSAYILAN_EPG = ["https://epgshare01.online/epgshare01/epg_ripper_TR1.xml.gz"]


def ad_anahtari(ad):
    """'TRT 1 HD (1080p) [Not 24/7]' ve 'TRT 1' aynı anahtara düşsün."""
    ad = str(ad).translate(_TR_SADE).lower()
    ad = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", ad)
    ad = re.sub(r"\b(hd|fhd|uhd|sd|4k|hevc|tv|televizyon|canli|live)\b", " ", ad)
    return re.sub(r"[^a-z0-9]", "", ad)


def kimlik_anahtari(kimlik):
    return str(kimlik).split("@")[0].strip().lower()


def _xmltv_zaman(deger):
    deger = (deger or "").strip()
    for bicim in ("%Y%m%d%H%M%S %z", "%Y%m%d%H%M%S"):
        try:
            z = datetime.datetime.strptime(deger[:20] if " " in deger else deger[:14], bicim)
            return z.timestamp()  # saat dilimi yoksa telefonun yerel saati kabul edilir
        except ValueError:
            continue
    return None


def xmltv_indir_ayristir(url):
    """XMLTV (düz ya da .gz) indirir; {kanal kimliği: [(baş, bitiş, başlık)]} ve {ad anahtarı: kimlik} döndürür.
    Bellekte yalnızca şu andan önceki 3 saat ile sonraki 30 saat tutulur."""
    istek = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Linux; Android 9) TVKumandasi/1.0"})
    try:
        yanit = urllib.request.urlopen(istek, timeout=40)
    except (urllib.error.URLError, socket.timeout, OSError, ValueError) as h:
        raise TvHatasi("Yayın akışı indirilemedi.") from h
    simdi = time.time()
    alt, ust = simdi - 3 * 3600, simdi + 30 * 3600
    programlar, adlar = {}, {}
    with yanit:
        ilk = yanit.read(2)
        kaynak = io.BufferedReader(_BasaEkle(ilk, yanit))
        akis = gzip.GzipFile(fileobj=kaynak) if ilk == b"\x1f\x8b" else kaynak
        try:
            for _, e in ET.iterparse(akis, events=("end",)):
                if e.tag == "channel":
                    kimlik = kimlik_anahtari(e.get("id", ""))
                    for ad in e.findall("display-name"):
                        if ad.text and kimlik:
                            adlar.setdefault(ad_anahtari(ad.text), kimlik)
                    e.clear()
                elif e.tag == "programme":
                    bas, bit = _xmltv_zaman(e.get("start")), _xmltv_zaman(e.get("stop"))
                    if bas and bit and bit > alt and bas < ust:
                        baslik = (e.findtext("title") or "").strip()[:100]
                        programlar.setdefault(kimlik_anahtari(e.get("channel", "")), []).append((bas, bit, baslik))
                    e.clear()
        except (ET.ParseError, OSError, EOFError) as h:
            if not programlar:
                raise TvHatasi("Yayın akışı dosyası okunamadı.") from h
    for liste in programlar.values():
        liste.sort()
    return programlar, adlar


class _BasaEkle(io.RawIOBase):
    """Biçimi anlamak için okunan ilk baytları akışın başına geri koyar."""

    def __init__(self, bas, akis):
        self._bas, self._akis = bas, akis

    def readable(self):
        return True

    def readinto(self, tampon):
        if self._bas:
            n = min(len(tampon), len(self._bas))
            tampon[:n], self._bas = self._bas[:n], self._bas[n:]
            return n
        veri = self._akis.read(len(tampon))
        tampon[:len(veri)] = veri
        return len(veri)


def epg_getir(d, url):
    """Önbellekli: başarılı akış 6 saat, başarısız deneme 30 dakika saklanır."""
    zaman, sonuc, hata = d.epg_onbellek.get(url, (0, None, None))
    sure = 6 * 3600 if sonuc else 1800
    if time.time() - zaman > sure:
        try:
            sonuc, hata = xmltv_indir_ayristir(url), None
        except TvHatasi as h:
            sonuc, hata = None, str(h)
        d.epg_onbellek[url] = (time.time(), sonuc, hata)
    return sonuc


def iptv_akis(d, liste, kanallar):
    """Listedeki her kanal için şu an ve sonraki programlar: {yayın adresi: [{baslik, bas, bit}, ...]}."""
    adaylar = ([liste["epg"]] if liste.get("epg") else []) + d.iptv_onbellek.get(liste["url"], (0, None, []))[2]
    adaylar += [a for a in VARSAYILAN_EPG if a not in adaylar]
    simdi = time.time()
    for adres in adaylar:
        with d.epg_kilit:
            epg = epg_getir(d, adres)
        if not epg:
            continue
        programlar, adlar = epg
        akis = {}
        for k in kanallar:
            kimlik = kimlik_anahtari(k.get("kimlik", ""))
            liste_p = programlar.get(kimlik) or programlar.get(adlar.get(ad_anahtari(k["ad"]), ""))
            if liste_p:
                gelecek = [{"baslik": b, "bas": int(s), "bit": int(e)} for s, e, b in liste_p if e > simdi][:8]
                if gelecek:
                    akis[k["url"]] = gelecek
        if akis:
            return {"akis": akis, "kaynak": adres}
    return {"akis": {}, "kaynak": None}


def son_izlenene_ekle(k, kanal):
    try:
        kanal = iptv_kanal_dogrula(kanal)
    except TvHatasi:
        return
    with k.kilit:
        k.iptv_son = ([kanal] + [x for x in k.iptv_son if x["url"] != kanal["url"]])[:10]
        k.kaydet()


def iptv_oynat(tv, url):
    if not YAYIN_DESENI.match(str(url)) or len(url) > 3000:
        raise TvHatasi("Geçersiz yayın adresi.")
    vlc = VLC_PAKETI in ADB.kabuk(tv.ip, "pm list packages " + VLC_PAKETI)
    komut = "am start -a android.intent.action.VIEW -t " + shlex.quote("video/*") + " -d " + shlex.quote(url)
    if vlc:
        komut += " -p " + VLC_PAKETI
    cikti = ADB.kabuk(tv.ip, komut)
    if "Error" in cikti or "Exception" in cikti:
        if vlc:
            raise TvHatasi("VLC bu yayını açamadı.")
        raise TvHatasi("TV'de bu yayını oynatacak bir uygulama yok. Play Store'dan ücretsiz VLC'yi kurun.")
    return "VLC" if vlc else "TV'nin oynatıcısı"


def iptv_liste_dogrula(liste):
    if not isinstance(liste, dict):
        raise ValueError("liste")
    ad, url = str(liste.get("ad") or "").strip()[:40], str(liste.get("url") or "").strip()
    if not re.match(r"^https?://\S+$", url) or len(url) > 2000:
        raise TvHatasi("Liste adresi http:// ya da https:// ile başlayan bir M3U bağlantısı olmalı.")
    sonuc = {"ad": ad or "Listem", "url": url}
    epg = str(liste.get("epg") or "").strip()
    if epg:
        if not re.match(r"^https?://\S+$", epg) or len(epg) > 2000:
            raise TvHatasi("Yayın akışı adresi http:// ya da https:// ile başlamalı (XMLTV, .xml ya da .xml.gz).")
        sonuc["epg"] = epg
    return sonuc


def iptv_kanal_dogrula(k):
    if not isinstance(k, dict) or not YAYIN_DESENI.match(str(k.get("url", ""))) or len(k["url"]) > 3000:
        raise TvHatasi("Geçersiz kanal.")
    logo = str(k.get("logo") or "")
    sonuc = {"ad": str(k.get("ad") or "Kanal")[:80], "url": k["url"], "grup": str(k.get("grup") or "")[:40],
             "logo": logo if logo.startswith("http") and len(logo) < 1000 else ""}
    sonuc["yetiskin"] = yetiskin_mi(sonuc)
    return sonuc


def link_duzenle(url):
    url = str(url).strip()
    if not url:
        raise TvHatasi("Bir bağlantı yapıştırın.")
    eslesme = re.search(r"https?://\S+", url)  # paylaşılan metnin içindeki bağlantıyı bul
    if eslesme:
        url = eslesme.group(0)
    elif not re.match(r"^[\w.-]+\.[a-z]{2,}(/\S*)?$", url, re.I):
        raise TvHatasi("Bu bir web bağlantısına benzemiyor.")
    else:
        url = "https://" + url
    if len(url) > 2000:
        raise TvHatasi("Bağlantı çok uzun.")
    # YouTube: kısa (youtu.be) ve Shorts bağlantılarını TV uygulamasının açtığı biçime çevir
    yt = re.match(r"^https?://(?:www\.|m\.)?(?:youtu\.be/|youtube\.com/(?:shorts/|live/|embed/))([\w-]{6,})", url)
    if yt:
        url = "https://www.youtube.com/watch?v=" + yt.group(1)
    return url


PAKET_DESENI = re.compile(r"^[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z0-9_]+)+$")
KORUMALI_ONEKLER = (
    "com.android.", "org.droidtv.", "com.tpvision.", "com.philips.", "com.google.android.gms",
    "com.google.android.gsf", "com.google.android.tv", "com.google.android.leanbacklauncher",
    "com.google.android.apps.tv.launcherx", "com.google.android.katniss", "com.google.android.backdrop",
    "com.google.android.webview", "com.google.android.packageinstaller", "com.google.android.permissioncontroller",
)


def korumali_mi(paket):
    return paket == "android" or paket.startswith(KORUMALI_ONEKLER)


def bakim_durumu(tv):
    cikti = ADB.kabuk(tv.ip, "df -k /data; echo ===; cat /proc/meminfo; echo ===; cat /proc/uptime")
    parcalar = cikti.split("===")
    sonuc = {"depolama": {"toplam": 0, "bos": 0}, "bellek": {"toplam": 0, "bos": 0}, "acik_kalma": 0}
    try:
        alanlar = parcalar[0].strip().splitlines()[-1].split()
        sonuc["depolama"] = {"toplam": int(alanlar[1]) * 1024, "bos": int(alanlar[3]) * 1024}
    except (IndexError, ValueError):
        pass
    bellek = dict(re.findall(r"^(\w+):\s+(\d+)", parcalar[1] if len(parcalar) > 1 else "", re.M))
    if "MemTotal" in bellek:
        sonuc["bellek"] = {
            "toplam": int(bellek["MemTotal"]) * 1024,
            "bos": int(bellek.get("MemAvailable", bellek.get("MemFree", 0))) * 1024,
        }
    try:
        sonuc["acik_kalma"] = int(float(parcalar[2].split()[0]))
    except (IndexError, ValueError):
        pass
    return sonuc


def _uygulama_boyutlari(tv):
    """`dumpsys diskstats` çıktısından paket → bayt (uygulama + veri + önbellek)."""
    try:
        cikti = ADB.kabuk(tv.ip, "dumpsys diskstats", zaman_asimi=30)
    except AdbHatasi:
        return {}

    def liste(baslik):
        m = re.search(rf"^{baslik}: (\[.*\])\s*$", cikti, re.M)
        try:
            return json.loads(m.group(1)) if m else []
        except ValueError:
            return []

    paketler = liste("Package Names")
    boyutlar = {}
    for baslik in ("App Sizes", "App Data Sizes", "Cache Sizes"):
        for paket, boyut in zip(paketler, liste(baslik)):
            boyutlar[paket] = boyutlar.get(paket, 0) + int(boyut or 0)
    return boyutlar


def bakim_uygulamalari(d, tv):
    if not d.uygulama_onbellek:
        d.uygulama_onbellek = tv.uygulamalar()
    boyutlar = _uygulama_boyutlari(tv)
    gorulen, sonuc = set(), []
    for u in d.uygulama_onbellek:
        paket = ((u.get("intent") or {}).get("component") or {}).get("packageName", "")
        if not PAKET_DESENI.match(paket or "") or paket in gorulen:
            continue
        gorulen.add(paket)
        sonuc.append({"paket": paket, "ad": u["ad"], "boyut": boyutlar.get(paket), "korumali": korumali_mi(paket)})
    sonuc.sort(key=lambda x: -(x["boyut"] or 0))
    return sonuc


def bakim_listesi(d, k, tv):
    kapali = devre_disi_uygulamalar(k, tv)
    kapali_paketler = {u["paket"] for u in kapali}
    return {"uygulamalar": [u for u in bakim_uygulamalari(d, tv) if u["paket"] not in kapali_paketler],
            "devre_disi": kapali}


def devre_disi_uygulamalar(k, tv):
    try:
        cikti = ADB.kabuk(tv.ip, "pm list packages -d")
    except AdbHatasi:
        return []
    paketler = [satir[len("package:"):].strip() for satir in cikti.splitlines() if satir.startswith("package:")]
    # Yalnızca bu panelden kapatılanları göster (sistemin kendi kapalı tuttuklarını değil)
    return [{"paket": p, "ad": k.devre_disi[p]} for p in paketler if p in k.devre_disi]


EFEKT = EfektMotoru()


# --------------------------------------------------------------------------- kayıtlar (renkler, sahneler, favori kanallar)

VARSAYILAN_SAHNELER = [
    {"ad": "Film gecesi", "simge": "🎬",
     "ambilight": {"islem": "renk", "r": 255, "g": 140, "b": 40, "parlaklik": 40},
     "ses": None, "ac": {"tur": "uygulama", "ad": "Netflix"}, "uyku": None},
    {"ad": "Maç", "simge": "⚽",
     "ambilight": {"islem": "stil", "stil": "FOLLOW_VIDEO", "ayar": "IMMERSIVE"},
     "ses": None, "ac": {"tur": "tv"}, "uyku": None},
    {"ad": "Parti", "simge": "🎉",
     "ambilight": {"islem": "efekt", "efekt": "disko", "parlaklik": 100},
     "ses": None, "ac": {"tur": "uygulama", "ad": "YouTube"}, "uyku": None},
    {"ad": "Uyku", "simge": "🌙",
     "ambilight": {"islem": "renk", "r": 120, "g": 0, "b": 0, "parlaklik": 30},
     "ses": None, "ac": None, "uyku": 30},
]


class Kayitlar:
    def __init__(self):
        self.kilit = threading.Lock()
        self.renkler = []
        self.sahneler = copy.deepcopy(VARSAYILAN_SAHNELER)
        self.favori_kanallar = []
        self.devre_disi = {}  # paket → görünen ad (panelden kapatılan uygulamalar)
        self.iptv_listeler = copy.deepcopy(IPTV_VARSAYILAN)
        self.iptv_favoriler = []
        self.iptv_son = []  # son açılan IPTV kanalları (en yeni başta)
        self.yetiskin_pin = None  # isteğe bağlı kilidin PIN özeti (kendisi saklanmaz); None = kilit kapalı
        try:
            with open(KAYIT_DOSYASI, encoding="utf-8") as f:
                veri = json.load(f)
            self.renkler = [[_sayi(c, 0, 255) for c in r][:3] for r in veri.get("renkler", [])]
            self.sahneler = [sahne_dogrula(x) for x in veri.get("sahneler", self.sahneler)]
            self.favori_kanallar = [k for k in veri.get("favori_kanallar", []) if isinstance(k, dict)]
            self.devre_disi = {str(a): str(b) for a, b in (veri.get("devre_disi") or {}).items()}
            if "iptv_listeler" in veri:
                self.iptv_listeler = [iptv_liste_dogrula(x) for x in veri["iptv_listeler"]]
            self.iptv_favoriler = [iptv_kanal_dogrula(x) for x in veri.get("iptv_favoriler", [])]
            self.iptv_son = [iptv_kanal_dogrula(x) for x in veri.get("iptv_son", [])][:10]
            pin = veri.get("yetiskin_pin")
            self.yetiskin_pin = pin if isinstance(pin, str) and re.match(r"^[0-9a-f]{64}$", pin) else None
        except (OSError, ValueError, TypeError, KeyError, TvHatasi):
            pass

    def kaydet(self):
        with open(KAYIT_DOSYASI, "w", encoding="utf-8") as f:
            json.dump({**self.sozluk(), "yetiskin_pin": self.yetiskin_pin}, f, ensure_ascii=False, indent=2)

    def sozluk(self):
        return {"renkler": self.renkler, "sahneler": self.sahneler, "favori_kanallar": self.favori_kanallar,
                "devre_disi": self.devre_disi, "iptv_listeler": self.iptv_listeler,
                "iptv_favoriler": self.iptv_favoriler, "iptv_son": self.iptv_son, "pin_var": bool(self.yetiskin_pin)}


def _sayi(deger, enaz, encok):
    return max(enaz, min(encok, int(deger)))


def ambilight_dogrula(a):
    if not isinstance(a, dict):
        raise ValueError("ambilight")
    islem = a.get("islem")
    p = _sayi(a.get("parlaklik", 100), 1, 100)
    if islem == "renk":
        return {"islem": "renk", "r": _sayi(a.get("r", 0), 0, 255), "g": _sayi(a.get("g", 0), 0, 255),
                "b": _sayi(a.get("b", 0), 0, 255), "parlaklik": p}
    if islem == "stil":
        if (a.get("stil"), a.get("ayar")) not in AMBILIGHT_STILLERI:
            raise TvHatasi("Bilinmeyen Ambilight stili.")
        return {"islem": "stil", "stil": a["stil"], "ayar": a["ayar"]}
    if islem == "efekt":
        if a.get("efekt") not in EFEKTLER:
            raise TvHatasi("Bilinmeyen efekt.")
        sonuc = {"islem": "efekt", "efekt": a["efekt"], "parlaklik": p}
        if all(k in a for k in ("r", "g", "b")):
            sonuc.update({k: _sayi(a[k], 0, 255) for k in ("r", "g", "b")})
        return sonuc
    if islem in ("ac", "kapat"):
        return {"islem": islem}
    raise TvHatasi("Bilinmeyen Ambilight işlemi.")


def ambilight_uygula(tv, a):
    a = ambilight_dogrula(a)
    if a["islem"] != "efekt":
        EFEKT.durdur()
    p = a.get("parlaklik", 100) / 100
    if a["islem"] == "renk":
        tv.ambilight_renk(*(round(a[k] * p) for k in ("r", "g", "b")))
    elif a["islem"] == "stil":
        tv.ambilight_stil(a["stil"], a["ayar"])
    elif a["islem"] == "efekt":
        renk = tuple(a[k] for k in ("r", "g", "b")) if "r" in a else None
        EFEKT.baslat(tv, a["efekt"], renk, p)
    else:
        tv.ambilight_ac_kapat(a["islem"] == "ac")


def sahne_dogrula(s):
    if not isinstance(s, dict):
        raise ValueError("sahne")
    ad = str(s.get("ad") or "").strip()[:30]
    if not ad:
        raise TvHatasi("Sahneye bir ad verin.")
    ac = s.get("ac")
    if ac:
        if not isinstance(ac, dict):
            raise ValueError("ac")
        tur = ac.get("tur")
        if tur == "uygulama":
            ac = {"tur": "uygulama", "ad": str(ac.get("ad") or "")[:60]}
        elif tur == "kanal":
            ac = {"tur": "kanal", "ccid": ac.get("ccid"), "no": str(ac.get("no") or "")[:6],
                  "ad": str(ac.get("ad") or "")[:60]}
        elif tur == "tv":
            ac = {"tur": "tv"}
        elif tur == "iptv":
            ac = {"tur": "iptv", **{a: b for a, b in iptv_kanal_dogrula(ac).items() if a in ("ad", "url")}}
        else:
            raise TvHatasi("Bilinmeyen sahne adımı.")
    return {
        "ad": ad,
        "simge": str(s.get("simge") or "⭐")[:4],
        "ambilight": ambilight_dogrula(s["ambilight"]) if s.get("ambilight") else None,
        "ses": None if s.get("ses") in (None, "") else _sayi(s["ses"], 0, 100),
        "ac": ac or None,
        "uyku": _sayi(s["uyku"], 1, 240) if s.get("uyku") else None,
    }


MAC_DESENI = re.compile(r"^[0-9a-fA-F]{2}([:-][0-9a-fA-F]{2}){5}$")


def wol_gonder(mac_listesi, tv_ip=None):
    """Wake-on-LAN 'sihirli paketi': TV derin uykudayken ağ kartını uyandırır."""
    hedefler = {"255.255.255.255"}
    for ip in (tv_ip, yerel_ip()):
        try:
            hedefler.add(str(ipaddress.ip_network(f"{ip}/24", strict=False).broadcast_address))
        except (ValueError, TypeError):
            pass
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        for mac in mac_listesi:
            paket = b"\xff" * 6 + bytes.fromhex(re.sub(r"[:-]", "", mac)) * 16
            for _ in range(3):
                for hedef in hedefler:
                    for port in (9, 7):
                        try:
                            s.sendto(paket, (hedef, port))
                        except OSError:
                            pass


def mac_ogren(d, tv):
    """TV açıkken ağ kartlarının MAC adreslerini bir kez öğrenip kaydeder."""
    if d.mac_listesi:
        return
    maclar = []
    try:
        cihazlar = tv.istek("network/devices", zaman_asimi=4)
        for c in cihazlar if isinstance(cihazlar, list) else []:
            if isinstance(c, dict) and MAC_DESENI.match(str(c.get("mac", ""))):
                maclar.append(c["mac"].lower())
    except TvHatasi:
        pass
    if not maclar and shutil.which("adb"):
        try:
            cikti = ADB.kabuk(tv.ip, "cat /sys/class/net/wlan0/address /sys/class/net/eth0/address 2>/dev/null; true")
            maclar = [m.lower() for m in cikti.split() if MAC_DESENI.match(m)]
        except TvHatasi:
            pass
    if maclar:
        with d.kilit:
            d.mac_listesi = sorted(set(maclar))
            d.kaydet()


def tv_ac(d, tv):
    """TV'yi açar; kayıtlı MAC varsa önce uyandırma sinyali gönderir ve ağ uyanana kadar dener."""
    if d.mac_listesi:
        wol_gonder(d.mac_listesi, tv.ip)
    son_hata = None
    for _ in range(8 if d.mac_listesi else 1):
        try:
            tv.guc("On")
            return
        except TvHatasi as h:
            son_hata = h
            time.sleep(2)
            if d.mac_listesi:
                wol_gonder(d.mac_listesi, tv.ip)
    raise son_hata


def sahne_calistir(d, tv, s):
    try:
        acik = tv.guc_durumu() == "On"
    except TvHatasi:
        acik = False
    if acik:
        mac_ogren(d, tv)
    else:
        tv_ac(d, tv)  # açılamıyorsa hata kullanıcıya döner
        for _ in range(12):
            time.sleep(1)
            try:
                if tv.guc_durumu() == "On":
                    break
            except TvHatasi:
                pass
        time.sleep(2)

    adimlar = []
    if s["ambilight"]:
        adimlar.append(("Ambilight", lambda: ambilight_uygula(tv, s["ambilight"])))
    if s["ses"] is not None:
        adimlar.append(("Ses", lambda: tv.ses_ayarla(seviye=s["ses"])))
    ac = s["ac"]
    if ac and ac["tur"] == "uygulama":
        adimlar.append((ac["ad"], lambda: tv.uygulama_ac(d.uygulama_bul(tv, ac["ad"])["intent"])))
    elif ac and ac["tur"] == "kanal":
        adimlar.append((ac["ad"] or "Kanal", lambda: tv.kanal_ac(d.kanal_bul(tv, ac["ccid"]) or ac)))
    elif ac and ac["tur"] == "tv":
        adimlar.append(("TV yayını", lambda: tv.tus("WatchTV")))
    elif ac and ac["tur"] == "iptv":
        def iptv_adimi():
            iptv_oynat(tv, ac["url"])
            son_izlenene_ekle(KAYITLAR, {"ad": ac["ad"], "url": ac["url"]})
        adimlar.append((ac["ad"], iptv_adimi))
    if s["uyku"]:
        adimlar.append(("Uyku zamanlayıcısı", lambda: d.uyku_kur(s["uyku"])))

    hatalar = []
    for ad, is_ in adimlar:
        try:
            is_()
        except TvHatasi as h:
            hatalar.append(f"{ad}: {h}")
    return hatalar


DURUM = Durum()

IZINLI_TUSLAR = {
    "Standby", "Home", "Back", "Confirm", "CursorUp", "CursorDown", "CursorLeft", "CursorRight",
    "VolumeUp", "VolumeDown", "Mute", "ChannelStepUp", "ChannelStepDown", "PlayPause", "Play",
    "Pause", "Stop", "FastForward", "Rewind", "Next", "Previous", "Options", "Info", "Source",
    "Adjust", "WatchTV", "Find", "AmbilightOnOff", "Online", "Subtitle", "Teletext",
    "RedColour", "GreenColour", "YellowColour", "BlueColour",
    "Digit0", "Digit1", "Digit2", "Digit3", "Digit4", "Digit5", "Digit6", "Digit7", "Digit8", "Digit9",
}

AMBILIGHT_STILLERI = {
    ("FOLLOW_VIDEO", "STANDARD"), ("FOLLOW_VIDEO", "NATURAL"), ("FOLLOW_VIDEO", "IMMERSIVE"),
    ("FOLLOW_VIDEO", "GAME"), ("FOLLOW_VIDEO", "COMFORT"), ("FOLLOW_VIDEO", "RELAX"),
    ("FOLLOW_AUDIO", "ENERGY_ADAPTIVE_BRIGHTNESS"), ("FOLLOW_AUDIO", "ENERGY_ADAPTIVE_COLORS"),
    ("FOLLOW_AUDIO", "VU_METER"), ("FOLLOW_AUDIO", "SPECTRUM_ANALYZER"),
    ("FOLLOW_COLOR", "HOT_LAVA"), ("FOLLOW_COLOR", "DEEP_WATER"), ("FOLLOW_COLOR", "FRESH_NATURE"),
}


KAYITLAR = Kayitlar()


# --------------------------------------------------------------------------- yerel web sunucusu


def api(yol, veri):
    d = DURUM
    k = KAYITLAR
    if yol == "durum":
        if d.eslesmis and not d.mac_listesi and time.time() - d.mac_denendi > 300:
            d.mac_denendi = time.time()
            threading.Thread(target=mac_ogren, args=(d, d.tv), daemon=True).start()
        return {"eslesmis": d.eslesmis, "ad": d.ad, "ip": d.tv.ip if d.tv else "", "uyku": d.uyku_kalan(),
                "efekt": EFEKT.ad, "surum": SURUM}

    # ---- kendini güncelleme (TV gerekmez)
    if yol == "guncelle":
        mevcut = surum_bilgisi()
        veri_yeni, ozet = yeni_surumu_indir()
        if ozet == mevcut["ozet"]:
            return {"guncel": True, "surum": mevcut}
        if veri.get("islem") != "yap":
            return {"guncel": False, "surum": mevcut, "yeni": ozet, "boyut": len(veri_yeni)}
        gecici = BU_DOSYA + ".yeni"
        with open(gecici, "wb") as f:
            f.write(veri_yeni)
        shutil.copy2(BU_DOSYA, BU_DOSYA + ".yedek")  # sorun olursa elle geri dönmek için
        os.replace(gecici, BU_DOSYA)
        threading.Timer(1.0, yeniden_baslat).start()  # önce yanıt gitsin
        return {"guncel": False, "guncellendi": True, "yeni": ozet}

    # ---- kayıtlar (TV gerekmez)
    if yol == "kayitlar":
        return k.sozluk()

    if yol == "renk-kaydet":
        renk = [_sayi(veri.get(x, 0), 0, 255) for x in ("r", "g", "b")]
        with k.kilit:
            if renk not in k.renkler:
                k.renkler = (k.renkler + [renk])[-12:]
                k.kaydet()
        return k.sozluk()

    if yol == "renk-sil":
        with k.kilit:
            del k.renkler[int(veri.get("no"))]
            k.kaydet()
        return k.sozluk()

    if yol == "sahne-kaydet":
        sahne = sahne_dogrula(veri.get("sahne"))
        no = veri.get("no")
        with k.kilit:
            if no is not None and 0 <= int(no) < len(k.sahneler):
                k.sahneler[int(no)] = sahne
            elif len(k.sahneler) >= 24:
                raise TvHatasi("En fazla 24 sahne kaydedilebilir.")
            else:
                k.sahneler.append(sahne)
            k.kaydet()
        return k.sozluk()

    if yol == "sahne-sil":
        with k.kilit:
            del k.sahneler[int(veri.get("no"))]
            k.kaydet()
        return k.sozluk()

    if yol == "iptv/liste-ekle":
        liste = iptv_liste_dogrula(veri)
        with k.kilit:
            if any(x["url"] == liste["url"] for x in k.iptv_listeler):
                raise TvHatasi("Bu liste zaten ekli.")
            if len(k.iptv_listeler) >= 10:
                raise TvHatasi("En fazla 10 liste eklenebilir.")
            k.iptv_listeler.append(liste)
            k.kaydet()
        return k.sozluk()

    if yol == "iptv/liste-sil":
        with k.kilit:
            del k.iptv_listeler[int(veri.get("no"))]
            k.kaydet()
        return k.sozluk()

    if yol == "iptv/kanallar":
        try:
            liste = k.iptv_listeler[int(veri.get("no", 0))]
        except (TypeError, ValueError, IndexError):
            raise TvHatasi("Liste bulunamadı.")
        kanallar = iptv_kanallari(d, liste["url"], bool(veri.get("yenile")))
        acik = not k.yetiskin_pin or pin_dogru(k, veri.get("pin"))  # varsayılan: her şey görünür
        gizli = 0 if acik else sum(1 for x in kanallar if x["yetiskin"])
        if not acik:
            kanallar = [x for x in kanallar if not x["yetiskin"]]
        return {"kanallar": kanallar, "gizli": gizli, "kilit_acik": acik,
                "gruplar": sorted({x["grup"] for x in kanallar if x["grup"]}, key=str.casefold)}

    if yol == "iptv/akis":
        try:
            liste = k.iptv_listeler[int(veri.get("no", 0))]
        except (TypeError, ValueError, IndexError):
            raise TvHatasi("Liste bulunamadı.")
        return iptv_akis(d, liste, iptv_kanallari(d, liste["url"]))

    if yol == "iptv/liste-epg":
        with k.kilit:
            no = int(veri.get("no"))
            liste = dict(k.iptv_listeler[no])
            liste.pop("epg", None)
            if str(veri.get("epg") or "").strip():
                liste["epg"] = veri["epg"]
            k.iptv_listeler[no] = iptv_liste_dogrula(liste)
            k.kaydet()
        return k.sozluk()

    if yol == "iptv/son-temizle":
        with k.kilit:
            k.iptv_son = []
            k.kaydet()
        return k.sozluk()

    if yol == "iptv/pin":
        yeni = str(veri.get("pin", ""))
        if veri.get("islem") == "dogrula":
            if not pin_dogru(k, yeni):
                time.sleep(1)  # tahmin denemelerini yavaşlat
                raise TvHatasi("PIN yanlış.")
            return {"tamam": True}
        if veri.get("islem") == "kaldir":
            if not pin_dogru(k, yeni):
                time.sleep(1)
                raise TvHatasi("PIN yanlış.")
            with k.kilit:
                k.yetiskin_pin = None
                k.kaydet()
            return k.sozluk()
        # PIN belirleme / değiştirme (değiştirmek için eski PIN gerekir)
        if not re.match(r"^\d{4,8}$", yeni):
            raise TvHatasi("PIN 4-8 rakamdan oluşmalı.")
        if k.yetiskin_pin and not pin_dogru(k, veri.get("eski")):
            time.sleep(1)
            raise TvHatasi("Mevcut PIN yanlış.")
        with k.kilit:
            k.yetiskin_pin = pin_ozeti(yeni)
            k.kaydet()
        return k.sozluk()

    if yol == "iptv/favori":
        kanal = iptv_kanal_dogrula(veri.get("kanal"))
        with k.kilit:
            k.iptv_favoriler = [x for x in k.iptv_favoriler if x["url"] != kanal["url"]]
            if veri.get("favori"):
                if len(k.iptv_favoriler) >= 100:
                    raise TvHatasi("En fazla 100 IPTV favorisi eklenebilir.")
                k.iptv_favoriler.append(kanal)
            k.kaydet()
        return k.sozluk()

    if yol == "kanal-favori":
        ccid = veri.get("ccid")
        with k.kilit:
            k.favori_kanallar = [f for f in k.favori_kanallar if str(f.get("ccid")) != str(ccid)]
            if veri.get("favori"):
                k.favori_kanallar.append(
                    {"ccid": ccid, "no": str(veri.get("no") or "")[:6], "ad": str(veri.get("ad") or "")[:60]}
                )
            k.kaydet()
        return k.sozluk()

    if yol == "tara":
        return {"tvler": tv_ara()}

    if yol == "eslesme/baslat":
        adres = (veri.get("ip") or "").strip()
        if not adres:
            raise TvHatasi("TV'nin IP adresini girin.")
        tv = PhilipsTv(adres)
        tv.eslesme_baslat()
        with d.kilit:
            d.bekleyen = (tv, veri.get("ad") or "Philips TV")
        return {"tamam": True}

    if yol == "eslesme/bitir":
        if d.bekleyen is None:
            raise TvHatasi("Önce eşleştirmeyi başlatın.")
        tv, ad = d.bekleyen
        tv.eslesme_bitir(veri.get("pin", ""))
        with d.kilit:
            d.sifirla()
            d.tv, d.ad, d.eslesmis, d.bekleyen = tv, ad, True, None
            d.kaydet()
        return {"tamam": True}

    if yol == "eslesme/sil":
        with d.kilit:
            d.sifirla()
        return {"tamam": True}

    tv = d.eslesmis_tv()

    if yol == "tus":
        tus = veri.get("tus")
        if tus not in IZINLI_TUSLAR:
            raise TvHatasi("Bilinmeyen tuş.")
        tv.tus(tus)
        return {"tamam": True}

    if yol == "ses":
        if "seviye" in veri or "sessiz" in veri:
            return tv.ses_ayarla(veri.get("seviye"), veri.get("sessiz"))
        return tv.ses_oku()

    if yol == "guc":
        try:
            acik = tv.guc_durumu() == "On"
        except TvHatasi:
            if not d.mac_listesi:
                raise
            acik = False  # TV derin uykuda; uyandırma sinyaliyle açmayı dene
        if acik:
            mac_ogren(d, tv)
            EFEKT.durdur()
            tv.guc("Standby")
            return {"durum": "Standby"}
        tv_ac(d, tv)
        return {"durum": "On"}

    if yol == "iptv/oynat":
        kanal = veri.get("kanal") if isinstance(veri.get("kanal"), dict) else {"ad": "Kanal", "url": veri.get("url", "")}
        oynatici = iptv_oynat(tv, str(kanal.get("url", "")))
        son_izlenene_ekle(k, kanal)
        return {"oynatici": oynatici, "son": k.iptv_son}

    if yol == "iptv/oynatici":
        return {"vlc": VLC_PAKETI in ADB.kabuk(tv.ip, "pm list packages " + VLC_PAKETI)}

    # ---- telefondan TV'ye gönder
    if yol == "gonder/link":
        url = link_duzenle(veri.get("url", ""))
        cikti = ADB.kabuk(tv.ip, "am start -a android.intent.action.VIEW -d " + shlex.quote(url))
        if "Error" in cikti or "Exception" in cikti:
            raise TvHatasi(
                "TV bu bağlantıyı açacak bir uygulama bulamadı. Web sayfaları için TV'ye "
                "Play Store'dan bir internet tarayıcısı kurun."
            )
        return {"acilan": url}

    # ---- TV bakımı
    if yol == "bakim/durum":
        return bakim_durumu(tv)

    if yol == "bakim/temizle":
        once = bakim_durumu(tv)["depolama"]["bos"]
        ADB.kabuk(tv.ip, "pm trim-caches 999999999999999", zaman_asimi=60)
        durum = bakim_durumu(tv)
        durum["kazanilan"] = max(0, durum["depolama"]["bos"] - once)
        return durum

    if yol == "bakim/kapat":
        once = bakim_durumu(tv)["bellek"]["bos"]
        ADB.kabuk(tv.ip, "am kill-all")
        time.sleep(1)
        durum = bakim_durumu(tv)
        durum["kazanilan"] = max(0, durum["bellek"]["bos"] - once)
        return durum

    if yol == "bakim/yeniden-baslat":
        hedef = ADB.hazirla(tv.ip)
        EFEKT.durdur()
        try:
            ADB._calistir("-s", hedef, "shell", "reboot", zaman_asimi=8)
        except AdbHatasi:
            pass  # TV kapanırken bağlantı kopar; beklenen durum
        return {"tamam": True}

    if yol == "bakim/uygulamalar":
        return bakim_listesi(d, k, tv)

    if yol == "bakim/uygulama":
        paket = str(veri.get("paket", ""))
        islem = veri.get("islem")
        if not PAKET_DESENI.match(paket):
            raise TvHatasi("Geçersiz uygulama.")
        if islem == "durdur":
            ADB.kabuk(tv.ip, "am force-stop " + paket)
        elif islem == "devre-disi":
            if korumali_mi(paket):
                raise TvHatasi("Bu bir sistem uygulaması; TV'nin çalışması için gerekli olduğundan kapatılamaz.")
            cikti = ADB.kabuk(tv.ip, "pm disable-user --user 0 " + paket)
            if "disabled" not in cikti:
                raise TvHatasi("Uygulama devre dışı bırakılamadı. " + cikti[:150])
            with k.kilit:
                k.devre_disi[paket] = str(veri.get("ad") or paket)[:60]
                k.kaydet()
        elif islem == "etkinlestir":
            ADB.kabuk(tv.ip, "pm enable " + paket)
            with k.kilit:
                k.devre_disi.pop(paket, None)
                k.kaydet()
        else:
            raise TvHatasi("Bilinmeyen işlem.")
        d.uygulama_onbellek = []
        return bakim_listesi(d, k, tv)

    if yol == "ambilight":
        ambilight_uygula(tv, veri)
        return {"tamam": True, "efekt": EFEKT.ad}

    if yol == "efekt-durdur":
        EFEKT.durdur()
        return {"tamam": True}

    if yol == "uygulamalar":
        if veri.get("yenile") or not d.uygulama_onbellek:
            d.uygulama_onbellek = tv.uygulamalar()
        return {"uygulamalar": [u["ad"] for u in d.uygulama_onbellek]}

    if yol == "uygulama-ac":
        tv.uygulama_ac(d.uygulama_bul(tv, veri.get("ad", ""))["intent"])
        return {"tamam": True}

    if yol == "kanallar":
        if veri.get("yenile") or not d.kanal_onbellek:
            d.kanal_onbellek = tv.kanallar()
        return {"kanallar": [{"ccid": x["ccid"], "no": x["no"], "ad": x["ad"]} for x in d.kanal_onbellek]}

    if yol == "kanal-ac":
        ccid = veri.get("ccid")
        kanal = d.kanal_bul(tv, ccid) or {"ccid": ccid, "no": str(veri.get("no") or ""), "ad": veri.get("ad", "")}
        tv.kanal_ac(kanal)
        return {"tamam": True}

    if yol == "sahne-calistir":
        try:
            sahne = k.sahneler[int(veri.get("no"))]
        except (TypeError, ValueError, IndexError):
            raise TvHatasi("Sahne bulunamadı, sayfayı yenileyin.")
        return {"hatalar": sahne_calistir(d, tv, sahne)}

    if yol == "adb/durum":
        try:
            ADB.hazirla(tv.ip)
            return {"durum": "hazir"}
        except AdbHatasi as h:
            return {"durum": h.tur, "mesaj": str(h), "ayrinti": h.ayrinti}

    if yol == "yazi/gonder":
        metin = turkce_sadelestir(veri.get("metin", ""))[:500]
        komutlar = []
        if metin:
            komutlar.append("input text " + shlex.quote(metin.replace("%", "").replace(" ", "%s")))
        if veri.get("enter"):
            komutlar.append("input keyevent 66")
        if not komutlar:
            raise TvHatasi("Gönderilecek yazı yok.")
        ADB.kabuk(tv.ip, " && ".join(komutlar))
        return {"gonderilen": metin}

    if yol == "yazi/tus":
        komut = {
            "enter": "input keyevent 66",
            "sil": "input keyevent 67",
            "temizle": "input keyevent 123 " + "67 " * 80,  # sona git, sonra hepsini sil
        }.get(veri.get("tus"))
        if not komut:
            raise TvHatasi("Bilinmeyen tuş.")
        ADB.kabuk(tv.ip, komut.strip())
        return {"tamam": True}

    if yol == "fare":
        islem = veri.get("islem")
        konum = lambda a: _sayi(veri.get(a, 0), 0, 10000)
        if islem == "dokun":
            ADB.kabuk(tv.ip, f"input tap {konum('x')} {konum('y')}")
        elif islem == "kaydir":
            sure = _sayi(veri.get("sure", 300), 50, 3000)
            ADB.kabuk(tv.ip, f"input swipe {konum('x1')} {konum('y1')} {konum('x2')} {konum('y2')} {sure}")
        elif islem == "uzun":
            ADB.kabuk(tv.ip, f"input swipe {konum('x')} {konum('y')} {konum('x')} {konum('y')} 900")
        elif islem == "isaret":
            ADB.kabuk(tv.ip, f"settings put system show_touches {1 if veri.get('acik') else 0}")
        else:
            raise TvHatasi("Bilinmeyen fare işlemi.")
        return {"tamam": True}

    if yol == "uyku":
        dakika = int(veri.get("dakika", 0))
        d.uyku_kur(dakika)
        return {"uyku": d.uyku_kalan()}

    raise BilinmeyenIslem(yol)


class Isleyici(BaseHTTPRequestHandler):
    server_version = "PhilipsKumanda/1.0"

    def log_message(self, bicim, *args):
        pass  # terminali sessiz tut

    def _gonder(self, kod, govde, tur="application/json; charset=utf-8"):
        if isinstance(govde, (dict, list)):
            govde = json.dumps(govde, ensure_ascii=False)
        veri = govde.encode("utf-8")
        self.send_response(kod)
        self.send_header("Content-Type", tur)
        self.send_header("Content-Length", str(len(veri)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(veri)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._gonder(200, SAYFA, "text/html; charset=utf-8")
        elif self.path == "/manifest.webmanifest":
            self._gonder(200, MANIFEST, "application/manifest+json; charset=utf-8")
        elif self.path.startswith("/ekran.png"):
            self._ekran()
        elif self.path.startswith("/api/"):
            self._api({})
        else:
            self._gonder(404, {"hata": "Bulunamadı"})

    def do_POST(self):
        if not self.path.startswith("/api/"):
            self._gonder(404, {"hata": "Bulunamadı"})
            return
        try:
            uzunluk = int(self.headers.get("Content-Length") or 0)
            veri = json.loads(self.rfile.read(uzunluk) or b"{}") if uzunluk else {}
            if not isinstance(veri, dict):
                raise ValueError
        except ValueError:
            self._gonder(400, {"hata": "Geçersiz istek"})
            return
        self._api(veri)

    def _ekran(self):
        try:
            png = ADB.ekran(DURUM.eslesmis_tv().ip)
        except TvHatasi as h:
            self._hata_gonder(h)
            return
        self.send_response(200)
        self.send_header("Content-Type", "image/png")
        self.send_header("Content-Length", str(len(png)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(png)

    def _hata_gonder(self, h):
        govde = {"hata": str(h)}
        if isinstance(h, AdbHatasi):
            govde["adb"] = h.tur
            govde["ayrinti"] = h.ayrinti
        self._gonder(502, govde)

    def _api(self, veri):
        try:
            self._gonder(200, api(self.path[len("/api/"):], veri))
        except TvHatasi as h:
            self._hata_gonder(h)
        except BilinmeyenIslem:
            self._gonder(404, {"hata": "Bilinmeyen işlem"})
        except (TypeError, ValueError, IndexError, KeyError):
            self._gonder(400, {"hata": "Geçersiz değer"})


MANIFEST = json.dumps(
    {
        "name": "TV Kumandası",
        "short_name": "Kumanda",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0e1116",
        "theme_color": "#0e1116",
        "icons": [],
    },
    ensure_ascii=False,
)

SAYFA = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no">
<meta name="theme-color" content="#0e1116">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<link rel="manifest" href="/manifest.webmanifest">
<title>TV Kumandası</title>
<style>
:root{
  --zemin:#0e1116; --kart:#181c24; --tus:#232936; --tus-bas:#2f3748; --yazi:#e8ebf1; --soluk:#8a93a6;
  --vurgu:#4f8cff; --kirmizi:#e5484d; --yesil:#30a46c; --kenar:#2a3040;
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;background:var(--zemin);color:var(--yazi);font:16px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
body{padding:12px 16px calc(96px + env(safe-area-inset-bottom));max-width:480px;margin:0 auto;user-select:none}
header{display:flex;align-items:center;gap:8px;margin-bottom:12px}
header h1{font-size:18px;margin:0;font-weight:600;flex:1;min-width:0}
header small{color:var(--soluk);display:block;font-size:12px;font-weight:400;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kart{background:var(--kart);border:1px solid var(--kenar);border-radius:18px;padding:14px;margin-bottom:12px}
.kart h2{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--soluk);margin:0 0 10px;font-weight:600;display:flex;justify-content:space-between;align-items:center;gap:8px}
button{font:inherit;color:var(--yazi);background:var(--tus);border:0;border-radius:14px;min-height:48px;padding:0 12px;cursor:pointer;touch-action:manipulation}
button:active{background:var(--tus-bas);transform:scale(.97)}
button.vurgu{background:var(--vurgu);color:#fff}
button.kirmizi{background:var(--kirmizi);color:#fff}
button.kucuk{min-height:34px;font-size:13px;border-radius:10px;padding:0 10px}
button.secili{outline:2px solid var(--vurgu);outline-offset:-2px}
.satir{display:flex;gap:8px}
.satir>*{flex:1}
.izgara{display:grid;gap:8px}
.ust{grid-template-columns:repeat(4,1fr)}
.ust button{font-size:13px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:58px}
.ust b{font-size:20px;font-weight:400}
.yon{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;max-width:300px;margin:4px auto 12px}
.yon button{min-height:68px;font-size:22px}
.yon .ok{background:var(--vurgu);color:#fff;border-radius:50%;aspect-ratio:1;font-size:17px;font-weight:600}
.cift{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.dikey{display:flex;flex-direction:column;gap:8px;align-items:stretch}
.dikey span{text-align:center;color:var(--soluk);font-size:13px}
.dort{grid-template-columns:repeat(4,1fr)}
.dort button{font-size:18px}
.uc{grid-template-columns:repeat(3,1fr)}
.iki{grid-template-columns:repeat(2,1fr)}
.iki button{font-size:14px}
.renkler{grid-template-columns:repeat(4,1fr)}
.renkler button{min-height:52px;font-size:12px;font-weight:600;color:#fff;text-shadow:0 1px 2px #0008}
.kayitli{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.kayitli button{width:44px;min-height:44px;border-radius:50%;border:2px solid #fff3;padding:0}
.uygulamalar{grid-template-columns:repeat(3,1fr)}
.uygulamalar button{font-size:13px;min-height:56px;line-height:1.2;overflow:hidden;text-overflow:ellipsis;word-break:break-word}
.sahneler{grid-template-columns:repeat(2,1fr)}
.sahneler button{min-height:84px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;font-size:14px;font-weight:600}
.sahneler button b{font-size:28px;font-weight:400}
.sahneler.duzenle button:not(.yeni){outline:2px dashed var(--vurgu);outline-offset:-2px}
.sahneler .yeni{color:var(--soluk);font-weight:400}
input[type=range]{width:100%;accent-color:var(--vurgu)}
input[type=color]{width:100%;height:48px;border:0;border-radius:14px;background:var(--tus);padding:4px}
input[type=text],input[type=tel],input[type=search],select{width:100%;font:inherit;color:var(--yazi);background:var(--tus);border:1px solid var(--kenar);border-radius:12px;padding:12px;margin:6px 0}
details summary{cursor:pointer;color:var(--soluk);font-size:14px;padding:4px 0;list-style:none}
details summary::before{content:"▸ "}
details[open] summary::before{content:"▾ "}
.etiket{display:flex;justify-content:space-between;align-items:center;font-size:14px;color:var(--soluk);margin:10px 0 2px}
.bilgi{color:var(--soluk);font-size:14px;margin:6px 0}
.gizli{display:none!important}
.liste button{width:100%;margin-bottom:8px;text-align:left;display:flex;justify-content:space-between;align-items:center}
.liste small{color:var(--soluk)}
/* mod seçici */
.mod{display:flex;background:var(--tus);border-radius:12px;padding:3px;margin-bottom:12px}
.mod button{flex:1;min-height:36px;font-size:14px;white-space:nowrap;padding:0 6px;background:none;border-radius:10px}
.mod button.secili{background:var(--vurgu);color:#fff;outline:0}
/* dokunmatik yüzey */
#pad{height:280px;border-radius:18px;background:radial-gradient(circle at 50% 45%,#262d3c,#1b2029);border:1px solid var(--kenar);display:flex;align-items:center;justify-content:center;text-align:center;color:var(--soluk);font-size:13px;touch-action:none;position:relative;overflow:hidden;margin-bottom:12px}
#pad .iz{position:absolute;width:70px;height:70px;border-radius:50%;background:#4f8cff55;transform:translate(-50%,-50%) scale(.3);opacity:0;pointer-events:none;transition:transform .35s,opacity .35s}
#pad .iz.goster{transform:translate(-50%,-50%) scale(1);opacity:1;transition:none}
#padOk{position:absolute;font-size:40px;color:#fff;opacity:0;transition:opacity .4s}
#padOk.goster{opacity:.9;transition:none}
/* kanallar */
.kanal{display:flex;gap:8px;margin-bottom:8px}
.kanal .kanal-ac{flex:1;text-align:left;display:flex;gap:10px;align-items:center;min-width:0}
.kanal .kanal-ac span:last-child{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.kanal .no{color:var(--soluk);font-size:13px;min-width:32px;text-align:right}
.kanal .yildiz{flex:0 0 48px;font-size:20px;color:var(--soluk)}
.kanal .yildiz.acik{color:#f5c542}
/* alt menü */
nav{position:fixed;left:0;right:0;bottom:0;background:#12161dee;backdrop-filter:blur(10px);border-top:1px solid var(--kenar);display:flex;justify-content:center;padding:6px 8px calc(6px + env(safe-area-inset-bottom));z-index:5}
nav div{display:flex;gap:4px;width:100%;max-width:480px}
nav button{flex:1;background:none;min-height:56px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:12px;color:var(--soluk);border-radius:12px}
nav button b{font-size:21px;font-weight:400}
nav button.secili{color:var(--yazi);background:var(--tus)}
/* katman (sahne düzenleyici) */
.katman{position:fixed;inset:0;background:#000a;z-index:8;display:flex;align-items:flex-end;justify-content:center}
.katman>.kart{width:100%;max-width:480px;max-height:92vh;overflow:auto;margin:0;border-radius:22px 22px 0 0;padding-bottom:calc(16px + env(safe-area-inset-bottom))}
.simgeler{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}
.simgeler button{width:44px;min-height:44px;padding:0;font-size:22px}
/* fare (ekran) */
#ekranKutu{position:relative;aspect-ratio:16/9;background:#000;border-radius:12px;overflow:hidden;touch-action:none;margin-bottom:10px;border:1px solid var(--kenar)}
#ekranResim{width:100%;height:100%;object-fit:contain;display:block;pointer-events:none;-webkit-user-drag:none}
#ekranYazi{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--soluk);font-size:14px;padding:16px}
#imlec{position:absolute;width:22px;height:22px;margin:-2px 0 0 -3px;pointer-events:none;opacity:0;transition:left .15s,top .15s,opacity .3s}
#imlec.goster{opacity:1}
#ekranYukleniyor{position:absolute;top:8px;right:8px;width:10px;height:10px;border-radius:50%;background:var(--vurgu);opacity:0;transition:opacity .2s}
#ekranYukleniyor.goster{opacity:1}
.kucuk-not{font-size:12px;color:var(--soluk)}
#yaziForm{display:flex;gap:8px;align-items:center}
#yaziForm input{flex:1;margin:0}
#yaziForm button{flex:0 0 auto}
.adim{margin:6px 0 6px 20px;padding:0;color:var(--yazi);font-size:14px}
.adim li{margin-bottom:6px}
code{background:var(--tus);padding:2px 6px;border-radius:6px;font-size:13px;user-select:all;word-break:break-all}
/* araçlar */
.olcum{margin-bottom:12px}
.olcum .etiket{margin:0 0 4px}
.cubuk{height:10px;border-radius:5px;background:var(--tus);overflow:hidden}
.cubuk span{display:block;height:100%;background:var(--yesil);border-radius:5px;transition:width .4s}
.cubuk span.dolu{background:#e5a13a}
.cubuk span.kritik{background:var(--kirmizi)}
.uyg{display:flex;align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid var(--kenar)}
.uyg:last-child{border-bottom:0}
.uyg div{flex:1;min-width:0}
.uyg div b{display:block;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.uyg div small{color:var(--soluk);font-size:12px}
.uyg button{flex:0 0 auto}
.ipucu{background:#2a2414;color:#f0d9a0;border-radius:12px;padding:10px 12px;font-size:14px;margin:8px 0}
/* IPTV */
.kanal .logo{width:32px;height:32px;object-fit:contain;border-radius:6px;background:#fff1;flex:0 0 32px}
.kanal .kanal-ac small{display:block;color:var(--soluk);font-size:12px}
.kanal .kanal-ac .yazi{min-width:0;flex:1}
.kanal .kanal-ac .yazi span{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.akis{font-size:12px;color:var(--yazi);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.akis .canli{color:#ff6b6b}
.kanal .kanal-ac .yazi .akis span{display:inline}
.akis-sonra{font-size:12px;color:var(--soluk);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.akis-cubuk{height:3px;border-radius:2px;background:#ffffff1a;margin-top:4px;overflow:hidden}
.akis-cubuk span{display:block;height:100%;background:#ff6b6b}
.kanal .takvim{flex:0 0 44px;font-size:18px;padding:0}
.program{display:flex;gap:12px;padding:10px 0;border-bottom:1px solid var(--kenar);font-size:15px}
.program:last-child{border-bottom:0}
.program time{color:var(--soluk);font-variant-numeric:tabular-nums;flex:0 0 46px}
.program.simdi time,.program.simdi span{color:#ff8a8a;font-weight:600}
.son-izlenenler{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;scrollbar-width:none}
.son-izlenenler::-webkit-scrollbar{display:none}
.son-izlenenler button{flex:0 0 auto;max-width:170px;min-height:44px;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.kilit-cizgi{display:flex;align-items:center;justify-content:space-between;gap:8px;background:var(--tus);border-radius:12px;padding:6px 6px 6px 12px;margin:6px 0 10px;font-size:14px;color:var(--soluk)}
#ayarDugme{position:relative}
#ayarDugme.yeni::after{content:"";position:absolute;top:6px;right:6px;width:9px;height:9px;border-radius:50%;background:var(--kirmizi);box-shadow:0 0 0 2px var(--zemin)}
.durum-cizgi{display:flex;align-items:center;justify-content:space-between;gap:8px;background:#1d3a2a;color:#9be2b8;border-radius:12px;padding:6px 6px 6px 12px;margin-bottom:10px;font-size:14px}
#mesaj{position:fixed;left:50%;bottom:calc(84px + env(safe-area-inset-bottom));transform:translateX(-50%) translateY(40px);opacity:0;pointer-events:none;background:#2b3142;color:var(--yazi);padding:12px 16px;border-radius:12px;max-width:min(440px,calc(100% - 32px));font-size:14px;transition:transform .25s,opacity .25s;box-shadow:0 8px 24px #0008;z-index:9}
#mesaj.goster{transform:translateX(-50%) translateY(0);opacity:1}
#mesaj.hata{background:#5a1f24}
body:has(.katman:not(.gizli)) #mesaj{bottom:auto;top:calc(12px + env(safe-area-inset-top));transform:translateX(-50%) translateY(-20px)}
body:has(.katman:not(.gizli)) #mesaj.goster{transform:translateX(-50%) translateY(0)}
.uyku-durum{color:var(--yesil);font-size:14px;text-align:center;margin-top:8px}
</style>
</head>
<body>

<header>
  <h1>📺 TV Kumandası<small id="tvAdi">Philips</small></h1>
  <button class="kirmizi kucuk" id="gucDugme" style="min-height:40px;width:44px;font-size:18px" aria-label="Güç">⏻</button>
  <button class="kucuk" id="ayarDugme" style="min-height:40px;width:44px" aria-label="Ayarlar">⚙️</button>
</header>

<!-- ============ EŞLEŞTİRME ============ -->
<section id="eslesme" class="gizli">
  <div class="kart">
    <h2>1. TV'yi bul</h2>
    <p class="bilgi">TV açık olsun ve bu cihazla aynı Wi-Fi ağına bağlı olsun.</p>
    <button class="vurgu" id="taraDugme" style="width:100%">🔍 Ağda TV ara</button>
    <div id="bulunanlar" class="liste" style="margin-top:10px"></div>
    <details>
      <summary>IP adresini elle gir</summary>
      <p class="bilgi">TV'de: Ayarlar → Kablosuz ve ağlar → Kablolu veya Wi-Fi → Ağ ayarlarını göster</p>
      <input type="text" id="elleIp" inputmode="decimal" placeholder="ör. 192.168.1.35">
      <button id="elleDugme" style="width:100%">Bu TV ile eşleştir</button>
    </details>
  </div>
  <div class="kart gizli" id="pinKart">
    <h2>2. TV'deki kodu gir</h2>
    <p class="bilgi">TV ekranında 4 haneli bir kod çıktı. Kodu buraya yazın (60 saniye içinde).</p>
    <input type="tel" id="pin" inputmode="numeric" maxlength="6" placeholder="Kod" style="font-size:24px;text-align:center;letter-spacing:.3em">
    <button class="vurgu" id="pinDugme" style="width:100%">Eşleştir</button>
  </div>
</section>

<!-- ============ ANA EKRAN ============ -->
<main id="kumanda" class="gizli">

  <!-- ---------- Kumanda sekmesi ---------- -->
  <div class="sekme" data-sekme="kumanda">
    <div class="kart">
      <div class="izgara ust">
        <button data-tus="Home"><b>⌂</b>Ana ekran</button>
        <button data-tus="Source"><b>⇄</b>Kaynak</button>
        <button data-tus="Options"><b>☰</b>Seçenek</button>
        <button data-tus="WatchTV"><b>📡</b>TV</button>
      </div>
    </div>

    <div class="kart">
      <h2>⌨️ Yazı yaz</h2>
      <form id="yaziForm" autocomplete="off">
        <input type="text" id="yaziMetin" placeholder="Ara, adres ya da şifre yaz…" enterkeyhint="send" autocapitalize="off" spellcheck="false">
        <button class="vurgu" type="submit">Gönder</button>
      </form>
      <div class="satir" style="margin-top:8px">
        <button data-yazi="sil">⌫ Sil</button>
        <button data-yazi="temizle">Temizle</button>
        <button data-yazi="enter">↵ Enter</button>
      </div>
      <label class="etiket" style="justify-content:flex-start;gap:6px"><input type="checkbox" id="yaziEnter" checked> Gönderince Enter'a da bas (arama yapar)</label>
      <p class="kucuk-not">Önce TV'de yazı kutusunu seçin. Türkçe harfler TV'ye ş→s, ğ→g, ı→i olarak gider.</p>
    </div>

    <div class="kart">
      <div class="mod" role="tablist">
        <button data-mod="tuslar">✚ Tuşlar</button>
        <button data-mod="dokunmatik">👆 Kaydır</button>
        <button data-mod="fare">🖱️ Fare</button>
      </div>
      <div id="yonTuslari" class="yon">
        <span></span><button data-tus="CursorUp" aria-label="Yukarı">▲</button><span></span>
        <button data-tus="CursorLeft" aria-label="Sol">◀</button>
        <button data-tus="Confirm" class="ok">OK</button>
        <button data-tus="CursorRight" aria-label="Sağ">▶</button>
        <span></span><button data-tus="CursorDown" aria-label="Aşağı">▼</button><span></span>
      </div>
      <div id="pad" class="gizli" aria-label="Dokunmatik yüzey">
        <span id="padOk">●</span>
        <span>Kaydır: yön<br>Dokun: OK<br>Basılı tut: Geri</span>
      </div>
      <div id="fare" class="gizli">
        <div id="ekranKutu" aria-label="TV ekranı">
          <img id="ekranResim" alt="">
          <svg id="imlec" viewBox="0 0 24 24"><path d="M3 2l7 19 2.6-7.4L20 11z" fill="#fff" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/></svg>
          <div id="ekranYazi">TV ekranı yükleniyor…</div>
          <span id="ekranYukleniyor"></span>
        </div>
        <div class="satir" style="margin-bottom:8px">
          <button id="ekranYenile">↻ Yenile</button>
          <button id="otoYenile">⏱ Otomatik: açık</button>
          <button id="ekranKaydet" style="flex:0 0 56px" aria-label="Ekranı telefona kaydet">📸</button>
        </div>
        <label class="etiket" style="justify-content:flex-start;gap:6px;margin-top:0"><input type="checkbox" id="isaretGoster"> TV'de tıklama noktasını göster</label>
        <p class="kucuk-not">Dokun: tıkla · Sürükle: kaydır · Basılı tut: uzun bas. Netflix gibi korumalı videolar burada siyah görünür.</p>
      </div>
      <div class="satir">
        <button data-tus="Back">↩ Geri</button>
        <button data-tus="Info">ⓘ Bilgi</button>
        <button data-tus="Find">≡ Kanallar</button>
      </div>
    </div>

    <div class="kart">
      <div class="cift">
        <div class="dikey">
          <span>SES <b id="sesSeviye"></b></span>
          <button data-tus="VolumeUp" data-tekrar>＋</button>
          <button id="sessizDugme">🔇 Sessiz</button>
          <button data-tus="VolumeDown" data-tekrar>－</button>
        </div>
        <div class="dikey">
          <span>KANAL</span>
          <button data-tus="ChannelStepUp">▲</button>
          <button data-git="kanallar">⭐ Favoriler</button>
          <button data-tus="ChannelStepDown">▼</button>
        </div>
      </div>
      <input type="range" id="sesKaydirac" min="0" max="60" value="0" style="margin-top:12px" aria-label="Ses seviyesi">
    </div>

    <div class="kart">
      <div class="izgara dort">
        <button data-tus="Rewind" aria-label="Geri sar">⏪</button>
        <button data-tus="PlayPause" aria-label="Oynat / Duraklat">⏯</button>
        <button data-tus="Stop" aria-label="Durdur">⏹</button>
        <button data-tus="FastForward" aria-label="İleri sar">⏩</button>
      </div>
      <details style="margin-top:10px">
        <summary>Rakamlar ve renkli tuşlar</summary>
        <div class="izgara uc" style="margin-top:8px">
          <button data-tus="Digit1">1</button><button data-tus="Digit2">2</button><button data-tus="Digit3">3</button>
          <button data-tus="Digit4">4</button><button data-tus="Digit5">5</button><button data-tus="Digit6">6</button>
          <button data-tus="Digit7">7</button><button data-tus="Digit8">8</button><button data-tus="Digit9">9</button>
          <button data-tus="Subtitle">Altyazı</button><button data-tus="Digit0">0</button><button data-tus="Teletext">Teletekst</button>
        </div>
        <div class="izgara dort" style="margin-top:8px">
          <button data-tus="RedColour" style="background:#c62828" aria-label="Kırmızı"></button>
          <button data-tus="GreenColour" style="background:#2e7d32" aria-label="Yeşil"></button>
          <button data-tus="YellowColour" style="background:#f9a825" aria-label="Sarı"></button>
          <button data-tus="BlueColour" style="background:#1565c0" aria-label="Mavi"></button>
        </div>
      </details>
    </div>
  </div>

  <!-- ---------- Işık sekmesi ---------- -->
  <div class="sekme" data-sekme="isik">
    <div class="kart">
      <h2><span>✨ <span lang="en">Ambilight</span></span></h2>
      <div id="efektDurum" class="durum-cizgi gizli"><span></span><button class="kucuk" id="efektDurdur">Durdur</button></div>
      <div class="satir" style="margin-bottom:8px">
        <button data-ambi="ac">Aç</button>
        <button data-ambi="kapat">Kapat</button>
      </div>
      <div class="izgara iki" id="stilDugmeleri"></div>
    </div>

    <div class="kart">
      <h2>🌈 Hareketli efektler</h2>
      <div class="izgara iki" id="efektDugmeleri"></div>
      <p class="bilgi">Efektler bu program tarafından oynatılır; program açık kaldıkça sürer.</p>
    </div>

    <div class="kart">
      <h2>🎨 Sabit renk</h2>
      <div class="izgara renkler" id="renkDugmeleri"></div>
      <div class="etiket"><span>Kaydettiğin renkler</span><button class="kucuk" id="renkKaydet">＋ Seçili rengi kaydet</button></div>
      <div class="kayitli" id="kayitliRenkler"></div>
      <p class="bilgi" id="kayitliBos">Henüz kayıtlı renk yok. Silmek için renge basılı tut.</p>
      <div class="etiket"><span>Kendi rengin</span></div>
      <input type="color" id="renkSecici" value="#4f8cff" aria-label="Renk seç">
      <div class="etiket"><span>Parlaklık</span><span id="parlaklikYazi">100%</span></div>
      <input type="range" id="parlaklik" min="5" max="100" value="100" aria-label="Parlaklık">
    </div>
  </div>

  <!-- ---------- Kanallar sekmesi ---------- -->
  <div class="sekme" data-sekme="kanallar">
    <div class="mod">
      <button data-kmod="tv">📡 TV kanalları</button>
      <button data-kmod="iptv">🌐 IPTV</button>
    </div>
    <div id="tvKanalBolum">
    <div class="kart">
      <h2>⭐ Favori kanallar</h2>
      <div id="favoriKanallar" class="izgara uygulamalar"></div>
      <p class="bilgi" id="favoriBos">Aşağıdaki listeden kanalların yanındaki ☆ işaretine dokunarak favori ekle.</p>
    </div>
    <div class="kart">
      <h2><span>📺 Tüm kanallar</span><button class="kucuk" id="kanalYenile">↻ Yenile</button></h2>
      <input type="search" id="kanalAra" placeholder="Kanal ara (ad ya da numara)…">
      <div id="kanalListesi"><p class="bilgi">Yükleniyor…</p></div>
    </div>
    </div>

    <div id="iptvBolum" class="gizli">
      <div class="kart gizli" id="sonKart">
        <h2><span>⏪ Son izlenenler</span><button class="kucuk" id="sonTemizle">Temizle</button></h2>
        <div id="sonIzlenenler" class="son-izlenenler"></div>
      </div>
      <div class="kart">
        <h2>⭐ IPTV favorileri</h2>
        <div id="iptvFavoriler" class="izgara uygulamalar"></div>
        <p class="bilgi" id="iptvFavoriBos">Kanalların yanındaki ☆ ile favori ekle. Çıkarmak için basılı tut.</p>
      </div>
      <div class="kart">
        <h2><span>🌐 IPTV kanalları</span><button class="kucuk" id="iptvYenile">↻ Yenile</button></h2>
        <div style="display:flex;gap:8px;align-items:center">
          <select id="iptvListe" style="flex:1" aria-label="Liste"></select>
          <button class="kucuk" id="iptvListeSil" aria-label="Seçili listeyi sil" style="min-height:46px">🗑</button>
        </div>
        <details>
          <summary>＋ Kendi M3U listeni ekle</summary>
          <input type="text" id="iptvYeniAd" placeholder="Liste adı (ör. Operatörüm)" maxlength="40">
          <input type="text" id="iptvYeniUrl" placeholder="https://…/liste.m3u" inputmode="url" autocapitalize="off" spellcheck="false">
          <input type="text" id="iptvYeniEpg" placeholder="Yayın akışı adresi (isteğe bağlı, XMLTV)" inputmode="url" autocapitalize="off" spellcheck="false">
          <button id="iptvEkle" style="width:100%;margin-bottom:6px">Listeyi ekle</button>
        </details>
        <div style="display:flex;gap:8px">
          <input type="search" id="iptvAra" placeholder="Kanal ara…" style="flex:1">
          <select id="iptvGrup" style="flex:0 0 38%" aria-label="Grup"></select>
        </div>
        <div id="akisDurum" class="kilit-cizgi gizli"><span></span><button class="kucuk" id="akisAdres">📅 Akış adresi</button></div>
        <div id="iptvKilit" class="kilit-cizgi gizli"><span></span><button class="kucuk"></button></div>
        <div id="iptvListesi"><p class="bilgi">Yükleniyor…</p></div>
      </div>
      <div class="kart">
        <h2>ℹ️ Bilgi</h2>
        <p class="bilgi" id="iptvOynatici" style="margin-top:0"></p>
        <p class="kucuk-not">Kanallar TV'de <b>VLC</b> ile açılır; TV'de yoksa Play Store'da "VLC" aratıp ücretsiz kurun.
          "[Not 24/7]" yazan kanallar gün boyu yayın yapmaz; açılmayan kanal o an yayında olmayabilir.
          Yalnızca yasal listeler kullanın: kanalları izinsiz yayınlayan ücretli "IPTV" abonelikleri yasa dışıdır.</p>
        <p class="kucuk-not" id="kilitBilgi"></p>
        <div class="satir">
          <button class="kucuk" id="pinDegistir"></button>
          <button class="kucuk gizli" id="pinKaldir">🔓 Kilidi kaldır</button>
        </div>
      </div>
    </div>
  </div>

  <!-- ---------- Sahneler sekmesi ---------- -->
  <div class="sekme" data-sekme="sahneler">
    <div class="kart">
      <h2><span>🎬 Sahneler</span><button class="kucuk" id="sahneDuzenle">✎ Düzenle</button></h2>
      <div id="sahneListesi" class="izgara sahneler"></div>
      <p class="bilgi">Bir dokunuşla Ambilight, ses, uygulama/kanal ve uyku zamanlayıcısını birlikte ayarlar. TV kapalıysa önce açar.</p>
    </div>

    <div class="kart">
      <h2><span>📱 Uygulamalar</span><button class="kucuk" id="uygulamaYenile">↻ Yenile</button></h2>
      <div id="uygulamaListesi" class="izgara uygulamalar"><span class="bilgi">Yükleniyor…</span></div>
    </div>

    <div class="kart">
      <h2>🌙 Uyku zamanlayıcısı</h2>
      <div class="satir">
        <button data-uyku="15">15 dk</button>
        <button data-uyku="30">30 dk</button>
        <button data-uyku="60">1 sa</button>
        <button data-uyku="90">1,5 sa</button>
      </div>
      <div id="uykuDurum" class="uyku-durum gizli"></div>
      <button class="kucuk gizli" id="uykuIptal" style="width:100%;margin-top:8px">Zamanlayıcıyı iptal et</button>
      <p class="bilgi">Süre dolunca Ambilight ve TV kapanır. Bu program çalışır durumda kalmalı.</p>
    </div>
  </div>
  <!-- ---------- Araçlar sekmesi ---------- -->
  <div class="sekme" data-sekme="araclar">
    <div class="kart">
      <h2>🔗 Telefondan TV'ye gönder</h2>
      <form id="linkForm" autocomplete="off" style="display:flex;gap:8px">
        <input type="text" id="linkMetin" placeholder="YouTube ya da web bağlantısı" inputmode="url" enterkeyhint="go" autocapitalize="off" spellcheck="false" style="flex:1;margin:0">
        <button class="vurgu" type="submit" style="flex:0 0 auto">Aç</button>
      </form>
      <button id="panodanAc" style="width:100%;margin-top:8px">📋 Kopyaladığım bağlantıyı TV'de aç</button>
      <p class="kucuk-not">YouTube bağlantıları TV'deki YouTube uygulamasında açılır. Telefonda bir videoda <b>Paylaş → Bağlantıyı kopyala</b> deyip buraya dönün.</p>
    </div>

    <div class="kart">
      <h2>📷 Fotoğraf, video ve telefon ekranı</h2>
      <p class="bilgi" style="margin-top:0">TV'nizde <b>Chromecast</b> yerleşik; bunun için ek bir şey gerekmez:</p>
      <ol class="adim">
        <li><b>Fotoğraf/video:</b> Google Fotoğraflar'da fotoğrafı açın → sağ üstteki <b>Yayınla ⧉</b> → TV'nizi seçin.</li>
        <li><b>YouTube, Netflix:</b> uygulamadaki <b>Yayınla ⧉</b> simgesi.</li>
        <li><b>Telefon ekranının tamamı:</b> bildirim çubuğunu aşağı çekin → <b>Ekran yansıtma / Yayınla</b> → TV'nizi seçin.</li>
      </ol>
    </div>

    <div class="kart">
      <h2><span>🧹 TV bakımı</span><button class="kucuk" id="bakimYenile">↻ Yenile</button></h2>
      <div id="bakimDurum"><p class="bilgi">Yükleniyor…</p></div>
      <div class="izgara iki" style="margin-top:4px">
        <button id="bakimTemizle">🧹 Önbelleği temizle</button>
        <button id="bakimKapat">💨 Arka planı kapat</button>
      </div>
      <button id="bakimYenidenBaslat" style="width:100%;margin-top:8px">🔄 TV'yi yeniden başlat</button>
      <p class="kucuk-not">Önbellek temizliği girişlerinizi silmez. Yeniden başlatma, fişi çekip takmakla aynı etkiyi yapar (yaklaşık 1 dakika).</p>
    </div>

    <div class="kart">
      <h2><span>📦 Uygulamalar</span><button class="kucuk" id="uygGoster">Göster</button></h2>
      <p class="kucuk-not" style="margin-top:0">Büyükten küçüğe sıralı. <b>Durdur</b> uygulamayı kapatır; <b>Kapat</b> devre dışı bırakır (ana ekrandan kaybolur, istediğinizde geri açılır). TV için gerekli sistem uygulamaları korunur.</p>
      <div id="uygListesi"></div>
      <div id="devreDisiKutu" class="gizli">
        <h2 style="margin-top:12px">Kapattıkların</h2>
        <div id="devreDisiListesi"></div>
      </div>
    </div>
  </div>
</main>

<!-- ============ AYARLAR ============ -->
<section id="ayarlar" class="gizli">
  <div class="kart">
    <h2>Ayarlar</h2>
    <p class="bilgi" id="ayarBilgi"></p>
    <button id="yenidenEslestir" style="width:100%;margin-bottom:8px">Başka TV ile eşleştir</button>
    <button class="kirmizi" id="eslesmeSil" style="width:100%">Eşleştirmeyi sil</button>
  </div>
  <div class="kart">
    <h2>🔄 Güncelleme</h2>
    <p class="bilgi" id="surumBilgi" style="margin-top:0"></p>
    <p class="bilgi gizli" id="guncellemeDurum"></p>
    <button class="vurgu" id="guncellemeDenetle" style="width:100%">Güncellemeleri denetle</button>
    <button class="vurgu gizli" id="guncellemeYap" style="width:100%">⬇️ Şimdi güncelle</button>
    <p class="kucuk-not">Eşleşme, sahneler, favoriler ve IPTV listeleri korunur. Program kendini yeniden başlatır; çalışan uyku zamanlayıcısı ya da efekt sıfırlanır.</p>
  </div>
  <button id="ayarKapat" style="width:100%">← Kumandaya dön</button>
</section>

<nav id="altMenu" class="gizli"><div>
  <button data-git="kumanda"><b>🎮</b>Kumanda</button>
  <button data-git="isik"><b>✨</b>Işık</button>
  <button data-git="kanallar"><b>📺</b>Kanallar</button>
  <button data-git="sahneler"><b>🎬</b>Sahneler</button>
  <button data-git="araclar"><b>🛠️</b>Araçlar</button>
</div></nav>

<!-- ============ SAHNE DÜZENLEYİCİ ============ -->
<div id="sahneKatman" class="katman gizli">
  <div class="kart">
    <h2><span id="sahneBaslik">Yeni sahne</span><button class="kucuk" id="sahneVazgec">✕</button></h2>
    <input type="text" id="sahneAd" maxlength="30" placeholder="Sahne adı (ör. Film gecesi)">
    <div class="simgeler" id="sahneSimgeler"></div>

    <div class="etiket"><span>✨ Ambilight</span></div>
    <select id="sahneIsik"></select>
    <div id="sahneParlaklikKutu">
      <div class="etiket"><span>Parlaklık</span><span id="sahneParlaklikYazi">100%</span></div>
      <input type="range" id="sahneParlaklik" min="5" max="100" value="100">
    </div>

    <div class="etiket"><label><input type="checkbox" id="sahneSesVar"> 🔊 Sesi ayarla</label><span id="sahneSesYazi"></span></div>
    <input type="range" id="sahneSes" min="0" max="60" value="15" disabled>

    <div class="etiket"><span>📱 Açılacak</span></div>
    <select id="sahneAc"></select>

    <div class="etiket"><span>🌙 Uyku zamanlayıcısı</span></div>
    <select id="sahneUyku">
      <option value="">Yok</option><option value="15">15 dakika</option><option value="30">30 dakika</option>
      <option value="60">1 saat</option><option value="90">1,5 saat</option><option value="120">2 saat</option>
    </select>

    <div class="satir" style="margin-top:12px">
      <button class="kirmizi" id="sahneSil">Sil</button>
      <button class="vurgu" id="sahneKaydet" style="flex:2">Kaydet</button>
    </div>
  </div>
</div>

<!-- ============ YAYIN AKIŞI ============ -->
<div id="programKatman" class="katman gizli">
  <div class="kart">
    <h2><span id="programBaslik">Yayın akışı</span><button class="kucuk" id="programKapat">✕</button></h2>
    <div id="programListesi"></div>
    <button class="vurgu" id="programIzle" style="width:100%;margin-top:10px">▶ TV'de izle</button>
  </div>
</div>

<!-- ============ PIN ============ -->
<div id="pinKatman" class="katman gizli">
  <div class="kart">
    <h2><span id="pinBaslik">PIN</span><button class="kucuk" id="pinVazgec">✕</button></h2>
    <input type="password" id="pinGirdi" inputmode="numeric" maxlength="8" autocomplete="off" placeholder="••••" style="font-size:26px;text-align:center;letter-spacing:.4em">
    <button class="vurgu" id="pinTamam" style="width:100%;margin-top:6px">Tamam</button>
  </div>
</div>

<!-- ============ ADB KURULUMU ============ -->
<div id="adbKatman" class="katman gizli">
  <div class="kart">
    <h2><span>⌨️🖱️ Yazı ve fare kurulumu</span><button class="kucuk" id="adbKapat">✕</button></h2>
    <p class="bilgi" id="adbAciklama"></p>
    <div id="adbAdimlar"></div>
    <p class="kucuk-not gizli" id="adbAyrinti" style="font-family:ui-monospace,monospace;background:var(--tus);padding:8px 10px;border-radius:10px;word-break:break-all"></p>
    <button class="vurgu" id="adbTekrar" style="width:100%;margin-top:10px">Tekrar dene</button>
  </div>
</div>

<div id="mesaj" role="status"></div>

<script>
const $ = s => document.querySelector(s);
const $$ = s => document.querySelectorAll(s);
const el = (etiket, ozellik = {}, ...cocuk) => { const e = document.createElement(etiket); Object.assign(e, ozellik); e.append(...cocuk); return e; };
const sakla = (a, d) => { try { localStorage.setItem(a, d); } catch(e){} };
const oku = a => { try { return localStorage.getItem(a); } catch(e){ return null; } };

const STILLER = [
  ["FOLLOW_VIDEO","STANDARD","🎬 Videoyu takip et"], ["FOLLOW_VIDEO","RELAX","😌 Rahat (göz dostu)"],
  ["FOLLOW_VIDEO","IMMERSIVE","🔥 Canlı"], ["FOLLOW_VIDEO","GAME","🎮 Oyun"],
  ["FOLLOW_AUDIO","ENERGY_ADAPTIVE_COLORS","🎉 Müziğe göre"], ["FOLLOW_AUDIO","SPECTRUM_ANALYZER","🎵 Ekolayzır"],
  ["FOLLOW_COLOR","HOT_LAVA","🌋 Lav"], ["FOLLOW_COLOR","DEEP_WATER","🌊 Okyanus"],
];
const EFEKTLER = [
  ["gokkusagi","🌈 Gökkuşağı"], ["mum","🕯️ Mum ışığı"], ["gunbatimi","🌅 Gün batımı"],
  ["nefes","💨 Nefes (seçili renk)"], ["disko","🪩 Disko"], ["polis","🚨 Polis"],
];
const RENKLER = [
  ["Sinema",[255,140,40]], ["Gece",[120,0,0]], ["Beyaz",[255,255,255]], ["Sıcak",[255,190,120]],
  ["Mavi",[0,90,255]], ["Mor",[150,0,255]], ["Yeşil",[0,200,80]], ["Pembe",[255,0,120]],
];
const SIMGELER = ["🎬","⚽","🎉","🌙","🍿","🎮","🎵","☕","📰","👶","❤️","⭐"];

let durum = {eslesmis:false};
let kayit = {renkler:[], sahneler:[], favori_kanallar:[]};
let uygulamalar = [];
let kanallar = null;

/* ---------- yardımcılar ---------- */
function mesaj(yazi, hata){
  const m = $("#mesaj");
  m.textContent = yazi;
  m.classList.toggle("hata", !!hata);
  m.classList.add("goster");
  clearTimeout(mesaj.z);
  mesaj.z = setTimeout(() => m.classList.remove("goster"), hata ? 5000 : 1800);
}
async function api(yol, veri){
  const ayar = veri === undefined ? {} : {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(veri)};
  let yanit;
  try { yanit = await fetch("/api/" + yol, ayar); }
  catch(e){ throw new Error("Kumanda programına ulaşılamadı. Termux'ta program açık mı? (kumanda yazıp Enter)"); }
  const j = await yanit.json().catch(() => ({}));
  if (!yanit.ok){ const h = new Error(j.hata || "Bir hata oluştu"); h.adb = j.adb; h.ayrinti = j.ayrinti; throw h; }
  return j;
}
async function dene(is, basari){
  try { const s = await is(); if (basari) mesaj(basari); return s; }
  catch(e){ if (e.adb && e.adb !== "hata") adbKurulumGoster(e.adb, e.message, e.ayrinti); else mesaj(e.message, true); }
}
function titret(ms){ if (navigator.vibrate) navigator.vibrate(ms || 12); }
const hex = rgb => "#" + rgb.map(x => x.toString(16).padStart(2,"0")).join("");
const anahtar = o => o ? JSON.stringify(o, Object.keys(o).sort()) : "";

/* basılı tutma algılayıcı (uzun basınca farklı iş) */
function uzunBasma(dugme, kisa, uzun){
  let z, uzunOldu = false;
  dugme.addEventListener("pointerdown", () => { uzunOldu = false; z = setTimeout(() => { uzunOldu = true; titret(30); uzun(); }, 600); });
  for (const o of ["pointerup","pointerleave","pointercancel"]) dugme.addEventListener(o, () => clearTimeout(z));
  dugme.addEventListener("click", () => { if (!uzunOldu) kisa(); });
  dugme.addEventListener("contextmenu", e => e.preventDefault());
}

/* ---------- ekranlar ve sekmeler ---------- */
function goster(bolum){
  for (const id of ["eslesme","kumanda","ayarlar"]) $("#"+id).classList.toggle("gizli", id !== bolum);
  $("#altMenu").classList.toggle("gizli", bolum !== "kumanda");
}
function sekmeAc(ad){
  for (const s of $$(".sekme")) s.classList.toggle("gizli", s.dataset.sekme !== ad);
  for (const b of $$("nav [data-git]")) b.classList.toggle("secili", b.dataset.git === ad);
  sakla("sekme", ad);
  window.scrollTo(0, 0);
  if (ad === "kanallar") kanalModSec(oku("kanalMod") || "tv");
  if (ad === "sahneler" && !uygulamalar.length) uygulamalariYukle(false);
  if (ad === "araclar" && !bakimYuklendi){ bakimYuklendi = true; bakimYukle(); }
  if (typeof ekranDongusu === "function"){ if (fareAcik()) ekranDongusu(); else ekranDurdur(); }
}
for (const b of $$("[data-git]")) b.onclick = () => sekmeAc(b.dataset.git);

async function baslat(){
  durum = await dene(() => api("durum")) || {eslesmis:false};
  $("#tvAdi").textContent = durum.eslesmis ? `${durum.ad} · ${durum.ip}` : "Eşleştirilmedi";
  if (!durum.eslesmis){ goster("eslesme"); return; }
  goster("kumanda");
  sekmeAc(oku("sekme") || "kumanda");
  modSec(oku("mod") || "tuslar");
  efektGoster(durum.efekt);
  uykuGoster(durum.uyku);
  sesOku();
  kayitlariYukle();
  if (oku("guncellendi") === "1"){ sakla("guncellendi", "0"); mesaj("✅ Güncelleme tamamlandı"); }
  if (Date.now() - +(oku("guncellemeKontrol") || 0) > 24 * 3600 * 1000) setTimeout(() => guncellemeDenetle(true), 3000);
}

/* ---------- eşleştirme ---------- */
$("#taraDugme").onclick = async () => {
  const d = $("#taraDugme"); d.disabled = true; d.textContent = "Aranıyor… (10–20 sn)";
  const kutu = $("#bulunanlar"); kutu.innerHTML = "";
  const s = await dene(() => api("tara", {}));
  d.disabled = false; d.textContent = "🔍 Ağda TV ara";
  if (!s) return;
  if (!s.tvler.length){ kutu.append(el("p", {className:"bilgi", textContent:"TV bulunamadı. TV açık mı? IP adresini elle girmeyi deneyin."})); return; }
  for (const tv of s.tvler){
    const b = el("button", {}, el("span", {textContent: tv.ad}), el("small", {textContent: tv.ip}));
    b.onclick = () => eslesmeBaslat(tv.ip, tv.ad);
    kutu.append(b);
  }
};
$("#elleDugme").onclick = () => eslesmeBaslat($("#elleIp").value, "Philips TV");
async function eslesmeBaslat(ip, ad){
  const s = await dene(() => api("eslesme/baslat", {ip, ad}));
  if (!s) return;
  $("#pinKart").classList.remove("gizli");
  $("#pin").value = ""; $("#pin").focus();
  $("#pinKart").scrollIntoView({behavior:"smooth"});
}
$("#pinDugme").onclick = async () => {
  const s = await dene(() => api("eslesme/bitir", {pin: $("#pin").value}), "Eşleşti! 🎉");
  if (s){ $("#pinKart").classList.add("gizli"); baslat(); }
};
$("#pin").addEventListener("keydown", e => { if (e.key === "Enter") $("#pinDugme").click(); });

/* ---------- tuşlar (sırayla gönderilir) ---------- */
let kuyruk = Promise.resolve(), bekleyen = 0;
function tus(ad){
  if (bekleyen > 6) return;  // TV yetişemiyorsa fazla tuşu at
  titret();
  bekleyen++;
  kuyruk = kuyruk.then(() => api("tus", {tus: ad})).catch(e => mesaj(e.message, true)).finally(() => bekleyen--);
  if (ad.startsWith("Volume")) sesOkuGecikmeli();
}
for (const b of $$("[data-tus]")){
  if (b.hasAttribute("data-tekrar")){
    let z1, z2;
    const bitir = () => { clearTimeout(z1); clearInterval(z2); };
    b.addEventListener("pointerdown", e => { e.preventDefault(); tus(b.dataset.tus); z1 = setTimeout(() => z2 = setInterval(() => tus(b.dataset.tus), 180), 450); });
    for (const o of ["pointerup","pointerleave","pointercancel"]) b.addEventListener(o, bitir);
  } else {
    b.onclick = () => tus(b.dataset.tus);
  }
}
$("#gucDugme").onclick = async () => {
  titret();
  const s = await dene(() => api("guc", {}));
  if (s){ mesaj(s.durum === "On" ? "TV açılıyor" : "TV kapatıldı"); if (s.durum !== "On") efektGoster(null); }
};

/* ---------- tuşlar / dokunmatik ---------- */
function modSec(mod){
  for (const b of $$("[data-mod]")) b.classList.toggle("secili", b.dataset.mod === mod);
  $("#yonTuslari").classList.toggle("gizli", mod !== "tuslar");
  $("#pad").classList.toggle("gizli", mod !== "dokunmatik");
  $("#fare").classList.toggle("gizli", mod !== "fare");
  sakla("mod", mod);
  if (mod === "fare") ekranDongusu(); else ekranDurdur();
}
for (const b of $$("[data-mod]")) b.onclick = () => modSec(b.dataset.mod);
const fareAcik = () => !$("#fare").classList.contains("gizli") && !$("#kumanda").classList.contains("gizli")
  && !document.querySelector('.sekme[data-sekme="kumanda"]').classList.contains("gizli") && !document.hidden;

/* ---------- ADB kurulum rehberi ---------- */
const ADB_REHBER = {
  "adb-yok": ["Telefonda bir kez ADB aracını kurmak gerekiyor.", [
    "Termux bildiriminde <b>Exit</b>'e basıp programı kapatın.",
    "Termux'u açıp şunu yapıştırın: <code>pkg install -y android-tools</code>",
    "Sonra <code>kumanda</code> yazıp programı yeniden başlatın ve bu sayfayı yenileyin.",
  ]],
  "adb-bozuk": ["Telefondaki ADB aracı eski Termux kütüphaneleriyle kurulmuş; Termux'u bir kez güncellemek gerekiyor.", [
    "Termux'u açın; program çalışıyorsa önce <b>CTRL</b> sonra <b>C</b> ile durdurun.",
    "Şunu yapıştırın: <code>pkg upgrade -y && pkg install -y android-tools</code> (birkaç dakika sürer; soru sorarsa Enter'a basın).",
    "Bitince <code>kumanda</code> yazıp programı yeniden başlatın, bu sayfayı yenileyin ve <b>Tekrar dene</b>'ye basın.",
  ]],
  "kapali": ["TV'de bir kez <b>USB hata ayıklama</b>'yı açmak gerekiyor (kablo gerekmez, Wi-Fi üzerinden çalışır).", [
    "TV'de: <b>Ayarlar → Android ayarları → Cihaz Tercihleri → Hakkında</b>.",
    "<b>Derleme</b> satırına üst üste 7 kez basın (\"Artık geliştiricisiniz\" yazar). Daha önce yaptıysanız bu adımı atlayın.",
    "Geri dönüp <b>Geliştirici seçenekleri</b>'ni açın ve <b>USB hata ayıklama</b>'yı açın. Varsa <b>Ağ üzerinden ADB</b>'yi de açın.",
    "USB hata ayıklamayı yeni açtıysanız <b>TV'nin fişini çekip 1 dakika sonra takın</b>; bazı TV'ler ağ bağlantısını ancak yeniden başlayınca açar.",
    "Aşağıdaki <b>Tekrar dene</b>'ye basın; TV'de bir izin penceresi çıkacak.",
  ]],
  "izin": ["TV ekranında bir izin penceresi çıktı.", [
    "TV'deki <b>\"USB hata ayıklamaya izin verilsin mi?\"</b> penceresinde <b>Bu bilgisayardan her zaman izin ver</b>'i işaretleyin.",
    "<b>Tamam</b>'a basın, sonra aşağıdaki <b>Tekrar dene</b>'ye basın.",
    "Pencere görünmüyorsa Tekrar dene'ye basıp TV ekranına bakın.",
  ]],
};
function adbKurulumGoster(tur, mesajYazi, ham){
  const r = ADB_REHBER[tur];
  if (!r){ mesaj(mesajYazi, true); return; }
  $("#adbAyrinti").classList.toggle("gizli", !(mesajYazi || ham));
  $("#adbAyrinti").textContent = [mesajYazi, ham ? "Ayrıntı: " + ham : ""].filter(Boolean).join("\n");
  $("#adbAyrinti").style.whiteSpace = "pre-line";
  ekranDurdur();
  $("#adbAciklama").textContent = r[0].replace(/<[^>]+>/g, "");
  const ol = el("ol", {className:"adim"});
  for (const adim of r[1]){ const li = el("li"); li.innerHTML = adim; ol.append(li); }  // sabit metin
  $("#adbAdimlar").innerHTML = ""; $("#adbAdimlar").append(ol);
  $("#adbKatman").classList.remove("gizli");
}
$("#adbKapat").onclick = () => $("#adbKatman").classList.add("gizli");
$("#adbKatman").onclick = e => { if (e.target.id === "adbKatman") $("#adbKatman").classList.add("gizli"); };
$("#adbTekrar").onclick = async () => {
  const d = $("#adbTekrar"); d.disabled = true; d.textContent = "Bağlanılıyor…";
  const s = await api("adb/durum").catch(e => ({durum:"hata", mesaj:e.message}));
  d.disabled = false; d.textContent = "Tekrar dene";
  if (s.durum === "hazir"){ $("#adbKatman").classList.add("gizli"); mesaj("Bağlandı! ⌨️🖱️ Yazı ve fare hazır"); if (fareAcik()) ekranDongusu(); }
  else if (ADB_REHBER[s.durum]) adbKurulumGoster(s.durum, s.mesaj, s.ayrinti);
  else mesaj(s.mesaj || "Bağlanılamadı", true);
};

/* ---------- yazı yazma ---------- */
$("#yaziForm").addEventListener("submit", async e => {
  e.preventDefault();
  const metin = $("#yaziMetin").value;
  if (!metin && !$("#yaziEnter").checked) return;
  titret();
  const s = await dene(() => api("yazi/gonder", {metin, enter: $("#yaziEnter").checked}));
  if (s){ mesaj("⌨️ Gönderildi" + (s.gonderilen && s.gonderilen !== metin ? ": " + s.gonderilen : "")); $("#yaziMetin").value = ""; if (fareAcik()) ekranSonra(600); }
});
for (const b of $$("[data-yazi]")) b.onclick = () => { titret(); dene(() => api("yazi/tus", {tus: b.dataset.yazi})); if (fareAcik()) ekranSonra(500); };

/* ---------- fare (TV ekranı) ---------- */
let ekranZ = null, ekranYukleniyor = false, ekranUrl = null, otoYenile = oku("otoYenile") !== "0";
function otoYaz(){ $("#otoYenile").textContent = "⏱ Otomatik: " + (otoYenile ? "açık" : "kapalı"); }
otoYaz();
async function ekranAl(){
  if (ekranYukleniyor) return;
  ekranYukleniyor = true; $("#ekranYukleniyor").classList.add("goster");
  try {
    const r = await fetch("/ekran.png?t=" + Date.now());
    if (!r.ok){
      const j = await r.json().catch(() => ({}));
      const h = new Error(j.hata || "Ekran alınamadı"); h.adb = j.adb; h.ayrinti = j.ayrinti; throw h;
    }
    const url = URL.createObjectURL(await r.blob());
    const img = $("#ekranResim");
    await new Promise((tamam, hata) => { img.onload = tamam; img.onerror = hata; img.src = url; });
    if (ekranUrl) URL.revokeObjectURL(ekranUrl);
    ekranUrl = url;
    $("#ekranYazi").classList.add("gizli");
    return true;
  } catch(e){
    $("#ekranYazi").classList.remove("gizli");
    $("#ekranYazi").textContent = e.message;
    if (e.adb && e.adb !== "hata") adbKurulumGoster(e.adb, e.message, e.ayrinti);
    return false;
  } finally {
    ekranYukleniyor = false; $("#ekranYukleniyor").classList.remove("goster");
  }
}
function ekranDurdur(){ clearTimeout(ekranZ); ekranZ = null; }
async function ekranDongusu(){
  ekranDurdur();
  if (!fareAcik()) return;
  const oldu = await ekranAl();
  if (oldu && otoYenile && fareAcik()) ekranZ = setTimeout(ekranDongusu, 1500);
}
function ekranSonra(ms){ ekranDurdur(); ekranZ = setTimeout(ekranDongusu, ms); }
$("#ekranYenile").onclick = () => { titret(); ekranDongusu(); };
$("#otoYenile").onclick = () => { otoYenile = !otoYenile; sakla("otoYenile", otoYenile ? "1" : "0"); otoYaz(); if (otoYenile) ekranDongusu(); };
$("#isaretGoster").checked = oku("isaret") === "1";
$("#isaretGoster").onchange = e => { sakla("isaret", e.target.checked ? "1" : "0"); dene(() => api("fare", {islem:"isaret", acik:e.target.checked}), e.target.checked ? "TV'de tıklama noktası gösterilecek" : "Tıklama noktası kapatıldı"); };

(() => {
  const kutu = $("#ekranKutu"), img = $("#ekranResim"), imlec = $("#imlec");
  let bas = null;
  // Dokunulan noktayı TV ekranının piksel koordinatına çevir (görüntü kutuya "contain" ile sığar)
  function tvKonum(x, y){
    if (!img.naturalWidth) return null;
    const r = kutu.getBoundingClientRect();
    const olcek = Math.min(r.width / img.naturalWidth, r.height / img.naturalHeight);
    const gw = img.naturalWidth * olcek, gh = img.naturalHeight * olcek;
    const ox = r.left + (r.width - gw) / 2, oy = r.top + (r.height - gh) / 2;
    const tx = (x - ox) / olcek, ty = (y - oy) / olcek;
    if (tx < 0 || ty < 0 || tx > img.naturalWidth || ty > img.naturalHeight) return null;
    return {x: Math.round(tx), y: Math.round(ty), px: x - r.left, py: y - r.top};
  }
  function imlecGoster(k){ imlec.style.left = k.px + "px"; imlec.style.top = k.py + "px"; imlec.classList.add("goster"); }
  kutu.addEventListener("pointerdown", e => {
    e.preventDefault();
    const k = tvKonum(e.clientX, e.clientY);
    if (!k) return;
    kutu.setPointerCapture(e.pointerId);
    bas = {k, t: Date.now(), x: e.clientX, y: e.clientY, son: k};
    imlecGoster(k);
    ekranDurdur();
  });
  kutu.addEventListener("pointermove", e => {
    if (!bas) return;
    const k = tvKonum(e.clientX, e.clientY);
    if (k){ bas.son = k; imlecGoster(k); }
  });
  kutu.addEventListener("pointerup", e => {
    if (!bas) return;
    const b = bas; bas = null;
    const mesafe = Math.hypot(e.clientX - b.x, e.clientY - b.y);
    const sure = Date.now() - b.t;
    titret();
    let veri;
    if (mesafe < 12) veri = sure > 600 ? {islem:"uzun", x:b.k.x, y:b.k.y} : {islem:"dokun", x:b.k.x, y:b.k.y};
    else veri = {islem:"kaydir", x1:b.k.x, y1:b.k.y, x2:b.son.x, y2:b.son.y, sure: Math.max(150, Math.min(1000, sure))};
    dene(() => api("fare", veri)).then(() => ekranSonra(veri.islem === "kaydir" ? 900 : 700));
  });
  kutu.addEventListener("pointercancel", () => { bas = null; });
  kutu.addEventListener("contextmenu", e => e.preventDefault());
})();

(() => {
  const pad = $("#pad");
  const ESIK = 38;
  let bas = null, tasindi = false, tutZ = null;
  function iz(x, y){
    const r = pad.getBoundingClientRect();
    const n = el("span", {className:"iz goster"});
    n.style.left = (x - r.left) + "px"; n.style.top = (y - r.top) + "px";
    pad.append(n);
    requestAnimationFrame(() => requestAnimationFrame(() => n.classList.remove("goster")));
    setTimeout(() => n.remove(), 400);
  }
  pad.addEventListener("pointerdown", e => {
    e.preventDefault();
    pad.setPointerCapture(e.pointerId);
    bas = {x:e.clientX, y:e.clientY}; tasindi = false;
    clearTimeout(tutZ);
    tutZ = setTimeout(() => { if (bas && !tasindi){ tasindi = true; titret(30); tus("Back"); mesaj("↩ Geri"); } }, 650);
  });
  pad.addEventListener("pointermove", e => {
    if (!bas) return;
    const dx = e.clientX - bas.x, dy = e.clientY - bas.y;
    if (Math.abs(dx) < ESIK && Math.abs(dy) < ESIK) return;
    tasindi = true; clearTimeout(tutZ);
    if (Math.abs(dx) > Math.abs(dy)) tus(dx > 0 ? "CursorRight" : "CursorLeft");
    else tus(dy > 0 ? "CursorDown" : "CursorUp");
    iz(e.clientX, e.clientY);
    bas = {x:e.clientX, y:e.clientY};  // parmak kaymaya devam ederse yeni adım
  });
  const birak = e => {
    clearTimeout(tutZ);
    if (bas && !tasindi && e.type === "pointerup"){
      tus("Confirm");
      const ok = $("#padOk"); ok.classList.add("goster");
      requestAnimationFrame(() => requestAnimationFrame(() => ok.classList.remove("goster")));
    }
    bas = null;
  };
  pad.addEventListener("pointerup", birak);
  pad.addEventListener("pointercancel", birak);
})();

/* ---------- ses ---------- */
let sesBilgi = null;
async function sesOku(){
  try {
    sesBilgi = await api("ses");
    const k = $("#sesKaydirac");
    k.min = sesBilgi.min ?? 0; k.max = sesBilgi.max ?? 60; k.value = sesBilgi.current ?? 0;
    $("#sahneSes").max = sesBilgi.max ?? 60;
    $("#sesSeviye").textContent = sesBilgi.muted ? "🔇" : (sesBilgi.current ?? "");
  } catch(e){ $("#sesSeviye").textContent = ""; }
}
function sesOkuGecikmeli(){ clearTimeout(sesOkuGecikmeli.z); sesOkuGecikmeli.z = setTimeout(sesOku, 400); }
$("#sesKaydirac").oninput = e => { $("#sesSeviye").textContent = e.target.value; };
$("#sesKaydirac").onchange = async e => { await dene(() => api("ses", {seviye: +e.target.value})); sesOku(); };
$("#sessizDugme").onclick = async () => {
  titret();
  await dene(() => api("ses", {sessiz: !(sesBilgi && sesBilgi.muted)}));
  sesOku();
};

/* ---------- Ambilight ---------- */
let sonRenk = [255,140,40];
let sonIsik = null;  // parlaklık değişince yeniden gönderilecek son renk/efekt
const parlaklik = () => +$("#parlaklik").value;

function efektGoster(ad){
  durum.efekt = ad || null;
  const e = EFEKTLER.find(x => x[0] === ad);
  $("#efektDurum").classList.toggle("gizli", !e);
  if (e) $("#efektDurum span").textContent = "▶ " + e[1] + " oynuyor";
  for (const b of $$("[data-efekt]")) b.classList.toggle("secili", b.dataset.efekt === ad);
}
async function isik(veri, basari){
  const s = await dene(() => api("ambilight", veri), basari);
  if (s) efektGoster(s.efekt);
  return s;
}
for (const b of $$("[data-ambi]")) b.onclick = () => { sonIsik = null; isik({islem: b.dataset.ambi}, b.dataset.ambi === "ac" ? "Ambilight açıldı" : "Ambilight kapatıldı"); };
for (const [stil, ayar, ad] of STILLER){
  const b = el("button", {textContent: ad});
  b.onclick = () => { titret(); sonIsik = null; isik({islem:"stil", stil, ayar}, ad); };
  $("#stilDugmeleri").append(b);
}
for (const [efekt, ad] of EFEKTLER){
  const b = el("button", {textContent: ad});
  b.dataset.efekt = efekt;
  b.onclick = () => {
    titret();
    sonIsik = {islem:"efekt", efekt};
    if (efekt === "nefes") Object.assign(sonIsik, {r:sonRenk[0], g:sonRenk[1], b:sonRenk[2]});
    isik({...sonIsik, parlaklik: parlaklik()}, ad);
  };
  $("#efektDugmeleri").append(b);
}
$("#efektDurdur").onclick = async () => { const s = await dene(() => api("efekt-durdur", {}), "Efekt durduruldu"); if (s) efektGoster(null); };

function renkUygula(rgb){
  sonRenk = rgb;
  sonIsik = {islem:"renk", r:rgb[0], g:rgb[1], b:rgb[2]};
  return isik({...sonIsik, parlaklik: parlaklik()});
}
for (const [ad, rgb] of RENKLER){
  const b = el("button", {textContent: ad});
  b.style.background = hex(rgb);
  if (rgb[0] + rgb[1] + rgb[2] > 560){ b.style.color = "#111"; b.style.textShadow = "none"; }
  b.onclick = () => { titret(); renkUygula(rgb); };
  $("#renkDugmeleri").append(b);
}
function gecikmeli(is){ clearTimeout(gecikmeli.z); gecikmeli.z = setTimeout(is, 180); }
$("#renkSecici").addEventListener("input", e => {
  const h = e.target.value;
  const rgb = [1,3,5].map(i => parseInt(h.substr(i,2), 16));
  gecikmeli(() => renkUygula(rgb));
});
$("#parlaklik").addEventListener("input", e => {
  $("#parlaklikYazi").textContent = e.target.value + "%";
  if (sonIsik) gecikmeli(() => isik({...sonIsik, parlaklik: parlaklik()}));
});

/* kayıtlı renkler */
function kayitliRenkleriCiz(){
  const kutu = $("#kayitliRenkler"); kutu.innerHTML = "";
  $("#kayitliBos").classList.toggle("gizli", kayit.renkler.length > 0);
  kayit.renkler.forEach((rgb, no) => {
    const b = el("button", {title: hex(rgb)});
    b.style.background = hex(rgb);
    b.setAttribute("aria-label", "Kayıtlı renk " + hex(rgb));
    uzunBasma(b, () => { titret(); renkUygula(rgb); }, async () => {
      if (!confirm("Bu renk silinsin mi?")) return;
      const s = await dene(() => api("renk-sil", {no}), "Renk silindi");
      if (s){ kayit = s; kayitliRenkleriCiz(); }
    });
    kutu.append(b);
  });
}
$("#renkKaydet").onclick = async () => {
  const s = await dene(() => api("renk-kaydet", {r:sonRenk[0], g:sonRenk[1], b:sonRenk[2]}), "Renk kaydedildi");
  if (s){ kayit = s; kayitliRenkleriCiz(); }
};

/* ---------- kayıtlar ---------- */
async function kayitlariYukle(){
  const s = await dene(() => api("kayitlar"));
  if (!s) return;
  kayit = s;
  kayitliRenkleriCiz();
  sahneleriCiz();
  favorileriCiz();
}

/* ---------- uygulamalar ---------- */
async function uygulamalariYukle(yenile){
  const kutu = $("#uygulamaListesi");
  try {
    uygulamalar = (await api("uygulamalar", {yenile})).uygulamalar;
    kutu.innerHTML = "";
    if (!uygulamalar.length){ kutu.append(el("span", {className:"bilgi", textContent:"Uygulama bulunamadı."})); return; }
    for (const ad of uygulamalar){
      const b = el("button", {textContent: ad});
      b.onclick = () => { titret(); dene(() => api("uygulama-ac", {ad}), ad + " açılıyor"); };
      kutu.append(b);
    }
  } catch(e){ kutu.innerHTML = ""; kutu.append(el("span", {className:"bilgi", textContent: e.message})); }
}
$("#uygulamaYenile").onclick = () => uygulamalariYukle(true);

/* ---------- kanallar ---------- */
const favorimi = ccid => kayit.favori_kanallar.some(f => String(f.ccid) === String(ccid));
function kanalAc(k){ titret(); dene(() => api("kanal-ac", {ccid:k.ccid, no:k.no, ad:k.ad}), "📺 " + k.ad); }
async function favoriDegistir(k){
  titret();
  const s = await dene(() => api("kanal-favori", {ccid:k.ccid, no:k.no, ad:k.ad, favori: !favorimi(k.ccid)}));
  if (s){ kayit = s; favorileriCiz(); kanallariCiz(); }
}
function favorileriCiz(){
  const kutu = $("#favoriKanallar"); kutu.innerHTML = "";
  $("#favoriBos").classList.toggle("gizli", kayit.favori_kanallar.length > 0);
  for (const k of kayit.favori_kanallar){
    const b = el("button", {textContent: (k.no ? k.no + " · " : "") + k.ad});
    uzunBasma(b, () => kanalAc(k), () => { if (confirm(k.ad + " favorilerden çıkarılsın mı?")) favoriDegistir(k); });
    kutu.append(b);
  }
}
async function kanallariYukle(yenile){
  const kutu = $("#kanalListesi");
  kutu.innerHTML = ""; kutu.append(el("p", {className:"bilgi", textContent:"Kanal listesi TV'den alınıyor…"}));
  try {
    kanallar = (await api("kanallar", {yenile})).kanallar;
  } catch(e){
    kanallar = null;
    kutu.innerHTML = ""; kutu.append(el("p", {className:"bilgi", textContent: e.message}));
    return;
  }
  kanallariCiz();
}
function kanallariCiz(){
  if (!kanallar) return;
  const kutu = $("#kanalListesi"); kutu.innerHTML = "";
  if (!kanallar.length){
    kutu.append(el("p", {className:"bilgi", textContent:"TV'de kayıtlı kanal bulunamadı. Uydu/anten kanallarını TV'de aratınca burada görünür."}));
    return;
  }
  const ara = $("#kanalAra").value.trim().toLocaleLowerCase("tr");
  const uyan = kanallar.filter(k => !ara || k.ad.toLocaleLowerCase("tr").includes(ara) || k.no === ara);
  for (const k of uyan.slice(0, 150)){
    const ac = el("button", {className:"kanal-ac"}, el("span", {className:"no", textContent:k.no}), el("span", {textContent:k.ad}));
    ac.onclick = () => kanalAc(k);
    const fav = favorimi(k.ccid);
    const y = el("button", {className:"yildiz" + (fav ? " acik" : ""), textContent: fav ? "★" : "☆"});
    y.setAttribute("aria-label", fav ? "Favorilerden çıkar" : "Favorilere ekle");
    y.onclick = () => favoriDegistir(k);
    kutu.append(el("div", {className:"kanal"}, ac, y));
  }
  if (uyan.length > 150) kutu.append(el("p", {className:"bilgi", textContent:`İlk 150 kanal gösteriliyor (${uyan.length} sonuç). Aramayı daraltın.`}));
  if (!uyan.length) kutu.append(el("p", {className:"bilgi", textContent:"Eşleşen kanal yok."}));
}
$("#kanalAra").addEventListener("input", () => { clearTimeout(kanallariCiz.z); kanallariCiz.z = setTimeout(kanallariCiz, 150); });
$("#kanalYenile").onclick = () => kanallariYukle(true);

/* ---------- IPTV ---------- */
const oturumOku = a => { try { return sessionStorage.getItem(a); } catch(e){ return null; } };
const oturumYaz = (a, d) => { try { d == null ? sessionStorage.removeItem(a) : sessionStorage.setItem(a, d); } catch(e){} };
let iptvKanallar = null, iptvPin = oturumOku("iptvPin"), iptvSonYanit = null, iptvIstekNo = 0;

function kanalModSec(mod){
  for (const b of $$("[data-kmod]")) b.classList.toggle("secili", b.dataset.kmod === mod);
  $("#tvKanalBolum").classList.toggle("gizli", mod !== "tv");
  $("#iptvBolum").classList.toggle("gizli", mod !== "iptv");
  sakla("kanalMod", mod);
  if (mod === "iptv" && iptvKanallar === null) iptvBaslat();
  if (mod === "tv" && kanallar === null && !$("#kumanda").classList.contains("gizli")) kanallariYukle(false);
}
for (const b of $$("[data-kmod]")) b.onclick = () => kanalModSec(b.dataset.kmod);

function pinIste(baslik){
  return new Promise(tamam => {
    $("#pinBaslik").textContent = baslik;
    $("#pinGirdi").value = "";
    $("#pinKatman").classList.remove("gizli");
    setTimeout(() => $("#pinGirdi").focus(), 50);
    const bitir = deger => { $("#pinKatman").classList.add("gizli"); $("#pinTamam").onclick = $("#pinVazgec").onclick = $("#pinGirdi").onkeydown = null; tamam(deger); };
    $("#pinTamam").onclick = () => bitir($("#pinGirdi").value.trim());
    $("#pinVazgec").onclick = () => bitir(null);
    $("#pinGirdi").onkeydown = e => { if (e.key === "Enter") bitir($("#pinGirdi").value.trim()); };
  });
}
async function kilidiAc(){
  if (!kayit.pin_var){
    const yeni = await pinIste("Yetişkin kilidi için yeni PIN belirle (4-8 rakam)");
    if (!yeni) return;
    if (!await dene(() => api("iptv/pin", {pin: yeni}), "🔒 PIN belirlendi")) return;
    kayit.pin_var = true; iptvPin = yeni;
  } else {
    const pin = await pinIste("PIN'i gir");
    if (!pin) return;
    if (!await dene(() => api("iptv/pin", {islem:"dogrula", pin}))) return;
    iptvPin = pin;
  }
  oturumYaz("iptvPin", iptvPin);
  iptvYukle(false); iptvFavorileriCiz();
}
const kilitli = k => k.yetiskin && kayit.pin_var && !iptvPin;
function kilitDugmeleriCiz(){
  $("#kilitBilgi").textContent = kayit.pin_var
    ? "🔒 Kilit açık: grubu ya da adı XXX, Adult, Yetişkin, 18+ gibi olan kanallar PIN girilmeden gösterilmez."
    : "Tüm kanallar görünür. İstersen (ör. evde çocuk varsa) XXX, Adult, Yetişkin, 18+ gibi kanalları PIN ile gizleyebilirsin.";
  $("#pinDegistir").textContent = kayit.pin_var ? "🔑 PIN'i değiştir" : "🔒 PIN ile gizle (isteğe bağlı)";
  $("#pinKaldir").classList.toggle("gizli", !kayit.pin_var);
}
$("#pinKaldir").onclick = async () => {
  const pin = await pinIste("Kilidi kaldırmak için PIN'i gir");
  if (!pin) return;
  const s = await dene(() => api("iptv/pin", {islem:"kaldir", pin}), "🔓 Kilit kaldırıldı; tüm kanallar görünür");
  if (s){ kayit = s; iptvPin = null; oturumYaz("iptvPin", null); kilitDugmeleriCiz(); iptvYukle(false); iptvFavorileriCiz(); }
};
function kilitle(){ iptvPin = null; oturumYaz("iptvPin", null); iptvYukle(false); iptvFavorileriCiz(); sonIzlenenleriCiz(); mesaj("🔒 Kilitlendi"); }
$("#pinDegistir").onclick = async () => {
  let eski = null;
  if (kayit.pin_var){ eski = await pinIste("Mevcut PIN"); if (!eski) return; }
  const yeni = await pinIste("Yeni PIN (4-8 rakam)");
  if (!yeni) return;
  const s = await dene(() => api("iptv/pin", {pin: yeni, eski}), "🔒 PIN kaydedildi; yetişkin kanallar gizlendi");
  if (s){ kayit = s; iptvPin = null; oturumYaz("iptvPin", null); kilitDugmeleriCiz(); iptvYukle(false); iptvFavorileriCiz(); }
};

function iptvListeleriCiz(){
  const s = $("#iptvListe"), secili = +(oku("iptvListe") || 0);
  s.innerHTML = "";
  kayit.iptv_listeler.forEach((l, no) => s.append(el("option", {value: String(no), textContent: l.ad})));
  s.value = String(Math.min(secili, Math.max(0, kayit.iptv_listeler.length - 1)));
  $("#iptvListeSil").disabled = !kayit.iptv_listeler.length;
}
async function iptvBaslat(){
  kilitDugmeleriCiz();
  sonIzlenenleriCiz();
  iptvListeleriCiz();
  iptvFavorileriCiz();
  iptvYukle(false);
  const o = $("#iptvOynatici");
  o.textContent = "Oynatıcı kontrol ediliyor…";
  try {
    const s = await api("iptv/oynatici");
    o.textContent = s.vlc ? "▶ TV'de VLC kurulu; kanallar VLC ile açılacak." : "⚠️ TV'de VLC bulunamadı. Play Store'da \"VLC\" aratıp ücretsiz kurun (en iyi IPTV oynatıcısı).";
  } catch(e){ o.textContent = e.adb ? "Kanalları TV'de oynatmak için yazı/fare kurulumu (ADB) gerekli; ilk kanala dokununca adımlar çıkar." : e.message; }
}
async function iptvYukle(yenile){
  const kutu = $("#iptvListesi");
  if (!kayit.iptv_listeler.length){ kutu.innerHTML = ""; kutu.append(el("p", {className:"bilgi", textContent:"Liste yok. Yukarıdan bir M3U listesi ekleyin."})); iptvKanallar = []; return; }
  kutu.innerHTML = ""; kutu.append(el("p", {className:"bilgi", textContent:"Liste indiriliyor…"}));
  const istekNo = ++iptvIstekNo;  // liste değiştirilirse geç gelen eski yanıt yok sayılır
  let yanit;
  try {
    yanit = await api("iptv/kanallar", {no: +$("#iptvListe").value, yenile, pin: iptvPin});
  } catch(e){
    if (istekNo !== iptvIstekNo) return;
    iptvKanallar = null;
    kutu.innerHTML = ""; kutu.append(el("p", {className:"bilgi", textContent: e.message}));
    return;
  }
  if (istekNo !== iptvIstekNo) return;
  iptvSonYanit = yanit;
  if (iptvPin && !iptvSonYanit.kilit_acik){ iptvPin = null; oturumYaz("iptvPin", null); }
  akisYukle();
  iptvKanallar = iptvSonYanit.kanallar;
  const g = $("#iptvGrup"), onceki = g.value;
  g.innerHTML = ""; g.append(el("option", {value:"", textContent:"Tüm gruplar"}));
  for (const ad of iptvSonYanit.gruplar) g.append(el("option", {value: ad, textContent: ad}));
  g.value = iptvSonYanit.gruplar.includes(onceki) ? onceki : "";
  iptvCiz();
}
/* yayın akışı */
let iptvAkis = {}, akisKaynak = null, akisIstekNo = 0, akisZamani = 0;
const saat = sn => new Date(sn * 1000).toLocaleTimeString("tr", {hour: "2-digit", minute: "2-digit"});
const simdiSn = () => Date.now() / 1000;
function akisBul(url){
  const t = simdiSn();
  const liste = (iptvAkis[url] || []).filter(p => p.bit > t);
  const simdi = liste.find(p => p.bas <= t);
  return {simdi, sonra: liste.find(p => p.bas > t), liste};
}
function akisDurumYaz(){
  const kutu = $("#akisDurum");
  if (!iptvKanallar || !iptvKanallar.length){ kutu.classList.add("gizli"); return; }
  kutu.classList.remove("gizli");
  const n = Object.keys(iptvAkis).length;
  let yazi;
  if (akisKaynak === undefined) yazi = "📅 Yayın akışı yükleniyor…";
  else if (n) yazi = `📅 ${n} kanalın yayın akışı var`;
  else yazi = "📅 Bu liste için yayın akışı bulunamadı";
  kutu.querySelector("span").textContent = yazi;
}
async function akisYukle(){
  const no = +$("#iptvListe").value, istek = ++akisIstekNo;
  iptvAkis = {}; akisKaynak = undefined; akisDurumYaz();
  let s;
  try { s = await api("iptv/akis", {no}); } catch(e){ s = {akis:{}, kaynak:null}; }
  if (istek !== akisIstekNo) return;
  iptvAkis = s.akis; akisKaynak = s.kaynak; akisZamani = Date.now();
  akisDurumYaz(); iptvCiz();
}
setInterval(() => {
  if ($("#iptvBolum").classList.contains("gizli") || document.hidden || !iptvKanallar) return;
  if (Date.now() - akisZamani > 30 * 60 * 1000) akisYukle(); else iptvCiz();  // dakikada bir "şu an" güncellensin
}, 60 * 1000);
$("#akisAdres").onclick = async () => {
  const no = +$("#iptvListe").value, l = kayit.iptv_listeler[no];
  if (!l) return;
  const epg = prompt("Bu liste için yayın akışı (XMLTV) adresi.\nBoş bırakırsan listenin kendi adresi ve hazır Türkiye akışı denenir.", l.epg || "");
  if (epg === null) return;
  const s = await dene(() => api("iptv/liste-epg", {no, epg: epg.trim()}), "Yayın akışı adresi kaydedildi");
  if (s){ kayit = s; akisYukle(); }
};
let programKanal = null;
function programGoster(k){
  programKanal = k;
  $("#programBaslik").textContent = "📅 " + k.ad;
  const kutu = $("#programListesi"); kutu.innerHTML = "";
  const {simdi, liste} = akisBul(k.url);
  for (const p of liste)
    kutu.append(el("div", {className: "program" + (p === simdi ? " simdi" : "")}, el("time", {textContent: saat(p.bas)}), el("span", {textContent: (p === simdi ? "● " : "") + p.baslik})));
  if (!liste.length) kutu.append(el("p", {className:"bilgi", textContent:"Yayın akışı bilgisi yok."}));
  $("#programKatman").classList.remove("gizli");
}
$("#programKapat").onclick = () => $("#programKatman").classList.add("gizli");
$("#programKatman").onclick = e => { if (e.target.id === "programKatman") $("#programKatman").classList.add("gizli"); };
$("#programIzle").onclick = () => { $("#programKatman").classList.add("gizli"); if (programKanal) iptvOynat(programKanal); };

/* son izlenenler */
function sonIzlenenleriCiz(){
  const gorunen = (kayit.iptv_son || []).filter(k => !kilitli(k));
  $("#sonKart").classList.toggle("gizli", !gorunen.length);
  const kutu = $("#sonIzlenenler"); kutu.innerHTML = "";
  for (const k of gorunen){
    const {simdi} = akisBul(k.url);
    const b = el("button", {textContent: k.ad, title: simdi ? simdi.baslik : ""});
    b.onclick = () => iptvOynat(k);
    kutu.append(b);
  }
}
$("#sonTemizle").onclick = async () => {
  const s = await dene(() => api("iptv/son-temizle", {}), "Son izlenenler temizlendi");
  if (s){ kayit = s; sonIzlenenleriCiz(); }
};

const iptvFavorimi = url => kayit.iptv_favoriler.some(f => f.url === url);
async function iptvOynat(k){
  titret();
  mesaj("▶ " + k.ad + " açılıyor…");
  const s = await dene(() => api("iptv/oynat", {kanal: {ad: k.ad, url: k.url, grup: k.grup || "", logo: k.logo || ""}}));
  if (s){
    const {simdi} = akisBul(k.url);
    mesaj("▶ " + k.ad + (simdi ? " · " + simdi.baslik : "") + " · " + s.oynatici);
    kayit.iptv_son = s.son; sonIzlenenleriCiz();
  }
}
async function iptvFavoriDegistir(k){
  titret();
  const s = await dene(() => api("iptv/favori", {kanal: k, favori: !iptvFavorimi(k.url)}));
  if (s){ kayit = s; iptvFavorileriCiz(); iptvCiz(); }
}
function iptvFavorileriCiz(){
  const kutu = $("#iptvFavoriler"); kutu.innerHTML = "";
  const gorunen = kayit.iptv_favoriler.filter(k => !kilitli(k));
  $("#iptvFavoriBos").classList.toggle("gizli", gorunen.length > 0);
  for (const k of gorunen){
    const {simdi} = akisBul(k.url);
    const b = el("button", {}, el("span", {textContent: k.ad}));
    if (simdi) b.append(el("div", {className:"akis-sonra", textContent: simdi.baslik}));
    uzunBasma(b, () => iptvOynat(k), () => { if (confirm(k.ad + " favorilerden çıkarılsın mı?")) iptvFavoriDegistir(k); });
    kutu.append(b);
  }
}
function iptvCiz(){
  if (!iptvKanallar || !iptvSonYanit) return;
  const kilit = $("#iptvKilit");
  const acikYetiskin = kayit.pin_var && iptvPin && iptvKanallar.some(k => k.yetiskin);
  kilit.classList.toggle("gizli", !iptvSonYanit.gizli && !acikYetiskin);
  if (iptvSonYanit.gizli){ kilit.querySelector("span").textContent = `🔒 ${iptvSonYanit.gizli} yetişkin kanal gizli`; kilit.querySelector("button").textContent = "PIN ile göster"; kilit.querySelector("button").onclick = kilidiAc; }
  else if (acikYetiskin){ kilit.querySelector("span").textContent = "🔓 Yetişkin kanallar görünüyor"; kilit.querySelector("button").textContent = "Kilitle"; kilit.querySelector("button").onclick = kilitle; }
  const kutu = $("#iptvListesi"); kutu.innerHTML = "";
  const ara = $("#iptvAra").value.trim().toLocaleLowerCase("tr"), grup = $("#iptvGrup").value;
  const uyan = iptvKanallar.filter(k => (!grup || k.grup === grup) && (!ara || k.ad.toLocaleLowerCase("tr").includes(ara)));
  for (const k of uyan.slice(0, 200)){
    const logo = el("img", {className:"logo", alt:"", loading:"lazy", referrerPolicy:"no-referrer"});
    if (k.logo) logo.src = k.logo; else logo.style.visibility = "hidden";
    logo.onerror = () => { logo.style.visibility = "hidden"; };
    const yazi = el("span", {className:"yazi"}, el("span", {textContent: k.ad}));
    const {simdi, sonra} = akisBul(k.url);
    if (simdi){
      const oran = Math.max(0, Math.min(1, (simdiSn() - simdi.bas) / (simdi.bit - simdi.bas)));
      const cubuk = el("span"); cubuk.style.width = Math.round(oran * 100) + "%";
      yazi.append(el("div", {className:"akis"}, el("span", {className:"canli", textContent:"● "}), simdi.baslik),
                  el("div", {className:"akis-cubuk"}, cubuk));
      if (sonra) yazi.append(el("div", {className:"akis-sonra", textContent: `${saat(sonra.bas)} ${sonra.baslik}`}));
    } else if (sonra){
      yazi.append(el("div", {className:"akis-sonra", textContent: `${saat(sonra.bas)} ${sonra.baslik}`}));
    } else if (k.grup){
      yazi.append(el("small", {textContent: k.grup}));
    }
    const ac = el("button", {className:"kanal-ac"}, logo, yazi);
    ac.onclick = () => iptvOynat(k);
    const ogeler = [ac];
    if (simdi || sonra){
      const t = el("button", {className:"takvim", textContent:"📅"});
      t.setAttribute("aria-label", k.ad + " yayın akışı");
      t.onclick = () => programGoster(k);
      ogeler.push(t);
    }
    const fav = iptvFavorimi(k.url);
    const y = el("button", {className:"yildiz" + (fav ? " acik" : ""), textContent: fav ? "★" : "☆"});
    y.setAttribute("aria-label", fav ? "Favorilerden çıkar" : "Favorilere ekle");
    y.onclick = () => iptvFavoriDegistir(k);
    kutu.append(el("div", {className:"kanal"}, ...ogeler, y));
  }
  if (uyan.length > 200) kutu.append(el("p", {className:"bilgi", textContent:`İlk 200 kanal gösteriliyor (${uyan.length} sonuç). Aramayı ya da grubu daraltın.`}));
  if (!uyan.length) kutu.append(el("p", {className:"bilgi", textContent: iptvKanallar.length ? "Eşleşen kanal yok." : "Bu listede kanal bulunamadı."}));
  iptvFavorileriCiz(); sonIzlenenleriCiz();
}
$("#iptvAra").addEventListener("input", () => { clearTimeout(iptvCiz.z); iptvCiz.z = setTimeout(iptvCiz, 150); });
$("#iptvGrup").onchange = iptvCiz;
$("#iptvListe").onchange = () => { sakla("iptvListe", $("#iptvListe").value); $("#iptvAra").value = ""; iptvYukle(false); };
$("#iptvYenile").onclick = () => iptvYukle(true);
$("#iptvEkle").onclick = async () => {
  const s = await dene(() => api("iptv/liste-ekle", {ad: $("#iptvYeniAd").value, url: $("#iptvYeniUrl").value, epg: $("#iptvYeniEpg").value}), "Liste eklendi");
  if (!s) return;
  kayit = s;
  $("#iptvYeniAd").value = ""; $("#iptvYeniUrl").value = ""; $("#iptvYeniEpg").value = ""; $("#iptvEkle").closest("details").open = false;
  sakla("iptvListe", String(kayit.iptv_listeler.length - 1));
  iptvListeleriCiz(); iptvYukle(false);
};
$("#iptvListeSil").onclick = async () => {
  const no = +$("#iptvListe").value, l = kayit.iptv_listeler[no];
  if (!l || !confirm(`"${l.ad}" listesi silinsin mi?`)) return;
  const s = await dene(() => api("iptv/liste-sil", {no}), "Liste silindi");
  if (s){ kayit = s; sakla("iptvListe", "0"); iptvListeleriCiz(); iptvYukle(false); }
};

/* ---------- sahneler ---------- */
let duzenleModu = false;
function sahneleriCiz(){
  const kutu = $("#sahneListesi"); kutu.innerHTML = "";
  kutu.classList.toggle("duzenle", duzenleModu);
  kayit.sahneler.forEach((s, no) => {
    const b = el("button", {}, el("b", {textContent: s.simge}), el("span", {textContent: s.ad}));
    b.onclick = () => duzenleModu ? duzenleyiciAc(no) : sahneCalistir(no);
    kutu.append(b);
  });
  const yeni = el("button", {className:"yeni"}, el("b", {textContent:"＋"}), el("span", {textContent:"Yeni sahne"}));
  yeni.onclick = () => duzenleyiciAc(null);
  kutu.append(yeni);
  $("#sahneDuzenle").textContent = duzenleModu ? "✓ Bitti" : "✎ Düzenle";
}
$("#sahneDuzenle").onclick = () => { duzenleModu = !duzenleModu; sahneleriCiz(); if (duzenleModu) mesaj("Düzenlemek istediğin sahneye dokun"); };

async function sahneCalistir(no){
  const s = kayit.sahneler[no];
  titret(20);
  mesaj(s.simge + " " + s.ad + " başlatılıyor…");
  const y = await dene(() => api("sahne-calistir", {no}));
  if (!y) return;
  if (y.hatalar.length) mesaj("Bazı adımlar olmadı: " + y.hatalar.join(" · "), true);
  else mesaj(s.simge + " " + s.ad + " hazır");
  const d = await dene(() => api("durum"));
  if (d){ efektGoster(d.efekt); uykuGoster(d.uyku); }
  sesOkuGecikmeli();
}

/* düzenleyici */
let duzenlenen = null, secilenSimge = "⭐";
function secenek(deger, yazi){ return el("option", {value: deger ? anahtar(deger) : "", textContent: yazi}); }
function grup(ad, ...ogeler){ const g = el("optgroup"); g.label = ad; g.append(...ogeler); return g; }
function isikSecenekleri(){
  const s = $("#sahneIsik"); s.innerHTML = "";
  s.append(secenek(null, "Değiştirme"), secenek({islem:"kapat"}, "Kapat"));
  s.append(grup("Stiller", ...STILLER.map(([stil, ayar, ad]) => secenek({islem:"stil", stil, ayar}, ad))));
  const renkler = RENKLER.map(([ad, [r,g,b]]) => secenek({islem:"renk", r, g, b}, "● " + ad));
  kayit.renkler.forEach(([r,g,b]) => renkler.push(secenek({islem:"renk", r, g, b}, "● Kayıtlı " + hex([r,g,b]))));
  s.append(grup("Sabit renk", ...renkler));
  s.append(grup("Efektler", ...EFEKTLER.filter(e => e[0] !== "nefes").map(([efekt, ad]) => secenek({islem:"efekt", efekt}, ad))));
}
function acSecenekleri(){
  const s = $("#sahneAc"); s.innerHTML = "";
  s.append(secenek(null, "Hiçbiri"), secenek({tur:"tv"}, "📡 TV yayını"));
  if (uygulamalar.length) s.append(grup("Uygulamalar", ...uygulamalar.map(ad => secenek({tur:"uygulama", ad}, ad))));
  const iptvFav = kayit.iptv_favoriler.filter(k => !kilitli(k));
  if (iptvFav.length) s.append(grup("IPTV favorileri", ...iptvFav.map(k => secenek({tur:"iptv", ad:k.ad, url:k.url}, "🌐 " + k.ad))));
  if (kayit.favori_kanallar.length) s.append(grup("Favori kanallar", ...kayit.favori_kanallar.map(k => secenek({tur:"kanal", ccid:k.ccid, no:k.no, ad:k.ad}, (k.no ? k.no + " · " : "") + k.ad))));
}
function sec(select, deger, yazi){
  const a = anahtar(deger);
  if (![...select.options].some(o => o.value === a)) select.append(secenek(deger, yazi));
  select.value = a;
}
function parlaklikKutusu(){
  const v = $("#sahneIsik").value;
  $("#sahneParlaklikKutu").classList.toggle("gizli", !(v.includes('"renk"') || v.includes('"efekt"')));
}
async function duzenleyiciAc(no){
  if (!uygulamalar.length) await uygulamalariYukle(false);
  duzenlenen = no;
  const s = no === null ? {ad:"", simge:"⭐", ambilight:null, ses:null, ac:null, uyku:null} : kayit.sahneler[no];
  $("#sahneBaslik").textContent = no === null ? "Yeni sahne" : "Sahneyi düzenle";
  $("#sahneSil").classList.toggle("gizli", no === null);
  $("#sahneAd").value = s.ad;
  secilenSimge = s.simge;
  const sk = $("#sahneSimgeler"); sk.innerHTML = "";
  for (const sm of SIMGELER){
    const b = el("button", {textContent: sm, className: sm === secilenSimge ? "secili" : ""});
    b.onclick = () => { secilenSimge = sm; for (const x of sk.children) x.classList.toggle("secili", x === b); };
    sk.append(b);
  }
  isikSecenekleri();
  if (s.ambilight){
    const {parlaklik: p, ...a} = s.ambilight;
    sec($("#sahneIsik"), a, "(önceki seçim)");
    $("#sahneParlaklik").value = p || 100;
  } else { $("#sahneIsik").value = ""; $("#sahneParlaklik").value = 100; }
  $("#sahneParlaklikYazi").textContent = $("#sahneParlaklik").value + "%";
  parlaklikKutusu();
  $("#sahneSesVar").checked = s.ses !== null && s.ses !== undefined;
  $("#sahneSes").disabled = !$("#sahneSesVar").checked;
  $("#sahneSes").value = s.ses ?? (sesBilgi ? sesBilgi.current : 15);
  $("#sahneSesYazi").textContent = $("#sahneSesVar").checked ? $("#sahneSes").value : "";
  acSecenekleri();
  if (s.ac) sec($("#sahneAc"), s.ac, s.ac.ad || "(önceki seçim)"); else $("#sahneAc").value = "";
  $("#sahneUyku").value = s.uyku ? String(s.uyku) : "";
  if ($("#sahneUyku").value !== (s.uyku ? String(s.uyku) : "")) $("#sahneUyku").append(el("option", {value:String(s.uyku), textContent:s.uyku + " dakika", selected:true}));
  $("#sahneKatman").classList.remove("gizli");
}
$("#sahneIsik").onchange = parlaklikKutusu;
$("#sahneParlaklik").oninput = e => { $("#sahneParlaklikYazi").textContent = e.target.value + "%"; };
$("#sahneSesVar").onchange = e => { $("#sahneSes").disabled = !e.target.checked; $("#sahneSesYazi").textContent = e.target.checked ? $("#sahneSes").value : ""; };
$("#sahneSes").oninput = e => { $("#sahneSesYazi").textContent = e.target.value; };
$("#sahneVazgec").onclick = () => $("#sahneKatman").classList.add("gizli");
$("#sahneKatman").onclick = e => { if (e.target.id === "sahneKatman") $("#sahneKatman").classList.add("gizli"); };
$("#sahneKaydet").onclick = async () => {
  let ambilight = $("#sahneIsik").value ? JSON.parse($("#sahneIsik").value) : null;
  if (ambilight && (ambilight.islem === "renk" || ambilight.islem === "efekt")) ambilight.parlaklik = +$("#sahneParlaklik").value;
  const sahne = {
    ad: $("#sahneAd").value.trim(),
    simge: secilenSimge,
    ambilight,
    ses: $("#sahneSesVar").checked ? +$("#sahneSes").value : null,
    ac: $("#sahneAc").value ? JSON.parse($("#sahneAc").value) : null,
    uyku: $("#sahneUyku").value ? +$("#sahneUyku").value : null,
  };
  const s = await dene(() => api("sahne-kaydet", {sahne, no: duzenlenen}), "Sahne kaydedildi");
  if (s){ kayit = s; $("#sahneKatman").classList.add("gizli"); sahneleriCiz(); }
};
$("#sahneSil").onclick = async () => {
  if (duzenlenen === null || !confirm("Bu sahne silinsin mi?")) return;
  const s = await dene(() => api("sahne-sil", {no: duzenlenen}), "Sahne silindi");
  if (s){ kayit = s; $("#sahneKatman").classList.add("gizli"); sahneleriCiz(); }
};

/* ---------- ekranı kaydet ---------- */
$("#ekranKaydet").onclick = () => {
  if (!ekranUrl){ mesaj("Önce ekran görüntüsü yüklensin", true); return; }
  const t = new Date(), iki = n => String(n).padStart(2, "0");
  const a = el("a", {href: ekranUrl, download: `tv-ekran-${t.getFullYear()}${iki(t.getMonth()+1)}${iki(t.getDate())}-${iki(t.getHours())}${iki(t.getMinutes())}${iki(t.getSeconds())}.png`});
  document.body.append(a); a.click(); a.remove();
  mesaj("📸 Kaydedildi (İndirilenler klasörü)");
};

/* ---------- telefondan TV'ye gönder ---------- */
async function linkAc(url){
  titret();
  const s = await dene(() => api("gonder/link", {url}));
  if (s){ mesaj("📺 TV'de açılıyor"); $("#linkMetin").value = ""; }
}
$("#linkForm").addEventListener("submit", e => { e.preventDefault(); linkAc($("#linkMetin").value); });
$("#panodanAc").onclick = async () => {
  let metin = "";
  try { metin = await navigator.clipboard.readText(); }
  catch(e){ mesaj("Panoya erişilemedi. Bağlantıyı kutuya uzun basıp yapıştırın.", true); $("#linkMetin").focus(); return; }
  if (!metin.trim()){ mesaj("Panoda bağlantı yok. Önce bir bağlantı kopyalayın.", true); return; }
  $("#linkMetin").value = metin.trim();
  linkAc(metin);
};

/* ---------- TV bakımı ---------- */
function boyutYaz(b){
  if (b == null) return "";
  if (b >= 1e9) return (b / 1e9).toLocaleString("tr", {maximumFractionDigits: 1}) + " GB";
  if (b >= 1e6) return Math.round(b / 1e6) + " MB";
  return Math.max(1, Math.round(b / 1e3)) + " KB";
}
function sureYaz(sn){
  const g = Math.floor(sn / 86400), sa = Math.floor(sn % 86400 / 3600), dk = Math.floor(sn % 3600 / 60);
  return g ? `${g} gün ${sa} saat` : sa ? `${sa} saat ${dk} dakika` : `${dk} dakika`;
}
function olcum(baslik, bos, toplam){
  const dolu = toplam ? (toplam - bos) / toplam : 0;
  const cubuk = el("span", {className: dolu > 0.9 ? "kritik" : dolu > 0.75 ? "dolu" : ""});
  cubuk.style.width = Math.round(dolu * 100) + "%";
  return el("div", {className:"olcum"},
    el("div", {className:"etiket"}, el("span", {textContent: baslik}), el("span", {textContent: `${boyutYaz(bos)} boş / ${boyutYaz(toplam)}`})),
    el("div", {className:"cubuk"}, cubuk));
}
function bakimCiz(s){
  const kutu = $("#bakimDurum"); kutu.innerHTML = "";
  kutu.append(olcum("💾 Depolama", s.depolama.bos, s.depolama.toplam), olcum("🧠 Bellek (RAM)", s.bellek.bos, s.bellek.toplam));
  kutu.append(el("div", {className:"etiket", style:"margin-top:0"}, el("span", {textContent:"⏱ Son yeniden başlatmadan beri"}), el("span", {textContent: sureYaz(s.acik_kalma)})));
  const ipuclari = [];
  if (s.acik_kalma > 3 * 86400) ipuclari.push("TV " + Math.floor(s.acik_kalma / 86400) + " gündür yeniden başlatılmadı; yeniden başlatmak hızlandırır.");
  if (s.depolama.toplam && s.depolama.bos / s.depolama.toplam < 0.15) ipuclari.push("Depolama dolmak üzere; önbelleği temizleyin ya da kullanmadığınız uygulamaları kapatın.");
  if (s.bellek.toplam && s.bellek.bos / s.bellek.toplam < 0.2) ipuclari.push("Bellek az; arka planı kapatmak menüleri hızlandırır.");
  for (const i of ipuclari) kutu.append(el("div", {className:"ipucu", textContent: "💡 " + i}));
}
async function bakimYukle(){
  $("#bakimDurum").innerHTML = ""; $("#bakimDurum").append(el("p", {className:"bilgi", textContent:"TV'den bilgi alınıyor…"}));
  const s = await dene(() => api("bakim/durum"));
  if (s) bakimCiz(s);
  else { $("#bakimDurum").innerHTML = ""; $("#bakimDurum").append(el("p", {className:"bilgi", textContent:"Bilgi alınamadı. Yazı/fare kurulumu (ADB) gerekli."})); }
}
let bakimYuklendi = false;
$("#bakimYenile").onclick = bakimYukle;
async function bakimIsi(dugme, yol, yazi, basari){
  const eski = dugme.textContent; dugme.disabled = true; dugme.textContent = yazi;
  const s = await dene(() => api(yol, {}));
  dugme.disabled = false; dugme.textContent = eski;
  if (s){ bakimCiz(s); mesaj(basari(s)); }
}
$("#bakimTemizle").onclick = e => bakimIsi(e.currentTarget, "bakim/temizle", "Temizleniyor…", s => "🧹 Temizlendi" + (s.kazanilan > 1e6 ? ": " + boyutYaz(s.kazanilan) + " yer açıldı" : ""));
$("#bakimKapat").onclick = e => bakimIsi(e.currentTarget, "bakim/kapat", "Kapatılıyor…", s => "💨 Arka plan kapatıldı" + (s.kazanilan > 1e6 ? ": " + boyutYaz(s.kazanilan) + " bellek açıldı" : ""));
$("#bakimYenidenBaslat").onclick = async () => {
  if (!confirm("TV yeniden başlatılsın mı? Yaklaşık 1 dakika sürer.")) return;
  const s = await dene(() => api("bakim/yeniden-baslat", {}));
  if (s) mesaj("🔄 TV yeniden başlıyor. Yaklaşık 1 dakika sonra hazır olur.");
};

function uygulamaListesiCiz(s){
  const kutu = $("#uygListesi"); kutu.innerHTML = "";
  for (const u of s.uygulamalar){
    const satir = el("div", {className:"uyg"},
      el("div", {}, el("b", {textContent: u.ad}), el("small", {textContent: [boyutYaz(u.boyut), u.korumali ? "🔒 sistem" : ""].filter(Boolean).join(" · ")})));
    const durdur = el("button", {className:"kucuk", textContent:"Durdur"});
    durdur.onclick = () => uygIslem(u, "durdur");
    satir.append(durdur);
    if (!u.korumali){
      const kapat = el("button", {className:"kucuk", textContent:"Kapat"});
      kapat.onclick = () => { if (confirm(`${u.ad} devre dışı bırakılsın mı?\nAna ekrandan kaybolur; buradan istediğinizde geri açabilirsiniz.`)) uygIslem(u, "devre-disi"); };
      satir.append(kapat);
    }
    kutu.append(satir);
  }
  if (!s.uygulamalar.length) kutu.append(el("p", {className:"bilgi", textContent:"Uygulama bulunamadı."}));
  $("#devreDisiKutu").classList.toggle("gizli", !s.devre_disi.length);
  const dk = $("#devreDisiListesi"); dk.innerHTML = "";
  for (const u of s.devre_disi){
    const ac = el("button", {className:"kucuk vurgu", textContent:"Geri aç"});
    ac.onclick = () => uygIslem(u, "etkinlestir");
    dk.append(el("div", {className:"uyg"}, el("div", {}, el("b", {textContent: u.ad}), el("small", {textContent: u.paket})), ac));
  }
}
async function uygIslem(u, islem){
  titret();
  const s = await dene(() => api("bakim/uygulama", {paket: u.paket, ad: u.ad, islem}),
    {durdur: u.ad + " durduruldu", "devre-disi": u.ad + " kapatıldı", etkinlestir: u.ad + " geri açıldı"}[islem]);
  if (s){ uygulamaListesiCiz(s); if (islem !== "durdur") uygulamalar = []; }
}
$("#uygGoster").onclick = async () => {
  const d = $("#uygGoster"); d.disabled = true; d.textContent = "Yükleniyor…";
  $("#uygListesi").innerHTML = ""; $("#uygListesi").append(el("p", {className:"bilgi", textContent:"Uygulama boyutları hesaplanıyor (birkaç saniye)…"}));
  const s = await dene(() => api("bakim/uygulamalar", {}));
  d.disabled = false; d.textContent = "↻ Yenile";
  if (s) uygulamaListesiCiz(s); else $("#uygListesi").innerHTML = "";
};

/* ---------- uyku ---------- */
let uykuBitis = null;
function uykuGoster(saniye){ uykuBitis = saniye == null ? null : Date.now() + saniye * 1000; uykuYaz(); }
function uykuYaz(){
  const yok = uykuBitis == null || uykuBitis <= Date.now();
  $("#uykuDurum").classList.toggle("gizli", yok);
  $("#uykuIptal").classList.toggle("gizli", yok);
  if (yok) return;
  const k = Math.round((uykuBitis - Date.now()) / 1000);
  $("#uykuDurum").textContent = `🌙 TV ${Math.floor(k / 60)}:${String(k % 60).padStart(2, "0")} sonra kapanacak`;
}
setInterval(uykuYaz, 1000);
for (const b of $$("[data-uyku]")) b.onclick = async () => {
  const s = await dene(() => api("uyku", {dakika: +b.dataset.uyku}), "Zamanlayıcı kuruldu");
  if (s) uykuGoster(s.uyku);
};
$("#uykuIptal").onclick = async () => { const s = await dene(() => api("uyku", {dakika: 0}), "Zamanlayıcı iptal edildi"); if (s) uykuGoster(null); };

/* ---------- güncelleme ---------- */
function surumYaz(){
  $("#surumBilgi").textContent = durum.surum ? `Bu sürüm: ${durum.surum.tarih} (${durum.surum.ozet})` : "";
}
function guncellemeVar(ozet){
  $("#ayarDugme").classList.add("yeni");
  $("#guncellemeDurum").classList.remove("gizli");
  $("#guncellemeDurum").textContent = `✨ Yeni sürüm var (${ozet}).`;
  $("#guncellemeDenetle").classList.add("gizli");
  $("#guncellemeYap").classList.remove("gizli");
}
async function guncellemeDenetle(sessiz){
  const d = $("#guncellemeDenetle");
  if (!sessiz){ d.disabled = true; d.textContent = "Denetleniyor…"; }
  let s;
  try { s = await api("guncelle", {islem: "kontrol"}); }
  catch(e){ if (!sessiz) mesaj(e.message, true); }
  finally { d.disabled = false; d.textContent = "Güncellemeleri denetle"; }
  sakla("guncellemeKontrol", String(Date.now()));
  if (!s) return;
  if (s.guncel){
    $("#ayarDugme").classList.remove("yeni");
    if (!sessiz){ $("#guncellemeDurum").classList.remove("gizli"); $("#guncellemeDurum").textContent = "✅ En son sürümü kullanıyorsun."; }
  } else {
    guncellemeVar(s.yeni);
    if (sessiz) mesaj("✨ Yeni sürüm var: ⚙️ → Şimdi güncelle");
  }
}
$("#guncellemeDenetle").onclick = () => guncellemeDenetle(false);
$("#guncellemeYap").onclick = async () => {
  const d = $("#guncellemeYap"); d.disabled = true; d.textContent = "İndiriliyor…";
  const s = await dene(() => api("guncelle", {islem: "yap"}));
  if (!s){ d.disabled = false; d.textContent = "⬇️ Şimdi güncelle"; return; }
  if (s.guncel){ d.classList.add("gizli"); $("#guncellemeDurum").textContent = "✅ En son sürümü kullanıyorsun."; return; }
  d.textContent = "Yeniden başlıyor…";
  $("#guncellemeDurum").textContent = "⏳ Güncellendi, program yeniden başlıyor…";
  // Program kapanıp açılana kadar bekle, sonra sayfayı yenile
  await new Promise(r => setTimeout(r, 2500));
  for (let i = 0; i < 40; i++){
    try { const y = await fetch("/api/durum", {cache: "no-store"}); if (y.ok){ sakla("guncellendi", "1"); location.reload(); return; } } catch(e){}
    await new Promise(r => setTimeout(r, 1000));
  }
  $("#guncellemeDurum").textContent = "Program yeniden açılmadı. Termux'u açıp 'kumanda' yazın.";
};

/* ---------- ayarlar ---------- */
$("#ayarDugme").onclick = () => {
  if (!durum.eslesmis){ goster("eslesme"); return; }
  $("#ayarBilgi").textContent = `Eşleşmiş TV: ${durum.ad} (${durum.ip})`;
  surumYaz();
  goster("ayarlar");
};
$("#ayarKapat").onclick = () => goster("kumanda");
$("#yenidenEslestir").onclick = () => { goster("eslesme"); $("#altMenu").classList.add("gizli"); };
$("#eslesmeSil").onclick = async () => {
  if (!confirm("Eşleştirme silinsin mi? Tekrar kullanmak için TV'deki kodla yeniden eşleştirmeniz gerekir.")) return;
  await dene(() => api("eslesme/sil", {}), "Eşleştirme silindi");
  baslat();
};

document.addEventListener("visibilitychange", async () => {
  if (document.hidden){ ekranDurdur(); return; }
  if (!durum.eslesmis) return;
  if (fareAcik()) ekranDongusu();
  sesOku();
  const d = await api("durum").catch(() => null);
  if (d){ efektGoster(d.efekt); uykuGoster(d.uyku); }
});
baslat();
</script>
</body>
</html>
"""


# --------------------------------------------------------------------------- başlatma


# --------------------------------------------------------------------------- kendini güncelleme


def surum_bilgisi():
    with open(BU_DOSYA, "rb") as f:
        veri = f.read()
    tarih = datetime.datetime.fromtimestamp(os.path.getmtime(BU_DOSYA)).strftime("%d.%m.%Y %H:%M")
    return {"ozet": hashlib.sha256(veri).hexdigest()[:7], "tarih": tarih}


def yeni_surumu_indir():
    """Yayındaki sürümü indirir ve çalışır durumda olduğunu doğrular; (kaynak, ozet) döndürür."""
    son_hata, bozuk = None, False
    for adres in GUNCELLEME_ADRESLERI:
        istek = urllib.request.Request(adres + f"?t={int(time.time())}", headers={"Cache-Control": "no-cache"})
        try:
            with urllib.request.urlopen(istek, timeout=30) as yanit:
                veri = yanit.read(5_000_001)
        except (urllib.error.URLError, socket.timeout, OSError, ValueError) as h:
            son_hata = h
            continue
        if len(veri) > 5_000_000 or b"class PhilipsTv" not in veri or b"def main()" not in veri:
            son_hata, bozuk = ValueError("beklenmeyen dosya"), True
            continue
        try:
            compile(veri, BU_DOSYA, "exec")  # sözdizimi bozuk bir dosya asla yazılmaz
        except SyntaxError as h:
            son_hata, bozuk = h, True
            continue
        return veri, hashlib.sha256(veri).hexdigest()[:7]
    if bozuk:
        raise TvHatasi("Yayındaki sürüm hatalı görünüyor; mevcut sürüm korundu. Biraz sonra tekrar deneyin.") from son_hata
    raise TvHatasi("Güncelleme indirilemedi. Telefonun internet bağlantısını kontrol edin.") from son_hata


def yeniden_baslat():
    """Aynı ayarlarla programı yeniden başlatır (eşleşme ve kayıtlar ayrı dosyalarda, korunur)."""
    try:
        EFEKT.durdur()
        UYANIK.ayarla(False)
    finally:
        os.execv(sys.executable, [sys.executable, BU_DOSYA] + sys.argv[1:])


def termux_komutu_yaz():
    """Termux'ta her yerden 'kumanda' yazınca programın açılması için $PREFIX/bin/kumanda komutu."""
    yol = os.path.join(os.environ.get("PREFIX", "/usr"), "bin", "kumanda")
    icerik = f"#!{os.path.join(os.environ.get('PREFIX', '/usr'), 'bin', 'sh')}\n" \
             f'exec {shlex.quote(sys.executable)} {shlex.quote(BU_DOSYA)} "$@"\n'
    try:
        try:
            with open(yol, encoding="utf-8") as f:
                if f.read() == icerik:
                    return
        except OSError:
            pass
        with open(yol, "w", encoding="utf-8") as f:
            f.write(icerik)
        os.chmod(yol, 0o755)
    except OSError:
        pass


def termux_kisayolu_yaz(port):
    """Termux:Widget için ana ekran kısayolu: program kapalıysa başlatır, sonra paneli tarayıcıda açar."""
    klasor = os.path.expanduser("~/.shortcuts")
    bash = os.path.join(os.environ.get("PREFIX", "/usr"), "bin", "bash")
    url = f"http://localhost:{port}"
    icerik = (
        f"#!{bash}\n"
        "# TV Kumandası kısayolu (philips_kumanda.py tarafından oluşturuldu)\n"
        f'if curl -s -o /dev/null --max-time 1 "{url}/api/durum"; then\n'
        f'  termux-open-url "{url}"\n'
        "  exit 0\n"
        "fi\n"
        f'(sleep 2; termux-open-url "{url}") &\n'
        f"exec {shlex.quote(sys.executable)} {shlex.quote(os.path.abspath(__file__))} --port {port}\n"
    )
    yol = os.path.join(klasor, "TV Kumandası")
    try:
        os.makedirs(klasor, exist_ok=True)
        try:
            with open(yol, encoding="utf-8") as f:
                if f.read() == icerik:
                    return yol
        except OSError:
            pass
        with open(yol, "w", encoding="utf-8") as f:
            f.write(icerik)
        os.chmod(yol, 0o755)
        return yol
    except OSError:
        return None


SURUM = surum_bilgisi()


def main():
    ayristirici = argparse.ArgumentParser(description="Philips Android TV için telefon kumandası")
    ayristirici.add_argument("--port", type=int, default=8000, help="Panelin açılacağı port (varsayılan 8000)")
    secenekler = ayristirici.parse_args()

    try:
        sunucu = ThreadingHTTPServer(("0.0.0.0", secenekler.port), Isleyici)
    except OSError:
        print(f"{secenekler.port} portu kullanımda. Başka port deneyin: python3 philips_kumanda.py --port 8080")
        sys.exit(1)

    ip = yerel_ip()
    kisayol = termux_kisayolu_yaz(secenekler.port) if TERMUX else None
    if TERMUX:
        termux_komutu_yaz()
    print()
    print("  📺 Philips TV kumandası çalışıyor")
    print()
    if TERMUX:
        print(f"  Telefonun tarayıcısında açın:  http://localhost:{secenekler.port}")
        print("  Bu ekranı kapatabilirsiniz; program arka planda çalışmaya devam eder.")
        if kisayol:
            print("  Ana ekran simgesi: Termux:Widget kurup ana ekrana 'TV Kumandası' kısayolunu ekleyin.")
        if not shutil.which("adb"):
            print("  Yazı yazma ve fare için bir kez: pkg install android-tools")
    else:
        print(f"  Telefonun tarayıcısında açın:  http://{ip}:{secenekler.port}")
        print(f"  Bu cihazda açmak için:         http://localhost:{secenekler.port}")
    print()
    if DURUM.eslesmis:
        print(f"  Eşleşmiş TV: {DURUM.ad} ({DURUM.tv.ip})")
    else:
        print("  Henüz TV eşleştirilmedi; sayfayı açınca adım adım eşleştirebilirsiniz.")
    print()
    print("  Kapatmak için Ctrl+C")
    try:
        sunucu.serve_forever()
    except KeyboardInterrupt:
        print("\nKapatılıyor.")
        sunucu.server_close()
        UYANIK.ayarla(False)


if __name__ == "__main__":
    main()
