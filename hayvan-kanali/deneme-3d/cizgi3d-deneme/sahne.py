import bpy,sys,math,numpy as np,random,os
from mathutils import Vector,Matrix
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kedi as K
A=sys.argv[1:];OUT=A[0];KARE=eval(A[1]);OLC=int(A[2]) if len(A)>2 else 100;ORN=int(A[3]) if len(A)>3 else 12
FPS=30;N=150
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=ORN;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=False;c.max_bounces=0
c.max_bounces=2;c.diffuse_bounces=0;c.glossy_bounces=0;c.transparent_max_bounces=24
S.render.resolution_x,S.render.resolution_y=1080,1920;S.render.resolution_percentage=OLC;S.view_settings.view_transform='Standard';S.render.use_persistent_data=True
S.render.image_settings.file_format='PNG'
lin=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/3294 for i in(0,2,4))+(1,)
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=lin('F3E9D8');W.node_tree.nodes['Background'].inputs[1].default_value=0
sun=bpy.data.lights.new('g','SUN');sun.angle=0;sun.cycles.use_multiple_importance_sampling=False;sun.energy=4.1;so=bpy.data.objects.new('g',sun);S.collection.objects.link(so);so.rotation_euler=(math.radians(38),math.radians(20),math.radians(-18))
M={}
def nodes(ad):
    m=bpy.data.materials.new(ad);m.use_nodes=True;t=m.node_tree;t.nodes.clear();return m,t.nodes,t.links
def toon(n,l,renk):
    """renk: soket ya da rgba. gölge = rengin koyu/soğuk hâli, ışık = tam renk (iki ton)"""
    o=n.new('ShaderNodeOutputMaterial');a=n.new('ShaderNodeAddShader');e=n.new('ShaderNodeEmission');d=n.new('ShaderNodeBsdfToon');d.component='DIFFUSE';d.inputs['Size'].default_value=.93;d.inputs['Smooth'].default_value=.03
    def carp(k):
        x=n.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1
        if isinstance(renk,tuple): x.inputs[6].default_value=renk
        else: l.new(renk,x.inputs[6])
        x.inputs[7].default_value=k;return x.outputs[2]
    l.new(carp((.50,.47,.60,1)),e.inputs[0]);l.new(carp((.50,.53,.40,1)),d.inputs[0]);l.new(e.outputs[0],a.inputs[0]);l.new(d.outputs[0],a.inputs[1]);l.new(a.outputs[0],o.inputs[0])
def duz(h):
    if h in M: return M[h]
    m,n,l=nodes(h);toon(n,l,lin(h));M[h]=m;return m
def isik(h):
    k='e'+h
    if k not in M:
        m,n,l=nodes(k);o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=lin(h);l.new(e.outputs[0],o.inputs[0]);M[k]=m
    return M[k]
def kontur():
    m,n,l=nodes('kontur');o=n.new('ShaderNodeOutputMaterial');mx=n.new('ShaderNodeMixShader');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=lin('2B1D1A');t=n.new('ShaderNodeBsdfTransparent');g=n.new('ShaderNodeNewGeometry');p=n.new('ShaderNodeLightPath');q=n.new('ShaderNodeMath');q.operation='SUBTRACT';q.inputs[0].default_value=1;l.new(g.outputs['Backfacing'],q.inputs[1]);r=n.new('ShaderNodeMath');r.operation='MULTIPLY';l.new(q.outputs[0],r.inputs[0]);l.new(p.outputs['Is Camera Ray'],r.inputs[1]);l.new(r.outputs[0],mx.inputs[0]);l.new(t.outputs[0],mx.inputs[1]);l.new(e.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],o.inputs[0]);return m
KON=kontur()
def cizgi(o,k=.012):
    o.data.materials.append(KON);s=o.modifiers.new('k','SOLIDIFY');s.thickness=-k;s.offset=-1;s.use_flip_normals=True;s.use_rim=False;s.material_offset=len(o.data.materials)-1
def yeni(ad,me,mat,k=.012,yum=True):
    o=bpy.data.objects.new(ad,me);S.collection.objects.link(o);me.materials.append(mat)
    if yum: me.shade_smooth()
    if k: cizgi(o,k)
    return o
import bmesh
def kutu(b,p,mat,bev=.04,k=.012,rz=0):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=b,verts=bm.verts)
    if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=4,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new('k');bm.to_mesh(me);o=yeni('k',me,mat,k,bev>0);o.location=p;o.rotation_euler[2]=rz;return o
def donel(pr,p,mat,k=.012,seg=48):
    v=[];f=[];n=len(pr)
    for i in range(seg):
        a=2*math.pi*i/seg;v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in pr]
    for i in range(seg):
        for j in range(n-1): a,b=i*n+j,((i+1)%seg)*n+j;f.append((a,b,b+1,a+1))
    me=bpy.data.meshes.new('d');me.from_pydata(v,[],f);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me)
    o=yeni('d',me,mat,k);o.location=p;return o
def kure(r,p,mat,k=.008,sc=(1,1,1)):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=24,radius=r);bmesh.ops.scale(bm,vec=sc,verts=bm.verts);me=bpy.data.meshes.new('s');bm.to_mesh(me);o=yeni('s',me,mat,k);o.location=p;return o
def resim(ad,im,oran):
    im.save(f'/tmp/claude-0/s/300773791732/scratchpad/{ad}.png');m,n,l=nodes(ad);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'/tmp/claude-0/s/300773791732/scratchpad/{ad}.png');toon(n,l,t.outputs[0]);return m
def duzlem(w,h,p,mat,rot=(0,0,0)):
    me=bpy.data.meshes.new('p');me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]);u=me.uv_layers.new()
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]): u.data[i].uv=c
    o=yeni('p',me,mat,0,False);o.location=p;o.rotation_euler=rot;return o
from PIL import Image,ImageDraw
random.seed(4)
def parke():
    im=Image.new('RGB',(3000,3000),'#E2B078');d=ImageDraw.Draw(im);h=125
    for r in range(24):
        x=-random.randint(0,700)
        while x<3000:
            L=random.randint(620,1000);c=random.choice(['#E2B078','#DDA76C','#E8B984','#D9A268','#E4B27C']);d.rectangle([x,r*h,x+L,r*h+h],fill=c,outline='#A8743F',width=6)
            for _ in range(3): y=r*h+random.randint(25,100);a=x+random.randint(40,L-260);d.line([a,y,a+random.randint(70,200),y],fill='#CB935A',width=5)
            x+=L
    return im
def duvar():
    im=Image.new('RGB',(2400,1200),'#A9CFC6');d=ImageDraw.Draw(im)
    for x in range(0,2400,120): d.rectangle([x,0,x+60,1200],fill='#A2C9C0')
    return im
def hali():
    im=Image.new('RGB',(1600,1600),'#F4E3C6');d=ImageDraw.Draw(im)
    for r,c in[(800,'#D9694F'),(720,'#F4E3C6'),(660,'#E9A15B'),(600,'#F4E3C6'),(330,'#D9694F'),(285,'#F4E3C6')]: d.ellipse([800-r,800-r,800+r,800+r],fill=c)
    for i in range(28): a=2*math.pi*i/28;x,y=800+465*math.cos(a),800+465*math.sin(a);d.ellipse([x-38,y-38,x+38,y+38],fill='#5C9E96')
    return im
# --- oda ---
duzlem(12,12,(0,0,0),resim('parke',parke(),1))
dv=resim('duvar',duvar(),1);duzlem(12,5,(0,3.2,2.5),dv,(math.pi/2,0,0));duzlem(12,5,(-3.7,0,2.5),dv,(math.pi/2,0,math.pi/2))
kutu((12,.08,.30),(0,3.16,.15),duz('FBF6EC'),.02);kutu((.08,12,.30),(-3.66,0,.15),duz('FBF6EC'),.02)
hm=resim('hali',hali(),1);me=bpy.data.meshes.new('h');n=96;me.from_pydata([(1.75*math.cos(2*math.pi*i/n),1.75*math.sin(2*math.pi*i/n),0) for i in range(n)],[],[tuple(range(n))]);u=me.uv_layers.new()
for i in range(n): u.data[i].uv=(.5+.5*math.cos(2*math.pi*i/n),.5+.5*math.sin(2*math.pi*i/n))
h=yeni('h',me,hm,0,False);h.location=(.15,-.25,.02);donel([(1.72,.0),(1.78,.0),(1.78,.035),(1.72,.035)],(.15,-.25,0),duz('C9583F'),.01,96)
# koltuk
ks=duz('4E8C9A');ky=duz('5FA2B0')
kutu((3.0,1.1,.55),(.2,2.35,.42),ks,.10);kutu((3.0,.35,1.35),(.2,2.85,.95),ks,.14)
for s in(-1,1): kutu((.42,1.2,.95),(.2+s*1.55,2.32,.55),ks,.16);kutu((1.32,.95,.28),(.2+s*.68,2.22,.80),ky,.10)
for i,(x,c) in enumerate([(-.75,'F2B84B'),(1.05,'E9735A')]): o=kutu((.72,.24,.70),(x,2.42,1.22),duz(c),.11);o.rotation_euler=(-.3,0,.12*(1-2*i))
for x in(-1.2,1.6):
    for y in(1.95,2.75): donel([(0,0),(.05,0),(.07,.2),(0,.2)],(x,y,0),duz('7A4B2C'),.01,16)
# pencere
kutu((1.9,.10,1.9),(.2,3.13,3.0),duz('FBF6EC'),.03);
for x in(-.24,.64):
    for z in(2.56,3.44): kutu((.78,.06,.78),(x,3.08,z),isik('BFE6F5'),.02,.010)
# kitaplık
rf=duz('B87B49')
for z in(.08,.85,1.62,2.39): kutu((.55,1.6,.07),(-3.35,1.3,z),rf,.01)
for y in(.5,2.1): kutu((.55,.07,2.45),(-3.35,y,1.23),rf,.01)
for z in(.12,.89,1.66):
    y=.6
    while y<1.9:
        w=random.uniform(.07,.14);hh=random.uniform(.42,.62)
        if random.random()<.86: kutu((.36,w,hh),(-3.3,y+w/2,z+hh/2),duz(random.choice(['D9694F','F2B84B','5C9E96','4E6E9A','F4E3C6','8C5A8A'])),.01,.008)
        y+=w+.012
# saksı bitkisi
donel([(0,0),(.24,0),(.31,.48),(.35,.48),(.35,.58),(.28,.58),(.27,.5),(0,.5)],(-2.6,2.5,0),duz('D9694F'))
for i in range(11):
    a=i*2.4;t=.55+.05*(i%3);r=.25+.03*i;o=kure(.3,(-2.6+math.cos(a)*r*.8,2.5+math.sin(a)*r*.5,.9+.10*i*.8),duz(['5FA05A','4C8B4C','74B562'][i%3]),.01,(1.0,.42,.10));o.rotation_euler=(0,-t-.2,a)
# mama kabı, yumak, tırmalama
donel([(0,0),(.27,0),(.23,.13),(.20,.13),(.19,.06),(0,.06)],(-1.55,-.35,0),duz('E9735A'));donel([(0,.10),(.195,.10)],(-1.55,-.35,0),isik('9ED7EE'),0)
kure(.15,(1.05,.62,.15),duz('8C5A8A'),.009)
for i in range(3): o=donel([(.150,-.008),(.156,0),(.150,.008)],(1.05,.62,.15),duz('6F4470'),0);o.rotation_euler=(.5+i*.9,.4*i,0)
donel([(0,0),(.36,0),(.36,.08),(.10,.08),(.10,1.35),(.24,1.35),(.24,1.43),(0,1.43)],(-2.55,1.0,0),duz('E8C79B'))
# yatak (puf diye gelir)
yt=bpy.data.objects.new('yatak',None);S.collection.objects.link(yt)
a=[(.67+.135*math.cos(t),.135+.135*math.sin(t)) for t in np.linspace(-math.pi/2,math.pi*1.5,25)]
y1=donel(a,(0,0,0),duz('5B7FB5'),.012,64);y2=donel([(0,.13),(.40,.125),(.60,.09),(.60,.02),(0,.02)],(0,0,0),duz('FBE9C9'),0,64)
for o in(y1,y2): o.parent=yt
YP=np.array([1.22,-1.63,0]);yt.location=YP
puf=[]
for i in range(16):
    a=2*math.pi*i/16+random.uniform(-.1,.1);o=kure(1,(0,0,0),isik('FFFDF7'),.03);puf.append((o,a,random.uniform(.13,.22),random.uniform(.0,.32)))
# --- kedi ---
def kedi_mat():
    m,n,l=nodes('kedi')
    def at(a): x=n.new('ShaderNodeAttribute');x.attribute_name=a;return x.outputs['Fac']
    def es(a):
        r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=-.03;r.inputs[2].default_value=.03;l.new(at(a),r.inputs[0]);return r.outputs[0]
    pr=lin('F29A45')
    for a,h in(('cz','C9652A'),('bz','FFF7EA'),('pe','F2A09A')):
        x=n.new('ShaderNodeMix');x.data_type='RGBA';l.new(es(a),x.inputs[0])
        if isinstance(pr,tuple): x.inputs[6].default_value=pr
        else: l.new(pr,x.inputs[6])
        x.inputs[7].default_value=lin(h);pr=x.outputs[2]
    toon(n,l,pr);return m
KM=kedi_mat();kme=bpy.data.meshes.new('kedi');ko=yeni('kedi',kme,KM,.013)
kf=bpy.data.objects.new('kafa',None);S.collection.objects.link(kf)
goz=[]
for s in(-1,1):
    gy,gz=s*.128,.012;gx=K.yuzey(gy,gz);e=bpy.data.objects.new('g',None);S.collection.objects.link(e);e.parent=kf;e.location=(gx-.012,gy,gz);e.rotation_euler=(0,0,s*.42);goz.append(e)
    for r,sc,p,m,k in[(.080,(.42,.90,1.05),(0,0,0),isik('2B1D1A'),0),(.071,(.42,.90,1.05),(.009,0,0),isik('A8CF4F'),0),(.055,(.34,.80,1.12),(.0245,0,.002),isik('1B1212'),0),(.019,(.3,1,1),(.0415,-.018,.030),isik('FFFFFF'),0),(.010,(.3,1,1),(.0415,.018,-.028),isik('FFFFFF'),0)]:
        o=kure(r,p,m,k,sc);o.parent=e;o.visible_shadow=False
bx=K.yuzey(0,-.055);o=kure(.026,(bx+.006,0,-.055),isik('E8707A'),.005,(.6,1.25,.8));o.parent=kf
def tel(pts,r,mat,par):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;s=cu.splines.new('POLY');s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*p,1)
    o=bpy.data.objects.new('t',cu);S.collection.objects.link(o);cu.materials.append(mat);o.parent=par;o.visible_shadow=False;return o
KH=isik('4A2A22')
for s in(-1,1):
    pts=[]
    for t in np.linspace(0,1,14): y=s*.062*t;z=-.085-.028*math.sin(t*math.pi*.80);pts.append((K.yuzey(y,z)+.003,y,z))
    tel(pts,.0055,KH,kf)
    for i in range(3):
        y0=s*.085;z0=-.085-.022*i;x0=K.yuzey(y0,z0);tel([(x0-.10*t*t+.03*t,y0+s*.24*t,z0+(.05-.05*i)*t-.03*t*t) for t in np.linspace(0,1,8)],.0035,isik('FFFFFF') if False else KH,kf)
# --- hareket ---
YON=math.radians(-47);YR=K.rot(YON);BAS=np.array([-1.32,1.08,0]);DUR=2.25
sm=lambda a,b,t:(lambda x:x*x*(3-2*x))(min(max((t-a)/(b-a),0),1))
YOLS=float(np.linalg.norm(YP[:2]-(BAS+YR@np.array([.46/.62/.62*2.075,0,0]))[:2]))+.05
ADIM=.46;CEV=.62
def yol(t):
    v=ADIM/CEV/.62
    return v*t if t<DUR-.35 else v*(DUR-.35)+v*.35*(1-(1-min((t-DUR+.35)/.7,1))**2)
def poz(t):
    s=yol(t);T=ADIM/.62;yur=1-sm(DUR-.1,DUR+.3,t);ay=[]
    tb=t-2.30;sic=math.exp(-((tb-.20)/.10)**2)*.10 if tb>0 else 0;urk=sm(0,.10,tb)*(1-sm(.42,.8,tb))
    for i,(x,y,f) in enumerate([(.22,.105,.25),(.22,-.105,.75),(-.38,.115,0),(-.38,-.115,.5)]):
        u=(s/T+f+.12)%1
        if u<.62: fx=.5*ADIM-u*T;z=0
        else: q=(u-.62)/.38;fx=-.5*ADIM+ADIM*(q*q*(3-2*q));z=.11*math.sin(math.pi*q)
        ay.append(np.array([x+fx*yur*.85,y,z*yur+sic]))
    j=(t-3.12)/.46;zp=1 if 0<j<1 else 0;jj=min(max(j,0),1);hv=.36*math.sin(math.pi*jj)+.13*sm(.55,1,jj);ilr=YOLS*jj;com=.09*(sm(2.92,3.08,t)*(1-sm(3.12,3.2,t)));otr=.155*sm(3.56,4.05,t);inis=.07*math.exp(-((t-3.66)/.07)**2)
    for n_,q_ in enumerate(ay): q_[2]+=hv+(.07 if n_<2 else .02)*math.sin(math.pi*jj);q_[0]+=(.10 if n_<2 else -.13)*math.sin(math.pi*jj)+(-.03 if n_<2 else .09)*(otr/.155)
    p=2*math.pi*s/T;b=.014*math.sin(2*p)*yur+.006*math.sin(t*4)*(1-yur)
    gz=.455+b+sic-.03*urk+hv-com-otr-inis;eg=.012+.10*math.cos(math.pi*jj)*zp*math.sin(math.pi*jj)**.5+.03*(otr/.155)+.012*math.sin(2*p+1)*yur
    kam=sm(3.75,4.2,t);yat=sm(2.45,2.65,t)*(1-sm(3.05,3.3,t))
    yaw=.10*math.sin(p)*yur*.5+.10*yat+(-.22)*kam+.35*(1-sm(0,1.2,t))*0;pit=.05*math.sin(2*p+.8)*yur+.26*yat-.10*kam;rol=.17*kam
    kc=np.array([.44-.07*urk,.0,gz+.375+.012*math.sin(2*p+.6)*yur-.03*yat])
    ku=[np.array([-.52,0,gz+.03])];a=2.35+.15*math.sin(t*3)
    for j in range(9):
        w=j/8;a=2.45-1.15*w*(1+.25*urk)+.18*math.sin(t*5.2-w*3);yy=.32*math.sin(t*4.4-w*2.6)*w
        ku.append(ku[-1]+np.array([math.cos(a)*math.cos(yy),math.sin(yy),math.sin(a)*math.cos(yy)])*.092)
    kul=.75*urk+.06*math.sin(t*9)*0
    return dict(ayak=ay,gz=gz,egim=eg,kc=kc,kR=K.rot(yaw,pit,rol),kuyruk=ku,kulak=kul),YR,BAS+YR@np.array([s+ilr,0,0]),urk
def kirp(t):
    k=0
    for m in(.95,4.42): k=max(k,1-min(abs(t-m)/(.085 if m<2 else .16),1))
    return 1-.93*k
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL'
def kare(i):
    t=i/FPS;P,R,L,urk=poz(t);v,f,cz,bz,pe=K.kur(P)
    kme.clear_geometry();kme.from_pydata(v,[],f)
    for a,d in(('cz',cz),('bz',bz),('pe',pe)): x=kme.attributes.get(a) or kme.attributes.new(a,'FLOAT','POINT');x.data.foreach_set('value',d.astype(np.float32))
    kme.shade_smooth();kme.update()
    if len(kme.materials)==0: kme.materials.append(KM);kme.materials.append(KON)
    Mw=np.eye(4);Mw[:3,:3]=R;Mw[:3,3]=L;ko.matrix_world=Matrix(Mw);H=np.eye(4);H[:3,:3]=R@P['kR'];H[:3,3]=L+R@P['kc'];kf.matrix_world=Matrix(H)
    for e in goz: e.scale=(1,1+.08*urk,kirp(t)*(1+.12*urk))
    tb=t-2.30
    if tb<0: yt.scale=(1e-4,)*3
    else:
        z=1+.30*math.exp(-tb*7)*math.cos(tb*22) if tb>.08 else tb/.08*1.2;q=1/math.sqrt(max(z,.05)) if tb>.08 else z;z*=1-.28*math.exp(-((t-3.68)/.08)**2);yt.scale=(q,q,max(z,1e-3))
    for o,a,r,z in puf:
        if 0<=tb<.62: d=.62+.60*(1-(1-tb/.62)**3);b=r*(min(tb/.07,1))*(1-sm(.18,.62,tb));o.scale=(max(b,1e-4),)*3;o.location=(YP[0]+d*math.cos(a),YP[1]+d*math.sin(a),.10+z+.25*tb);o.hide_render=False
        else: o.hide_render=True
    # kamera: yakın başlar, sürekli ve yumuşak hareket eder
    g=sm(1.3,2.9,t);kk=sm(3.0,4.9,t);bas=L*[1,1,0]+R@np.array([.25,0,.60]);hed=bas*(1-.30*g*(1-kk*.55))+np.array([1.0,-1.0,.35])*(.30*g*(1-kk*.55))
    az=math.radians(-66+7*t/5*2);el=math.radians(21+9*g-9*kk);ds=4.45+1.75*g-2.25*kk
    cp=hed+ds*np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)])
    co.location=cp;co.rotation_euler=(Vector(hed)-Vector(cp)).to_track_quat('-Z','Y').to_euler();cam.lens=50;cam.sensor_height=30
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
os.makedirs(OUT,exist_ok=True)
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE'
import time
for i in KARE:
    if os.path.exists(f'{OUT}/k{i:04d}.png') and OLC>=70: continue
    z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
