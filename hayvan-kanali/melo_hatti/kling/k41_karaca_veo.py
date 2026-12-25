import json,subprocess,time,os,sys
API="https://api.replicate.com/v1"
def req(url,data=None):
    a=["curl","-s","-H","Content-Type: application/json"]
    if data is not None:
        open("_istek.json","w").write(json.dumps(data)); a+=["-X","POST","-d","@_istek.json"]
    return json.loads(subprocess.run(a+[url],capture_output=True,text=True).stdout)
NEG=("antlers, male deer, buck, second adult deer, two adult deer, two fawns, twins, text, subtitles, letters, watermark, logo, black bars, letterbox, music, speech, talking, cartoon, CGI look, extra legs, five legs, extra heads, deformed animal, blood, wound, injury, cut, dead animal, human face, face visible, woman looking at camera, dog")
BASE=("Real handheld vertical smartphone video, soft morning daylight, natural camera shake, real wildlife footage look. "
"The edge of a rural village garden next to a green deciduous forest; an old rusty wire fence runs along the forest edge. "
"Exactly one adult female European roe deer (the mother: small slender reddish-brown doe, black nose, big dark ears, NO antlers) and exactly one tiny spotted roe deer fawn with white spots. "
"A woman in a beige knitted cardigan and jeans is seen only from behind and her hands, never her face. ")
J={"k1":"In this shot there is ONLY ONE animal in the whole frame: the single mother roe deer; no other deer anywhere, no fawn in this shot, the meadow and forest behind are empty. From the very first frame: the one mother doe stands on the grass just outside a low open wooden garden gate, very close in front of the woman, all four hooves on the ground, staring at her with ears forward, stamping one front hoof and giving short loud bark-like alarm calls. Then the doe turns, trots a few steps toward the forest edge, stops and looks back over her shoulder at the woman. The woman steps through the gate and slowly follows. Camera behind the woman. Sound: deer barking calls, hoof stamps, birdsong, footsteps on grass. No music, no speech."}
J2={"k2":"Continuing the same shot at the forest edge: in the long grass by the old rusty wire fence, the tiny spotted fawn is stuck, one thin hind leg tangled in a loop of loose wire, it pulls and cries softly but cannot get free. The mother doe stands a few steps away watching, ears forward, nervous. The woman crouches down slowly and gently stretches both open hands toward the fawn. No blood, no wound. Sound: soft high fawn bleats, rustling grass, wire rattling. No music, no speech.",
"k3":"Continuing the same shot: the woman's hands carefully loosen and open the wire loop and gently slide the fawn's thin leg free; the leg is clean and unhurt. The tiny spotted fawn stands up wobbly and stumbles straight to its mother; the mother doe lowers her head and licks the fawn's face and neck lovingly, the fawn presses against her. The woman's hands stay at the bottom of the frame. Very tender, calm. Sound: soft bleats, gentle licking, birdsong. No music, no speech."}
ad=sys.argv[1]
inp={"prompt":BASE+(J.get(ad) or J2[ad]),"negative_prompt":NEG,"aspect_ratio":"9:16","resolution":"1080p","duration":8,"generate_audio":True,"seed":4177}
if ad in J2:
    import base64
    onceki={"k2":"k1.mp4","k3":"k2.mp4"}[ad]
    konum=["-sseof","-0.1"]
    subprocess.run(["ffmpeg","-loglevel","error","-y"]+konum+["-i",onceki,"-frames:v","1","-q:v","2",ad+"_bas.jpg"],check=True)
    inp["image"]="data:image/jpeg;base64,"+base64.b64encode(open(ad+"_bas.jpg","rb").read()).decode()
d=req(API+"/models/google/veo-3.1-fast/predictions",{"input":inp})
if False: d=req(API,{"input":{"prompt":BASE+J[ad],"negative_prompt":NEG,"aspect_ratio":"9:16","resolution":"1080p","duration":8,"generate_audio":True,"seed":3901}})
print("BASLADI",ad,d.get("id"),d.get("error") or d.get("detail"),flush=True)
while d.get("status") not in ("succeeded","failed","canceled"):
    time.sleep(10); d=req(API+"/predictions/"+d["id"])
print(d["status"],d.get("error"),flush=True)
if d["status"]=="succeeded": subprocess.run(["curl","-sL","-o",ad+".mp4",d["output"]],check=True); print("INDI",ad)
