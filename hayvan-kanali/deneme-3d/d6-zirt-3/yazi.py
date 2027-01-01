"""Altyazılar (konuşanın rengiyle) → PNG + ffmpeg süzgeci"""
import json,sys
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];O=json.load(open('olay.json'));F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf';R=dict(zirt='#8FF3E3',nine='#E3B5FF',dede='#FFD84A',komsu='#FF9CC4')
X=O['soz'];Y=[]
for i,(k,a,b,m) in enumerate(X):
    son=X[i+1][1]-.05 if i+1<len(X) else O['son'];m=m.replace('♪ ','').replace('ııı','ııııı');p=m.split('! ') if '! ' in m else [m]
    if m.startswith('Gidelim dedik'): c=a+(b-a)*3/9;Y+=[(a-.05,c,'Gidelim dedik',k),(c,O['y1'],'kapıda kaldııık ',k),(O['y1'],O['y2'],'kapıda kaldııık',k),(O['y2'],min(b+.1,son),'kapıda kaldııık ',k)]
    elif m=='Aa!': Y.append((a-.05,b,'Aa!',k))
    elif len(p)==2:
        c=a+(b-a)*dict(Hanım=.24,Merhaba=.33).get(p[0],.47);Y+=[(a-.05,c,p[0]+'!',k),(c,min(b+.35,son,O['c2'] if p[1].startswith('Hemen') else 99),p[1],k)]
    else: Y.append((max(0,a-.05),min(b+.35,son),m,k))
g=[]
Y[0]=(0,)+Y[0][1:]
for i,(a,b,m,k) in enumerate(Y):
    im=Image.new('RGBA',(1080,190),(0,0,0,0));d=ImageDraw.Draw(im);p=96;f=ImageFont.truetype(F,p)
    while d.textlength(m,font=f)>930: p-=2;f=ImageFont.truetype(F,p)
    d.text((540,95),m,font=f,fill=R[k],anchor='mm',stroke_width=10,stroke_fill='#1B1230');im.save(f'{S}/y{i}.png');yy=290 if m.startswith(('Pilim','Hemen')) else 1545 if m.startswith(('Dur,','Gidelim dedik')) or m.endswith(' ') else 1400 if m.startswith('Hemen') else 1440;g.append((a,b,yy-95))
z='[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.4[v0]'
for i,(a,b,y) in enumerate(g): z+=f";[v{i}][{i+2}:v]overlay=0:{y}:enable='between(t,{a:.3f},{b:.3f})'[v{i+1}]"
open(f'{S}/suz.txt','w').write(z);print(len(g))
