"""Gerçekçi timsah karesini kurt kapağının tarzına çevirir: siyah fon, beyaz ince kazıma çizgileri, kırmızı göz. Ücretsiz.
kullanım: gravur.py B|A cizgi(0-1) cikti.png"""
import cv2,sys,numpy as np
K=sys.argv[1];C=float(sys.argv[2]);D=__file__.rsplit('/',1)[0] if '/' in __file__ else '.'
im=cv2.imread(f'{D}/gorseller/kapak_{"B" if K=="B" else "A2"}.jpg');h,w=im.shape[:2]
m=np.full((h,w),cv2.GC_BGD,np.uint8)
poly=lambda P,v:cv2.fillPoly(m,[(np.array(P)*[w/640,h/360]).astype(np.int32)],v)
if K=='B':
    poly([(50,110),(90,98),(150,105),(230,120),(270,118),(330,118),(420,130),(470,160),(560,165),(620,165),(638,205),(600,235),(500,290),(440,312),(340,312),(200,290),(120,260),(60,240),(40,180)],cv2.GC_PR_FGD)
    poly([(90,130),(150,125),(260,140),(360,145),(420,150),(470,190),(480,230),(430,290),(350,290),(230,260),(170,220),(90,200)],cv2.GC_FGD);goz=[(369,147,13)]
else:
    poly([(250,10),(300,0),(430,0),(470,60),(485,110),(460,175),(400,212),(330,208),(300,185),(255,160),(245,120)],cv2.GC_PR_FGD)
    poly([(290,20),(420,20),(440,110),(440,155),(390,200),(335,200),(310,170),(270,140)],cv2.GC_FGD);goz=[(317,125,9),(396,125,9)]
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
a=((m==1)|(m==3)).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(a);a=(l==1+np.argmax(s[1:,4])).astype(np.float32);a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((15,15)))
# yerleşim: baş sağ %62'yi doldurur
W,H=2560,1440
if K=='B': s=1.62;tx,ty=W*.335-100*w/640*s,H*.50-205*h/360*s
else: s=2.62;tx,ty=W*.700-357*w/640*s,H*.50-130*h/360*s
M=np.float32([[s,0,tx],[0,s,ty]]);g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
g=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_LANCZOS4).astype(np.float32)/255;a=cv2.GaussianBlur(cv2.warpAffine(a,M,(W,H)),(0,0),4)
g8=cv2.createCLAHE(5.,(10,7)).apply((np.clip(g*2.2,0,1)*255).astype(np.uint8)).astype(np.float32)/255
b=cv2.GaussianBlur(g8,(0,0),14);det=g8-cv2.GaussianBlur(g8,(0,0),7);
if K=='B': ton=np.clip((g8-.18)*1.2+det*1.2,0,1)
else: ton=np.clip((g8-.30)*.95+det*.95,0,1)
ust=np.linspace(0,1,H,dtype=np.float32)[:,None]
if K!='B': a=a*np.clip((ust-.0)/.30,0,1)**.8*np.clip((.97-ust)/.10,0,1)
else: a=a*np.clip((np.linspace(0,1,W,dtype=np.float32)[None]-.335)/.06,0,1)
y,x=np.mgrid[0:H,0:W].astype(np.float32);b2=cv2.GaussianBlur(g8,(0,0),9)
f1=(y*.94+x*.34)/8.+b2*5.5;f2=(y*.5-x*.87)/9.+b2*4
l1=.5+.5*np.cos(2*np.pi*f1);l2=.5+.5*np.cos(2*np.pi*f2)
ciz=1/(1+np.exp(-(ton*1.25-l1*.95)*9));ciz=np.maximum(ciz*(1-.0),0)*np.where(ton<.55,1/(1+np.exp(-(ton*1.9-l2*.8)*7)),1)
out=C*ciz+(1-C)*np.clip(ton*1.15,0,1);out=np.clip(out*.92+np.clip(det,0,1)*.55,0,1)*a
r=np.repeat(out[:,:,None],3,2)
for gx,gy,gr in goz:
    cx,cy=gx*w/640*s+tx,gy*h/360*s+ty;R=gr*w/640*s*.5;q=np.hypot(x-cx,(y-cy)*1.05);k=np.clip((R-q)/5,0,1)[:,:,None]
    yar=np.clip(1-np.abs(x-cx)/(R*.17),0,1)*np.clip(1-np.abs(y-cy)/(R*.85),0,1)**.4
    iris=np.stack([.05*g8,.04*g8,.32+.60*g8*(1-.5*q/R)],2)*(1-np.clip(yar*1.6,0,1))[:,:,None];r=r*(1-k)+iris*k
    hal=np.exp(-(q/(R*1.9))**2)[:,:,None]*.30;r=r+hal*np.array([.02,.02,.9])*a[:,:,None]
    p=np.exp(-((x-cx+R*.3)**2+(y-cy+R*.35)**2)/(R*.11)**2)[:,:,None];r=r+p*.9
cv2.imwrite(sys.argv[3],(np.clip(r,0,1)*255).astype(np.uint8))
