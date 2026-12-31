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
    v=deger(t);gor=sm(bas,bas+.25,t)*(1-sm(son-.25,son,t))*(1-sm(Z[10]-.10,Z[10],t)*(1-sm(Z[11],Z[11]+.15,t)));ic=t>Z[12]+.55*L[12];im=Image.open(f'{G}/{f}').convert('RGB');W,H=im.size
    k=Image.new('RGBA',(170,470),(0,0,0,0));d=ImageDraw.Draw(k);sar=(4*math.sin(t*40) if any(0<t-a<.4 for a,_ in AD) else 0)
    x0,x1,y0,y1,r=42+sar,90+sar,92,448,24;yy=y1-max(2*r,(y1-y0)*v)
    d.rounded_rectangle([x0-7,y0-7,x1+7,y1+7],r+7,fill=(43,29,26,255));d.rounded_rectangle([x0,y0,x1,y1],r,fill=(255,253,246,255))
    if v>.03: d.rounded_rectangle([x0,yy,x1,y1],r,fill=((91,184,240) if ic else renk(v))+(255,));d.rounded_rectangle([x0+8,yy+14,x0+15,y1-14],3,fill=(255,255,255,120)) if v>.18 else None
    cx,cy=(x0+x1)/2,48;P=[(cx,cy-44)]+[(cx+29*math.cos(a),cy+6+29*math.sin(a)) for a in [math.radians(x) for x in range(-25,206,11)]]
    d.polygon([(cx+(x-cx)*1.24,cy+(y-cy)*1.18) for x,y in P],fill=(43,29,26,255));d.polygon(P,fill=(91,184,240,255))
    y_=Image.new('RGBA',(330,56),(0,0,0,0));ImageDraw.Draw(y_).text((165,28),'SUSUZLUK',font=F,fill=(255,255,255,255),stroke_width=6,stroke_fill=(43,29,26,255),anchor='mm');k.alpha_composite(y_.rotate(90,expand=True),(106,105))
    k.putalpha(k.getchannel('A').point(lambda a:int(a*gor)));k=k.resize((round(170*W/1080),round(470*W/1080)),Image.LANCZOS);im.paste(k,(round(W*.012),round(H*.165)),k);im.save(f'{C}/{f}')
print('ölçer tamam')
