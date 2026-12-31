"""4. cümle: ipin dilin dibine takılması (kansız, sade çizim)."""
from PIL import Image,ImageDraw
import math,os,sys
o=sys.argv[1];os.makedirs(o,exist_ok=True);S=2;W,H=640,500
def P(l): return [(x*S,y*S) for x,y in l]
def ip(d,l,w=15):
    q=P(l);d.line(q,fill=(38,170,60,255),width=w*S,joint='curve')
    for x,y in q[::3]+[q[-1]]: d.ellipse([x-w*S/2,y-w*S/2,x+w*S/2,y+w*S/2],fill=(38,170,60,255))
N=90
for f in range(N):
    im=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,W*S-1,H*S-1],60*S,fill=(255,250,244,238))
    E=lambda a,b,c,e,r:d.ellipse([a*S,b*S,c*S,e*S],fill=r)
    E(150,40,490,440,(176,78,92,255));E(172,60,468,424,(110,38,52,255))
    d.rounded_rectangle([230*S,170*S,410*S,455*S],88*S,fill=(243,150,158,255))
    d.line(P([(320,215),(320,400)]),fill=(222,120,132,255),width=6*S)
    for x in (215,395): d.polygon(P([(x,78),(x+30,78),(x+15,150)]),fill=(255,255,255,255))
    k=min(1,f/(N*.36))
    # dilin dibini saran halka: önce arka ip, sonra dışarı sarkan uç
    halka=[(320+104*math.cos(math.pi*(1-t/40)),205+34*math.sin(math.pi*t/40)) for t in range(41)]
    uc=[(424+18*math.sin(t/5),205+t*6.6) for t in range(41)]
    yol=halka+uc;n=max(2,int(len(yol)*k));ip(d,yol[:n])
    if k>=1:
        r=6*math.sin(f/3);d.ellipse([(196-r)*S,(150-r)*S,(444+r)*S,(280+r)*S],outline=(255,190,0,255),width=10*S)
    im.resize((W,H),Image.LANCZOS).save(f'{o}/{f:03d}.png')
