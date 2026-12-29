"""Planları ses sürelerine göre keser. Kullanım: python klip_kur.py (kaynaklar footage/t12)"""
import json,pathlib,subprocess
from concurrent.futures import ThreadPoolExecutor
K=pathlib.Path(__file__).parent;T=K.parent.parent/'footage/t12';(K/'klipler').mkdir(exist_ok=True)
subprocess.run(['python3',K/'bagirsak_ciz.py',T/'on/ciz'],check=True)
r=json.load(open(K/'ses/rapor.json'))
subprocess.run(['python3',K/'dil_ciz.py',T/'on/dil'],check=True)
def H(i,p=0): return r[f'{i:03d}']['sure']+(0.3 if i==7 else 0.15)
A=1.30; V=1.62   # 1. cümlede ağza yakın kesme anı; 6. cümlede veterinere geçiş ("hemen")
B=1/30
# ad, cümle, kaynak, bas, kaynak süresi, plan süresi, kırpma, çizim(klasör,x,y). Kaynak süresi = plan süresi → gerçek hız, ara kare yok
P=[('o1',0,'y5_4k',8.77,A,A,"1450:2578:'max(0,(t-0.25)*350)':860",None),
('o1b',0,'y5_4k',1.17,H(0)-A,H(0)-A,"1050:1866:0:1060",None),
('o2',1,'y5_4k',3.60,H(1),H(1),"1700:3022:0:700",None),
('o3',2,'y5_4k',2.10,2.05,H(2),"1250:2222:0:1250",None),
('o4',3,'y5_4k',12.90,H(3),H(3),"1250:2222:'500+min(1,t/2.5)*230':1080",('dil',220,1190)),
('o5',4,'y5_4k',10.10,H(4),H(4),"1200:2133:'500+t*90':1700",('ciz',110,1190)),
('o6',5,'y5_4k',14.70,V,V,"1300:2311:'330-max(0,t-1.2)*250':850",None),
('o6b',5,'v1',6.0,H(5)-V,H(5)-V,"608:1080:525:0",None),
('o7',6,'y5_4k',17.25,2.05,H(6),"1250:2222:'300-t*100':1400",None),
('o8',7,'y5_4k',8.77-H(7),H(7),H(7),"1450:2578:'200*max(0,1-t/1.2)':860",None)]
E=0.12  # pay: hat klibi planın sonuna yetişsin
def kur(p):
    ad,_,s,a,ks,h,c,ciz=p;o=h/ks
    ara=f"setpts=PTS*{o:.5f},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir" if o>1.02 else "fps=30"
    vf=f"crop={c},scale=1080:1920,{ara},setsar=1,tpad=stop_mode=clone:stop_duration=0.3"
    kom=['ffmpeg','-nostdin','-v','error','-y','-ss',f'{a:.4f}','-t',f'{ks+E/o:.4f}','-i',str(T/f'{s}.mp4')]
    g=0.5 if ad=='o4' else 0  # dil kartı yüz kalkınca girer
    if ciz: kom+=['-framerate','30','-i',str(T/f'on/{ciz[0]}/%03d.png'),'-filter_complex',f'[0]{vf}[a];[1]format=rgba,tpad=start_duration={g}:color=black@0.0[c];[a][c]overlay={ciz[1]}:{ciz[2]}']
    else: kom+=['-vf',vf]
    subprocess.run(kom+['-t',f'{h+E:.4f}','-an','-c:v','libx264','-profile:v','high','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',str(K/f'klipler/{ad}.mp4')],check=True)
    return ad,round(1/o,2)
if __name__=='__main__':
    import sys
    sec=sys.argv[1:]
    with ThreadPoolExecutor(6) as e: print(list(e.map(kur,[p for p in P if not sec or p[0] in sec])))
    c=[]
    for i in range(8):
        c.append({"n":1,"kesme":True,"gorseller":[{"klip":p[0],"kt":[0,round(p[5]+E,2)],"kx":.5,"ky":.5,"kz":1.0,"zoom":[1.0,1.06 if p[0]=='o6b' else 1.0],"pay":round(p[5],3)} for p in P if p[1]==i]})
    json.dump({"cekimler":c},open(K/'cekimler.json','w'),indent=1)
