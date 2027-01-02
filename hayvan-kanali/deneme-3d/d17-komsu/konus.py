"""Ücretsiz konuşma denemesi: Chimera Türkçe sesi + kişiye göre perde/boğaz ayarı (pyworld). Çıktı: $KON/<sıra>_<ad>.wav"""
import os,subprocess,sys,numpy as np,soundfile as sf,pyworld as pw
from concurrent.futures import ThreadPoolExecutor
CH='/tmp/claude-0/s/300773791732/scratchpad/chim/release/chimera';K=os.environ.get('KON','/tmp/claude-0/s/929839556212/scratchpad/kon')+'/'
# ad: (ağız, perde çarpanı, boğaz çarpanı (>1 ince), tonlama, hız)
SES=dict(sukran=('female',.93,.98,1.15,.92),hikmet=('male',1.0,.99,1.05,.90),sakir=('male',1.3,1.05,1.2,.90),nazli=('female',1.08,1.02,1.1,.92),cemal=('male',1.15,1.02,1.1,.95),riza=('male',.8,.93,1.,.9),mualla=('female',1.0,1.0,1.0,.90))
SOZ=[('sukran','Gece gece kim çalıyor bu klarneti!'),('hikmet','Klarnet yok ki teyze.'),('sakir','Beni mi sordunuz?'),('nazli','Seni soran yok Şakir.'),('sukran','Kesin şu davulu!'),('cemal','Duramıyorum teyze!'),('sukran','Beyefendi, siz bir şey söyleyin!'),('riza','Düm.'),('mualla','Teyze de banyoda türkü söylüyor.'),('sukran','Hangi türküyü söylüyorduk?')]
def yap(a):
    i,(ad,m)=a;b,p,f,ton,h=SES[ad];s=f'{K}{i}_{ad}';subprocess.run([CH,'render','turkish',s+'_ham',m,b],check=True,capture_output=True)
    x,q=sf.read(s+'_ham.wav');x=(x if x.ndim==1 else x.mean(1)).astype(float);f0,t=pw.harvest(x,q,f0_floor=55,f0_ceil=700);sp=pw.cheaptrick(x,f0,t,q);ap=pw.d4c(x,f0,t,q)
    v=f0>0;med=np.exp(np.log(f0[v]).mean());g=f0.copy();g[v]=med*p*(f0[v]/med)**ton
    n=sp.shape[1];k=np.arange(n);W=lambda z:np.array([np.interp(k/f,k,r) for r in z]);sp=np.exp(W(np.log(sp+1e-16)));ap=W(ap)
    if ad=='mualla': ap=np.clip(ap+.12,0,1);g[:]=np.where(g>0,g,0)
    y=pw.synthesize(g,sp,ap,q,frame_period=5/h);z=np.where(abs(y)>.02*abs(y).max())[0];y=y[z[0]:z[-1]];y=y/abs(y).max()*.8;sf.write(s+'.wav',y,q);return i,ad,round(len(y)/q,2),round(float(med*p))
if __name__=='__main__':
    for r in ThreadPoolExecutor(4).map(yap,enumerate(SOZ)): print(*r)
