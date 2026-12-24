import json,subprocess,time,os,sys
API="https://api.replicate.com/v1"
def req(url,data=None):
    a=["curl","-s","-H","Content-Type: application/json"]
    if data is not None:
        open("_istek.json","w").write(json.dumps(data)); a+=["-X","POST","-d","@_istek.json"]
    return json.loads(subprocess.run(a+[url],capture_output=True,text=True).stdout)
NEG=("text, subtitles, letters, watermark, logo, black bars, letterbox, music, speech, talking, cartoon, CGI look, extra wings, extra heads, two heads, deformed bird, more than one adult swan, blood, wound, dead animal, human face, face visible, woman looking at camera")
BASE=("Real handheld vertical smartphone video, overcast soft daylight, natural camera shake, real wildlife footage look. "
"A narrow asphalt lakeside path with a low grey concrete wall on the right, beyond it a stony shore, reeds and a wide calm lake; trees on the left. "
"Exactly one adult white mute swan with orange beak (the mother) and exactly two tiny fluffy grey baby cygnets. "
"A woman in a light blue knitted sweater and jeans is seen only from behind and her hands, never her face. ")
J={"kugu1":"From the very first frame: the mother swan stands on top of the low concrete wall with both huge wings spread wide, neck stretched, hissing loudly and flapping, while her two tiny grey cygnets are stranded alone on the asphalt path at the foot of the wall, peeping and unable to climb up. The camera walks forward behind the woman as she slowly approaches; she stops, crouches down low and gently stretches both open hands toward the two cygnets. Sound: loud swan hissing and wing flaps, cygnets peeping, footsteps. No music, no speech."}
ad=sys.argv[1]
d=req(API+"/models/google/veo-3.1-fast/predictions",{"input":{"prompt":BASE+J[ad],"negative_prompt":NEG,"aspect_ratio":"9:16","resolution":"1080p","duration":8,"generate_audio":True,"seed":3901}})
print("BASLADI",ad,d.get("id"),d.get("error") or d.get("detail"),flush=True)
while d.get("status") not in ("succeeded","failed","canceled"):
    time.sleep(10); d=req(API+"/predictions/"+d["id"])
print(d["status"],d.get("error"),flush=True)
if d["status"]=="succeeded": subprocess.run(["curl","-sL","-o",ad+".mp4",d["output"]],check=True); print("INDI",ad)
