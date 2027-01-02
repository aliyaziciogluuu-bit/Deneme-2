"""İnsana benzeyen robotların gövdeleri: yumuşak birleşimli hacimler → üçgen ağ (npz). Ön taraf -y, kafa yüksekliği ~1."""
import numpy as np,sys
from skimage.measure import marching_cubes
A=lambda *x:np.array(x,float)
def el(P,c,r): q=P-A(*c);r=A(*r);k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/r**2,axis=-1)+1e-9;return k0*(k0-1)/k1
def kap(P,a,b,r0,r1=None):
    a,b=A(*a),A(*b);r1=r0 if r1 is None else r1;d=b-a;h=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-h[...,None]*d,axis=-1)-(r0+(r1-r0)*h)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def bir(L,k):
    d=L[0]
    for e in L[1:]: d=smin(d,e,k)
    return d
cik=lambda a,b,k:-smin(-a,b,k)
def ag(f,lo,hi,v):
    G=[np.arange(l,h+v,v) for l,h in zip(lo,hi)];P=np.stack(np.meshgrid(*G,indexing='ij'),-1).astype(np.float32);D=f(P);V,F,_,_=marching_cubes(D,0,spacing=(v,)*3);return V+A(*lo),F
MW,MZ=.175,-.175   # gülen ağız: yarı genişlik, üst kenar
def agiz2(x,z,ac,bu=0.):   # D biçimli gülüş (2B işaretli uzaklık)
    w=MW+bu;h=.055+.085*ac+bu;e=(np.hypot(x/w,(z-MZ-1.1*x*x*np.clip(.9-ac*1.6,0,1))/h)-1)*min(w,h);return -smin(-e,-(z-MZ-bu-1.3*x*x),.02)
def kafa(ac,en,cene,burun):
    def f(P):
        ya=lambda x,y,z,r:smin(el(P,(x,y,z),r),el(P,(-x,y,z),r),.01)
        d=bir([el(P,(0,.03,.08),(.445*en,.42,.42)),el(P,(0,-.04,-.17),(.365*en*cene**.3,.345,.27+.03*ac)),ya(.20*en,-.205,-.145,(.15,.135,.12))],.10)
        d=smin(d,kap(P,(0,.05,-.35),(0,.05,-.92),.185*cene**.4,.195*cene**.4),.045)
        d=cik(d,ya(.165,-.475,.055,(.115,.105,.115)),.05);d=smin(d,el(P,(0,-.435,-.075),(.060*burun,.062,.050*burun)),.02)
        a=np.maximum(agiz2(P[...,0],P[...,2],ac),P[...,1]+.17);d=cik(d,a,.018)
        ku=ya(.455*en,.05,-.01,(.050,.055,.095));ku=cik(ku,ya(.50*en,.02,-.005,(.035,.035,.060)),.015);return smin(d,ku,.03)
    return ag(f,(-.58,-.56,-.92),(.58,.52,.56),.0125)
def el_(egik):   # sağ el: bilek (0,0,0), parmaklar +z, baş parmak +x, avuç -y; egik: parmak kıvrımı 0..1
    def f(P):
        L=[el(P,(0,0,.19),(.115,.048,.14)),kap(P,(0,0,-.06),(0,0,.10),.062,.075)];d=bir(L,.05)
        for i,(x,u) in enumerate(((.082,.19),(.030,.215),(-.024,.20),(-.075,.155))):
            a=A(x,0,.29-.012*abs(i-1));y=(x+.0)*1.1;e=egik*1.25;b=a+u*.48*A(y,-np.sin(e*.8),np.cos(e*.8));c=b+u*.52*A(y*.6,-np.sin(e*1.9),np.cos(e*1.9));d=smin(d,np.minimum(kap(P,a,b,.037,.034),kap(P,b,c,.034,.028)),.016)
        a=A(.085,-.01,.12);b=A(.165,-.035-.03*egik,.215);c=A(.185-.05*egik,-.06-.05*egik,.31);return smin(d,np.minimum(kap(P,a,b,.044,.038),kap(P,b,c,.038,.030)),.03)
    return ag(f,(-.24,-.36,-.14),(.30,.12,.60),.0095)
def govde(om,ir,kd=0):   # om: omuz yarı genişliği, ir: irilik
    def f(P):
        d=bir([el(P,(0,.10,-1.52),(.52*ir,.27*ir,.46)),el(P,(0,.10,-2.15),(.42*ir*(1-.10*kd),.245*ir,.62)),kap(P,(-om,.12,-1.27),(om,.12,-1.27),.155*ir**.5),kap(P,(0,.13,-.92),(0,.12,-1.25),.215)],.14)
        if kd: d=smin(d,el(P,(0,-.02,-1.62),(.34,.20,.20)),.16)
        d=smin(d,el(P,(0,.10,-2.75),(.46*ir,.28*ir,.42)),.12);return np.maximum(d,P[...,2]+.93)
    return ag(f,(-1.05,-.45,-3.1),(1.05,.62,-.85),.022)
def yelek(om,ir):
    def f(P):
        d=bir([el(P,(0,.10,-1.52),(.52*ir,.27*ir,.46)),el(P,(0,.10,-2.15),(.42*ir,.245*ir,.62)),kap(P,(-om*.82,.12,-1.25),(om*.82,.12,-1.25),.16*ir**.5)],.14)-.030
        ac=np.abs(P[...,0])-(.10+.16*np.clip((P[...,2]+1.75)/.65,0,1));on=np.where(P[...,1]<.02,-ac,-1.);d=np.maximum(d,on);d=np.maximum(d,np.abs(P[...,0])-om*.90);return np.maximum(np.maximum(d,P[...,2]+1.08),-2.55-P[...,2])
    return ag(f,(-1.0,-.45,-2.65),(1.0,.62,-.95),.020)
R={}
def koy(ad,m,ac=None):
    if ac: V=m[0];R[ad+'_a']=np.where(V[:,1]<-.12,agiz2(V[:,0],V[:,2],ac)-.006,1.).astype('f4')
    R[ad+'_v'],R[ad+'_f']=m[0].astype('f4'),m[1].astype('i4');print(ad,len(m[0]))
if __name__=='__main__':
    koy('k_solist',kafa(1.,1.,1.,1.),1.);koy('k_bas',kafa(.8,1.06,1.35,1.35),.8);koy('k_kadin',kafa(.95,.97,.85,.80),.95);koy('k_genc',kafa(1.1,.98,.9,1.),1.1)
    koy('el_acik',el_(.12));koy('el_yum',el_(.95));koy('g_solist',govde(.60,1.));koy('g_bas',govde(.72,1.22));koy('g_kadin',govde(.50,.84,1));koy('g_genc',govde(.56,.90));koy('y_solist',yelek(.60,1.));koy('y_bas',yelek(.72,1.22))
    np.savez_compressed(sys.argv[1],**R)
