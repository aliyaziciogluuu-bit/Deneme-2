"""Ses denemesi: konuşma + ağız klarneti + türkü. Çıktı: $KON/deneme.wav, soz.json"""
import json,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
from konus import K,SOZ
SR=48000;rng=np.random.default_rng(3);M=np.zeros((SR*45,2));Z=[]
def oku(p):
    x,q=sf.read(p);x=x if x.ndim==1 else x.mean(1);return resample_poly(x,SR,q) if q!=SR else x
def koy(x,t,g=1,pan=0):
    i=int(t*SR);M[i:i+len(x),0]+=x*g*(1-max(0,pan));M[i:i+len(x),1]+=x*g*(1+min(0,pan))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
tt=lambda s:np.arange(int(s*SR))/SR
def fis(t,s,g): x=tt(s);koy(bp(rng.normal(size=len(x)),500,3500)*np.hanning(len(x)),t,g)
def pat(t,g=.8): x=tt(.25);koy((np.sin(2*np.pi*np.cumsum(90+160*np.exp(-x*40))/SR)*np.exp(-x*16)+.9*bp(rng.normal(size=len(x)),500,4000)*np.exp(-x*45)),t,g)
T,q=sf.read('../d14-kadife/kadife5_3.flac');T=T.mean(1) if T.ndim>1 else T;T=resample_poly(T,SR,q)
def parca(a,b,t,g,c=.02): y=T[int(a*SR):int(b*SR)].copy();n=int(c*SR);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);koy(y,t,g)
RENK=dict(hikmet=-.15,sakir=-.35,nazli=.35,cemal=-.3,riza=0,mualla=.3,sukran=0)
def soz(i,t,g=1.):
    ad,m=SOZ[i];x=oku(f'{K}{i}_{ad}.wav');r=np.sqrt(np.mean(x[abs(x)>.05]**2));x=np.tanh(x/r*.17*1.6)/1.6
    if ad=='sukran': # pencereden: hafif uzak, tiz ve yankılı
        x=x+.28*bp(x,300,5000);e=np.zeros(len(x)+int(.3*SR))
        e[:len(x)]=x
        for d,a in((.07,.22),(.13,.13),(.21,.07)): k=int(d*SR);e[k:k+len(x)]+=a*x
        koy(e,t,1.15*g)
    else: koy(x,t,g,RENK[ad])
    Z.append([ad,round(t,2),round(t+len(x)/SR,2),m]);return t+len(x)/SR
fis(0,.35,.7)
e=soz(0,.10);pat(e-.05)
e=soz(1,e+.25);parca(.05,2.07,e+.08,.85);e+=2.15
e=soz(2,e+.12);e=soz(3,e+.12)
e=soz(4,e+.20);e=soz(5,e+.10)
e=soz(6,e+.25);e=soz(7,e+.45);x=tt(.3);koy(np.sin(2*np.pi*np.cumsum(85+50*np.exp(-x*30))/SR)*np.exp(-x*12),e-.45,.5)
e=soz(8,e+.45,.95);e=soz(9,e+.95);tu=e+.15
parca(4.10,12.45,tu,1.,.03);Z.append(['koro',round(tu,2),round(tu+8.35,2),'♪ Kadifeden kesesi'])
M=M[:int((tu+8.4)*SR)];M=np.tanh(M*1.1);M=M/abs(M).max()*.8;sf.write(K+'deneme.wav',M,SR);json.dump(Z,open('soz.json','w'),ensure_ascii=False)
for z in Z: print(z)
