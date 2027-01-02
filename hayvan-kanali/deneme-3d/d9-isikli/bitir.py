"""Işıma (bloom) + yazılar: bitir.py girdi çıktı"""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
i=Image.open(sys.argv[1]).convert('RGB');a=np.asarray(i,float);h=Image.fromarray(np.clip((a-95)*1.5,0,255).astype('uint8'))
for r,g in((10,.30),(34,.34)): a=a+np.asarray(h.filter(ImageFilter.GaussianBlur(r)),float)*g
H,W=a.shape[:2];y,x=np.mgrid[0:H,0:W];v=np.clip(np.hypot((x-W/2)/W,(y-H*.5)/H)*1.2-.45,0,1)[...,None];a*=1-.8*v
i=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA');d=ImageDraw.Draw(i,'RGBA')
def satir(y,p,f,zemin=None,kx=34,ky=16):
    w=sum(f.getlength(t) for t,_ in p);x=(W-w)/2;b=f.size
    if zemin: d.rounded_rectangle((x-kx,y-ky,x+w+kx,y+b*1.12+ky),26,fill=zemin)
    for t,c in p: d.text((x,y),t,font=f,fill=c);x+=f.getlength(t)
B=ImageFont.truetype(F%'ExtraBold',76);satir(190,[('Uzaylıya terliğin',  '#10131F')],B,'#FFFFFFF2');satir(312,[('hesabını sorduk','#10131F')],B,'#3CF0DEF2')
S=ImageFont.truetype(F%'Bold',60);satir(1462,[('Zırt, terliğimi ','#FFB3D9'),('neden çaldın?','#FFFFFF')],S,'#0B1020D8',34,22)
E=ImageFont.truetype(F%'Black',38);satir(1386,[('NİNE','#2A0A1C')],E,'#FF9CCB',28,10)
i.convert('RGB').save(sys.argv[2])
