"""Susuzluk ölçeri: her başarısız denemede yükselir, yavru içince boşalır. kullanım: olcer.py GİRİŞ_KLASORU ÇIKTI_KLASORU"""
import sys,json,math,os,shutil
from PIL import Image,ImageDraw,ImageFont
G,C=sys.argv[1:3];BU=os.path.dirname(os.path.abspath(__file__));Z=json.load(open(BU+'/zaman.json'));L=[b-a for a,b in zip(Z,Z[1:])];os.makedirs(C,exist_ok=True)
sm=lambda a,b,t:(lambda x:x*x*(3-2*x))(min(max((t-a)/(b-a),0),1));lerp=lambda a,b,g:a+(b-a)*g
bas=Z[5]+.1;son=Z[13]+.35
AD=[(bas,.42),(Z[5]+.78*L[5],.60),(Z[6]+.35*L[6],.70),(Z[8]+.26*L[8],.86),(Z[9]+.50*L[9],.97)]
def deger(t):
    v=.12
    for a,h in AD: v=lerp(v,h,sm(a,a+.45,t))
    return lerp(v,.0,sm(Z[12]+.55*L[12],Z[12]+.98*L[12],t))
def renk(v): a,b=((255,196,40),(229,57,53));k=min(max((v-.3)/.5,0),1);return tuple(int(lerp(x,y,k)) for x,y in zip(a,b))
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',40)
for f in sorted(os.listdir(G)):
    t=int(f[1:5])/30
    if not bas<=t<=son: shutil.copy(f'{G}/{f}',f'{C}/{f}');continue
    v=deger(t);gor=sm(bas,bas+.25,t)*(1-sm(son-.25,son,t));ic=t>Z[12]+.55*L[12];im=Image.open(f'{G}/{f}').convert('RGB');W,H=im.size
    k=Image.new('RGBA',(1080,150),(0,0,0,0));d=ImageDraw.Draw(k);sar=(4*math.sin(t*40) if any(0<t-a<.4 for a,_ in AD) else 0)
    x0,x1,y0,y1=330+sar,830+sar,62,106;r=22
    d.rounded_rectangle([x0-7,y0-7,x1+7,y1+7],r+7,fill=(43,29,26,255));d.rounded_rectangle([x0,y0,x1,y1],r,fill=(255,253,246,255))
    if v>.03: d.rounded_rectangle([x0,y0,x0+max(2*r,(x1-x0)*v),y1],r,fill=((91,184,240) if ic else renk(v))+(255,));d.rounded_rectangle([x0+14,y0+7,x0+max(2*r,(x1-x0)*v)-14,y0+14],4,fill=(255,255,255,120)) if v>.12 else None
    cx,cy=x0-34,84;P=[(cx,cy-46)]+[(cx+31*math.cos(a),cy+6+31*math.sin(a)) for a in [math.radians(x) for x in range(-25,206,11)]]
    d.polygon([(cx+(x-cx)*1.24,cy+(y-cy)*1.22) for x,y in P],fill=(43,29,26,255));d.polygon(P,fill=(91,184,240,255))
    d.text(((x0+x1)/2,29),'SUSUZLUK',font=F,fill=(255,255,255,255),stroke_width=6,stroke_fill=(43,29,26,255),anchor='mm')
    k.putalpha(k.getchannel('A').point(lambda a:int(a*gor)));k=k.resize((W,round(150*W/1080)),Image.LANCZOS);im.paste(k,(0,round(H*.188)),k);im.save(f'{C}/{f}')
print('ölçer tamam')
