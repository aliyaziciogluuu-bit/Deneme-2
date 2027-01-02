import json,subprocess,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import stft,find_peaks
y,sr=sf.read('dudu.wav');z=y.mean(1)
f,t,Z=stft(z[:int(2.6*sr)],sr,nperseg=1024,noverlap=768);m=(f>250)&(f<2500);o=np.maximum(0,np.diff(np.log1p(200*abs(Z[m])),axis=1)).mean(0);p,_=find_peaks(o/o.max(),height=.2,distance=10);print('hece aralıkları',np.round(np.diff(t[p]),2))
J=json.load(open('dudu.json'));AD=dict(cay='Çaydanlık',bardak='Çay bardağı',tencere='Tencere',cezve='Cezve');RK=dict(cay='#ff6b57',bardak='#ffb52e',tencere='#4f8cff',cezve='#37b58a')
F=subprocess.run(['fc-match','-f','%{file}','DejaVu Sans:bold'],capture_output=True,text=True).stdout;a,b,c=[ImageFont.truetype(F,s) for s in(54,92,44)]
W,H=720,1280;P=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','20','-i','-','-i','dudu.wav','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','deneme.mp4'],stdin=subprocess.PIPE)
B=J['B']
for i in range(int(J['son']*20)):
    s=i/20;k=s/B;im=Image.new('RGB',(W,H),'#fff4df');d=ImageDraw.Draw(im);ort=lambda yy,x,ff,r:d.text((W/2,yy),x,font=ff,fill=r,anchor='mm')
    ort(120,'Mutfak Korosu',a,'#3a2a20');ort(185,'ses denemesi',c,'#8a7565')
    yz='dudududu' if k<4 or 12<=k<16 else ("Üsküdar'a\ngider iken" if k<8 else "aldı da bir\nyağmur" if k<12 else "Kâtibimin\nsetresi uzun" if k<20 else "eteği çamur")
    for j,q in enumerate(yz.split('\n')): ort(330+j*105,q,b,'#3a2a20')
    for j,n in enumerate(AD):
        ac=any(x[0]==n and x[1]<=s<x[2] for x in J['ol']) or (k>=16);zp=1+.06*(1-(k*4)%1) if ac else .93;w,h=560*zp/2,130*zp/2;cy=610+j*155
        d.rounded_rectangle((W/2-w,cy-h,W/2+w,cy+h),38,fill=RK[n] if ac else '#e6d8c2');ort(cy,AD[n],a,'white' if ac else '#a89a88')
    P.stdin.write(im.tobytes())
P.stdin.close();P.wait()
