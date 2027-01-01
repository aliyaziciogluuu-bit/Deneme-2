"""Kâtibim ses denemesi: önce beşi tek tek, sonra koro. Ezgi: anonim türkü (Kâtibim, 2/4 sol minör notası). Çıktı: deneme.wav, deneme.json"""
import os
B7=os.path.dirname(os.path.abspath(__file__));s_=open(B7+'/../d4-zirt-1/muzik.py').read().split("# ---------------- 1. düşüş")[0].replace('os.path.dirname(os.path.abspath(__file__))','B7');exec(s_)
BPM=92.;B=60/BPM
G,A_,Bb,C,D,Eb,Fs,F4=67,69,70,72,74,75,78,66
S1=('Üs kü da ra',[(G,.75),(D,.25),(D,.5),(D,.5)])
L1=('Üs kü da ra gi - de - ri ken al dı da bir yağ mur',S1[1]+[(Eb,.25),(D,.25),(Eb,.25),(Fs,.25),(D,.5),(D,.5),(C,.5),(C,.25),(C,.25),(Bb,.5),(C,.5),(D,1.5)])
L2=('Kâ ti bi min se ti re si u - zun e - te - ği - ça - mur',[(G,.75),(A_,.25),(Bb,.5),(C,.5),(D,.25),(Eb,.25),(D,.25),(C,.25),(Bb,.25),(A_,.25),(G,.5),(A_,.25),(C,.25),(Bb,.25),(A_,.25),(A_,.25),(G,.25),(F4,.25),(G,.25),(G,1.75)])
# beden, oktav, gövde oranı (<1 iri, >1 minik), titreme, yer
SES=dict(zirt=('child',0,1.,30,0.),gum=('male',-24,.80,12,-.45),cirt=('child',0,1.32,55,.50),miril=('female',-12,.94,15,-.25),sip=('female',0,1.06,110,.28))
OL=[]
def soyle(k,t,P,g=1.,kay=0,yaz=True):
    bd,ok,r,vb,pan=SES[k];st=12*np.log2(r);ad=[[n+ok+kay-st,d] for n,d in P[1]]
    y=calis('notes',dict(bpm=BPM/r,lang='tr',lyrics=P[0],notes=ad,vibrato=vb,t0=.3*r),bd)
    if r!=1: n_=int(len(y)/r);y=np.interp(np.arange(n_)*r,np.arange(len(y)),sosfilt(butter(6,min(.45*SR/r,20000),fs=SR,output='sos'),y) if r>1 else y)
    if k=='sip': tt_=np.arange(len(y))/SR;y=y*(1-.35*(.5+.5*np.sin(2*np.pi*6.5*tt_)))
    y=norm(y,.19);ekle('soz',y,t-.3,g,pan);s=sum(n[1] for n in P[1])*B
    if yaz: OL.append([k,round(t,3),round(t+s,3)])
    return t+s,y
def horla(t,g=.5):   # içeri hırıltı, dışarı ıslık
    x=tt(.75);h=bp(rng.normal(size=len(x)),120,900)*(.5+.5*np.sign(np.sin(2*np.pi*27*x)))*np.sin(np.pi*x/.75)**1.2;ekle('efekt',h/abs(h).max(),t,g,-.25)
    x=tt(.55);f=1500-700*x/.55;h=(np.sin(2*np.pi*np.cumsum(f)/SR)+.5*bp(rng.normal(size=len(x)),900,2500))*np.sin(np.pi*x/.55);ekle('efekt',h/abs(h).max(),t+.80,g*.35,-.25)
def burun(t,g=.5):
    for j,d in enumerate((0,.17,.34)): x=tt(.13);h=bp(rng.normal(size=len(x)),900+300*j,5200)*(x/.13)**1.3;ekle('efekt',h/abs(h).max(),t+d,g*(.7+.15*j),.28)
def calgi(t,N_,g=.9):
    q=0
    for n,d in N_: ekle('calgi',tel(n,1.4),t+q*B,g);q+=d
def vur(t,n):
    for i in range(n): ekle('calgi',tokmak(1.),t+i*B,.55 if i%2==0 else .30);ekle('calgi',tik(),t+(i+.5)*B,.34);ekle('calgi',tik(.5),t+(i+.75)*B,.22)
t=.25;KON={}
for k in('zirt','gum','cirt','miril','sip'):      # tek tek tanıtım
    e,y=soyle(k,t,S1,1.05);KON[k]=(t,y)
    if k=='miril': horla(e-.05);e+=1.15
    if k=='sip': burun(e+.05);e+=.45
    t=e+.38
t+=.15;K0=t
calgi(t,[(D,.25),(Eb,.25),(D,.25),(C,.25),(Bb,.25),(A_,.25),(G,.5)]);vur(t,2+17);t+=2*B;M0=t
# 1. dize: Zırt söyler, Cırt bir vuruş erken girer, Güm yalnız vuruşları tutar
soyle('zirt',t,L1,1.05);soyle('cirt',t-B*.5,('Üs',[(D+5,.5)]),.85);soyle('gum',t,('Güm güm güm güm güm güm güm güm',[(G,1.)]*8),.55);soyle('sip',t+4*B,('al dı da bir yağ mur',L1[1][10:]),.60)
calgi(t,[(n,d) for n,d in L1[1]],.55);horla(t+6.6*B,.38);t+=8*B
# 2. dize: hep birlikte
for k,g,dt in(('zirt',.90,0),('gum',.95,.015),('cirt',.50,-.03),('sip',.55,.02)): soyle(k,t+dt,L2,g)
soyle('miril',t+4.06*B,('e - te - ği - ça - mur',L2[1][11:]),.8);calgi(t,L2[1],.55);burun(t+7.3*B,.45)
SON=t+8.6*B;n=int(SON*SR);LL=int(.5*SR);ir=bp(rng.normal(size=LL),250,6000)*np.exp(-np.arange(LL)/SR*12);ir/=np.sqrt((ir**2).sum())
yk=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
mix=yk(kn['soz'],.10)*1.2+yk(kn['calgi'],.14)*.16+yk(kn['efekt'],.08)*.30;mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.84/abs(mix).max();mix[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))[:,None]
sf.write(B7+'/deneme.wav',mix,SR);json.dump(dict(ol=OL,son=SON,M0=M0,K0=K0,B=B),open(B7+'/deneme.json','w'));print('süre',round(SON,2),[(a,b) for a,b,_ in OL])
# perde ölçümü: tek söylenen dört hecede ezgiden sapma (yarım ses)
import pyworld as pw
for k,(t_,y) in KON.items():
    f,tm=pw.harvest(y.astype(float),SR,f0_floor=50,f0_ceil=1200);q=.3;s=[]
    for nn,d in S1[1]:
        m=(tm>q+d*B*.35)&(tm<q+d*B*.9)&(f>0);s.append(round(float(69+12*np.log2(np.median(f[m])/440)-(nn+SES[k][1])),2) if m.sum()>2 else None);q+=d*B
    print(k,'sapma',s)
