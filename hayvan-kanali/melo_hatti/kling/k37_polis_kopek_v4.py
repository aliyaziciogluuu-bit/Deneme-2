# m32 v4 (kanal sahibi 24.12.2026 12:41 "Evet hepsini düzelt", ≈2,3 $): v3 içeriği + her klibin başlangıç karesi
# Kontext ile yazısız yeleğe temizlenir (zincirde yazı taşınmasın), hırlamada doğal dişler. footage/k35/v4 içinde çalıştır.
import subprocess,os,json,base64,time
src=open("../../../melo_hatti/kling/k36_polis_kopek_v3.py").read()
exec(src.split("\nonceki=None")[0])
NEG=NEG+", long fangs, monster teeth, vampire teeth, sharp oversized canines, horror, any text on clothing, words on vest, letters on back"
J[0]=("k37_hirlama",f"Handheld shaky phone video continuing this exact scene. {DOG} growls and snarls with lips pulled back showing her normal realistic dog teeth, lunging a little toward the open hand of {MAN}; he pulls his hand back slowly and holds it still, he does not touch the puppy yet. {PUP} sits at her feet. Cars and a truck speed past in the blurred background, wind moving the fur. {L}")
J=[(k.replace("k36_","k37_"),p) for k,p in J]
def temizle(src_img,dst):
    b=base64.b64encode(open(src_img,"rb").read()).decode()
    body={"input":{"prompt":"Remove all letters, words and numbers from the officer's yellow reflective vest, front and back, so it is completely plain fluorescent yellow with grey reflective stripes. Keep everything else exactly the same.","input_image":"data:image/jpeg;base64,"+b,"aspect_ratio":"match_input_image","output_format":"jpg","safety_tolerance":2}}
    for _ in range(4):
        r=subprocess.run(["curl","-s","-X","POST","https://api.replicate.com/v1/models/black-forest-labs/flux-kontext-pro/predictions","-H","Content-Type: application/json","-H","Prefer: wait","-d","@-"],input=json.dumps(body),capture_output=True,text=True)
        try: u=json.loads(r.stdout).get("output")
        except Exception: u=None
        if u: subprocess.run(["curl","-sL","-o",dst,u]); print("TEMIZ",dst,flush=True); return True
        print("KONTEXT YANIT",r.stdout[:200],flush=True); time.sleep(15)
    return False
onceki=None
for k,p in J:
    if not os.path.exists(k+".mp4"):
        if onceki is None: img="acilis_secilen.jpg"
        else:
            ham=onceki+"_son.jpg"; subprocess.run(["ffmpeg","-loglevel","error","-y","-sseof","-0.15","-i",onceki+".mp4","-frames:v","1","-q:v","2",ham])
            img=onceki+"_son_temiz.jpg"
            if not temizle(ham,img): img=ham
        i=post(p,img); ok=bool(i) and bekle(i,k)
        if not ok: print("DURDU",k,flush=True); break
    onceki=k
print("BITTI KLING",flush=True)
