"""Kedi düğünü denemesi: davul + zurna (hesapla üretilir) + notaya oturtulmuş gerçek miyavlar (Freesound CC0).
Ezgi özgün (D hicaz, 132 vuruş). Çıktı: ses.wav, olay.json (kim ne zaman ağzını açıyor / vuruyor)."""
import warnings;warnings.filterwarnings('ignore')
import numpy as np,soundfile as sf,pyworld as pw,json,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;H='/tmp/claude-0/s/300773791732/scratchpad/koro/ham/';BU=os.path.dirname(os.path.abspath(__file__))
V=60/132;SON=24*V+1.9;N=int(SON*SR);rng=np.random.default_rng(3)
MID=dict(D3=50,A3=57,D4=62,Eb4=63,Fs4=66,G4=67,A4=69,Bb4=70,C5=72,D5=74,Eb5=75);hz=lambda m:440*2**((m-69)/12)
kn={k:np.zeros((N,2)) for k in('davul','zurna','koro')};olay=dict(davul=[],cubuk=[],zurna=[],gelin=[],damat=[],teyze=[])
def ekle(k,x,t,g=1.,pan=0.):
    i=int(t*SR);x=x[:max(0,N-i)];kn[k][i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);kn[k][i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
# --- davul ---
def tokmak(g=1):
    t=np.arange(int(.55*SR))/SR;f=62+70*np.exp(-t*38);p=2*np.pi*np.cumsum(f)/SR
    return g*(np.sin(p)*np.exp(-t*6.5)+.45*np.sin(1.59*p)*np.exp(-t*13)+.5*bp(rng.normal(size=len(t)),150,900)*np.exp(-t*60))
def cubuk(g=1):
    t=np.arange(int(.14*SR))/SR;return g*(1.6*bp(rng.normal(size=len(t)),1400,6500)*np.exp(-t*55)+.35*np.sin(2*np.pi*410*t)*np.exp(-t*50))
# --- zurna ---
def zurna(notlar):
    """tek nefes: (başlangıç, süre, nota)"""
    t0=notlar[0][0];T=notlar[-1][0]+notlar[-1][1]-t0;n=int((T+.06)*SR);t=np.arange(n)/SR;f=np.zeros(n);zz=np.ones(n)
    for s,d,m in notlar:
        a=int((s-t0)*SR);b=min(n,int((s-t0+d)*SR)+2);q=np.arange(b-a)/SR;v=.010*np.sin(2*np.pi*6.1*q)*np.clip((q-.12)/.15,0,1)
        f[a:b]=hz(m+.0)*(1+v-.045*np.exp(-q*55));zz[a:b]*=1-.45*np.exp(-q*70)
    f[f==0]=hz(notlar[-1][2]);p=2*np.pi*np.cumsum(f)/SR;x=np.zeros(n)
    for h in range(1,26):
        fh=h*f;A=1/h**.35*(.25+1.0*np.exp(-((fh-1150)/420)**2)+.95*np.exp(-((fh-2500)/600)**2)+.5*np.exp(-((fh-3900)/700)**2))*(fh<12000);x+=A*np.sin(p+h*h*.3)if False else A*np.sin(h*p)
    x+=.25*bp(rng.normal(size=n),1500,7000);e=np.clip(t/.012,0,1)*np.clip((T+.05-t)/.05,0,1);return np.tanh(x*.5)*zz*e
# --- miyav: gerçek ses + yeni perde + yeni süre ---
def coz(ad,a,b,tavan=1000):
    x,_=sf.read(H+ad+'.wav');x=x[int(a*SR):int(b*SR)].astype(float);x/=abs(x).max();f,t=pw.harvest(x,SR,f0_floor=150,f0_ceil=tavan,frame_period=5);sp=pw.cheaptrick(x,f,t,SR);ap=pw.d4c(x,f,t,SR);return f,sp,ap
K1,K2,K3=coz('730100',.20,.97),coz('828045',.50,1.12),coz('730098',.03,.50)
def miyav(k,sure,m,form=1.,kay=(),vib=.012,bas=-.9):
    f,sp,ap=k;M=int(sure/.005);n=len(f);u=np.linspace(0,1,M);ham=np.clip(u*n,0,n-1)   # baş ve son korunur, orta uzar
    b0,s0=min(.13/sure,.35)*1.,min(.16/sure,.4);yu=np.interp(u,[0,b0,1-s0,1],[0,.22,.74,1])*(n-1);i0=np.floor(yu).astype(int);i1=np.minimum(i0+1,n-1);w=(yu-i0)[:,None]
    S=np.exp(np.log(sp[i0])*(1-w)+np.log(sp[i1])*w);A=ap[i0]*(1-w)+ap[i1]*w
    if form!=1: ek=np.arange(S.shape[1])/form;S=np.stack([np.exp(np.interp(ek,np.arange(S.shape[1]),np.log(r))) for r in S])
    tt=u*sure;per=np.full(M,float(m))+bas*np.exp(-tt/.035)+vib*17*np.sin(2*np.pi*5.6*tt)*np.clip((tt-.18)/.2,0,1)-1.6*np.clip((tt-sure+.10)/.10,0,1)**2
    for a,b,d in kay: per+=d*np.clip((u-a)/(b-a),0,1)
    y=pw.synthesize(hz(per),S.copy(order='C'),np.clip(A,0,.55).copy(order='C'),SR,5.0);y*=np.clip(np.arange(len(y))/SR/.015,0,1)*np.clip((len(y)-np.arange(len(y)))/SR/.05,0,1);return y/ (np.sqrt(np.mean(y**2))+1e-9)*.13
SES=dict(gelin=(K1,1.12,0,-.35),damat=(K2,.86,-12,.35),teyze=(K3,.95,0,0.))
def soy(kim,b,d,nota,**kw):
    k,fo,ok,pan=SES[kim];t=b*V;s=d*V*.94;ekle('koro',miyav(k,s,MID[nota]+ok,fo,**kw),t,1.,pan);olay[kim].append([round(t,3),round(s,3)])
def zur(b,dz):
    L=[];q=b
    for n_,d in dz: L.append((q*V,d*V*.97,MID[n_]+12));q+=d
    ekle('zurna',zurna(L),b*V,.20,-.1);olay['zurna']+=[[round(a,3),round(d,3)] for a,d,_ in L]
# ---- ezgi ----
for o in range(5):      # halay vuruşu: DÜM te-ke düm DÜM / te
    for v_,g in((0,1),(1.5,.7),(2,.95),(3,.55)): ekle('davul',tokmak(g),(o*4+v_)*V,.62);olay['davul'].append(round((o*4+v_)*V,3))
    for v_,g in((.5,.5),(1,1),(1.75,.4),(2.5,.6),(3,.9),(3.5,.7),(3.75,.5)): ekle('davul',cubuk(g),(o*4+v_)*V,.34,.15);olay['cubuk'].append(round((o*4+v_)*V,3))
zur(0,[('A4',.5),('A4',.5),('Bb4',.25),('A4',.25),('G4',.5),('Fs4',.5),('G4',.5),('A4',1)])
def cevap(b,L,kim=('gelin','damat','teyze'),eksik=0):
    for k in kim:
        q=b
        for n_,d in (L[:-1] if eksik and k=='teyze' else L): soy(k,q,d,n_ if k!='teyze' else {'A4':'Fs4','G4':'Eb4','Fs4':'D4','Eb4':'D4','D4':'D4','Bb4':'G4','C5':'A4','D5':'A4'}[n_]);q+=d
cevap(4,[('A4',.5),('A4',.5),('G4',.5),('Fs4',.5),('Eb4',.5),('D4',.8)],eksik=1);soy('teyze',7.35,.55,'G4',kay=((.3,.9,2.5),))
zur(8,[('D5',.5),('D5',.5),('C5',.25),('Bb4',.25),('A4',.5),('Bb4',.25),('C5',.25),('Bb4',.5),('A4',1)])
cevap(12,[('G4',.5),('A4',.5),('G4',.5),('Fs4',.5),('Eb4',.5),('Fs4',.5),('D4',.5)],eksik=1);soy('teyze',15.1,.85,'Bb4',kay=((.2,.5,3),(.6,.9,-4)),vib=.03)
cevap(16,[('D5',.75),('C5',.25),('Bb4',.5),('A4',.5),('G4',.5),('Fs4',.5),('Eb4',.25),('D4',.75)]);zur(16,[('D5',.75),('C5',.25),('Bb4',.5),('A4',.5),('G4',.5),('Fs4',.5),('Eb4',.25),('D4',.75)])
for v_ in(20,): ekle('davul',tokmak(1.1),v_*V,.7);olay['davul'].append(round(v_*V,3));ekle('davul',cubuk(1),v_*V,.3);olay['cubuk'].append(round(v_*V,3))
soy('teyze',21,3.6,'D5',kay=((.08,.20,3.4),(.40,.42,4),(.48,.50,-5),(.56,.58,5),(.64,.66,-3.5),(.75,.95,-7)),vib=.05)      # herkes susar, teyze geç girer
for v_ in(25.6,25.85): ekle('davul',tokmak(1.1 if v_>25.7 else .8),v_*V,.7);olay['davul'].append(round(v_*V,3))
t=np.arange(int(.75*V*SR))/SR;cir=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*29*t)>0)*((t%.34)<.17)*np.hanning(len(t))**.3;ekle('davul',cir,24.75*V,.10)   # cırcır böceği
t=np.arange(int(.20*SR))/SR;ekle('davul',np.sin(2*np.pi*np.cumsum(520*np.exp(-t*9)+160)/SR)*np.exp(-t*16),25.6*V,.55)      # fes konuyor
soy('teyze',26.6,.5,'A4',kay=((.2,.9,4),))
# ---- oda ----
L=int(.9*SR);ir=rng.normal(size=(L,2))*np.exp(-np.arange(L)/SR*7)[:,None];ir=np.stack([bp(ir[:,c],250,6000) for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
def yank(x,w): return x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
def rms(x): a=np.abs(x).max(1);return np.sqrt(np.mean(x[a>.01]**2))
K=yank(kn['koro'],.28);Z=yank(kn['zurna'],.22);Da=yank(kn['davul'],.12)
mix=K/rms(K)*.155+Z/rms(Z)*.070+Da/rms(Da)*.105;mix=np.tanh(mix*1.25)/1.25;mix*=.89/np.abs(mix).max()
sf.write(BU+'/ses.wav',mix,SR);sf.write('/tmp/claude-0/s/300773791732/scratchpad/koro/koro.wav',K/np.abs(K).max()*.8,SR);olay['V']=V;olay['son']=SON;json.dump(olay,open(BU+'/olay.json','w'));print(SON,[len(v) for v in olay.values() if isinstance(v,list)])
