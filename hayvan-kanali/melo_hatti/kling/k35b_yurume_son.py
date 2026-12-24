# m32 yürüme + son yeniden (kanal sahibi 24.12.2026 11:33 "İlk videodaki hataları yapmayalım" = onay, ≈0,7 $).
# Başlangıç: k35_yalama son karesi, Kontext ile yelek yazısı silindi (yalama_son_temiz.jpg). footage/k35 içinde çalıştır.
import subprocess,os
src=open("../../melo_hatti/kling/k35_polis_kopek.py").read()
exec(src.split("\njson.dump(J")[0])
MAN2="the same young dark-haired police officer with no hat, dark navy jacket and a completely plain fluorescent yellow reflective vest with grey stripes and absolutely no letters or numbers on it"
J2=[("k35_yurume",f"Handheld shaky phone video. {MAN2} stands up holding {PUP} in his arms and walks along the highway shoulder beside the concrete barrier toward a tow truck with flashing amber lights; {DOG} trots happily right beside his legs wagging her tail and looking up at him. Camera follows close behind at their side. {L}","yalama_son_temiz.jpg"),
("k35_son",f"Close handheld shot at knee height next to the tow truck with amber lights blinking. {MAN2} kneels holding {PUP}; {DOG} rests her head on his knee and gazes up at him, tail wagging slowly, while he strokes her head and smiles. Close framing on the dog's face and his hands. {L}",None)]
onceki=None
for k,p,img in J2:
    if os.path.exists(k+".mp4"): onceki=k; continue
    if img is None:
        img=onceki+"_son.jpg"; subprocess.run(["ffmpeg","-loglevel","error","-y","-sseof","-0.15","-i",onceki+".mp4","-frames:v","1","-q:v","2",img])
    i=post(p,img); ok=bool(i) and bekle(i,k)
    if not ok: print("DURDU",k,flush=True); break
    onceki=k
print("BITTI KLING",flush=True)
