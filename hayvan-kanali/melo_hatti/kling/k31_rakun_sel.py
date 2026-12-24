# m31 sel + anne rakun (viral -8PQA4bysAo formülü). 6 Kling klibi, kanal sahibi onayı 23.12.2026 21:47 (≈2,1 $).
# Kling eklentisi (CUTS) uygulandı: C) 6 vuruşluk storyboard, karakterler ilk klipte tanıtılır;
# U) her klipte tek net hareket, yazı yok; T) kimlik kilidi: 2–6. klipler bir önceki klibin son karesinden
# image-to-video (start_image); S) eller/su/kalabalık doğrulanır (kalabalık yok, en fazla 1 insan).
# Kanal kuralı: ilk kare hareket + tehlike; olay 3. sn'de başlar; tek kahraman (aynı rakun ailesi, aynı kurtarıcı).
# footage/k31 içinde çalıştır.
import json,subprocess,time,os,base64
NEG="extra legs, extra tails, extra heads, extra fingers, merged animals, deformed paws, deformed hands, morphing, raccoon changing size or markings, more than three babies, crowd, other people, text, letters, signs, logos, watermark, cartoon, plastic fur, blood, injury, dead animal"
MOM="one adult mother raccoon with a classic black eye mask, grey-brown wet fur and a thick black-ringed tail"
BABY="three tiny fluffy baby raccoons with little black eye masks"
MAN="one rescuer in a yellow safety helmet, orange high-visibility rescue jacket, red life vest and black waterproof gloves"
L="Overcast rainy daylight, light rain falling, realistic wet fur, handheld news-style smartphone footage, 9:16 vertical."
J=[
("k31_tavan",f"A flooded residential street with fast brown floodwater. The roof of a submerged white car sticks out of the water. On the car roof {MOM} crouches protectively over {BABY}, hissing with mouth open, teeth showing. From the right edge {MAN} paddles closer in a small orange inflatable rescue boat, seen from behind and the side. Water swirls around the car. Camera at water level, fixed. {L}"),
("k31_ilk",f"Close shot over the edge of the orange rescue boat. {MAN} slowly reaches his gloved hands toward the car roof. {MOM} hisses and bares her teeth, but he gently lifts one of the {BABY} with both hands and pulls it toward himself. Camera fixed close to the car roof. {L}"),
("k31_ikinci",f"{MAN} places the baby raccoon in a dry grey blanket inside the orange rescue boat, then reaches back and gently lifts a second baby raccoon from the car roof. {MOM} watches every move, ears back, tense, mouth open. Camera fixed. {L}"),
("k31_yumusama",f"Close shot of {MOM} on the car roof next to the last tiny baby raccoon. Her ears slowly come forward, she closes her mouth, stops hissing and looks toward the rescue boat where her babies are wrapped in a blanket. Calm, quiet moment, rain falling. Camera fixed, slow gentle push-in. {L}"),
("k31_gecis",f"{MOM} picks up the last tiny baby raccoon gently by the scruff in her mouth and carefully steps from the car roof into the orange rescue boat by herself, walking to her other babies in the grey blanket. {MAN} holds still with open hands. Camera fixed. {L}"),
("k31_sarilma",f"Inside the orange rescue boat, {MAN} gently hugs the grey blanket holding {MOM} and her {BABY} against his chest. He looks down at them and smiles warmly with relief, rain on his helmet, flooded houses blurred behind. The mother raccoon rests her head on his arm. Camera fixed, medium close-up, slow push-in. {L}"),
]
def post(p,img=None):
    inp={"prompt":p,"negative_prompt":NEG,"duration":5,"aspect_ratio":"9:16"}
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
