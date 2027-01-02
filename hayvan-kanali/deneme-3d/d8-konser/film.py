"""Zırt Korosu konseri. kullanım: film.py ÇIKTI "[kareler]" boy% örnek"""
import sys,os
exec(open(os.path.dirname(os.path.abspath(__file__))+'/sahne.py').read().split("for o in bpy.data.objects:\n    if o.type not in('LIGHT'")[0])
O=json.load(open(B8+'/konser.json'));SON=O['son'];B=O['B'];NK=int(round(SON*FPS))
# ---- basamak, ilk karenin ışınları ve notalar
yks=grup(lambda:(kutu((2.5,.75,.42),(0,-.05,.21),duz('A8653A'),.03,.013),kutu((2.54,.04,.07),(0,-.44,.40),duz('F2C14E'),.01,.009)),(KS,0,0))
def patla():
    for i in range(18):
        a=2*math.pi*i/18+.1;r0,r1=.62+.05*(i%2),.84+.16*(i%2);boru([(r0*math.cos(a),0,r0*math.sin(a)*.95),(r1*math.cos(a),0,r1*math.sin(a)*.95)],.020,isik('FFF3B0'),.008,.5)
ptl=grup(patla,(KS,-.72,.62))
def nota(c): kure(.060,(0,0,0),isik(c),.011,(1.25,.5,.95));boru([(.065,0,.01),(.065,0,.26)],.013,isik(c),.008);boru([(.065,0,.26),(.14,0,.22),(.15,0,.13)],.016,isik(c),.008)
NT=[grup(lambda c=c:nota(c),(KS,0,0),s=1.15) for c in('FFE27A','FFB3D1','8FF3E3','FFC07A','C9F08A','A9D6FF')]
DM=[kure(.038,(0,0,0),isik('BFEBFF'),.007,(.85,.85,1.25)) for _ in range(26)]
# ---- izleyici: aynı akşam, çimen ve sıra
KI=110.
def izl():
    meydan_gok();duzlem(16,10,(0,1,0),isik('3F6B4A'));kutu((2.5,.55,.09),(0,.16,.42),duz('B87B49'),.02,.013);kutu((2.5,.08,.16),(0,.50,.80),duz('B87B49'),.02,.013)
    for x in(-1.1,1.1): kutu((.11,.45,.40),(x,.18,.20),duz('8E5A35'),.02,.012);kutu((.09,.08,.5),(x,.50,.62),duz('8E5A35'),.02,.012)
    isikl(-1.9,2.95,1.9,2.75,.40,.9,11)
def meydan_gok():
    duzlem(14,7.5,(0,7,3.3),resm('aksam2',GK,True),(math.pi/2,0,0))
    for x,y,r,k in((-2.6,6.2,2.2,'4A3F7A'),(2.4,6.3,2.5,'54478A'),(0,6.0,1.9,'40366C')): kure(r,(x,y,-.7),isik(k),0,(1.5,.2,.9))
    random.seed(7)
    for i in range(22): kure(random.uniform(.014,.030),(random.uniform(-2.4,2.4),6.8,random.uniform(3.0,5.6)),isik('FFFFFF'),0)
GK=Image.new('RGB',(64,1024));_d=ImageDraw.Draw(GK);_a,_b,_c=(38,34,92),(122,70,140),(255,158,110)
for y in range(1024):
    g=y/1023;p,q,u=(_a,_b,g/.62) if g<.62 else (_b,_c,(g-.62)/.38);_d.line([(0,y),(64,y)],fill=tuple(int(p[i]+(q[i]-p[i])*u) for i in range(3)))
grup(izl,(KI,0,0));cyb=grup(cbr,s=1.5,par=nk_);CYD=[kure(.040,(0,0,0),duz('B3261A'),.007,(.9,.9,1.2)) for _ in range(9)]
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False
SAK=[nk_,dk_,tav,ptl,yks,*NT,*DM,*CYD,*[c['r'] for c in C.values()]]
for o in bpy.data.objects:
    if o.type in('LIGHT','CAMERA'): continue
    k=o
    while k.parent: k=k.parent
    if k not in SAK and not(k.type=='EMPTY' and min(abs(k.location.x-KS),abs(k.location.x-KI))<.01): o.hide_render=True
def yuz(c,bx=0,bz=.05,kp=0,bu=1.,m=0,ks=0,ss=0,ters=False):
    bak(c['G'],bx,bz,kp,bu);ac=m>.12;gizle(c['a'],not ac);gizle(c['kp'],ac);c['kp'].rotation_euler=(0,math.pi if ters else 0,0);gx=c['agb'][0];c['a'].scale=(max(1,gx*.85)*(.75+.3*m),1,1.5*(.25+.85*m))
    for o in c['ks']: o.location.z=c['kz']+ks
    for o in c['ss']: gizle(o,ss<.15);o.scale=(max(.05,ss),)*3
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.lens=50;cam.sensor_height=30
def ag(k,t):
    v=0.
    for t0,L in O['agiz'][k]:
        i=(t-t0)*30
        if 0<=i<len(L)-1: j=int(i);v=max(v,lerp(L[j],L[j+1],i-j))
    return v
def agz(ac,kp,a,genis=1.,w=1.): gizle(ac,a<.12);gizle(kp,a>=.12);ac.scale=(w*(.75+.35*a),1,max(.25,1.25*a*genis))
karis=lambda P,Q,g:[lerp(arr(*a),arr(*b),g) for a,b in zip(P,Q)];AY=lambda P:[(-x,y,z) for x,y,z in P]
YK=[(.19,-.02,.56),(.46,-.12,.74),(.56,-.20,1.06)];YS=AY(YK)
CK=[('bum',0,2),('zirt',2,6),('yagmur',6,10),('izle',10,14),('miril',14,18),('omuz',18,22),('hepsi',22,26),('son',26,30.01)]
KM=dict(bum=((0,-.5,1.26),3,6.6,(0,-.5,1.10),3,5.9),zirt=((.05,-1.2,.72),4,3.9,(.05,-1.2,.74),4,3.2),yagmur=((0,-.7,.98),5,6.2,(0,-.7,.94),5,5.4),izle=((0,0,1.06),4,6.3,(0,0,1.08),4,5.7),
 miril=((0,-1.2,.70),4,3.5,(0,-1.2,.72),4,2.9),omuz=((.06,-1.2,.72),4,3.5,(.06,-1.2,.72),4,3.2),hepsi=((0,-.7,.92),6,5.4,(0,-.7,1.0),6,6.2),son=((0,-.8,1.0),4,5.6,(0,-.5,1.26),3,6.6))
KR=dict(gum=(-.47,-.15,.42),sip=(.47,-.20,.42),miril=(-.56,-1.25,0),zirt=(.02,-1.40,0),cirt=(.60,-1.25,0))
SO=dict(gum=(0,-1.05,0),miril=(-.78,-.90,0),sip=(.78,-.85,0),zirt=(.44,-1.55,0),cirt=(-.42,-1.60,0))
YR=dict(bum=SO,zirt=dict(zirt=(.10,-1.25,0),miril=(-.52,-.95,0),cirt=(.66,-.80,0)),yagmur=KR,izle={},miril=dict(miril=(0,-1.2,0)),omuz=dict(miril=(-.24,-1.2,0),zirt=(.34,-1.25,0)),hepsi=KR,son=SO)
IK=dict(zirt=(.10,-.55,1.30,.06),miril=(-.92,-.75,1.22,.62),sip=(.66,-.75,.72,.16),cirt=(.80,-.45,1.82,-.32));IN=dict(zirt=.60,miril=.52,sip=.66,cirt=.78)
def kare(i):
    t=i/FPS;bt=t/B;n,a,b=[c for c in CK if c[1]<=bt+1e-6][-1];g=min(1,(bt-a)/(b-a));gs=g*g*(3-2*g);q=(bt-a)*B;S0=KI if n=='izle' else KS
    hx,e1,d0,hy,e2,d1=KM[n];h=lerp(arr(*hx),arr(*hy),gs);d=lerp(d0,d1,gs);el=lerp(e1,e2,gs)
    if n=='bum':
        h=h+arr(.03*math.sin(t*60),0,.09*math.cos(t*48)-.09)*math.exp(-t*9)
        for v in IN.values():
            if t>v: h=h+arr(0,0,.02*math.exp(-(t-v)*14)*math.sin((t-v)*50))
    h=h+arr(S0,0,0);e_=math.radians(el);cp=h+d*arr(0,-math.cos(e_),math.sin(e_));co.location=cp;co.rotation_euler=(Vector(h)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
    sonra=sm(SON-.10,SON,t) if n=='son' else 0;gizle(yks,n not in('yagmur','hepsi'))
    gizle(ptl,not(n=='bum' and t<.30));ptl.scale=(1+2.2*t,)*3 if n=='bum' else (1,)*3
    for o in DM+CYD: o.hide_render=True
    for c in C.values(): gizle(c['r'],True)
    bo=abs(math.sin(bt*math.pi));sal=math.sin(bt*math.pi/1.)
    for k,(x,y,z) in YR[n].items():
        c=C[k];r,f=c['r'],c['f'];gizle(r,False);m=ag(k,t);env=m if k in('gum','cirt','sip') else 0;s=c['s'];L_,R_=[list(p) for p in(c['P'][1],c['P'][0])];bx,bz,kp=.10*math.sin(bt*math.pi/2+len(k)),.05,0.;bu=1.;rx=rz=0.;ry=.08*sal;ks=.02*m;rr=[0,.03*sal,0];ters=False;ss=env*(1.1 if k=='gum' else .8)
        fb=abs(math.sin(bt*math.pi+(.5 if k in('sip','miril') else 0)));sq=1-.05*(1-fb);z=z+(.05 if n!='hepsi' else .13)*fb;bl=(t*(.37+.05*len(k)+.03*ord(k[0])%.1)+.3*ord(k[1])%1)%1<.035
        if k=='gum':
            vr=math.exp(-((bt*2)%1)*5);R_=[(.27,-.02,.58),(.54,-.20,.56),(.36-.10*vr,-.52,.80-.26*vr)];TKM.rotation_euler=(.5+.9*vr,-.45,0)
            if n in('bum','son'):
                s*=1.04;sq=1-.02*(1-fb);z=.02*fb;w=sm(SON-1.0,SON-.45,t) if n=='son' else 0;v=sm(SON-.12,SON-.01,t) if n=='son' else 0
                HV=[(.27,-.02,.58),(.58,-.16,.80),(.56,-.30,1.36)];VR=[(.27,-.02,.58),(.52,-.24,.50),(.24,-.52,.44)];R_=karis(karis(R_,HV,w),VR,v) if n=='son' else karis(VR,R_,sm(.25,.9,t))
                if w>0: m=max(m,.25*w);bx=0;bz=lerp(.05,.5,w)*(1-v);bu=1+.12*w;ss=lerp(ss,1.15,w);z*=1-w;sq=lerp(sq,1,w);ry*=1-w;rr=[0,0,0]
                if n=='bum': u=1-sm(.25,.9,t);m=max(m,u);ss=max(ss,1.1*u);bz=lerp(bz,-.1,u);bu=1+.1*u;ks=.03*u;L_=karis(L_,[(-.27,-.02,.58),(-.56,-.18,.66),(-.60,-.30,.98)],u)
                if v>0: m=max(m,v);L_=karis(L_,[(-.27,-.02,.58),(-.56,-.18,.66),(-.60,-.30,.98)],v)
            TKM.location=arr(*R_[2])+arr(0,-.05,.02)
        if k=='zirt':
            u=bt*math.pi;R_=[(.19,-.02,.56),(.42,-.20,.56),(.50+.10*math.sin(u),-.42,.78+.14*abs(math.cos(u)))];L_=[(-.19,-.02,.56),(-.38,-.16,.56),(-.44-.05*math.sin(u),-.30,.72+.12*abs(math.cos(u)))];tl,tr=arr(*R_[2])+arr(.01,-.06,.18),(1.35,.35*math.sin(u),.25)
            if n=='yagmur' and bt>8.1:   # yağmurda terlik şemsiye olur
                w=sm(8.1,8.5,bt);R_=karis(R_,[(.19,-.02,.56),(.66,-.16,1.0),(.34,-.20,1.56)],w);tl=lerp(tl,arr(.02,-.16,1.66),w);tr=(lerp(1.35,0,w),0,lerp(.25,1.2,w));bz=.35;ks=.03
            if n=='omuz':
                w=sm(19.0,19.7,bt);rr=[0,.10*w,0];bx=lerp(0,-.5,w);bz=lerp(.05,.12,w);ks=.05*w;ry=.05*w;L_=karis(L_,[(-.19,-.02,.56),(-.34,-.28,.66),(-.46,-.30,.92)],w)
        if k=='cirt': w=min(1,env*2.2);j=.02*math.sin(t*26);R_=karis(R_,[(.16,-.02,.56),(.30,-.28,.66),(.10,-.58,.86+j)],w);L_=karis(L_,[(-.16,-.02,.56),(-.30,-.30,.66),(-.08,-.70,.84-j)],w);rx=-.10*w;bz=.25;z+=.05*abs(math.sin(bt*math.pi*2))
        if k=='sip':
            u=math.sin(bt*math.pi);L_=[(-.18,-.02,.56),(-.40,-.16,.54),(-.36,-.36,.70)];R_=[(.18,-.02,.56),(.34,-.24,.56),(.06+.20*u,-.44,.66-.05*u)];ry=-.18+.05*u;kp=.12
            if n=='yagmur' and bt>7.8: w=sm(7.8,8.2,bt);m=max(m,w*(.8+.2*math.sin(t*20)));kp=.45*w;ss=0;L_=karis(L_,YS,w);R_=karis(R_,YK,w);rx=-.22*w;ks=.05*w
        if k=='miril':
            kp=1. if n not in('miril','hepsi') else 0;ry=.10+.10*math.sin(bt*math.pi/2)
            if n=='miril': bz=-.22;bx=.06*sal;ry=.06*sal;kp=.0
            if n=='omuz': w=sm(18.8,19.6,bt);rr=[0,.16*w,0];ry=.30*w;x+=.05*w;kp=1
            if n=='hepsi': bz=.05
        rot=rr
        if n=='bum' and k in IK:   # havadan iniş
            x0,y0,z0,r0=IK[k];T=IN[k];u=min(1,t/T);w=u*u*(3-2*u);p=lerp(arr(x0,y0,z0),arr(x,y,0),w);zz=max(0,z0*(1-u*u)+.5*u*(1-u));hv=1-u
            if u<1: z=zz;x,y=p[0],p[1];rot=[0,r0*hv+(.25*math.sin(u*math.pi) if k!='miril' else 0),0];L_,R_=(YS,YK) if k!='miril' else (L_,R_);sq=1.04;bu=1.16;m=1. if k!='miril' else 0;ss=0;ks=.05;ry=0;bz=.05;bx=0;kp=1. if k=='miril' else 0;tl,tr=arr(.53,-.50,.84),(1.35,0,.25)
            else: sq=1-.24*math.exp(-(t-T)*9)*math.cos((t-T)*24);z=.03*fb
        if sonra and k in IK:
            x0,y0,z0,r0=IK[k];p=lerp(arr(x,y,z),arr(x0,y0,z0),sonra);x,y,z=p;rot=[0,r0*sonra,0];bu=1+.16*sonra
            if k!='miril': L_,R_=karis(L_,YS,sonra),karis(R_,YK,sonra);m=max(m,sonra);kp*=1-sonra
            if k=='zirt': tl=lerp(tl,arr(.53,-.50,.84),sonra)
        elif n=='son' and bt>28.6 and k!='gum' : w=sm(28.6,29.0,bt);bx=lerp(bx,-.45*(1 if x>0 else -1),w);bz=lerp(bz,.35,w)
        if k=='zirt': TRL.location=tl;TRL.rotation_euler=tr
        if k=='miril':
            us=kp>=1
            for o,p0,p1 in zip(Z3,((.30,-.2,1.72),(.50,-.2,1.96)),((.08,-.2,1.78),(-.10,-.2,2.02))): w=1-min(1,t/.5) if n=='bum' else sonra;o.location=lerp(arr(*p0),arr(*p1),w)+arr(0,0,.03*math.sin(t*4+p0[0]*9));o.rotation_euler=(0,lerp(-.12,-.62,w),0);gizle(o,not us)
        r.location=(KS+x,y,z);r.rotation_euler=rot;r.scale=(s/sq**.5,)*2+(s*sq,);f.rotation_euler=(rx,ry,rz)
        if bl and kp<.3 and m<.9 and n!='bum': kp=1.
        yuz(c,bx,bz,kp,bu,m,ks,ss,ters);c['kol'][0].poz(R_);c['kol'][1].poz(L_)
        if k=='sip' and n=='yagmur' and bt>7.9:   # gözyaşı fıskiyesi: yağmur
            for j,o in enumerate(DM):
                u=(j/26+(t-7.9*B)*1.05)%1
                if u/1.05>t-7.9*B: continue
                yn=-1 if j%2 else 1;vx=(-1.55 if j%2 else .25)+.9*((j*7%13)/13-.5);jz=(j*5%11)/11;o.location=(KS+x+yn*.17+vx*(1+.5*jz)*u,y-.38-(.5+.9*jz)*u,1.16+(1.3+.9*jz)*u-2.9*u*u);o.hide_render=o.location.z<.03
    # ---------- notalar
    for j,o in enumerate(NT):
        if n=='bum' and j<2: x0,z0,r0=((-.84,.72,-.2),(-.98,2.06,-.15))[j];gizle(o,t>.75);o.location=(KS+x0*(1+.5*t),-.5,z0+.5*t);o.rotation_euler=(0,r0+t,0);o.scale=(1.15*max(.01,1-max(0,t-.45)*3.3),)*3;continue
        gizle(o,n in('bum','izle'));u=(t*.42+j/6)%1;yn=-1 if j%2 else 1;zb=dict(zirt=.9,miril=.85,omuz=.9).get(n,1.25);ge=dict(zirt=.50,miril=.42,omuz=.46).get(n,.74);o.location=(KS+yn*(ge+.10*math.sin(t*3+j)),-.35,zb+.9*u);o.rotation_euler=(0,.3*math.sin(t*4+j),0);o.scale=(.95*min(1,u*6,(1-u)*5)+.01,)*3
    # ---------- izleyici
    iz=n=='izle';gizle(nk_,not iz);gizle(dk_,not iz);gizle(tav,not iz)
    if iz:
        for o,_ in KP[:2]: gizle(o,True)
        gizle(bst,True);v=bt-10;el_=abs(math.sin(v*math.pi));sl=sm(1.0,1.25,v)
        nk_.location=(KI-.50,.0,.03*el_);nk_.rotation_euler=(0,.04*math.sin(v*math.pi),.10);NR=[(.30,-.06,.98),(.48,-.26,.96),(.30,-.54,.84+.14*el_)];NL=[(-.30,-.06,.98),(-.52,-.20,1.06),(-.56,-.30,1.36+.14*math.sin(v*math.pi*2))]
        nr.poz(NR);nl.poz(NL);cyb.location=arr(*NR[-1])+arr(.02,-.10,.0);cyb.rotation_euler=(0,.25+.45*el_,0);nb.location=(0,-.06,1.43);nb.rotation_euler=(-.03,.10*math.sin(v*math.pi),.05);bak(NG,.05,.05,1. if v<2.0 and int(v*2)%3==1 else 0.,1.08);agz(nac,nkp,.75+.25*math.sin(t*16),1.2,1.25)
        for s,o in zip((-1,1),nks): o.location.z=.185;o.rotation_euler=(0,s*.2,0)
        kz=sm(2.0,2.4,v);dk_.location=(KI+.54,.02,.0);dk_.rotation_euler=(0,-.02*math.sin(v*math.pi),-.12);tem=.10*max(0,math.sin(v*math.pi*2));dr.poz([(.30,-.06,.98),(.46,-.20,.78),(.28,-.50,.62+tem)]);dl.poz([(-.30,-.06,.98),(-.46,-.20,.78),(-.24,-.50,.60)])
        db.location=(0,-.06,1.43-.02*el_);db.rotation_euler=(.06*el_*(1-kz),0,-.30*kz);bak(DG,lerp(.1,-.55,kz),.0,1. if kz<.5 and .2<(v%2)<1.0 else 0.,1+.12*kz);agz(dac,dkp,0)
        for s,o in zip((-1,1),dks): o.location.z=.155-.02*kz;o.rotation_euler=(0,-s*.45*kz,0)
        for j,o in enumerate(CYD):   # çay dedeye sıçrar
            u=(v*B-.45-.10*(j%5)-.55*(j//5))/.50
            if 0<u<1: o.hide_render=False;o.location=(KI-.16+(.48+.10*(j%3))*u,-.60,1.10+.95*u-1.05*u*u+.05*(j%2))
        tav.location=(KI+.06,-1.05,.06*abs(math.sin(v*math.pi*2)));tav.scale=(.85,)*3;tav.rotation_euler=(0,.10*math.sin(v*math.pi),.1);kanat.rotation_euler=(0,.5*abs(math.sin(v*math.pi*2)),0)
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
os.makedirs(OUT,exist_ok=True)
for i in [i for i in KARE if i<NK]:
    if os.path.exists(f'{OUT}/k{i:04d}.png'): continue
    z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
