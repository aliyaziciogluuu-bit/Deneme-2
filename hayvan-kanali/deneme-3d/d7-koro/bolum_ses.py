"""Koro bölümünün sesi. Koro düzeni agiz_ses.py'deki onaylı düzen. Çıktı: bolum.wav, bolum.json"""
import os
B7=os.path.dirname(os.path.abspath(__file__));exec(open(B7+'/agiz_ses.py').read().split("OL.clear();t=.25")[0].replace("os.path.dirname(os.path.abspath(__file__))","B7"))
O.clear();O.update(agiz={k:[] for k in('nine','zirt','miril','gum','cirt','sip')},soz=[]);_s=soyle
def soyle(k,t,P,g=1.,**kw): e,y=_s(k,t,P,g,**kw);zarf(k,y,t-.3);return e,y
_ad=agizdavul
def gum(t,kok,g=1.):
    st=-12*np.log2(.88);y=_ad(' | '.join(f'B> m:{k} . t Pf m:{k} B t' for k in [int(round(r-24+st)) for r in kok]),'male',.88);y=y/abs(y).max()*.95;ekle('soz',y,t,g,-.35);zarf('gum',y,t)
def nine(t,a,b,yazi,g=1.15):
    x,q=sf.read(B7+'/nineE.wav');y=resample_poly(x[int(a*q):int(b*q)],SR,q);n_=int(.008*SR);y[:n_]*=np.linspace(0,1,n_);y[-n_:]*=np.linspace(1,0,n_);y=norm(y,.2);ekle('soz',y,t,g,.05);zarf('nine',y,t);O['soz'].append(['nine',round(t,3),round(t+len(y)/SR,3),yazi]);return t+len(y)/SR
def fis(t,s=.25,g=.35,a=500,b=3500): x=tt(s);ekle('efekt',bp(rng.normal(size=len(x)),a,b)*np.hanning(len(x)),t,g)
def vicik(t,g=.8): x=tt(.20);ekle('efekt',(bp(rng.normal(size=len(x)),300,1800)*np.exp(-x*16)*1.3+.7*np.sin(2*np.pi*np.cumsum(220-500*x)/SR)*np.exp(-x*14))*np.clip(x/.006,0,1),t,g)
ekle('efekt',tokmak(1.),0,.7)
e=nine(.04,.02,1.88,'Çamurla eve girilmez!');O['c2']=round(e+.06,3)
t=O['c2'];gum(t,[G,G],.95);zurna(t+2*B,SAZ2,.95);keman(t+2*B,[(G,.5),(Bb,.5),(D,1.)],.60);sipdam(t+2*B,2,.9);O['c3']=round(t+2*B,3);M0=t+4*B;O['m0']=round(M0,3)
t=M0;soyle('miril',t,L2,1.25);soyle('zirt',t+.01,L2,.62);gum(t,[G,G,D-12,G],.62);sipdam(t,8,.6);keman(t,[(Bb,2.),(G,2.),(Fs-12,2.),(G,2.)],.33);zurna(t+6.5*B,[(D,.25),(C,.25),(Bb,.25),(A_,.25),(G,.5)],.50)
O['soz']+=[['miril',round(t,3),round(t+4*B,3),'Kâtibimin setresi uzun,'],['miril',round(t+4*B,3),round(t+7.9*B,3),'eteği çamur!']]
O['m4'],O['m6'],O['c5']=[round(M0+k*B,3) for k in(4,6,8)];e=nine(O['c5']+.10,2.84,3.10,'Ay',1.1);e=nine(e+.10,3.50,5.65,'ne güzel söylediniz, girin!',1.2);O['c6']=round(e+.08,3)
# içeri dalış: beş düşüş, sonra sessizlik ve terlik
O['dus']=[round(O['c6']+v,3) for v in(.22,.46,.68,.90,1.14)]
fis(O['c6'],.35,.45)
for i,d in enumerate(O['dus']): ekle('efekt',tokmak(1.1 if i==0 else .8),d,.8);vicik(d,.9);fis(d-.14,.16,.3,900,4500)
for i in range(6): vicik(O['dus'][3]+.06+i*.06,.35)
O['ter']=round(O['c6']+1.62,3);fis(O['ter']-.05,.30,.7,500,3000);ekle('efekt',tokmak(1.3),O['ter']+.20,1.);e=konus('zirt',O['ter']+.50,'Ayağımızı sildik.',g=1.15);O['kon']=round(e+.22,3);e=konus('zirt',O['kon'],'Kontrol ettim.',g=1.15);SON=round(e+.38,2);O['son']=SON;O['B']=B
for v in(0,.16): fis(SON-.36+v,.15,.75,600,3200)
vicik(O['kon']-.13,.9)
x=tt(O['c6']);ekle('efekt',bp(rng.normal(size=len(x)),1200,6500)*np.clip((O['c6']-x)/.1,0,1),0,.045)   # yağmur
n=int(SON*SR);LL=int(.5*SR);ir=bp(rng.normal(size=LL),250,6000)*np.exp(-np.arange(LL)/SR*12);ir/=np.sqrt((ir**2).sum())
yk=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
mix=yk(kn['soz'],.10)*1.2+yk(kn['efekt'],.08)*.55;mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.82/abs(mix).max();mix[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
sf.write(B7+'/bolum.wav',mix,SR);json.dump(O,open(B7+'/bolum.json','w'),ensure_ascii=False);print({k:v for k,v in O.items() if k!='agiz'})
