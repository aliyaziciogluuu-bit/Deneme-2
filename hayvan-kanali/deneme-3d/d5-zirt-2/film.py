"""Zırt bölüm 2. kullanım: film.py ÇIKTI "[kareler]" boy% örnek. Karakterler ve ortam d4-zirt-1/film.py'den."""
import sys,os
BU5=os.path.dirname(os.path.abspath(__file__));s_=open(BU5+'/../d4-zirt-1/film.py').read().split("for o in bpy.data.objects:\n    if o.type not in('LIGHT'")[0]
s_=s_.replace("BU=os.path.dirname(os.path.abspath(__file__))","BU='%s/../d4-zirt-1'"%BU5,1).replace('"..","d4-zirt-1"','"..","d5-zirt-2"').replace("os.path.dirname(os.path.abspath(__file__))","'%s/../d4-zirt-1'"%BU5)
exec(s_)
# ---- ek eşyalar
def ayk(s): return lambda:(boru([(s*.10,0,.30),(s*.12,-.01,.08)],.058,T,.012),kure(.088,(s*.125,-.05,.050),T,.011,(1,1.45,.62)),[kure(.030,(s*.125+dx,-.175+.03*abs(dx)/.05,.052),T2,.007) for dx in(-.055,0,.055)])
zay=[grup(ayk(s),par=zk) for s in(-1,1)];zte=[grup(terl,(s*.135,-.08,.035),s=1.45,par=zk) for s in(-1,1)]
def tbn():
    boru([(0,0,0),(0,-.05,.0),(0,-.34,.02)],.045,duz('C9CFDA'),.010);kure(.060,(0,-.38,.022),isik('FF4B4B'),.010)
    for y,r in((-.14,.085),(-.21,.070),(-.28,.058)): kure(r,(0,y,.01),duz('FFD34A'),.008,(1,.22,1))
    boru([(0,.02,.0),(0,.03,-.07),(0,.02,-.13)],.034,duz('D6402F'),.009)
tab=grup(tbn,s=1.25,par=zk)
kasik=grup(lambda:(boru([(0,0,-.08),(0,0,.06),(0,0,.17)],.016,duz('D5DCE4'),.007),kure(.055,(0,0,.23),duz('D5DCE4'),.008,(.85,.4,1.2))),par=zk)
gbk=grup(lambda:(kure(.20,(0,0,0),T,.011),kure(.13,(0,-.095,0),T2,0,(1,.8,1)),kure(.016,(0,-.203,.0),duz('2C7F74'),0)),(0,-.05,.47),par=zk)
def masa():
    im=Image.new('RGB',(1600,500),'#FFF7EA');d=ImageDraw.Draw(im);b=100
    for i in range(16):
        for j in range(5): d.rectangle([i*b,j*b,i*b+b,j*b+b],fill=['#FFF7EA','#F2A29B','#F2A29B','#D9463F'][(i%2)+(j%2)])
    kutu((1.72,.62,.05),(0,0,.50),duz('FFF7EA'),.02,.013);duzlem(1.72,.30,(0,-.318,.38),resm('ortu2',im),(math.pi/2,0,0));duzlem(1.70,.60,(0,0,.527),resm('ortu3',im.resize((1600,560))))
    for x in(-.75,.75): kutu((.09,.09,.48),(x,-.2,.24),duz('8E5A35'),.015,.011)
mas=grup(masa,(0,-1.02,0))
YM=[('D6402F','B3261A'),('7FB36A','4C8B4C'),('F2C14E','D99A2E'),('F4E3C6','FFFFFF'),('B5651D','8E4A14'),('E98B5A','C4562B'),('FFD1DC','FF8FB0')]
def tabak(c): return lambda:(donel([(0,0),(.11,0),(.17,.022),(.172,.034),(0,.022)],(0,0,0),duz('FFFFFF'),.008,40),[kure(.055,(.062*math.cos(a),.062*math.sin(a),.055),duz(c[j%2]),.008) for j,a in enumerate((0,1.57,3.14,4.71))],kure(.055,(0,0,.10),duz(c[0]),.008))
TB=[grup(tabak(YM[i]),s=1.25) for i in range(7)];TP=[(-.62,-1.10,.53),(.62,-1.10,.53),(-.30,-1.14,.53),(.30,-1.14,.53),(-.62,-1.10,.74),(.62,-1.10,.74),(0,-1.16,.53)]
hlk=[donel([(.10,-.006),(.112,-.006),(.112,.006),(.10,.006)],(0,0,0),isik('FFFFFF'),0,40) for _ in range(4)]
ufs=[]
def kopya(kok):   # aynı geometriyi paylaşan kopya ağaç
    m={}
    for o in [kok,*kok.children_recursive]: c=o.copy();S.collection.objects.link(c);m[o]=c
    for o,c in m.items(): c.parent=m.get(o.parent)
    return m
MN=[kopya(zk) for _ in range(6)];UF=[kopya(ufo) for _ in range(7)]
tint=duzlem(6,8,(0,0,0),cam_mat('D0102A',.11));tint.visible_shadow=False
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.lens=50;cam.sensor_height=30
def ag(k,t):
    for t0,L in O['agiz'][k]:
        i=(t-t0)*30
        if 0<=i<len(L): j=int(i);return L[j] if j+1>=len(L) else lerp(L[j],L[j+1],i-j)
    return 0.
def agz(ac,kp,a,genis=1.,w=1.): gizle(ac,a<.12);gizle(kp,a>=.12);ac.scale=(w*(.75+.35*a),1,max(.25,1.25*a*genis))
karis=lambda P,Q,g:[lerp(arr(*a),arr(*b),g) for a,b in zip(P,Q)];IDL=[(.19,-.02,.56),(.33,-.05,.44),(.35,-.13,.28)];ayna=lambda P:[(-x,y,z) for x,y,z in P]
CK=[('tehdit',0,O['c2']),('sor',O['c2'],O['c3']),('evet',O['c3'],O['c4']),('giy',O['c4'],O['c5']),('ye',O['c5'],O['c6']),('kurtar',O['c6'],O['c7']),('onlar',O['c7'],O['c8']),('hepsi',O['c8'],SON+.01)]
KM=dict(tehdit=((TAR,-.3,.94),-3,3.5,(TAR,-.3,.98),-3,2.75),sor=((-.50,0,1.18),4,4.3,(-.50,0,1.28),4,3.4),evet=((0,-1,.66),5,4.2,(0,-1,.58),5,3.5),giy=((-.22,0,.92),6,5.9,(-.20,0,.90),6,5.3),ye=((0,-.3,1.10),9,6.7,(0,-.3,1.16),9,5.7),kurtar=((0,-.5,1.26),5,4.3,(0,-.5,1.28),5,3.7),onlar=((-.33,-.5,1.28),5,4.5,(-.33,-.5,1.30),5,4.1),hepsi=((TAR,0,1.50),5,6.9,(TAR,-.9,.86),3,2.5))
kr_=lambda t:(lambda a_,f,f2=0:a_*math.sin(t*f+f2))
def kare(i):
    t=i/FPS;n,a,b=[c for c in CK if c[1]<=t][-1];g=min(1,(t-a)/(b-a));q=t-a;gs=g*g*(3-2*g);kr=kr_(t)
    az,adz,an=ag('zirt',t),ag('dede',t),ag('nine',t);hx,e1,d0,hy,e2,d1=KM[n];gc=sm(.38,.92,g) if n=='hepsi' else gs;h=lerp(arr(*hx),arr(*hy),gc);d=lerp(d0,d1,gc);el=lerp(e1,e2,gc)
    if n=='tehdit': h=h+arr(0,0,.05*math.exp(-q*7)*math.cos(q*40))
    if n=='ye':
        for s in O['tabak']:
            if 0<=t-s<.3: h=h+arr(0,0,.018*math.exp(-(t-s)*14)*math.cos((t-s)*45))
    if n=='giy' and t>O['giy']: h=h+arr(0,0,.04*math.exp(-(t-O['giy'])*9)*math.cos((t-O['giy'])*42))
    e_=math.radians(el);cp=h+d*arr(0,-math.cos(e_),math.sin(e_));co.location=cp;co.rotation_euler=(Vector(h)-Vector(cp)).to_track_quat('-Z','Y').to_euler();fw=arr(0,math.cos(e_),-math.sin(e_))
    tint.hide_render=n!='tehdit';tint.location=cp+fw*1.0;tint.rotation_euler=co.rotation_euler;kirmizi.hide_render=True
    for o,*_ in ciz: o.hide_render=True
    for o,*_ in blt: gizle(o,True)
    for o in alv: o.hide_render=True
    for o,*_ in cop: o.hide_render=True
    gizle(ter,True)
    for o in yld: o.hide_render=True
    tarla=n in('tehdit','hepsi');gizle(ufo,not tarla);ufo.location=(TAR+.45,1.25,1.02);ufo.rotation_euler=(.34,.44,0);ufo.scale=(1.05,)*3
    for j,o in enumerate(amp): o.data.materials[0]=isik(RNK[(j+int(t*4))%3])
    for j,o in enumerate(dum): u=(j/9+t*.45)%1;o.hide_render=not(n=='tehdit') or j>5;o.location=(TAR+.85+.12*math.sin(u*9+j),1.3,1.55+1.3*u);o.scale=(.45+.6*u,)*3
    # ---------- Zırt
    zv=n!='sor';gizle(zk,not zv);bl=(t*.37+.05)%1<.030;L_,R_=ayna(IDL),IDL;bx=bz=0.;bu=1.;kp=1. if bl else 0.;rx=ry=rz=0.;kiz=0.;gb=0.;zk.rotation_euler=(0,0,0);zk.scale=(.86,)*3;tb=ks=td=False
    gizle(zks_,True);gizle(zot,True);gizle(cay_,True)
    for o in zbc: gizle(o,True)
    for o in zay: o.location=(0,0,0);gizle(o,n=='tehdit' or not zv)
    if n=='tehdit':
        zk.location=(TAR,-.9,.16+.10*math.exp(-q*6)*abs(math.sin(q*14)));kiz=1;tb=True;rx=-.04;bu=.96;k=.5+.5*math.sin(t*6);R_=[(.19,-.02,.56),(.36,-.18,.48),(.27,-.50,.52+.03*k)];L_=[(-.19,-.02,.56),(-.42,-.12,.62),(-.40,-.30,.84+.04*az)];ry=.05*math.sin(t*5);kp=0
    elif n=='evet':
        zk.location=(0,-1.,0);s1=sm(.05,.22,q);s2=sm(.38,.50,q);tb=True;bz=-.42*s1*(1-s2);rx=.20*s1*(1-s2);ry=-.10*s2;bu=1+.06*s2;R_=karis([(.19,-.02,.56),(.38,-.12,.58),(.44,-.30,.74)],[(.19,-.02,.56),(.35,-.08,.46),(.40,-.20,.34)],s1);kp=0
        for j,o in enumerate(zay): o.location=(0,-.02,.035*abs(math.sin(q*13+j*1.57))*s1*(1-s2))
    elif n=='giy':
        zk.location=(.14,-.80,0);u=t-O['giy'];td=u>-.10;z_=.10*math.exp(-max(0,u)*8)*abs(math.sin(max(0,u)*18)) if u>0 else 0;zk.location.z=.035*(u>0)+z_;bx=-.34;bz=.16;rz=-.14
        for j,o in enumerate(zte): v=min(1,max(0,(u-.14*j+.16)/.16));o.location=((-1,1)[j]*.135,-.08,.035+.9*(1-v)**1.5)
        if u<.25: bz=-.36;bx=0;rz=0
        ks=q>.95;R_=karis(IDL,[(.19,-.02,.56),(.36,-.16,.50),(.34,-.34,.64)],sm(.90,1.1,q));bu=1.05
    elif n in('ye','kurtar','onlar'):
        zk.location=(0,-.42,.36);gb=sm(0,1,(t-O['c5'])/(O['c6']-O['c5'])) if n=='ye' else 1.
        if n=='ye':
            ks=True;f=(t-O['s'])/O['B']*math.pi;u=.5-.5*math.cos(f*2);R_=[(.19,-.02,.56),(.44,-.22,.60),tuple(lerp(arr(.34,-.66,.40),arr(.13,-.50,.72),u))];L_=[(-.19,-.02,.56),(-.44,-.22,.54),(-.38,-.52,.56)];az=max(az,.85*u);bz=-.25+.2*u;ry=.05*math.sin(f);bu=1+.05*u;kp=0
        else:
            k=abs(math.sin(t*7));R_=[(.19,-.02,.56),(.46,-.20,.62),(.30,-.48,.76+.02*k)];L_=ayna(R_);kp=0
            if n=='kurtar': bz=.28;ry=kr(.02,30);rx=-.06
            else: bx=-.38*sm(.05,.2,q);bz=.12;rz=-.10*sm(.05,.2,q);bu=1.10;L_=ayna(IDL);R_=[(.19,-.02,.56),(.48,-.20,.56),(.40,-.42,.48)]
    elif n=='hepsi': zk.location=(TAR,-1.05,.05*abs(math.sin(q*9)));L_=[(-.19,-.02,.56),(-.38,-.06,.62),(-.47,-.14,.82+.05*math.sin(t*13))];ry=.06*math.sin(t*6);bu=1.04;kp=0;kiz=sm(SON-.34,SON-.12,t);tb=kiz>.05;R_=karis(IDL,[(.19,-.02,.56),(.36,-.18,.48),(.27,-.50,.52)],kiz);L_=karis(L_,[(-.19,-.02,.56),(-.42,-.12,.62),(-.40,-.30,.84)],kiz)
    zl.poz(L_);zr.poz(R_)
    if zv:
        gizle(tab,not tb);tab.location=arr(*R_[-1])+arr(0,-.02,.03);tab.rotation_euler=((-1.15,0,.25) if n in('tehdit','hepsi') else (.9*sm(.05,.22,q)-.5,0,-.2))
        gizle(kasik,not ks);kasik.location=R_[-1];kasik.rotation_euler=(.5,-.7,0) if n=='ye' else (.1,.15,0)
        for o in zte: gizle(o,not td)
        gizle(gbk,gb<.05);gbk.scale=(1+1.45*gb,1+1.0*gb,1+.85*gb);gbk.location=(0,-.05-.10*gb,.47-.06*gb)
        zkf.rotation_euler=(rx,ry,rz);zkf.location=(0,0,1.02+.03*gb);bak(ZG,bx,bz,kp,bu);agz(zac,zkp,max(az,.75 if n=='tehdit' and t<.25 else 0),1.35 if kiz>.5 else 1.2,1.5 if kiz>.5 else 1.25)
        for s,o in zip((-1,1),zks): o.location.z=.215+.03*az*(1-kiz)-.030*kiz;o.location.x=s*(.19-.02*kiz);o.location.y=-.385-.03*kiz;o.rotation_euler=(0,-s*.60*kiz,0);o.scale=(1+.55*kiz,1+.5*kiz,1+.5*kiz)
        al=n in('kurtar','onlar')
        for s,o in zip((-1,1),ANT): o.rotation_euler=(0,kr(.12,40,s) if al else .10*math.sin(t*5+s),0)
        for j,o in enumerate(AB): o.data.materials[0]=isik(('FF4040' if (int(t*5)+j)%2 else 'FFF6B0') if al else 'FF4040' if kiz>.5 else 'FFE27A')
    for j,o in enumerate(hlk): u=(t*1.3+j/4)%1;o.hide_render=n!='kurtar';o.location=((-.28,.28)[j%2],-.50,1.56+.30);o.rotation_euler=(math.pi/2,0,0);o.scale=(.6+2.3*u,)*3
    # ---------- sofra
    gizle(mas,n not in('ye','kurtar','onlar'))
    for j,(o,s,p) in enumerate(zip(TB,O['tabak'],TP)):
        u=min(1,max(0,(t-s+.20)/.20));gizle(o,n not in('ye','kurtar','onlar') or t<s-.20);sd=1 if p[0]>=0 else -1;o.location=lerp(arr(sd*1.0,-.80,1.25),arr(*p),u)+arr(0,0,.12*math.sin(u*math.pi));o.rotation_euler=(0,.5*sd*(1-u),0)
    # ---------- nine, dede
    evd=not tarla;yk=n=='onlar'
    gizle(nk_,not evd or n in('evet','kurtar'));gizle(dk_,not evd or n in('evet','kurtar','onlar'))
    if evd:
        bt=(t-O['s'])/O['B'];nk_.location=(-.76,0,.0);nk_.rotation_euler=(0,0,-.20);dk_.location=(.76,0,0);dk_.rotation_euler=(0,0,.20);bob=.03*abs(math.sin(bt*math.pi)) if n=='ye' else 0
        nk_.location.z=dk_.location.z=bob;kn=math.sin(t*9)*.02;NL=[(-.30,-.06,.98),(-.42,-.24,.80),(-.20,-.46,.78+kn)];NR=[(.30,-.06,.98),(.42,-.24,.80),(.18,-.47,.76-kn)];org_=n in('sor',);rn=(0,0,0);bn=(0,0);nk=1. if (t*.31+.3)%1<.03 else 0.
        if n=='sor': u=sm(.0,.16,q);u2=sm(.45,.60,q)*(1-sm(1.0,1.15,q));rn=(lerp(.22,0,u)+.16*u2,.05*math.sin(q*6)*an,.15);bn=(.22,lerp(-.4,.05,u)-.45*u2);nk=0
        if n=='giy': w=sm(.80,1.0,q);NR=karis(NR,[(.30,-.06,.98),(.56,-.30,.94),(.74,-.58,.96)],w);rn=(.08,.06*math.sin(t*8)*an,.45);bn=(.38,-.30);nk=0
        if n=='ye': NR=[(.30,-.06,.98),(.50,-.28,1.0),(.52,-.50,1.16+.09*math.sin(bt*2*math.pi))];NL=[(-.30,-.06,.98),(-.46,-.24,.92),(-.34,-.48,1.05-.09*math.sin(bt*2*math.pi))];rn=(-.04,.10*math.sin(bt*math.pi),.35);bn=(.34,-.05)
        if n=='onlar': u=sm(0,.18,q);nk_.location=(lerp(-1.7,-.80,u),-.25,.20+.02*an);nk_.rotation_euler=(0,.16,.1);rn=(-.05,.05*math.sin(t*7)*an,.38);bn=(.34,.18);NR=[(.30,-.06,.98),(.42,-.36,.80),(.20,-.54,.86+.03*math.sin(t*9))];nk=0
        nl.poz(NL);nr.poz(NR);gizle(orgu,not org_);orgu.location=(0,-.52,.77);nb.location=(0,-.06,1.43+.015*an);nb.rotation_euler=rn;bak(NG,*bn,nk,1.06 if n=='onlar' else 1.);agz(nac,nkp,an,1.2,1.15)
        for o in nks: o.location.z=.150+.035*an+.02
        DL=[(-.30,-.06,.98),(-.40,-.30,.84),(-.12,-.46,.78)];DR=[(.30,-.06,.98),(.46,-.20,.82),(.38,-.46,.80)];rd=(0,0,-.35);bd=(-.38,-.05)
        if n=='ye':
            j=[k for k,s in enumerate(O['tabak']) if s-.20<=t];k=j[-1] if j else 0;u=min(1,max(0,(t-O['tabak'][k]+.2)/.4));DL=[(-.30,-.06,.98),(-.44,-.34,1.02),(-.34,-.66,lerp(1.18,.92,math.sin(u*math.pi)))];rd=(0,.07*math.sin(bt*math.pi),-.35)
        dl.poz(DL);dr.poz(DR);bst.location=DR[-1];bst.rotation_euler=(0,0,0);db.location=(0,-.06,1.43);db.rotation_euler=rd;bak(DG,*bd,1. if (t*.33+.1)%1<.03 else 0.);agz(dac,dkp,0)
        for o in dks: o.location.z=.155;o.rotation_euler=(0,0,0)
    if not evd or n in('evet','kurtar'): gizle(nk_,True);gizle(dk_,True)
    if n=='onlar': gizle(dk_,True)
    gizle(tav,n not in('giy','ye','hepsi'));tav.location=(TAR+.95,-1.2,0) if n=='hepsi' else (.92,-1.25,.02*abs(math.sin(t*6.28)));tav.rotation_euler=(0,.05*math.sin(t*6.28),.1);tav.scale=(.9,)*3;kanat.rotation_euler=(0,0,0)
    # ---------- kalabalık
    for m,(x,y,sc,dz) in zip(MN,((-.72,-.55,.70,.2),(.72,-.55,.70,.5),(-.36,-.15,.74,.35),(.38,-.10,.74,.1),(-1.0,.0,.66,.6),(1.0,.05,.66,.45))):
        if n!='hepsi': gizle(m[zk],True);continue
        for o,c in m.items(): c.hide_render=o.hide_render;c.matrix_basis=o.matrix_basis.copy()
        r=m[zk];u=max(0,min(1,(q-dz*.45)/.22));r.location=(TAR+x,y,.10*abs(math.sin(q*9+x*7))+2.6*(1-u)**2);r.scale=(sc,)*3;r.rotation_euler=(0,.05*math.sin(t*7+x*5),0)
    for j,(m,(x,y,z,sc)) in enumerate(zip(UF,((-.95,2.5,2.9,.62),(.15,3.0,3.35,.60),(1.05,2.6,3.0,.62),(-.40,3.6,2.55,.45),(.65,3.6,2.45,.45),(-1.35,3.8,3.75,.5),(1.3,3.8,3.8,.5)))):
        if n!='hepsi': gizle(m[ufo],True);continue
        for o,c in m.items(): c.hide_render=False
        r=m[ufo];u=max(0,min(1,(q-.05*j)/.3));r.location=(TAR+x+.05*math.sin(t*3+j),y,z+.05*math.sin(t*4+j*2)+3*(1-u)**2);r.scale=(sc,)*3;r.rotation_euler=(.25,.10*math.sin(t*3+j),0)
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
os.makedirs(OUT,exist_ok=True)
for i in [i for i in KARE if i<NK]:
    if os.path.exists(f'{OUT}/k{i:04d}.png'): continue
    z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
