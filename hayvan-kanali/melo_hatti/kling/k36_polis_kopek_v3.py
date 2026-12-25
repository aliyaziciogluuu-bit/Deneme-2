# m32 v3 (kanal sahibi 24.12.2026 12:16 "1. 2. 3 düzelt" ≈2,5 $): 1) net yüz yalama zirvesi, 2) zayıf aç emziren anne,
# 3) minik yavru. Açılış: acilis_secilen.jpg (Kontext ile zayıf anne + küçük yavru). Zincirli i2v. footage/k35/v3 içinde çalıştır.
import subprocess,os
src=open("../../../melo_hatti/kling/k35_polis_kopek.py").read()
exec(src.split("\nJ=[")[0])
exec("def post"+src.split("\ndef post")[1].split("\njson.dump(J")[0])
DOG="the same very thin starving tan mother street dog with visible ribs, dull dusty short coat, lean ordinary mixed breed"
PUP="the same tiny white newborn puppy, small enough to fit in one palm"
MAN="the same young dark-haired police officer with no hat, dark navy jacket and a completely plain fluorescent yellow reflective vest with grey stripes and absolutely no letters or numbers on it"
NEG=NEG+", fat dog, muscular dog, large puppy, letters on vest, pink fur, red fur, wound"
J=[("k36_hirlama",f"Handheld shaky phone video continuing this exact scene. {DOG} snaps and snarls furiously at the hand of {MAN} as he slowly reaches toward {PUP}; he flinches back, then holds his palm still and low. Cars and a truck speed past in the blurred background, wind moving the fur. {L}"),
("k36_dokunma",f"Close handheld shot on the highway shoulder, cars rushing past behind. {MAN} keeps his open hand still; {DOG} stops snarling, sniffs his fingers nervously, and he gently strokes the top of her head while {PUP} trembles at her feet. {L}"),
("k36_yavru",f"Close handheld shot. {MAN} slowly scoops {PUP} up in one hand and cradles it against his yellow vest with both hands. {DOG} watches with worried eyes, then steps closer to him. Traffic passes behind. {L}"),
("k36_yalama",f"Close handheld side shot. {MAN} kneels holding {PUP} against his chest; {DOG} rises up, puts her front paws on his knee and clearly licks his cheek and chin again and again with her tongue, tail wagging hard. He squeezes his eyes shut and laughs softly, tears of joy. {L}"),
("k36_sarilma",f"Close handheld front shot. {MAN} kneels holding {PUP} and wraps his other arm around {DOG}; she presses her head against his neck, eyes closed, calm and safe. He rests his cheek on her head. Blurred traffic behind. {L}"),
("k36_yurume",f"Handheld shot following from behind at their side. {MAN} walks along the highway shoulder carrying {PUP} toward a tow truck with flashing amber lights; {DOG} trots right beside his legs wagging her tail, looking up at him. {L}")]
onceki=None
for k,p in J:
    if not os.path.exists(k+".mp4"):
        if onceki is None: img="acilis_secilen.jpg"
        else:
            img=onceki+"_son.jpg"; subprocess.run(["ffmpeg","-loglevel","error","-y","-sseof","-0.15","-i",onceki+".mp4","-frames:v","1","-q:v","2",img])
        i=post(p,img); ok=bool(i) and bekle(i,k)
        if not ok: print("DURDU",k,flush=True); break
    onceki=k
print("BITTI KLING",flush=True)
