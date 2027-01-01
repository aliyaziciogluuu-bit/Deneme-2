"""Ninenin doğal konuşma sesini (nineA.wav) kendi ezgimizin notalarına oturtur: ünlüler uzar, kayma, çarpma ve titreme eklenir."""
import numpy as np,soundfile as sf,pyworld as pw
from scipy.signal import resample_poly
KT=54;SG=1.5                     # karar sesi Fa#3; ikinci derece çeyrek ses pes (segâh tadı)
D={0:0,1:SG,2:3,3:5,4:7,5:9}
# (hece, başlangıç, ünlü başı, ünlü sonu, bitiş, [(derece, vuruş)...])
H=[('ye',6.30,6.36,6.46,6.49,[(4,1.)]),('yav',6.49,6.56,6.72,6.90,[(3,.5)]),('rum',6.90,6.98,7.08,7.16,[(4,.5)]),('ye',7.16,7.24,7.50,7.62,[(3,.5),(2,.25),(3,.25),(2,.5),(1,.5)]),
   ('bir',7.64,7.70,7.76,7.84,[(2,.5)]),('lok',7.84,7.88,7.95,8.08,[(3,.5)]),('ma',8.08,8.14,8.23,8.28,[(2,.5)]),('da',8.28,8.33,8.40,8.43,[(1,.5)]),('ha',8.43,8.48,8.60,8.63,[(2,.5)]),('ye',8.63,8.69,8.88,9.02,[(1,.5),(2,.25),(1,.25),(0,1.5)])]
def nota(d): return KT+D[d]
def soyle(yol,B,SR=44100,H=H):
    x,q=sf.read(yol);x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,SR,q).astype(float);fp=5.0;f,t=pw.harvest(x,SR,f0_floor=90,f0_ceil=450,frame_period=fp);sp=pw.cheaptrick(x,f,t,SR);ap=pw.d4c(x,f,t,SR)
    src=[];per=[];ses=[]
    for hi,(h,a,v0,v1,b,N) in enumerate(H):
        sure=sum(n for _,n in N)*B;bas=min(v0-a,.085);son=min(b-v1,.07);orta=max(.06,sure-bas-son);M=int(round(sure*1000/fp));u=np.arange(M)*fp/1000
        src+=list(np.interp(u,[0,bas,bas+orta,sure],[a,v0,v1,b]));p=np.zeros(M);z=0
        for j,(d,n) in enumerate(N):
            i0=int(z*B*1000/fp);i1=M if j==len(N)-1 else int((z+n)*B*1000/fp);k=(np.arange(i1-i0))*fp/1000;m=nota(d);e=np.full(i1-i0,float(m))
            if n>=.5: e+=1.5*np.exp(-((k-.07)/.03)**2)*(j==0 and n>=1)                       # çarpma
            e+=.42*np.sin(2*np.pi*5.4*k)*np.clip((k-.16)/.18,0,1)*(n>=.5);p[i0:i1]=e;z+=n
        per+=list(p);ses+=list((u>=bas-.01)&(u<=bas+orta))
    src=np.array(src);per=np.array(per);g=np.hanning(23);g/=g.sum();per=np.convolve(np.pad(per,11,'edge'),g,'valid');per[-30:]-=np.linspace(0,1.2,30)
    i=np.clip(src*1000/fp,0,len(f)-1.001);a=i.astype(int);w=(i-a)[:,None];S=np.exp(np.log(sp[a])*(1-w)+np.log(sp[a+1])*w);A=ap[a]*(1-w)+ap[a+1]*w
    from scipy.ndimage import gaussian_filter1d as gf,maximum_filter1d as mx
    S=np.exp(gf(np.log(S),3.2,axis=0))                       # heceler arası tını geçişi yumuşar
    en=np.sqrt(S.sum(1));he=np.percentile(en,70);S*=(np.clip(he/gf(mx(en,3),2),.5,9)**1.7)[:,None]   # hece aralarındaki çukurlar dolar
    ses=np.ones(len(src),bool)                               # ses hiç kopmaz
    vo=(f[a]>0)|np.array(ses);F=np.where(vo,440*2**((per-69)/12),0);A[np.array(ses)]=np.minimum(A[np.array(ses)],.35);y=pw.synthesize(F,S.copy(order='C'),A.copy(order='C'),SR,fp)
    # ünlülerde ses düzeyini dengele
    w=int(.03*SR);e=np.sqrt(np.convolve(y**2,np.ones(w)/w,'same'))+1e-6;h=np.percentile(e,80);y*=np.clip((h/e)**.6,.5,2.5);y[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR));return y,F
if __name__=='__main__':
    y,F=soyle('nineA.wav',.5);sf.write('/tmp/claude-0/s/300773791732/scratchpad/koro/insan/turku.wav',y/abs(y).max()*.8,44100);print(len(y)/44100)
