"""Kadifeden Kesesi, dolu koro: ağızla ezgi girişi + bas + ağız darbukası + solist + büyük koro. Düzen bizim. Kullanım: ses3.py <tele klasörü>"""
import os,sys
B14=os.path.dirname(os.path.abspath(__file__));exec(open(B14+'/ses2.py').read().split("OL.clear();S_=.02")[0].replace("B14=os.path.dirname(os.path.abspath(__file__))","pass").replace('BPM=100.','BPM=116.'))
SES.update(k1=('male',-12,.96,18,-.55),k2=('female',0,1.04,30,.55),k3=('female',-12,.93,14,.30),k4=('male',-24,.92,10,-.30));KIM.update(k1='k1',k2='k2',k3='k3',k4='k4');SEK.update(k1=[],k2=[],k3=[],k4=[],davulcu=[])
KRM=['G','A','B','C','D','E','F','g'];NT.update(a=81,b=82.3);UC=dict(zip([67,69,70.3,71,72,74,76,77,79],[70.3,72,74,74,76,77,79,81,82.3]))
ucl=lambda P:(P[0],[(UC[n],d) for n,d in P[1]])
GIR=4;S_=.02;BT=lambda bar,vur=0:S_+(bar-17+GIR)*V(2)+V(vur)
AK='AADC'+'AADCDDCGAGCAGAAGGA'+'DDCGADCGAGGA'          # giriş 4 + 17..34 + 35..46
TR=dict(A=(69,72,76),D=(69,74,77),C=(67,72,76),G=(70.3,74,67))
def bas(t,kokler,g):   # dum · du dum dum
    N_=[];h=[]
    for x in kokler: r={'A':69,'D':74,'C':72,'G':67}[x];b=r+7 if r<70 else r-5;N_+=[(r,.75),(r,.25),(b,.5),(r,.5)];h+=['dum','du','dum','dum']
    cal('tencere',t,' '.join(h),N_,g)
def ped(k,t,kokler,i,g,hece='u'):   # koro altı: uzun 'uu'
    N_=[(TR[x][i],2.) for x in kokler];cal(k,t,' '.join([hece]*len(N_)),N_,g)
def ezgi(k,t,bar,g,uc=False):   # ağızla çalınan ezgi
    n=[q for b in bar for q in oku(D_[b][0])];n=[(UC[a],d) for a,d in n] if uc else n
    cal(k,t,' '.join(['du' if d>=.5 else ('du','ru')[i%2] for i,(a,d) in enumerate(n)]),n,g)
# giriş: 0. saniyede herkes içeride
t0=S_;davul(t0,AK[:4],.85,True,'davulcu');bas(t0,AK[:4],1.0)
ezgi('cay',t0,(17,18,19,20),1.15);ezgi('bardak',t0+.008,(17,18,19,20),.55,True);ezgi('k1',t0+.012,(17,18,19,20),.55);ezgi('cezve',t0+.01,(17,18,19,20),.45)
# 1-2: solist, kadın; altta bas + darbuka + uu
K=AK[4:22];davul(BT(17),K,.58,True,'davulcu');bas(BT(17),K,.62)
for k,i,g in(('k1',0,.20),('k3',1,.20),('k2',2,.13)): ped(k,BT(17),K,i,g)
soyle('cay',BT(17),cumle(17,18,19,20),1.35);soyle('cay',BT(21),cumle(21,22,23,24,251),1.35)
soyle('bardak',BT(25,1),cumle(252,26,27,28),1.25)
soyle('cay',BT(29),cumle(29,30),1.25);soyle('cezve',BT(29)+.01,cumle(29,30),.55)
for k,g,f in(('cay',1.15,0),('bardak',.55,1),('cezve',.60,0)): P=cumle(31,32,33,34);soyle(k,BT(31)+.006*f,ucl(P) if f else P,g)
# 3: nakarat, büyük koro
K=AK[22:];davul(BT(35),K,.72,True,'davulcu');bas(BT(35),K,.62)
N1,N2,N3,N4=cumle(352,36,37,38,391),cumle(352,36,41,38),cumle(431,44),cumle(45,46)
for k,g,d,f in(('cay',1.05,0,0),('bardak',.50,.008,1),('cezve',.55,.014,0),('k1',.62,.018,0),('k2',.34,.010,0),('k3',.40,.022,1),('k4',.50,.016,0)):
    for bar,vur,P in((35,1,N1),(39,1,N2),(43,0,N3),(45,0,N4)): soyle(k,BT(bar,vur)+d,ucl(P) if f else P,g)
SON=BT(47);n=int(SON*SR);LL=int(.7*SR);ir=bp(rng.normal(size=LL),250,5500)*np.exp(-np.arange(LL)/SR*8);ir/=np.sqrt((ir**2).sum());assert n+SR<N
m_=kn['soz'];m_=m_+.11*np.stack([fftconvolve(m_[:,c],ir)[:N] for c in(0,1)],1);k_=int(.5*SR);m_[:k_]+=m_[n:n+k_]
mix=m_[:n]*1.2;mix=mix/np.percentile(abs(mix),99.7)*.62;mix=np.tanh(mix*1.25)/1.25;mix*=.74/abs(mix).max();assert np.isfinite(mix).all()
sf.write(B14+'/kadife3.wav',mix,SR);json.dump(dict(sek=SEK,son=SON,B=B,bas17=BT(17)),open(HD+'/ses.json','w'));print('süre',round(SON,2))
for a,b,ad in((13,17,'giriş'),(17,25,'solist'),(25,29,'kadın'),(29,35,'ciğerimin'),(35,47,'nakarat')):
    x=mix[int(BT(a)*SR):int(BT(b)*SR)];print(ad,'rms',round(20*np.log10(np.sqrt((x**2).mean())),1))
import pyworld as pw
gor=set()
for k,P,y in OLC:
    if (k,P[0]) in gor: continue
    gor.add((k,P[0]));f,tm=pw.harvest(y.astype(float),SR,f0_floor=50,f0_ceil=1300,frame_period=5);q=.3;s=[]
    for nn,d in P[1]:
        m=(tm>q+d*B*.4)&(tm<q+d*B*.95)&(f>0)
        if d>=.5 and m.sum()>2: s.append(float(69+12*np.log2(np.median(f[m])/440)-(nn+SES[k][1])))
        q+=d*B
    s=np.array(s);print(k,P[0][:22],'| medyan sapma',round(float(np.median(s)),2),'en çok',round(float(abs(s).max()),2),len(s))
