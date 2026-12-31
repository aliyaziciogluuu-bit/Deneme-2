"""m50 ilk kare: çöken karton kutuda titreyen yavru. Yeni görünüm: aydınlık pastel, ince çizgi, gerçeğe yakın oran, yüksek köşeden kadraj.
kullanım: ilk.py ÇIKTI boy% örnek"""
import os,sys
BU9=os.path.dirname(os.path.abspath(__file__));M8=os.path.join(BU9,'..','m48-ususen-yavru-3d')
CIK,BOY,ORN=sys.argv[1:4];AY=eval(os.environ.get('AY','{}'));sys.argv=[sys.argv[0],os.path.dirname(CIK),'[0]',BOY,ORN]
kod=open(M8+'/film.py').read()
for a,b in [("BU=os.path.dirname(os.path.abspath(__file__))","BU=M8"),("exec(open(BU+'/kurgu.py').read())",""),
 ('"os.path.dirname(os.path.abspath(__file__))","\'%s\'"%D)','"os.path.dirname(os.path.abspath(__file__))","\'%s\'"%D).replace("(.50,.47,.60,1)","(.74,.74,.84,1)").replace("(.50,.53,.40,1)","(.27,.27,.17,1)").replace("def cizgi(o,k=.012):","def cizgi(o,k=.012):\\n    k=k*CIZ").replace("KON=kontur()","KON=kontur();CIZ=.55")')]:
    assert kod.count(a)==1,a;kod=kod.replace(a,b)
exec(kod)
A=dict(ks=.84,az=-60,el=31,ds=4.1,h=(.02,-.05,.36),don=0,yaw=-.05,pit=.02,rol=.12,hh=.35);A.update(AY)
for o in list(bpy.data.objects):
    if o.type!='LIGHT': o.hide_render=True
B0=Vector((0,200,0));b=set(bpy.data.objects);random.seed(11)
# ---- bahçe ----
def benek(ad,zem,renk,n,r):
    im=Image.new('RGB',(2400,2400),zem);d=ImageDraw.Draw(im)
    for _ in range(n): x,y=random.randint(0,2400),random.randint(0,2400);q=random.randint(*r);d.ellipse([x-q,y-q*.6,x+q,y+q*.6],fill=renk)
    return resim(ad,im,1)
duzlem(12,12,(0,0,0),benek('karz','#F3F8FD','#E2ECF7',150,(6,16)))
im=Image.new('RGB',(2400,1200),'#FBEFD9');d=ImageDraw.Draw(im)
for y in range(0,1200,75): d.rectangle([0,y,2400,y+6],fill='#E9D8BA')
duzlem(12,6,(0,2.0,2.6),resim('lam',im,1),(math.pi/2,0,0));kutu((12,.16,.34),(0,1.95,.17),duz('C9D3DE'),.02)
kutu((1.15,.14,2.5),(1.15,1.93,1.45),duz('FFFFFF'),.03);kutu((.95,.12,2.3),(1.15,1.88,1.35),duz('7FC4B8'),.03)
for z in(.85,1.85): kutu((.62,.05,.70),(1.15,1.82,z),duz('93D3C8'),.03)
kure(.05,(.78,1.80,1.30),duz('F2C14B'));kutu((1.7,.75,.22),(1.15,1.45,.11),duz('D8E0E8'),.03);kutu((1.72,.77,.07),(1.15,1.45,.25),duz('FFFFFF'),.03)
kutu((1.3,.12,1.1),(-1.1,1.95,2.15),duz('FFFFFF'),.03);kutu((1.1,.08,.9),(-1.1,1.90,2.15),isik('CDEBFA'),.02);kutu((.05,.05,.9),(-1.1,1.85,2.15),duz('FFFFFF'),0)
for i in range(9): kutu((.20,.05,1.0),(-2.6,-2.2+i*.42,.5),duz('BFE0C8'),.03)
for z in(.3,.75): kutu((.05,3.9,.09),(-2.63,-.6,z),duz('AFD4BA'),.01)
donel([(0,0),(.20,0),(.26,.36),(.30,.36),(.30,.44),(0,.44)],(-1.9,1.45,0),duz('F0A47C'))
for i in range(8): an=i*2.4;o=kure(.22,(-1.9+math.cos(an)*.14,1.45+math.sin(an)*.14,.62+.08*i),duz(['8CC98A','7ABF82'][i%2]),.01,(1,1,.75))
kure(.17,(-1.9,1.40,1.28),duz('FFFFFF'),.008,(1.1,1.1,.4))
for i in range(5): kutu((.42,.30,.05),(1.05-.12*i*(i%2),1.0-.62*i,.02),duz('DCE3EA'),.02,rz=.1*i)   # taş yol
# ---- çöken karton kutu ----
KR=duz('D9A66B');KI=duz('C48F55');KW=duz('A8743F')
def levha(p,m,k=.012,kal=.022):
    V=[Vector(x) for x in p];n=(V[1]-V[0]).cross(V[3]-V[0]).normalized()*kal;me=bpy.data.meshes.new('lv');me.from_pydata([tuple(v) for v in V]+[tuple(v+n) for v in V],[],[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);o=yeni('lv',me,m,k,False);return o
EV=os.environ.get('MOD')=='ev'
if not EV:
    X,Y_,H=.62,.46,.62
    levha([(-X,Y_,0),(X,Y_,0),(X+.02,Y_+.02,H*.62),(-X,Y_,H)],KI)                        # arka
    levha([(-X,-Y_,0),(-X,Y_,0),(-X,Y_,H),(-X-.03,-Y_,H*.88)],KI)                        # sol
    levha([(X,-Y_,0),(X,Y_,0),(X+.10,Y_,H*.60),(X+.20,-Y_,H*.34)],KI)                     # sağ: çökmüş
    levha([(-X,-Y_,0),(X,-Y_,0),(X+.14,-Y_-.10,.17),(-X,-Y_-.03,.26)],KR)                 # ön: ıslanıp açılmış
    levha([(-X,-Y_-.03,.26),(X+.14,-Y_-.10,.17),(X+.10,-Y_-.34,.03),(-X-.02,-Y_-.36,.04)],KR)  # ön kapak yerde
    levha([(-X,Y_,H),(X+.02,Y_+.02,H*.62),(X-.10,.22,H*.34),(-X+.02,.02,H*.80)],KR)       # üst kapak: karın altında çöktü
    levha([(-X-.03,-Y_,H*.88),(-X,Y_,H),(-X-.34,Y_-.05,H*.72),(-X-.36,-Y_+.02,H*.60)],KR)
    levha([(-X+.015,-Y_-.012,.0),(X,-Y_-.012,0),(X+.02,-Y_-.022,.07),(-X+.015,-Y_-.020,.10)],KW,0,.004)     # ıslak iz
    for x,y,z,r,sx,sy in[(-.28,.36,.60,.24,1.3,.75),(.18,.37,.47,.26,1.3,.72),(.52,.38,.36,.17,1.1,.8),(-.86,.05,.44,.14,.9,1.5)]: kure(r,(x,y,z),duz('FFFFFF'),.010,(sx,sy,.42))
    for x,y,r in[(.95,-.55,.20),(-.98,-.50,.17),(1.1,.1,.24),(-1.1,.45,.22),(.35,-1.0,.10)]: kure(r,(x,y,.0),duz('FFFFFF'),.006,(1.4,1.1,.35))
    duzlem(2*X,2*Y_,(0,0,.022),KW)

    levha([(-X-.03,-Y_+.06,H*.86),(-X,Y_-.02,H*.98),(-.17,Y_-.10,.60),(-.21,.02,.47)],KR)      # sol kapak yavrunun üstüne çökmüş
    for x,y,z,r,sx,sy in[(-.44,.10,.62,.20,1.1,1.0)]: kure(r,(x,y,z),duz('FFFFFF'),.010,(sx,sy,.40))
else:
    PL=duz('4FA3D9');PK=duz('F7D9C4');TU=duz('D98C6A');zt=.13;X,Y_,H=.66,.48,.74
    for x in(-.42,.42):
        for y in(-.28,.28): kutu((.30,.16,.12),(x*1.25,y*1.75,.07),TU,.012)
    kutu((2*X,2*Y_,.04),(0,0,zt),PL,.015);kutu((2*X-.08,2*Y_-.08,.09),(0,0,zt+.065),PK,.01)
    def duvar(b,p,ic):
        kutu(b,p,PL,.012);b2=[max(.09,b[0]) if b[0]<.1 else b[0]-.04,max(.09,b[1]) if b[1]<.1 else b[1]-.04,b[2]-.03];kutu(b2,(p[0]+ic[0]*.065,p[1]+ic[1]*.065,p[2]),PK,.01)
    duvar((2*X,.04,H),(0,Y_,zt+H/2),(0,-1));duvar((.04,2*Y_,H),(-X,0,zt+H/2),(1,0))
    duvar((.04,.30,H),(X,Y_-.15,zt+H/2),(-1,0));duvar((.04,.26,H),(X,-Y_+.13,zt+H/2),(-1,0));duvar((.04,.42,.14),(X,-.03,zt+.07),(-1,0));duvar((.04,.42,.22),(X,-.03,zt+H-.11),(-1,0))
    kutu((2*X,.04,.16),(0,-Y_,zt+.08),PL,.012);kutu((2*X-.06,.09,.15),(0,-Y_+.065,zt+.075),PK,.01)
    o=kutu((2*X+.10,2*Y_+.10,.07),(-.05,Y_+.30,zt+H+.16),duz('3C86BC'),.03);o.rotation_euler=(math.radians(52),0,0)
    for x,r,sx in[(-.30,.24,1.3),(.22,.22,1.4)]: kure(r,(x,Y_+.30,zt+H+.26),duz('FFFFFF'),.010,(sx,.8,.45))
    SM=[duz(h) for h in('F3CF5B','E9BE45','F8DE86')];kure(.5,(0,0,zt+.10),SM[1],0,(1.1,.75,.24))
    for i in range(330):
        x,y=random.uniform(-.52,.52),random.uniform(-.34,.36);z=zt+.13+.10*math.exp(-((x/.45)**2+(y/.3)**2))+random.uniform(0,.05)+(.07 if math.hypot(x,y+.05)>.30 else 0);an=random.uniform(0,math.pi);u=random.uniform(.08,.15);dz=random.uniform(-.03,.05)
        tel([(x-u*math.cos(an),y-u*.7*math.sin(an),z-dz),(x,y,z+.015),(x+u*math.cos(an),y+u*.7*math.sin(an),z+dz)],.0075,SM[i%3],None)
for x,y,r in[(-.05,-.98,.17),(.30,-.92,.11)]: donel([(0,.006),(r,.006)],(x,y,0),isik('BFDDF2'),0)
sah=bos('sah',topla(b));sah.location=B0
for o in sah.children_recursive: o.hide_render=False
# ---- yavru: baş gövdeye göre küçük ----
yer=np.array(B0)+(np.array([.0,-.02,.235]) if EV else np.array([.06,-.12,.03]));yon=math.radians(-62)+A['don'];P=poz(0,h=A['hh'],tit=0 if EV else 1,kulak=.1 if EV else .95,yaw=A['yaw'],pit=A['pit'],rol=A['rol'],kd=(-.02,0,-.075));kR=P['kR'];s_=A['ks']
P['kR']=kR/s_;ol=.86;v=ag_yaz(kme,P,KM,.012);P['kR']=kR*s_;R=koy(ko,kf,P,yer,yon,ol)
M_=np.eye(4);M_[:3,:3]=R*ol;M_[:3,3]=yer+R@np.array([0,0,P['gz']])*ol;gv.matrix_world=Matrix(M_)
gizle(ko,False);gizle(kf,False);gizle(gv,False);gizle(ag,EV)
for o in kaslar: o.hide_render=EV
ag.scale=(1,.85,.8)
for o in kapali: o.hide_render=True
yas[0].hide_render=True;yas[1].hide_render=EV;yas[1].scale=(.7,1.3,1.6);bpy.context.view_layer.update();m_=yas[1].matrix_world.copy()
SOG.default_value=0 if EV else .16
for o in kbas+ksirt: o.scale=(1e-4 if EV else .75,)*3
try: gizle(hav,True)
except NameError: pass
# kar + titreme çizgileri
az,el=math.radians(A['az']),math.radians(A['el']);cd=np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)]);hd=np.array(B0)+np.array(A['h']);cp=hd+A['ds']*cd
for i in range(55 if EV else 110): q=random.uniform(2.6,5.4);sg=np.cross(-cd,[0,0,1]);sg/=np.linalg.norm(sg);yk=np.cross(sg,-cd);p=cp-cd*q+sg*random.uniform(-.17,.17)*q*1.0+yk*random.uniform(-.3,.3)*q;o=kure(random.uniform(.010,.020),tuple(p),isik('FFFFFF'),0);o.visible_shadow=False
for sg_ in(() if EV else(-1,1)):
    for k in(0,1): o=tel([tuple(yer+R@np.array([.30+.02*math.sin(w*9),sg_*(.36+.07*k),.55+.22*w-.03*k])) for w in np.linspace(0,1,14)],.008,isik('5BA7DB'),None)
S.world.node_tree.nodes['Background'].inputs[0].default_value=lin('CFE8F7') if S.world and S.world.node_tree and 'Background' in S.world.node_tree.nodes else None
sun.color=(1,.98,.93);so.rotation_euler=(math.radians(42),math.radians(-20),math.radians(-15))
co.location=cp;co.rotation_euler=(Vector(hd)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
for o in bpy.data.objects:
    if o.type!='LIGHT': o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False;S.render.filepath=CIK;bpy.ops.render.render(write_still=True)
