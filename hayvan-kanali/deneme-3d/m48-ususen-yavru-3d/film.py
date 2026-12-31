"""Üşüyen yavru kedi — bütün film. kullanım: film.py ÇIKTI "[kareler]" boy% örnek
Zamanlar zaman.json'dan (cümle başlangıçları, sn). Oda x=+50'de, vücut içi y=+60'ta kurulur."""
import sys,os,math,json
BU=os.path.dirname(os.path.abspath(__file__));D=os.path.join(BU,'..','cizgi3d-deneme');sys.path.insert(0,D)
src=open(D+'/sahne.py').read().replace("os.path.dirname(os.path.abspath(__file__))","'%s'"%D)
exec(src.split("# --- oda ---")[0])
SP='/tmp/claude-0/s/300773791732/scratchpad/'
FONT='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
from PIL import ImageFont
def topla(once): return [o for o in bpy.data.objects if o not in once]
def bos(ad,ch=(),p=(0,0,0)):
    e=bpy.data.objects.new(ad,None);S.collection.objects.link(e);
    for o in ch:
        if o.parent is None: o.parent=e
    e.location=p;return e
OD=Vector((50,0,0));IC=Vector((0,60,0))
# ---------- ODA (mevcut takım) ----------
b=set(bpy.data.objects)
exec("# --- oda ---"+src.split("# --- oda ---")[1].split("# yatak (puf diye gelir)")[0].replace("kure(.15,(1.05,.62,.15),duz('8C5A8A'),.009)","pass").replace("for i in range(3): o=donel([(.150,-.008)","for i in range(0): o=donel([(.150,-.008)").replace("donel([(0,0),(.27,0),(.23,.13)","donel([(0,0),(.001,0),(.001,.001)").replace("donel([(0,.10),(.195,.10)]","donel([(0,.10),(.001,.10)]"))
bos('oda',topla(b),OD)
# ---------- DIŞARISI ----------
b=set(bpy.data.objects);random.seed(7);ek=open(BU+'/ilk_kare.py').read()
exec("# kar zemin"+ek.split("# kar zemin")[1].split("# kedi: büzülmüş")[0])
for y_,x_,r_ in((.0,.33,.15),(.17,.27,.13),(-.17,.27,.13)):   # patileri örten kar tümseği
    v_=K.rot(math.radians(-58))@np.array([x_,y_,0]);kure(r_,(v_[0],v_[1],.035),duz('F8FCFF') if 'F8FCFF' in M else duz('F8FCFF'),0,(1.1,1.3,.42))
# ---------- VÜCUT İÇİ ----------
duzlem(14,14,tuple(IC+Vector((0,2.5,0))),isik('16243F'),(math.pi/2,0,0))
exec("# --- kedi ---"+src.split("# --- kedi ---")[1].split("# --- hareket ---")[0].replace("toon(n,l,pr);return m","sg=n.new('ShaderNodeValue');sg.name='SOG';x=n.new('ShaderNodeMix');x.data_type='RGBA';l.new(sg.outputs[0],x.inputs[0]);l.new(pr,x.inputs[6]);x.inputs[7].default_value=lin('6E93D6');toon(n,l,x.outputs[2]);return m"))
agizlar=[o for o in kf.children if o.type=='CURVE'][:0]
SOG=KM.node_tree.nodes['SOG'].outputs[0]
sm=lambda a,b,t:(lambda x:x*x*(3-2*x))(min(max((t-a)/(b-a),0),1)) if b>a else float(t>=a)
yp=lambda y,z,k=.004:(K.yuzey(y,z)+k,y,z)
kaslar=[tel([yp(s*(.075+.10*q),.150-.045*q-.01*math.sin(q*3)) for q in np.linspace(0,1,8)],.0085,isik('8A3F18'),kf) for s in(-1,1)]
yas=[]
for s in(-1,1): o=kure(.024,yp(s*.165,-.095,.010),isik('BFE9FF'),.004,(.4,.8,1.3));o.parent=kf;yas.append(o)
kapali=[]   # uyuyan göz
for s in(-1,1): kapali.append(tel([yp(s*.128+.055*q,-.005-.022*(1-q*q),.006) for q in np.linspace(-1,1,10)],.0075,isik('2B1D1A'),kf))
ag=bos('agiz');ag.parent=kf;ag.location=(K.yuzey(0,-.125)-.012,0,-.130)
for r_,sc,p,m in[(.050,(.45,1,1.05),(0,0,0),isik('5A1C22')),(.032,(.45,1,.7),(.010,0,-.022),isik('F08A92'))]: o=kure(r_,p,m,.005 if r_>.04 else 0,sc);o.parent=ag
def karp(r): return kure(r,(0,0,0),duz('F8FCFF'),.008,(1.2,1.2,.55))
kbas=[];
for y,x,z,r in[(-.02,-.02,.245,.085),(.06,.05,.235,.06),(-.09,-.06,.235,.05)]: o=karp(r);o.location=(x,y,z);o.parent=kf;kbas.append(o)
gv=bos('govde');ksirt=[]
for x,y,r in[(-.15,.03,.12),(-.30,-.03,.10),(-.05,-.06,.07)]: o=karp(r);o.parent=gv;o.location=(x,y,.205);ksirt.append(o)
# anne kedi (aynı beden, gri)
exec(src.split("def kedi_mat():")[1].join(["def anne_mat():",""]).split("KM=kedi_mat()")[0].replace("'kedi'","'anne'").replace("F29A45","8E93A6").replace("C9652A","6B7084").replace("F2A09A","E8A6A6"))
AM=anne_mat();ame=bpy.data.meshes.new('anne');ao=yeni('anne',ame,AM,.013);af=bos('akafa')
for s in(-1,1):
    gx=K.yuzey(s*.128,.012);e=bos('ag');e.parent=af;e.location=(gx-.012,s*.128,.012);e.rotation_euler=(0,0,s*.42)
    for r,sc,p,m in[(.074,(.42,.90,1.0),(0,0,0),isik('2B1D1A')),(.066,(.42,.90,1.0),(.009,0,0),isik('F2C14B')),(.044,(.34,.70,1.2),(.022,0,.002),isik('1B1212')),(.017,(.3,1,1),(.037,-.016,.028),isik('FFFFFF'))]: o=kure(r,p,m,0,sc);o.parent=e
o=kure(.026,(K.yuzey(0,-.055)+.006,0,-.055),isik('D9808A'),.005,(.6,1.25,.8));o.parent=af
for s in(-1,1): tel([yp(s*.062*q,-.085-.028*math.sin(q*math.pi*.80),.003) for q in np.linspace(0,1,14)],.0055,KH,af)
dil=kure(.040,(K.yuzey(0,-.13)+.02,0,-.135),isik('F08A92'),.005,(1.1,.8,.45));dil.parent=af
# ---------- EŞYALAR (hepsi odanın içinde, 'puf' ile gelir) ----------
def yazi(t,bg,fg,w,h,boy):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,boy);d.multiline_text((w/2,h/2),t,font=f,fill=fg,anchor='mm',align='center',spacing=6);ad='yz'+str(abs(hash(t))%99999)+str(os.getpid())
    im.save(SP+ad+'.png');m,n,l=nodes(ad);x=n.new('ShaderNodeTexImage');x.image=bpy.data.images.load(SP+ad+'.png');toon(n,l,x.outputs[0]);return m
KOY=math.radians(-58)+math.pi/2   # kameraya bakan yön (rz)
ES={}
def esya(ad,f,p,rz=0,rot=None):
    b=set(bpy.data.objects);f();e=bos(ad,topla(b));e.location=OD+Vector(p);e.rotation_euler=rot or (0,0,rz);ES[ad]=e;return e
def biberon():
    donel([(0,0),(.105,0),(.115,.03),(.115,.34),(.09,.40),(0,.40)],(0,0,0),duz('FFFDF6'),.011);donel([(.122,.395),(.122,.47),(.07,.48),(.0,.48)],(0,0,0),duz('4FB3A5'),.011);donel([(.055,.475),(.05,.53),(.028,.555),(.026,.60),(0,.615)],(0,0,0),duz('F0B98A'),.009)
    for z in(.10,.17,.24): kutu((.06,.02,.012),(0,-.115,z),duz('4FB3A5'),0,0)
def soba():
    kutu((.72,.60,.80),(0,0,.52),duz('4A4650'),.06);kutu((.80,.68,.08),(0,0,.96),duz('5C5866'),.03);kutu((.42,.05,.34),(0,-.30,.52),isik('FF9A3C'),.04);kutu((.26,.05,.20),(0,-.315,.47),isik('FFE27A'),.05,0);donel([(0,1.0),(.10,1.0),(.10,2.6),(0,2.6)],(0,.1,0),duz('4A4650'))
    for x in(-.28,.28): kutu((.08,.4,.14),(x,0,.06),duz('3A3640'),.02)
def ilik():
    donel([(0,0),(.17,0),(.185,.04),(.185,.50),(.10,.62),(.10,.68),(0,.68)],(0,0,0),duz('8CCBEA'),.012);donel([(.115,.66),(.115,.76),(0,.76)],(0,0,0),duz('E4574F'),.010)
    for x in(-.11,.0,.11): tel([(x*math.cos(KOY)+.035*math.sin(q*7)*math.cos(KOY),x*math.sin(KOY)+.035*math.sin(q*7)*math.sin(KOY),.84+.26*q) for q in np.linspace(0,1,14)],.017,isik('FF7A2F'),None)
    donel([(.19,.02),(.245,.03),(.255,.10),(.248,.40),(.262,.43),(.262,.50),(.235,.52),(.19,.50)],(0,0,0),duz('FFF6E4'),.012);kutu((.86,.66,.035),(0,0,.018),duz('FFF6E4'),.015)
    for x in(-.30,.30): kutu((.07,.665,.037),(x,0,.019),duz('5B9BD5'),0,0)
    for x in(-.44,.44):
        for y in np.linspace(-.30,.30,9): kutu((.05,.022,.02),(x,y,.014),duz('FFF6E4'),0,.006)
    for z in(.12,.33): donel([(.250,z),(.259,z),(.259,z+.055),(.250,z+.055)],(0,0,0),duz('5B9BD5'),0)
def saatk():
    o=donel([(0,-.05),(.40,-.05),(.42,0),(.40,.05),(0,.05)],(0,0,0),duz('E9735A'),.012,64);o.rotation_euler=(math.pi/2,0,0);o=donel([(0,.055),(.34,.055)],(0,0,0),isik('FFFDF6'),0,64);o.rotation_euler=(math.pi/2,0,0)
    for i in range(12): a=i*math.pi/6;kutu((.02,.01,.05),(.29*math.sin(a),-.062,.29*math.cos(a)),isik('2B1D1A'),0,0).rotation_euler=(0,a,0)
def sut(): kutu((.34,.34,.52),(0,0,.27),duz('FFFFFF'),.02);kutu((.36,.36,.10),(0,0,.56),duz('4E8FD6'),.03);kutu((.36,.06,.14),(0,0,.67),duz('4E8FD6'),.02);duzlem(.30,.30,(0,-.176,.28),yazi('İNEK\nSÜTÜ','#FFFFFF','#2F6FB8',400,400,118),(math.pi/2,0,0))
def mamak(): donel([(0,0),(.22,0),(.22,.46),(0,.46)],(0,0,0),duz('F2B84B'),.012);donel([(.225,.43),(.235,.45),(.235,.52),(0,.52)],(0,0,0),duz('FBF6EC'),.012);duzlem(.30,.26,(0,-.226,.23),yazi('YAVRU\nKEDİ\nSÜT TOZU','#FFF7E2','#B5521E',420,364,84),(math.pi/2,0,0))
def carpi():
    for r in(.785,-.785): kutu((.62,.10,.15),(0,0,0),isik('E53935'),.03,.016).rotation_euler=(0,r,0)
def tik(): o=kutu((.26,.10,.14),(-.17,0,-.06),isik('43B552'),.03,.016);o.rotation_euler=(0,.785,0);o=kutu((.52,.10,.14),(.09,-.005,.05),isik('43B552'),.03,.016);o.rotation_euler=(0,-.9,0)
def unlem(): donel([(0,.17),(.055,.17),(.10,.60),(.06,.66),(0,.67)],(0,0,0),isik('E53935'),.018,32);kure(.075,(0,0,.05),isik('E53935'),.018)
def yatakk(): donel([(.67+.135*math.cos(q),.135+.135*math.sin(q)) for q in np.linspace(-math.pi/2,math.pi*1.5,25)],(0,0,0),duz('5B7FB5'),.012,64);donel([(0,.13),(.40,.125),(.60,.09),(.60,.02),(0,.02)],(0,0,0),duz('FBE9C9'),0,64)
def kalp():
    P=[(.16*math.sin(q)**3,-.01*(-13*math.cos(q)+5*math.cos(2*q)+2*math.cos(3*q)+math.cos(4*q))) for q in np.linspace(0,2*math.pi,48,endpoint=False)]
    cu=bpy.data.curves.new('kl','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.03;sp=cu.splines.new('POLY');sp.points.add(len(P)-1);sp.use_cyclic_u=True
    for i,(x,z) in enumerate(P): sp.points[i].co=(x,z,0,1)
    o=bpy.data.objects.new('kl',cu);S.collection.objects.link(o);me=bpy.data.meshes.new_from_object(o);bpy.data.objects.remove(o);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);me.materials.clear();yeni('kl',me,isik('F0607A'),.010,False).rotation_euler=(math.pi/2,0,0)
def telefon():
    kutu((.34,.05,.60),(0,0,.30),duz('2F3446'),.05);kutu((.29,.02,.50),(0,-.026,.30),isik('BFE6F5'),.02,0);donel([(0,0),(.10,0)],(0,0,0),isik('43B552'),0).rotation_euler=(math.pi/2,0,0);bpy.data.objects[-1]
    duzlem(.24,.14,(0,-.040,.43),yazi('VETERİNER','#BFE6F5','#1F4E79',480,280,74),(math.pi/2,0,0))
    o=[x for x in bpy.data.objects if x.name.startswith('d') and x.parent is None and x.type=='MESH' and len(x.data.vertices)<=60][-1:]
    for x in o: x.location=(0,-.040,.24)
def pamuk():
    for x,z,r in[(0,.10,.13),(.12,.10,.10),(-.12,.09,.10),(.05,.19,.10),(-.06,.18,.09)]: kure(r,(x,0,z),duz('FFFFFF'),.010)
    t_=duz('F2BE96')
    for z,x in[(.21,-.10),(.13,-.08),(.05,-.09)]: tel([(-.36,-.02,z),(-.24,-.08,z+.01),(x,-.13,z)],.042,t_,None)
    kure(.15,(-.40,0,.13),t_,.011,(1.1,.75,.95));tel([(-.28,-.06,.24),(-.17,-.05,.30),(-.05,-.05,.28)],.042,t_,None)
    o=donel([(0,0),(.105,0),(.115,.9),(0,.9)],(-.48,0,.13),duz('5B7FB5'),.012);o.rotation_euler=(0,-math.pi/2-.12,0);o=donel([(0,-.02),(.13,-.02),(.13,.07),(0,.07)],(-.48,0,.13),duz('FFFDF6'),.011);o.rotation_euler=(0,-math.pi/2-.12,0)
def tasima():
    kutu((1.0,.70,.66),(0,0,.36),duz('F2B84B'),.10);kutu((1.02,.72,.05),(0,0,.36),duz('D9933A'),.02);kutu((.56,.05,.46),(-.12,-.345,.34),duz('4A4650'),.04)
    for x in np.linspace(-.34,.10,6): kutu((.022,.03,.44),(x,-.38,.34),duz('E8EDF2'),0,.005)
    kutu((.34,.08,.07),(0,0,.80),duz('4A4650'),.03);kutu((.24,.03,.08),(.33,-.36,.36),isik('E53935'),0,0);kutu((.08,.032,.24),(.33,-.361,.36),isik('E53935'),0,0)
def tabela():
    kutu((.07,.07,1.5),(0,.03,.75),duz('8A5A35'),.01);kutu((.86,.06,.46),(0,0,1.52),duz('FFFFFF'),.05);duzlem(.76,.20,(0,-.036,1.42),yazi('VETERİNER','#FFFFFF','#C62828',760,200,122),(math.pi/2,0,0))
    kutu((.20,.02,.065),(0,-.035,1.63),isik('E53935'),0,0);kutu((.065,.022,.20),(0,-.036,1.63),isik('E53935'),0,0)
def damla(): donel([(.095*math.sin(q)*(1 if q<1.9 else max(0,(math.pi-q)/(math.pi-1.9))**.6),(-.10*math.cos(q) if q<1.9 else .032+.19*(q-1.9)/(math.pi-1.9))) for q in np.linspace(0,math.pi,24)],(0,0,0),isik('F7D84A'),.010)
SAG=(.52,.42);yn=lambda a,b_,z=0:(math.cos(math.radians(-58))*a-math.sin(math.radians(-58))*b_,-.6+math.sin(math.radians(-58))*a+math.cos(math.radians(-58))*b_,z)   # kediye göre (ileri, sol)
esya('biberon',biberon,yn(1.02,-.05,.30));esya('soba',soba,yn(.10,.98),KOY-.35);esya('ilik',ilik,yn(.02,.47));esya('saat',saatk,yn(-.30,-.46,1.32),KOY)
esya('sut',sut,yn(.62,-.52),KOY);esya('mamak',mamak,yn(.62,-.52),KOY);esya('carpi',carpi,yn(.85,-.52,.62),KOY);esya('tik',tik,yn(.85,-.52,.72),KOY);esya('unlem',unlem,yn(.0,-.02,1.02),KOY);esya('tel',telefon,yn(.28,-.52,.02),KOY)
esya('yatak',yatakk,yn(-.03,0));esya('kalp1',kalp,yn(.3,.42,1.25),KOY);esya('kalp2',kalp,yn(.3,-.45,1.40),KOY);esya('pamuk',pamuk,yn(.18,-.50,.12),KOY);esya('tasima',tasima,yn(-.05,-.85),KOY+.15);esya('tabela',tabela,yn(-.50,-.12),KOY-.12);esya('damla',damla,yn(.35,-.42,1.12),KOY)
# vücut içi organlar (kameraya bakan yüzde, kesit gibi)
b=set(bpy.data.objects)
def boru(pts,r,m,k=.012):
    cu=bpy.data.curves.new('b','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=6;s=cu.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for i,p in enumerate(pts): q=s.bezier_points[i];q.co=p;q.handle_left_type=q.handle_right_type='AUTO'
    o=bpy.data.objects.new('b',cu);S.collection.objects.link(o);cu.materials.append(m);return o
Y0=-.62
yemek=[(.70,Y0,.655),(.56,Y0,.665),(.40,Y0,.64),(.22,Y0,.60),(.02,Y0,.52),(-.12,Y0,.47)]
boru(yemek,.030,duz('2B1D1A'));boru([(x,y-.025,z) for x,y,z in yemek],.021,duz('E58A8A'))
mide=kure(.155,(-.16,Y0,.43),duz('E58A8A'),.014,(1.15,.55,.85));sutm=kure(.115,(-.165,Y0-.055,.405),duz('FFFDF6'),.006,(1.15,.5,.62))
nefes=[(.52,Y0-.03,.63),(.36,Y0-.03,.57),(.24,Y0-.03,.50),(.17,Y0-.03,.44)]
boru(nefes,.026,duz('2B1D1A'));boru([(x,y-.025,z) for x,y,z in nefes],.018,duz('BFD9F2'))
akc=[kure(.115,(.16,Y0-.03,.40),duz('F2B2B8'),.013,(.85,.5,1.05)),kure(.115,(.16,Y0-.03,.40),isik('FF4A4A'),.013,(.86,.52,1.06))]
dmA=[kure(.026,(0,0,0),isik('FFFFFF'),.006) for _ in range(4)];dmB=[kure(.026,(0,0,0),isik('FFFFFF'),.006) for _ in range(3)]
buz=[]
for i in range(5):
    e0=set(bpy.data.objects)
    for r in(0,math.pi/3,-math.pi/3): kutu((.13,.012,.018),(0,0,0),isik('BFE9FF'),0,.005).rotation_euler=(0,r,0)
    e=bos('bz',topla(e0));e.location=(-.16+.24*math.cos(i*1.257+.3),Y0-.12,.43+.21*math.sin(i*1.257+.3));buz.append(e)
organ=bos('organ',topla(b),IC)
# puf havuzu
puf=[(kure(1,(0,0,0),duz('FFFFFF'),.035),2*math.pi*i/14+random.uniform(-.15,.15),random.uniform(.10,.19),random.uniform(0,.45)) for i in range(14)]
# açılış olayı: saçaktan kafaya düşen kar topağı
topak=bos('topak',[]);b=set(bpy.data.objects)
for x,z,q in[(0,0,.15),(.11,.03,.10),(-.12,.02,.11),(.03,.10,.10)]: kure(q,(0,x,z),duz('F8FCFF'),.011)
for o in topla(b): o.parent=topak
# yağan kar (dışarıda) — düşer ve 3 sn'de döner: son kare = ilk kare
cd0=np.array([.42,-.86,.30]);cd0/=np.linalg.norm(cd0);kc0=np.array([0,0,.05]);YRd=K.rot(math.radians(-58));hed0=kc0+YRd@np.array([.22,0,.40]);cp0=hed0+3.55*cd0
rt=np.cross(cd0,[0,0,1]);rt/=np.linalg.norm(rt);up=np.cross(rt,cd0);kar=[]
for i in range(200):
    q=random.uniform(2.2,5.4);u=random.uniform(-.62,.62)
    if q<4.15 and abs(u*q*.36)<.45: q=random.uniform(4.2,5.4)
    kar.append((kure(random.uniform(.010,.024),(0,0,0),isik('FFFFFF'),0),q,u,random.random(),random.choice([1,1,2])))
    kar[-1][0].visible_shadow=False
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.lens=50;cam.sensor_height=30
kutuy=[];b=set(bpy.data.objects)
for p,s in[((0,.36,.17),(.95,.05,.34)),((0,-.36,.10),(.95,.05,.20)),((-.47,0,.17),(.05,.72,.34)),((.47,0,.10),(.05,.72,.20))]: kutu(s,p,duz('C99A62'),.01)
kutu((.90,.70,.10),(0,0,.09),duz('E4574F'),.04);kutu((.34,.035,.24),(-.16,-.385,.12),duz('E4574F'),.012)
for x in(-.24,-.16,-.08): kutu((.022,.038,.242),(x,-.386,.12),duz('FFD9C9'),0,0)
yuva=bos('yuva',topla(b),(0,0,.03));yuva.rotation_euler=(0,0,math.radians(-58))
# ---------- KEDİ POZU ----------
def poz(t,h=0.,tit=0.,kulak=.85,yaw=.10,pit=.16,rol=.10,yuru=None,kuy=0.,agla=0.,kd=(0,0,0)):
    """h: 0 büzülmüş, 1 ayakta. yuru: yürünen yol (m)"""
    ti=tit*.010*math.sin(t*2*math.pi*7);gz=.30+.155*h+.006*math.sin(t*2.6);T=.46/.62
    ay=[];temel=[(.20+.02*h,.105,.25),(.20+.02*h,-.105,.75),(-.27-.11*h,.12,0),(-.27-.11*h,-.12,.5)]
    for x,y,f in temel:
        z=0
        if yuru is not None:
            u=(yuru/T+f+.12)%1
            if u<.62: x+=.85*(.23-u*T)
            else: q=(u-.62)/.38;x+=.85*(-.23+.46*q*q*(3-2*q));z=.11*math.sin(math.pi*q)
        ay.append(np.array([x,y,z]))
    ku=[np.array([-.50,ti,gz-.05+.07*h])]
    for j in range(9):
        w=j/8;A1=np.array([math.cos(math.radians(200-22*j))*.05*(1-j*.1)+.015*j,-.040*math.cos(j*.16),-.012 if j<4 else 0]);a=2.45-1.15*w+.18*math.sin(t*5-w*3);yy=.35*math.sin(t*4.4-w*2.6)*w
        A2=np.array([math.cos(a)*math.cos(yy),math.sin(yy),math.sin(a)*math.cos(yy)])*.092;k=max(h,kuy);ku.append(ku[-1]+A1*(1-k)+A2*k)
    return dict(ayak=ay,gz=gz,egim=.012*h,kc=np.array([.40+.04*h,ti*1.3,gz+.30+.07*h+.012*agla*math.sin(t*16)])+np.array(kd),kR=K.rot(yaw+ti*2,pit,rol),kuyruk=ku,kulak=kulak)
def ag_yaz(me,P,m,vox=.013):
    v,f,cz,bz,pe=K.kur(P,vox);me.clear_geometry();me.from_pydata(v,[],f)
    for a,d in(('cz',cz),('bz',bz),('pe',pe)): x=me.attributes.get(a) or me.attributes.new(a,'FLOAT','POINT');x.data.foreach_set('value',d.astype(np.float32))
    me.shade_smooth();me.update()
    if len(me.materials)==0: me.materials.append(m);me.materials.append(KON)
def koy(o,kfo,P,L,yon,ol=1.,yuv=0.):
    R=K.rot(yon)@K.rot(0,0,yuv);M=np.eye(4);M[:3,:3]=R*ol;M[:3,3]=L;o.matrix_world=Matrix(M);H=np.eye(4);H[:3,:3]=R@P['kR']*ol;H[:3,3]=np.array(L)+R@P['kc']*ol;kfo.matrix_world=Matrix(H);return R
gizle=lambda o,g:([setattr(x,'hide_render',g) for x in [o]+list(o.children_recursive)])
YOK=(1e-4,)*3
def zipla(q): # 0..1+ sn: puf ile gelen eşyanın esnemesi
    if q<0: return None
    if q<.08: return (q/.08,)*3
    z=1+.28*math.exp(-q*7)*math.cos(q*22);s=1/math.sqrt(z);return (s,s,z)
exec(open(BU+'/kurgu.py').read())
