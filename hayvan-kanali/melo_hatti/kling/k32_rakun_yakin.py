# m31 v2 YAKIN ÇEKİM + GERÇEKÇİ (kanal sahibi 23.12.2026 22:08: 'yakın çekimle yeniden üret, bizde yapay olduğu çok belli'). Orijinal gibi 16:9 el kamerası, dikeyde siyah bant + üst yazı.
# m31 sel + anne rakun (viral -8PQA4bysAo formülü). 6 Kling klibi, kanal sahibi onayı 23.12.2026 21:47 (≈2,1 $).
# Kling eklentisi (CUTS) uygulandı: C) 6 vuruşluk storyboard, karakterler ilk klipte tanıtılır;
# U) her klipte tek net hareket, yazı yok; T) kimlik kilidi: 2–6. klipler bir önceki klibin son karesinden
# image-to-video (start_image); S) eller/su/kalabalık doğrulanır (kalabalık yok, en fazla 1 insan).
# Kanal kuralı: ilk kare hareket + tehlike; olay 3. sn'de başlar; tek kahraman (aynı rakun ailesi, aynı kurtarıcı).
# footage/k31 içinde çalıştır.
import json,subprocess,time,os,base64
NEG="CGI, 3D render, animation, video game, hyperrealistic, oversharpened, spiky fur, porcupine-like fur, plastic look, perfect studio lighting, oversaturated colors, cinematic color grading, slow motion, extra legs, extra tails, extra heads, extra fingers, merged animals, deformed paws, deformed hands, morphing, raccoon changing size or markings, more than three babies, crowd, other people, text, letters, signs, logos, watermark, cartoon, plastic fur, blood, injury, dead animal"
MOM="one real wild adult mother raccoon, soft dense matted wet grey fur, black eye mask, small rounded ears"
BABY="three tiny real baby raccoon kits with soft damp fuzzy fur"
MAN="a rescuer in a plain yellow helmet and plain yellow rain jacket with black rubber gloves"
L="Authentic amateur bodycam smartphone footage, handheld and shaky, slightly soft focus, flat dull overcast light, muted natural colors, raindrops on the lens, compression grain, looks like a real news clip, documentary realism."
J=[
("k32_tavan",f"Very close handheld shot over the shoulder of {MAN} in brown floodwater. Right in front of the camera, on the roof of a submerged car, {MOM} crouches over {BABY}, hissing at the camera with mouth open, small teeth showing, fur soaked. Murky water rushes past the car roof. {L}"),
("k32_ilk",f"Very close handheld shot. Gloved hands of {MAN} slowly reach in toward {MOM}. She hisses and leans over her babies, then he gently scoops one tiny baby raccoon from under her with both gloved hands. The raccoon fills most of the frame. {L}"),
("k32_ikinci",f"Very close handheld shot. Gloved hands hold a tiny wet baby raccoon close to the camera, then lower it onto an orange life vest. In the background {MOM} on the car roof watches, mouth open, tense. {L}"),
("k32_yumusama",f"Extreme close-up handheld shot of the face of {MOM} on the wet car roof, rain on her fur. She stops hissing, closes her mouth and looks calmly toward the camera, ears coming forward, breathing. One tiny baby raccoon under her chin. {L}"),
("k32_gecis",f"Very close handheld shot. {MOM} gently carries her last tiny baby in her mouth, the way a mother cat carries a kitten, and calmly climbs from the car roof onto the orange inflatable edge of the rescue boat right next to the camera, toward the gloved hands. {L}"),
("k32_sarilma",f"Close handheld shot. {MAN} holds {MOM} and her babies against his yellow jacket in a dry grey blanket, the mother raccoon calmly resting her head on his arm. He looks down at them and smiles with relief, floodwater behind. {L}"),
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
        if not i or not bekle(i,k): break
    onceki=k
print("BITTI KLING",flush=True)
