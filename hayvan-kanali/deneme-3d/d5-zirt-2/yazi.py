"""Altyazılar (konuşanın rengiyle) → PNG + ffmpeg süzgeci"""
import json,sys
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];O=json.load(open('olay.json'));F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf';R=dict(zirt='#8FF3E3',nine='#E3B5FF',dede='#FFD84A')
X=O['soz'];Y=[]
for i,(k,a,b,m) in enumerate(X):
    son=X[i+1][1]-.05 if i+1<len(X) else O['son'];m=m.replace('♪ ','').replace('ııı','ııııı');p=m.split('! ') if '! ' in m else [m]
    if m.startswith('Dünyayı ele'): c=a+(b-a)*.48;Y+=[(0,c,'Dünyayı ele',k),(c,min(b+.35,son),'geçirmeye geldim!',k)]
    elif ', bir lokma' in m: c=a+(b-a)*.49;Y+=[(a-.05,c,'Ye yavrum yeee',k),(c,min(b+.1,son),'bir lokma daha yeee',k)]
    elif len(p)==2:
        c=a+(b-a)*dict(Hanım=.24,Merhaba=.33).get(p[0],.47);Y+=[(a-.05,c,p[0]+'!',k),(c,min(b+.35,son),p[1],k)]
    else: Y.append((max(0,a-.05),min(b+.35,son),m,k))
g=[]
for i,(a,b,m,k) in enumerate(Y):
    im=Image.new('RGBA',(1080,190),(0,0,0,0));d=ImageDraw.Draw(im);p=96;f=ImageFont.truetype(F,p)
    while d.textlength(m,font=f)>930: p-=2;f=ImageFont.truetype(F,p)
    d.text((540,95),m,font=f,fill=R[k],anchor='mm',stroke_width=10,stroke_fill='#1B1230');im.save(f'{S}/y{i}.png');g.append((a,b,1440-95))
z='[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.4[v0]'
for i,(a,b,y) in enumerate(g): z+=f";[v{i}][{i+2}:v]overlay=0:{y}:enable='between(t,{a:.3f},{b:.3f})'[v{i+1}]"
open(f'{S}/suz.txt','w').write(z);print(len(g))
