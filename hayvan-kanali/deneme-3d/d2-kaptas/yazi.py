"""Altyazılar (kim söylüyorsa onun rengi) → PNG + ffmpeg süzgeci"""
import json,sys
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];O=json.load(open('olay.json'));U=.1472;F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
k1,k2=O['k1'],O['k2'];R=dict(k='#FFD84A',g='#FF9CC2',t='#9BE0FF',h='#FFFFFF')
Y=[(0.,2.3,'KEDİ DÜĞÜNÜ 😹'[:-2],'h',210,104),(0.,2.3,'Zonguldak köçek havası','k',330,58),(32*U-.1,47.6*U,'Kaptaş’ın altı bayır','k',1380,82),(47.8*U,56.8*U,'Köçek dönüyor','g',1380,82),(56.8*U,63.6*U,'hayır, hayır!','t',1380,82),(63.8*U,79.6*U,'Miyav miyav miyavır','h',1380,82),(79.8*U,95.9*U,'Bunun başı dönmez mi?','g',1380,82),(k1[0]-.05,k1[0]+k1[1]+.1,'Başım dönüyor!','k',1380,92),(k2[0]-.05,19.6,'Bi daha! Bi daha!'[:8],'t',1380,104)]
g=[]
for i,(a,b,m,r,y,p) in enumerate(Y):
    im=Image.new('RGBA',(1080,190),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,p)
    while d.textlength(m,font=f)>940: p-=2;f=ImageFont.truetype(F,p)
    d.text((540,95),m,font=f,fill=R[r],anchor='mm',stroke_width=9,stroke_fill='#1B1230');im.save(f'{S}/y{i}.png');g.append((a,b,y-95))
z='[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.4[v0]'
for i,(a,b,y) in enumerate(g): z+=f";[v{i}][{i+2}:v]overlay=0:{y}:enable='between(t,{a:.3f},{b:.3f})'[v{i+1}]"
open(f'{S}/suz.txt','w').write(z);print(len(g))
