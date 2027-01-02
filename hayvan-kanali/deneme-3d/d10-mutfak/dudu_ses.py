"""Mutfak Korosu ses denemesi: 'dudududu' ağız ritmi + Kâtibim. Düzen bize ait; yalnız hece hızı (~0,165 sn) bu tarzdan. Çıktı: dudu.wav, dudu.json"""
import os
BM=os.path.dirname(os.path.abspath(__file__));exec(open(BM+'/../d7-koro/agiz_ses.py').read().split("OL.clear();t=.25")[0].replace("os.path.dirname(os.path.abspath(__file__))","BM+'/../d7-koro'"))
SES.update(cay=('child',0,.95,26,0.),bardak=('child',0,1.22,45,.45),tencere=('male',-24,.84,8,-.40),cezve=('female',-12,1.0,14,-.15))
V=lambda v:v*B;G5=G+12
def du(k,t,kokler,g,son=True):   # her kök 2 vuruş: du-du-du-du dum dum
    N_=[];h=[]
    for i,r in enumerate(kokler):
        N_+=[(r,.25)]*4+([(r,.5)]*2 if son else [(r,.25)]*4);h+=['du']*4+(['dum']*2 if son else ['du']*4)
    cal(k,t,' '.join(h),N_,g);OL.append([k,round(t,3),round(t+2*len(kokler)*B,3)])
def kasik(t,n,g=.5):   # kaşıklar: metal tıkırtı
    for i in range(n):
        for d,a,f in((.5,1.,2300),(.75,.6,2900)):
            x=tt(.07);ekle('efekt',(np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*1.52*x))*np.exp(-x*75)*np.clip(x/.001,0,1),t+(i+d)*B,g*a,.5)
def vurgu(t,n,g=.8):
    for i in range(n): ekle('efekt',tokmak(.9),t+i*B,g if i%2==0 else g*.55)
def buhar(t,s,g=.5):   # çaydanlık düdüğü
    x=tt(s);f=1250+500*np.clip(x/(s*.7),0,1)+18*np.sin(2*np.pi*9*x);z=np.sin(np.pi*np.clip(x/s,0,1))**.6;h=(np.sin(2*np.pi*np.cumsum(f)/SR)+.25*bp(rng.normal(size=len(x)),1500,6000))*z;ekle('efekt',h/abs(h).max(),t,g,0.)
OL.clear()
# 0. saniyede hep birden dudududu
t=.0
t=.30*0+.02
for k,r,g in(('tencere',(G,G),1.0),('cezve',(Bb,A_),.60),('bardak',(D,D),.42)): du(k,t,r,g)
du('cay',t,(G,Fs-12),.55);vurgu(t,4);kasik(t,4);t+=V(4)
S=('tencere','cezve','bardak')
# 1. dize: çaydanlık söyler, altta dudu
def alt(t,K_,g=1.,son=True):
    for k,i,q in zip(S,range(3),(.80,.34,.20)): du(k,t,[x[i] for x in K_],q*g,son)
Gm,Cm,D7=(G,Bb,D),(C-12,C,Eb),(D-12,A_,D)
soyle('cay',t,L1,1.35);alt(t,(Gm,Gm,Cm,Gm));vurgu(t,8,.55);kasik(t,8,.35);M0=t;t+=V(8)
# ara: sırayla dudududu, sonra düdük
cal('bardak',t,'du du du du',[(D,.25),(Eb,.25),(D,.25),(C,.25)],.9);cal('cezve',t+B,'du du du du',[(Bb,.25),(C,.25),(Bb,.25),(A_,.25)],1.);cal('tencere',t+2*B,'du du du du',[(G,.25)]*4,1.2);cal('tencere',t+3*B,'dum',[(G,.5)],1.3);buhar(t+3.05*B,.55,.30);vurgu(t,4,.5)
OL+=[['bardak',t,t+B],['cezve',t+B,t+2*B],['tencere',t+2*B,t+3.6*B]];t+=V(4)
# 2. dize: hep birlikte
soyle('cay',t,L2,1.25);soyle('bardak',t+.01,L2,.60);soyle('cezve',t+.015,L2,.55)
du('tencere',t,(G,G,D-12,G),.95,False);vurgu(t,8,.8);kasik(t,8,.5);t+=V(8)
SON=t-.02;n=int(SON*SR);LL=int(.35*SR);ir=bp(rng.normal(size=LL),250,6000)*np.exp(-np.arange(LL)/SR*16);ir/=np.sqrt((ir**2).sum())
yk=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
mix=yk(kn['soz'],.07)*1.2+yk(kn['efekt'],.07)*.34;k_=int(.5*SR);mix[:k_]+=mix[n:n+k_];mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.74/abs(mix).max()
assert np.isfinite(mix).all();sf.write(BM+'/dudu.wav',mix,SR);json.dump(dict(ol=OL,son=SON,M0=M0,B=B),open(BM+'/dudu.json','w'));print('süre',round(SON,2),'hece',round(B/4,3))
for a,b in((0,V(4)),(V(4),V(12)),(V(12),V(16)),(V(16),V(24))): print(round(a,1),'rms',round(20*np.log10(np.sqrt((mix[int(a*SR):int(b*SR)]**2).mean())),1))
for k_ in('cay','bardak','tencere','cezve'):
    import pyworld as pw
    _,y=soyle(k_,30,('du du dum dum',[(G,.25),(G,.25),(G,.5),(G,.5)]),0);f,tm=pw.harvest(y.astype(float),SR,f0_floor=45,f0_ceil=1300);m=(tm>.3+.6*B)&(tm<.3+1.4*B)&(f>0);print(k_,'sapma',round(float(69+12*np.log2(np.median(f[m])/440)-G-SES[k_][1]),2))
