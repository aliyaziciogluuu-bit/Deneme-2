"""Zırt bölüm 1. kullanım: film.py ÇIKTI "[kareler]" boy% örnek"""
import sys,os,math,json,time
BU=os.path.dirname(os.path.abspath(__file__));A_=sys.argv[1:];KRK=open(BU+'/../d3-karakterler/ciz.py').read();P_=KRK.split("# ===================================================================")
sys.argv=['x',A_[0],'cay',A_[2],A_[3]];yrd=P_[0].replace("os.path.dirname(os.path.abspath(__file__))","'%s/../d3-karakterler'"%BU);exec(yrd)
exec(P_[2].split("def uzayli():")[0].split("\n",1)[1])          # koygunduz, cicek
BU=os.path.join(BU,"..","d4-zirt-1");OUT=A_[0];KARE=eval(A_[1]);S.render.resolution_percentage=int(A_[2]);S.cycles.samples=int(A_[3])
O=json.load(open(BU+'/olay.json'));SON=O['son'];NK=int(round(SON*FPS));K_=O['carp'];TR=O['terlik'];C10=TR-.45
sm=lambda a,b,t:(lambda x:x*x*(3-2*x))(min(max((t-a)/(b-a),0),1));lerp=lambda a,b,g:a+(b-a)*g
def gizle(o,g): [setattr(x,'hide_render',g) for x in [o,*o.children_recursive]]
def cam_mat(h,al):
    m,n,l=nodes('cam'+h);o=n.new('ShaderNodeOutputMaterial');mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=al;e=n.new('ShaderNodeEmission');e.inputs[0].default_value=lin(h);t=n.new('ShaderNodeBsdfTransparent');l.new(t.outputs[0],mx.inputs[1]);l.new(e.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],o.inputs[0]);return m
def egoz(x,y,z,r,iris,don,par):
    """bakışı oynayan göz: (grup, [(nesne, dx, dz)], r)"""
    b=set(bpy.data.objects);g=goz(x,y,z,r,iris,don=don);I=[o for o in g.children if o.type=='MESH'];I=sorted(I,key=lambda o:-o.location.y);g['n']=I[0].name;I=I[1:];g.parent=par;return g,[(o,o.location.x,o.location.z) for o in I],r
def bak(G,bx,bz,kapali=0.,buyuk=1.):
    for g,I,r in G:
        kl=kapali>.9;g.scale=(buyuk,buyuk,.10 if kl else (1-kapali)*buyuk)
        for j,(o,x,z) in enumerate(I): o.hide_render=kl or g.hide_render;o.location.x=x+(bx*r if j else 0);o.location.z=z+(bz*r if j else 0)
class Kol:
    def __init__(s,r,m,el,re,par,k=.011,parmak=False):
        s.o=boru([(0,0,0),(.1,0,-.1),(.1,0,-.2)],r,m,k);s.o.parent=par
        def f():
            kure(re,(0,0,0),el,k)
            if parmak: [kure(re*.42,(re*.95*math.sin(a),0,re*1.05*math.cos(a)),el,.008,(.8,.8,1.4)) for a in(-.7,0,.7)]
        s.h=grup(f,par=par)
    def poz(s,P):
        for q,p in zip(s.o.data.splines[0].bezier_points,P): q.co=p
        s.h.location=P[-1]
karis=lambda P,Q,g:[lerp(arr(*a),arr(*b),g) for a,b in zip(P,Q)]
# =================== ORTAM ===================
TAR=14.;GOK=40.
koygunduz()
grup(koygunduz,(TAR,0,0))
def ev():
    im=Image.new('RGB',(1800,1500),'#F3E4CB');d=ImageDraw.Draw(im);random.seed(6)
    for y in range(900,1500,100):
        x=-random.randint(0,90)
        while x<1800: w=random.randint(110,210);d.rounded_rectangle([x+5,y+5,x+w-5,y+95],26,fill=random.choice(['#CDB79A','#BFA98C','#D8C4A8','#C6AE90']));x+=w
    d.rectangle([700,210,1100,700],fill='#7A4B2C');d.rectangle([730,240,1070,670],fill='#8FD0EA');d.rectangle([890,240,910,670],fill='#7A4B2C');d.rectangle([730,445,1070,465],fill='#7A4B2C')
    for s in(0,1): d.rectangle([540 if s==0 else 1110,200,690 if s==0 else 1260,710],fill='#3E8E8A',outline='#2B5F5C',width=10)
    d.rectangle([670,690,1130,735],fill='#7A4B2C');duzlem(3.6,3.0,(0,1.0,1.5),resm('tas',im),(math.pi/2,0,0))
    for i in range(9): x=-.44+.11*i;kure(.075,(x,.82,1.60+.02*(i%2)),duz('4C8B4C'),.008);kure(.048,(x+.02,.74,1.66+.03*(i%3)),duz(['E4574F','FF8FB0','FFFFFF'][i%3]),.007)
    kutu((2.9,.62,.09),(0,.18,.46),duz('B87B49'),.02,.013);kutu((2.9,.08,.16),(0,.50,.78),duz('B87B49'),.02,.013)
    for x in(-1.3,1.3): kutu((.11,.5,.42),(x,.2,.21),duz('8E5A35'),.02,.012);kutu((.09,.08,.5),(x,.5,.62),duz('8E5A35'),.02,.012)
    kutu((4.2,.62,.10),(0,.80,2.90),duz('8E5A35'),.02,.013)
    for i in range(19): o=donel([(.115,-.34),(.115,.34)],(-1.9+.21*i,.72,3.04),duz(['D2583F','C24B34'][i%2]),.011,24);o.rotation_euler=(math.radians(62),0,0)
    for x,y,c in((-1.05,-.9,'FF7FA5'),(1.10,-1.15,'FFFFFF'),(-.75,-1.45,'FFFFFF'),(.62,-1.6,'C79BEF'),(-1.35,-.5,'C79BEF')): cicek(x,y,c)
ev()
# saman ve tarla
def saman():
    for x,y,r in((0,.35,.66),(-.55,.55,.48),(.55,.55,.52),(-.10,-.62,.46)): kure(r,(x,y,r*.30),duz('EBC45A'),.014,(1.1,1,.95))
    random.seed(2)
    for i in range(70): a=random.uniform(-3.0,-.1);z=random.uniform(.05,.72);r=.72*math.sqrt(max(.05,1-(z/.85)**2));x,y=r*1.15*math.cos(a),.35+r*.95*math.sin(a);boru([(x,y,z),(x+random.uniform(-.12,.12),y-.05,z+random.uniform(.03,.14))],.010,duz(random.choice(['D9A93E','F6D884'])),0)
    for i in range(34): a=random.uniform(-3.0,-.1);z=random.uniform(.05,.50);q_=.50*math.sqrt(max(.05,1-(z/.58)**2));x,y=-.10+q_*1.1*math.cos(a),-.62+q_*.95*math.sin(a);boru([(x,y,z),(x+random.uniform(-.12,.12),y-.05,z+random.uniform(.03,.12))],.010,duz(random.choice(['D9A93E','F6D884'])),0)
    for x,y,c in((-.95,-.6,'FF7FA5'),(-.6,-1.25,'FFFFFF'),(.55,-1.2,'FFFFFF'),(.95,-.7,'C79BEF')): cicek(x,y,c)
grup(saman,(TAR,0,0))
# gökyüzü
def gok():
    im=Image.new('RGB',(64,1024));d=ImageDraw.Draw(im)
    for y in range(1024): d.line([(0,y),(64,y)],fill=(int(70+110*y/1024),int(160+60*y/1024),int(232+15*y/1024)))
    duzlem(9,12,(0,4,0),resm('gok',im,True),(math.pi/2,0,0))
grup(gok,(GOK,0,0))
random.seed(9);ciz=[(boru([(0,0,0),(0,0,.5),(0,0,1.0)],.012,isik('FFFFFF'),0),random.uniform(-1.9,1.9),random.uniform(1.5,3),random.random()) for _ in range(16)]
def bulut(): [kure(r,(x,0,z),isik('FFFFFF'),0,(1,.3,.8)) for x,z,r in((-.35,0,.26),(0,.10,.36),(.38,0,.28))]
blt=[(grup(bulut),x,f) for x,f in((-1.2,.1),(1.3,.45),(-.9,.8))]
dum=[kure(.16,(0,0,0),isik('F3F0F5'),.012) for _ in range(9)];alv=[kure(.12,(0,0,0),isik(c),0) for c in('FF8A3C','FFD34A','FF8A3C','FFD34A')]
# uçan daire
RNK=('FF6B6B','FFE27A','7BE08A');amp=[]
def ufoc():
    donel([(0,-.14),(.36,-.12),(.70,.0),(.75,.035),(.66,.08),(.46,.13),(0,.14)],(0,0,0),duz('B9C4D6'),.015,64);donel([(.44,.10),(.50,.10),(.50,.16),(.44,.16)],(0,0,0),duz('8E9AB2'),.010,64);kure(.20,(0,0,-.10),duz('8E9AB2'),.012,(1,1,.5))
    for i in range(14): a=2*math.pi*i/14;amp.append(kure(.046,(.66*math.cos(a),.66*math.sin(a),.050),isik('FFE27A'),.008))
ufo=grup(ufoc)
def camk():
    o=kure(.47,(0,0,0),cam_mat('CFF3FF',.13),0,(1,1,1.62));kes(o,(0,0,0),(0,0,-1));boru([(-.30,-.28,.22),(-.31,-.20,.46),(-.20,-.12,.66)],.016,isik('FFFFFF'),0,.5)
cam_=grup(camk,(0,0,.14),par=ufo);kirmizi=duzlem(6,8,(0,0,0),cam_mat('FF2A2A',.30));kirmizi.visible_shadow=False
# =================== ZIRT ===================
T=duz('5FD6C2');T2=duz('8FEADB');zk=bpy.data.objects.new('zirt',None);S.collection.objects.link(zk)
def zg():
    kure(.20,(0,-.02,.46),T,.014,(1.05,.9,1.25))
    o=donel([(.215,.27),(.245,.36),(.235,.52),(.175,.66),(.16,.66),(.22,.52),(.225,.36),(.20,.27)],(0,-.01,0),duz('6B4A33'),.011,48);kes(o,(0,-.155,0),(0,-1,0));donel([(.185,.27),(.222,.27),(.222,.35),(.185,.35)],(0,-.015,0),duz('D6402F'),.009,48)
zgv=grup(zg,par=zk)
def ba(s): return lambda:(boru([(s*.10,0,.30),(s*.12,-.01,.08)],.058,T,.012),kure(.088,(s*.125,-.05,.055),duz('3A3F55'),.011,(1,1.4,.68)))
zbc=[grup(ba(s),par=zk) for s in(-1,1)]
def zh():
    kure(.44,(0,0,0),T,.016,(1.10,.92,.98))
    for s in(-1,1): yanak(s*.315,-.290,-.19,.060,'FF9FB8');kure(.095,(s*.47,0,.01),T,.011,(.9,.6,1.2));kure(.040,(s*.30,-.325,.22),T2,0,(1,.3,.8))
zkf=grup(zh,(0,0,1.02),par=zk);ZG=[egoz(s*.175,-.345,0,.150,'2F3E9E',s*.34,zkf) for s in(-1,1)]
zks=[grup(lambda s=s:kas(0,0,0,.060,-s*.018,'2C7F74',.013,.016),(s*.19,-.385,.215),par=zkf) for s in(-1,1)]
ANT=[];AB=[]
for s in(-1,1):
    def an(): boru([(0,0,0),(s*.06,-.01,.18),(s*.15,-.03,.30)],.020,T,.010,.7);AB.append(kure(.062,(s*.16,-.03,.33),isik('FFE27A'),.010))
    ANT.append(grup(an,(s*.17,0,.38),par=zkf))
zac=grup(lambda:agiz(0,0,.072,'ac'),(0,-.405,-.245),par=zkf);zkp=grup(lambda:agiz(0,0,.06,'gul'),(0,-.405,-.215),par=zkf)
def kask(): o=kure(.33,(0,.02,.365),duz('7A6A58'),.012,(1.15,1.05,.50));kes(o,(0,0,-.02),(0,0,-1));kure(.20,(0,-.27,.365),duz('65574A'),.010,(1.25,.85,.20))
zks_=grup(kask,par=zkf)
def otl():
    random.seed(4)
    for i in range(20): a=random.uniform(0,6.28);r=random.uniform(.03,.30);x,y=r*math.cos(a),r*math.sin(a);z=.43*math.sqrt(max(0,1-(r/.46)**2));boru([(x,y,z),(x+random.uniform(-.13,.13),y-.03,z+random.uniform(.02,.12))],.012,duz(random.choice(['D9A93E','F6D884','EBC45A'])),.005)
zot=grup(otl,par=zkf);zl,zr=[Kol(.046,T,T,.062,zk,parmak=True) for _ in(0,1)]
def cbr():
    donel([(0,0),(.055,0),(.085,.012),(.088,.02),(0,.014)],(0,0,0),duz('FFFFFF'),.006,40);donel([(0,.02),(.040,.02),(.052,.05),(.040,.095),(.050,.13),(0,.13)],(0,0,0),duz('B3261A'),.007,40);donel([(.048,.125),(.058,.165),(.054,.165),(.046,.13)],(0,0,0),duz('E6F4F8'),.005,40)
cay_=grup(cbr,s=1.35,par=zk)
def yildiz():
    bm=bmesh.new();v=[bm.verts.new(((.085 if i%2==0 else .038)*math.sin(i*math.pi/5),0,(.085 if i%2==0 else .038)*math.cos(i*math.pi/5))) for i in range(10)];bm.faces.new(v);me=bpy.data.meshes.new('y');bm.to_mesh(me);o=yeni('y',me,isik('FFD93B'),0,False);return o
yld=[yildiz() for _ in range(5)]
def terl():
    kure(.13,(0,0,0),duz('F0C987'),.011,(.80,1.75,.22));o=kure(.125,(0,-.085,.005),duz('3D7BD9'),.012,(.92,1.02,.85));kes(o,(0,0,0),(0,0,-1));kes(o,(0,.055,0),(0,1,0));kure(.040,(0,-.10,.120),duz('E4574F'),.008)
ter=grup(terl,s=1.55)
# =================== NİNE, DEDE ===================
ten,ten2,kir=duz('F6C9A4'),duz('EDB48C'),duz('EFEDEA')
def bosl(ad): e=bpy.data.objects.new(ad,None);S.collection.objects.link(e);return e
nk_,dk_=bosl('nine'),bosl('dede')
def ng():
    kure(.36,(0,.02,.78),duz('8E5FB5'),.015,(1.02,.90,1.12));kure(.40,(0,-.05,.56),duz('6A4796'),.014,(1.05,1.05,.62));kutu((.36,.03,.30),(0,-.475,.48),duz('FFF3DC'),.03,.010)
    for s in(-1,1): boru([(s*.14,-.38,.45),(s*.14,-.44,.14)],.062,duz('E9DCCB'),.011);kure(.088,(s*.14,-.50,.07),duz('C4302B'),.011,(1,1.45,.72))
grup(ng,par=nk_)
def dg():
    kure(.36,(0,.02,.78),duz('FFFFFF'),.015,(1.02,.90,1.15));o=kure(.375,(0,.03,.78),duz('5C6E86'),.013,(1.04,.92,1.12));kes(o,(0,-.20,0),(0,-1,0));boru([(0,-.345,1.02),(0,-.36,.55)],.004,isik('C9C4BE'),0)
    for i in range(4): kure(.014,(.02,-.335-.008*i,1.0-.10*i),duz('C9C4BE'),.003)
    kure(.37,(0,-.05,.54),duz('4A4038'),.014,(1.02,1.05,.60))
    for s in(-1,1): boru([(s*.15,-.38,.44),(s*.15,-.44,.14)],.085,duz('4A4038'),.012);kure(.096,(s*.15,-.50,.075),duz('2F2622'),.011,(1,1.45,.75))
grup(dg,par=dk_)
def nbas():
    kure(.37,(0,0,0),ten,.015,(1.04,.95,1.0));kure(.072,(0,-.375,-.060),ten2,.011,(1.1,.9,.95))
    for s in(-1,1):
        yanak(s*.245,-.285,-.110,.058);o=donel([(.108,-.006),(.120,-.006),(.120,.006),(.108,.006)],(0,0,0),duz('C8912E'),0,40);o.rotation_euler=(math.pi/2,0,s*.18);o.location=(s*.145,-.415,.025)
        boru([(s*.02,-.335,.262),(s*.10,-.325,.245),(s*.19,-.28,.17)],.030,kir,.007,.6);q=kure(.060,(s*.055,-.27,-.385),duz('FFF6E6'),.009,(1.2,.6,.8));q.rotation_euler=(0,s*.5,0)
    boru([(-.030,-.43,.040),(0,-.445,.052),(.030,-.43,.040)],.007,duz('C8912E'),0);o=kure(.43,(0,.035,.02),duz('FFF6E6'),.013,(1.02,.95,1.04));kes(o,(0,-.13,0),(0,-1,0))
    for i in range(17): a=math.radians(-35+250*i/16);kure(.024,(.415*math.cos(a),-.155,.02+.420*math.sin(a)),duz(['E4574F','3DA5D9','F2B84B'][i%3]),.005)
nb=grup(nbas,par=nk_,s=1.06);NG=[egoz(s*.140,-.325,.030,.082,'5A3A22',s*.32,nb) for s in(-1,1)]
def dbas():
    kure(.37,(0,0,0),ten,.015,(1.04,.95,1.0));kure(.095,(0,-.375,-.045),ten2,.011,(1.15,.9,.95))
    for s in(-1,1): yanak(s*.265,-.270,-.085,.052);kure(.085,(s*.375,.0,-.01),ten,.011,(.55,.7,1.15));boru([(s*.01,-.43,-.125),(s*.11,-.42,-.140),(s*.21,-.36,-.180),(s*.28,-.30,-.140)],.050,kir,.010,.32);kure(.085,(s*.345,.02,.10),kir,.009,(.5,.9,1.1))
    o=kure(.385,(0,.05,.215),duz('6E5C48'),.013,(1.04,1.02,.55));kes(o,(0,0,-.01),(0,0,-1));kure(.22,(0,-.30,.245),duz('5C4C3B'),.010,(1.30,.72,.17));kure(.030,(0,.05,.435),duz('5C4C3B'),.006)
db=grup(dbas,par=dk_,s=1.06);DG=[egoz(s*.135,-.330,.045,.082,'4F7A4A',s*.32,db) for s in(-1,1)]
nks=[grup(lambda s=s:kas(0,0,0,.055,-s*.022,'D8D3CC',.014,.012),(s*.15,-.405,.150),par=nb) for s in(-1,1)]
dks=[grup(lambda s=s:kas(0,0,0,.065,-s*.010,'EFEDEA',.022,.010),(s*.145,-.415,.155),par=db) for s in(-1,1)]
nac=grup(lambda:agiz(0,0,.060,'ac'),(0,-.372,-.200),par=nb);nkp=grup(lambda:agiz(0,0,.055,'gul'),(0,-.378,-.185),par=nb);dac=grup(lambda:agiz(0,0,.060,'ac'),(0,-.365,-.235),par=db);dkp=grup(lambda:agiz(0,0,.045,'gul'),(0,-.372,-.215),par=db)
nl,nr=[Kol(.068,duz('8E5FB5'),ten,.066,nk_,.012) for _ in(0,1)];dl,dr=[Kol(.070,duz('FFFFFF'),ten,.068,dk_,.012) for _ in(0,1)]
def org():
    for s in(-1,1): boru([(s*.16,0,.02),(-s*.10,-.04,.20)],.009,duz('D9B36A'),.004);kure(.017,(-s*.10,-.04,.20),duz('E4574F'),.004)
    kutu((.20,.05,.20),(0,-.03,-.02),duz('E4574F'),.03,.009);kutu((.204,.054,.05),(0,-.03,-.02),duz('FFF3DC'),.01,0)
orgu=grup(org,par=nk_);bst=grup(lambda:boru([(0,0,-.80),(0,0,0),(0,.01,.12),(-.08,0,.17),(-.14,0,.11)],.026,duz('8E5A35'),.009),par=dk_)
# tavuk
def tvk():
    W_=duz('FFFFFF');kure(.17,(0,0,.24),W_,.011,(1.25,.95,1));kure(.105,(-.15,-.02,.43),W_,.010);kure(.09,(.20,.02,.33),W_,.010,(.9,.5,1.3))
    for q in(-.03,.02,.065): kure(.030,(-.15+q,-.01,.535-.2*abs(q)),duz('D6402F'),.006,(.8,.5,1.1))
    o=donel([(0,0),(.030,0),(0,.07)],(-.245,-.03,.42),duz('F2A03A'),.006,16);o.rotation_euler=(0,-math.pi/2,0);goz(-.175,-.115,.455,.036,'3A2A20',bak=(-.1,.2));kure(.024,(-.215,-.06,.365),duz('D6402F'),.005,(.7,.6,1.2))
    for s in(-1,1): boru([(s*.05,-.02,.10),(s*.05,-.03,.0)],.012,duz('F2A03A'),.005)
tav=grup(tvk,s=1.05);kanat=grup(lambda:kure(.10,(.05,-.02,-.03),duz('F3EEFF'),.009,(1.2,.35,.75)),(0,-.16,.28),par=tav)
random.seed(12);cop=[(boru([(-.05,0,0),(0,0,.012),(.05,0,0)],.011,duz(random.choice(['D9A93E','F6D884','EBC45A'])),.004),random.uniform(-1,1),random.uniform(-1,1),random.uniform(.6,1.3),random.random()*6) for _ in range(34)]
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
def agz(ac,kp,a,genis=1.,w=1.):
    gizle(ac,a<.12);gizle(kp,a>=.12);ac.scale=(w*(.75+.35*a),1,max(.25,1.25*a*genis))
CK=[('dus',0,K_),('bahce',K_,O['c3']),('saman',O['c3'],O['c4']),('nine',O['c4'],O['c5']),('dede',O['c5'],O['c6']),('kontrol',O['c6'],O['c7']),('turku',O['c7'],O['s2']-.05),('turku2',O['s2']-.05,O['uzun']-.0),('uzun',O['uzun'],O['c8']),('alarm',O['c8'],O['c9']),('dede2',O['c9'],C10),('terlik',C10,SON+1)]
# kamera: hedef xyz, yükseklik açısı, uzaklık → bitiş
KM=dict(dus=((GOK,0,.16),0,3.9,(GOK,0,.20),0,3.2),bahce=((0,0,1.02),6,7.0,(0,0,1.05),6,6.3),saman=((TAR,0,.95),7,5.4,(TAR,0,1.0),7,4.7),nine=((-.50,0,1.22),4,4.2,(-.50,0,1.30),4,3.4),dede=((.13,0,1.0),6,6.5,(.15,0,1.03),6,6.0),
 kontrol=((0,-1,.62),5,4.0,(0,-1,.68),5,3.5),turku=((-.74,0,1.26),5,3.9,(0,0,1.04),6,7.0),turku2=((.06,-.4,1.02),5,6.4,(.03,-.4,1.02),5,5.4),uzun=((0,-.5,1.02),3,4.9,(0,-.5,1.12),2,2.9),alarm=((TAR,0,.95),7,5.9,(TAR,0,.95),7,5.5),dede2=((.76,0,1.26),4,4.2,(.76,0,1.34),4,3.3),terlik=((0,0,1.06),6,7.4,(0,-.5,1.12),6,5.3))
IDL=[(.19,-.02,.56),(.33,-.05,.44),(.35,-.13,.28)];ayna=lambda P:[(-x,y,z) for x,y,z in P]
def kare(i):
    t=i/FPS;n,a,b=[c for c in CK if c[1]<=t][-1];g=min(1,(t-a)/(b-a));q=t-a;gs=g*g*(3-2*g);az,adz,ad_,an,adn=[ag(k,t) for k in('zirt','dede','nine')]+[0,0] if False else (ag('zirt',t),ag('dede',t),0,ag('nine',t),0)
    hx,el,d0,hy,e2,d1=KM[n];h=lerp(arr(*hx),arr(*hy),gs);d=lerp(d0,d1,gs);el=lerp(el,e2,gs);ev_=n in('bahce','nine','dede','kontrol','turku','turku2','uzun','dede2','terlik');kr=lambda a_,f,f2=0:a_*math.sin(t*f+f2)
    # ------- kamera titremesi
    if n=='dus': h=h+arr(kr(.035,47),0,kr(.035,61,1))
    if n=='bahce': h=h+arr(0,0,.16*math.exp(-q*6)*math.cos(q*38))
    if n=='uzun': h=h+arr(kr(.022*g,70),0,kr(.022*g,83,1))
    if n=='alarm': h=h+arr(kr(.02,40),0,0)
    if t>=TR: h=h+arr(0,0,.06*math.exp(-(t-TR)*9)*math.cos((t-TR)*40))
    e_=math.radians(el);cp=h+d*arr(0,-math.cos(e_),math.sin(e_));co.location=cp;co.rotation_euler=(Vector(h)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
    gk=n=='dus'
    for o,x,hz_,f in ciz: o.hide_render=not gk;o.location=(GOK+x,1.5,((f+t*hz_)%1)*6-3)
    for o,x,f in blt: gizle(o,not gk);o.location=(GOK+x*1.2,3,((f+t*.75)%1)*7-3.5)
    for j,o in enumerate(dum): o.hide_render=not(gk or n in('saman','alarm'))
    for j,o in enumerate(alv): o.hide_render=not gk
    gizle(ufo,ev_)
    al=n=='alarm' or (n in('dede2','terlik') and t<O['alson']);kirmizi.hide_render=not(al and ((t-O['c8'])*2)%1<.5);fw=arr(0,math.cos(e_),-math.sin(e_));kirmizi.location=cp+fw*1.2;kirmizi.rotation_euler=co.rotation_euler
    if gk:
        ufo.location=(GOK+kr(.06,23),0,-.25+kr(.05,31));ufo.rotation_euler=(.10,.20*math.sin(t*9)-.12,0);ufo.scale=(1.35,)*3
        for j,o in enumerate(dum): u=(j/9+t*1.6)%1;o.location=(GOK+.55+.25*math.sin(j*2.3)+.35*u,.6,.1+2.6*u);o.scale=(.6+1.7*u,)*3
        for j,o in enumerate(alv): u=(j/4+t*5)%1;o.location=(GOK+.50+.06*math.sin(j*9),.35,.15+.55*u);o.scale=(1.5*(1-u)+.2,)*3
    else:
        ufo.location=(TAR+.34,1.25,1.02);ufo.rotation_euler=(.34,.44+(.03*math.sin(t*60) if al else 0),0);ufo.scale=(1.05,)*3
        for j,o in enumerate(dum): u=(j/9+t*.45)%1;o.hide_render=o.hide_render or j>5;o.location=(TAR+.75+.12*math.sin(u*9+j),1.3,1.55+1.3*u);o.scale=(.45+.6*u,)*3
    for j,o in enumerate(amp): o.data.materials[0]=isik(('FF3030' if (j+int(t*9))%2 else 'FFD0D0') if al else RNK[(j+int(t*(12 if gk else 2)))%3])
    # ------- Zırt
    zv=n not in('bahce','nine','alarm','dede2');gizle(zk,not zv);bl=(t*.37+.2)%1<.030
    if zv:
        zk.rotation_euler=(0,0,0);zk.scale=(.8,)*3;L_,R_=ayna(IDL),IDL;bx=bz=0.;bu=1.;kp=1. if bl else 0.;kh=0.;rz=rx=ry=0.;hop=0.
        gizle(zks_,n not in('turku','turku2','uzun','terlik'));gizle(zot,n not in('saman','dede','kontrol'));gizle(cay_,n not in('turku','turku2','uzun'))
        for o in zbc: gizle(o,gk or n=='saman');o.location=(0,0,0)
        if gk:
            zk.parent=ufo;zk.location=(0,0,-.17);zk.scale=(.56,)*3;R_=[(.19,-.02,.56),(.44,-.14,.72+kr(.04,40)),(.52,-.24,1.02+kr(.05,40))];L_=[(-.19,-.02,.56),(-.44,-.14,.72+kr(.04,40,2)),(-.52,-.24,1.02+kr(.05,40,2))];bz=-.24;bu=1.10;ry=kr(.07,25)
        else: zk.parent=None
        if n=='saman':
            z=lerp(-1.0,.02,min(1,1.0-math.exp(-max(0,q-.04)*11)*math.cos(max(0,q-.04)*13)));zk.location=(TAR-.10,-.20,z*.9);zk.scale=(.86,)*3;w=sm(.25,.45,q);L_=karis(ayna(IDL),[(-.19,-.02,.56),(-.42,-.08,.66),(-.54+.10*math.sin(t*14),-.16,.94)],w);ry=.05*math.sin(t*5)
        if n=='dede': zk.location=(-.27,-.72,0);bx,bz=.30,.28;rz=.20;rx=-.10
        if n=='kontrol':
            zk.location=(0,-1.,0);T1=[(.19,-.02,.56),(.40,-.20,.50),(.36,-.42,.74)];s0,s1,s2,s3=[sm(x-.10,x+.06,q) for x in(.15,.50,.85,1.12)]
            R_=karis(IDL,T1,s0*(1-s3*.9));L_=karis(ayna(IDL),ayna(T1),s1*(1-s3*.9));bx=.42*s0*(1-s1)-.42*s1*(1-s2);bz=-.10*s0*(1-s3)-.34*s2*(1-s3);rz=.20*s0*(1-s1)-.20*s1*(1-s2);rx=.16*s2*(1-s3)
            zbc[0].location=(0,-.05*s2*(1-s3),.07*s2*(1-s3)*abs(math.sin(q*16)));e2_=O['soz'][6][1]-a
            if q>e2_: R_=karis(IDL,[(.19,-.02,.56),(.40,-.14,.56),(.42,-.34,.86)],sm(e2_,e2_+.2,q));ry=.07;bu=1.04
        if n in('turku','turku2','uzun','terlik'):
            bt=(t-O['c7'])/O['B'];zk.location=(0,-.50,.0);zk.scale=(.86,)*3;hop=.028*abs(math.sin(bt*math.pi)) if n!='terlik' else 0
            R_=[(.19,-.02,.56),(.36,-.10,.48),(.40,-.26,.60)];cay_.location=(.40,-.33,.63);ry=.07*math.sin(bt*math.pi)
            if n=='turku': bx=-.34;bz=.22;rz=-.12
            if n in('turku2','uzun'): L_=[(-.19,-.02,.56),(-.42,-.08,.60),(-.56,-.18,.80+.05*math.sin(bt*math.pi))]
            if n=='turku2' and q<.6: kp=0;bx=.3;bz=-.25
            if n=='uzun': ry=kr(.03*g,75);rx=-.12*gs;kp=.93 if g>.12 else 0;hop=0;L_=[(-.19,-.02,.56),(-.44,-.08,.66),(-.60,-.16,.94+kr(.03*g,70))]
            if n=='terlik':
                td=t-TR;R_=IDL;ry=0
                if td<0: bx=.30;bz=.10
                else: sq=math.exp(-td*7)*math.cos(td*26);rx=.16*math.exp(-td*5);bu=1.0;bx=0;bz=-.05;ry=.10*math.sin(td*7)*math.exp(-td*1.6);zk.scale=(.86*(1+.10*sq),.86,.86*(1-.14*sq))
                if td>=0 and td<.35: kp=.93
        zk.location.z+=hop;zl.poz(L_);zr.poz(R_);zkf.rotation_euler=(rx,ry,rz);bak(ZG,bx,bz,kp,bu)
        if n=='terlik' and .35<=t-TR<O['c11']-TR+.05:
            for s,(g_,I,r) in zip((1,-1),ZG):
                for o,x,z in I[1:]: o.location.x=x+s*.34*r;o.location.z=z
        agz(zac,zkp,max(az,.9 if gk else 0,.35 if n=='terlik' and -.1<t-TR<.3 else 0),1.55 if n=='dus' else 1.45 if n=='uzun' else 1.1,1.75 if n=='dus' else 1.5 if n=='uzun' else 1.1)
        ky=.03 if gk else .035*az
        for o in zks: o.location.z=.215+ky
        for s,o in zip((-1,1),ANT): o.rotation_euler=(0,(kr(.35*max(.2,g),90,s) if n=='uzun' else kr(.28,30,s) if gk else .10*math.sin(t*5+s)+(.5*math.exp(-(t-TR)*4)*math.sin((t-TR)*25) if t>TR else 0)),0)
        for j,o in enumerate(AB): o.data.materials[0]=isik(('FF4040' if (int(t*14)+j)%2 else 'FFF6B0') if n in('uzun','dus') else 'FFE27A')
    for j,o in enumerate(yld): w=t*5+j*2*math.pi/5;o.hide_render=not(n=='terlik' and t>TR+.15);o.location=(.33*math.cos(w),-.55+.33*math.sin(w),1.70+.04*math.sin(w*2))
    # terlik
    gizle(ter,n!='terlik')
    if n=='terlik':
        u=min(1,(t-C10-.10)/(.35));hd=arr(.02,-.80,1.33)
        if u<1: u=max(0,u);ter.location=lerp(arr(1.9,-.9,2.0),hd,u)+arr(0,0,.45*math.sin(u*math.pi));ter.rotation_euler=(u*6,u*14,.5)
        else: td=t-TR;ter.location=hd+arr(0,0,max(0,.28*math.sin(min(td/.35,1)*math.pi)) -.02);ter.rotation_euler=(.85,.22*math.exp(-td*3)*math.sin(td*20)+.16,.12)
    # ------- nine, dede
    ayr=.76 if n in('turku','turku2','uzun','dede2','terlik') else .53
    for o,x,s in((nk_,-ayr,-1),(dk_,ayr,1)): gizle(o,not ev_ or (n=='kontrol'));o.location=(x,0,0);o.rotation_euler=(0,0,s*.20 if n!='kontrol' else 0)
    if ev_ and n!='kontrol':
        bt=(t-O['c7'])/O['B'];tu=n in('turku','turku2');zp=(.18*math.exp(-q*5)*abs(math.sin(q*11)) if n=='bahce' else 0);tit=kr(.02*g,80) if n=='uzun' else 0;nk_.location.z=zp*.8;dk_.location.z=zp;nk_.location.x+=tit;dk_.location.x-=tit
        # nine
        kn=math.sin(t*9)*.02 if n!='turku' else .03*math.sin(bt*2*math.pi);nl.poz([(-.30,-.06,.98),(-.42,-.24,.80),(-.20,-.46,.78+kn)]);nr.poz([(.30,-.06,.98),(.42,-.24,.80),(.18,-.47,.76-kn)]);orgu.location=(0,-.52,.77);orgu.rotation_euler=(0,kn*3,0)
        rn=dict(bahce=(0,0,.10),nine=(.03,.06*math.sin(q*3.2),.12),dede=(0,0,.35),turku=(-.10,.09*math.sin(bt*math.pi),.15),turku2=(0,.06*math.sin(bt*math.pi),.45),uzun=(-.05,0,.55),dede2=(0,0,.5),terlik=(0,0,.45))[n]
        nb.location=(0,-.06,1.43+.015*an);nb.rotation_euler=(rn[0],rn[1],rn[2]);nkb=1. if (t*.31+.55)%1<.03 or (n=='turku' and 1.6<t-O['s1']<2.9) else (.93 if n=='uzun' and g>.3 else 0.)
        bn=dict(bahce=(.10,-.20) if q<1.3 else (.40,.0),nine=(.18,0),dede=(.35,-.1),turku=(.10,.10),turku2=(.38,-.10),uzun=(.4,-.1),dede2=(.4,0),terlik=(.38,-.10))[n];bak(NG,*bn,nkb);agz(nac,nkp,an)
        for o in nks: o.location.z=.150+.035*an+(.03 if n in('nine','terlik') else 0)
        # dede
        DL=[(-.30,-.06,.98),(-.40,-.30,.84),(-.12,-.46,.78)];DR=[(.30,-.06,.98),(.46,-.20,.82),(.38,-.46,.80)];rd=dict(bahce=(0,0,0),nine=(0,0,-.3),dede=(.06,.05*math.sin(t*6)*adz,-.38),turku=(0,.05*math.sin(bt*math.pi),-.35),turku2=(0,.05*math.sin(bt*math.pi),-.45),uzun=(-.05,0,-.5),dede2=(.05,.07*math.sin(t*9)*adz,-.20),terlik=(0,0,-.45))[n];bd=dict(bahce=(0,0),nine=(-.4,0),dede=(-.36,-.18),turku=(-.38,-.05),turku2=(-.38,-.12),uzun=(-.38,-.1),dede2=(-.20,.0),terlik=(-.38,-.10))[n];db_=1.
        if n=='bahce':
            w=sm(.30,.50,q);DR=karis(DR,[(.30,-.06,.98),(.50,-.24,1.02),(.56,-.44,1.28+.03*math.sin(t*16))],w);r_=sm(1.0,1.15,q);rd=(-.05,.05*math.sin(t*9)*adz,lerp(-.55,.10,r_));bd=(lerp(-.38,.30,r_),.05);db_=1.10
        if n=='dede': DL=[(-.30,-.06,.98),(-.46,-.34,.92),(-.52,-.56,1.02+.04*math.sin(t*8))]
        if n=='dede2': DR=[(.30,-.06,.98),(.48,-.24,1.0),(.46,-.46,1.16+.07*math.sin(t*17))]
        if n=='uzun' : DL=[(-.30,-.06,.98),(-.52,-.22,1.14),(-.40,-.14,1.40)];DR=ayna(DL)
        dl.poz(DL);dr.poz(DR);bst.location=DR[-1];bst.rotation_euler=(0,(.5 if n in('dede2',) else .0),0);gizle(bst,n in('uzun','bahce'));db.location=(0,-.06,1.43+.015*adz);db.rotation_euler=rd;bak(DG,*bd,1. if (t*.33+.1)%1<.03 else (.93 if n=='uzun' and g>.3 else 0.),db_);agz(dac,dkp,adz,1.35 if n in('dede2','bahce') else 1,1.2 if n in('dede2','bahce') else 1)
        for s,o in zip((-1,1),dks): o.location.z=.155+.04*adz+(.02 if n=='bahce' else 0);o.rotation_euler=(0,s*(-.55 if n=='dede2' else .0),0)
    # ------- tavuk ve saman çöpleri
    gizle(tav,n in('dus','nine','dede','uzun','kontrol','dede2'));kanat.rotation_euler=(0,0,0)
    if n=='alarm': tav.location=(TAR+1.5-3.3*g,-1.30,.10*abs(math.sin(q*22)));tav.rotation_euler=(0,.12*math.sin(q*22),0);kanat.rotation_euler=(.9*abs(math.sin(q*30)),0,0);tav.scale=(1.25,)*3
    elif n=='saman': tav.location=(TAR+.72,-.55,.20*math.exp(-q*3)*abs(math.sin(q*10)));tav.rotation_euler=(0,0,.25);tav.scale=(1.0,)*3
    else: tav.location=(.55 if n=='bahce' else .62,-1.15,(.35*math.exp(-q*3.4)*abs(math.sin(q*8)) if n=='bahce' else .02*abs(math.sin(t*6.28))));tav.rotation_euler=(0,.05*math.sin(t*6.28),.1);tav.scale=(.95,)*3;kanat.rotation_euler=(.8*abs(math.sin(q*28))*(n=='bahce' and q<1),0,0)
    for o,x,y,v,f in cop:
        o.hide_render=n not in('bahce','saman')
        if n=='bahce': z=2.9-max(0,q-.10)*v*1.9;o.location=(x*1.15+.08*math.sin(t*4+f),y*.5-.75,max(.02,z))
        elif n=='saman': o.location=(TAR-.1+x*1.1*min(1,q*2.2),-.35+y*.5,max(.02,.55+v*3.2*q-4.2*q*q))
        o.rotation_euler=(t*3*v+f if o.location.z>.05 else f,f+(t*4 if o.location.z>.05 else 0),f*2)
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
os.makedirs(OUT,exist_ok=True)
for i in [i for i in KARE if i<NK]:
    if os.path.exists(f'{OUT}/k{i:04d}.png'): continue
    z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
