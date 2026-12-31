"""İlk kare denemesi: karda donan yavru. cizgi3d-deneme/sahne.py araçlarını kullanır."""
import sys,os,math
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cizgi3d-deneme');sys.path.insert(0,D)
src=open(os.path.join(D,'sahne.py')).read().replace("os.path.dirname(os.path.abspath(__file__))","'%s'"%D)
exec(src.split("# --- oda ---")[0])
kd="# --- kedi ---"+src.split("# --- kedi ---")[1].split("# --- hareket ---")[0]
exec(kd.replace("[(x0-.10*t*t+.03*t","[(x0-.10*t*t+.03*t"))
so.rotation_euler=(math.radians(48),math.radians(-24),math.radians(-20));sun.color=(.86,.93,1)
random.seed(7)
# kar zemin: yumuşak tümsekler
n=90;L=9;vs=[];fs=[]
for i in range(n):
    for j in range(n):
        x=-L/2+L*i/(n-1);y=-L/2+L*j/(n-1);r=math.hypot(x-.05,y+.05)
        z=.06*math.sin(x*1.7+1)*math.cos(y*1.4)+.05*math.sin(x*3.1-y*2.2)+.20*math.exp(-((r-.74)/.20)**2)-.02
        vs.append((x,y,z))
for i in range(n-1):
    for j in range(n-1): a=i*n+j;fs.append((a,a+n,a+n+1,a+1))
me=bpy.data.meshes.new('kar');me.from_pydata(vs,[],fs);yeni('kar',me,duz('E6F0FA'),0)
# arka: tuğla duvar, basamak, kapı
im=Image.new('RGB',(2400,1200),'#5B5F7C');d=ImageDraw.Draw(im)
for r in range(15):
    for c_ in range(-1,16): x=c_*160+(r%2)*80;d.rectangle([x+5,r*80+5,x+155,r*80+75],fill=random.choice(['#8A6470','#94707A','#7F5C69','#8E6872']))
duzlem(12,6,(0,2.1,2.6),resim('tugla',im,1),(math.pi/2,0,0))
kutu((1.9,.7,.34),(1.15,1.75,.12),duz('8C92A8'),.03);kutu((1.9,.72,.12),(1.15,1.73,.33),duz('F4F9FF'),.05)
kutu((1.5,.16,3.4),(1.15,2.05,1.95),duz('3F6F78'),.03);kutu((1.24,.10,3.1),(1.15,1.98,1.95),duz('4F8993'),.03);kutu((.62,.06,.8),(1.15,1.92,2.55),isik('FFD98A'),.02);kure(.055,(.70,1.90,1.55),duz('E8C15A'),.008)
donel([(0,0),(.34,0),(.38,1.0),(.42,1.0),(.42,1.08),(0,1.12)],(-1.35,1.5,0),duz('6E7690'));kure(.40,(-1.35,1.5,1.10),duz('F4F9FF'),.012,(1,1,.35))
# kedi: büzülmüş
gz=.30;ay=[np.array([.20,.10,.0]),np.array([.20,-.10,.0]),np.array([-.27,.13,0]),np.array([-.27,-.13,0])]
ku=[np.array([-.50,0,gz-.06])]
for j in range(9): a=math.radians(200-22*j);ku.append(ku[-1]+np.array([math.cos(a+math.pi*.0)*.05*(1-j*.1)+.045*j/3,-.040*math.cos(j*.16),-.012 if j<4 else 0]))
Rk=K.rot(.10,.16,.10);P=dict(ayak=ay,gz=gz,egim=-.0,kc=np.array([.40,0,gz+.30]),kR=Rk,kuyruk=ku,kulak=.85)
YR=K.rot(math.radians(-58));Lc=np.array([0,0,.05])
v,f,cz,bz,pe=K.kur(P,.011);kme.clear_geometry();kme.from_pydata(v,[],f)
for a,dd in(('cz',cz),('bz',bz),('pe',pe)): x=kme.attributes.new(a,'FLOAT','POINT');x.data.foreach_set('value',dd.astype(np.float32))
kme.shade_smooth()
if len(kme.materials)==0: kme.materials.append(KM);kme.materials.append(KON)
Mw=np.eye(4);Mw[:3,:3]=YR;Mw[:3,3]=Lc;ko.matrix_world=Matrix(Mw);H=np.eye(4);H[:3,:3]=YR@Rk;H[:3,3]=Lc+YR@P['kc'];kf.matrix_world=Matrix(H)
yp=lambda y,z,k=.004:(K.yuzey(y,z)+k,y,z)
for s in(-1,1):
    goz[(s+1)//2].scale=(1,1,.90)
    tel([yp(s*(.075+.10*t),.150-.045*t-.01*math.sin(t*3)) for t in np.linspace(0,1,8)],.0085,isik('8A3F18'),kf)   # üzgün kaş
    
    if s>0: o=kure(.024,yp(s*.165,-.095,.010),isik('BFE9FF'),.004,(.4,.8,1.3));o.parent=kf   # gözyaşı
# başta ve sırtta kar
def kar(y,x,z,r): o=kure(r,(x,y,z),duz('F8FCFF'),.008,(1.2,1.2,.55));return o
for x,y,z,r in[(-.02,-.02,.245,.085),(.05,.06,.235,.06),(-.06,-.09,.235,.05)]: o=kar(y,x,z,r);o.parent=kf
for x,y,r in[(-.15,.03,.12),(-.30,-.03,.10),(-.05,-.06,.07)]:
    o=kar(0,0,0,r);o.location=Vector(Lc+YR@np.array([x,y,gz+.205]))
cd=np.array([.42,-.86,.30]);cd/=np.linalg.norm(cd);hed=Lc+YR@np.array([.22,0,.40]);cp=hed+3.55*cd
# yağan kar
for i in range(230):
    q=random.uniform(2.2,5.2);u=random.uniform(-.5,.5);w=random.uniform(-.62,.62);rt=np.cross(cd,[0,0,1]);rt/=np.linalg.norm(rt);up=np.cross(rt,cd)
    p=cp-cd*q+rt*u*q*.36+up*w*q*.60
    if p[2]>.1 and not(q<4.1 and abs(u*q*.36)<.42 and abs(w*q*.60)<.62): o=kure(random.uniform(.008,.024),tuple(p),isik('FFFFFF'),0);o.visible_shadow=False
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL'
co.location=cp;co.rotation_euler=(-Vector(cd)).to_track_quat('-Z','Y').to_euler();cam.lens=50;cam.sensor_height=30
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
