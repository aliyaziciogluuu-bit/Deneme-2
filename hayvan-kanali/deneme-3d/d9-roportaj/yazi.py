"""Altyazılar → PNG + ffmpeg süzgeci"""
import json,sys
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];O=json.load(open('rop.json'));F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf';s=O['soz'];N,Z,K='#FFB3D9','#8FF3E3','#FFE14D'
D1,SP,D2,ST=O['d1'],O['sip'],O['d2'],O['son_t'];OL=9*O['V'];u=lambda i:(s[i][1],s[i+1][1])
Y=[(0,s[0][2]+.04,'Terliğimi\nneden çaldın?',K,112,330),(s[1][1],s[2][1],'Çalmadım!',Z,104,245),(s[2][1],s[3][1],'O benim\nşemsiyem! ☂'.replace(' ☂',''),Z,92,245),(s[3][1],s[4][1],'Koroda en çok\nkim çalışıyor?',N,88,245),(s[4][1],s[5][1],'Mırıl!',Z,104,245),(s[5][1],s[5][2]+.05,'Uyurken bile\nsöylüyor.',Z,90,245),(s[6][1],s[6][2]+.05,'Bir türkü söyle de\naffedeyim!',N,86,245),
 (D1,SP,'Çadırımın\nüstüne',Z,90,245),(SP,D2,'şıp dedi damladı',Z,90,215),(D2,D2+OL,'Çadırımın\nüstüne',K,90,245),(D2+OL,ST,'şıp dedi damladı',K,90,245),(s[7][1],s[8][1],'Bu da benim!',Z,100,245),(s[8][1],99,'Mikrofonumu\nneden çaldın?',N,96,300)]
z="[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.4[v0]"
for i,(a,b,m,c,b_,y) in enumerate(Y):
    im=Image.new('RGBA',(1080,360),(0,0,0,0));ImageDraw.Draw(im).text((540,180),m,font=ImageFont.truetype(F,b_),fill=c,anchor='mm',align='center',stroke_width=13,stroke_fill='#1B1230',spacing=14);im.save(f'{S}/y{i}.png');z+=f";[v{i}][{i+2}:v]overlay=0:{y-180}:enable='gte(t,{a:.3f})*lt(t,{b:.3f})'[v{i+1}]"
open(f'{S}/suz.txt','w').write(z);print(len(Y))
