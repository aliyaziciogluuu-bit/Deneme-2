# m32 otoyolda anne köpek + polis (viral WCgkgq-tjCg 1,8 Mn birebir yapısı). Kanal sahibi onayı 24.12.2026 10:23
# 24.12.2026 11:10 2. tur (kanal sahibi "Eksiksiz aynı yapalım, açılışı güçlü olacak"): 1. klip Flux 1.1 pro + Kontext açılış karesinden (acilis_secilen.jpg), hepsi zincirli.
# ("Evet polis köpeği üret … her şey birebir, bu sefer açılışı da düzeltelim, karşılaştırma tekniğiyle"). ≈6×0,35 $.
# Orijinal: tam ekran 9:16 el kamerası, otoyol beton bariyeri, kahverengi anne köpek + beyaz tüylü yavru, reflektif yelekli polis.
# m31 dersi (açılış): 0. karede hareket + tehlike (yanından geçen kamyon, anne hamle yapar), insan–hayvan teması kadrajda,
# tam ekran, kameraya poz yok. Kling CUTS: tek hareket/klip, kimlik kilidi önceki klibin son karesi (start_image).
# Gerçek kurum taklidi yok: yelekte yazı/arma yok. footage/k35 içinde çalıştır.
import json,subprocess,time,os,base64
NEG="text, letters, words, logo, badge text, police department name, watermark, cartoon, CGI, 3D render, animation, plastic look, oversaturated, cinematic color grading, slow motion, extra legs, extra tails, extra heads, extra fingers, deformed paws, deformed hands, merged animals, dog changing color, puppy changing color, more than one puppy, crowd, other people, blood, injury, dead animal, aggressive biting of the man"
DOG="the same lean tan short-haired mixed-breed mother street dog, thin, ordinary, not muscular"
PUP="the same fluffy white puppy"
MAN="the same young dark-haired police officer with no hat, dark navy jacket and fluorescent yellow reflective vest"
L="Authentic vertical smartphone footage filmed by a bystander, handheld and slightly shaky, natural overcast daylight, muted real colors, light compression grain, looks like a real viral news clip, documentary realism."
J=[
("k35_hirlama",f"Handheld shaky phone video continuing this exact scene. {DOG} snaps and snarls furiously at the hand of {MAN} as he reaches toward {PUP}; he flinches back, then holds his palm still. Cars and a truck speed past in the blurred background, wind moving the fur. Keep the same people, dogs and framing. {L}"),
("k35_dokunma",f"Close handheld shot on the highway shoulder by the concrete barrier, cars rushing past behind. {MAN} crouches and holds his open hand still; {DOG} stops snarling, sniffs his fingers, and he gently strokes the top of her head while {PUP} huddles against her legs. {L}"),
("k35_yavru",f"Close handheld shot on the highway shoulder by the concrete barrier. {MAN} slowly scoops {PUP} up with both hands and holds it against his yellow vest. {DOG} watches tensely, then steps closer to him, ears back. Traffic passes behind. {L}"),
("k35_yalama",f"Close handheld side shot on the highway shoulder. {MAN} kneels holding {PUP} against his chest; {DOG} rises up and licks his cheek again and again, her tail wagging. He closes his eyes and smiles. {L}"),
("k35_yurume",f"Handheld shot from behind on the highway shoulder beside the concrete barrier. {MAN} walks away carrying {PUP} in his arms toward a parked tow truck with flashing amber lights; {DOG} trots right beside his legs wagging her tail, looking up at him. {L}"),
("k35_son",f"Close handheld shot next to the tow truck with amber lights blinking. {MAN} kneels holding {PUP}; {DOG} rests her head on his knee and gazes up at him calmly while he strokes her. He smiles with relief. {L}"),
]
def post(p,img=None):
    inp={"prompt":p,"negative_prompt":NEG,"duration":5,"aspect_ratio":"9:16"}
    if img: inp["start_image"]="data:image/jpeg;base64,"+base64.b64encode(open(img,"rb").read()).decode()
    for _ in range(8):
        r=subprocess.run(["curl","-s","-X","POST","https://api.replicate.com/v1/models/kwaivgi/kling-v2.5-turbo-pro/predictions","-H","Content-Type: application/json","-d","@-"],input=json.dumps({"input":inp}),capture_output=True,text=True)
        d=json.loads(r.stdout)
        if d.get("id"): print("BASLADI",d["id"],flush=True); return d["id"]
        print("YANIT",r.stdout[:300],flush=True); time.sleep(20)
def bekle(i,k):
    for _ in range(80):
        time.sleep(15)
        d=json.loads(subprocess.run(["curl","-s","https://api.replicate.com/v1/predictions/"+i],capture_output=True,text=True).stdout)
        if d["status"]=="succeeded":
            subprocess.run(["curl","-sL","-o",k+".mp4",d["output"]]); print("INDI",k,flush=True); return True
        if d["status"] in("failed","canceled"): print("HATA",k,d.get("error"),flush=True); return False
    return False
json.dump(J,open("istekler.json","w"),ensure_ascii=False,indent=1)
onceki=None
for k,p in J:
    if not os.path.exists(k+".mp4"):
        img=None
        if k=="k35_hirlama": img="acilis_secilen.jpg"
        elif onceki:
            img=onceki+"_son.jpg"
            subprocess.run(["ffmpeg","-loglevel","error","-y","-sseof","-0.15","-i",onceki+".mp4","-frames:v","1","-q:v","2",img])
        i=post(p,img); ok=bool(i) and bekle(i,k)
        if not ok and img:
            i=post(p,None); ok=bool(i) and bekle(i,k)
        if not ok: print("DURDU",k,flush=True); break
    onceki=k
print("BITTI KLING",flush=True)
