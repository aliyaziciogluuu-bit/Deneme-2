"""Altyazılar → PNG + ffmpeg süzgeci"""
import json,sys
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];O=json.load(open('konser.json'));B=O['B'];F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
Y=[(2,6,"Üsküdar'a\ngider iken",'#8FF3E3'),(6,10,'aldı da bir\nyağmuuur','#8FF3E3'),(14,18,'Kâtibimin\nsetresi uzun,','#D6BBFA'),(18,22,'eteği çamuuur','#D6BBFA'),(22,26,'Kâtibimin\nsetresi uzun,','#FFE25A'),(26,29.4,'eteği çamuuur!','#FFE25A')]
l=Image.new('RGBA',(700,360),(0,0,0,0));ImageDraw.Draw(l).text((350,180),'BUM!',font=ImageFont.truetype(F,190),fill='#FFE14D',stroke_width=18,stroke_fill='#1B1230',anchor='mm');l=l.rotate(7,resample=3);im=Image.new('RGBA',(1080,440),(0,0,0,0));im.paste(l,(60,60),l);im.save(f'{S}/y0.png')
z="[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.4[v0];[v0][2:v]overlay=0:0:enable='lt(t,0.75)'[v1]"
for i,(a,b,m,c) in enumerate(Y,1):
    im=Image.new('RGBA',(1080,300),(0,0,0,0));ImageDraw.Draw(im).text((540,150),m,font=ImageFont.truetype(F,92),fill=c,anchor='mm',align='center',stroke_width=11,stroke_fill='#1B1230');im.save(f'{S}/y{i}.png');z+=f";[v{i}][{i+2}:v]overlay=0:32:enable='gte(t,{a*B-.04:.3f})*lt(t,{b*B-.04:.3f})'[v{i+1}]"
open(f'{S}/suz.txt','w').write(z);print(len(Y)+1)
