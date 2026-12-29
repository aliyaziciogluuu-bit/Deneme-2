from PIL import Image,ImageDraw,ImageFont
import math,os,sys
o=sys.argv[1];os.makedirs(o,exist_ok=True);S=2;W,H=860,520
pts=[]
rows=4;x0,x1=130,730;ys=[165,250,335,420]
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
FN=ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../fonts/Baloo2-ExtraBold.ttf'),64*S)
for f in range(N):
    im=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,W*S-1,H*S-1],60*S,fill=(255,250,244,238))
    d.text((W*S/2,62*S),'BAĞIRSAK',font=FN,fill=(150,62,72,255),anchor='mm')
    yol(d,pts,(196,104,112,255),70);yol(d,pts,(243,170,172,255),56)
    k=min(1,f/(N*0.55));n=max(2,int(len(pts)*k*0.86))
    g=[(x,y+7*math.sin(i/2.2)) for i,(x,y) in enumerate(pts[:n])]
    yol(d,g,(38,170,60,255),13)
    if k>=1:  # ip duvarı delip dışarı çıkar (kansız)
        x,y=g[-1];u=min(1,(f-N*0.55)/10);yd=y+28
        d.polygon([((x+a*S0)*S,(yd+b_*S0)*S) for S0 in (1,) for a,b_ in ((-26,-9),(-12,5),(-4,-7),(8,8),(16,-6),(27,-9),(14,12),(-14,13))],fill=(255,250,244,255))
        yol(d,[(x,y),(x+4,yd),(x-6,yd+44*u)],(38,170,60,255),13)
        r=(50+5*math.sin(f/3));d.ellipse([(x-r)*S,(yd-r)*S,(x+r)*S,(yd+r)*S],outline=(255,170,0,255),width=11*S)
    im.resize((W,H),Image.LANCZOS).save(f'{o}/{f:03d}.png')
