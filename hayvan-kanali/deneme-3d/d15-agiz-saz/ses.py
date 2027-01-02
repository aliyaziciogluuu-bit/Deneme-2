"""Ağız sazları: her yöreye ayrı ritim + ağızla çalınan ayrı çalgı. Kısa ezgiler bize ait, türkü alıntısı yok. Hepsi ağız sesi (Chimera); hazır çalgı sesi yok."""
import os
B15=os.path.dirname(os.path.abspath(__file__));__file__=B15+'/../d10-mutfak/dudu_ses.py';exec(open(__file__).read().split("OL.clear()\n# 0.")[0])
SES.update(klarnet=('female',-12,1.0,34,.10),kemence=('child',0,1.10,16,.12),kemence2=('child',0,1.06,16,.30),cura=('female',0,1.02,6,.12),baglama=('male',-12,1.0,8,.10),zurna=('child',0,1.16,46,.12),dem=('male',-12,.95,6,-.20),bas=('male',-24,.84,6,-.12))
BAND=dict(klarnet=(120,2600),kemence=(380,6500),kemence2=(380,6000),cura=(300,7000),baglama=(140,5200),zurna=(600,7500),dem=(100,2600))   # ağız biçimi: çalgıya göre parlaklık
KAY=[]
def saz(k,t,hece,N_,g,son=0.,cik=.006,sus=1.):   # son>0: tel gibi sönme hızı; sus<1: notalar arası kesik
    bd,ok,r,vb,pan=SES[k];st=12*np.log2(r);y=calis('notes',dict(bpm=BPM/r,lang='tr',lyrics=hece,notes=[[n+ok-st,d] for n,d in N_],vibrato=vb,t0=.3*r),bd)
    if r!=1: n_=int(len(y)/r);y=np.interp(np.arange(n_)*r,np.arange(len(y)),sosfilt(butter(6,min(.45*SR/r,20000),fs=SR,output='sos'),y) if r>1 else y)
    ham_=y.copy()
    if k in BAND: y=sosfilt(butter(2,BAND[k],'bandpass',fs=SR,output='sos'),y)
    if son or sus<1:
        z=np.zeros(len(y));q=.3
        for n,d in N_:
            i,j=int((q-.012)*SR),int((q+d*B-.012)*SR);x=np.arange(max(0,min(j,len(y))-i))/SR;e=np.minimum(1,x/cik)*(np.exp(-x*son) if son else 1.);L=d*B
            if sus<1: e=e*np.clip((L*sus-x)/.02,0,1)
            z[i:i+len(x)]=e*np.minimum(1,(len(x)-np.arange(len(x)))/(.004*SR));q+=d*B
        if son: z[int((q-.012)*SR):]=0
        y=y*z
    y=norm(y,.19);ekle('soz',y,t-.3,g,pan);KAY.append((k,ham_,N_,B,ok))
def tek_(de,uz,bd='male'):
    y=agizdavul(de,bd,1.)[:int(uz*SR)].copy();w=int(.005*SR);r=np.sqrt(np.convolve(y**2,np.ones(w)/w,'same'));y/=r.max();i=max(0,int(np.argmax(r>.25))-int(.003*SR));y=y[i:];m=len(y)//3;y[-m:]*=np.linspace(1,0,m)**2;return y
def vurus(t,desen,u,nota,g=1.,uz=.27):   # D düm  T ta  K tek  Ş kaşık (çift şak)  G büyük davul  Ç çubuk
    for i,c in enumerate(desen):
        o=t+i*u
        if c=='D': ekle('soz',tek_(f'm:{nota} . . .',uz)*.36,o,g*1.1,-.12);ekle('soz',tek_('B . . .',.10)*.36,o,g*.55)
        if c=='G': ekle('soz',tek_(f'm:{nota-5} . . .',.42)*.40,o,g*1.25,-.12);ekle('soz',tek_('B . . .',.16)*.40,o,g*1.0)
        if c=='T': ekle('soz',tek_('t . . .',.13)*.36,o,g*.36,.10)
        if c=='K': ekle('soz',tek_('! . . .',.12)*.36,o,g*.52,.10)
        if c=='Ş':
            for d,a in((0,.62),(.055,.34)): ekle('soz',tek_('! . . .',.07,'child')*.36,o+d,g*a,.35)
        if c=='Ç': ekle('soz',tek_('K . . .',.10)*.36,o,g*.50,.25)
M={};t=.02
def bolum(ad,bpm):
    global BPM,B,t
    BPM=bpm;B=60/bpm;M[ad]=[round(t,3),0]
def bitir(ad,s,ara=.55):
    global t
    M[ad][1]=round(t+s,3);t+=s+ara
d=lambda s:[(float(a),float(b)) for a,b in(x.split(':') for x in s.split())]
h=lambda n,*v:' '.join(v[i%len(v)] for i in range(n))
# 1 İstanbul 8 zamanlı: darbuka + klarnet (kaymalı, bağlı)
bolum('istanbul',116);u=B/2
for i in range(4): vurus(t+i*4*B,'D.TK.K..D.TKT K.'.replace(' ',''),B/4,[45,50,48,45][i])
n=d('69:1.5 72:.5 71:.5 69:.5 76:1 77:.25 76:.25 74:.5 72:.5 74:.5 76:2 74:.75 76:.25 72:.5 70.3:.5 69:.5 72:.5 71:1 69:.5 67:.5 69:3');saz('klarnet',t,'vü '+h(len(n)-1,'-'),n,1.15);bitir('istanbul',16*B*.99+.1)
# 2 Karadeniz 7/8 (2+2+3): kemençe çift ses + ayak vuruşu
bolum('karadeniz',196);u=B/2
for i in range(8): vurus(t+i*7*u,'D.K.DKK' if i%2==0 else 'D.K.DTK',u,[45,45,43,45][i%4],1.,.17)
m=['76:.5 74:.5 76:.5 77:.5 76:.5 74:.5 72:.5','74:.5 72:.5 74:.5 76:.5 74:.5 72:.5 71:.5','72:.5 71:.5 72:.5 74:.5 72:.5 71:.5 69:.5','71:.5 69:.5 71:.5 72:.5 69:1.5'];n=d(' '.join(m+m))
saz('kemence',t,'ni '+h(len(n)-1,'-'),n,1.05,sus=.90);saz('kemence2',t,'ni '+h(len(n)-1,'-'),[(a-5,b) for a,b in n],.55,sus=.90);bitir('karadeniz',56*u+.1)
# 3 Akdeniz kaşık havası 9/8 (2+2+2+3): cura (tel gibi) + kaşık
bolum('akdeniz',176);u=B/2
for i in range(4): vurus(t+i*9*u,'D.Ş.D.ŞŞŞ' if i%2==0 else 'D.Ş.Ş.DŞŞ',u,[45,43,48,45][i],1.,.2)
m=['69:.5 71:.5 72:.5 74:.5 76:.5 74:.5 72:.5 71:.5 72:.5','74:.5 72:.5 71:.5 72:.5 74:.5 72:.5 71:.5 69:.5 71:.5','72:.5 74:.5 76:.5 77:.5 76:.5 74:.5 72:.5 74:.5 72:.5','71:.5 72:.5 71:.5 69:.5 67:.5 71:.5 69:1.5'];n=d(' '.join(m))
saz('cura',t,h(len(n),'dın','dı','dın','rı'),n,1.25,son=9);saz('dem',t,h(18,'dın'),[(57,1.)]*18,.45,son=7);bitir('akdeniz',36*u+.1)
# 4 Halay 2/4: zurna + büyük davul
bolum('halay',126);u=B/4
for i in range(6): vurus(t+i*2*B,'G.ÇÇG.Ç.' if i%2==0 else 'G.ÇÇGÇÇÇ',u,43,.95)
n=d('76:.5 76:.25 77:.25 79:.5 77:.25 76:.25 74:.5 76:.25 77:.25 76:1 74:.5 74:.25 76:.25 77:.5 76:.25 74:.25 72:.5 74:.25 76:.25 74:1 72:.5 72:.25 74:.25 76:.5 74:.25 72:.25 71:.25 72:.25 71:.25 70:.25 69:1')
saz('zurna',t,'ni '+h(len(n)-1,'-','ri'),n,1.15);saz('dem',t,'mu '+h(5,'-'),[(57,2.)]*6,.42);bitir('halay',12*B+.1)
# 5 Ege zeybeği ağır 9/4: bağlama + ağır davul
bolum('ege',128)
for i in range(2): vurus(t+i*9*B,'G.K.K.G.G.K.K.G.KT'if i%2==0 else 'G.K.K.G.G.K.G.KTK.',B/2,45,1.)
n=d('69:1.5 67:.25 69:.25 72:1 71:.5 69:.5 74:1.5 72:.25 71:.25 72:1 71:.5 69:.5 69:1 76:1.5 74:.25 72:.25 74:1 72:.5 71:.5 72:.5 71:.25 69:.25 71:.5 67:.5 69:3')
saz('baglama',t,'da '+h(len(n)-1,'-'),n,1.35,son=3.2);saz('dem',t,h(18,'dın'),[(57,1.)]*18,.40,son=4);bitir('ege',18*B,.05)
SON=t;n=int(SON*SR);LL=int(.6*SR);ir=bp(rng.normal(size=LL),250,5500)*np.exp(-np.arange(LL)/SR*10);ir/=np.sqrt((ir**2).sum());assert n<N,(SON,N/SR)
m_=kn['soz'];m_=m_+.08*np.stack([fftconvolve(m_[:,c],ir)[:N] for c in(0,1)],1);mix=m_[:n].copy()
for a,b in M.values():   # bölümler eşit yükseklikte
    i,j=int(max(0,a-.02)*SR),int((b+.3)*SR);mix[i:j]*=.16/np.sqrt((m_[i:j]**2).mean())
mix=np.tanh(mix*1.25)/1.25;mix*=.78/abs(mix).max();mix[-int(.2*SR):]*=np.linspace(1,0,int(.2*SR))[:,None];assert np.isfinite(mix).all()
sf.write(B15+'/saz.wav',mix,SR);json.dump(M,open(B15+'/saz.json','w'));print('süre',round(SON,2),M)
import pyworld as pw
for k,y,N_,b_,ok in KAY:
    f,tm=pw.harvest(y.astype(float),SR,f0_floor=60,f0_ceil=1400,frame_period=5);q=.3;s=[]
    for nn,dd in N_:
        m=(tm>q+dd*b_*.45)&(tm<q+dd*b_*.95)&(f>0)
        if dd*b_>=.11 and m.sum()>2: s.append(float(69+12*np.log2(np.median(f[m])/440)-(nn+ok)))
        q+=dd*b_
    s=np.array(s);print(k,'medyan',round(float(np.median(s)),2),'en çok',round(float(abs(s).max()),2),'>.5:',int((abs(s)>.5).sum()),'/',len(s))
for ad,(a,b) in M.items():
    x=mix[int(a*SR):int(b*SR)].mean(1);P=abs(np.fft.rfft(x))**2;F=np.fft.rfftfreq(len(x),1/SR);e=np.array([np.sqrt((x[i:i+2205]**2).mean()) for i in range(0,len(x)-2205,2205)])
    print(ad,round(b-a,1),'sn rms',round(20*np.log10(np.sqrt((x**2).mean())),1),'bas/orta/tiz %',[round(100*P[(F>=p)&(F<q)].sum()/P.sum(),1) for p,q in((40,250),(250,2500),(2500,14000))],'sessiz 50ms',int((e<.003).sum()))
