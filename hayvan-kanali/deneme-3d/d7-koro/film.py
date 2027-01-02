"""Koro bölümü. kullanım: film.py ÇIKTI "[kareler]" boy% örnek"""
import sys,os
B7=os.path.dirname(os.path.abspath(__file__))
exec(open(B7+'/../d6-zirt-3/film.py').read().split("cam=bpy.data.cameras.new('c')")[0].replace("os.path.dirname(os.path.abspath(__file__))","'%s/../d6-zirt-3'"%B7))
bpy.context.view_layer.update()
def orta(o):
    V=[v.co for v in o.data.vertices] if o.type=='MESH' else [q.co for sp in o.data.splines for q in(sp.bezier_points or sp.points)] if o.type=='CURVE' else []
    return o.matrix_world@(sum((Vector(v[:3]) for v in V),Vector())/len(V)) if V else Vector((0,0,99))
CCK=[o for o in bpy.data.objects if (lambda w:abs(w.x-KX-.70)<.2 and abs(w.y+1.6)<.2 and w.z<.6)(orta(o))]
GKY=[o for o in bpy.data.objects if o.type=='MESH' and len(o.data.vertices)==4 and o.matrix_world.translation.y>2]
q_="def terlik"+open(B7+'/tanitim.py').read().split("def terlik",1)[1].split("K=[gum")[0]
def degis(a,b):
    global q_
    assert q_.count(a)==1,(a,q_.count(a));q_=q_.replace(a,b)
AK=[]
degis("    for s in(-1,1): grup(lambda s=s:kas(0,0,0,.060,-s*kasac[0]","    KS=[grup(lambda s=s:kas(0,0,0,.060,-s*kasac[0]")
degis("(s*(ga+.015),-.385,kasz+kasac[1]),par=f)","(s*(ga+.015),-.385,kasz+kasac[1]),par=f) for s in(-1,1)]")
degis("    a=grup(lambda:agiz(0,0,.072,'ac') if agz_=='ac' else agiz(0,0,.060,agz_),(0,-.405,agy),par=f);a.scale=(agb[0],1,agb[1])\n","""    a=grup(lambda:agiz(0,0,.072,'ac'),(0,-.405,agy-.01),par=f);kp=grup(lambda:agiz(0,0,.060,'gul' if agz_=='ac' else agz_),(0,-.405,agy),par=f);KL=[]
    SS=[grup(lambda s=s:(kure(.15,(0,0,0),T,.011),kure(.05,(s*.03,-.137,.0),isik('FF9FB8'),0,(1,.3,.7))),(s*.27*kafa[0]/1.1,-.27,agy+.02),par=f) for s in(-1,1)]
""")
degis("k=Kol(.046,T,T,.062,r,parmak=True);k.poz(P)","k=Kol(.046,T,T,.062,r,parmak=True);k.poz(P);KL.append(k)")
degis("    return r,f,T,T2\n","    AK.append(dict(r=r,f=f,G=G,a=a,kp=kp,ks=KS,kz=KS[0].location.z,ss=SS,kol=KL,P=kollar,agb=agb,w=kafa[0],fz=f.location.z));return r,f,T,T2\n")
# Zırt'ın kasketi: öne eğik, tepesi dolgun, siperliği belirgin
degis("grup(lambda:(kes(kure(.33,(0,.02,.35),duz('7A6A58'),.012,(1.10,1.05,.50)),(0,0,-.02),(0,0,-1)),kure(.20,(0,-.27,.345),duz('65574A'),.010,(1.2,.85,.20))),(0,0,0),par=f)",
 "grup(lambda:(kes(kure(.34,(0,.03,.33),duz('7A6A58'),.012,(1.08,1.08,.66)),(0,0,-.03),(0,0,-1)),kure(.21,(0,-.30,.335),duz('4E4238'),.011,(1.15,.95,.17)),boru([(-.30,-.13,.345),(0,-.335,.375),(.30,-.13,.345)],.018,duz('4E4238'),0),kure(.035,(0,.03,.555),duz('4E4238'),.008)),(0,0,0),par=f)")
exec(q_);O=json.load(open(B7+'/bolum.json'));SON=O['son'];NK=int(round(SON*FPS));B=O['B']
CM=duz('7A5230')
def camur(c,a,b,z_,L):
    for x,z,q in L:
        y=-b*math.sqrt(max(.02,1-(x/a)**2-(z/z_)**2));o=kure(q,(x,y,z),CM,.006,(1.15,.35,.9));o.parent=c['f']
    for i in range(11): o=kure(random.uniform(.045,.085),(random.uniform(-.24,.24),random.uniform(-.34,-.26),random.uniform(.03,.11)),CM,.006,(1.1,.6,.8));o.parent=c['r']
random.seed(3);C={}
for ad,fn,a,b,z_,s,L in(('gum',gum,.56,.44,.37,.66,[(-.30,.20,.09),(.36,-.02,.07),(.02,.30,.06),(.25,.22,.05)]),('sip',sip,.48,.42,.43,.66,[(-.16,.26,.07),(.30,-.22,.07),(-.33,-.12,.05)]),('miril',miril,.48,.42,.43,.60,[(-.33,-.10,.08),(.28,-.24,.07),(.33,.05,.05)]),('zirt',zirt,.48,.42,.43,.64,[(.34,.10,.08),(-.30,.16,.065),(-.14,-.33,.055)]),('cirt',cirt,.40,.39,.51,.66,[(.24,.24,.07),(-.28,-.10,.06)])):
    fn(0);c=C[ad]=AK[-1];c['s']=c['r'].scale[0]*s;camur(c,a,b,z_,L)
Z3=[o for o in C['miril']['r'].children if o.location.z>1.6];TRL=[o for o in C['zirt']['r'].children if o.location.x>.5][0];TKM=[o for o in C['gum']['r'].children if o.location.x>.4 and o.type=='EMPTY' and abs(o.location.z-.74)<.01][0]
nter=grup(terlik('E4574F','FFD34A'),(0,0,0),s=1.75,par=nk_)
nkz=[grup(lambda s=s:kas(0,0,0,.075,s*.034,'8F8780',.021,.008),(s*.145,-.425,.165),par=nb) for s in(-1,1)]
def kalp():
    def o_(k,c,y):
        bm=bmesh.new();v=[bm.verts.new((k*.010*16*math.sin(u)**3,y,k*.010*(13*math.cos(u)-5*math.cos(2*u)-2*math.cos(3*u)-math.cos(4*u)))) for u in[2*math.pi*i/40 for i in range(40)]];bm.faces.new(v);me=bpy.data.meshes.new('k');bm.to_mesh(me);return yeni('k',me,isik(c),0,False)
    o_(1.16,'1B1230',.01);o_(1.,'FF5A7E',0);o_(.35,'FFB3C4',-.01).location=(-.05,0,.05)
KLP=[grup(kalp) for _ in range(4)]
# yağmur, çamur, gökyüzü
random.seed(3);YG=[(boru([(0,0,0),(-.03,0,-.17)],.0065,isik('DDEFFB'),0),random.uniform(-1.5,2.2),random.uniform(-2.3,-.3),random.uniform(0,3.2)) for _ in range(120)]
def yer():
    for x,y,r in((-.2,-1.75,.32),(.75,-2.0,.40),(1.3,-1.1,.25)): kure(r,(x,y,-.005),isik('B9D3E2'),.008,(1.3,.6,.05))
    for x,y,r in((.15,-1.72,.13),(.62,-1.80,.17),(-.35,-1.75,.15),(1.15,-1.78,.14),(.10,-.75,.12),(.72,-.62,.13),(.42,-1.32,.26),(-.20,-1.42,.24),(1.04,-1.42,.24)): kure(r,(x,y,0),CM,.006,(1.25,.62,.05))
    duzlem(40,20,(0,8,6),isik('9DB4C4'),(math.pi/2,0,0))
    for x,z,s in((-1.6,4.1,1.),(-.5,4.5,1.2),(.9,4.6,1.)): grup(lambda:[kure(r,(a,0,b),isik('C3D0D9'),0,(1,.3,.8)) for a,b,r in((-.45,0,.34),(0,.12,.46),(.5,0,.36))],(x,7,z),s=s)
yr=grup(yer,(KX,0,0))
# ---- oda
IX=70.
def oda():
    im=Image.new('RGB',(1500,1300),'#F6DFB4');d=ImageDraw.Draw(im)
    for x in range(0,1500,100): d.rectangle([x,0,x+48,1300],fill='#F1D39D')
    d.rectangle([0,1090,1500,1130],fill='#B87B49');d.rectangle([0,1130,1500,1300],fill='#D9A56B')
    d.rectangle([120,330,470,760],fill='#7A4B2C');d.rectangle([150,360,440,730],fill='#9DB4C4');d.rectangle([287,360,303,730],fill='#7A4B2C');d.rectangle([150,535,440,550],fill='#7A4B2C')
    d.rectangle([1030,330,1290,640],fill='#8E5A35');d.rectangle([1055,355,1265,615],fill='#FFF3DC');d.ellipse([1110,400,1210,500],fill='#F6C9A4');d.pieslice([1085,500,1235,680],180,360,fill='#8E5FB5');d.rectangle([1055,615,1265,640],fill='#8E5A35')
    duzlem(3.6,3.12,(0,1.1,1.56),resm('odad',im),(math.pi/2,0,0));im=Image.new('RGB',(1200,900),'#C98E58');d=ImageDraw.Draw(im)
    for y in range(0,900,90): d.line([(0,y),(1200,y)],fill='#A8713F',width=6)
    duzlem(5,4,(0,-.9,0),resm('odaz',im));duzlem(5,7,(0,-2.4,2.72),isik('E6CFA6'),(math.pi,0,0))
    im=Image.new('RGB',(1000,640),'#B5303A');d=ImageDraw.Draw(im);d.rectangle([40,40,960,600],outline='#FFE0A0',width=18);d.rectangle([90,90,910,550],fill='#2F5F8A')
    for i in range(5): x=170+165*i;d.polygon([(x,180),(x+70,320),(x,460),(x-70,320)],fill=['#F2C14E','#E4574F'][i%2],outline='#FFF3DC',width=10)
    duzlem(2.0,1.55,(0,-.95,.012),resm('hali',im))
grup(oda,(IX,0,0))
def ayakizi(): kure(.062,(0,0,0),CM,0,(.85,.2,1.15));kure(.040,(0,0,-.095),CM,0,(.9,.2,.9))
IZ=[grup(ayakizi,(IX-.86+.15*i+(.05 if i%2 else -.05),1.07,.50+.29*i),(0,.35*(1 if i%2 else -1)+.3,0),1.5) for i in range(8)]
LK=[kure(r,(IX+x,y,.02),CM,.006,(1.3,.9,.06)) for x,y,r in((-.45,-1.35,.20),(.42,-1.40,.22),(-.10,-1.55,.17),(.05,-1.05,.24),(.62,-1.0,.15))]
SCR=[[(kure(random.uniform(.03,.06),(0,0,0),CM,.006),random.uniform(-1.6,1.6),random.uniform(-.5,.3),random.uniform(1.4,2.6)) for _ in range(7)] for _ in range(5)]
IZI=sun.copy() if hasattr(sun,'copy') else None
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False
# sabit gizlilik: eski sahnenin kişileri ve eşyaları
for o in bpy.data.objects:
    if o.type in('LIGHT','CAMERA'): continue
    k=o
    while k.parent: k=k.parent
    x=k.matrix_world.translation.x if k.type=='EMPTY' else k.location.x
    if k in(nk_,yr) or k in[c['r'] for c in C.values()] or k in KLP or k in LK or k in IZ or any(k is y[0] for y in YG) or any(k is z[0] for s in SCR for z in s): continue
    if k.type=='EMPTY' and (abs(k.location.x-KX)<.01 or abs(k.location.x-IX)<.01) and k not in(kk_,dk_,zk,kz): continue
    gizle(o,True)
for o in GKY: o.hide_render=True
for k in bpy.data.objects:
    if k.type=='EMPTY' and abs(k.location.x-IX)<.01:
        for o in k.children_recursive: o.visible_shadow=False
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.lens=50;cam.sensor_height=30
def ag(k,t):
    v=0.
    for t0,L in O['agiz'][k]:
        i=(t-t0)*30
        if 0<=i<len(L)-1: j=int(i);v=max(v,lerp(L[j],L[j+1],i-j))
    return v
def agz(ac,kp,a,genis=1.,w=1.): gizle(ac,a<.12);gizle(kp,a>=.12);ac.scale=(w*(.75+.35*a),1,max(.25,1.25*a*genis))
karis=lambda P,Q,g:[lerp(arr(*a),arr(*b),g) for a,b in zip(P,Q)]
X=KX;c2,c3,m0,m4,m6,c5,c6,tr_=[O[k] for k in('c2','c3','m0','m4','m6','c5','c6','ter')]
CK=[('kapi',0,c2),('gum',c2,c3),('ikili',c3,m0),('koro',m0,m4),('miril',m4,m6),('hepsi',m6,c5),('erit',c5,c6),('dal',c6,SON+.01)]
KM=dict(kapi=((X+.42,0,.98),12,6.3,(X+.42,0,1.0),12,5.9),gum=((X+.42,-1.2,.66),5,3.5,(X+.42,-1.2,.68),5,3.0),ikili=((X+.42,-1.2,.66),5,3.45,(X+.42,-1.2,.64),5,3.1),koro=((X+.44,-.6,.88),9,6.2,(X+.44,-.6,.82),9,5.5),
 miril=((X+.42,-1.2,.66),5,3.1,(X+.42,-1.2,.68),5,2.6),hepsi=((X+.44,-.6,.80),9,5.5,(X+.44,-.6,.88),9,6.1),erit=((X+.52,0,1.34),2,4.2,(X+.52,0,1.42),2,3.6),dal=((IX,0,1.16),5,6.9,(IX,0,1.16),5,6.5))
YR=dict(kapi=dict(gum=(-.27,-.35),sip=(.97,-.40),miril=(-.20,-1.35),zirt=(.42,-1.20),cirt=(1.13,-1.35)),gum=dict(gum=(.42,-1.2)),ikili=dict(cirt=(.15,-1.25),sip=(.70,-1.15)),
 koro=dict(gum=(-.30,-.55),sip=(.94,-.80),miril=(.00,-1.35),zirt=(.50,-1.40),cirt=(1.20,-1.35)),miril=dict(miril=(.42,-1.2)),erit={},dal={k:(0,0) for k in C});YR['hepsi']=YR['koro']
AY=lambda P:[(-x,y,z) for x,y,z in P]
DUS=dict(gum=(0,(-.52,-.65)),miril=(1,(.16,-1.55)),sip=(2,(.80,-.95)),zirt=(3,(.34,-1.50)),cirt=(4,(.40,-.2)))
def kare(i):
    t=i/FPS;n,a,b=[c for c in CK if c[1]<=t][-1];g=min(1,(t-a)/(b-a));q=t-a;gs=g*g*(3-2*g);bt=(t-c2)/B
    hx,e1,d0,hy,e2,d1=KM[n];h=lerp(arr(*hx),arr(*hy),gs);d=lerp(d0,d1,gs);el=lerp(e1,e2,gs)
    if n=='kapi': h=h+arr(0,0,.035*math.exp(-q*8)*math.cos(q*42))
    if n=='dal':
        for s in O['dus']+[tr_+.20]:
            if t>=s: h=h+arr(0,0,.045*math.exp(-(t-s)*11)*math.cos((t-s)*45))
        if t>tr_: w=sm(tr_,tr_+.25,t);h=lerp(h,arr(IX,0,1.10),w);d=lerp(d,6.0,w);w=sm(tr_+.32,tr_+.75,t);h=lerp(h,arr(IX+.20,-.4,.95),w);d=lerp(d,5.0,w)
    e_=math.radians(el);cp=h+d*arr(0,-math.cos(e_),math.sin(e_));co.location=cp;co.rotation_euler=(Vector(h)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
    ic=n=='dal'
    for o,x,y,z in YG:
        z=(z-t*6.)%3.2;o.location=(KX+x,y,z);o.hide_render=ic or (n in('kapi','erit') and .0<x<1.12 and .9<z<2.2) or (n in('koro','hepsi') and .15<x<1.0 and 1.1<z<2.1)
    # ---------- uzaylılar
    for k,c in C.items():
        v=k in YR[n];r,f=c['r'],c['f'];gizle(r,not v)
        if not v: continue
        x,y=YR[n][k];s=c['s'];sq=1.;L_,R_=[list(p) for p in(c['P'][1],c['P'][0])];bx,bz,kp=0,.05,0.;bu=1.;rx=ry=rz=0.;ks=0.;dz=0.;rr=[0,0,0];fa=.37+.13*len(k)+.07*ord(k[0]);bl=(t*fa+.2)%1<.03
        m=ag(k,t);env=m if k in('gum','cirt','sip') else 0
        if n=='kapi':   # nine bağırır: irkilir, büzülür, sonra ayağına bakar
            u=math.exp(-q*3.2);sh=.012*math.sin(t*38+ord(k[1]))*(.35+u);r.location.x=0;dz=0;sq=1-.05*u-.015*math.sin(t*7+ord(k[0]));rz=.02*math.sin(t*5+ord(k[0]));rr=[0,sh*1.6,0];bx=.25*((.42-x)/.7);bz=.45;bu=1.06;ks=.03
            w=sm(1.25,1.55,q);bz=lerp(bz,-.75,w);bx=lerp(bx,0,w);rx=.16*w
            if k=='miril': bz=-.15;ry=.20
            if k=='zirt': L_=[(-.19,-.02,.56),(-.42,-.16,.60),(-.44,-.20,.84)]
            if k=='cirt': m=.75*(1-w)
            if k=='cirt': L_,R_=[[(px,py,pz+.05*math.sin(t*16)) if j==2 else (px,py,pz) for j,(px,py,pz) in enumerate(P)] for P in(L_,R_)]
        elif not ic:
            bo=abs(math.sin(bt*math.pi+(.4 if k in('sip','miril') else 0)));sq=1-.045*(1-bo);dz=.03*bo;ry=.07*math.sin(bt*math.pi/1.);bx=.12*math.sin(bt*math.pi/2)
        if k=='gum' and not ic and n!='kapi':
            vr=math.exp(-((bt*2)%1)*5);R_[2]=(.36-.10*vr,-.50,.80-.24*vr);R_[1]=(.52,-.20,.58);TKM.location=arr(*R_[2])+arr(0,-.03,.02);TKM.rotation_euler=(.5+.9*vr,-.45,0)
        elif k=='gum': TKM.location=(.46,-.47,.74);TKM.rotation_euler=(0,.35,0)
        if k=='zirt': TRL.location=(.53,-.50,.84);TRL.rotation_euler=(1.35,0,.25)
        if k=='zirt' and n in('koro','hepsi'):
            u=bt*math.pi;R_[2]=(.50+.10*math.sin(u),-.42,.78+.14*abs(math.cos(u)));R_[1]=(.42,-.20,.56);TRL.location=arr(*R_[2])+arr(.01,-.06,.18);TRL.rotation_euler=(1.35,.35*math.sin(u),.25);L_=[(-.19,-.02,.56),(-.38,-.16,.56),(-.44-.05*math.sin(u),-.30,.74+.10*abs(math.cos(u)))]
        if k=='cirt' and n!='kapi' and not ic:   # elleri boru gibi ağzında
            w=min(1,env*1.5) if n!='ikili' else 1;j=.02*math.sin(t*26);R_=karis(R_,[(.16,-.02,.56),(.30,-.28,.66),(.10,-.58,.86+j)],w);L_=karis(L_,[(-.16,-.02,.56),(-.30,-.30,.66),(-.08,-.70,.84-j)],w);rx=-.14*w;bz=.3;ks=.05*env
        if k=='sip' and n!='kapi' and not ic:   # keman çalar gibi
            u=math.sin(bt*math.pi);L_=[(-.18,-.02,.56),(-.40,-.16,.54),(-.36,-.36,.70)];R_=[(.18,-.02,.56),(.34,-.24,.56),(.06+.20*u,-.44,.66-.05*u)];ry=-.20+.05*u;kp=.15;bz=-.1
        if k=='miril' and not ic:
            kp=1. if n=='koro' else 0.;ry=(.20 if n in('kapi','koro') else .05)+.06*math.sin(bt*math.pi/2);bu=1
            if n=='miril': w=sm(.0,.18,q);kp=1-w;bz=lerp(-.25,-.55,w);bx=0;ry=lerp(.22,.03,w)
            if n=='hepsi': bz=.1
        if n=='hepsi':   # "çamur": ayaklar havada
            bo=abs(math.sin(bt*math.pi));dz=.12*bo;sq=1+.05*bo-.06*(1-bo);rr=[0,.07*math.sin(bt*math.pi),0]
        r.location=(KX+x,y,dz);r.rotation_euler=rr
        for o in Z3:
            o.location.y=-.2
            if k=='miril': gizle(o,not(n in('kapi','koro')))
        if ic:
            j,(px,py)=DUS[k];td=O['dus'][j];u=(t-td+.30)/.30;bo=max(0,1-(t-td)*5)
            if u<0: gizle(r,True);continue
            u=min(1,u);P0=arr(IX-1.5,-1.9,.5);P1=arr(IX+px,py,0);P=lerp(P0,P1,u)+arr(0,0,2.2*u*(1-u));r.location=P;sq=1-.25*math.exp(-(t-td)*9)*math.cos((t-td)*26) if u>=1 else 1.1;rr=[0,(1-u)*-5.5,0];bu=1.05;bx=0;bz=.1;m=max(m,.75) if t<tr_-.15 else 0;kp=0
            hp=abs(math.sin((t-td)*9))*.10 if u>=1 and t<tr_ else 0;r.location.z+=hp;L_=[(L_[0]),(-.42,-.14,.68),(-.50,-.24,.96+.05*math.sin(t*17))];R_=AY(L_)
            if k=='zirt': TRL.location=arr(*R_[2])+arr(.01,-.06,.18)
            if k=='gum': TKM.location=arr(*R_[2])+arr(0,-.03,.02)
            if k=='miril':
                rr=[-.0,-1.35*sm(td+.05,td+.3,t),0] if u>=1 else rr;kp=1 if t>td+.2 else 0;m=.0;r.location.z+=.22*sm(td+.05,td+.3,t);L_,R_=[list(p) for p in(c['P'][1],c['P'][0])]
            if k=='cirt':   # duvardan tavana koşar, tavanda baş aşağı kalır
                w=sm(td+.05,td+.50,t);P=lerp(arr(IX+px-.9,.55,0),arr(IX+.30,.15,2.70),w) if u>=1 else lerp(P0,arr(IX-.60,.55,0),u)+arr(0,0,2.2*u*(1-u));r.location=P;rr=[0,math.pi*w,0] if u>=1 else rr;hp=0
            if t>tr_-.05 and k!='miril': bz=.55 if k!='cirt' else -.5;bx=.3*(-px) if k!='cirt' else 0;bu=1.16;ks=.05;m=ag('zirt',t) if k=='zirt' else 0;r.location.x+=.008*math.sin(t*42+ord(k[0]))
            if k=='zirt' and t>tr_+.4: ry=.06*math.sin(t*7)*m;bx=-.05 if t<O['kon'] else .0;bz=.55 if t<O['kon'] else .12;kp=1. if O['kon']-.16<t<O['kon']-.02 else 0.;bl=False
            r.rotation_euler=rr
        r.scale=(s*(2-sq) if sq<1 else s/sq**.5,)*2+(s*sq,);f.rotation_euler=(rx,ry,rz);f.scale=(1+.05*env,1,1)
        if bl and kp<.5: kp=1.
        bak(c['G'],bx,bz,kp,bu)
        for w_,o in zip((-1,1),c['ks']): o.location.z=c['kz']+ks+.02*m
        c['kol'][0].poz(R_);c['kol'][1].poz(L_)
        ac,kp_=c['a'],c['kp'];acik=m>.12;gizle(ac,not acik);gizle(kp_,acik);kp_.rotation_euler=(0,math.pi if k in('zirt','gum','cirt') and (n=='kapi' or ic and t>tr_-.05) else 0,0);gx,gy=c['agb'];ac.scale=(max(1.,gx*.85)*(.75+.3*m),1,1.5*(.25+.85*m)) if k not in('cirt','gum','sip') or ic else (.75+.35*m,1,.7+.5*m)
        for o in c['ss']: z=0 if ic or n=='kapi' else env*(1.25 if k=='gum' else .85);gizle(o,z<.15);o.scale=(max(.05,z),)*3
    # ---------- nine
    nv=n in('kapi','koro','hepsi','erit') or ic and t>tr_-.12;gizle(nk_,not nv)
    for o in KLP: gizle(o,n!='erit')
    if nv:
        an=max(ag('nine',t),.85 if t<.10 else 0);kz_=n=='kapi' or ic;nk_.scale=(1,)*3;nk_.location=(KX+.62,.28,.10);nk_.rotation_euler=(0,0,-.05);bn=(-.15,-.40);rn=(.10,.05*math.sin(t*8)*an,-.05);NL=[(-.30,-.06,.98),(-.50,-.12,.84),(-.34,-.34,.70)];NR=[(.30,-.06,.98),(.56,-.16,1.14),(.60,-.22,1.52)];tp,tr=(.64,-.30,1.72),(1.25,0,-.35)
        if n=='kapi': v=.07*math.sin(t*17)*(1 if t<1.75 else .3);NR[2]=(.60+v*.5,-.22,1.52+v);tp=(.64+v*.6,-.30,1.72+v);tr=(1.25,v*2.2,-.35)
        elif n in('koro','hepsi'):
            w=sm(m0,m0+2.2,t);NR=karis(NR,[(.30,-.06,.98),(.48,-.24,.86),(.30,-.46,.84)],w);tp=lerp(arr(*tp),arr(.34,-.60,.84),w);tr=(1.25,0,lerp(-.35,.2,w));rn=(.08,.09*math.sin(bt*math.pi)*w,0);nk_.location.x+=.03*math.sin(bt*math.pi)*w;kz_=w<.5;bn=(-.05,-.45)
        elif n=='erit':
            NR=[(.30,-.06,.98),(.48,-.24,.84),(.36,-.44,.72)];NL=[(-.30,-.06,.98),(-.52,-.30,.96),(-.36,-.46,1.20)];tp=(.38,-.56,.62);tr=(1.35,.25,.0);rn=(.02,.10*math.sin(t*3.2),0);bn=(0,-.15);nk_.location.x=KX+.52+.02*math.sin(t*3.2)
            w=sm(c6-.55,c6-.30,t);NL=karis(NL,[(-.30,-.06,.98),(-.52,-.24,1.02),(-.66,-.26,1.20+.08*math.sin(t*14))],w)
        if ic:
            u=sm(tr_-.12,tr_+.06,t);w=sm(tr_,tr_+.18,t);nk_.scale=(.92,)*3;nk_.location=(IX+.14,.35,lerp(-.15,.12,u));nk_.rotation_euler=(0,0,0);v=.07*math.sin(t*17)*w;NR=karis([(.30,-.06,.98),(.48,-.24,.86),(.30,-.46,.84)],[(.30,-.06,.98),(.56,-.16,1.14),(.60+v*.5,-.22,1.52+v)],w);tp=lerp(arr(.30,-.60,.98),arr(.64+v*.6,-.30,1.72+v),w);tr=(1.25,v*2.2,-.35*w);rn=(.06,.04*math.sin(t*20)*w,0);bn=(0,-.35);an=.8*w*(t<tr_+.45)
        nl.poz(NL);nr.poz(NR);nter.location=tp;nter.rotation_euler=tr;nb.location=(0,-.06,1.43+.015*an);nb.rotation_euler=rn;mut=n=='erit';bak(NG,*bn,1. if mut and (t-c5)%1.5>1.25 and t<c6-.5 or (not mut and (t*.31+.3)%1<.03 and not ic) else 0.,1.10 if mut else 1.05);agz(nac,nkp,an,1.25,1.25)
        for o in nkz: gizle(o,not kz_)
        for s,o in zip((-1,1),nks): gizle(o,kz_);o.location.z=.175+.035*an+(.02 if mut else 0);o.rotation_euler=(0,s*(.25 if mut else 0),0)
        for j,o in enumerate(KLP): u=((t-c5)*.55+j*.27)%1;o.location=(KX+.52+(-.50,.52,-.38,.42)[j]+.05*math.sin(t*4+j),-.3,1.35+.95*u);o.scale=(.9*math.sin(u*math.pi)**.6+.01,)*3
    gizle(etk,True);gizle(KP[0][0],True)
    for o in CCK: o.hide_render=n!='kapi'
    # ---------- odadaki çamur
    for j,o in enumerate(LK): o.hide_render=not ic or t<O['dus'][j]
    for j,o in enumerate(IZ): gizle(o,not ic or t<O['dus'][4]+.06+.055*j)
    for j,L in enumerate(SCR):
        u=t-O['dus'][j];px,py=[v[1] for v in DUS.values() if v[0]==j][0]
        for o,vx,vy,vz in L: o.hide_render=not ic or not 0<=u<.55;o.location=(IX+px+vx*u,py-.25+vy*u,.08+vz*u-4.9*u*u)
        for o,*_ in L: o.hide_render=o.hide_render or o.location.z<0
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
os.makedirs(OUT,exist_ok=True)
for i in [i for i in KARE if i<NK]:
    if os.path.exists(f'{OUT}/k{i:04d}.png'): continue
    z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
