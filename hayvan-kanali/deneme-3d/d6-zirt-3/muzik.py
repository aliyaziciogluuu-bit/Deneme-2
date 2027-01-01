"""Zırt bölüm 3 (kapıda vedalaşma). Araçlar d4'ten, türkü d5/turku.py'den. Çıktı: ses.wav, olay.json"""
import os,sys
BU6=os.path.dirname(os.path.abspath(__file__));exec(open(BU6+'/../d4-zirt-1/muzik.py').read().replace('os.path.dirname(os.path.abspath(__file__))','BU6').split("# ---------------- 1. düşüş")[0]);BU=BU6
sys.path.insert(0,BU6+'/../d5-zirt-2');import turku
BD['komsu']=('female',.3);O['agiz']['komsu']=[]
def dogal(kim,t,dosya,a,b,yazi,g=1.05):
    x,q=sf.read(BU+'/'+dosya);x=x if x.ndim==1 else x.mean(1);y=resample_poly(x[int(a*q):int(b*q)],SR,q);i=np.where(abs(y)>.02*abs(y).max())[0];y=y[i[0]:i[-1]];n_=int(.008*SR);y[:n_]*=np.linspace(0,1,n_);y[-n_:]*=np.linspace(1,0,n_)
    y=norm(y,.2);ekle('soz',y,t,g,BD[kim][1]);zarf(kim,y,t);d=len(y)/SR;O['soz'].append([kim,round(t,3),round(t+d,3),yazi]);return t+d
def bip(t,f=1500,g=.22,s=.09): x=tt(s);ekle('efekt',np.sign(np.sin(2*np.pi*f*x))*.35*np.hanning(len(x))**.3+np.sin(2*np.pi*f*x)*np.hanning(len(x))**.3,t,g)
def fis(t,s=.25,g=.35,a=500,b=3500): x=tt(s);ekle('efekt',bp(rng.normal(size=len(x)),a,b)*np.hanning(len(x)),t,g)
# 1 pil
for i in range(4): bip(i*.5,1650,.13)
e=konus('zirt',.10,'Pilim bitiyor! Hemen gidelim!',hiz=1.04);O['c2']=round(e+.08,3)
# 2 kalktık
fis(O['c2'],.18,.3);e=dogal('nine',O['c2']+.10,'nineD.wav',.10,1.86,'Tamam yavrum, kalktık!');O['c3']=round(e+.06,3)
# 3 komşu
x=tt(.5);ekle('efekt',np.sin(2*np.pi*np.cumsum(190+160*np.sin(2*np.pi*3*x)+25*np.sin(2*np.pi*31*x))/SR)*np.hanning(len(x)),O['c3']-.12,.16);ekle('efekt',tokmak(1.1),O['c3']+.03,.6)   # kapı gıcırtısı
e=dogal('komsu',O['c3']+.10,'komsu.wav',.05,.55,'Aa!');e=dogal('komsu',e+.04,'komsu.wav',1.02,2.45,'Daha çay koyacaktım!');O['c4']=round(e+.06,3)
# 4 dur
fis(O['c4'],.30,.5,400,2500);O['don']=round(O['c4']+.05,3);e=dogal('nine',O['c4']+.16,'nineD.wav',2.55,3.90,'Dur, sana ne anlatacağım!');O['c5']=round(e+.16,3);bip(e+.02,1250,.2,.14)
# 5 türkü
B=.5;O['B']=B;T0=O['c5']+.10;O['s']=round(T0,3)
H=[('gi',8.42,8.44,8.49,8.52,[(4,.5)]),('de',8.53,8.56,8.64,8.66,[(3,.5)]),('lim',8.67,8.69,8.75,8.84,[(4,1.)]),('de',8.86,8.89,8.94,8.98,[(3,.5)]),('dik',9.01,9.025,9.05,9.09,[(2,.5)]),
   ('ka',9.20,9.25,9.29,9.33,[(4,.5)]),('pi',9.35,9.40,9.425,9.46,[(3,.5)]),('da',9.48,9.52,9.57,9.60,[(2,.5),(1,.5)]),('kal',9.64,9.70,9.78,9.88,[(3,.5),(2,.25),(1,.25)]),('dik',9.92,9.955,9.975,10.02,[(1,.5),(2,.25),(1,.25),(0,2.)])]
y,_=turku.soyle(BU+'/nineD.wav',B,H=H);y=norm(y,.21);ekle('soz',y,T0,1.5,-.08);ekle('calgi',y,T0+.03,.12,.15);zarf('nine',y,T0);O['soz'].append(['nine',round(T0,3),round(T0+len(y)/SR,3),'♪ Gidelim dedik, kapıda kaldık'])
if len(sys.argv)>1: sf.write(sys.argv[1],y/abs(y).max()*.8,SR)
q=0
for h in H:
    for d,n_ in h[5]:
        m=turku.nota(d)
        for j in range(max(1,int(round(n_*2)))): ekle('calgi',tel(m+12,1.6),T0+(q+j*.5)*B,(1. if j==0 and q>=3 else .35))
        ekle('calgi',tel(turku.nota(0),1.3),T0+q*B,.5);q+=n_
for j,d in enumerate((0,2,3,4)): ekle('calgi',tel(turku.nota(d)+12,.9),T0-.4+j*.1,.7)
for i in range(9):
    for v,g in((0,1),(.75,.45)): ekle('calgi',tokmak(g),T0+(i+v)*B if i%2==0 or v==0 else T0+(i+.5)*B,.5 if i%2==0 else .28)
    ekle('calgi',tik(),T0+(i+.5)*B,.32);ekle('calgi',tik(.5),T0+(i+.75)*B,.22)
for k in(3,5.5,7.5): bip(T0+k*B,1100-60*k,.20,.16)
O['y1'],O['y2']=round(T0+3.5*B,3),round(T0+5.5*B,3)
# çene çalma mırıltısı (iki kadın hızlı hızlı)
for src,a,b,pan in(('nineD.wav',4.8,6.7,-.3),('komsu.wav',1.02,2.45,.35)):
    x,qq=sf.read(BU+'/'+src);x=x if x.ndim==1 else x.mean(1);z=norm(resample_poly(resample_poly(x[int(a*qq):int(b*qq)],SR,qq),100,165),.2)
    for r in range(4):
        t_=T0+.1+r*1.1+(.5 if pan>0 else 0)
        if t_<T0+3.6: ekle('efekt',bp(z[::-1],300,3000),t_,.025,pan)
O['c6']=round(T0+q*B,3)
# 6 pil bitti
x=tt(.95);ekle('efekt',np.sin(2*np.pi*np.cumsum(900*np.exp(-x*2.6)+60)/SR)*(1-x/.95)**.6,O['c6']+.05,.30);O['dus']=round(O['c6']+.62,3);ekle('efekt',tokmak(1.2),O['dus']+.22,.8);fis(O['dus']+.18,.35,.55,300,2200);O['pat']=round(O['c6']+1.14,3);O['c7']=round(O['c6']+1.42,3);fis(O['dus']+.1,.4,.25,900,5000);ekle('efekt',tokmak(.5),O['pat'],.8);fis(O['pat'],.06,.8,1200,6000)
# 7-9
e=dogal('nine',O['c7']+.10,'nineD.wav',4.78,6.75,'Uykusu gelmiş yavrumun!');O['c8']=round(e+.06,3)
e=dogal('komsu',O['c8']+.08,'komsu.wav',2.84,3.80,'Yatıya kalın!');O['c9']=round(e+.05,3);ekle('efekt',tokmak(.8),O['c8']+.02,.5)
e=dogal('nine',O['c9']+.08,'nineD.wav',7.26,7.90,'Kalalım!');O['c10']=round(e+.12,3)
# 10 uyanış (sabah) → başa döner
x=tt(.16);O['uyan']=round(O['c10']+.42,3)
for i in range(3): ekle('efekt',np.sin(2*np.pi*(2600+500*np.sin(2*np.pi*16*x))*x)*np.hanning(len(x)),O['c10']+.02+i*.13,.12)      # kuş
ekle('efekt',np.sin(2*np.pi*np.cumsum(300+2600*tt(.2))/SR)*np.exp(-tt(.2)*6),O['uyan']-.05,.35)
SON=round(O['uyan']+.42,2);O['son']=SON;O['carp']=0;O['terlik']=99;O['alson']=0;O['giy']=0;O['tabak']=[0]*7;n=int(SON*SR)
LL=int(.5*SR);ir=bp(rng.normal(size=LL),250,6000)*np.exp(-np.arange(LL)/SR*12);ir/=np.sqrt((ir**2).sum())
yk=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
CG=float(os.environ.get('CG','.08'));mix=yk(kn['soz'],.10)*1.25+yk(kn['calgi'],.14)*CG+yk(kn['efekt'],.08)*.55;mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.80/abs(mix).max();mix[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None]
sf.write(BU+'/ses.wav',mix,SR);json.dump(O,open(BU+'/olay.json','w'),ensure_ascii=False)
print({k:v for k,v in O.items() if k not in('agiz','soz')});[print(s) for s in O['soz']]
