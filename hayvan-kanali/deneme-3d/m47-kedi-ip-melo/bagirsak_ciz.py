from PIL import Image,ImageDraw
import math,os,sys
o=sys.argv[1];os.makedirs(o,exist_ok=True);S=2;W,H=860,520
pts=[]
rows=4;x0,x1=130,730;ys=[120,215,310,405]
for r in range(rows):
    a,b=(x0,x1) if r%2==0 else (x1,x0)
    for i in range(41): pts.append((a+(b-a)*i/40,ys[r]))
    if r<rows-1:
        cx=b;cy=(ys[r]+ys[r+1])/2;R=(ys[r+1]-ys[r])/2;s=1 if b==x1 else -1
        for i in range(1,16):
            t=-math.pi/2+math.pi*i/16; pts.append((cx+s*R*math.cos(t),cy+R*math.sin(t)))
def yol(d,p,c,w):
    q=[(x*S,y*S) for x,y in p]
    d.line(q,fill=c,width=int(w*S),joint='curve')
    for x,y in (q[0],q[-1]): d.ellipse([x-w*S/2,y-w*S/2,x+w*S/2,y+w*S/2],fill=c)
N=90
for f in range(N):
    im=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,W*S-1,H*S-1],60*S,fill=(255,250,244,238))
    yol(d,pts,(196,104,112,255),76);yol(d,pts,(243,170,172,255),62)
    k=min(1,f/(N*0.62));n=max(2,int(len(pts)*k*0.86))
    g=[(x,y+7*math.sin(i/2.2)) for i,(x,y) in enumerate(pts[:n])]
    yol(d,g,(38,170,60,255),13)
    if k>=1:
        x,y=g[-1];r=(46+5*math.sin(f/3))
        d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],outline=(255,190,0,255),width=11*S)
    im.resize((W,H),Image.LANCZOS).save(f'{o}/{f:03d}.png')
