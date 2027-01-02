"""Birinci tarz: daha insan oranlı, çenesi ve boğazı cam. Ağız açıklığı durumlarıyla. model1.py / model2 durumları → npz"""
import sys,os
from concurrent.futures import ProcessPoolExecutor
exec(open(os.path.dirname(os.path.abspath(__file__))+'/model.py').read().split("if __name__")[0]);AG=-.265
def kafa1(ac,en,cene,burun):
    w,h=.118,.030+.060*ac
    def f(P):
        ya=lambda x,y,z,r:smin(el(P,(x,y,z),r),el(P,(-x,y,z),r),.01)
        d=bir([el(P,(0,.06,.17),(.355*en,.43,.36)),el(P,(0,-.09,-.13-.02*ac),(.265*en,.30,.34)),el(P,(0,-.27,-.40-.05*ac),(.125*cene,.11,.09)),ya(.185*en,-.235,-.06,(.11,.10,.09)),el(P,(0,-.345,.125),(.21,.07,.05))],.10)
        d=smin(d,kap(P,(0,.10,-.35),(0,.15,-1.0),.165*cene**.5,.185*cene**.5),.07);d=cik(d,ya(.135,-.455,.035,(.088,.095,.062)),.045)
        d=smin(d,kap(P,(0,-.375,.09),(0,-.475,-.085),.026,.046*burun),.045);d=smin(d,ya(.045*burun,-.435,-.105,(.036,.040,.030)),.025)
        q=P-A(0,-.385,AG);t=np.hypot(q[...,0]/w,q[...,2]/h);d=smin(d,np.hypot((t-1)*min(w,h)*1.15,q[...,1]-1.65*q[...,0]**2)-.012,.028)
        d=cik(d,el(P,(0,-.42,AG),(w*.86,.20,h*.84)),.012)
        ku=ya(.345*en,.07,-.02,(.036,.075,.115));ku=cik(ku,ya(.385*en,.04,-.01,(.030,.040,.075)),.015);return smin(d,ku,.03)
    V,F=ag(f,(-.5,-.62,-1.0),(.5,.56,.60),.0125);t=np.hypot(V[:,0]/(w+.020),(V[:,2]-AG)/(h+.020));return V,F,np.where(V[:,1]<-.30,(t-1)*.1+.013,1.)
def kafa2(ac,*a): V,F=kafa(ac,*a);return V,F,np.where(V[:,1]<-.12,agiz2(V[:,0],V[:,2],ac)-.006,1.)
DUR={1:(-.25,.15,.5,.85,1.2),2:(-.40,.0,.35,.7,1.05)};OL={1:dict(solist=(1.,1.,1.),bas=(1.10,1.30,1.30),kadin=(.93,.80,.78),genc=(.97,.90,1.05)),2:dict(solist=(1.,1.,1.),bas=(1.06,1.35,1.35),kadin=(.97,.85,.80),genc=(.98,.9,1.))}
def is_(q): s,k,i=q;return q,(kafa1 if s==1 else kafa2)(DUR[s][i],*OL[s][k])
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:
        for (s,k,i),(V,F,a) in e.map(is_,[(s,k,i) for s in(1,2) for k in OL[s] for i in range(5)]): n=f'{s}{k}{i}';R[n+'_v'],R[n+'_f'],R[n+'_a']=V.astype('f4'),F.astype('i4'),a.astype('f4')
    np.savez(sys.argv[1],**R);print('kafa',len(R))
