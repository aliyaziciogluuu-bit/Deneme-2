"""Nine'nin röportajı. film.py ÇIKTI "[kareler]" boy% örnek"""
import sys,os
B9=os.path.dirname(os.path.abspath(__file__));__file__=B9+'/../d8-konser/film.py';exec(open(__file__).read().split("CK=[('bum'")[0])
O=json.load(open(B9+'/rop.json'));SON=O['son'];B=O['B'];V=O['V'];NK=int(round(SON*FPS));OL=9*V
for o in(ptl,dk_,tav,cyb,bst): gizle(o,True)
for o in CYD: gizle(o,True)
for o,_ in KP[:2]: gizle(o,True)
def mik():
    kure(.085,(0,0,0),duz('3A3F55'),.011,(1,1,1.12));boru([(0,0,-.07),(0,0,-.40)],.030,duz('2A2E40'),.010);kutu((.17,.17,.14),(0,0,-.16),duz('F2C14E'),.03,.011);kure(.030,(-.03,-.05,.045),isik('8A90A8'),0)
mk=grup(mik,(0,0,0),par=nk_);nkz=[grup(lambda s=s:kas(0,0,0,.085,s*.045,'8F8780',.026,.008),(s*.145,-.430,.170),par=nb) for s in(-1,1)]
mz=grup(mik,(0,0,0),s=1.25,par=C['zirt']['r'])
SCR=[kure(.03,(0,0,0),isik('BFEBFF'),.007,(.85,.85,1.2)) for _ in range(9)]
for o in [x for g in(mk,mz) for x in g.children_recursive]+SCR+[x for g in nkz for x in g.children_recursive]:
    o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
T0=O['tur'];D1,SP,D2,ST=O['d1'],O['sip'],O['d2'],O['son_t']
CK=[('s1',0,O['z1']-.03),('c1',0,O['n2']-.03),('s2',0,O['z2']-.03),('c2',0,O['hor']-.02),('hor',0,O['n3']-.03),('s3',0,T0),('gir',0,D1),('d1',0,SP),('sip',0,D2),('d2',0,D2+OL),('oyn',0,ST),('kap',0,O['n4']-.04),('s4',0,SON+1)]
CK=[(n,0 if i==0 else CK[i-1][2],b) for i,(n,_,b) in enumerate(CK)]
A0=((0,-.6,.92),3,5.15)
KM=dict(s1=(*A0,(0,-.6,.96),3,4.75),c1=((.40,-.9,.92),3,3.5,(.40,-.9,.94),3,3.1),s2=((-.30,-.7,1.0),3,3.9,(-.26,-.7,1.02),3,3.5),c2=((.28,-.8,.86),4,4.0,(.28,-.8,.86),4,4.4),hor=((.02,.1,.74),5,4.0,(.02,.1,.76),5,3.4),s3=((-.40,-.7,1.05),3,3.6,(-.38,-.7,1.10),3,3.0),
 gir=((0,-.7,1.06),7,6.2,(0,-.7,1.04),7,5.8),d1=((.34,-.9,.84),4,3.7,(.34,-.9,.86),4,3.2),sip=((-.04,-.6,1.22),5,5.6,(-.08,-.6,1.24),5,5.0),d2=((0,-.7,1.04),7,5.7,(0,-.7,1.08),7,6.4),oyn=((-.04,-.9,.90),5,4.6,(-.04,-.9,.94),5,4.1),kap=((-.01,-.6,.92),3,5.3,(-.01,-.6,.92),3,5.05),s4=((-.01,-.6,.92),3,5.05,*A0))
ZU=([(.19,-.02,.56),(.62,-.14,1.0),(.36,-.20,1.60)],[(-.19,-.02,.56),(-.42,-.16,.48),(-.50,-.30,.34)]);ZT,ZR=(.06,-.20,1.72),(.80,.10,1.15)
NMR=[(.30,-.06,.98),(.44,-.46,.80),(.34,-.86,.88)];NMK=(.43,-.95,1.10);NML=[(-.30,-.06,.98),(-.52,-.14,.80),(-.34,-.34,.66)]
def kare(i):
    t=i/FPS;n,a,b=[c for c in CK if c[1]<=t+1e-6][-1];g=min(1,(t-a)/(b-a));gs=g*g*(3-2*g);q=t-a
    hx,e1,d0,hy,e2,d1=KM[n];h=lerp(arr(*hx),arr(*hy),gs)+arr(KS,0,0);d=lerp(d0,d1,gs);el=lerp(e1,e2,gs)
    for v in(0,ST,O['kap']):
        if t>=v: h=h+arr(0,0,.03*math.exp(-(t-v)*10)*math.sin((t-v)*55))
    e_=math.radians(el);cp=h+d*arr(0,-math.cos(e_),math.sin(e_));co.location=cp;co.rotation_euler=(Vector(h)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
    for c in C.values(): gizle(c['r'],True)
    for o in DM+NT+SCR: gizle(o,True)
    gizle(mz,True);gizle(yks,True);tu=T0<=t<ST+.25;s8=(t-T0)/V if tu else 0;ol=(s8%9);vr=max([math.exp(-max(0,ol-v)*1.1) for v in(0,2,4,6) if ol>=v]+[0]) if tu else 0;zp=abs(math.sin(ol/2*math.pi)) if ol<6 else abs(math.sin((ol-6)/3*math.pi)) ;zp*=tu;sal=math.sin(s8/9*2*math.pi)*tu
    genis=n in('gir','d2')
    # ---------- nine
    an=ag('nine',t);kz_=n in('s1','c1','s2','s4','kap');nk_.scale=(.80,)*3;nk_.location=(KS-.50,-.75,0);nk_.rotation_euler=(0,.05,.42);rb=.02*math.sin(t*9)*an
    R,L_,M,Mr=[list(p) for p in(NMR,)][0],list(NML),arr(*NMK),arr(.15,.45,0);bb=(.45,-.05);rn=(-.02,.06+rb,.12);kp=1. if (t*.33+.4)%1<.035 and n!='s1' else 0.;bu=1.08
    def it(v): # mikrofonu ileri/geri
        nonlocal_M=arr(.0,-.10,.02)*v;return nonlocal_M
    if n=='s1': v=math.sin(min(1,q/.22)*math.pi)*1.0;M=M+it(v);R=[R[0],R[1],tuple(arr(*R[2])+it(v))];L_=karis(NML,[(-.30,-.06,.98),(-.52,-.20,1.06),(-.50,-.36,1.34)],sm(.7,.95,q)*(1-sm(1.9,2.3,q)))
    if n in('s2','s3'): M=M+arr(-.14,.20,-.02);R=[R[0],(.46,-.36,.80),tuple(arr(*R[2])+arr(-.14,.20,-.02))];bb=(.28,0)
    if n=='s3': w=sm(.5,.9,q);L_=karis(NML,[(-.30,-.06,.98),(-.54,-.26,1.02),(-.44,-.44,1.30)],w);kz_=q<.55;rn=(-.02,.12*w*math.sin(q*6),.12)
    if n=='c2': w=sm(.1,.5,q);bb=(.35,-.10*w)
    if n=='hor': nk_.location=(KS-.84,-.30,0);nk_.rotation_euler=(0,0,.85);M=M+arr(0,0,-.34);R=[R[0],R[1],tuple(arr(*R[2])+arr(0,0,-.34))];bb=(.3,-.3);kz_=False;bu=1.15
    if tu and not genis and n!='oyn': nk_.rotation_euler=(0,.05+.05*sal,.42);nk_.location.z=.03*zp;kz_=n=='d1' and q<1.0
    if n=='sip':
        u=q;hit=.34;w=sm(hit,hit+.12,u);bb=(lerp(.45,.05,w),lerp(-.05,.55,w) if u<1.3 else .1);kz_=False;bu=1.08+.14*w;kp=1. if hit-.02<u<hit+.10 else 0;rn=(-.02-.14*w*(u<1.3),.06,.0);an=max(an,.7*w*(u<1.2));nk_.rotation_euler=(0,.05,.42-.3*w);L_=karis(NML,[(-.30,-.06,.98),(-.56,-.20,1.20),(-.50,-.30,1.52)],w)
    if genis or n=='oyn':
        kz_=False;x=-.40 if genis else -.34;nk_.scale=(.74,)*3;nk_.location=(KS+x+.05*sal,-1.05,.07*zp);nk_.rotation_euler=(0,.09*math.sin(s8/2*math.pi*.5),.10+.30*sal);el2=.16*math.sin(s8*math.pi/2)
        if n=='gir': w=sm(.6,1.3,q);bb=(.3,.1);el2*=w
        else: w=1;bb=(.15*sal,.05);an=max(an,.35+.3*zp)
        L_=karis(NML,[(-.30,-.06,.98),(-.58,-.16,1.16),(-.56+el2,-.26,1.56)],w);R=karis(NMR,[(.30,-.06,.98),(.58,-.16,1.14),(.52+el2,-.28,1.46)],w);M=lerp(arr(*NMK),arr(.53+el2,-.34,1.66),w);Mr=arr(.1,lerp(.45,.3*math.sin(s8*math.pi/2),w),0);rn=(0,.08*sal,0);kp=1. if n!='gir' and (s8//4.5)%3==1 else 0
    cal_=n=='kap' and t>=O['kap'];tut=n=='s4' and t>=O['geri']
    if n=='kap': kz_=t>O['kap']+.2;bu=1.2;an=max(an,.6*(O['kap']<t<O['kap']+.7));bb=(.45,-.05)
    sz=cal_ or (n=='s4' and not tut);gizle(mk,sz or n=='c9');
    if sz: w=sm(O['kap'],O['kap']+.18,t);R=karis(NMR,[(.30,-.06,.98),(.52,-.30,.92),(.46,-.62,1.16)],w) if n=='kap' else [(.30,-.06,.98),(.52,-.30,.92),(.48,-.66,1.10+.05*math.sin(t*16)*an)]
    nr.poz(R);nl.poz(L_);mk.location=M;mk.rotation_euler=Mr;nb.location=(0,-.06,1.43+.015*an);nb.rotation_euler=rn;bak(NG,*bb,kp,bu);agz(nac,nkp,.95 if i==0 else an,1.2,1.25)
    for o in nkz: gizle(o,not kz_)
    for s,o in zip((-1,1),nks): gizle(o,kz_);o.location.z=.180;o.rotation_euler=(0,s*.20,0)
    # ---------- uzaylılar
    YR=dict(zirt=(.46,-.90,.05))
    if n in('c2','hor','s2','s1','s3','kap','s4','c1'): YR['miril']=(-.02,.35,0) if n in('c2','hor') else None
    if genis: YR=dict(zirt=(.36,-1.15,0),miril=(-.90,-.75,0),cirt=(.84,-.80,0),gum=(-.30,.0,.74),sip=(.48,-.05,.74));gizle(yks,False);yks.scale=(1,1,1.78)
    if n=='sip': YR.update(sip=(-.34,.05,1.30))
    if n=='oyn': YR=dict(zirt=(.38,-1.10,0),miril=(-.86,-.5,0),cirt=(.84,-.35,0))
    if n=='d1': YR.update(cirt=(.98,-.30,0),miril=(-.16,.25,0))
    for k,p in YR.items():
        if p is None: continue
        c=C[k];x,y,z=p;gizle(c['r'],False);m=ag(k,t);s=c['s'];bx,bz,kp=.08*math.sin(t*2+len(k)),.05,0.;bu=1.;ry=.07*sal;rx=0;ks=.02*m;rot=[0,0,0];ss=m*(1.1 if k=='gum' else .8) if k in('gum','cirt','sip') else 0;z+=.06*zp;sq=1-.04*(1-zp)*tu;R_,LL_=[list(v) for v in(c['P'][0],c['P'][1])];bl=(t*.41+.3*ord(k[1])%1)%1<.035
        if k=='zirt':
            s*=1.10;rot=[0,.06,-.20];tl,tr=arr(*ZT),ZR;R_,LL_=[list(v) for v in ZU];bx,bz=-.50,0.;ks=.07 if n=='s1' else .04;bu=1.2 if n=='s1' else 1.05
            if i==0: m=.55
            if n=='s1': x+=.05*(1-math.exp(-q*12))-.0;rot[1]=.06+.04*math.exp(-q*5)*math.sin(q*30)
            if n=='c1': w=sm(.0,.15,q)*(1-sm(.75,.95,q));ry=.10*math.sin(q*22)*w;bx=-.35;LL_=karis(ZU[1],[(-.19,-.02,.56),(-.44,-.24,.60),(-.34,-.42,.86)],sm(.9,1.1,q));bz=lerp(0,.35,sm(.95,1.2,q)*(1-sm(1.8,2.1,q)));z+=.10*abs(math.sin(min(1,max(0,(q-.95)/.35))*math.pi))
            if n=='c2': w=sm(.0,.2,q);bx=lerp(-.5,-.55,w);LL_=karis(ZU[1],[(-.19,-.02,.56),(-.46,-.10,.70),(-.72,-.02,.86)],w);ry=-.06*w
            if n=='hor': gizle(c['r'],True);continue
            if tu: rot=[0,.03*sal,-.10 if genis or n=='oyn' else -.20];ry=.10*sal;bx=-.15;ks=.05*m;u=s8*math.pi/2;LL_=[(-.19,-.02,.56),(-.42,-.18,.60),(-.50,-.32,.84+.14*math.sin(u))];tl=tl+arr(.02*sal,0,.05*zp);kp=1. if n in('d1','d2') and ol>6.6 and m>.3 else 0
            if n=='d1' : s=c['s']*1.15
            if genis or n=='oyn': s=c['s']
            if sz:
                w=sm(O['kap'],O['kap']+.18,t) if n=='kap' else 1;LL_=karis(ZU[1],[(-.19,-.02,.56),(-.36,-.30,.52),(-.17,-.50,.54)],w);gizle(mz,False);mz.location=lerp(arr(-.45,-.45,1.0),arr(-.16,-.56,.74),w);mz.rotation_euler=(.25,.1,0);bx=-.3;ks=.06;bu=1.1;kp=1. if n=='s4' and .35<q<.95 else 0;x-=.03*w
                if n=='s4': v=sm(SON-.35,SON-.02,t);x+=.03*v;bx=lerp(bx,-.5,v)
            if tut: LL_=karis([(-.19,-.02,.56),(-.36,-.30,.52),(-.16,-.50,.66)],ZU[1],sm(O['geri'],SON-.03,t));ks=.07;bu=1.2;m=max(m,.55)
            if n=='s4' and t>SON-.05: x=.46
            gizle(mz,not sz);TRL.location=tl;TRL.rotation_euler=tr
        if k=='miril':
            uy=n in('c2','hor','d1','gir') or (n=='oyn' and False);kp=1. if uy else 0;bz=-.1;s*=1.15 if n in('c2','hor') else 1;nf=math.sin((t-O['hor'])*math.pi/.62) if n=='hor' else math.sin(t*3);ry=.12+.05*nf;sq=1+.045*nf if n in('hor','c2') else sq
            if n=='hor': m=max(m,.45*max(0,nf));x+=.16
            for o,p0 in zip(Z3,((.30,-.2,1.72),(.50,-.2,1.96))): o.location=arr(*p0)+arr(0,0,.05*math.sin(t*4+p0[0]*9));o.rotation_euler=(0,-.12,0);gizle(o,not uy);o.scale=(1.1,)*3
        if k=='gum': vv=vr;R_=[(.27,-.02,.58),(.54,-.20,.56),(.36-.10*vv,-.52,.80-.26*vv)];TKM.rotation_euler=(.5+.9*vv,-.45,0);TKM.location=arr(*R_[2])+arr(0,-.05,.02)
        if k=='cirt': w=min(1,m*2.2);j=.02*math.sin(t*26);R_=karis(R_,[(.16,-.02,.56),(.30,-.28,.66),(.10,-.58,.86+j)],w);LL_=karis(LL_,[(-.16,-.02,.56),(-.30,-.30,.66),(-.08,-.70,.84-j)],w);rx=-.10*w;bz=.25;z+=.07*abs(math.sin(s8*math.pi/2))
        if k=='sip':
            u=math.sin(s8*math.pi/2);LL_=[(-.18,-.02,.56),(-.40,-.16,.54),(-.36,-.36,.70)];R_=[(.18,-.02,.56),(.34,-.24,.56),(.06+.20*u,-.44,.66-.05*u)];ry=-.18+.05*u;kp=.12
            if n=='sip': ry=.0;rot=[.25,0,0];bz=-.5;bx=-.05;z-=.06*zp;ss=0;m=max(m,.3)
        if n=='gir': w=min(1,q/.34+(.0 if k=='zirt' else 0));pz=1-(1-w)**2; z+=(0 if k in('zirt','miril') else 1)*(.55*math.sin(w*math.pi)*.6-.9*(1-pz)*(k in('gum','sip')) );x+=(1-pz)*(.9 if k=='cirt' else 0)
        c['r'].location=(KS+x,y,z);c['r'].rotation_euler=rot;c['r'].scale=(s/sq**.5,)*2+(s*sq,);c['f'].rotation_euler=(rx,ry,0)
        if bl and kp<.3 and m<.9 and n!='s1': kp=1.
        yuz(c,bx,bz,kp,bu,m,ks,ss);c['kol'][0].poz(R_);c['kol'][1].poz(LL_)
    # ---------- damla: Şıp'tan ninenin başına
    if n=='sip':
        u=q/.34;tp=arr(KS-.47,-.92,1.56)
        if u<1: o=DM[0];gizle(o,False);o.scale=(2.1,)*3;o.location=lerp(arr(KS-.44,-.55,2.12),tp,u*u)
        else:
            v=q-.34
            for j,o in enumerate(SCR):
                aa=2*math.pi*j/9;o.location=tp+arr(.9*math.cos(aa)*v,-.25*v,(.9+.3*(j%3))*v-3.2*v*v);gizle(o,v>.5);o.scale=(1.3,)*3
    elif 0: pass
    for j,o in enumerate(NT):
        if not tu or (n=='sip' and j%2): continue
        u=(t*.42+j/6)%1;yn=-1 if j%2 else 1;dar=n in('d1','sip','oyn');gizle(o,False);o.location=(h[0]+yn*((.50 if dar else .78)+.08*math.sin(t*3+j)),-.35,h[2]+.25+.8*u);o.rotation_euler=(0,.3*math.sin(t*4+j),0);o.scale=(.9*min(1,u*6,(1-u)*5)+.01,)*3
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
S.render.film_transparent=False;os.makedirs(OUT,exist_ok=True)
for i in [i for i in KARE if i<NK]:
    if os.path.exists(f'{OUT}/k{i:04d}.png'): continue
    z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
