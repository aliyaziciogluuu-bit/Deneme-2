# m31 v3 (kanal sahibi 23.12.2026 22:42 'aynı olsun, eksikleri tamamla'): koyu gri sırılsıklam tüy, arkada akan sel suyu her karede, eldiven rakuna dokunuyor. Geçiş klibi k32_gecis korunur.
# m31 v2 YAKIN ÇEKİM + GERÇEKÇİ (kanal sahibi 23.12.2026 22:08: 'yakın çekimle yeniden üret, bizde yapay olduğu çok belli'). Orijinal gibi 16:9 el kamerası, dikeyde siyah bant + üst yazı.
# m31 sel + anne rakun (viral -8PQA4bysAo formülü). 6 Kling klibi, kanal sahibi onayı 23.12.2026 21:47 (≈2,1 $).
# Kling eklentisi (CUTS) uygulandı: C) 6 vuruşluk storyboard, karakterler ilk klipte tanıtılır;
# U) her klipte tek net hareket, yazı yok; T) kimlik kilidi: 2–6. klipler bir önceki klibin son karesinden
# image-to-video (start_image); S) eller/su/kalabalık doğrulanır (kalabalık yok, en fazla 1 insan).
# Kanal kuralı: ilk kare hareket + tehlike; olay 3. sn'de başlar; tek kahraman (aynı rakun ailesi, aynı kurtarıcı).
# footage/k31 içinde çalıştır.
import json,subprocess,time,os,base64
NEG="brown fur, fluffy dry fur, clean fur, cute cartoon face, perfectly groomed, CGI, 3D render, animation, video game, hyperrealistic, oversharpened, spiky fur, porcupine-like fur, plastic look, perfect studio lighting, oversaturated colors, cinematic color grading, slow motion, extra legs, extra tails, extra heads, extra fingers, merged animals, deformed paws, deformed hands, morphing, raccoon changing size or markings, more than three babies, crowd, other people, text, letters, signs, logos, watermark, cartoon, plastic fur, blood, injury, dead animal"
MOM="one real wild adult mother raccoon, completely soaked dark grey fur flattened and clumped by water, dirty and scruffy, not fluffy, not brown, black eye mask"
BABY="three tiny real baby raccoon kits, soaked dark grey fur, shivering"
MAN="a rescuer in a plain yellow helmet and plain yellow rain jacket with black rubber gloves"
L="Authentic amateur bodycam smartphone footage, handheld and shaky, slightly soft focus, flat dull overcast light, muted natural colors, raindrops on the lens, compression grain, looks like a real news clip, documentary realism."
J=[
("k33_tavan",f"Very close handheld shot over the shoulder of {MAN}, his yellow sleeve in the left of the frame. Just in front of the camera, on the barely submerged roof of a car, {MOM} crouches over {BABY} and hisses at the camera with mouth open. Fast muddy brown floodwater rushes past right behind them filling the background, small waves splashing onto the roof. {L}"),
("k33_ilk",f"Very close handheld shot over the shoulder of {MAN}. His black rubber gloves touch {MOM} gently on her back, she hisses and leans over her babies, then he slides one glove under her and scoops one tiny baby raccoon. Fast muddy floodwater rushes behind them. {L}"),
("k33_ikinci",f"Very close handheld shot. Black rubber gloves hold a tiny soaked baby raccoon against the yellow jacket of {MAN}, then reach back and touch a second baby on the car roof while {MOM} sniffs the glove, mouth open. Fast muddy floodwater rushes behind. {L}"),
("k33_yumusama",f"Very close handheld shot. A black rubber glove rests gently on the head of {MOM} on the wet car roof. She stops hissing, closes her eyes for a moment and leans into the glove, calm. Muddy floodwater rushes behind, rain falling. {L}"),
("k32_gecis",""),
("k33_sarilma",f"Close handheld shot. {MAN} in the rescue boat hugs {MOM} and her {BABY} against his yellow jacket, his gloves wrapped around them, the soaked mother raccoon resting her head on his arm. He looks down and smiles with relief, muddy floodwater rushing behind. {L}"),
]
def post(p,img=None):
    inp={"prompt":p,"negative_prompt":NEG,"duration":5,"aspect_ratio":"16:9"}
    if img: inp["start_image"]="data:image/jpeg;base64,"+base64.b64encode(open(img,"rb").read()).decode()
    r=subprocess.run(["curl","-s","-X","POST","https://api.replicate.com/v1/models/kwaivgi/kling-v2.5-turbo-pro/predictions","-H","Content-Type: application/json","-d","@-"],input=json.dumps({"input":inp}),capture_output=True,text=True)
    d=json.loads(r.stdout); print("BASLADI",d.get("id"),d.get("status"),d.get("error") or d.get("detail"),flush=True); return d.get("id")
def bekle(i,k):
    for _ in range(60):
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
        if onceki:
            img=onceki+"_son.jpg"
            subprocess.run(["ffmpeg","-loglevel","error","-y","-sseof","-0.15","-i",onceki+".mp4","-frames:v","1","-q:v","2",img])
        i=post(p,img)
        ok=bool(i) and bekle(i,k)
        if not ok and img:
            i=post(p,None); ok=bool(i) and bekle(i,k)
        if not ok: break
    onceki=k
print("BITTI KLING",flush=True)
