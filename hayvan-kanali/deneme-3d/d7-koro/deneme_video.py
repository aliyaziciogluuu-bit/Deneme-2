import json,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
W=sys.argv[1];EK=sys.argv[2] if len(sys.argv)>2 else '';O=json.load(open('deneme%s.json'%EK));F=lambda p:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',p)
AD=dict(zirt=('Zırt','#8FF3E3'),gum=('Güm','#FFC07A'),cirt=('Cırt','#FFE25A'),miril=('Mırıl','#D6BBFA'),sip=('Şıp','#A9D6FF'));B=O['B'];M=O['M0'];o=O['ol'][:5]
Y=[(a,(o[i+1][1] if i<4 else O['K0'])-.05,AD[k][0]+': “Üsküdar’a…”',AD[k][1]) for i,(k,a,b) in enumerate(o)]
Y+=[(O['K0'],M,'Ve koro!','#FFFFFF'),(M,M+4*B,'Üsküdar’a gider iken','#8FF3E3'),(M+4*B,M+8*B,'aldı da bir yağmur','#8FF3E3'),(M+8*B,M+12*B,'Kâtibimin setresi uzun','#FFFFFF'),(M+12*B,O['son'],'eteği çamur','#FFFFFF')]
OLL=O['ol'][:3]
if EK: Y=[(a,(OLL[i+1][1] if i<2 else O['K0'])-.05,m,AD[k][1]) for i,((k,a,b),m) in enumerate(zip(OLL,('Güm: ağızdan davul','Cırt: ağızdan zurna','Şıp: ağızdan keman')))]+[(O['K0'],M,'Hepsi birden!','#FFFFFF'),(M,M+4*B,'Üsküdar’a gider iken','#8FF3E3'),(M+4*B,M+8*B,'aldı da bir yağmur','#8FF3E3'),(M+8*B,M+12*B,'Kâtibimin setresi uzun','#D6BBFA'),(M+12*B,M+16*B,'eteği çamur','#D6BBFA'),(M+16*B,O['son'],'Mırıl yine uyudu','#D6BBFA')]
z='[0:v]scale=1280:-2,pad=1280:920:0:134:0x1B1230,format=yuv420p[v0]';g=[]
for i,(a,b,m,c) in enumerate(Y):
    im=Image.new('RGBA',(1280,130),(0,0,0,0));ImageDraw.Draw(im).text((640,66),m,font=F(68),fill=c,anchor='mm');im.save(f'{W}/d{i}.png');g+=['-i',f'{W}/d{i}.png'];z+=f";[v{i}][{i+2}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[v{i+1}]"
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','15','-i','koro.png','-i','deneme%s.wav'%EK,*g,'-filter_complex',z,'-map',f'[v{len(Y)}]','-map','1:a','-t',str(O['son']),'-c:v','libx264','-preset','fast','-crf','22','-c:a','aac','-b:a','192k','-movflags','+faststart','deneme%s.mp4'%EK],check=True)
