# m31: 1–4. kliplerde dikenli sırt tüyünü düzelt (kanal sahibi 23.12.2026 23:18 "diken tüyleri düzelt").
# Yöntem: her klibin ilk karesi Flux Kontext ile düzeltilir (yumuşak, ıslak, topaklı tüy) → aynı k33 tarifiyle Kling image-to-video.
# footage/k33 içinde çalıştır. Çıktı: k34_<ad>.mp4
import json,subprocess,base64,time,os
src=open("../../melo_hatti/kling/k33_rakun_tam.py").read()
ns={}; exec(src.split("\njson.dump(J")[0],ns)
J=dict(ns["J"])
NEG_EK="spiky fur, spikes on back, porcupine, hedgehog, bristles, "
def kontext(giris,cikis):
    img="data:image/jpeg;base64,"+base64.b64encode(open(giris,"rb").read()).decode()
    inp={"prompt":"Keep everything exactly the same (camera, framing, rescuer, gloves, babies, floodwater, pose). Only change the mother raccoon's back and body fur: make it soft, wet, flattened and clumped together in a few wet strands like a real soaked raccoon, no spikes, no bristles. Realistic amateur phone photo.","input_image":img,"aspect_ratio":"match_input_image","output_format":"jpg"}
    d=json.loads(subprocess.run(["curl","-s","-X","POST","https://api.replicate.com/v1/models/black-forest-labs/flux-kontext-pro/predictions","-H","Content-Type: application/json","-H","Prefer: wait","-d","@-"],input=json.dumps({"input":inp}),capture_output=True,text=True).stdout)
    if "id" not in d: print("KONTEXT YANIT",str(d)[:300],flush=True); return False
    for _ in range(40):
        if d.get("status") in("succeeded","failed","canceled"): break
        time.sleep(4); d=json.loads(subprocess.run(["curl","-s","https://api.replicate.com/v1/predictions/"+d["id"]],capture_output=True,text=True).stdout)
    if d.get("status")!="succeeded": print("KONTEXT HATA",giris,d.get("error"),flush=True); return False
    o=d["output"]; o=o[0] if isinstance(o,list) else o
    subprocess.run(["curl","-sL","-o",cikis,o]); print("KONTEXT OK",cikis,flush=True); return True
ns["NEG"]=NEG_EK+ns["NEG"]
for ad in ["tavan","ilk","ikinci","yumusama"]:
    k="k34_"+ad
    if os.path.exists(k+".mp4"): continue
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i","k33_"+ad+".mp4","-frames:v","1","-q:v","2",k+"_ilk.jpg"])
    if not kontext(k+"_ilk.jpg",k+"_duz.jpg"): continue
    p=J["k33_"+ad].replace(ns["MOM"],ns["MOM"]+", soft wet clumped fur with no spikes")
    i=ns["post"](p,k+"_duz.jpg")
    if i: ns["bekle"](i,k)
print("BITTI",flush=True)
