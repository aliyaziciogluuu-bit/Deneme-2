"""Zırt bölüm 1: konuşmalar (Chimera, MIT), kendi ezgimiz, bağlama/davul ve olay sesleri numpy. Çıktı: ses.wav, olay.json"""
import warnings;warnings.filterwarnings('ignore')
import numpy as np,soundfile as sf,json,os,subprocess,hashlib
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=44100;BU=os.path.dirname(os.path.abspath(__file__));T_=40;N=T_*SR;rng=np.random.default_rng(5)
S0='/tmp/claude-0/s/300773791732/scratchpad/';GC=S0+'koro/zirt/ch/';CH=S0+'chim/release/chimera';os.makedirs(GC,exist_ok=True)
kn={k:np.zeros((N,2)) for k in('soz','calgi','efekt')};O=dict(agiz=dict(zirt=[],nine=[],dede=[]),soz=[])
def ekle(k,x,t,g=1.,pan=0.):
    if t<0: x=x[int(-t*SR):];t=0
    i=int(t*SR);x=x[:max(0,N-i)];kn[k][i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);kn[k][i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12);tt=lambda s:np.arange(int(s*SR))/SR
def calis(*a):
    ad=GC+hashlib.md5(repr(a).encode()).hexdigest()[:12]
    if not os.path.exists(ad+'.wav'):
        if a[0]=='notes': json.dump(a[1],open(ad+'.json','w'));k=[CH,'render','notes',ad+'.json',ad,a[2]]
        else: k=[CH,'render','turkish',ad,a[1],a[2]]
        r=subprocess.run(k,capture_output=True,text=True)
        if r.returncode: raise SystemExit(r.stderr+r.stdout)
    x,q=sf.read(ad+'.wav');x=x if x.ndim==1 else x.mean(1);return x if q==SR else resample_poly(x,SR,q)
BD=dict(zirt=('child',0.),nine=('female',-.25),dede=('male',.25))
norm=lambda y,h:y/(np.sqrt(np.mean(y[abs(y)>.05*abs(y).max()]**2))+1e-9)*h
def zarf(kim,y,t):
    w=int(.02*SR);e=np.sqrt(np.convolve(y**2,np.ones(w)/w,'same'))[::int(SR/30)];e=np.clip(e/(np.percentile(e,92)+1e-9),0,1)
    O['agiz'][kim].append([round(t,3),[round(float(v),2) for v in e]])
def konus(kim,t,m,yazi=None,hiz=1.,g=1.):
    bd,pan=BD[kim];y=calis('turkish',m,bd);i=np.where(abs(y)>.03*abs(y).max())[0];y=y[i[0]:i[-1]]
    if hiz!=1: y=resample_poly(y,100,int(100*hiz))
    y=norm(y,.2);ekle('soz',y,t,g,pan);zarf(kim,y,t);d=len(y)/SR;O['soz'].append([kim,round(t,3),round(t+d,3),yazi or m]);return t+d
def sarki(kim,t,metin,notalar,bpm,yazi,g=1.,vib=25):
    bd,pan=BD[kim];y=norm(calis('notes',dict(bpm=bpm,lang='tr',lyrics=metin,notes=notalar,vibrato=vib,t0=.3),bd),.19);ekle('soz',y,t-.3,g,pan);zarf(kim,y,t-.3);d=sum(n[1] for n in notalar)*60/bpm;O['soz'].append([kim,round(t,3),round(t+d,3),yazi]);return t+d
def tokmak(g=1):
    t=tt(.55);p=2*np.pi*np.cumsum(62+70*np.exp(-t*38))/SR;return g*(np.sin(p)*np.exp(-t*6.5)+.5*bp(rng.normal(size=len(t)),150,900)*np.exp(-t*60))
def tik(g=1): t=tt(.14);return g*(1.6*bp(rng.normal(size=len(t)),1400,6500)*np.exp(-t*55)+.35*np.sin(2*np.pi*410*t)*np.exp(-t*50))
def tel(m,s=1.3):   # bağlama: çekilmiş çift tel
    n=int(s*SR);y=np.zeros(n)
    for dt in(0,.06):
        P=int(SR/hz(m+dt));b=bp(rng.uniform(-1,1,P*4),200,9000)[-P:];x=np.zeros(n);x[:P]=b
        for i in range(P,n,P):
            q=x[i-P:i];r=.5*(q+np.roll(q,1))*.988;x[i:i+P]=r[:min(P,n-i)]
        y+=x
    return y/abs(y).max()*np.clip((n-np.arange(n))/SR/.1,0,1)
# ---------------- 1. düşüş
K=1.55;O['carp']=K
t=tt(K);ekle('efekt',np.sin(2*np.pi*np.cumsum(1900*np.exp(-t*.95)*(1+.03*np.sin(2*np.pi*11*t)))/SR)*np.clip(t/.02,0,1),0,.13)
ekle('efekt',bp(rng.normal(size=len(t)),300,2500)*(.3+.7*t/K),0,.10)
sarki('zirt',.05,'a a -',[[79,.5],[81,.5],[72,1.6]],120,'Aaaaaa!',1.1,60)
ekle('efekt',tokmak(1.5),K,.95);t=tt(.9);ekle('efekt',bp(rng.normal(size=len(t)),400,5000)*np.exp(-t*6),K,.45)
t=tt(.8);ekle('efekt',np.sin(2*np.pi*(150+60*np.sin(2*np.pi*9*t))*t)*np.exp(-t*4),K+.15,.18)
import sys;D5=BU+'/../d5-zirt-2/';sys.path.insert(0,D5);import turku
def dogal(kim,t,dosya,a,b,yazi,hiz=1.,g=1.05):   # doğal ses kaydından kesit
    x,q=sf.read(D5+dosya);x=x if x.ndim==1 else x.mean(1);y=resample_poly(x[int(a*q):int(b*q)],SR,q);i=np.where(abs(y)>.02*abs(y).max())[0];y=y[i[0]:i[-1]];n_=int(.008*SR);y[:n_]*=np.linspace(0,1,n_);y[-n_:]*=np.linspace(1,0,n_)
    y=norm(y,.2);ekle('soz',y,t,g,BD[kim][1]);zarf(kim,y,t);d=len(y)/SR;O['soz'].append([kim,round(t,3),round(t+d,3),yazi]);return t+d
# ---------------- 2. sözler
e=dogal('dede',K+.42,'dedeA.wav',0,1.70,'Hanım! Bahçeye bir şey düştü!');O['c3']=round(e+.12,3)
t=tt(.22);ekle('efekt',np.sin(2*np.pi*np.cumsum(300+2600*t)/SR)*np.exp(-t*7),O['c3']+.05,.35)
e=konus('zirt',O['c3']+.33,'Merhaba! Ben uzaydan geldim!',hiz=1.04);O['c4']=round(e+.22,3)
e=dogal('nine',O['c4']+.22,'nineC.wav',.10,1.44,'Aç mısın yavrum?');O['c5']=round(e+.15,3)
e=dogal('dede',O['c5']+.12,'dedeA.wav',2.14,3.90,'Bunun eli ayağına dolaşmış!');O['c6']=round(e+.10,3)
O['bak']=O['c6']+.1
for i,d in enumerate((.15,.50,.85)): t=tt(.12);ekle('efekt',np.sin(2*np.pi*(700+220*i)*t)*np.exp(-t*25),O['c6']+d,.28)
e=konus('zirt',O['c6']+1.05,'Dolaşmamış.');e=konus('zirt',e+.22,'Kontrol ettim.');O['c7']=round(e+.28,3)
# ---------------- 3. türkü (kendi ezgimiz, 120)
B=.5;T0=O['c7'];O['B']=B
for i,d in enumerate((0,4,3,4)): ekle('calgi',tel(turku.nota(d)+12),T0+i*B/2,.9);ekle('calgi',tel(turku.nota(0)),T0+i*B/2,.4)
S1=T0+2*B;O['s1']=S1
H1=[('u',2.00,2.03,2.11,2.14,[(3,.5)]),('zay',2.14,2.23,1.854,2.45,[(3,.5)]),('dan',2.45,2.51,2.60,2.74,[(4,1.)]),('gel',2.74,2.80,2.88,2.98,[(3,.5)]),('di',2.98,3.08,3.12,3.16,[(2,.5)]),('bir',3.16,3.21,3.26,3.29,[(1,.5)]),('yav',.90,1.00,1.10,1.18,[(2,.5)]),('ru',1.20,1.315,1.345,1.36,[(1,.5),(2,.25),(1,.25),(0,1.)])]
L2=[[66,1],[69,.5],[71,.5],[73,.5],[71,.5],[73,1],[78,4]]
y1,_=turku.soyle(D5+'nineC.wav',B,H=H1);y1=norm(y1,.21);ekle('soz',y1,S1,1.15,-.15);ekle('calgi',y1,S1+.03,.30,.15);zarf('nine',y1,S1);O['soz'].append(['nine',round(S1,3),round(S1+len(y1)/SR,3),'♪ Uzaydan geldi bir yavru'])
def es(t0,L):
    q=0
    for m,d in L:
        for j in range(max(1,int(round(min(d,2)*2)))): ekle('calgi',tel(m,1.6),t0+(q+j*.5)*B,1. if j==0 else .5)
        ekle('calgi',tel(turku.nota(0),1.3),t0+q*B,.5);q+=d
es(S1,[(turku.nota(d)+12,n_) for h in H1 for d,n_ in h[5]])
S2=S1+6*B;O['s2']=S2;sarki('zirt',S2,'Çay içtim dilim yandı',L2,120,'♪ Çay içtim, dilim yandııı',1.1,70);es(S2,L2[:-1]+[[78,1.5]])
U_=S2+4*B;O['uzun']=U_
for b in np.arange(0,16,1): (ekle('calgi',tokmak(),T0+b*B,.55) if b%2==0 and T0+b*B<U_+.6 else 0);(ekle('calgi',tik(),T0+b*B+.25,.28) if T0+b*B<U_+.6 else 0)
t=tt(1.85);ekle('efekt',np.sin(2*np.pi*np.cumsum(880*(1+.5*t/1.85)+40*np.sin(2*np.pi*14*t))/SR)*(t/1.85)**2,U_+.1,.16)
O['c8']=round(U_+1.75,3);al=2.55;t=tt(al);f=np.where((t*2)%1<.5,930,690);ekle('efekt',np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.clip((al-t)/.05,0,1),O['c8'],.13)
for i in range(6): t=tt(.10);ekle('efekt',bp(rng.normal(size=len(t)),900,2600)*np.hanning(len(t))*(1+np.sin(2*np.pi*60*t)),O['c8']+.1+i*.15,.25)
O['c9']=round(O['c8']+.72,3);e=dogal('dede',O['c9']+.1,'dedeA.wav',4.04,5.64,'Kapat şunu! Komşu uyuyor!')
O['alson']=round(O['c8']+al,3);TR=max(e,O['alson'])+.22;O['terlik']=round(TR,3);O['c10']=round(e+.1,3)
t=tt(.35);ekle('efekt',bp(rng.normal(size=len(t)),500,3000)*np.hanning(len(t)),TR-.35,.35)
ekle('efekt',tik(1.5),TR,.9);t=tt(.5);ekle('efekt',np.sin(2*np.pi*540*t*(1-.15*t))*np.exp(-t*9),TR,.55);ekle('efekt',tokmak(.7),TR,.5)
for i in range(5): t=tt(.09);ekle('efekt',np.sin(2*np.pi*(1500+260*(i%3))*t)*np.hanning(len(t)),TR+.25+i*.12,.08)
e=konus('zirt',TR+.80,'Komşu uyanmış.');O['c11']=round(TR+.70,3)
for i,m in enumerate((66,73,78)): ekle('calgi',tel(m-12),e+.1+i*.09,.8)
SON=round(e+.95,2);O['son']=SON;n=int(SON*SR)
L=int(.5*SR);ir=bp(rng.normal(size=L),250,6000)*np.exp(-np.arange(L)/SR*12);ir/=np.sqrt((ir**2).sum())
y=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
mix=y(kn['soz'],.10)*1.25+y(kn['calgi'],.18)*.24+y(kn['efekt'],.08)*.55;mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.89/abs(mix).max();mix[-int(.1*SR):]*=np.linspace(1,0,int(.1*SR))[:,None]
sf.write(BU+'/ses.wav',mix,SR);json.dump(O,open(BU+'/olay.json','w'),ensure_ascii=False)
for k,v in O.items():
    if k not in('agiz','soz'): print(k,round(v,2),end=' | ')
print();[print(s) for s in O['soz']]
