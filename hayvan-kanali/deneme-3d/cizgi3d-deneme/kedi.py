"""Çizgi 3D kedi yavrusu: her karede uzaklık alanından (SDF) yeniden örülen tek parça beden."""
import numpy as np
from skimage.measure import marching_cubes
def boy(v): return np.sqrt(np.einsum('...i,...i->...',v,v))
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def cone(p,a,b,ra,rb):
    a=np.asarray(a,p.dtype);b=np.asarray(b,p.dtype);d=b-a;t=np.clip(((p-a)@d)/(d@d+1e-9),0,1)
    return boy(p-a-t[...,None]*d)-(ra+(rb-ra)*t),t
def elip(p,c,r):
    q=(p-np.asarray(c))/np.asarray(r); n=boy(q); return (n-1)*min(r)
def rot(yaw=0,pitch=0,roll=0):
    c,s=np.cos,np.sin
    Z=np.array([[c(yaw),-s(yaw),0],[s(yaw),c(yaw),0],[0,0,1]]);Y=np.array([[c(pitch),0,s(pitch)],[0,1,0],[-s(pitch),0,c(pitch)]]);X=np.array([[1,0,0],[0,c(roll),-s(roll)],[0,s(roll),c(roll)]])
    return Z@Y@X
def kafa(p,kulak=0.):
    d=elip(p,(0,0,0),(.27,.315,.265))
    ay=np.abs(p[...,1]); q=np.stack([p[...,0],ay,p[...,2]],-1)
    d=smin(d,elip(q,(.06,.17,-.09),(.18,.16,.14)),.08)
    d=smin(d,elip(q,(.255,.05,-.10),(.075,.075,.06)),.055)
    d=smin(d,elip(p,(.225,0,-.165),(.06,.06,.045)),.07)
    e=q.copy(); e[...,0]=(e[...,0]+.02)*2.3
    k=kulak
    e1,_=cone(e,(0,.175,.17),(-.10*k*2.3,.245+.09*k,.46-.10*k),.115,.018); e1=e1*.6
    return smin(d,e1,.075)
def yuzey(y,z,kulak=0.):
    xs=np.linspace(.6,0,1200);P=np.stack([xs,np.full_like(xs,y),np.full_like(xs,z)],-1)
    return xs[np.argmax(kafa(P)<0)]
def ik(h,f,l1,l2,yon):
    h=np.array(h,float);f=np.array(f,float);d=f-h;L=np.linalg.norm(d);L2=min(L,(l1+l2)*.999);a=(l1*l1-l2*l2+L2*L2)/(2*L2);b=np.sqrt(max(l1*l1-a*a,0));u=d/L
    s=np.array([yon,0,0.]);s-=u*(s@u);s/=np.linalg.norm(s)+1e-9
    return h+u*a+s*b
def puruzsuz(v,f,tur=12):
    # kıymık üçgenleri yok eder: hacmi koruyan (Taubin) yumuşatma
    from scipy.sparse import coo_matrix,diags
    e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);n=len(v)
    M=coo_matrix((np.ones(len(e)*2,np.float32),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr();M.data[:]=1
    M=diags(1/np.maximum(np.asarray(M.sum(1)).ravel(),1))@M
    for _ in range(tur):
        for k in(.55,-.57): v=v+k*(M@v-v)
    return v
def kur(poz,vox=.013):
    """poz: ayak(4x3: ön sol, ön sağ, arka sol, arka sağ), govde_z, egim, kafa_c, kafa_R, kuyruk (nx3), kulak"""
    lo=np.array([-1.25,-.75,-.03]);hi=np.array([1.05,.62,2.12])
    ax=[np.arange(lo[i],hi[i],vox) for i in range(3)]
    G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32)
    def alan(p,ayri=False):
        gz=poz['gz'];eg=poz['egim'];parts=[];ek={}
        A=np.array([-.36,0,gz-eg]);B=np.array([.20,0,gz+eg])
        d,t=cone(p,A,B,.215,.20);g2,_=cone(p,A+[.05,0,-.03],B+[-.06,0,-.02],.215,.205);body=smin(d,g2,.05)
        ek['tb']=t
        K=poz['kc'];n,_=cone(p,B+[.02,0,.03],K+np.array([-.06,0,-.10]),.17,.17)
        D=smin(body,n,.10);bel=[];
        for i,f in enumerate(poz['ayak']):
            s=1 if i%2==0 else -1
            if i<2: h=B+[.02,s*.105,-.05];k=ik(h,f+[0,0,.05],.19,.20,-1);r=(.095,.066,.060)
            else: h=A+[.0,s*.115,-.02];k=ik(h,f+[0,0,.05],.20,.21,1);r=(.135,.085,.062)
            a,_=cone(p,h,k,r[0],r[1]);b,_=cone(p,k,f+[0,0,.06],r[1],r[2]);l=smin(a,b,.03)
            pw=elip(p,f+[.035,0,.05],(.095,.074,.055));l=smin(l,pw,.05)
            bel.append(l);D=smin(D,l,.075)
        T=poz['kuyruk'];tl=None;tt=None
        for j in range(len(T)-1):
            u0,u1=j/(len(T)-1),(j+1)/(len(T)-1);r=lambda u:.058+.018*np.sin(u*np.pi)*1.0
            c,t=cone(p,T[j],T[j+1],r(u0),r(u1));
            if tl is None: tl,tt=c,u0+t*(u1-u0)
            else: m=c<tl;tt=np.where(m,u0+t*(u1-u0),tt);tl=np.minimum(tl,c)
        D=smin(D,tl,.05)
        ph=(p-K)@poz['kR'];h=kafa(ph,poz['kulak']);D=smin(D,h,.05)
        if not ayri: return D
        return D,body,n,bel,tl,tt,h,ph,ek
    # kaba örgüde uzak hücreleri atla
    c=4;Gc=G[::c,::c,::c];Dc=alan(Gc);D=np.full(G.shape[:3],1.,np.float32)
    up=np.kron(Dc,np.ones((c,c,c)))[:G.shape[0],:G.shape[1],:G.shape[2]];m=np.abs(up)<vox*c*2.4+.03
    D[m]=alan(G[m]);D[~m]=np.sign(up[~m])*.2
    v,f,nn,_=marching_cubes(D,0);v=puruzsuz(v*vox+lo,f)
    for _ in range(2):   # gerçek yüzeye oturt: kenar çizgisi kareden kareye titremez
        h=.004;d0=alan(v);g=np.stack([alan(v+np.eye(3)[k]*h)-d0 for k in range(3)],-1)/h
        st=d0/np.maximum((g*g).sum(-1),.05);v=v-np.clip(st,-vox*.6,vox*.6)[:,None]*g
    v=puruzsuz(v,f,4)
    D,body,neck,bel,tl,tt,h,ph,ek=alan(v,True)
    parts=np.stack([np.minimum(body,neck+.01)]+bel+[tl,h],-1);w=parts.argmin(-1);yk=np.exp(-(parts-parts.min(-1,keepdims=True))/.012);yk/=yk.sum(-1,keepdims=True);CZ=np.full(parts.shape,-1.);BZ=np.full(parts.shape,-1.)
    N=len(v);cz=np.full(N,-1.);bz=np.full(N,-1.);pe=np.full(N,-1.)
    gz=poz['gz'];x,y,z=v.T
    # gövde
    u=x+.05*np.sin(9*np.abs(y)+1);CZ[:,0]=np.minimum(np.sin(u*30)-.45,(z-gz-.02+.05*np.sin(u*15))*7)
    BZ[:,0]=np.maximum(.17-np.linalg.norm((v-[.42,0,gz-.06])*[1,1,.62],axis=1),(-(z-gz)-.165))*6
    for i in range(4):
        f0=poz['ayak'][i];hz=z-f0[2];BZ[:,1+i]=((.105 if i<2 else .115)+.012*np.sin(x*40)-hz)*8
        CZ[:,1+i]=np.minimum(np.sin(hz*46+(.9 if i<2 else 0))-.55,(hz-.17)*8)
    CZ[:,5]=np.minimum(np.sin(tt*30)-.25,(.80-tt)*8);BZ[:,5]=(tt-.84)*8
    m=w==6;X,Y,Z=ph.T;aY=np.abs(Y)
    aln=np.maximum(.020-np.abs(aY-.0)-.0,.017-np.abs(aY-.085-.25*(Z-.15)))
    aln=np.minimum(aln*40,(Z-.125-aY*.25)*12);aln=np.minimum(aln,(.255-Z)*30)
    yan=np.maximum(.013-np.abs(Z+.03-.35*(aY-.25)),.013-np.abs(Z+.10-.25*(aY-.25)))*45;yan=np.minimum(yan,(aY-.235)*14);yan=np.minimum(yan,(X+.10)*12)
    ark=np.minimum(np.sin(Z*34)-.5,(-.04-X)*10)
    CZ[:,6]=np.maximum(np.maximum(aln,yan),ark)
    agz=1-np.sqrt((aY/.135)**2+((Z+.125)/.085)**2);serit=np.minimum((.030-.12*np.maximum(Z+.05,0)-aY)*12,(.13-Z)*8)
    BZ[:,6]=np.where(X>.05,np.maximum(agz*2,serit),-1);cz=(np.clip(CZ,-.6,.6)*yk).sum(-1);bz=(np.clip(BZ,-.6,.6)*yk).sum(-1)
    kk=poz['kulak'];ey=.175+(.07+.09*kk)*np.clip((Z-.17)/.29,0,1);ic=np.minimum((.068*(1-np.clip((Z-.2)/.215,0,1))-np.abs(aY-ey))*30,(Z-.205)*20);ic=np.minimum(ic,(X+.03+.10*kk*np.clip((Z-.17)/.29,0,1))*60)
    pe[m]=ic[m]
    return v,f,cz,bz,pe
