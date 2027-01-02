"""Nine'nin röportajı: ses. Türkü: Çadırımın Üstüne (geleneksel, 9/8 = 2+2+2+3; nota: J. Chambers abc derlemesi, mi hicaz → sol). Çıktı: rop.wav, rop.json"""
import os
B9=os.path.dirname(os.path.abspath(__file__));__file__=B9+'/../d7-koro/bolum_ses.py';exec(open(__file__).read().split("def nine(")[0])
NW=sf.read(B9+'/nine.wav')
def nine(t,a,b,yazi,g=1.15):
    x,q=NW;x=x if x.ndim==1 else x.mean(1);y=resample_poly(x[int(a*q):int(b*q)],SR,q);n_=int(.008*SR);y[:n_]*=np.linspace(0,1,n_);y[-n_:]*=np.linspace(1,0,n_);y=norm(y,.2);ekle('soz',y,t,g,-.05);zarf('nine',y,t);O['soz'].append(['nine',round(t,3),round(t+len(y)/SR,3),yazi]);return t+len(y)/SR
def fis(t,s=.25,g=.35,a=500,b=3500): x=tt(s);ekle('efekt',bp(rng.normal(size=len(x)),a,b)*np.hanning(len(x)),t,g)
def el(t,g=.30):
    for d in(0,.012,.021): x=tt(.09);ekle('efekt',bp(rng.normal(size=len(x)),800,3800)*np.exp(-x*60),t+d,g,rng.uniform(-.4,.4))
def damla(t,g=.8): x=tt(.16);ekle('efekt',np.sin(2*np.pi*np.cumsum(520+1500*(x/.16)**2)/SR)*np.exp(-x*22)*np.clip(x/.004,0,1),t,g,.1)
BPM=136.;B=60/BPM;V=B/2   # V: sekizlik
# --- konuşma
_e=ekle
def ekle(k,x,*a,**b):
    if not np.isfinite(x).all(): print('BOZUK',k,a,len(x));x=np.nan_to_num(x)
    _e(k,x,*a,**b)
fis(0,.18,.55,700,4000);ekle('efekt',tokmak(.8),.10,.6)          # mikrofon uzanır
e=nine(.06,.0,2.40,'Zırt! Terliğimi neden çaldın?');O['z1']=round(e+.05,3)
e=konus('zirt',O['z1'],'Çalmadım!',g=1.15);e=konus('zirt',e+.06,'O benim şemsiyem!',g=1.15);O['n2']=round(e+.14,3)
e=nine(O['n2'],3.12,5.07,'Koroda en çok kim çalışıyor?');O['z2']=round(e+.08,3)
e=konus('zirt',O['z2'],'Mırıl!',g=1.15);e=konus('zirt',e+.08,'Uyurken bile söylüyor.',g=1.15);O['hor']=round(e+.05,3);horla(O['hor'],.85);O['n3']=round(e+1.30,3)
e=nine(O['n3'],5.86,7.83,'Bir türkü söyle de affedeyim!');O['tur']=round(e+.10,3)
# --- türkü
tr=3;N_=lambda L:[(n+tr,d/2) for n,d in L]
E4,F_,Gs,A4,B4,D4,C5=64,65,68,69,71,62,72;Gn=67
DIZE=('Ça dı rı mın üs tü ne şıp de di dam la dı',N_([(A4,1),(A4,1),(A4,1),(A4,1),(A4,1),(Gs,1),(B4,3),(A4,1.5),(Gs,.5),(F_,1),(Gs,1),(F_,1),(E4,3.5)]))
GIR=N_([(C5,1),(C5,.5),(B4,.5),(A4,1),(A4,1),(B4,1),(B4,.5),(A4,.5),(Gs,3)])
def dokuz(t,kok,g=1.):   # Güm'ün 9/8 kalıbı: düm . tek . düm . tek tek .
    a=agizdavul('B . . .','male',.88);b=agizdavul('t . . .','male',.88);p=agizdavul('Pf . . .','male',.88)
    top=np.zeros(int((9*V+.5)*SR))
    for v,y,q in((0,a,1.),(2,b,.6),(4,a,.8),(6,p,.7),(7,b,.5),(8,b,.35)): y=y/abs(y).max();i=int(v*V*SR);n_=min(len(y),int(.34*SR),len(top)-i);top[i:i+n_]+=q*y[:n_]*np.minimum(1,np.linspace(6,0,n_))
    ekle('soz',top*.9,t,g,-.35);zarf('gum',top,t);cal('gum',t,'dum dum dum',[(kok+tr-12,1.),(kok+tr-12,1.),(kok+tr-12,2.4)],.42*g)
t=O['tur'];OL_=9*V
dokuz(t,A4);zurna(t,GIR,.95);
for v in(2,6): el(t+v*V,.45)
t+=OL_;O['d1']=round(t,3)
soyle('zirt',t,DIZE,1.25);dokuz(t,A4,.62);dokuz(t+OL_,E4,.62);O['sip']=round(t+OL_,3);damla(O['sip']+.02,1.);damla(t+OL_+4.1*V,.5)
keman(t,N_([(A4,4),(Gs,2),(B4,3)]),.30)
t+=2*OL_;O['d2']=round(t,3)
soyle('miril',t,DIZE,1.0);soyle('zirt',t+.01,DIZE,1.05);dokuz(t,A4,.85);dokuz(t+OL_,E4,.85);zurna(t,GIR,.36);zurna(t+OL_+6*V,N_([(E4,.5),(F_,.5),(Gs,.5),(F_,.5),(E4,1)]),.6);damla(t+OL_+.02,1.)
for m in(0,1):
    for v in(2,6): el(t+m*OL_+v*V,.45)
t+=2*OL_;O['son_t']=round(t,3);ekle('efekt',tokmak(1.2),t,1.);dy=agizdavul('B . . .','male',.88);ekle('soz',dy/abs(dy).max()*.9,t,1.,-.3)
# --- mikrofon kapma
O['kap']=round(t+.28,3);fis(O['kap']-.06,.24,.8,700,4200);e=konus('zirt',O['kap']+.12,'Bu da benim!',g=1.15);O['n4']=round(e+.08,3)
e=nine(O['n4'],8.87,10.40,'Mikrofonumu neden çaldın?');O['geri']=round(e-.12,3);SON=round((e+.12)*30)/30;O['son']=SON;O['V']=V;O['B']=B
n=int(SON*SR);LL=int(.5*SR);ir=bp(rng.normal(size=LL),250,6000)*np.exp(-np.arange(LL)/SR*12);ir/=np.sqrt((ir**2).sum())
x=tt(SON);ekle('efekt',bp(rng.normal(size=len(x)),200,1500),0,.012)
yk=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
mix=yk(kn['soz'],.09)*1.2+yk(kn['efekt'],.09)*.50;mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.78/abs(mix).max();mix[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]
sf.write(B9+'/rop.wav',mix,SR);json.dump(O,open(B9+'/rop.json','w'),ensure_ascii=False);print({k:v for k,v in O.items() if k!='agiz'})
