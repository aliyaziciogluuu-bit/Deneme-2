import json,subprocess,time,os,sys
API="https://api.replicate.com/v1"
def req(url,data=None):
    a=["curl","-s","-H","Content-Type: application/json"]
    if data is not None:
        open("_istek.json","w").write(json.dumps(data)); a+=["-X","POST","-d","@_istek.json"]
    return json.loads(subprocess.run(a+[url],capture_output=True,text=True).stdout)
NEG=("antlers, male deer, buck, second adult deer, two adult deer, two fawns, twins, text, subtitles, letters, watermark, logo, black bars, letterbox, music, speech, talking, cartoon, CGI look, extra legs, five legs, extra heads, deformed animal, blood, wound, injury, cut, dead animal, human face, face visible, woman looking at camera, dog, deer in background, herd, fence, wire, barbed wire, gate, objects passing through bodies, clipping")
BASE=("Real handheld vertical smartphone video, soft morning daylight, natural camera shake, real wildlife footage look. "
"The edge of a rural village garden next to a green deciduous forest; at the forest edge there is NO fence and NO wire anywhere. "
"Exactly one adult female European roe deer (the mother: small slender reddish-brown doe, black nose, big dark ears, NO antlers) and exactly one tiny spotted roe deer fawn with white spots. "
"A woman in a beige knitted cardigan and jeans is seen only from behind and her hands, never her face. ")
TEK=" In the whole frame there is exactly one adult deer and at most one fawn; no other deer or animals anywhere, the background meadow and forest are empty."
J={"k1":"ONLY ONE animal in this shot: the single mother roe deer, no fawn yet."+TEK+" From the very first frame, close-up and right next to the camera: the woman stands at her open wooden garden gate, and the mother doe is pressed against her, pushing her hip and thigh hard with its nose again and again, nuzzling her hand, pawing the ground and bleating urgently, clearly begging for help. Then the doe turns, walks a few steps toward the forest edge, stops and looks back at the woman, and the woman follows her. Camera close behind the woman's shoulder. Sound: urgent doe bleats, hoof stamps, birdsong, footsteps on grass. No music, no speech."}
J2={"k2":"Continuing the same shot at the edge of the forest, open grass, no fence, no wire, no gate."+TEK+" A narrow drainage ditch with steep brown earth banks runs along the grass; the tiny spotted fawn has fallen into it and stands at the bottom in shallow muddy water, it tries to climb the steep bank, slips and slides back down, bleating. The mother doe stands on the grass at the very edge of the ditch looking down at her fawn, ears forward, nervous. The woman kneels at the edge beside the doe and reaches down into the ditch with both arms. Solid realistic physics, nothing passes through anything. Sound: soft high fawn bleats, splashing mud, birdsong. No music, no speech.",
"k3":"Continuing the same close shot inside the muddy ditch, no fence, no wire."+TEK+" The woman's two hands (only her arms in the sweater sleeves visible, never her face) slide under the tiny spotted fawn's belly and lift it gently up and out of the muddy water onto the green grass at the top of the bank; its thin legs are muddy but unhurt. The single mother doe steps into the frame, lowers her head and licks the fawn's face and neck lovingly, and the fawn presses against her chest. Solid realistic physics, nothing passes through anything, legs stay outside each other. Very tender, calm. Sound: water dripping, soft bleats, gentle licking, birdsong. No music, no speech."}
ad=sys.argv[1]
inp={"prompt":BASE+(J.get(ad) or J2[ad]),"negative_prompt":NEG,"aspect_ratio":"9:16","resolution":"1080p","duration":8,"generate_audio":True,"seed":4519}
if ad in J2:
    import base64
    onceki={"k2":"k1.mp4","k3":"k2.mp4"}[ad]
    konum=["-sseof","-0.1"]
    if not os.path.exists(ad+"_bas.jpg"): subprocess.run(["ffmpeg","-loglevel","error","-y"]+konum+["-i",onceki,"-frames:v","1","-q:v","2",ad+"_bas.jpg"],check=True)
    inp["image"]="data:image/jpeg;base64,"+base64.b64encode(open(ad+"_bas.jpg","rb").read()).decode()
d=req(API+"/models/google/veo-3.1-fast/predictions",{"input":inp})
if False: d=req(API,{"input":{"prompt":BASE+J[ad],"negative_prompt":NEG,"aspect_ratio":"9:16","resolution":"1080p","duration":8,"generate_audio":True,"seed":3901}})
print("BASLADI",ad,d.get("id"),d.get("error") or d.get("detail"),flush=True)
while d.get("status") not in ("succeeded","failed","canceled"):
    time.sleep(10); d=req(API+"/predictions/"+d["id"])
print(d["status"],d.get("error"),flush=True)
if d["status"]=="succeeded": subprocess.run(["curl","-sL","-o",ad+".mp4",d["output"]],check=True); print("INDI",ad)
