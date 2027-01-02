"""Kadifeden Kesesi ses denemesi. Ezgi: anonim türkü (eser sahibi bilinmiyor), nota okuması kolaynota.com; düzen bizim. Yalnız ağız sesi. Kullanım: ses.py <tele klasörü>"""
import os,sys,shutil
B14=os.path.dirname(os.path.abspath(__file__));HD=sys.argv[1];os.makedirs(HD,exist_ok=True)
__file__=B14+'/../d10-mutfak/dudu_ses.py';exec(open(__file__).read().split("OL.clear()\n# 0.")[0])
BPM=110.;B=60/BPM;_c0=calis;SN=[None]
KIM=dict(cay='solist',bardak='kadin',tencere='bas',cezve='genc');SEK={v:[] for v in KIM.values()};OLC=[]
def calis(*a):
    y=_c0(*a)
    if a[0]=='notes':
        ad=GC+hashlib.md5(repr(a).encode()).hexdigest()[:12]
        if not os.path.exists(ad+'.tele'):
            r=subprocess.run([CH,'render','notes',ad+'.json',ad+'_t',a[2],'--tele',ad+'.tele'],capture_output=True,text=True);assert not r.returncode,r.stderr
        SN[0]=ad+'.tele'
    return y
_s0=soyle
def soyle(k,t,P,g=1.,**kw):
    e,y=_s0(k,t,P,g,**kw);f=os.path.basename(SN[0]);shutil.copy(SN[0],HD+'/'+f);SEK[KIM[k]].append(dict(f=f,t=round(t-.3,4),r=SES[k][2]))
    if len(P[1])>8 and not P[0].startswith('du'): OLC.append((k,P,y))
    return e,y
NT=dict(G=67,A=69,B=70.3,H=71,C=72,D=74,E=76,F=77,g=79)   # B: uşşağın hafif tiz si bemolü
def oku(s):   # "E2 F1" = mi sekizlik, fa onaltılık (1 = çeyrek vuruş)
    return [(NT[x[0]],int(x[1:])*.25) for x in s.split()]
D_={17:("E2 F1 g1 F2 E2","Ka di - - -"),18:("E2 E1 F1 E2 D2","fe den - - -"),19:("D2 E1 F1 E2 D2","ke se - - -"),20:("E1 D1 C1 D1 C4","si - - - -"),
21:("D2 E1 F1 E2 D2","Kah - - ve -"),22:("E1 D1 D1 C1 D4","den - - - ge"),23:("E1 D1 C1 D1 C2 D2","lir - - - se -"),24:("D1 C1 B1 A1 B2 C1 D1","si - - - - - -"),251:("C1 B1 A2","- - -"),252:("C2 D2","O tur"),
26:("D4 D2 H2","muş ku -"),27:("C3 D1 C1 B1 B1 A1","mar - oy - - -"),28:("A8","nar"),29:("D2 D1 C1 B2 B1 A1","Ci - - ğe - -"),30:("A2 A1 G1 A4","ri - - min"),31:("E3 D1 D2 D1 C1","Ah - ci ğe -"),32:("B1 A1 B2 C4","ri - - min"),33:("D2 D1 C1 B2 B1 A1","kö - - şe - -"),34:("A4","si"),
352:("C2 D2","A man"),36:("D1 E1 D1 C1 D4","yol - - - la"),37:("E1 D1 C1 D1 C2 D2","Bey - oğ - lu na"),38:("D1 C1 B1 A1 B2 C1 D1","yol - - - la - -"),391:("C1 B1 A2","- - -"),
41:("E1 D1 C1 D1 C2 D2","Ka - dı - kö ye"),431:("C1 B1 A2 A4","yol - - la"),44:("B4 C4","yol la"),45:("D2 D1 C1 B2 B1 A1","yar - - yol - -"),46:("A6","la")}
def cumle(*o):
    n=[];h=[]
    for i in o: a=oku(D_[i][0]);b=D_[i][1].split();assert len(a)==len(b),(i,len(a),len(b));n+=a;h+=b
    return (' '.join(h),n)
K1=dict(A=(69,72,76),D=(74,69,74),C=(72,67,76),G=(67,70.3,74))
def alt(t,kokler,g=1.,kim=('tencere','cezve','bardak')):
    for k,i,q in zip(('tencere','cezve','bardak'),range(3),(.80,.34,.20)):
        if k in kim: du(k,t,[K1[x][i] for x in kokler],q*g)
OL.clear();S_=.02;BT=lambda bar,vur=0: S_+V(4)+(bar-17)*V(2)+V(vur)     # ölçü başı
# 0. saniye: hep birden dudududu
for k,i,g in(('tencere',0,1.),('cezve',1,.62),('bardak',2,.46)): du(k,S_,[K1['A'][i]]*2,g)
du('cay',S_,(69,67),.55);vurgu(S_,4,.8)
tum=('tencere','cezve','bardak')
# 1: solist
soyle('cay',BT(17),cumle(17,18,19,20),1.35);soyle('cay',BT(21),cumle(21,22,23,24,251),1.35);alt(BT(17),'AADC'+'DDCG');alt(BT(25),'A',.9,('tencere','cezve'));vurgu(BT(17),18,.5)
# 2: kadın sorar, solist cevap verir
soyle('bardak',BT(25,2-1),cumle(252,26,27,28),1.25);alt(BT(26),'GCA',.95,('tencere','cezve'));vurgu(BT(26),6,.5)
soyle('cay',BT(29),cumle(29,30),1.3);soyle('cay',BT(31),cumle(31,32),1.3);soyle('cezve',BT(31)+.012,cumle(31,32),.6);alt(BT(29),'GA',1.,tum);alt(BT(31),'AG',1.,('tencere','bardak'));vurgu(BT(29),8,.55)
soyle('cay',BT(33),cumle(33,34),1.3);soyle('bardak',BT(33)+.01,cumle(33,34),.7);alt(BT(33),'G',1.,('tencere','cezve'))
# boşlukta dudududu + dum
for k,i,g in(('tencere',0,1.1),('cezve',1,.6)): cal(k,BT(34),'dum dum du du du du',[(K1['A'][i],.5)]*2+[(K1['A'][i],.25)]*4,g)
vurgu(BT(33),4,.7)
# 3: nakarat, hep birlikte
N1,N2,N3,N4=cumle(352,36,37,38,391),cumle(352,36,41,38),cumle(431,44),cumle(45,46)
for k,g,d in(('cay',1.2,0),('bardak',.72,.01),('cezve',.62,.015)):
    for bar,vur,P in((35,1,N1),(39,1,N2),(43,0,N3),(45,0,N4)): soyle(k,BT(bar,vur)+d,P,g)
soyle('cay',BT(35),('hey',[(74,1.)]),.9);du('tencere',BT(35),[K1[x][0] for x in 'DDCGADCGAG'],1.);vurgu(BT(35),20,.85);soyle('tencere',BT(45),N4,1.1);vurgu(BT(45),3,.9)
SON=BT(47);n=int(SON*SR);LL=int(.30*SR);ir=bp(rng.normal(size=LL),250,6000)*np.exp(-np.arange(LL)/SR*17);ir/=np.sqrt((ir**2).sum())
assert n+SR<N,(n,N)
yk=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
mix=yk(kn['soz'],.07)*1.2+yk(kn['efekt'],.06)*.34;k_=int(.4*SR);mix[:k_]+=mix[n:n+k_];mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.74/abs(mix).max()
assert np.isfinite(mix).all();sf.write(B14+'/kadife.wav',mix,SR);json.dump(dict(sek=SEK,son=SON,B=B,bas17=BT(17)),open(HD+'/ses.json','w'));print('süre',round(SON,2),'hece',round(B/4,3),'tampon',N/SR)
for a,b,ad in((0,17,'giriş'),(17,25,'solist'),(25,29,'kadın'),(29,35,'ciğerimin'),(35,47,'nakarat')):
    x=mix[int((0 if a==0 else BT(a))*SR):int(BT(b)*SR)];print(ad,'rms',round(20*np.log10(np.sqrt((x**2).mean())),1))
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
