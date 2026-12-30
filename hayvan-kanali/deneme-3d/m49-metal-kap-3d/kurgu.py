# Kurgu: Z[i] = i. cümlenin başlangıcı, Z[16] = son. Dış sahne kedinin yönüne göre (ileri, sol, z).
Z=json.load(open(BU9+'/zaman.json'));N=int(round(Z[-1]*FPS))
YON=math.radians(-58);EV=np.array([OD.x,-.6,.02]);YON0=YON+.65;R0=K.rot(YON0)
dis=lambda f,l,z=0.:kc0+R0@np.array([f,l,z])
AZ0=math.degrees(math.atan2(-.86,.42));EL0=math.degrees(math.asin(cd0[2]))
KU0=dict(h=.45,tit=1.,kulak=.95,yaw=-.72,pit=.12,rol=.16)
lerp=lambda a,b,g:a+(b-a)*g
renk_ayar=lambda m,h:[setattr(x.inputs[6],'default_value',lin(h)) for x in M[m].node_tree.nodes if x.type=='MIX']
# ---------- EK EŞYALAR ----------
def serit_v(pts,yan,w,k,n=12):
    V=[];F=[];pts=[np.array(p,float) for p in pts];m=len(pts)
    for i,p in enumerate(pts):
        T=pts[min(i+1,m-1)]-pts[max(i-1,0)];T/=np.linalg.norm(T)+1e-9;y=yan-T*np.dot(yan,T);y/=np.linalg.norm(y)+1e-9;u=np.cross(T,y);ww=w(i/(m-1))
        for j in range(n): a=2*math.pi*j/n;V.append(tuple(p+y*math.cos(a)*ww+u*math.sin(a)*k))
    for i in range(m-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    F+=[tuple(range(n))[::-1],tuple(range((m-1)*n,m*n))];return V,F
dlm=bpy.data.meshes.new('dilm');dlo=yeni('dilm',dlm,isik('F58C98'),.010);dcm=bpy.data.meshes.new('dilc');dco=yeni('dilc',dcm,isik('D9606F'),0)
def dil_kur(agz,uc,uc2,w0=.056,w1=.115,cz=.05):
    yn_=R0@np.array([0,1.,0]);c_=uc+(agz-uc)*.12+np.array([0,0,cz]);pts=[(1-q)**2*agz+2*q*(1-q)*c_+q*q*uc2 for q in np.linspace(0,1,30)]
    for me,(V,F) in((dlm,serit_v(pts,yn_,lambda q:w0+(w1-w0)*q**1.3 if q<.82 else w1*math.sqrt(max(.02,1-((q-.82)/.185)**2)),.014)),(dcm,serit_v([p+np.array([0,0,.016])+cd0*.004 for p in pts[2:22]],yn_,lambda q:.007,.003))):
        me.clear_geometry();me.from_pydata(V,[],F);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();me.shade_smooth();me.update()
        if len(me.materials)==0: me.materials.append(isik('F58C98') if me is dlm else isik('D9606F'))
def kapyap(rk,hk,h,su='D6F1FF',ks=None):
    donel([(0,0),(rk+.03,0),(rk+.045,.025),(rk-.01,.10),(rk,hk),(rk+.035,hk+.012),(rk+.035,hk+.035),(rk-.02,hk+.035),(rk-.03,hk-.02),(0,hk-.02)],(0,0,0),duz(h),.013,64);donel([(0,hk-.012),(rk-.028,hk-.012)],(0,0,0),isik(su),0,48)
    if ks: donel([(rk+.034,.028),(rk+.004,.085),(rk-.004,.10)],(0,0,0),isik(ks),0,64)
RK,HK,KZ=.24,.17,.05   # kc0 z'si .05: kap yerden .10
b=set(bpy.data.objects);kapyap(RK,HK,'B9C4D0',ks='8D9AAA');random.seed(3)
for a,L_ in((-2.9,.07),(-2.45,.11),(-2.2,.06),(-1.75,.10),(-1.45,.05),(-1.0,.12),(-.72,.06),(-.2,.09)): donel([(0,0),(.020,0),(.014,-L_*.45),(0,-L_)],((RK+.03)*math.cos(a),(RK+.03)*math.sin(a),HK+.012),isik('F2FBFF'),.004,12)
for i in range(9): a=random.uniform(0,6.28);r=random.uniform(.03,RK-.07);kutu((random.uniform(.05,.09),.008,.004),(r*math.cos(a),r*math.sin(a),HK-.009),isik('FFFFFF'),0,0).rotation_euler=(0,0,a)
kap=bos('kap',topla(b))
UCL=R0@np.array([-(RK-.01),0,0])+np.array([0,0,HK+.052]);kirag=bos('kirag');kirag.parent=kap;kirag.location=UCL
for sg in(-1,1):
    for i,(x,r) in enumerate(((-.055,.030),(-.015,.042),(.035,.036),(.075,.024))): o=kure(r,tuple(R0@np.array([x,sg*(.118-.006*i),.004])),isik('FFFFFF') if i%2 else isik('E4F6FF'),0,(1,1,.75));o.parent=kirag
b=set(bpy.data.objects);kapyap(.25,.20,'3F8FE0','9ED7EE','2F6FC0');pkap=bos('pkap',topla(b))
b=set(bpy.data.objects);donel([(0,.20),(.226,.20)],(0,0,0),isik('F4FBFF'),0,48);random.seed(5)
for i in range(10): a=random.uniform(0,6.28);r=random.uniform(.02,.15);kutu((random.uniform(.07,.13),.010,.004),(r*math.cos(a),r*math.sin(a),.202),isik('8FC4E8'),0,0).rotation_euler=(0,0,a)
pbuz=bos('pbuz',topla(b));pbuz.parent=pkap
b=set(bpy.data.objects);kapyap(.29,.40,'3F8FE0','9ED7EE','2F6FC0');dkap=bos('dkap',topla(b))
eldm=duz('F2B84B')
def surahi():   # yüzü -y; ağzı solda (-x), sapı ve kalın eldivenli el sağda
    donel([(0,-.22),(.135,-.22),(.155,-.18),(.135,.05),(.150,.20),(.135,.20),(.12,.05),(0,.05)],(0,0,0),duz('F6EBDD'),.012);donel([(0,.12),(.128,.12)],(0,0,0),isik('8FD3F2'),0);o=kutu((.12,.09,.05),(-.165,0,.185),duz('F6EBDD'),.02,.010);o.rotation_euler=(0,.35,0)
    for z in(-.10,-.05): donel([(.150,z),(.158,z),(.158,z+.025),(.150,z+.025)],(0,0,0),duz('E9735A'),0)
    kure(.125,(.27,0,-.02),eldm,.012,(.85,.85,1.15));kure(.055,(.20,-.10,.08),eldm,.010,(1,.8,1.3))
    for z in(-.10,-.03,.04): kure(.045,(.185,-.09,z-.02),eldm,.009,(1.3,.8,.8))
    o=donel([(0,0),(.115,0),(.125,1.1),(0,1.1)],(.33,0,-.02),duz('C9483F'),.012);o.rotation_euler=(0,1.25,0);o=donel([(0,-.02),(.14,-.02),(.14,.08),(0,.08)],(.33,0,-.02),eldm,.011);o.rotation_euler=(0,1.25,0)
def el():   # soldan uzanan açık el, parmaklar +x
    t_=duz('F2BE96')
    for z,x in[(.10,.26),(.035,.30),(-.03,.28),(-.09,.22)]: tel([(0,-.02,z*.9),(.13,-.03,z),(x,-.02,z*.95)],.034,t_,None);kure(.034,(x,-.02,z*.95),t_,0)
    kure(.13,(0,0,0),t_,.011,(1.05,.6,1.0));tel([(-.02,-.05,.09),(.05,-.06,.17),(.12,-.05,.20)],.036,t_,None);kure(.036,(.12,-.05,.20),t_,0)
    o=donel([(0,0),(.105,0),(.12,1.2),(0,1.2)],(-.08,0,0),duz('C9483F'),.012);o.rotation_euler=(0,-math.pi/2,0);o=donel([(0,-.02),(.125,-.02),(.125,.07),(0,.07)],(-.08,0,0),duz('FFFDF6'),.011);o.rotation_euler=(0,-math.pi/2,0)
def gunes():
    donel([(0,0),(.20,0)],(0,0,0),isik('FFD23F'),.012,48).rotation_euler=(math.pi/2,0,0)
    for i in range(10): a=i*math.pi/5;kutu((.10,.02,.035),(.29*math.cos(a),0,.29*math.sin(a)),isik('FFB52E'),.01,0).rotation_euler=(0,-a,0)
def mavi(): donel([(.095*math.sin(q)*(1 if q<1.9 else max(0,(math.pi-q)/(math.pi-1.9))**.6),(-.10*math.cos(q) if q<1.9 else .032+.19*(q-1.9)/(math.pi-1.9))) for q in np.linspace(0,math.pi,24)],(0,0,0),isik('5BB8F0'),.010)
def buhar():
    for x in(-.12,0,.12): tel([(x+.04*math.sin(q*7),0,.30*q) for q in np.linspace(0,1,16)],.022,isik('FF5A3C'),None)
def catlak():   # tehlike çizgileri
    for a in(-.9,-.3,.3,.9): o=kutu((.035,.02,.16),(.24*math.sin(a),0,.24*math.cos(a)),isik('E53935'),.01,.008);o.rotation_euler=(0,a,0)
for ad,f in dict(surahi=surahi,el=el,gunes=gunes,mavi=mavi,buhar=buhar,catlak=catlak).items(): esya(ad,f,(0,0,0))
su=donel([(0,0),(.024,0),(.018,1),(0,1)],(0,0,0),isik('8FD3F2'),.006,16);sicra=[kure(.028,(0,0,0),isik('BFE6F5'),.005) for _ in range(5)]
hav=bos('hav');hav.parent=gv
for r_,c_,h_ in((1,(.40,.325,.27),'FFF6E4'),(1,(.30,.332,.277),'F2B84B'),(1,(.21,.339,.284),'FFF6E4')): o=kure(r_,(-.07,0,.075),duz(h_),.013 if c_[0]==.40 else 0,c_);o.parent=hav
islak=[]
for y,z,f in[(-.20,.13,.1),(.17,.17,.45),(-.12,-.02,.7),(.23,.02,.25),(.05,.20,.85),(-.25,.0,.55)]: o=kure(.024,(0,0,0),isik('8FD3F2'),.004,(.5,.8,1.35));o.parent=kf;islak.append((o,y,z,f))
# yakın kesit: ıslak dil + buz gibi metal
b=set(bpy.data.objects);kutu((4,.9,.62),(0,0,-.31),duz('B9C4D0'),.03,.014);kutu((4,.92,.05),(0,0,-.10),duz('8D9AAA'),0,0)
kr_=[]
random.seed(9)
for i in range(22): x=-.80+1.60*i/21;h_=random.uniform(.10,.19);o=donel([(0,0),(.055,0),(.030,h_*.55),(0,h_)],(x,-.40+random.uniform(-.05,.08),-.01),isik('EAF8FF') if i%2 else isik('BFE9FF'),.006,6);kr_.append((o,abs(x)))
sicaklik=[]
mak=bos('mak',topla(b),IC);b=set(bpy.data.objects);kure(1,(0,0,.62),duz('F58C98'),.016,(.98,.42,.60));random.seed(2)
for i in range(26): a=random.uniform(-.75,.75);z=random.uniform(.25,1.0);y=-.42*math.sqrt(max(0,1-(a/.98)**2-((z-.62)/.6)**2)); (kure(.032,(a,y-.004,z),isik('FBB8BF'),0,(1,.4,1)) if y<-.15 else None)
for x in(-.5,-.15,.2,.5): o=kure(.045,(x,-.38,.24),isik('8FD3F2'),.005,(.9,.4,1.2))
mdil=bos('mdil',topla(b),IC)
# ---------- KARE ----------
def kare(i):
    t=i/FPS;n=max(k for k in range(16) if Z[k]<=t+1e-6);a=Z[n];L=Z[n+1]-a;q=t-a;u=q/L
    ku=dict(KU0);kd=np.array([-.02,0,-.03]);yer=kc0+0;yon=YON0;sog=.14;kr=1.;goz_a=1.;kas=1;uyku=False;agz_a=0.;yas_v=n<=7;G=[];pufs=[]
    disari=n not in(9,10);icte=False;anne=None;yapisik=n<=7;serbest=None;cek=0.;tik_=0.;metal=n<=8 or n==15;pl=None;dk=0;buzlu=False;erime=0.;akis=None;havlu=False;wet=False;KON_=None;yur=None;ykat=0.;yaklas=False
    ic=lambda ad,sx,sy,s=0.,e=99.,ol=1.,d=1.2:G.append(('ekran',ad,(sx,sy,d),ol,s,e))   # ekrana göre ikon
    dn=lambda ad,p,s=0.,e=99.,ol=1.,rot=(0,0):G.append(('dunya',ad,np.array(p,float),ol,s,e,rot))
    e0=(.60,0,.24,AZ0,EL0,3.55);k0=k1=e0
    if n==0:
        w=lambda c,g:math.exp(-((q-c)/g)**2);cek=max(sm(0,.16,q)*(1-sm(.42,.62,q)),sm(1.05,1.25,q)*(1-sm(1.6,1.85,q)));cek=max(cek,.8*sm(1.95,2.1,q)*(1-sm(2.35,2.55,q)));tik_=2.2*cek*math.sin(t*46);k1=(.57,0,.30,AZ0,EL0-1,3.10)
    elif n==1: anne='kos';ku['yaw']=-.72+.22*sm(.9,1.4,q);k0=(.10,.25,.46,-64,15,5.7);k1=(.32,.22,.46,-62,14,4.9)
    elif n==2:
        anne='dur';g_=sm(0,.9,q)*(1-.55*sm(L*.55,L*.72,q));dn('el',dis(-1.05+.52*g_,.10,1.02),0,99,1.1);ic('carpi',-.60,.40,L*.56,99,.62);ku.update(kulak=1.05,rol=.16+.05*math.sin(q*14));k0=(.18,.05,.44,-64,16,5.0);k1=(.20,.05,.44,-62,15,4.7)
    elif n==3: cek=.55+.45*math.sin(q*6)**2;tik_=math.sin(t*50)*.8;ic('catlak',.42,-.12,.35,99,.7);k0=(.60,0,.44,-63,13,2.7);k1=(.66,0,.42,-61,12,2.2)
    elif n==4:
        kes=L*.40
        if q<kes: ic('mavi',-.05,.52,.05,99,1.25);ic('tik',.36,.62,.32,99,.55);ic('carpi',.42,-.20,.95,99,.75);k0=(.78,0,.40,-64,22,3.9);k1=(.84,0,.38,-62,21,3.5)
        else: u=(q-kes)/(L-kes);erime=1-1.35*sm(.12,.55,u);yaklas=True;ku.update(tit=1.4);k0=(.68,0,.34,-60,14,1.95);k1=(.70,0,.32,-56,12,1.65)
    elif n==5: anne='dur';ku.update(tit=.6,kulak=.8);akis=(sm(.15,.75,q),'ilik');erime=0;k0=(.80,.10,.52,-64,17,5.1);k1=(.90,.10,.48,-62,16,4.6)
    elif n==6:
        erime=0;kes=L*.52
        if q<kes: akis=(.0,'sicak');ic('carpi',.36,.06,.45,99,.8);k0=(.86,0,.55,-64,17,4.3);k1=(.88,0,.55,-62,16,4.0)
        else: u=(q-kes)/(L-kes);yas_v=False;ic('mavi',.30,.0,kes+.05,99,.62);ic('carpi',.66,.03,kes+.40,99,.5);k0=(.50,0,.56,-62,11,3.0);k1=(.52,0,.56,-60,10,2.6)
    elif n==7:
        kes=L*.60;akis=(1-sm(L*.44,L*.56,q),'ilik');erime=.98*sm(.15,L*.56,q);wet=q>.5;k0=(.96,.08,.44,-64,19,3.9);k1=(.90,.04,.40,-62,19,3.2)
        if q>kes:
            
            if q>kes+.60: anne='dur';k0=(.42,.10,.50,-63,16,4.7);k1=(.45,.10,.50,-62,15,4.9)
            else: k0=k1=(.86,.04,.42,-62,18,3.2)
            v=q-kes;yapisik=False;serbest=sm(0,.50,v);yas_v=False;kas=0;ku.update(tit=0,kulak=.95-.9*sm(0,.4,v),pit=.12-.25*sm(0,.3,v),yaw=-.72+.25*sm(.2,.6,v),rol=.16*(1-sm(0,.5,v)));yer=dis(-.16*sm(.25,.65,v),0,.14*max(0,math.sin(math.pi*min(max(v-.30,0)/.36,1))));wet=True;ic('kalp1',.66,.62,kes+.35,99,.7);ic('kalp2',-.72,.66,kes+.55,99,.55);tik_=math.exp(-v*6)*math.sin(v*40)*1.5
    elif n==8: metal=False;sog=.18+.14*sm(0,1.2,q);wet=True;goz_a=.72;yon=YON+.05;ku.update(tit=1.9,kulak=1.,yaw=.05,pit=.20,rol=.06*math.sin(q*5),h=.15);ic('unlem',.80,.20,.25,99,.55);k0=(.10,0,.46,-61,14,3.9);k1=(.14,0,.47,-59,12,3.6)
    elif n==9:
        kr=0;yer=EV+np.array([0,0,.10]);yon=YON+.80;havlu=True;wet=q<L*.5;sog=.18*(1-sm(.2,L*.8,q));kas=1 if u<.5 else 0;ku.update(tit=.5*(1-u),kulak=.7-.5*u,h=.2,yaw=-.62+.10*math.sin(q*9)*(1-sm(1.3,1.8,q)),pit=.10,rol=.10*math.sin(q*9)*(1-sm(1.3,1.8,q)))
        KON_='yatak';dn('yatak',OD+Vector(yn(-.03,0)),-1);dn('soba',OD+Vector(yn(-.95,.62)),-1,99,.95,(KOY-.25,0));dn('tel',OD+Vector(yn(.34,-.66,.02)),L*.60,99,1.05,(KOY,0));k0=(-.05,.12,.52,-62,18,3.9);k1=(-.05,.08,.54,-58,16,3.6)
        if q>L*.60: u=(q-L*.60)/(L*.40);k0=(.10,-.15,.50,-60,15,4.9);k1=(.10,-.15,.50,-57,14,4.5)
    elif n==10:
        kr=0;yer=EV+np.array([0,0,.10]);yon=YON;sog=0;kas=0;anne='yala';uyku=q>.9;KON_='yatak';ku.update(tit=0,kulak=.2,h=.3,yaw=-.30*sm(.2,.9,q),pit=-.05+.06*math.sin(q*6),rol=-.12);dn('yatak',OD+Vector(yn(-.03,0)),-1);dn('soba',OD+Vector(yn(-.95,.62)),-1,99,.95,(KOY-.25,0));ic('kalp1',.72,.40,.8,99,.55);k0=(-.1,-.30,.66,-64,18,5.1);k1=(0,-.14,.58,-58,17,4.4)
    else:
        kas=0;yas_v=False;sog=0;ku.update(tit=0,kulak=.15,pit=.12,yaw=-.45,rol=0,h=.6);kr=.55
        if n==11:
            g_=sm(.55,.80,q);metal=g_<1;KON_=1-g_;ic('carpi',.42,-.02,.12,.72,.8);pl=.58;ic('tik',.68,.44,1.35,99,.55);ku.update(pit=.22,yaw=-.35-.2*sm(.8,1.2,q));k0=(.60,0,.42,-64,18,4.6);k1=(.66,0,.42,-62,17,4.2)
        elif n==12:
            pl=-1;anne='otur';lp=.5+.5*math.sin(q*13);g_=sm(.05,.35,q)*(1-sm(L*.66,L*.78,q));ku.update(h=.45,pit=lerp(.0,.42,g_)+.05*lp*g_,yaw=-.42,kulak=.05);kd=np.array([.06*g_,0,-.14*g_]);serbest=('ic',g_*(.35+.65*lp)) if g_>.3 else None;ic('kalp1',.66,.62,.5,99,.7);ic('kalp2',-.70,.72,.9,99,.55);ic('tik',.52,.05,L*.72,99,.6);k0=(.42,.20,.52,-64,17,5.0);k1=(.45,.18,.50,-61,15,4.5)
        elif n==13:
            pl=-1;buzlu=True;w_=q-.95;kas=1 if q>.95 else 0;ku.update(h=.6,yaw=-.45,pit=.30-.30*sm(.90,1.02,q),kulak=.15+.8*sm(.92,1.02,q));yer=dis(-.05*sm(.9,1.1,q),0,.09*math.exp(-((w_-.12)/.08)**2));ic('gunes',-.76,.60,.05,99,.52);ic('unlem',.70,.20,.98,99,.58);k0=(.52,0,.46,-64,18,4.8);k1=(.62,0,.44,-62,22,4.25)
        elif n==14: dk=.10;pl=-1 if q<.16 else None;buzlu=True;ku.update(yaw=-.45,pit=.05);akis=(sm(L*.32,L*.50,q),'temiz') if q>L*.25 else None;ic('tik',.72,.47,.45,99,.5);ic('saat',-.68,.50,.95,99,.42);k0=(.62,0,.50,-64,19,4.9);k1=(.70,0,.50,-62,18,4.5)
        elif n==15:
            g_=sm(1.55,L-.45,q);kr=1;y_=-1.05*(1-min(q/1.6,1));yer=dis(y_,0);yur=(y_+1.05);ykat=1-sm(1.35,1.62,q);ku={k:lerp(dict(h=.8,tit=0,kulak=.15,yaw=-.30,pit=.05,rol=0)[k],KU0[k],g_) for k in KU0};kd=kd*g_;sog=.14*g_;kas=1 if q>L-.5 else 0;yas_v=q>L-.12;serbest=None;yapisik=q>L-.50;serbest=('uzan',sm(L-.50,L-.20,q)) if yapisik else None;k0=(.45,.75,.80,-68,12,8.2);gk=sm(.5,L-.15,q);erime=1-sm(L-.24,L-.06,q)
    if n==5 and q>L*.56: u=(q-L*.56)/(L*.44);anne=None;k0=(.92,.06,.40,-70,30,3.6);k1=(.92,.06,.38,-68,29,3.2)
    if n==8 and q>L*.52: u=(q-L*.52)/(L*.48);k0=(.26,.0,.56,-52,8,2.9);k1=(.28,0,.57,-50,7,2.55)
    if n==1 and q>L*.60: u=(q-L*.60)/(L*.40);k0=(.02,.55,.80,-60,8,3.5);k1=(.06,.50,.76,-58,7,3.1)
    if n in(5,6,7,11,12,13,14,2) and not uyku: ku['yaw']+=.05*math.sin(t*1.3);ku['rol']+=.03*math.sin(t*1.6+2)
    # --- ışık, kamera ---
    son=Z[-1];ax=t if n!=15 else t-son
    if disari:
        g=u*u*(3-2*u);k=[lerp(x,y,g if n!=15 else gk) for x,y in zip(k0,k1)];hd=dis(k[0],k[1],k[2]);sabah=n in(13,14);sun.color=(1,.95,.82) if sabah else(.86,.93,1);so.rotation_euler=(math.radians(48),math.radians(-24),math.radians(-20))
    elif icte: k=(0,0,0,-90+4*(u-.5),7,5.3-.6*u);hd=np.array(IC)+np.array([0,0,.22]);sun.color=(1,1,1);so.rotation_euler=(math.radians(60),0,0)
    else: g=u*u*(3-2*u);k=[lerp(x,y,g) for x,y in zip(k0,k1)];hd=np.array(OD)+np.array(yn(k[0],k[1],k[2]));sun.color=(1,1,1);so.rotation_euler=(math.radians(38),math.radians(20),math.radians(-18))
    if n==15:   # yön de ilk kareninkine tam otursun
        pass
    az,el_=math.radians(k[3]),math.radians(k[4]);cd=np.array([math.cos(az)*math.cos(el_),math.sin(az)*math.cos(el_),math.sin(el_)]);ds=k[5];cp=hd+ds*cd
    co.location=cp;co.rotation_euler=(Vector(hd)-Vector(cp)).to_track_quat('-Z','Y').to_euler();sag=np.cross(-cd,[0,0,1]);sag/=np.linalg.norm(sag);yuk=np.cross(sag,-cd);RZ=az+math.pi/2
    # kapı rengi: 11–14 kendi kapın (kırmızı), diğerleri komşunun kapısı (yeşil)
    bizim=n in(11,12,13,14);renk_ayar('3F6F78','8E3B34' if bizim else '3F6F78');renk_ayar('4F8993','B5524A' if bizim else '4F8993')
    # --- kedi ---
    ku['pit']-=.16*cek;ku['rol']+=.10*cek;kd=kd+np.array([-.10,0,.035])*cek
    kd=kd+np.array([-.07,0,.02])*cek*(n==0);yer=yer+R0@np.array([-.07*cek*(n==0),0,.05*(n==0)*cek*abs(math.sin(q*9))])
    P=poz(ax,kd=tuple(kd),**ku)
    if yur is not None: Py=poz(ax,kd=tuple(kd),yuru=yur,**ku);P['ayak']=[lerp(x,y,ykat) for x,y in zip(P['ayak'],Py['ayak'])]
    for o in(ko,): o.hide_render=icte
    gizle(kf,icte);gizle(gv,icte)
    if not icte: ag_yaz(kme,P,KM)
    R=koy(ko,kf,P,yer,yon);SOG.default_value=sog;M_=np.eye(4);M_[:3,:3]=R;M_[:3,3]=np.array(yer)+R@np.array([0,0,P['gz']]);gv.matrix_world=Matrix(M_)
    if not icte:
        for o in kbas+ksirt: o.scale=(max(kr,1e-4),)*3
        bl=t%2.7;kirp=1-.93*max(0,1-abs(bl-1.35)/.085)
        kirp=1 if n in(0,3,15) or kirp>.62 else .07
        kpl=uyku or kirp<.1
        for e in goz: gizle(e,kpl);e.scale=(1,1,kirp*goz_a*.92)
        for o in kapali: o.hide_render=not kpl
        for o in kaslar: o.hide_render=not kas or uyku
        yas[0].hide_render=True;yas[1].hide_render=not yas_v;yas[1].scale=(.7,1.3,1.6);yas[1].location=Vector(yp(.165,-.095,.010))+Vector((R@P['kR']).T@cd0*.14)
        gizle(ag,not(yapisik or serbest is not None));ag.scale=(1,1.25,1.25)
        gizle(hav,not havlu);hav.scale=(1,1+.05*math.sin(t*22)*(n==9 and q<L*.58),1);hav.location=(.075*math.sin(q*16)*(n==9 and q<L*.58),0,0)
        for o,y,z,f in islak: w=(t*.7+f)%1;o.hide_render=not wet;o.location=yp(y,z-.14*w,.010);o.scale=(max(math.sin(math.pi*w),.02),)*3
    # --- kaplar ---
    eg=(.10+.12*(n==0))*cek+.045*tik_;kp=dis(.92,0,KZ);gizle(kap,not(disari and metal));kap.matrix_world=Matrix.Translation(Vector(kp)+Vector((0,0,.10*abs(eg))))@Matrix.Rotation(-eg,4,Vector(R0@np.array([0,1,0])))
    if n==11 and disari: s_=max(KON_,1e-3);kap.matrix_world=Matrix.Translation(Vector(kp))@Matrix.Scale(s_,4)
    gizle(kirag,not(disari and metal and(n<=7 or n==15)) or erime>.97);kirag.scale=(max(1-erime,1e-3),)*3
    pz=None if pl is None else((1,1,1) if pl<0 else zipla(q-pl));gizle(pkap,pz is None or not disari);gizle(pbuz,pz is None or not buzlu)
    if pz: pkap.location=kp;pkap.scale=[max(x,1e-3) for x in pz];(pufs.append((a+pl,kp+np.array([0,0,.1]))) if pl>0 else 0)
    dz=zipla(q-dk) if dk else None;gizle(dkap,dz is None)
    if dz: dkap.location=dis(1.0,0,KZ);dkap.scale=[max(x,1e-3) for x in dz];pufs.append((a+dk,dis(1.0,0,.3)))
    # --- dil ---
    gor=not icte and(yapisik or serbest is not None);dlo.hide_render=dco.hide_render=not gor
    if gor:
        agz=np.array(yer)+R@(P['kc']+P['kR']@np.array([K.yuzey(0,-.14)-.02,0,-.145]));Mk=np.array(kap.matrix_world);uc=(Mk@np.r_[UCL,1])[:3];uc2=uc+R0@np.array([.08,0,-.015])
        if serbest is None: dil_kur(agz,uc,uc2)
        elif isinstance(serbest,tuple) and serbest[0]=='uzan': g_=serbest[1];dil_kur(agz,lerp(agz+R0@np.array([.03,0,-.02]),uc,g_),lerp(agz+R0@np.array([.06,0,-.05]),uc2,g_))
        elif isinstance(serbest,tuple): g_=serbest[1];h_=dis(.80,0,KZ+.20);dil_kur(agz,lerp(agz,h_,g_*.9),lerp(agz+np.array([0,0,-.04]),h_+np.array([0,0,-.03]),g_),.045,.062,.02)
        else: yn2=R@P['kR'];g_=serbest;dil_kur(agz,lerp(uc,agz+yn2@np.array([.035,0,-.045]),g_),lerp(uc2,agz+yn2@np.array([.045,0,-.10]),g_),.05,lerp(.115,.058,g_),lerp(.05,.01,g_))
    # --- anne ---
    gizle(af,anne is None);ao.hide_render=anne is None
    if anne:
        dil.scale=YOK;ol=1.45 if anne=='yala' else 1.16;ya=YON0
        if anne=='kos': s_=min(q/1.25,1);x_=lerp(-2.7,-.42,s_);kk=sm(1.1,1.45,q);Pa=poz(ax,h=1.,tit=0,kulak=.3+.6*kk,yaw=-.25-.35*kk,pit=.05+.36*kk,rol=.10*kk,yuru=(x_+2.7)/1.16);Pb=poz(ax,h=1.);Pa['ayak']=[lerp(x,y,1-kk) for x,y in zip(Pb['ayak'],Pa['ayak'])];yl=dis(x_,.72)
        elif anne in('dur','otur'): Pa=poz(ax,h=1.,tit=0,kulak=.85 if anne=='dur' else .1,yaw=-.60+.10*math.sin(t*1.7),pit=.41+.05*math.sin(t*2.3),rol=.10);yl=dis(-.42,.72)
        else: Pa=poz(ax,h=1.,tit=0,kulak=0,yaw=.62,pit=.50+.16*math.sin(q*7),rol=.1);yl=EV+K.rot(YON)@np.array([-.34,-.66,.04]);dil.scale=(1.5,1.4,1.4);ya=YON+.12
        ag_yaz(ame,Pa,AM,.015);koy(ao,af,Pa,yl,ya,ol)
    gizle(yuva,True);gizle(topak,True);gizle(organ,True)
    for x in akrep: gizle(x,True)
    # --- sürahi ve su ---
    for e in ES.values(): gizle(e,True)
    su.hide_render=True
    for o in sicra: o.hide_render=True
    if akis:
        yg,tur=akis;e=ES['surahi'];gizle(e,False);hed=dis(.92,0,0)+R0@np.array([-.135,.215,0])+np.array([0,0,KZ+HK+.045]) if tur!='temiz' else dis(1.0,0,KZ+.38);b0=.95*yg;c_,s_=math.cos(-b0),math.sin(-b0);X=-.20*c_+.19*s_;ZZ=.20*s_+.19*c_
        gel=(1-sm(0,.35,q))*.9 if n in(5,) else((1-sm(L*.25,L*.38,q))*.9 if tur=='temiz' else(.9*sm(L*.54,L*.72,q) if n==7 else 0));yks=.42 if tur!='temiz' else .40
        p=hed+sag*(-X+gel)+np.array([0,0,yks]);e.location=Vector(p);e.rotation_euler=(0,-b0,RZ);e.scale=(1,1,1)
        if tur=='sicak': dn('buhar',p+np.array([0,0,.27+.02*math.sin(t*7)]),-1,99,1.1)
        if yg>.75:
            ust=p+sag*X+np.array([0,0,ZZ]);su.hide_render=False;su.location=hed;su.scale=(1+.1*math.sin(t*30),1+.1*math.sin(t*30),max(ust[2]-hed[2],.02));dx=ust-hed;su.rotation_euler=(0,0,0)
            for j,o in enumerate(sicra): w=(t*2.3+j*.2)%1;an=j*1.256+t;o.hide_render=False;o.location=hed+np.array([.13*w*math.cos(an),.13*w*math.sin(an),.12*math.sin(math.pi*w)]);o.scale=(1-.7*w,)*3
    # --- ikon ve eşyalar ---
    for g_ in G:
        tur,ad,p,ol,s,e_=g_[:6]
        if q>=e_: continue
        z=zipla(q-s)
        if z is None: continue
        e=ES[ad];gizle(e,False)
        if tur=='ekran': sx,sy,d=p;uz=ds-d;e.location=Vector(hd+cd*d+sag*sx*.16875*uz+yuk*(sy*.30*uz+.012*math.sin(t*6)));e.rotation_euler=(0,0,RZ);f=ol*uz/3.4
        else: e.location=Vector(p);f=ol;rz,ry=g_[6];e.rotation_euler=(0,ry,rz or RZ)
        e.scale=[max(x*f,1e-4) for x in z]
        if ad=='saat':
            nr=np.array([math.sin(RZ),-math.cos(RZ),0])
            for x,hz in zip(akrep,(1.,12.)): gizle(x,False);x.rotation_euler=(0,2*math.pi*2*min(max((q-s)/(L-s),0),1)*(hz if hz==1 else 6),RZ);x.location=e.location+Vector(nr*.075*f);x.scale=e.scale
    # --- puf ---
    et=[(t-s,p) for s,p in pufs if 0<=t-s<.6]
    for o,ac,r,z in puf:
        if et: w,p=et[-1];d=.22+.45*(1-(1-w/.6)**3);bb=r*.32*min(w/.05,1)*(1-sm(.10,.5,w));o.hide_render=False;o.scale=(max(bb,1e-4),)*3;o.location=Vector(p)+Vector((d*math.cos(ac),d*math.sin(ac),(.08+z+.3*w)*.6))
        else: o.hide_render=True
    # --- yakın kesit ---
    gizle(mak,not icte);gizle(mdil,not icte)
    if icte:
        mdil.location=IC+Vector((0,0,.30*(1-sm(0,.18,u))+.10*max(0,math.sin((u-.62)*20))*(u>.62)*.35));mdil.scale=(1,1,1-.04*math.exp(-((u-.2)/.06)**2))
        for o,x in kr_: g_=sm(.20+.22*x,.45+.22*x,u);o.scale=(max(g_,1e-3),max(g_,1e-3),max(g_*1.25,1e-3))
        for j,o in enumerate(buz): gizle(o,False);o.parent=None;g_=sm(.35+.06*j,.5+.06*j,u);o.location=IC+Vector(((-.44,.44,-.40,.42,0)[j],-.62,(.95,.88,-.42,-.40,1.12)[j]+.02*math.sin(t*4+j)));o.scale=(max(g_*.9,1e-3),)*3
    else:
        for j,o in enumerate(buz):
            gizle(o,not yaklas)
            if yaklas: g_=sm(.35+.06*j,.5+.06*j,u);o.parent=None;o.location=Vector(hd+cd*.55+sag*(.78,-.80,.74,.62,.72)[j]*.16875*(ds-.55)+yuk*((.44,-.22,.20,.66,-.42)[j]*.30*(ds-.55)+.006*math.sin(t*4+j)));o.rotation_euler=(0,0,RZ);o.scale=(max(g_*.42,1e-3),)*3
    # --- kar ---
    for o,m_q,m_u,f0,hz in kar:
        o.hide_render=not disari or n in(13,14)
        if disari: y_=((f0-ax*hz/3.0)%1)*2-1;o.location=Vector(cp0-cd0*m_q+rt*(m_u+.02*math.sin(ax*2*math.pi/3+f0*9))*m_q*.40+up*y_*m_q*.40);o.hide_render=o.location.z<.12 or n in(13,14)
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
akrep=[]
for w,h in((.036,.20),(.024,.29)):
    bb=set(bpy.data.objects);kutu((w,.01,h),(0,0,h/2),isik('2B1D1A'),0,0);akrep.append(bos('akrep',topla(bb)))
os.makedirs(OUT,exist_ok=True)
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE'
for o in bpy.data.objects:
    if o.type!='LIGHT': o.visible_diffuse=False;o.visible_glossy=False
S.cycles.use_adaptive_sampling=False
import time
if __name__=='__main__' and not os.environ.get('DENE'):
    for i in KARE:
        if os.path.exists(f'{OUT}/k{i:04d}.png'): continue
        z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
