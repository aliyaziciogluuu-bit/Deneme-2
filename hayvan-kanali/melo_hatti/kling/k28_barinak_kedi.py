# m28 barınak kedisi: 5 Kling klibi (kanal sahibi onayı 23.12.2026 10:00). footage/k28 içinde çalıştır.
import json,subprocess,time,os
NEG="extra legs, extra tails, extra heads, merged bodies, deformed paws, morphing, cat changing color or markings, humans, hands, people, text, letters, signs, watermark, logo, cartoon, plastic fur, oversaturated colors, blood"
CAT="an old thin ginger tabby cat with a white chest, white front paws, a small notch in its left ear tip and greying whiskers"
L="Soft natural daylight, realistic fur detail, smartphone home video, shallow depth of field."
J={
"k28_kafes":f"{CAT} sits alone at the back of a plain grey metal-bar shelter kennel on a thin blanket, shoulders hunched, ears slightly back, slowly blinking tired eyes toward the camera. Blurred empty kennels behind. Camera fixed at cat eye level. Ends on the cat lowering its head onto its paws. {L}",
"k28_pati":f"Close shot through grey metal kennel bars. {CAT} stands up, walks slowly to the front and pushes one white front paw gently out between the bars toward the camera, paw softly opening and curling, eyes looking straight into the lens. Camera fixed. Ends on the paw resting outside the bars. {L}",
"k28_kapi":f"{CAT} sits inside a grey metal-bar shelter kennel as the kennel door swings slowly open by itself. The cat hesitates, sniffs the air at the doorway, then steps carefully out onto the clean floor, tail rising upright. Camera low and fixed. Ends on the cat standing outside the open kennel, tail up. {L}",
"k28_ev":f"Warm cozy living room with a wooden floor, a soft beige rug and a round grey cat bed near a big window. {CAT} walks slowly across the rug, sniffs the edge of the cat bed, then climbs in and turns around once. Camera fixed at floor level. Ends on the cat settling into the bed. {L}",
"k28_gunes":f"Close shot of {CAT} curled up asleep in a round grey cat bed in a warm patch of sunlight by a window, chest rising slowly, one white paw over its nose, whiskers twitching softly, ears relaxed. Camera fixed, slow gentle push-in. Ends on the sleeping cat's peaceful face in the sun. {L}",
}
json.dump(J,open("istekler.json","w"),ensure_ascii=False,indent=1)
ids={}
for k,p in J.items():
    if os.path.exists(k+".mp4"): continue
    body=json.dumps({"input":{"prompt":p,"negative_prompt":NEG,"duration":5,"aspect_ratio":"9:16"}})
    r=subprocess.run(["curl","-s","-X","POST","https://api.replicate.com/v1/models/kwaivgi/kling-v2.5-turbo-pro/predictions","-H","Content-Type: application/json","-d",body],capture_output=True,text=True)
    d=json.loads(r.stdout); ids[k]=d.get("id"); print(k,d.get("id"),d.get("status"),d.get("error") or d.get("detail"),flush=True)
for _ in range(120):
    kalan=[k for k in ids if ids[k] and not os.path.exists(k+".mp4")]
    if not kalan: break
    time.sleep(20)
    for k in kalan:
        d=json.loads(subprocess.run(["curl","-s","https://api.replicate.com/v1/predictions/"+ids[k]],capture_output=True,text=True).stdout)
        if d["status"]=="succeeded":
            subprocess.run(["curl","-sL","-o",k+".mp4",d["output"]]); print("INDI",k,flush=True)
        elif d["status"] in("failed","canceled"):
            print("HATA",k,d.get("error"),flush=True); ids[k]=None
print("BITTI KLING",flush=True)
