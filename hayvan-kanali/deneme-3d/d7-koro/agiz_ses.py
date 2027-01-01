"""Ağız çalgılı deneme: Zırt ve Mırıl söyler; Güm ağızla davul/bas, Cırt ağızla zurna, Şıp ağızla keman ve damla. Çalgı kaydı yok. Çıktı: deneme2.wav, deneme2.json"""
import os
B7=os.path.dirname(os.path.abspath(__file__));exec(open(B7+'/deneme_ses.py').read().split("t=.25;KON={}")[0])
def cal(k,t,heceler,notalar,g,**k_): return soyle(k,t,(heceler,notalar),g,yaz=False,**k_)
# makam kökleri: 2 vuruşluk ölçü başına bas notası
def agizdavul(desen,beden,r=1.):   # Chimera'nın ağız davulu; r<1 daha iri gövde
    d=GC+'bb_'+hashlib.md5(repr((desen,beden,r,BPM)).encode()).hexdigest()[:10];os.makedirs(d,exist_ok=True)
    if not os.path.exists(d+'/pattern.wav'):
        q=subprocess.run([CH,'render','beatbox',d,desen,beden,str(BPM/r),'1'],capture_output=True,text=True)
        if q.returncode: raise SystemExit(q.stderr+q.stdout)
    y,q=sf.read(d+'/pattern.wav');y=y if y.ndim==1 else y.mean(1);y=resample_poly(y,SR,q) if q!=SR else y
    if r!=1: n_=int(len(y)/r);y=np.interp(np.arange(n_)*r,np.arange(len(y)),y)
    return y[int((.2/r-.004)*SR):]   # ilk vuruş her zaman 0,2. saniyede
def gum(t,kok,g=1.):   # bum-mırıltı-tıs / pıf (2 vuruşluk kalıp); mırıltı bas notasını tutar
    st=-12*np.log2(.88);de=' | '.join(f'B> m:{k} . t Pf m:{k} B t'.replace('{k}','') for k in [int(round(r-24+st)) for r in kok])
    y=agizdavul(de,'male',.88);y=y/abs(y).max()*.95;ekle('soz',y,t,g,-.35)
def sipdam(t,n,g=.5):   # dudak şapırtısı: damla
    y=agizdavul(' '.join(['. . P! .','. . P! P!'][i%2] for i in range(n)),'child');ekle('soz',y/abs(y).max()*.45,t+.5*B,g,.30)
def zurna(t,N_,g=.62):
    h=[];v=('di','ri');[h.append(v[i%2]) for i in range(len(N_))];cal('cirt',t,' '.join(h),N_,g)
def keman(t,N_,g=.50): cal('sip',t,'vu '+' '.join('-' for _ in N_[1:]),N_,g)
SAZ=[(D,.25),(Eb,.25),(D,.25),(C,.25),(Bb,.25),(A_,.25),(Bb,.25),(C,.25)];SAZ2=[(D,.25),(Eb,.25),(D,.25),(C,.25),(Bb,.25),(A_,.25),(G,.5)]
OL.clear();t=.25
# tek tek tanıtım
a=t;gum(t,[G,G]);OL.append(['gum',a,a+4*B]);t+=4*B+.3
a=t;zurna(t,SAZ+SAZ2,.95);OL.append(['cirt',a,a+4*B]);t+=4*B+.3
a=t;keman(t,[(G,.5),(Bb,.5),(D,1.),(C,.5),(Bb,.5),(A_,1.)],.95);sipdam(t,4,1.);OL.append(['sip',a,a+4*B]);t+=4*B+.35
K0=t;gum(t,[G,G],.80);zurna(t,SAZ+SAZ2,.70);sipdam(t,4);t+=4*B;M0=t
# 1. dize Zırt, aralara Cırt'ın zurnası
soyle('zirt',t,L1,1.15);gum(t,[G,G,C,G],.62);sipdam(t,8,.6);zurna(t+7*B,[(Bb,.25),(A_,.25),(G,.5)],.60);keman(t+4*B,[(Eb,2.),(D,2.)],.33);t+=8*B
# 2. dize: Mırıl (Zırt alttan)
soyle('miril',t,L2,1.25,kay=0);soyle('zirt',t+.01,L2,.62);gum(t,[G,G,D-12,G],.62);sipdam(t,8,.6);keman(t,[(Bb,2.),(G,2.),(Fs-12,2.),(G,2.)],.33);zurna(t+6.5*B,[(D,.25),(C,.25),(Bb,.25),(A_,.25),(G,.5)],.50);t+=8*B
horla(t+.15,.75);t+=1.45;cal('gum',t,'düm',[(G,1.)],1.);t+=.8
SON=t;n=int(SON*SR);LL=int(.5*SR);ir=bp(rng.normal(size=LL),250,6000)*np.exp(-np.arange(LL)/SR*12);ir/=np.sqrt((ir**2).sum())
yk=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
mix=yk(kn['soz'],.10)*1.2+yk(kn['efekt'],.08)*.30;mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.84/abs(mix).max();mix[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))[:,None]
sf.write(B7+'/deneme2.wav',mix,SR);json.dump(dict(ol=OL,son=SON,M0=M0,K0=K0,B=B),open(B7+'/deneme2.json','w'));print('süre',round(SON,2))
# denge: her sesin türkü bölümündeki payı
