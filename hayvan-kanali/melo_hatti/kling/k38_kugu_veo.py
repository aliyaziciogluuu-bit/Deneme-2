import json,base64,subprocess,time,urllib.request,os,sys
TOK=None
API="https://api.replicate.com/v1"
def req(url,data=None):
    a=["curl","-s","-H","Content-Type: application/json"]
    if data is not None:
        open("_istek.json","w").write(json.dumps(data)); a+=["-X","POST","-d","@_istek.json"]
    return json.loads(subprocess.run(a+[url],capture_output=True,text=True).stdout)
NEG=("text, subtitles, letters, watermark, logo, black bars, letterbox, music, speech, cartoon, CGI look, extra wings, extra heads, two heads, deformed bird, blood, wound, dead animal, human face, man looking at camera")
BASE=("Real handheld vertical smartphone video at the same wooden lake dock, calm mountain lake with forested hills, soft daylight, natural camera shake, real wildlife footage look. "
"The man is seen only as his arm in a dark navy jacket and his bare hand, never his face. One adult white mute swan with orange beak (the mother) and one tiny fluffy grey baby cygnet. ")
J=[("kugu2","The man kneels on the dock and reaches his bare right hand down through the gap under the planks behind the rusty metal grate, gently slides his fingers under the tiny wet grey cygnet and slowly lifts it up out of the dark water; the cygnet kicks its little webbed feet and peeps. The mother swan hisses at the dock edge right next to his arm. Sound: water dripping, cygnet peeping, mother hissing. No music, no speech."),
("kugu3","The man carries the tiny wet grey cygnet in his open palm across the wooden dock and gently sets it down on the green grass bank by the water, then slowly pulls his hand away. The mother swan climbs out of the water onto the grass and hurries toward her baby with her neck stretched out, calling softly. Sound: soft peeping, the swan's gentle calls, footsteps on wood. No music, no speech."),
("kugu4","Close low-angle shot on the grass by the lake: the white mother swan reaches her baby, lowers her long neck over the tiny grey cygnet and wraps it under her half-open wing, nuzzling it gently with her beak; the cygnet snuggles into her feathers and goes quiet. Calm lake and mountains behind. Very tender, slow, peaceful. Sound: soft lapping water, a quiet contented peep. No music, no speech.")]
def son_kare(mp4,out,t=None):
    a=["ffmpeg","-loglevel","error","-y"]+(["-ss",str(t)] if t is not None else ["-sseof","-0.15"])+["-i",mp4,"-frames:v","1","-q:v","2",out]
    subprocess.run(a,check=True)
onceki="kugu1.mp4"; t0=4.0
for ad,p in J:
    if os.path.exists(ad+".mp4"): onceki=ad+".mp4"; t0=None; continue
    img=onceki.replace(".mp4","_kare.jpg"); son_kare(onceki,img,t0)
    uri="data:image/jpeg;base64,"+base64.b64encode(open(img,"rb").read()).decode()
    for dene in range(3):
        d=req(API+"/models/google/veo-3.1-fast/predictions",{"input":{"prompt":BASE+p,"negative_prompt":NEG,"image":uri,"aspect_ratio":"9:16","resolution":"1080p","duration":8,"generate_audio":True,"seed":7101}})
        print("BASLADI",ad,d.get("id"),flush=True)
        while d.get("status") not in ("succeeded","failed","canceled"):
            time.sleep(10); d=req(API+"/predictions/"+d["id"])
        if d["status"]=="succeeded": break
        print("HATA",ad,d.get("error"),flush=True)
    subprocess.run(["curl","-sL","-o",ad+".mp4",d["output"]],check=True); print("INDI",ad,flush=True)
    onceki=ad+".mp4"; t0=None
print("BITTI VEO",flush=True)
