"""Altyazılar → PNG + ffmpeg süzgeci. yazi.py KLASÖR"""
import json,sys
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];O=json.load(open('bolum.json'));F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf';N='#E3B5FF'
f2=(O['c3'],O['m0']);ay=O['soz'][3];ne=O['soz'][4];gi=ne[1]+(ne[2]-ne[1])*.80
Y=[(0,O['c2'],'Çamurla eve\ngirilmez!','#FFE14D'),(O['c2']+.1,O['c3'],'Güm: davul','#FFC07A'),(f2[0],f2[1],'Cırt: zurna\nŞıp: keman','#FFE25A'),(O['m0'],O['m4'],'Kâtibimin\nsetresi uzun,','#8FF3E3'),(O['m4'],O['m6'],'eteği çamuuur','#D6BBFA'),(O['m6'],O['c5'],'eteği çamuuur!','#D6BBFA'),(ay[1],gi,'Ay ne güzel\nsöylediniz,',N),(gi,O['c6']+.25,'girin!',N),(O['soz'][5][1]-.05,O['kon']-.05,'Ayağımızı sildik.','#8FF3E3'),(O['kon']-.05,O['son']+1,'Kontrol ettim.','#8FF3E3')]
z='[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.4[v0]'
for i,(a,b,m,c) in enumerate(Y):
    im=Image.new('RGBA',(1080,300),(0,0,0,0));f=ImageFont.truetype(F,89);d=ImageDraw.Draw(im);d.text((540,150),m,font=f,fill=c,anchor='mm',align='center',stroke_width=11,stroke_fill='#1B1230');im.save(f'{S}/y{i}.png');z+=f";[v{i}][{i+2}:v]overlay=0:{(1400 if a>O['ter'] else 182)-150}:enable='gte(t,{a:.3f})*lt(t,{b:.3f})'[v{i+1}]"
open(f'{S}/suz.txt','w').write(z);print(len(Y))
