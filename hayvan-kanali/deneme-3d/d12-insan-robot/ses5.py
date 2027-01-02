"""5 saniyelik hareketli deneme sesi: dudududu + 'Üsküdar'a gider iken'. Yalnız ağız sesi. Çıktı: ses5.wav, ses5.json"""
import os
BN=os.path.dirname(os.path.abspath(__file__));__file__=BN+'/../d10-mutfak/dudu_ses.py';exec(open(__file__).read().split("OL.clear()\n# 0.")[0])
AG5={k:np.zeros(400) for k in('cay','bardak','tencere','cezve')};_s5=soyle
def soyle(k,t,P,g=1.,**kw):
    e,y=_s5(k,t,P,g,**kw)
    if k in AG5 and g>.15:
        w=int(.022*SR);r=np.sqrt(np.convolve(y**2,np.ones(w)/w,'same'));i=((np.arange(400)/30-(t-.3))*SR).astype(int);v=np.where((i>=0)&(i<len(r)),r[np.clip(i,0,len(r)-1)],0);AG5[k]=np.maximum(AG5[k],np.clip(v/(np.percentile(r[r>.1*r.max()],85)),0,1))
    return e,y
t=.02
for k,r,g in(('tencere',(G,G),1.0),('cezve',(Bb,A_),.62),('bardak',(D,D),.46),('cay',(G,Fs-12),.55)): du(k,t,r,g)
vurgu(t,4,.8);t+=V(4)
P=(L1[0].split(' al dı')[0],L1[1][:10]);assert abs(sum(n[1] for n in P[1])-4)<.01,(P,sum(n[1] for n in P[1]))
soyle('cay',t,P,1.4);[du(k,t,(a,b),g) for k,a,b,g in(('tencere',G,G,.80),('cezve',Bb,A_,.36),('bardak',D,D,.24))];vurgu(t,4,.55)
SON=V(8)+.35;n=int(SON*SR);mix=kn['soz']*1.2+kn['efekt']*.32;mix=np.tanh(mix[:n]*1.5)/1.5;mix*=.74/abs(mix).max();q=int(.18*SR);mix[-q:]*=np.linspace(1,0,q)[:,None]
sf.write(BN+'/ses5.wav',mix,SR);json.dump(dict(son=SON,B=B,ag={k:[round(float(x),2) for x in v[:int(SON*30)+3]] for k,v in AG5.items()}),open(BN+'/ses5.json','w'));print(SON,[round(float(v[:160].mean()),2) for v in AG5.values()])
