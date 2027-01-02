"""Konser sesi: yalnız türkü, 30 vuruş, döngü vuruşa oturur. Çıktı: konser.wav, konser.json"""
import os
B8=os.path.dirname(os.path.abspath(__file__));__file__=B8+'/../d7-koro/bolum_ses.py';exec(open(__file__).read().split("def nine(")[0])
O['B']=B;V=lambda v:v*B
def el(t,g=.30):   # el çırpma
    for d in(0,.012,.021): x=tt(.09);ekle('efekt',bp(rng.normal(size=len(x)),800,3800)*np.exp(-x*60),t+d,g,rng.uniform(-.4,.4))
# BUM ve düşüş
x=tt(.9);ekle('efekt',np.sin(2*np.pi*np.cumsum(48+95*np.exp(-x*30))/SR)*np.exp(-x*5),0,1.5);ekle('efekt',tokmak(1.3),0,1.2)
y=agizdavul('B>','male',.88);ekle('soz',y/abs(y).max()*.9,0,1.,-.1)
cal('zirt',.03,'hey',[(D,.9)],.85);O['agiz']['zirt'].append([.03,[.9]*16])
for i,d in enumerate((.52,.60,.68,.78)): ekle('efekt',tokmak(.6),d,.7)
zurna(V(1),[(D,.25),(C,.25),(Bb,.25),(A_,.25)],.6)
t=V(2);soyle('zirt',t,L1,1.2);gum(t,[G,G,C,G],.62);sipdam(t,8,.6);zurna(t+7*B,[(Bb,.25),(A_,.25),(G,.5)],.60);keman(t+4*B,[(Eb,2.),(D,2.)],.38)
t=V(10);gum(t,[G,G],.85);zurna(t,SAZ+SAZ2,.80);sipdam(t,4,.8);keman(t,[(G,2.),(D,2.)],.30)
for i in range(4): el(t+(i+.5)*B,.45)
t=V(14);soyle('miril',t,L2,1.3);soyle('zirt',t+.01,L2,.45);gum(t,[G,G,D-12,G],.62);sipdam(t,8,.6);keman(t,[(Bb,2.),(G,2.),(Fs-12,2.),(G,2.)],.33);zurna(t+6.75*B,[(C,.25),(Bb,.25),(A_,.25),(G,.25)],.5)
t=V(22);soyle('miril',t,L2,1.1);soyle('zirt',t+.01,L2,1.05);gum(t,[G,G,D-12,G],.85);sipdam(t,8,.9);keman(t,[(Bb,2.),(G,2.),(Fs-12,2.),(G,2.)],.40);zurna(t,L2[1][:11],.42)
for i in range(8): el(t+(i+.5)*B,.40)
SON=V(30);O['son']=SON;n=int(SON*SR);LL=int(.5*SR);ir=bp(rng.normal(size=LL),250,6000)*np.exp(-np.arange(LL)/SR*12);ir/=np.sqrt((ir**2).sum())
yk=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir)[:N] for c in(0,1)],1)
mix=yk(kn['soz'],.10)*1.2+yk(kn['efekt'],.10)*.50;mix[:int(.6*SR)]+=mix[n:n+int(.6*SR)];mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.72/abs(mix).max()   # kuyruk başa sarılır: dikişsiz döngü
sf.write(B8+'/konser.wav',mix,SR);json.dump(O,open(B8+'/konser.json','w'));print('süre',round(SON,3))
