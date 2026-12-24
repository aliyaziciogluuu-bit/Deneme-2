# m30 yuvadan düşen yavru baştankara: 4 Kling klibi (kanal sahibi onayı 23.12.2026 20:58, ~1,4 $). footage/k30 içinde çalıştır.
import json,subprocess,time,os
NEG0="two baby birds, duplicate bird, conjoined birds, flying baby bird, extra wings, extra legs, extra heads, two beaks, merged bodies, deformed feet, morphing, bird changing color, text, letters, signs, watermark, logo, cartoon, plastic feathers, oversaturated colors, blood, injury, dead bird"
NEG=NEG0+", humans, hands, people, faces"
BABY="a fluffy baby great tit fledgling with a pale yellow-green chest, a thin black stripe down its chest, grey-olive wings, a black-capped head with white cheeks and wide yellow gape corners at its beak"
MOM="an adult great tit with a bright yellow chest, a bold black stripe down the middle, a glossy black head and white cheeks"
L="Soft natural daylight in a green garden, realistic feather detail, smartphone home video, shallow depth of field."
J={
"k30_dusus":(f"Exactly one bird only. A small cup-shaped nest of twigs and moss in the fork of a thin tree branch, swaying in strong wind. {BABY} wobbles at the rim of the nest, a clumsy round fluffy baby with a very short stubby tail and downy fluff sticking out of its head, too young to fly. It flaps its tiny stubby wings helplessly, loses balance and slips over the edge, dropping straight down out of the bottom of the frame without flying. The nest is left empty. Leaves shaking. Camera fixed below the nest looking up. {L}",NEG),
"k30_cimde":(f"Exactly one single baby bird on the grass, no other chicks. {BABY}, one head, one body, sits alone on short green grass at the foot of a tree, feathers puffed up, trembling, beak opening as it chirps. In the background on a low branch {MOM} hops nervously back and forth, flapping its wings and calling down. Camera fixed at ground level close to the baby. {L}",NEG),
"k30_yuva":(f"Close shot of a gentle adult hand with open palm, only the hand and wrist visible, lifting {BABY} carefully up and placing it softly into a small twig-and-moss nest in the fork of a tree branch. The baby settles down inside the nest. No face visible. Camera fixed beside the nest. {L}",NEG0+", face, head of person"),
"k30_besleme":(f"Close shot of a small twig-and-moss nest on a tree branch. {BABY} sits inside with its beak wide open. {MOM} lands on the rim of the nest with a small green caterpillar in its beak and feeds it into the baby's open mouth. The baby fluffs up happily. Camera fixed at nest level, slow gentle push-in. {L}",NEG),
}
json.dump(J,open("istekler.json","w"),ensure_ascii=False,indent=1)
ids={}
for k,(p,n) in J.items():
    if os.path.exists(k+".mp4"): continue
    body=json.dumps({"input":{"prompt":p,"negative_prompt":n,"duration":5,"aspect_ratio":"9:16"}})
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
