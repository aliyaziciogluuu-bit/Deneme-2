"""Koro bölümü ilk kare denemesi. kullanım: ilkkare.py KLASÖR boy% örnek"""
import sys,os
B7=os.path.dirname(os.path.abspath(__file__));A7=sys.argv[1:];sys.argv=['x',A7[0],'[]',A7[1],A7[2]]
exec(open(B7+'/../d6-zirt-3/film.py').read().split("cam=bpy.data.cameras.new('c')")[0].replace("os.path.dirname(os.path.abspath(__file__))","'%s/../d6-zirt-3'"%B7))
exec("def terlik"+open(B7+'/tanitim.py').read().split("def terlik",1)[1].split("K=[gum")[0])
for o in bpy.data.objects:   # eski sahneden yalnız kapı/bahçe ve nine kalır
    if o.type in('LIGHT','CAMERA'): continue
    k=o
    while k.parent: k=k.parent
    kal=(k==nk_) or (abs(k.location.x-KX)<.01 and k.type=='EMPTY' and k not in(kk_,dk_,zk,kz))
    o.hide_render=not kal
for o,_ in KP: gizle(o,True)
for o in bpy.data.objects:
    if o.type=='MESH' and len(o.data.vertices)==4 and o.location.y>2: o.hide_render=True
duzlem(40,20,(KX,8,6),isik('9DB4C4'),(math.pi/2,0,0))
for x,z,s in((-1.6,4.1,1.),(-.5,4.5,1.2),(.9,4.6,1.)): grup(lambda:[kure(r,(a,0,b),isik('C3D0D9'),0,(1,.3,.8)) for a,b,r in((-.45,0,.34),(0,.12,.46),(.5,0,.36))],(KX+x,7,z),s=s)
# nine: terliği kaldırmış
def agz(ac,kp,a,genis=1.,w=1.): gizle(ac,a<.12);gizle(kp,a>=.12);ac.scale=(w*(.75+.35*a),1,max(.25,1.25*a*genis))
def nine():
    nk_.location=(KX+.62,.28,.10);nk_.rotation_euler=(0,0,-.05)
    nr.poz([(.30,-.06,.98),(.56,-.16,1.14),(.60,-.22,1.52)]);nl.poz([(-.30,-.06,.98),(-.50,-.12,.84),(-.34,-.34,.70)])
    nb.location=(0,-.06,1.43);nb.rotation_euler=(.10,0,-.05);bak(NG,-.15,-.40,0,1.05);agz(nac,nkp,1.,1.25,1.35)
    for s,o in zip((-1,1),nks):
        gizle(o,True);grup(lambda s=s:kas(0,0,0,.075,s*.034,'8F8780',.021,.008),(s*.145,-.425,.165),par=nb)   # kızgın kaş
    grup(terlik('E4574F','FFD34A'),(.64,-.30,1.72),(1.25,0,-.35),1.75,par=nk_)
nine()
_u=uzayli;EKS={}
def uzayli(*a,**k): k.update(EKS);return _u(*a,**k)
CM=duz('7A5230')
def camur(r,f,a,b,c,L):
    for x,z,q in L:
        y=-b*math.sqrt(max(.02,1-(x/a)**2-(z/c)**2));o=kure(q,(x,y,z),CM,.006,(1.15,.35,.9));o.parent=f
    for i in range(11): o=kure(random.uniform(.045,.085),(random.uniform(-.24,.24),random.uniform(-.34,-.26),random.uniform(.03,.11)),CM,.006,(1.1,.6,.8));o.parent=r
SON7=[]
def koy(fn,x,y,L,a=.48,b=.42,c=.43,s=1.,**k):
    global EKS
    EKS=k;on=set(bpy.data.objects);fn(x);yeni_=[o for o in bpy.data.objects if o not in on];r=[o for o in yeni_ if o.parent is None and o.name.startswith('u')][0];r.location.y=y;r.scale=[v*s for v in r.scale]
    f=[o for o in r.children if abs(o.location.z-1.0)<.10 and o.type=='EMPTY'][0];camur(r,f,a,b,c,L);return r
random.seed(3)
koy(gum,KX-.27,-.35,[(-.30,.20,.09),(.36,-.02,.07),(.02,.30,.06),(.25,.22,.05)],.56,.44,.37,s=.66,bak_=(.45,.35))
koy(sip,KX+.97,-.40,[(-.16,.26,.07),(.30,-.22,.07),(-.33,-.12,.05)],s=.66,bak_=(-.45,.45))
koy(miril,KX-.20,-1.35,[(-.33,-.10,.08),(.28,-.24,.07),(.33,.05,.05)],s=.60)
koy(zirt,KX+.42,-1.20,[(.34,.10,.08),(-.30,.16,.065),(-.14,-.33,.055)],s=.64,bak_=(.05,.50),agz_='ters',agy=-.24,kasac=(.045,.05),kollar=[[(.19,-.02,.56),(.42,-.20,.50),(.52,-.44,.66)],[(-.19,-.02,.56),(-.42,-.16,.60),(-.44,-.20,.84)]])
koy(cirt,KX+1.13,-1.35,[(.24,.24,.07),(-.28,-.10,.06)],.40,.39,.51,s=.66,bak_=(-.20,.45))
# yağmur, su birikintisi
for i in range(110):
    x,y,z=KX+random.uniform(-1.3,2.0),random.uniform(-2.3,-.3),random.uniform(0,3.0);l=random.uniform(.10,.24)
    if .05<x-KX<1.0 and 1.0<z<2.1: continue   # ninenin yüzü açık kalsın
    boru([(x,y,z),(x-.18*l,y,z-l)],.0065,isik('DDEFFB'),0)
for x,y,r in((-.2,-1.75,.32),(.75,-2.0,.40),(1.3,-1.1,.25)): kure(r,(KX+x,y,-.005),isik('B9D3E2'),.008,(1.3,.6,.05))
for x,y,r in((.15,-1.72,.13),(.62,-1.80,.17),(-.35,-1.75,.15),(1.15,-1.78,.14),(.10,-.75,.12),(.72,-.62,.13),(.42,-1.32,.26),(-.20,-1.42,.24),(1.04,-1.42,.24)): kure(r,(KX+x,y,.0),CM,.006,(1.25,.62,.05))
for x,z in((.30,.02),(.52,.05),(.44,-.02)): kure(.055,(KX+x,-.16,.06+z),CM,.006,(1.3,.5,.7))
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False
S.cycles.use_adaptive_sampling=False;kamera((KX+.42,0,float(A7[3])),-90,float(A7[4]),float(A7[5]))
os.makedirs(A7[0],exist_ok=True);S.render.filepath=A7[0]+'/ilk%s.png'%A7[6];bpy.ops.render.render(write_still=True);print('TAMAM')
