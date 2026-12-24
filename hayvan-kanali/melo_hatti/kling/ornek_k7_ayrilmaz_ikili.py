import json,subprocess,time,sys,os
NEG="blood, wound, injury, text, letters, watermark, logo, cartoon, CGI look, 3d render, plastic fur, extra legs, extra heads, extra tails, deformed anatomy, morphing, duplicate animals"
R="Shot on a smartphone, natural evening light, realistic natural fur detail, natural slow animal movement, photorealistic home video, slight handheld shake, shallow depth of field."
DOG="a large gentle golden retriever with a soft light-golden coat and a plain red collar"
CAT="a tiny grey tabby kitten with white paws, only a few weeks old"
J={
"k7_yalniz":(f"Low camera at ground level on the wooden porch of a village house at dusk, cold blue light, light snow falling. {CAT} sits alone on a worn doormat in front of a closed wooden door, small body trembling from the cold, snowflakes on its fur, looking around lost and meowing softly with big sad eyes. Kitten's face fills much of the frame. "+R, NEG+", humans, other cats, dogs"),
"k7_koklama":(f"Same snowy wooden porch at dusk, light snow falling, low camera. {DOG} walks slowly into frame and carefully lowers its big head toward {CAT} sitting on the doormat. The kitten freezes for a moment, then stretches its tiny nose up and touches the dog's nose. "+R, NEG+", humans, other cats, other dogs"),
"k7_yalama":(f"Same wooden porch at dusk, close shot. {DOG} lies down on the doormat and very gently licks the head of {CAT} nestled against its chest; the kitten slowly closes its eyes and leans into the dog. "+R, NEG+", humans, other cats, other dogs"),
"k7_uyku":(f"Same wooden porch, soft warm light from a window. {DOG} lies curled on the doormat with its chin resting protectively beside {CAT}, which is sleeping snuggled between the dog's front paws; both breathe slowly, the dog blinks calmly. "+R, NEG+", humans, other cats, other dogs"),
}
json.dump({k:v[0] for k,v in J.items()},open("istekler.json","w"),ensure_ascii=False,indent=1)
ids={}
for k,(p,n) in J.items():
    if os.path.exists(k+".mp4"): continue
    body=json.dumps({"input":{"prompt":p,"negative_prompt":n,"duration":5,"aspect_ratio":"9:16"}})
    r=subprocess.run(["curl","-s","-X","POST","https://api.replicate.com/v1/models/kwaivgi/kling-v2.5-turbo-pro/predictions","-H","Content-Type: application/json","-d",body],capture_output=True,text=True)
    d=json.loads(r.stdout); ids[k]=d.get("id"); print(k,d.get("id"),d.get("status"),d.get("error") or d.get("detail"),flush=True)
    open("_"+k+"_tahmin.txt","w").write(r.stdout)
for _ in range(120):
    kalan=[k for k in ids if ids[k] and not os.path.exists(k+".mp4")]
    if not kalan: break
    time.sleep(20)
    for k in kalan:
        r=subprocess.run(["curl","-s","https://api.replicate.com/v1/predictions/"+ids[k]],capture_output=True,text=True)
        d=json.loads(r.stdout); open("_"+k+"_durum.txt","w").write(r.stdout)
        if d["status"]=="succeeded":
            subprocess.run(["curl","-sL","-o",k+".mp4",d["output"]]); print("INDI",k,flush=True)
        elif d["status"] in("failed","canceled"):
            print("HATA",k,d.get("error"),flush=True); ids[k]=None
print("BITTI KLING",flush=True)
