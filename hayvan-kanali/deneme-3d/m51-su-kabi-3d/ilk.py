"""m51 ilk kare: dolu kabı bırakıp çamurlu suya sıçrayan yavru. Yeni görünüm: aydınlık pastel, ince çizgi, gerçeğe yakın oran, yüksek köşeden kadraj.
kullanım: ilk.py ÇIKTI boy% örnek"""
import os,sys
BU9=os.path.dirname(os.path.abspath(__file__));M8=os.path.join(BU9,'..','m48-ususen-yavru-3d')
CIK,BOY,ORN=sys.argv[1:4];AY=eval(os.environ.get('AY','{}'));sys.argv=[sys.argv[0],os.path.dirname(CIK),'[0]',BOY,ORN]
kod=open(M8+'/film.py').read()
for a,b in [("BU=os.path.dirname(os.path.abspath(__file__))","BU=M8"),("exec(open(BU+'/kurgu.py').read())",""),
 ('"os.path.dirname(os.path.abspath(__file__))","\'%s\'"%D)','"os.path.dirname(os.path.abspath(__file__))","\'%s\'"%D).replace("(.50,.47,.60,1)","(.74,.74,.84,1)").replace("(.50,.53,.40,1)","(.27,.27,.17,1)").replace("def cizgi(o,k=.012):","def cizgi(o,k=.012):\\n    k=k*CIZ").replace("KON=kontur()","KON=kontur();CIZ=.55")')]:
    assert kod.count(a)==1,a;kod=kod.replace(a,b)
exec(kod)
A=dict(ks=.84,az=-60,el=31,ds=3.55,h=(.04,-.06,.36),don=-.45,yaw=.25,pit=.02,rol=.12,hh=1.,yu=.08,yk=.03,px=.02,py=-.02,ks_=1.);A.update(AY)
for o in list(bpy.data.objects):
    if o.type!='LIGHT': o.hide_render=True
B0=Vector((0,200,0));b=set(bpy.data.objects);random.seed(11)
# ---- bahçe ----
def benek(ad,zem,renk,n,r):
    im=Image.new('RGB',(2400,2400),zem);d=ImageDraw.Draw(im)
    for _ in range(n): x,y=random.randint(0,2400),random.randint(0,2400);q=random.randint(*r);d.ellipse([x-q,y-q*.6,x+q,y+q*.6],fill=renk)
    return resim(ad,im,1)
duzlem(12,12,(0,0,0),benek('cim','#A9D69A','#97C98A',900,(5,14)))
im=Image.new('RGB',(2400,1200),'#FBEFD9');d=ImageDraw.Draw(im)
for y in range(0,1200,75): d.rectangle([0,y,2400,y+6],fill='#E9D8BA')
duzlem(12,6,(0,2.0,2.6),resim('lam',im,1),(math.pi/2,0,0));kutu((12,.16,.34),(0,1.95,.17),duz('C9D3DE'),.02)
kutu((1.15,.14,2.5),(1.15,1.93,1.45),duz('FFFFFF'),.03);kutu((.95,.12,2.3),(1.15,1.88,1.35),duz('7FC4B8'),.03)
for z in(.85,1.85): kutu((.62,.05,.70),(1.15,1.82,z),duz('93D3C8'),.03)
kure(.05,(.78,1.80,1.30),duz('F2C14B'));kutu((1.0,.75,.22),(1.45,1.45,.11),duz('D8E0E8'),.03);kutu((1.02,.77,.07),(1.45,1.45,.25),duz('FFFFFF'),.03)
kutu((1.3,.12,1.1),(-1.1,1.95,2.15),duz('FFFFFF'),.03);kutu((1.1,.08,.9),(-1.1,1.90,2.15),isik('CDEBFA'),.02);kutu((.05,.05,.9),(-1.1,1.85,2.15),duz('FFFFFF'),0)
for i in range(9): kutu((.20,.05,1.0),(-2.6,-2.2+i*.42,.5),duz('BFE0C8'),.03)
for z in(.3,.75): kutu((.05,3.9,.09),(-2.63,-.6,z),duz('AFD4BA'),.01)
donel([(0,0),(.20,0),(.26,.36),(.30,.36),(.30,.44),(0,.44)],(-1.9,1.45,0),duz('F0A47C'))
for i in range(8): an=i*2.4;o=kure(.22,(-1.9+math.cos(an)*.14,1.45+math.sin(an)*.14,.62+.08*i),duz(['8CC98A','7ABF82'][i%2]),.01,(1,1,.75))
# ---- çöken karton kutu ----
KR=duz('D9A66B');KI=duz('C48F55');KW=duz('A8743F')
def levha(p,m,k=.012,kal=.022):
    V=[Vector(x) for x in p];n=(V[1]-V[0]).cross(V[3]-V[0]).normalized()*kal;me=bpy.data.meshes.new('lv');me.from_pydata([tuple(v) for v in V]+[tuple(v+n) for v in V],[],[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);o=yeni('lv',me,m,k,False);return o
EV=False
# su birikintisi (çamurlu) ve taş zemin
for x,y,r,sx in[(.30,-.42,.62,1.25),(.95,-.30,.34,1.3),(-.35,-.70,.36,1.4)]:
    o=kure(r*1.07,(x,y,-.004),duz('7A5A3C'),.006,(sx,.78,.03));o=kure(r,(x,y,.004),isik('B99B76'),0,(sx,.78,.035))
for x,y,r in[(.98,-.30,.13)]:
    n=28;tel([(x+r*1.3*math.cos(k*2*math.pi/n),y+r*.8*math.sin(k*2*math.pi/n),.034) for k in range(n+1)],.007,isik('E9DCC6'),None)
# kapı önünde yan yana dolu kaplar
def kap(x,y,z,renk,ic,r=.21):
    donel([(0,0),(r*1.08,0),(r*.96,r*.62),(r*.86,r*.62),(r*.78,r*.20),(0,r*.18)],(x,y,z),duz(renk));donel([(0,r*.50),(r*.82,r*.50)],(x,y,z),isik(ic) if ic=='7CC4EC' else duz(ic),.004)
kutu((1.75,.62,.12),(-.42,1.42,.06),duz('E3C9A2'),.03)
kap(-.86,1.42,.12,'F2F2F2','7CC4EC',.25);kap(-.25,1.42,.12,'EF8E6B','8A5A34')
for i in range(26): an=random.uniform(0,6.28);q=random.uniform(0,.14);kure(.030,(-.25+q*math.cos(an),1.42+q*math.sin(an),.12+.115+.012*(i%3)),duz(['9C6A3E','7E5230'][i%2]),.004)
sah=bos('sah',topla(b));sah.location=B0
for o in sah.children_recursive: o.hide_render=False
# ---- yavru: baş gövdeye göre küçük ----
yer=np.array(B0)+(np.array([.0,-.02,.235]) if EV else np.array([A['px'],A['py'],A['yk']]));yon=math.radians(-62)+A['don'];P=poz(0,h=A['hh'],tit=0 if EV else 1,kulak=.1 if EV else .95,yaw=A['yaw'],pit=A['pit'],rol=A['rol'],kd=(-.02,0,-.075),yuru=A['yu']);kR=P['kR'];s_=A['ks']
P['kR']=kR/s_;ol=.86;v=ag_yaz(kme,P,KM,.012);P['kR']=kR*s_;R=koy(ko,kf,P,yer,yon,ol)
M_=np.eye(4);M_[:3,:3]=R*ol;M_[:3,3]=yer+R@np.array([0,0,P['gz']])*ol;gv.matrix_world=Matrix(M_)
gizle(ko,False);gizle(kf,False);gizle(gv,False);gizle(ag,EV)
for o in kaslar: o.hide_render=EV
ag.scale=(1,.85,.8)
for o in kapali: o.hide_render=True
yas[0].hide_render=True;yas[1].hide_render=EV;yas[1].scale=(.7,1.3,1.6);bpy.context.view_layer.update();m_=yas[1].matrix_world.copy()
SOG.default_value=0 if EV else .16
for o in kbas+ksirt: o.scale=(1e-4,)*3
try: gizle(hav,True)
except NameError: pass
# kar + titreme çizgileri
az,el=math.radians(A['az']),math.radians(A['el']);cd=np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)]);hd=np.array(B0)+np.array(A['h']);cp=hd+A['ds']*cd
for i in range(120):
    q=random.uniform(2.2,5.6);sg=np.cross(-cd,[0,0,1]);sg/=np.linalg.norm(sg);yk=np.cross(sg,-cd);p=cp-cd*q+sg*random.uniform(-.18,.18)*q+yk*random.uniform(-.32,.32)*q;u=random.uniform(.09,.17)
    o=tel([tuple(p),tuple(p+np.array([-.03,0,-u]))],.0045,isik('CFE9F7'),None);o.visible_shadow=False
# antifriz parıltısı (gökkuşağı halkalar)
def leke(cx,cy,r0,faz):
    for j,h in enumerate(('E88FB8','F0C860','7CCB9A','6FA8E6','A98BDB','B99B76')):
        q=r0*(1-.15*j);V=[(cx+q*1.6*(1+.16*math.sin(3*a+faz)+.09*math.sin(5*a+2*faz))*math.cos(a),cy+q*.62*(1+.16*math.sin(3*a+faz)+.09*math.cos(4*a+faz))*math.sin(a),.040+.0015*j) for a in np.linspace(0,2*math.pi,60,endpoint=False)]
        me=bpy.data.meshes.new('lk');me.from_pydata(V,[],[tuple(range(60))]);o=yeni('lk',me,isik(h),0,False);o.location=B0;o.hide_render=False
leke(.50,-.66,.15,.6);leke(-.22,-.80,.085,2.2)
# ön patilerin sıçrattığı su
w_=[yer+R@(np.array(P['ayak'][k])*ol) for k in(0,1)]
for m,c in enumerate(w_):
    for i in range(11):   # taç biçiminde sıçrayan su
        an=i*2*math.pi/11+.3*m;h=.13+.13*random.random();dx,dy=math.cos(an),math.sin(an)*.75;tel([(c[0]+dx*(.10+.13*u**.8),c[1]+dy*(.10+.13*u**.8),.03+h*math.sin(u*1.9)) for u in np.linspace(0,1,8)],.009,isik('D9C09B'),None)
        o=kure(.010+.012*random.random(),(c[0]+dx*.27,c[1]+dy*.27,.05+h*1.15),isik('F3E7D2'),0,(.85,.85,1.3))
    for r in(.13,.20): n=28;tel([(c[0]+r*1.25*math.cos(k*2*math.pi/n),c[1]+r*.85*math.sin(k*2*math.pi/n),.036) for k in range(n+1)],.010,isik('F1E3CC'),None)
S.world.node_tree.nodes['Background'].inputs[0].default_value=lin('CFE8F7') if S.world and S.world.node_tree and 'Background' in S.world.node_tree.nodes else None
sun.color=(1,.98,.93);so.rotation_euler=(math.radians(42),math.radians(-20),math.radians(-15))
co.location=cp;co.rotation_euler=(Vector(hd)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
for o in bpy.data.objects:
    if o.type!='LIGHT': o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False;S.render.filepath=CIK;bpy.ops.render.render(write_still=True)
