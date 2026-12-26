import json,subprocess,time,sys
API="https://api.replicate.com/v1"
def req(url,data=None):
    a=["curl","-s","-H","Content-Type: application/json"]
    if data is not None:
        open("_istek.json","w").write(json.dumps(data)); a+=["-X","POST","-d","@_istek.json"]
    return json.loads(subprocess.run(a+[url],capture_output=True,text=True).stdout)
NEG=("text, subtitles, letters, numbers, logo, brand badge, license plate, watermark, black bars, music, speech, talking, cartoon, CGI look, "
"two kittens, second cat, adult cat, dog, extra legs, extra tail, extra heads, deformed animal, blood, wound, injury, dirt on wound, dead animal, "
"human face, face visible, fan blades spinning, belts moving, engine running, smoke, fire, wire mesh, grille, grate, objects passing through bodies, clipping")
P=("Real handheld vertical smartphone video, cold grey winter morning light, light snow falling outside, natural camera shake, real footage look. "
"Close-up looking down into the open engine bay of a parked old car; the engine is switched OFF and still. "
"Exactly ONE tiny calico kitten (white fur with orange and black patches, about five weeks old) is curled up and wedged in a narrow gap beside the engine block, "
"shivering from the cold, ears flat, softly meowing with a thin high voice, blinking at the camera. "
"Then a man's hand in a dark knitted glove slowly reaches in from the top of the frame and stops near the kitten, palm open; the kitten lifts its head, sniffs the glove and hesitates. "
"Only the hand and sleeve are visible, never a face. Solid realistic physics, the kitten stays in front of the engine parts, nothing passes through anything. "
"Sound: thin kitten meows, soft wind, faint snow, a creak of metal. No music, no speech.")
inp={"prompt":P,"negative_prompt":NEG,"aspect_ratio":"9:16","resolution":"1080p","duration":8,"generate_audio":True,"seed":6127}
d=req(API+"/models/google/veo-3.1-fast/predictions",{"input":inp})
print("BASLADI",d.get("id"),d.get("error") or d.get("detail"),flush=True)
while d.get("status") not in ("succeeded","failed","canceled"):
    time.sleep(10); d=req(API+"/predictions/"+d["id"])
print(d["status"],d.get("error"),flush=True)
if d["status"]=="succeeded": subprocess.run(["curl","-sL","-o","motor1.mp4",d["output"]],check=True); print("INDI")
