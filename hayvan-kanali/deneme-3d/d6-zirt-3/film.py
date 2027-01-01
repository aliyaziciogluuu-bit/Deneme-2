"""Zırt bölüm 3: kapıda vedalaşma. kullanım: film.py ÇIKTI "[kareler]" boy% örnek. Karakterler d4 ve d5'ten."""
import sys,os
BU6=os.path.dirname(os.path.abspath(__file__));p_=open(BU6+'/../d5-zirt-2/film.py').read().split("hlk=[donel(")[0].replace("os.path.dirname(os.path.abspath(__file__))","'%s/../d5-zirt-2'"%BU6).replace('"..","d5-zirt-2"','"..","d6-zirt-3"')
exec(p_)
from PIL import ImageFont
from mathutils import Matrix,Euler
KX=28.;grup(koygunduz,(KX,0,0))
def kapi():
    im=Image.new('RGB',(1500,1800),'#F1DDBE');d=ImageDraw.Draw(im);random.seed(3)
    for y in range(1300,1800,100):
        x=-random.randint(0,90)
        while x<1500: w=random.randint(110,210);d.rounded_rectangle([x+5,y+5,x+w-5,y+95],26,fill=random.choice(['#CDB79A','#BFA98C','#D8C4A8','#C6AE90']));x+=w
    d.rectangle([70,520,360,980],fill='#7A4B2C');d.rectangle([98,548,332,952],fill='#FFD98A');d.rectangle([205,548,225,952],fill='#7A4B2C');d.rectangle([98,740,332,760],fill='#7A4B2C')
    duzlem(2.5,3.0,(1.05,.9,1.5),resm('duv3',im),(math.pi/2,0,0));kutu((.10,.2,3.0),(-.22,.92,1.5),duz('8E5A35'),.01,.012)
    im=Image.new('RGB',(600,1300),'#F7B955');d=ImageDraw.Draw(im)
    for i in range(0,600,75): d.rectangle([i,0,i+36,1300],fill='#F2A844')
    d.rectangle([330,330,540,560],fill='#8E5A35');d.rectangle([350,350,520,540],fill='#FFF3DC');d.rectangle([0,1120,600,1300],fill='#A8442F')
    duzlem(1.02,2.14,(.72,.885,1.10),resm('ic3',im,True),(math.pi/2,0,0))
    for x in(.17,1.27): kutu((.13,.16,2.28),(x,.84,1.14),duz('6E4226'),.02,.013)
    kutu((1.24,.17,.13),(.72,.84,2.30),duz('6E4226'),.02,.013);kutu((.07,.86,2.10),(1.40,.42,1.10),duz('3E8E8A'),.02,.013);kure(.045,(1.34,.06,1.05),duz('F2C14E'),.008)
    kutu((1.5,.75,.10),(.72,.50,.05),duz('C9B79C'),.02,.012);kutu((.80,.34,.03),(.66,.0,.02),duz('C4302B'),.01,.010)
    kutu((3.0,.62,.10),(1.05,.72,3.02),duz('8E5A35'),.02,.013)
    for i in range(14): o=donel([(.115,-.34),(.115,.34)],(-.35+.21*i,.64,3.16),duz(['D2583F','C24B34'][i%2]),.011,24);o.rotation_euler=(math.radians(62),0,0)
    for j,(x,y,c) in enumerate(((-.02,.62,'C4302B'),(.05,.50,'3D7BD9'))): pass
    for x,y,c in((-1.15,-.5,'FF7FA5'),(1.15,-1.15,'FFFFFF'),(-.80,-1.5,'FFFFFF'),(.70,-1.6,'C79BEF')): cicek(x,y,c)
grup(kapi,(KX,0,0));lam=kure(.085,(KX+.72,.60,2.52),isik('FFE9A1'),.009)
# ---- komşu kadın
kk_=bosl('komsu')
def kg():
    kure(.36,(0,.02,.78),duz('4FA37A'),.015,(1.02,.90,1.12));kure(.40,(0,-.05,.56),duz('D9577F'),.014,(1.05,1.05,.62))
    for i in range(9): a=-2.7+.27*i;kure(.030,(.415*math.cos(a),-.05+.415*math.sin(a),.56+.07*(-1)**i),duz('FFE3EC'),0)
    for s in(-1,1): boru([(s*.14,-.34,.42),(s*.14,-.36,.14)],.062,ten,.011);kure(.088,(s*.14,-.42,.07),duz('3D7BD9'),.011,(1,1.45,.72))
grup(kg,par=kk_)
def kbas():
    kure(.37,(0,0,0),ten,.015,(1.04,.95,1.0));kure(.058,(0,-.375,-.060),ten2,.010,(1.1,.9,.95))
    for s in(-1,1): yanak(s*.245,-.285,-.110,.062,'FF8FA3');boru([(s*.01,-.318,.300),(s*.11,-.305,.272),(s*.21,-.25,.19)],.030,duz('5A3526'),.007,.6)
    o=kure(.43,(0,.035,.02),duz('FF8FB8'),.013,(1.02,.95,1.04));kes(o,(0,-.13,0),(0,-1,0));q=kure(.07,(0,-.24,-.40),duz('FF8FB8'),.010,(1.3,.7,.9))
    for i in range(11): a=math.radians(-35+250*i/10);kure(.038,(.418*math.cos(a),-.145,.02+.424*math.sin(a)),duz('FFFFFF'),.005);kure(.017,(.418*math.cos(a),-.185,.02+.424*math.sin(a)),duz('FFD34A'),0)
kb=grup(kbas,par=kk_,s=1.04);KG=[egoz(s*.140,-.325,.030,.088,'3F7F4A',s*.32,kb) for s in(-1,1)]
kks=[grup(lambda s=s:kas(0,0,0,.060,-s*.012,'4A2A1E',.015,.020),(s*.15,-.385,.165),par=kb) for s in(-1,1)]
kac=grup(lambda:agiz(0,0,.066,'ac','A3203A'),(0,-.372,-.200),par=kb);kkp=grup(lambda:agiz(0,0,.060,'gul'),(0,-.378,-.185),par=kb);kl,kr2=[Kol(.064,duz('4FA37A'),ten,.064,kk_,.012) for _ in(0,1)]
def cayd():
    for z,r,c in((0,.13,'D6402F'),(.19,.095,'E4574F')): kure(r,(0,0,z),duz(c),.010,(1.1,1.1,.85));boru([(-r*.9,0,z),(-r*1.7,0,z+.03),(-r*2.0,0,z+.12)],.022,duz(c),.007);boru([(r*1.0,0,z-.03),(r*1.75,0,z+.02),(r*1.0,0,z+.09)],.014,duz('2F2622'),.006)
    kure(.028,(0,0,.29),duz('2F2622'),.006)
cyd=grup(cayd,s=.95,par=kk_)
# ---- pil
def pilr(v,yan):
    im=Image.new('RGB',(520,300),'#2B1D1A');d=ImageDraw.Draw(im);c=('#FF3B3B' if yan else '#7A1E1E') if v else '#5A5560';d.rounded_rectangle([14,14,506,286],40,fill='#FFF6E6');d.rounded_rectangle([34,34,486,266],28,fill='#3A2A2A')
    if v: d.rounded_rectangle([48,48,48+max(40,int(v*22)),252],16,fill=c)
    d.text((275,150),'%'+str(v),font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',170),fill='#FFFFFF' if yan or not v else '#FFB0B0',anchor='mm');return im
pk=grup(lambda:(kutu((.285,.04,.170),(0,.02,0),duz('2B1D1A'),.02,.008),kutu((.03,.03,.07),(.155,.02,0),duz('2B1D1A'),.01,.006)),(0,-.262,.475),s=1.12,par=zk)
PL={(v,y):duzlem(.275,.160,(0,-.004,0),resm('pil%d%d'%(v,y),pilr(v,y),True),(math.pi/2,0,0)) for v in(5,3,2,1,0) for y in(0,1)}
for o in PL.values(): o.parent=pk
# ---- açılışta Zırt'ın çektiği etek ucu (uçları karede konur)
etk=boru([(0,0,0),(.1,0,0),(.2,0,0)],.105,duz('6A4796'),.012,.42)
# ---- gökyüzü, mevsim
gun=kure(.26,(0,0,0),isik('FFD84A'),0);ay_=kure(.24,(0,0,0),isik('FFF3C5'),0);yl=[kure(.022,(KX-1.55+.33*(k*7%10)+.1*(k%3),5.2,2.7+.23*(k*5%9)),isik('FFFFFF'),0) for k in range(14)]
random.seed(8);kr3=[(kure(.030,(0,0,0),isik('FFFFFF'),0),random.uniform(-1.5,1.5),random.uniform(-1.6,.5),random.random(),random.uniform(.8,1.3)) for _ in range(60)]
yp=[(kure(.055,(0,0,0),duz(random.choice(['E98B3A','D6602F','F2C14E'])),.006,(1,.25,.7)),random.uniform(-1.4,1.3),random.uniform(-1.5,.3),random.random()) for _ in range(16)]
def karz():
    im=Image.new('RGB',(64,64),'#F4F8FF');duzlem(9,7,(0,-1.5,0),resm('karz',im));random.seed(5)
    for x,y,r in((-1.1,-.9,.34),(1.05,-.9,.36),(-.55,-1.9,.30),(.6,-2.0,.34),(-1.25,.3,.42)): kure(r,(x,y,-.06),duz('FFFFFF'),.010,(1.3,1,.42))
kz=grup(karz,(KX,0,0))
kap_=lambda par,z,r:(lambda o:o)(grup(lambda:(lambda q:kes(q,(0,0,0),(0,0,-1)))(kure(r,(0,0,0),duz('FFFFFF'),.010,(1.15,1.05,.62))),(0,.0,z),par=par))
KP=[(kap_(nb,.30,.30),.30),(kap_(db,.36,.30),.36),(kap_(kb,.30,.30),.30),(kap_(zkf,.36,.30),.36)]
yum=[grup(lambda:kure(.055,(0,0,.05),duz('FFF6EA'),.007,(.85,.85,1.15)),(0,0,0)) for _ in range(4)]
for o,g_ in((ay_,2.6),(lam,2.8)):
    for n in o.data.materials[0].node_tree.nodes:
        if n.type=='EMISSION': n.inputs[1].default_value=g_
tint=duzlem(6,8,(0,0,0),cam_mat('070D42',.5));tint.visible_shadow=False;TM=[n for n in tint.data.materials[0].node_tree.nodes if n.type=='MIX_SHADER'][0]
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.lens=50;cam.sensor_height=30
ZS=tuple(zte[1].scale)
def ag(k,t):
    for t0,L in O['agiz'][k]:
        i=(t-t0)*30
        if 0<=i<len(L): j=int(i);return L[j] if j+1>=len(L) else lerp(L[j],L[j+1],i-j)
    return 0.
def agz(ac,kp,a,genis=1.,w=1.): gizle(ac,a<.12);gizle(kp,a>=.12);ac.scale=(w*(.75+.35*a),1,max(.25,1.25*a*genis))
karis=lambda P,Q,g:[lerp(arr(*a),arr(*b),g) for a,b in zip(P,Q)];IDL=[(.19,-.02,.56),(.33,-.05,.44),(.35,-.13,.28)];ayna=lambda P:[(-x,y,z) for x,y,z in P]
CK=[('pil',0,O['c2']),('kalk',O['c2'],O['c3']),('cay',O['c3'],O['c4']),('dur',O['c4'],O['c5']),('kapi',O['c5'],O['y1']),('yakin',O['y1'],O['y2']),('kapi2',O['y2'],O['c6']),('bitti',O['c6'],O['c7']),('uyku',O['c7'],O['c8']),('yat',O['c8'],O['c9']),('kal',O['c9'],O['c10']),('uyan',O['c10'],SON+.01)]
X=KX
KM=dict(pil=((X+.06,-.5,.96),3,4.95,(X+.06,-.5,.97),3,4.65),kalk=((X-.40,0,1.20),4,4.5,(X-.36,0,1.24),4,3.9),cay=((X+.74,0,1.18),4,5.2,(X+.74,0,1.24),4,4.3),dur=((X+.06,-.2,1.06),6,6.6,(X+.06,-.2,1.08),6,5.9),
 kapi=((X-.10,-.1,1.16),7,7.6,(X-.10,-.1,1.14),7,6.9),yakin=((X-.02,-.9,.94),3,3.1,(X-.02,-.9,.98),3,2.6),kapi2=((X-.10,-.1,1.14),7,7.5,(X-.10,-.1,1.10),7,6.5),bitti=((X-.04,-.9,.76),7,4.5,(X+.34,-.9,.50),9,4.6),
 uyku=((X-.34,-.2,1.14),5,4.9,(X-.34,-.2,1.18),5,4.2),yat=((X+.60,0,1.24),4,4.6,(X+.60,0,1.28),4,3.7),kal=((X-.38,-.2,1.22),5,4.3,(X-.38,-.2,1.28),5,3.6),uyan=((X+.06,-.5,.96),3,4.95,(X+.06,-.5,.96),3,4.95))
kr_=lambda t:(lambda a_,f,f2=0:a_*math.sin(t*f+f2))
def kare(i):
    t=i/FPS;n,a,b=[c for c in CK if c[1]<=t][-1];g=min(1,(t-a)/(b-a));q=t-a;gs=g*g*(3-2*g);kr=kr_(t);B=O['B'];bt=(t-O['s'])/B
    az,an,ak=ag('zirt',t),ag('nine',t),ag('komsu',t);hx,e1,d0,hy,e2,d1=KM[n];h=lerp(arr(*hx),arr(*hy),gs);d=lerp(d0,d1,gs);el=lerp(e1,e2,gs)
    if n=='dur': h=h+arr(.05*math.exp(-q*8)*math.sin(q*40),0,0)
    if n=='cay': h=h+arr(0,0,.04*math.exp(-q*8)*math.cos(q*40))
    if n=='bitti' and t>O['dus']+.22: u=t-O['dus']-.22;h=h+arr(0,0,.05*math.exp(-u*9)*math.cos(u*42))
    e_=math.radians(el);cp=h+d*arr(0,-math.cos(e_),math.sin(e_));co.location=cp;co.rotation_euler=(Vector(h)-Vector(cp)).to_track_quat('-Z','Y').to_euler();fw=arr(0,math.cos(e_),-math.sin(e_))
    # gün/mevsim: türküde iki gün geçer, sonrası gece; uyanışta sabah
    fl=n in('kapi','yakin','kapi2');gc=(.5-.5*math.cos(min(1,bt/3.0)*math.pi)*1)*(1-sm(4.6,5.4,bt))+sm(6.6,7.8,bt) if fl else 1. if n in('bitti','uyku','yat','kal') else 0.;gc=max(0,min(1,gc));gz=sm(-.2,.6,bt)*(1-sm(2.6,3.4,bt)) if fl else 0.;ks=sm(3.2,7.,bt) if fl else 1. if n in('bitti','uyku','yat','kal') else 0.
    tint.hide_render=gc<.03;TM.inputs[0].default_value=.45*gc;tint.location=cp+fw*1.0;tint.rotation_euler=co.rotation_euler;kirmizi.hide_render=True
    for o,*_ in ciz: o.hide_render=True
    for o,*_ in blt: gizle(o,True)
    for o in alv+dum+yld: o.hide_render=True
    for o,*_ in cop: o.hide_render=True
    for o in(ter,ufo,mas,orgu,kasik,tab,gbk,zot,cay_,bst): gizle(o,True)
    for o in zte+TB: gizle(o,True)
    lam.hide_render=True   # gece ikinci ay gibi duruyordu
    sx=lambda u:(KX-1.45+.35*math.sin(u*math.pi),5.0,1.9+1.6*math.sin(max(0,min(1,u))*math.pi))
    u1=.5+.5*min(1,max(0,bt)/2.6);gun.hide_render=not fl or not(bt<2.7 or 4.9<bt<7.);gun.location=(KX-1.25,5.0,lerp(3.4,1.3,sm(.3,2.6,bt)) if bt<3 else lerp(1.3,3.4,math.sin(max(0,min(1,(bt-4.9)/2.1))*math.pi)))
    ay_.hide_render=gc<.4;v=(bt-2.2)/2.6 if bt<5 else (bt-6.8)/4. if fl else .62;ay_.location=(KX-1.20,5.0,1.6+1.9*math.sin(max(0,min(1,v))*math.pi*(.5 if not fl or bt>5 else 1)))
    for o in yl: o.hide_render=gc<.5
    for o,x,y,f,s in kr3: u=(f+t*(1.1 if fl else .30)*s)%1;o.hide_render=ks<.06 or f>ks+.1 or n=='uyan';o.location=(KX+x+.08*math.sin(t*3+f*9),y,3.3*(1-u))
    for o,x,y,f in yp: u=(f+t*.9)%1;o.hide_render=not(fl and .5<bt<4.);o.location=(KX+x-.5*u,y,3.2*(1-u));o.rotation_euler=(t*5+f*6,t*4,0)
    gizle(kz,ks<.04);kz.location.z=lerp(-.14,.012,ks)
    for o,z in KP: gizle(o,ks<.15);o.scale=(.55+.45*ks,.55+.45*ks,max(.05,1.25*ks))
    # ---------- Zırt
    zv=n not in('kalk','cay','yat');gizle(zk,not zv);bl=(t*.37+.05)%1<.030;L_,R_=ayna(IDL),IDL;bx=bz=0.;bu=1.;kp=1. if bl else 0.;rx=ry=rz=0.;pn=0.;zk.rotation_euler=(0,0,0);zk.scale=(.86,)*3;zk.location=(KX-.02,-.95,0);gizle(zks_,True)
    for o in zbc: gizle(o,True)
    for o in zay: o.location=(0,0,0);gizle(o,True)
    for o in zte: gizle(o,not zv);
    for s,o in zip((-1,1),zte): o.location=(s*.135,-.08,.035);o.rotation_euler=(0,0,0);o.scale=ZS
    pv=5;an0=1.
    if n in('pil','uyan'):
        # iki eliyle eteğe asılır: geriye yatar, ayakları sırayla kayar; nine kımıldamaz
        ck=.5+.5*math.sin(t*9+1.2);w=1. if n=='pil' else sm(O['uyan']-.04,O['uyan']+.08,t);k=math.sin(t*26)
        zk.location=(KX+.08+.04*ck,-.95,.0);zk.scale=(.92,)*3;zk.rotation_euler=(0,w*(.20+.14*ck),0);bu=1.10;pn=w;kp=1-w;bx=-.30*w;bz=.16*w;rx=-.04;ry=w*(-.16+.03*k)
        R_=karis(IDL,[(.17,-.10,.56),(-.06,-.38,.67),(-.40,-.36,.62+.01*k)],w);L_=karis(ayna(IDL),[(-.19,-.04,.56),(-.34,-.20,.60),(-.47,-.30,.66+.01*k)],w)
        for j,o in enumerate(zte): v_=(t*2.6+.5*j)%1;o.location.x+=w*(.10-.20*v_);o.location.z+=w*(.05 if j else .0)+w*.07*math.sin(v_*math.pi);o.rotation_euler=(0,-w*.25,0)
    elif n=='dur': u=sm(.1,.3,q);bu=1+.16*u;kp=0;bx=0;pn=u;R_=karis(IDL,[(.19,-.02,.56),(.40,-.12,.44),(.28,-.34,.40)],u);pv=5 if q<.7 else 3
    elif n=='kapi': bx=.42*math.sin(t*7);pn=1;pv=3 if bt<2 else 2;kp=.35;ry=.05*math.sin(t*7);bz=.15
    elif n=='yakin': bx=.5*(1 if math.sin(t*9)>0 else -1);bz=.12;kp=.45;pn=.7;pv=2;ry=.02*kr(1,50);az=max(az,.0)
    elif n=='kapi2': kp=.55+.2*math.sin(t*2);pn=.8;pv=1;rz=0;ry=.10*math.sin(t*2.4);rx=.10;bz=-.2
    elif n=='bitti':
        pv=1 if q<.35 else 0;kp=.75 if q<.35 else 1;rx=.16;u=max(0,t-O['dus']);w=min(1,(u/.22)**2);zk.rotation_euler=(0,1.45*w,0);zk.location=(KX-.12+.06*math.sin(q*20)*(w<.02)*.2,-.95,.20*w)
    elif n in('uyku','kal'):
        pv=0;kp=1;zk.scale=(.66,)*3;zk.rotation_euler=(-.25,-1.20,0);zk.location=(KX-.02,-.62,.76+.02*math.sin(t*3));rx=.1
    zl.poz(L_);zr.poz(R_)
    yan=(t*2)%1<.5;pk.scale=((1.5 if n in('dur','kapi','kapi2') else 1.12),)*3
    for (v,y),o in PL.items(): o.hide_render=not zv or v!=pv or y!=(1 if yan or n=='uyan' and q<.05 else 0)
    if zv:
        zkf.rotation_euler=(rx,ry,rz);zkf.location=(0,0,1.02);bak(ZG,bx,bz,kp,bu);agz(zac,zkp,max(az,.55*pn if n in('pil','uyan','dur') else 0),1.2,1.25)
        for s,o in zip((-1,1),zks): o.location.z=.215+.03*az+.035*pn;o.location.x=s*.19;o.location.y=-.385;o.rotation_euler=(0,s*.50*pn,0);o.scale=(1+.2*pn,)*3
        sn=1. if pv==0 else .35 if n=='kapi2' else 0.
        for s,o in zip((-1,1),ANT): o.rotation_euler=(.9*sn,s*.9*sn+(.10*math.sin(t*9+s) if pv else 0),0)
        for j,o in enumerate(AB): o.data.materials[0]=isik('7C8088' if pv==0 else 'FF4040' if yan else 'FFF6B0')
    if n in('uyku','kal'): gizle(KP[3][0],True)
    if n in('uyku','kal') or n=='bitti' and t>O['dus']+.08: gizle(zay[1],False)
    if n in('uyku','kal'): gizle(zte[1],True)
    if n=='bitti' and t>O['dus']+.08:   # terlik ayaktan fırlar, Zırt'ın kafasına konar
        bpy.context.view_layer.update();u=min(1,(t-O['dus']-.08)/(O['pat']-O['dus']-.08));P0=arr(KX-.10,-1.05,.45);P1=arr(KX+.70,-1.12,.64);P=lerp(P0,P1,u)+arr(0,0,2.9*u*(1-u))
        M=Matrix.LocRotScale(Vector(P),Euler((0,(1-u)*-9.4,.9)),Vector([.86*k for k in ZS]));L=zk.matrix_world.inverted()@M;zte[1].location=L.to_translation();zte[1].rotation_euler=L.to_euler()
    # ---------- nine
    gizle(nk_,n=='yat');nk_.location=(KX-.50,.05,0);nk_.rotation_euler=(0,0,.10);nx=sm(0,1,1) ;rn=(0,.05*math.sin(t*8)*an,.30);bn=(.35,0);nkp_=1. if (t*.31+.3)%1<.03 else 0.;k9=math.sin(t*9);ND=[(.30,-.06,.98),(.42,-.24,.80),(.18,-.47,.76)];NR,NL=ND,ayna(ND)
    if n in('pil','uyan'): nk_.location=(KX-.43,.10,0);nk_.rotation_euler=(0,0,.05);rn=(-.03,.03*math.sin(t*3),-.10);bn=(-.25,.15);NR,NL=ND,ayna(ND)
    if n=='kalk': nk_.location=(KX-.40,.05,0);w=sm(.5,.75,q);rn=(.18*(1-w),.05*math.sin(t*7)*an,lerp(-.1,.30,w));bn=(lerp(.1,.35,w),lerp(-.5,.05,w));NR=karis(ND,[(.30,-.06,.98),(.52,-.22,1.02),(.62,-.34,1.28+.05*k9)],w)
    if n=='dur': w=sm(.02,.22,q);nk_.location=(KX-.50,.05,.10*math.sin(w*math.pi));nk_.rotation_euler=(0,0,lerp(-.9,.45,w));rn=(-.04,.07*math.sin(t*9)*an,.35);NR=karis(ND,[(.30,-.06,.98),(.52,-.34,1.0),(.62,-.52,1.22+.05*k9)],w);bn=(.42,.05)
    if fl: nk_.location.z=.03*abs(math.sin(bt*math.pi));nk_.rotation_euler=(0,0,.45);NR=[(.30,-.06,.98),(.50,-.34,.98),(.56,-.52,1.16+.12*math.sin(t*15))];NL=[(-.30,-.06,.98),(-.44,-.30,.92),(-.30,-.52,1.02-.10*math.sin(t*13))];rn=(-.03,.09*math.sin(bt*math.pi),.30);bn=(.42,0)
    if n=='bitti': w=sm(.85,1.05,q);nk_.rotation_euler=(0,0,.35);rn=(.22*w,0,.35);bn=(.35,-.45*w)
    if n in('uyku','kal'):
        nk_.location=(KX-.38,0,0);nk_.rotation_euler=(0,0,0);NR=[(.30,-.06,.98),(.52,-.34,.78),(.40,-.66,.70)];NL=[(-.30,-.06,.98),(-.48,-.34,.84),(-.36,-.72,.86)];rn=(.14,.05*math.sin(t*6)*an,.18);bn=(.25,-.45)
        if n=='kal': rn=(-.05,.06*math.sin(t*12),.30);bn=(.4,.1);nkp_=0
    nl.poz(NL);nr.poz(NR);nb.location=(0,-.06,1.43+.015*an);nb.rotation_euler=rn;bak(NG,*bn,nkp_,1.08 if n in('dur','kal') else 1.);agz(nac,nkp,an if n!='pil' else 0,1.2,1.15)
    for o in nks: o.location.z=.170+.035*an
    etk.hide_render=n not in('pil','uyan')
    if not etk.hide_render:
        bpy.context.view_layer.update();e1=zk.matrix_world@Vector(L_[-1]);e2=zk.matrix_world@Vector(R_[-1]);E=(e1+e2)/2;P0=Vector((KX-.27,-.30,.60));P1=P0.lerp(E,.55)+Vector((0,-.02,-.03))
        for q_,p_ in zip(etk.data.splines[0].bezier_points,(P0,P1,E)): q_.co=p_
    # ---------- dede: ayakta uyur, elinde Zırt'ın öbür terliği
    dv=n in('dur','kapi','kapi2');gizle(dk_,not dv);dk_.location=(KX-1.04,.30,0);uy=sm(.3,1.,bt) if fl else 0;dk_.rotation_euler=(0,.05*math.sin(t*2)*uy,.25);DL=[(-.30,-.06,.98),(-.42,-.20,.78),(-.22,-.44,.74)];DR=[(.30,-.06,.98),(.44,-.22,.84),(.34,-.44,.80)];dl.poz(DL);dr.poz(DR);gizle(bst,not dv);bst.location=DR[-1];bst.rotation_euler=(0,0,0)
    db.location=(0,-.06,1.43-.03*uy);db.rotation_euler=(.28*uy,.10*math.sin(t*1.8)*uy,.10);bak(DG,.3,0,uy,1.);agz(dac,dkp,.0)
    for o in dks: o.location.z=.155;o.rotation_euler=(0,0,0)
    # ---------- komşu
    kv=n not in('bitti','uyku','kal','pil','uyan');gizle(kk_,not kv);kk_.location=(KX+.68,.22,.10);kk_.rotation_euler=(0,0,-.35);KD=[(.30,-.06,.98),(.42,-.24,.80),(.20,-.46,.78)];KR_,KL_=KD,ayna(KD);rk=(0,.06*math.sin(t*9)*ak,-.20);bk=(-.35,0);kkp_=1. if (t*.29+.5)%1<.03 else 0.;cv=False
    if n=='cay': w=sm(0,.16,q);kk_.location=(KX+lerp(1.3,.62,w),.22,.10+.10*math.sin(w*math.pi));kk_.rotation_euler=(0,lerp(-.25,0,w),-.15);cv=True;KR_=[(.30,-.06,.98),(.52,-.26,.90),(.56,-.52,1.00+.03*k9)];KL_=[(-.30,-.06,.98),(-.48,-.24,1.0),(-.60,-.40,1.20+.06*k9)];kkp_=0
    if n in('dur','kapi','kapi2','kalk'): KL_=[(-.30,-.06,.98),(-.48,-.34,1.0),(-.50,-.54,1.16+.11*math.sin(t*14+1))] if n!='kalk' else KL_;kk_.location.z=.10+(.03*abs(math.sin(bt*math.pi+1)) if fl else 0)
    if fl: ak=.5+.5*math.sin(t*19)*math.sin(t*7);rk=(0,.08*math.sin(bt*math.pi+2),-.15)
    if n=='yat': w=sm(0,.18,q);kk_.location=(KX+.62,.15,.10+.10*abs(math.sin(q*10))*math.exp(-q*2));kk_.rotation_euler=(0,0,-.10);KR_=karis(KD,[(.30,-.06,.98),(.56,-.20,1.16),(.66,-.28,1.46)],w);KL_=ayna(KR_);kkp_=0;rk=(-.06,.07*math.sin(t*10),-.10)
    kl.poz(KL_);kr2.poz(KR_);gizle(cyd,not cv);cyd.location=arr(*KR_[-1])+arr(.0,-.10,.02);cyd.rotation_euler=(0,.10*math.sin(t*9),0);kb.location=(0,-.06,1.43+.015*ak);kb.rotation_euler=rk;bak(KG,*bk,kkp_,1.12 if n in('cay','yat') else 1.)
    if kv: agz(kac,kkp,ak,1.25,1.15)
    for o in kks: o.location.z=.175+.04*ak
    # ---------- tavuk ve yumurtalar
    gizle(tav,n not in('dur','kapi','kapi2'));tav.location=(KX+1.0,-1.25,.02*abs(math.sin(t*6.28)) if not fl else -.03);tav.scale=(.9,)*3;tav.rotation_euler=(0,.04*math.sin(t*6.28),.1);kanat.rotation_euler=(0,0,0);ne=0 if not fl else int(max(0,min(4,bt/2)))
    for j,o in enumerate(yum): gizle(o,j>=ne);o.location=(KX+.62+.13*j,-1.55-.05*(j%2),.02)
    for o in(ter,tab,gbk,zot,cay_,orgu,kasik,zks_): gizle(o,True)
    # gizlilik: kapalı kök altındaki parçalar
    for kok,v in((nk_,n!='yat'),(dk_,dv),(kk_,kv),(zk,zv)):
        if not v: gizle(kok,True)
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
os.makedirs(OUT,exist_ok=True)
for i in [i for i in KARE if i<NK]:
    if os.path.exists(f'{OUT}/k{i:04d}.png'): continue
    z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
