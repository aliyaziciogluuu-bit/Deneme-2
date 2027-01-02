"""Kâtibim afişi: afis.py KARAKTER_KLASÖRÜ çıktı.png"""
import sys,math,random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
K,CI=sys.argv[1:3];W,H=1080,1920;random.seed(5);rng=np.random.default_rng(5)
SB='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf';IN='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
hx=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],float)
def grad(h,dur):
    y=np.linspace(0,1,h);return np.stack([np.interp(y,[d[0] for d in dur],[hx(d[1])[c] for d in dur]) for c in range(3)],1)
im=np.repeat(grad(H,[(0,'070A1E'),(.25,'141A45'),(.45,'3A2A66'),(.60,'A24E5E'),(.665,'F09A55'),(.67,'2A2450'),(.80,'10122E'),(1,'05060F')])[:,None],W,1)
yy,xx=np.mgrid[0:H,0:W].astype(float)
def isik(x,y,r,k,g,sy=1.):
    global im;d=np.sqrt((xx-x)**2+((yy-y)/sy)**2)/r;im=im+np.exp(-d*d)[...,None]*hx(k)*g
def g(): return Image.fromarray(np.clip(im,0,255).astype('uint8'))
# bulut, yıldız
n=sum(np.asarray(Image.fromarray((rng.random((H//s,W//(s*3)+1))*255).astype('uint8')).resize((W,H),3),float)*a for s,a in((160,.5),(80,.3),(40,.2)))/255
bl=np.clip((n-.5)*3.2,0,1)*np.clip(1-yy/1150,0,1);im=im*(1-.45*bl[...,None])+hx('2C2A5C')*.45*bl[...,None]
for _ in range(110):
    x,y=random.randrange(W),random.randrange(900);r=random.choice([1,1,2]);im[y:y+r,x:x+r]+=random.uniform(60,200)
# ay
MX,MY,MR=520,620,400
isik(MX,MY,560,'FFC98A',.42);d=np.hypot(xx-MX,yy-MY);m=np.clip((MR-d)/2+.5,0,1)[...,None]
n2=np.asarray(Image.fromarray((rng.random((15,9))*255).astype('uint8')).resize((W,H),3),float)/255
ay=hx('FFF0C0')*1.10*(1-.16*np.clip((n2-.45)*2.5,0,1))[...,None]*(1-.16*(d/MR)**3)[...,None];im=im*(1-m)+ay*m
# İstanbul silüeti
U=1275
def sil(kat,renk,bul):
    global im;L=Image.new('L',(W*2,H*2),0);dr=ImageDraw.Draw(L);kat(dr);a=np.asarray(L.resize((W,H),1).filter(ImageFilter.GaussianBlur(bul)),float)[...,None]/255;c=np.array(hx(renk))*(.75+.5*np.clip((yy-900)/400,0,1))[...,None];im=im*(1-a)+c*a
E2=lambda *b:[v*2 for v in b]
def cami(dr,x,y,s):
    dr.pieslice(E2(x-95*s,y-150*s,x+95*s,y+40*s),180,360,fill=255);dr.rectangle(E2(x-4*s,y-180*s,x+4*s,y-145*s),fill=255)
    for k in(-1,1): dr.pieslice(E2(x+k*90*s-60*s,y-85*s,x+k*90*s+60*s,y+35*s),180,360,fill=255)
    dr.rectangle(E2(x-150*s,y-58*s,x+155*s,U+5),fill=255)
    for q in(-205,-165,165,205):
        h=300 if abs(q)<200 else 245;dr.rectangle(E2(x+q*s-7*s,y-h*s,x+q*s+7*s,U+5),fill=255);dr.polygon(E2(x+q*s-9*s,y-h*s,x+q*s+9*s,y-h*s,x+q*s,y-(h+62)*s),fill=255);dr.rectangle(E2(x+q*s-12*s,y-(h-60)*s,x+q*s+12*s,y-(h-70)*s),fill=255)
def uzak(dr):
    cami(dr,215,1205,.80);cami(dr,790,1190,.98)
    x=0
    while x<W: w=random.randint(22,60);h=random.randint(30,95);dr.rectangle(E2(x,U-h,x+w,U+5),fill=255);x+=w
sil(uzak,'3B2350',1.2)
for _ in range(150):
    x,y=random.randrange(8,W-8),random.randrange(U-70,U-8);im[y:y+5,x:x+4]=hx('FFD27A')*random.uniform(.6,1)
# deniz parıltısı
dal=np.sin(yy*.42+3*np.sin(xx*.013))*np.sin(yy*.13+xx*.02);su=(yy>U)
par=np.clip(dal-.25,0,1)*np.exp(-((xx-MX)/(150+(yy-U)*.55))**2)*np.clip((yy-U)/20,0,1)*np.exp(-np.clip(yy-U,0,None)/260);im+=(par*su)[...,None]*hx('FFC27A')*1.0
# karakterler: kenar ışığı + alttan karartma
OY=70
def koy(k,rim,g1,koyu,sol=1,sol2=None):
    global im;q=Image.open(f'{K}/a_{k}.png').convert('RGBA').resize((W,H),3);t=Image.new('RGBA',(W,H));t.paste(q,(0,OY));a=np.asarray(t,float);al=a[...,3]/255*(1 if sol2 is None else 1-np.clip((yy-sol2)/90,0,1));c=a[...,:3]
    def kay(dx,dy,b): return np.asarray(Image.fromarray((np.roll(al,(dy,dx),(0,1))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(b)),float)/255
    r=np.clip(al-kay(0,15,6),0,1)+.8*np.clip(al-kay(15 if sol>0 else -15,4,6),0,1);r2=np.clip(al-kay(-17 if sol>0 else 17,3,8),0,1)
    lum=c.mean(2,keepdims=True);c=c*(.90*koyu+.0)+lum*.06;c=(c/255)**1.12*255;gol=1-.50*np.clip((yy-980-OY)/480,0,1);c=c*gol[...,None]*np.array([.98,.92,1.06])
    c=c+np.clip(r,0,1)[...,None]*hx('FFCF8A')*g1+np.clip(r2,0,1)[...,None]*hx(rim)*.75
    glow=np.asarray(Image.fromarray((al*255).astype('uint8')).filter(ImageFilter.GaussianBlur(26)),float)[...,None]/255;im=im*(1-.38*glow);im=im*(1-al[...,None])+np.clip(c,0,255)*al[...,None]
koy('gum','FF6A4A',.60,.93);koy('sip','5AA8FF',.60,.95,-1,860);koy('miril','B47CFF',.50,.92);koy('cirt','FFB347',.50,.92,-1);koy('zirt','4FF0E0',.62,1.06)
# notalar: altın, parlak
NO=Image.new('L',(W*2,H*2),0);dr=ImageDraw.Draw(NO)
def nota(x,y,s,cift=0):
    x*=2;y*=2;s*=2
    dr.ellipse((x-20*s,y-13*s,x+16*s,y+13*s),fill=255);dr.rectangle((x+11*s,y-86*s,x+16*s,y),fill=255)
    if cift: dr.ellipse((x+40*s,y-25*s,x+76*s,y+1*s),fill=255);dr.rectangle((x+71*s,y-98*s,x+76*s,y-12*s),fill=255);dr.polygon([(x+11*s,y-86*s),(x+76*s,y-98*s),(x+76*s,y-80*s),(x+11*s,y-68*s)],fill=255)
    else: dr.polygon([(x+16*s,y-86*s),(x+46*s,y-58*s),(x+40*s,y-34*s),(x+36*s,y-54*s),(x+16*s,y-62*s)],fill=255)
for p in((85,420,1.15,1),(215,330,.8),(905,350,.85),(985,455,1.0,1)): nota(*p)
NO=NO.resize((W,H),1)
def parla(M,renk,g1):
    global im;a=np.asarray(M,float)/255
    for b,q in((26,.55),(9,.5)): im=im+np.asarray(M.filter(ImageFilter.GaussianBlur(b)),float)[...,None]/255*hx(renk)*g1*q
    return a
a=parla(NO,'FFB04A',1.)[...,None];im=im*(1-a)+hx('FFE9B8')*a
# yağmur
Y=Image.new('L',(W,H),0);dr=ImageDraw.Draw(Y)
for _ in range(230): x,y,l=random.randrange(-60,W+60),random.randrange(-50,1500),random.randint(26,80);dr.line((x,y,x-l*.20,y+l),fill=random.randint(40,120),width=random.choice([1,2,2,3]))
im+=np.asarray(Y.filter(ImageFilter.GaussianBlur(.7)),float)[...,None]/255*hx('BFD4FF')*.50
# sis + altta karartma
im=im*(1-np.clip((yy-1180)/330,0,.90)[...,None])+hx('080818')*np.clip((yy-1180)/330,0,.90)[...,None]
# altın başlık
def yazi(s,f,y,ara=0,dolgu='altin',kal=0):
    global im;F=ImageFont.truetype(*f);w=sum(F.getlength(c) for c in s)+ara*(len(s)-1);x=(W-w)/2;M=Image.new('L',(W,H),0);dr=ImageDraw.Draw(M);B=Image.new('L',(W,H),0);db=ImageDraw.Draw(B)
    for c in s: dr.text((x,y),c,font=F,fill=255,anchor='ls',stroke_width=kal,stroke_fill=255);db.text((x,y+5),c,font=F,fill=255,anchor='ls',stroke_width=kal+6,stroke_fill=255);x+=F.getlength(c)+ara
    sg=np.asarray(B.filter(ImageFilter.GaussianBlur(3)),float)[...,None]/255;im=im*(1-sg*.9)+hx('1A0B08')*sg*.9
    a=np.asarray(M,float)/255;b0=np.where(a.max(1)>.3)[0];y0,y1=b0[0],b0[-1];G=np.zeros((H,1,3));G[y0:y1+1,0]=grad(y1-y0+1,[(0,'FFF6CF'),(.30,'F7CB6B'),(.52,'B9742A'),(.56,'FFE9A6'),(.80,'E0A044'),(1,'7E4517')])
    h=np.asarray(M.filter(ImageFilter.GaussianBlur(2)),float)/255;ke=np.clip(h-np.roll(h,4,0),0,1)[...,None]*120-np.clip(np.roll(h,4,0)-h,0,1)[...,None]*0
    im=im*(1-a[...,None])+np.clip(G+ke,0,255)*a[...,None]
def cizgi(y,x0,x1):
    global im;t=np.clip(1-np.abs((xx-(x0+x1)/2)/((x1-x0)/2)),0,1)*(np.abs(yy-y)<1.6);im=im*(1-t[...,None])+hx('F7CB6B')*t[...,None]
yazi('ZIRT KOROSU',(SB,64),235,14);cizgi(262,250,830)
yazi('KÂTİBİM',(SB,218),1585,-4,kal=2);cizgi(1622,120,960)
yazi("ÜSKÜDAR'A GİDER İKEN",(SB,52),1688,7)
# kenar karartma, tane
v=np.clip(np.hypot((xx-W/2)/W,(yy-H*.46)/H)*1.25-.42,0,1)[...,None];im=im*(1-.75*v);im=im+rng.normal(0,3.2,(H,W,1))
g().save(CI)
