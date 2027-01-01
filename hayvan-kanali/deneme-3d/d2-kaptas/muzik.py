"""Kaptaş (Zonguldak köçek havası), kedi düğünü. Ezgi kanal sahibinin gönderdiği kayıttan NOTA olarak çıkarıldı (kayıt sesi kullanılmaz).
ölçü 1,1776 sn = 8 birim. Çıktı: ses.wav, olay.json"""
import warnings;warnings.filterwarnings('ignore')
import numpy as np,soundfile as sf,pyworld as pw,json,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;H='/tmp/claude-0/s/300773791732/scratchpad/koro/ham/';BU=os.path.dirname(os.path.abspath(__file__))
U=.1472;V=8*U;SON=19.6;N=int(SON*SR);rng=np.random.default_rng(3)
MID=dict(B4=71,Cs5=73,Cn5=72.5,E5=76,Gs4=68,Cs4=61,D3=50,A3=57,D4=62,Eb4=63,Fs4=66,G4=67,A4=69,Bb4=70,C5=72,D5=74,Eb5=75);hz=lambda m:440*2**((m-69)/12)
kn={k:np.zeros((N,2)) for k in('davul','zurna','koro')};olay=dict(davul=[],cubuk=[],zurna=[],gelin=[],kocek=[],teyze=[],zil=[])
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
    b0,s0=min(.09/sure,.3),min(.10/sure,.35);yu=np.interp(u,[0,b0,1-s0,1],[0,.22,.74,1])*(n-1);i0=np.floor(yu).astype(int);i1=np.minimum(i0+1,n-1);w=(yu-i0)[:,None]
    S=np.exp(np.log(sp[i0])*(1-w)+np.log(sp[i1])*w);A=ap[i0]*(1-w)+ap[i1]*w
    if form!=1: ek=np.arange(S.shape[1])/form;S=np.stack([np.exp(np.interp(ek,np.arange(S.shape[1]),np.log(r))) for r in S])
    tt=u*sure;per=np.full(M,float(m))+bas*np.exp(-tt/.035)+vib*17*np.sin(2*np.pi*5.6*tt)*np.clip((tt-.18)/.2,0,1)-1.6*np.clip((tt-sure+.10)/.10,0,1)**2
    for a,b,d in kay: per+=d*np.clip((u-a)/(b-a),0,1)
    y=pw.synthesize(hz(per),S.copy(order='C'),np.clip(A,0,.55).copy(order='C'),SR,5.0);y*=np.clip(np.arange(len(y))/SR/.015,0,1)*np.clip((len(y)-np.arange(len(y)))/SR/.05,0,1);return y/ (np.sqrt(np.mean(y**2))+1e-9)*.13
SES=dict(gelin=(K1,1.12,0,-.35),kocek=(K2,.86,-12,0.),teyze=(K3,.95,0,.35))
def soy(kim,b,d,nota,**kw):
    k,fo,ok,pan=SES[kim];t=b*U;s=d*U*.96;ekle('koro',miyav(k,s,MID[nota]+ok,fo,**kw),t,1.,pan);olay[kim].append([round(t,3),round(s,3)])
def zur(b,dz,g=.2):
    L=[];q=b
    for n_,d in dz: L.append((q*U,d*U*.98,MID[n_]+12));q+=d
    ekle('zurna',zurna(L),b*U,g,-.1);olay['zurna']+=[[round(a,3),round(d,3)] for a,d,_ in L]
# ---- söz söyleyen kedi sesi: espeak-ng hecesi + WORLD ile yeni perde/süre ----
import subprocess,functools
from scipy.signal import resample_poly
GC='/tmp/claude-0/s/300773791732/scratchpad/koro/kaptas/'
@functools.lru_cache(None)
def hece(h,hiz=130):
    subprocess.run(['espeak-ng','-v','tr','-s',str(hiz),'-p','55','-w',GC+'h.wav',h],check=True,stderr=subprocess.DEVNULL);x,q=sf.read(GC+'h.wav');x=resample_poly(x,SR,q);a=np.where(abs(x)>.01)[0];x=x[a[0]:a[-1]]/abs(x).max()
    f,t=pw.harvest(x,SR,f0_floor=60,f0_ceil=300,frame_period=5);sp=pw.cheaptrick(x,f,t,SR);ap=pw.d4c(x,f,t,SR);return f,sp,ap
def bicim(S,fo):
    if fo==1: return S
    ek=np.arange(S.shape[1])/fo;return np.stack([np.exp(np.interp(ek,np.arange(S.shape[1]),np.log(q))) for q in S])
import ctypes
class Ev(ctypes.Structure): _fields_=[('type',ctypes.c_int),('uid',ctypes.c_uint),('tp',ctypes.c_int),('len',ctypes.c_int),('ap',ctypes.c_int),('sm',ctypes.c_int),('ud',ctypes.c_void_p),('id',ctypes.c_char*8)]
LE=ctypes.CDLL('libespeak-ng.so.1');ESR=LE.espeak_Initialize(2,500,None,3);LE.espeak_SetVoiceByName(b'tr');BUF=[];EVS=[]
CB=ctypes.CFUNCTYPE(ctypes.c_int,ctypes.POINTER(ctypes.c_short),ctypes.c_int,ctypes.POINTER(Ev))
@CB
def cb(w,n,e):
    if w and n>0: BUF.append(np.ctypeslib.as_array(w,(n,)).copy())
    i=0
    while e[i].type!=0: (EVS.append((e[i].ap/1000,e[i].id.decode('utf8','ignore'))) if e[i].type==7 else 0);i+=1
    return 0
LE.espeak_SetSynthCallback(cb)
@functools.lru_cache(None)
def cumle(m,hiz):
    BUF.clear();EVS.clear();LE.espeak_SetParameter(1,hiz,0);LE.espeak_SetParameter(3,55,0);q=m.encode();LE.espeak_Synth(q,len(q)+1,0,0,0,1,None,None);LE.espeak_Synchronize()
    x=np.concatenate(BUF)/32768.;x=resample_poly(x,SR,ESR);x/=abs(x).max();f,t=pw.harvest(x,SR,f0_floor=60,f0_ceil=300,frame_period=5);return f,pw.cheaptrick(x,f,t,SR),pw.d4c(x,f,t,SR),list(EVS)
UNLU=set('aeiouɯøyœɛɔæɑʊɪ')
def sarki(kim,b,metin,H,g=1.,hiz=150):
    """H: hece başına 'nota birim+nota birim' (ünlü sırasıyla)"""
    f,sp,ap,ev=cumle(metin,hiz);n=len(f);fo,ok,pan=OKU[kim];L=[[(UC[a_] if kim=='teyze' else a_,d) for a_,d in oku(h.replace('+',' '))] for h in H.split()]
    un=[(int(t_/.005),int((ev[i+1][0] if i+1<len(ev) else n*.005)/.005)) for i,(t_,p) in enumerate(ev) if p and p.strip('ˈˌ')[:1] in UNLU]
    assert len(un)==len(L),(metin,len(un),len(L),[p for _,p in ev])
    bas_=min(un[0][0],26);src=[un[0][0]-bas_];dst=[-bas_*.005];t0=b*U;q=t0;P=[];top=0
    for i,(h,(v0,v1)) in enumerate(zip(L,un)):
        d=sum(z for _,z in h)*U;son_=min(v1+18,n-1) if i+1==len(un) else un[i+1][0];cn=(son_-v1)*.005*.85;cn=min(cn,d*.48)     # ünsüz öbeği bir sonraki vuruştan önce biter
        src+=[v0,v1];dst+=[q-t0,q-t0+d-cn];z=q
        for a_,k in h: P.append((z-t0,MID[a_]+ok));z+=k*U
        olay[kim].append([round(q,3),round(max(.1,(d-cn)*1.08),3)]);q+=d
    src.append(son_);dst.append(q-t0);tt=np.arange(dst[0],dst[-1],.005);yu=np.clip(np.interp(tt,dst,src),0,n-1);i0=np.floor(yu).astype(int);i1=np.minimum(i0+1,n-1);w=(yu-i0)[:,None]
    SP=np.exp(np.log(sp[i0])*(1-w)+np.log(sp[i1])*w);A=ap[i0]*(1-w)+ap[i1]*w;V_=f[np.round(yu).astype(int)]>0;p=np.full(len(tt),P[0][1]);el=np.zeros(len(tt))
    for a_,k in P: p[tt>=a_-.01]=k;el[tt>=a_]=tt[tt>=a_]-a_
    p=np.convolve(np.pad(p,4,'edge'),np.ones(9)/9,'valid')+.3*np.sin(2*np.pi*5.8*tt)*np.clip((el-.2)/.15,0,1);F=np.where(V_,440*2**((p-69)/12),0.)
    y=pw.synthesize(F,bicim(SP,fo).copy(order='C'),np.clip(A,0,1).copy(order='C'),SR,5.0);hi=bp(y,2000,9000);y=y+1.1*hi;y=y/(np.sqrt(np.mean(y**2))+1e-9)*.15;ekle('koro',y*g,t0+dst[0],1.,pan)
OKU=dict(gelin=(1.24,0,-.25),kocek=(1.06,-12,0.),teyze=(1.14,0,.25))
def konus(kim,t,m,fo,kay,hiz=150):
    """konuşma: doğal ezgisi kalır, perde yükselir"""
    f,sp,ap=hece(m,hiz);F=np.where(f>0,np.exp(np.log(np.maximum(f,1))*1.35-np.log(np.median(f[f>0]))*.35)*kay,0.);y=pw.synthesize(F,bicim(sp,fo).copy(order='C'),ap.copy(order='C'),SR,5.0);y=y/(np.sqrt(np.mean(y**2))+1e-9)*.17;ekle('koro',y,t);e=np.sqrt(np.convolve(y**2,np.ones(1200)/1200,'same'));z=0
    for i in np.arange(0,len(y)/SR,.16): olay[kim].append([round(t+i,3),.15]) if e[int((i+.06)*SR)%len(y)]>.07 else 0
    return len(y)/SR
# ---- Kaptaş ---- (nota, birim)
def oku(m): return [(p[:-1],int(p[-1])) for p in m.split()]
N1=oku('A42 B41 Cs51 A41 Cs53  A41 B41 A41 B42 A41 Cs52');N2=oku('Cs51 B41 A41 Cs52 B41 Cs51 B41  B41 A41 B42 A44')
S1=oku('A42 A41 Cs52 Cs53  Cs52 Cs53 Cn51 D51 Cn51');S2=oku('B42 Cs52 Cs52 Cs52  Cn51 Cs52 Cn51 Cs51 E51 Cs52')
S3=oku('Cs52 Cs52 B42 B42  B42 Cs52 Cs52 Cn52');S4=oku('Cs52 E51 D51 E51 Cs52 Cs51  Cs51 B42 Cs51 B41 A43')
UC={'A4':'E4','B4':'Gs4','Cs5':'A4','Cn5':'A4','D5':'B4','E5':'Cs5'};MID['E4']=64
def vurus(a,b,h=1.):
    for o in range(a,b):
        for v_,g in((1,.55),(4,1),(7,.85)): ekle('davul',tokmak(g*h),(o*8+v_)*U,.62);olay['davul'].append(round((o*8+v_)*U,3))
        for v_,g in((0,.5),(1,.3),(2,.35),(3,1),(4,.5),(5,.45),(6,.4),(7,.6)): ekle('davul',cubuk(g*h),(o*8+v_)*U,.30,.15);(olay['cubuk'].append(round((o*8+v_)*U,3)) if g>=.45 else 0)
def zil(a,b):   # köçeğin parmak zilleri
    t=np.arange(int(.30*SR))/SR;z=sum(np.sin(2*np.pi*f*t)*k for f,k in((3130,1),(4710,.7),(6890,.5)))*np.exp(-t*16)
    for o in range(a,b):
        for v_,g in((3,1),(5,.6),(7,.8)): ekle('davul',z*g,(o*8+v_)*U,.045,0);olay['zil'].append(round((o*8+v_)*U,3))
def koro(b,L,kim=('gelin','kocek','teyze')):
    for k in kim:
        q=b
        for n_,d in L: soy(k,q,d,UC[n_] if k=='teyze' else n_);q+=d
vurus(0,12);zil(0,12)
zur(0,N1,.24);zur(16,N2,.24)
M1='A43 Cs52 Cs53 Cs52 Cs53 Cn51 D51+Cn51'
sarki('kocek',32,'Kaptaşın altı bayır',M1,1.25);sarki('gelin',32,'Kaptaşın altı bayır',M1,.35);sarki('teyze',32,'Kaptaşın altı bayır',M1,.35)
sarki('gelin',48,'Köçek dönüyor','B42 Cs52 Cs52 Cs52 Cn51+Cs51',1.2);sarki('teyze',57,'Hayır hayır','Cs51 Cn51 Cs51 E51+Cs52',1.3)
zur(48,S2,.07);M3='Cs52 Cs52 B42 B42 B42 Cs52 Cs52+Cn52'
for k_,g_ in(('kocek',1.1),('gelin',.6),('teyze',.6)): sarki(k_,64,'Miyav miyav miyavır',M3,g_)
zur(64,S3,.08);M4='Cs52 E51+D51 E51 Cs53 Cs51+B42 Cs51+B41 A43';sarki('gelin',80,'Bunun başı dönmez mi',M4,1.15);sarki('teyze',80,'Bunun başı dönmez mi',M4,.55);zur(80,S4,.10)
B12=96*U                                   # köçek havalandı: herkes susar
ekle('davul',tokmak(1.1),B12,.7);olay['davul'].append(round(B12,3))
t=np.arange(int(.95*SR))/SR;f=420+900*(t/.95)**1.4;ekle('davul',np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,(.95-t)*3)*np.clip(t/.05,0,1)*(.6+.4*np.sin(2*np.pi*17*t)),B12-.5,.11)  # pır pır yükseliş
t=np.arange(int(.9*SR))/SR;ekle('davul',np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*29*t)>0)*((t%.34)<.17)*np.hanning(len(t))**.3,B12+.55,.10)
t=np.arange(int(.75*SR))/SR;ekle('davul',np.sin(2*np.pi*np.cumsum(1500*np.exp(-t*1.7))/SR)*np.clip(t/.1,0,1),B12+1.40,.13)                     # düşüş ıslığı
DUS=B12+2.15;ekle('davul',tokmak(1.4),DUS,.85);ekle('davul',cubuk(1),DUS,.35);olay['dus']=round(DUS,3)
for d_,g in((.55,.8),(.72,1.1)): ekle('davul',tokmak(g),DUS+d_,.7);olay['davul'].append(round(DUS+d_,3))
d1=konus('kocek',DUS+.95,'Başım dönüyor!',1.15,1.9);olay['k1']=[round(DUS+.95,3),round(d1,3)]
d2=konus('teyze',DUS+1.2+d1,'Bi daha!',1.2,2.6,135);olay['k2']=[round(DUS+1.2+d1,3),round(d2,3)];print('son söz',DUS+1.2+d1+d2)
# ---- oda ----
L=int(.9*SR);ir=rng.normal(size=(L,2))*np.exp(-np.arange(L)/SR*7)[:,None];ir=np.stack([bp(ir[:,c],250,6000) for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
def yank(x,w): return x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
def rms(x): a=np.abs(x).max(1);return np.sqrt(np.mean(x[a>.01]**2))
K=yank(kn['koro'],.28);Z=yank(kn['zurna'],.22);Da=yank(kn['davul'],.12)
mix=K/rms(K)*.200+Z/rms(Z)*.065+Da/rms(Da)*.085;mix=np.tanh(mix*1.25)/1.25;mix*=.89/np.abs(mix).max()
sf.write(BU+'/ses.wav',mix,SR);sf.write('/tmp/claude-0/s/300773791732/scratchpad/koro/kaptas/koro.wav',K/np.abs(K).max()*.8,SR);olay['V']=V;olay['son']=SON;json.dump(olay,open(BU+'/olay.json','w'));print(SON,[len(v) for v in olay.values() if isinstance(v,list)])
