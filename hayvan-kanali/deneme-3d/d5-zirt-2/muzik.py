"""Zırt bölüm 2. Ses araçları d4-zirt-1/muzik.py'den. Çıktı: ses.wav, olay.json"""
import os
BU5=os.path.dirname(os.path.abspath(__file__));exec(open(BU5+'/../d4-zirt-1/muzik.py').read().split("# ---------------- 1. düşüş")[0]);BU=BU5
import turku
def dogal(kim,t,dosya,a,b,yazi,hiz=1.,g=1.05):   # doğal ses kaydından kesit
    x,q=sf.read(BU+'/'+dosya);x=x if x.ndim==1 else x.mean(1);y=resample_poly(x[int(a*q):int(b*q)],SR,q);i=np.where(abs(y)>.02*abs(y).max())[0];y=y[i[0]:i[-1]];n_=int(.008*SR);y[:n_]*=np.linspace(0,1,n_);y[-n_:]*=np.linspace(1,0,n_)
    y=norm(y,.2);ekle('soz',y,t,g,BD[kim][1]);zarf(kim,y,t);d=len(y)/SR;O['soz'].append([kim,round(t,3),round(t+d,3),yazi]);return t+d
# 1. tehdit
def gum(t,g=1): ekle('efekt',tokmak(1.4),t,.9*g)
gum(0);gum(.16,.6);e=konus('zirt',.12,'Dünyayı ele geçirmeye geldim!',hiz=1.0);O['c2']=round(e+.10,3)
t=tt(e+.1);dr=sum(np.sin(2*np.pi*f*t)*k for f,k in((55,1),(82.4,.7),(110,.5),(116.5,.45)));ekle('efekt',np.tanh(dr)*np.clip(t/.05,0,1)*(.8+.2*np.sin(2*np.pi*6*t)),0,.13)
t=tt(.28);ekle('efekt',np.sin(2*np.pi*np.cumsum(1800*np.exp(-t*9)+120)/SR)*np.exp(-t*7),e-.25,.20)
# 2. terliksiz
t=tt(.20);ekle('efekt',bp(rng.normal(size=len(t)),700,4000)*np.sin(2*np.pi*(5+40*t)*t)*np.exp(-t*5),O['c2']-.03,.45)
e=dogal('nine',O['c2']+.20,'nineA.wav',0,1.45,'Terliksiz mi geldin?');O['c3']=round(e+.12,3)
# 3. evet
for i,f in enumerate((900,760)): t=tt(.10);ekle('efekt',np.sin(2*np.pi*f*t)*np.exp(-t*30),O['c3']+.12+i*.16,.3)
e=konus('zirt',O['c3']+.50,'Evet.');O['c4']=round(e+.12,3)
# 4. giy
O['giy']=round(O['c4']+.22,3)
for d in(0,.14): ekle('efekt',tik(1.4),O['giy']+d,.8);t=tt(.16);ekle('efekt',np.sin(2*np.pi*np.cumsum(260+1700*t)/SR)*np.exp(-t*12),O['giy']+d,.35)
e=dogal('nine',O['c4']+.10,'nineA.wav',1.58,3.50,'Üşütürsün! Otur, ye!');O['c5']=round(e+.10,3)
# 5. nakarat (kendi ezgimiz)
B=.5;O['B']=B;T0=O['c5']+.10;O['s']=round(T0,3)
y,_=turku.soyle(BU+'/nineA.wav',B);y=norm(y,.21);ekle('soz',y,T0,1.15,-.15);ekle('calgi',y,T0+.03,.30,.15);zarf('nine',y,T0);O['soz'].append(['nine',round(T0,3),round(T0+len(y)/SR,3),'♪ Ye yavrum yeee, bir lokma daha yeee'])
q=0
for h in turku.H:
    for d,n_ in h[5]:
        m=turku.nota(d)
        for j in range(max(1,int(round(n_*2)))): ekle('calgi',tel(m+12,1.6),T0+(q+j*.5)*B,(1. if j==0 else .5));
        ekle('calgi',tel(turku.nota(0),1.3),T0+q*B,.5);q+=n_
for j,d in enumerate((0,2,3,4)): ekle('calgi',tel(turku.nota(d)+12,.9),T0-.5+j*.125,.8)     # giriş: küçük bağlama süsü
O['tabak']=[round(T0+i*B,3) for i in range(7)]
for i in range(9):
    for v,g in((0,1),(.75,.45)): ekle('calgi',tokmak(g),T0+(i+v)*B if i%2==0 or v==0 else T0+(i+.5)*B,.5 if i%2==0 else .28)
    ekle('calgi',tik(),T0+(i+.5)*B,.32);ekle('calgi',tik(.5),T0+(i+.75)*B,.22)
for i in range(7): t=tt(.25);ekle('efekt',sum(np.sin(2*np.pi*f*t)*k for f,k in((2100+60*i,1),(3350+80*i,.6)))*np.exp(-t*18),T0+i*B,.14)
O['c6']=round(T0+q*B-.05,3)
# 6. kurtarın
t=tt(.35);ekle('efekt',np.sin(2*np.pi*(95+35*np.sin(2*np.pi*13*t))*t)*np.exp(-t*5),O['c6']+.02,.45)   # karın gurultusu
for i in range(4): t=tt(.09);ekle('efekt',np.sin(2*np.pi*(1250 if i%2 else 950)*t)*np.hanning(len(t)),O['c6']+.20+i*.11,.20)
e=konus('zirt',O['c6']+.62,'Beni kurtarın!');O['c7']=round(e+.08,3)
# 7. onlar da gelsin
e=dogal('nine',O['c7']+.10,'nineA.wav',3.86,5.74,'Onlar da gelsin! Yemek çok!');O['c8']=round(e+.10,3)
# 8. hepsi
t=tt(.9);ekle('efekt',np.sin(2*np.pi*np.cumsum(300+500*t/.9+30*np.sin(2*np.pi*9*t))/SR)*np.hanning(len(t)),O['c8'],.22)
for i in range(5): t=tt(.14);ekle('efekt',np.sin(2*np.pi*np.cumsum(420+90*i+1500*t)/SR)*np.exp(-t*12),O['c8']+.12+i*.11,.30)
t0=O['c8']+.85;e=konus('zirt',t0,'Terlik var mı?')
y=norm(calis('turkish','Terlik var mı?','child'),.2);i=np.where(abs(y)>.03*abs(y).max())[0];y=y[i[0]:i[-1]]
for k,(r,pan,dt) in enumerate(((94,-.7,.03),(107,.7,.05),(90,.4,.07),(112,-.4,.02))): ekle('soz',resample_poly(y,r,100),t0+dt,.55,pan)
SON=round(e+.42,2);O['son']=SON;O['carp']=0;O['terlik']=99;O['alson']=0;n=int(SON*SR)
LL=int(.5*SR);ir=bp(rng.normal(size=LL),250,6000)*np.exp(-np.arange(LL)/SR*12);ir/=np.sqrt((ir**2).sum())
yk=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
mix=yk(kn['soz'],.10)*1.25+yk(kn['calgi'],.18)*.24+yk(kn['efekt'],.08)*.55;mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.89/abs(mix).max();mix[-int(.06*SR):]*=np.linspace(1,0,int(.06*SR))[:,None]
sf.write(BU+'/ses.wav',mix,SR);json.dump(O,open(BU+'/olay.json','w'),ensure_ascii=False)
print({k:v for k,v in O.items() if k not in('agiz','soz')});[print(s) for s in O['soz']]
