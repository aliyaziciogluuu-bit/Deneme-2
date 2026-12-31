"""Geri sarma bitişi: çizilmiş kareleri hızla tersine oynatır, son kare = ilk kare. kullanım: gerisar.py KARE_KLASORU"""
import sys,json,math,os,random
from PIL import Image,ImageDraw,ImageEnhance
K=sys.argv[1];Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.json')));son=math.ceil((Z[15]-1.15)*30);N=math.ceil(Z[15]*30)+1
random.seed(1);say=N-son-3
for i in range(son,N):
    w=min((i-son+1)/say,1);src=0 if w>=1 else round((son-1)*(1-w)**1.15)
    im=Image.open(f'{K}/k{src:04d}.png').convert('RGB');W,H=im.size
    if w<1:
        im=ImageEnhance.Color(im).enhance(.62)
        for _ in range(4): y=random.randint(0,H-30);h=random.randint(8,28);dx=random.randint(-W//14,W//14);im.paste(im.crop((0,y,W,y+h)),(dx,y))
        d=ImageDraw.Draw(im,'RGBA')
        for y in range(0,H,max(4,H//190)): d.line([(0,y),(W,y)],fill=(0,0,0,34))
        r=W*.10;cx,cy=W/2,H*.42;d.ellipse([cx-r*1.9,cy-r*1.9,cx+r*1.9,cy+r*1.9],fill=(0,0,0,120))
        for s in(-1,0): x=cx+s*r*1.05+r*.05;d.polygon([(x-r*.05,cy),(x+r*.95,cy-r*.85),(x+r*.95,cy+r*.85)],fill=(255,214,10,255))
    im.save(f'{K}/k{i:04d}.png')
print('geri sarma',son,N-1)
