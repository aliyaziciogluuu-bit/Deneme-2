import json,subprocess,time,os,sys
API="https://api.replicate.com/v1"
def req(url,data=None):
    a=["curl","-s","-H","Content-Type: application/json"]
    if data is not None:
        open("_istek.json","w").write(json.dumps(data)); a+=["-X","POST","-d","@_istek.json"]
    return json.loads(subprocess.run(a+[url],capture_output=True,text=True).stdout)
NEG=("second adult swan, two adult swans, third cygnet, three cygnets, text, subtitles, letters, watermark, logo, black bars, letterbox, music, speech, talking, cartoon, CGI look, extra wings, extra heads, two heads, deformed bird, more than one adult swan, blood, wound, dead animal, human face, face visible, woman looking at camera")
BASE=("Real handheld vertical smartphone video, overcast soft daylight, natural camera shake, real wildlife footage look. "
"A narrow asphalt lakeside path with a low grey concrete wall on the right, beyond it a stony shore, reeds and a wide calm lake; trees on the left. "
"Exactly one adult white mute swan with orange beak (the mother) and exactly two tiny fluffy grey baby cygnets. "
"A woman in a light blue knitted sweater and jeans is seen only from behind and her hands, never her face. ")
J2={"kugu2":"Continuing the same shot: the woman gently scoops up both tiny grey cygnets together in her two cupped hands, holds them close to her chest and stands up; she steps carefully over the low concrete wall onto the stony pebble shore and walks slowly toward the water's edge through the reeds. The mother swan folds her wings, hops down from the wall and waddles ahead of her into the shallow water, looking back and calling. Camera follows from behind. Sound: cygnets peeping, pebbles crunching underfoot, soft swan calls. No music, no speech.",
"kugu3":"Continuing the same shot at the water's edge: the woman crouches on the pebbles and slowly lowers her cupped hands into the shallow lake water, opening them; the two tiny grey cygnets paddle out onto the water and swim straight to their mother swan waiting a little further out. The mother swan lowers her neck, touches them softly with her beak and gathers them close beside her, then the three swim away together slowly across the calm grey lake. The woman's hands stay at the bottom of the frame. Very tender, calm ending. Sound: gentle water splashes, soft happy peeping, quiet swan calls. No music, no speech."}
J2["kugu4"]="Continuing the same moment, the camera slowly moves closer over the water: the one white mother swan gently lowers her long neck over her two tiny grey cygnets and tucks them close against her chest under her half-raised wing, softly touching them with her beak; the two cygnets snuggle into her white feathers and go calm. Only one adult swan in the whole scene, the lake behind is empty and calm. Very tender, slow, peaceful ending. Sound: soft lapping water, quiet contented peeping. No music, no speech."
J2["kugu5"]="Close shot on the calm lake water: exactly ONE white mother swan and exactly TWO tiny grey cygnets, no other birds anywhere. The mother swan slowly bends her long neck down and gently touches each of the two cygnets with her beak; the two cygnets press close against her white chest and stay still. Camera holds steady, very slow, tender. Sound: soft lapping water, a quiet peep. No music, no speech."
J={"kugu1":"From the very first frame: the mother swan stands on top of the low concrete wall with both huge wings spread wide, neck stretched, hissing loudly and flapping, while her two tiny grey cygnets are stranded alone on the asphalt path at the foot of the wall, peeping and unable to climb up. The camera walks forward behind the woman as she slowly approaches; she stops, crouches down low and gently stretches both open hands toward the two cygnets. Sound: loud swan hissing and wing flaps, cygnets peeping, footsteps. No music, no speech."}
ad=sys.argv[1]
inp={"prompt":BASE+(J.get(ad) or J2[ad]),"negative_prompt":NEG,"aspect_ratio":"9:16","resolution":"1080p","duration":8,"generate_audio":True,"seed":3901}
if ad=="kugu5": inp.update(duration=4,seed=5517)
if ad in J2:
    import base64
    onceki={"kugu2":"kugu1.mp4","kugu3":"kugu2.mp4","kugu4":"kugu3.mp4","kugu5":"kugu4.mp4"}[ad]
    konum=["-ss","4.0"] if ad=="kugu4" else ["-ss","1.0"] if ad=="kugu5" else ["-sseof","-0.1"]
    subprocess.run(["ffmpeg","-loglevel","error","-y"]+konum+["-i",onceki,"-frames:v","1","-q:v","2",ad+"_bas.jpg"],check=True)
    inp["image"]="data:image/jpeg;base64,"+base64.b64encode(open(ad+"_bas.jpg","rb").read()).decode()
d=req(API+"/models/google/veo-3.1-fast/predictions",{"input":inp})
if False: d=req(API,{"input":{"prompt":BASE+J[ad],"negative_prompt":NEG,"aspect_ratio":"9:16","resolution":"1080p","duration":8,"generate_audio":True,"seed":3901}})
print("BASLADI",ad,d.get("id"),d.get("error") or d.get("detail"),flush=True)
while d.get("status") not in ("succeeded","failed","canceled"):
    time.sleep(10); d=req(API+"/predictions/"+d["id"])
print(d["status"],d.get("error"),flush=True)
if d["status"]=="succeeded": subprocess.run(["curl","-sL","-o",ad+".mp4",d["output"]],check=True); print("INDI",ad)
