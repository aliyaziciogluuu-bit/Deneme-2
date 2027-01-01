"""Kaptaş: köçek kedi, davul-zurna ve koro. kullanım: film.py ÇIKTI "[kareler]" boy% örnek"""
import sys,os,math,json,pickle,time
BU=os.path.dirname(os.path.abspath(__file__));DD=os.path.join(BU,'..','cizgi3d-deneme');sys.path.insert(0,DD)
src=open(DD+'/sahne.py').read().replace("os.path.dirname(os.path.abspath(__file__))","'%s'"%DD)
src=src.replace("(.50,.47,.60,1)","(.66,.62,.84,1)").replace("(.50,.53,.40,1)","(.35,.37,.18,1)")
exec(src.split("# --- oda ---")[0]);KS=src.split("# --- kedi ---")[1].split("# --- hareket ---")[0]
O=json.load(open(BU+'/olay.json'));V=O['V'];SON=O['son'];NK=int(round(SON*FPS));ON='/tmp/claude-0/s/300773791732/scratchpad/koro/kaptas/';os.makedirs(ON+'ag',exist_ok=True)
sm=lambda a,b,t:(lambda x:x*x*(3-2*x))(min(max((t-a)/(b-a),0),1));arr=lambda *x:np.array(x,float);lerp=lambda a,b,g:a+(b-a)*g
def grup(f,par=None,p=(0,0,0),rot=(0,0,0),s=1):
    b=set(bpy.data.objects);f();e=bpy.data.objects.new('g',None);S.collection.objects.link(e)
    for o in bpy.data.objects:
        if o not in b and o!=e and o.parent is None: o.parent=e
    e.location=p;e.rotation_euler=rot;e.scale=(s,)*3
    if par: e.parent=par
    return e
def gizle(o,g): [setattr(x,'hide_render',g) for x in [o,*o.children_recursive]]
def boru(pts,r,m,k=.008):
    cu=bpy.data.curves.new('b','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=5;cu.use_fill_caps=True;s=cu.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for i,p in enumerate(pts): q=s.bezier_points[i];q.co=p;q.handle_left_type=q.handle_right_type='AUTO'
    o=bpy.data.objects.new('b',cu);S.collection.objects.link(o);cu.materials.append(m)
    if k: cizgi(o,k)
    return o
def kes(o,co,no):   # küreyi düzlemle keser
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no,clear_outer=True);bm.to_mesh(o.data);bm.free();return o
def isres(ad,im):
    yol=ON+ad+str(os.getpid())+'.png';im.save(yol);m,n,l=nodes(ad);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(yol);e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');l.new(t.outputs[0],e.inputs[0]);l.new(e.outputs[0],o.inputs[0]);return m
# ================= KÖY MEYDANI =================
def gece():
    W_,H_=2000,2000;im=Image.new('RGB',(W_,H_));d=ImageDraw.Draw(im);du=[(0,(38,32,92)),(.38,(96,60,140)),(.56,(214,104,128)),(.66,(255,170,110)),(1,(255,190,120))]
    for y in range(H_):
        u=y/H_;j=max(i for i in range(4) if du[i][0]<=u);a,b=du[j],du[j+1];g=(u-a[0])/(b[0]-a[0]);d.line([(0,y),(W_,y)],fill=tuple(int(lerp(p,q,g)) for p,q in zip(a[1],b[1])))
    random.seed(5)
    for _ in range(130): x,y,r=random.randint(0,W_),random.randint(0,800),random.choice([2,3,4]);d.ellipse([x-r,y-r,x+r,y+r],fill='#FFF4D0')
    d.ellipse([1290,330,1470,510],fill='#FFF2C4');d.ellipse([1335,310,1500,480],fill=(62,46,112))
    for c,y0,A,f,p in(('#7D4A86',1180,110,.0042,0),('#5B3A74',1260,80,.0065,1.7)): d.polygon([(0,H_)]+[(x,y0-A*math.sin(x*f+p)-26*math.sin(x*f*3.1)) for x in range(0,W_+20,20)]+[(W_,H_)],fill=c)
    for x,y,w,h in((90,1230,210,150),(370,1205,170,160),(1450,1215,200,160),(1720,1240,210,150),(640,1240,150,120),(1210,1240,150,120)):
        d.rectangle([x,y,x+w,y+h+300],fill='#F0D9B8',outline='#3A2540',width=6);d.polygon([(x-22,y+6),(x+w/2,y-78),(x+w+22,y+6)],fill='#C4513C',outline='#3A2540',width=6)
        for q in(.22,.60): d.rectangle([x+w*q,y+40,x+w*(q+.2),y+88],fill='#FFD45A',outline='#3A2540',width=5)
    for x,y,h in((860,1330,330),(930,1340,400),(1000,1335,350),(1085,1340,300)): d.rectangle([x-7,y-50,x+7,y+40],fill='#6B4630');d.ellipse([x-42,y-h,x+42,y-20],fill='#3F7A55',outline='#3A2540',width=5)
    d.rectangle([0,1400,W_,H_],fill='#6F8F4E');return im
duzlem(11,11,(0,6.5,1.55),isres('gece',gece()),(math.pi/2,0,0))
def toprak():
    im=Image.new('RGB',(1600,1600),'#D9A870');d=ImageDraw.Draw(im);random.seed(8)
    for _ in range(420): x,y,r=random.randint(0,1600),random.randint(0,1600),random.randint(4,16);d.ellipse([x-r,y-r*.6,x+r,y+r*.6],fill=random.choice(['#CC9A60','#E3B680','#C79158']))
    return im
duzlem(16,16,(0,-1.6,0),resim('toprak%d'%os.getpid(),toprak(),1))
# ahşap sahne + kilim
SZ=.62
for i in range(7): kutu((.50,1.5,.10),(-1.53+.51*i,1.35,SZ-.05),duz(['B87B49','C48654','AE7342'][i%3]),.015,.010)
kutu((3.6,.08,SZ-.08),(0,.66,(SZ-.1)/2),duz('8E5A35'),.02)
def kilim():
    im=Image.new('RGB',(1800,280),'#B8322E');d=ImageDraw.Draw(im);d.rectangle([0,0,1800,26],fill='#F2C14E');d.rectangle([0,254,1800,280],fill='#F2C14E')
    for i in range(12):
        x=75+150*i
        for r,c in((100,'#F4E3C6'),(74,'#1F5C7A'),(44,'#F2C14E'),(20,'#B8322E')): d.polygon([(x-r*.72,140),(x,140-r),(x+r*.72,140),(x,140+r)],fill=c)
    return im
duzlem(3.5,.50,(0,.612,.29),resim('kilim%d'%os.getpid(),kilim(),1),(math.pi/2,0,0))
# ampuller ve üçgen flamalar
amp=[]
for x0,x1,y0,z0,sk,q in((-2.6,2.6,.9,3.05,.42,13),(-2.6,2.6,2.0,3.35,.35,11)):
    pt=[(lerp(x0,x1,u),y0,z0-sk*(1-(2*u-1)**2)) for u in np.linspace(0,1,q*2+1)];boru(pt,.008,isik('2B1D1A'),0)
    for i,p in enumerate(pt):
        if i%2: amp.append((kure(.058,(p[0],p[1],p[2]-.065),isik('FFE27A'),.008),i))
        else:
            r,c=.10,['E5484D','3DA5D9','F2B84B','5BB36A'][i//2%4];me=bpy.data.meshes.new('f');me.from_pydata([(-r,0,0),(r,0,0),(0,0,-.20)],[],[(0,1,2)]);f=yeni('f',me,isik(c),0,False);f.location=(p[0],p[1]-.01,p[2])
for x in(-2.45,2.45): boru([(x,.9,0),(x,.9,3.1)],.045,duz('8E5A35'))
kon=[]
random.seed(11)
for i in range(70):
    o=kutu((.045,.006,.028),(0,0,0),isik(random.choice(['FF5D73','FFD60A','4FC3F7','7BE08A','FFFFFF'])),0,0);kon.append((o,random.uniform(-1.9,1.9),random.uniform(-1.6,1.6),random.random(),random.uniform(.16,.30)))
# ================= KEDİLER =================
def yap(renk,cz,bz,goz_r,pe='F2A09A'):
    k=KS.replace("'F29A45'","'%s'"%renk).replace("'C9652A'","'%s'"%cz).replace("'FFF7EA'","'%s'"%bz).replace("'F2A09A'","'%s'"%pe).replace("'A8CF4F'","'%s'"%goz_r)
    exec(k,globals());kf_=kf;yp=lambda y,z,e=.004:(K.yuzey(y,z)+e,y,z)
    kap=[tel([yp(s*.128+.055*q,-.005-.022*(1-q*q),.007) for q in np.linspace(-1,1,10)],.0085,isik('2B1D1A'),kf_) for s in(-1,1)]
    kas=[tel([yp(s*(.075+.10*q),.150-.045*q-.01*math.sin(q*3)) for q in np.linspace(0,1,8)],.0095,isik('4A2A22'),kf_) for s in(-1,1)]
    def agz(): kure(.062,(0,0,0),isik('7A1F2B'),.007,(.55,1,1));kure(.040,(.014,0,-.026),isik('F08A92'),0,(.6,1,.62))
    a=grup(agz,kf_,(K.yuzey(0,-.14)-.006,0,-.150))
    return dict(ko=ko,me=kme,kf=kf_,goz=list(goz),kap=kap,kas=kas,ag=a,KM=KM)
def kasket():
    o=kure(.30,(-.02,0,.165),duz('6B7A8F'),.012,(1.02,1.05,.50));kes(o,(0,0,-.02),(0,0,-1));o.rotation_euler=(0,.06,0)
    o=kure(.17,(.235,0,.165),duz('56657A'),.010,(.85,1.25,.16));o.rotation_euler=(0,.22,0);kure(.026,(-.02,0,.315),duz('56657A'),.006)
def fes():
    donel([(0,0),(.155,0),(.125,.20),(0,.20)],(-.03,0,.215),duz('C4302B'),.011);boru([(-.03,0,.42),(-.06,-.10,.425),(-.07,-.165,.36),(-.07,-.17,.27)],.009,duz('2B1D1A'),0);kure(.024,(-.07,-.17,.25),duz('2B1D1A'),.004,(1,1,1.6))
def duvak():
    o=kure(.37,(-.08,0,-.02),duz('FFFFFF'),.010,(.95,1.12,1.06));kes(o,(.02,0,0),(1,0,0))
    for i,a in enumerate(np.linspace(-1.25,1.25,7)):
        p=(.085,.315*math.sin(a),.02+.285*math.cos(a));c=['FF7FA5','FFFFFF','FFC857'][i%3]
        for q in range(5): kure(.030,(p[0]+.004,p[1]+.032*math.cos(q*1.257),p[2]+.032*math.sin(q*1.257)),duz(c),.005,(.6,1,1))
        kure(.018,(p[0]+.022,p[1],p[2]),duz('F2B84B'),.003)
def papyon(c='D6293A'):
    for s in(-1,1): o=donel([(0,0),(.018,0),(.078,.13),(0,.13)],(0,0,0),duz(c),.008,20);o.rotation_euler=(s*math.pi/2,0,0);o.scale=(.55,1,1)
    kure(.032,(.010,0,0),duz(c),.006)
def yazma():
    im=Image.new('RGB',(800,800),'#D6336C');d=ImageDraw.Draw(im);random.seed(2)
    for i in range(6):
        for j in range(6):
            x,y=70+132*i+(66 if j%2 else 0),66+132*j
            for q in range(5): d.ellipse([x+22*math.cos(q*1.257)-15,y+22*math.sin(q*1.257)-15,x+22*math.cos(q*1.257)+15,y+22*math.sin(q*1.257)+15],fill='#FFF3D6')
            d.ellipse([x-11,y-11,x+11,y+11],fill='#FFC83D')
    o=kure(.345,(-.035,0,-.005),resim('yazma%d'%os.getpid(),im,1),.011,(.90,1.02,.99));me=o.data;uv=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices: x_,y_,z_=me.vertices[me.loops[li].vertex_index].co;uv.data[li].uv=((y_*1.35+.5)%1,(z_*1.35+.5)%1)
    kes(o,(.115,0,0),(1,0,.0));o.visible_shadow=False
    for s in(-1,1): q=kure(.055,(.20,s*.060,-.335),duz('D6336C'),.008,(.6,1.3,.7));q.rotation_euler=(s*.5,0,0)
def zurnac():
    donel([(0,0),(.016,0),(.018,.10),(.030,.12),(.030,.42),(.052,.50),(.105,.60),(.098,.60),(.03,.50),(0,.50)],(0,0,0),duz('9A5B2C'),.008,32);donel([(.031,.13),(.034,.13),(.034,.16),(.031,.16)],(0,0,0),duz('F2C14E'),.004,32);donel([(.103,.585),(.110,.585),(.110,.605),(.103,.605)],(0,0,0),duz('F2C14E'),.004,32)
    for i in range(5): kure(.010,(-.029,0,.19+.045*i),isik('2B1D1A'),0)
def davulc():
    def ic():
        donel([(0,-.19),(.36,-.19),(.36,.19),(0,.19)],(0,0,0),duz('C4302B'),.013,56)
        for z in(-.19,.19): donel([(.345,z-.03),(.378,z-.03),(.378,z+.03),(.345,z+.03)],(0,0,0),duz('F2C14E'),.008,56);donel([(0,z*1.04),(.345,z*1.04)],(0,0,0),duz('FFF3DC'),0,56)
        for i in range(12):
            a=i*math.pi/6;b=a+math.pi/12;boru([(.368*math.cos(a),.368*math.sin(a),-.17),(.368*math.cos(b),.368*math.sin(b),.17)],.009,isik('FFF3DC'),0);a2=a+math.pi/6;boru([(.368*math.cos(a2),.368*math.sin(a2),-.17),(.368*math.cos(b),.368*math.sin(b),.17)],.009,isik('FFF3DC'),0)
    grup(ic,rot=(math.pi/2,0,0))
def tokmakc(): boru([(0,0,-.05),(0,0,.30)],.018,duz('B87B49'));kure(.062,(0,0,.32),duz('F4E3C6'),.009,(1,1,.85))
def cubukc(): boru([(0,0,-.05),(0,0,.34)],.010,duz('E8C79B'),.006)
def kemer(): pass
C=dict(davulcu=yap('F29A45','C9652A','FFF7EA','A8CF4F'),zurnaci=yap('C9A27C','7A5238','FFF4E2','7EC8E8'),gelin=yap('FFFBF4','EBDCCB','FFFFFF','6FB7E8'),kocek=yap('4A4A58','3A3A47','FFFFFF','F2D14B','E59A9A'),teyze=yap('A9AEB8','777E8C','F7F7F7','9CCB5A'))
ksk=grup(kasket,C['davulcu']['kf']);fsg=grup(fes,C['zurnaci']['kf']);dvk=grup(duvak,C['gelin']['kf']);grup(yazma,C['teyze']['kf'])
zn=grup(zurnac,C['zurnaci']['kf'],(K.yuzey(0,-.125)-.02,0,-.135),(0,math.radians(100),0));
pap=grup(papyon);dav=grup(davulc);tok=grup(tokmakc);cub=grup(cubukc)
yan=[]
for s_ in(-1,1): o=kure(.13,(.165,s_*.185,-.115),duz('E8C3A0'),.010,(.8,1,.9));o.parent=C['zurnaci']['kf'];yan.append(o)
hal=[]
for i in range(5): o=donel([(.97,0),(1,.012),(1.03,0),(1,-.012),(.97,0)],(0,0,0),isik('FFFFFF'),0,64);o.rotation_euler=(math.pi/2,0,0);o.visible_shadow=False;hal.append(o)
SABIT={k:[o for o in c['kf'].children_recursive if o.type!='EMPTY' and not any(o==q or q in (o.parent,) for q in c['goz']+[c['ag']]) and o not in c['kap']+c['kas']] for k,c in C.items()}
KSAB=[o for o in C['kocek']['kf'].children_recursive if o.type!='EMPTY' and not any(q==o.parent for q in C['kocek']['goz']+[C['kocek']['ag']]) and o not in C['kocek']['kap']+C['kocek']['kas']]
YR_=dict(davulcu=((-.62,1.12,SZ),-90+12,1.0),zurnaci=((.66,1.15,SZ),-90-34,1.0),gelin=((-.86,-.02,0),-90+12,1.0),teyze=((.86,-.02,0),-90-12,1.0),kocek=((0,-.95,0),-90,1.02))
FZ=dict(davulcu=0,zurnaci=.5,gelin=.25,kocek=.75,teyze=.5)
def poz(ad,f,pa,pb,yaw,pit,uz):
    """f: 2 vuruşluk salınım (0..1); pa/pb: ön pati kalkışı; uz: çığlıkta uzayan boyun"""
    s=math.sin(2*math.pi*f);hp=abs(math.sin(2*math.pi*f));gz=.40+.022*hp;eg=.165+.01*hp;x=.24
    if ad=='davulcu': A=[arr(.50,.43,.40+.16*pb),arr(.50,-.43,.40+.16*pa)]
    elif ad=='zurnaci': A=[arr(.50,.060,.60+.02*pa),arr(.60,-.050,.57+.02*pb)]
    elif ad=='kocek': A=[arr(.30,.50,.66+.10*pa),arr(.30,-.50,.66+.10*pb)]
    elif ad in('gelin','teyze'): ic=-1 if ad=='gelin' else 1;A=[arr(x,.11,0),arr(x,-.11,0)];j=1 if ad=='gelin' else 0;A[j]=arr(x+.20,(.11+.16)*ic,.36+.13*s)
    else: A=[arr(x,.11,0),arr(x,-.11,0)]
    A+=[arr(-.14,.17,0),arr(-.14,-.17,0)];ku=[arr(-.48,0,gz-eg-.06)]
    for j in range(9): w=j/8;a=2.6-1.35*w+.20*math.sin(2*math.pi*f-w*3);yy=.55*math.sin(2*math.pi*f-w*2.4)*w+.5;ku.append(ku[-1]+arr(math.cos(a)*math.cos(yy),math.sin(yy),math.sin(a)*math.cos(yy))*.088)
    return dict(ayak=A,gz=gz,egim=eg,kc=arr(.31+.02*uz,.035*s,gz+eg+.285+.055*uz),kR=K.rot(yaw+.05*s,pit+.05*hp,.10*s),kuyruk=ku,kulak=.05+.5*max(0,-uz)+.10*uz)
def ag(ad,key):
    yol=f'{ON}ag/{ad}_'+'_'.join('%.2f'%q for q in key)+'.pkl'
    if os.path.exists(yol):
        try: return pickle.load(open(yol,'rb'))
        except Exception: pass
    P=poz(ad,*key);r=K.kur(P,.0145);pickle.dump(r,open(yol+str(os.getpid()),'wb'));os.replace(yol+str(os.getpid()),yol);return r
yuv=lambda x,n:round(x*n)/n
def ac(ad,t):   # ağız açıklığı
    for s,d in O.get(ad,[]):
        if s-.03<=t<s+d: u=(t-s)/d;return min(1,max(0,sm(-.1,.22,u)*(1-sm(.78,1,u))))*(.72+.28*min(d/.5,1))
    return 0
def vur(L,t,on=.11,art=.16):   # 1 = yukarıda, 0 = deride
    g=1.
    for s in L:
        q=t-s
        if -on<q<=0: g=min(g,(-q/on)**.7)
        elif 0<q<art: g=min(g,sm(0,art,q))
    return g
# ---- köçek eteği ----
def etek():
    W_,H_=2048,512;im=Image.new('RGB',(W_,H_),'#C4302B');d=ImageDraw.Draw(im);kat=['#C4302B','#F2C14E','#1F6F8B','#F4E3C6','#C4302B'];k2=['#F4E3C6','#C4302B','#F2C14E','#D6336C','#F2C14E'];h=H_/5
    for i in range(5):
        y0=int(i*h);d.rectangle([0,y0,W_,y0+h],fill=kat[i]);n=16+8*i;w=W_/n
        for j in range(n): d.polygon([(j*w,y0+h*.18),((j+1)*w,y0+h*.18),((j+.5)*w,y0+h*.78)],fill=k2[i]);d.ellipse([(j+.5)*w-7,y0+h*.30,(j+.5)*w+7,y0+h*.30+14],fill=kat[i])
        d.rectangle([0,y0+h-9,W_,y0+h],fill='#3A2540')
    v=[];f=[];uv=[];n=96;m=14
    for a in range(n+1):
        for q in range(m+1):
            u=q/m;an=2*math.pi*a/n;rr=.215+.56*u**1.15;z=-.36*u**.85-.022*u*u*math.cos(8*an);rr*=1+.05*u*u*math.sin(8*an);v.append((rr*math.cos(an),rr*math.sin(an),z));uv.append((a/n,1-u))
    for a in range(n):
        for q in range(m): i=a*(m+1)+q;f.append((i,i+1,i+m+2,i+m+1))
    me=bpy.data.meshes.new('etek');me.from_pydata(v,[],f);L_=me.uv_layers.new()
    for l_ in me.loops: L_.data[l_.index].uv=uv[l_.vertex_index]
    yeni('etek',me,resim('etek%d'%os.getpid(),im,1),.014)
    donel([(.19,-.03),(.245,-.03),(.235,.045),(.18,.045)],(0,0,0),duz('F2C14E'),.008)
    for i in range(22): a=2*math.pi*i/22;kure(.020,(.25*math.cos(a),.25*math.sin(a),-.035),duz('FFE27A'),.004)
etk=grup(etek)
def zilc(): donel([(0,0),(.020,.004),(.055,.016),(.055,.022),(0,.014)],(0,0,0),duz('F2C14E'),.006,24);donel([(0,.05),(.020,.046),(.055,.034),(.055,.028),(0,.036)],(0,0,0),duz('FFD75E'),.006,24)
zl=[grup(zilc),grup(zilc)]
kfk=C['kocek']['kf'];spi=[]
for s_ in(-1,1):
    pt=[(K.yuzey(s_*.128,.012)+.045,s_*.128+(.010+.062*q)*math.cos(q*15),.012+(.010+.066*q)*math.sin(q*15)) for q in np.linspace(0,1,46)];spi.append(tel(pt,.0085,isik('2B1D1A'),kfk));o=kure(.085,(K.yuzey(s_*.128,.012)-.012,s_*.128,.012),isik('FFFFFF'),.008,(.55,.95,1.05));o.parent=kfk;spi.append(o)
yld=[]
for i in range(5):
    def y_():
        me=bpy.data.meshes.new('y');me.from_pydata([((.075 if j%2==0 else .032)*math.sin(j*math.pi/5),0,(.075 if j%2==0 else .032)*math.cos(j*math.pi/5)) for j in range(10)],[],[tuple(range(10))]);yeni('y',me,isik('FFD84A'),0,False)
    yld.append(grup(y_))
for o in bpy.data.objects:
    if o.type!='LIGHT': o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False
so.rotation_euler=(math.radians(48),math.radians(-14),math.radians(-22));sun.color=(1,.95,.88)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.lens=50;cam.sensor_height=30
# çekimler: (ölçü başı, baş hedef+az+el+uzaklık, son ...)
DUS=O['dus'];BD=DUS/V
CK=[(0,(0,-.85,.66,-90,8,5.5),(0,-.85,.68,-90,6,4.9)),(2,(.52,.95,1.40,-104,5,4.0),(.50,.95,1.42,-112,6,3.5)),(3,(-.60,.95,1.22,-84,7,4.3),(-.60,.95,1.26,-80,7,3.9)),(4,(0,.0,1.04,-90,8,7.7),(0,.0,1.04,-90,7,7.1)),
 (6,(-.80,-.1,.74,-82,5,4.1),(-.72,-.1,.78,-78,5,3.7)),(7,(.80,-.1,.74,-98,5,4.1),(.72,-.1,.78,-102,5,3.7)),(8,(0,-.6,.84,-90,10,6.0),(0,-.6,.84,-90,7,5.5)),(10,(0,.0,1.12,-90,8,7.3),(0,.0,1.26,-90,6,7.9)),(BD+.22,(0,-.8,.72,-90,7,6.2),(0,-.85,.70,-90,6,4.9))]
def donus(t):
    b=t/V
    if b<2: return 2*math.pi*(b-.125*math.sin(2*math.pi*b))
    if b<8: q=b%2;return 2*math.pi*sm(1.1,1.95,q)+.30*math.sin(2*math.pi*b)*(1-sm(.9,1.1,q))
    if b<10: return 2*math.pi*(b-8-.10*math.sin(2*math.pi*b))
    if b<12.8: q=(min(b,12.6)-10)*V;return 2*math.pi*(q/V+.62*q*q)
    return 0.
def kare(i):
    t=i/FPS;b=t/V;n=max(k for k in range(len(CK)) if CK[k][0]<=b+1e-6);sb=CK[n+1][0] if n+1<len(CK) else SON/V;u=(b-CK[n][0])/(sb-CK[n][0]);g=u*u*(3-2*u);nk=CK[n][0]
    ucus=sm(11.0,12.3,b);td=t-DUS;yukari=sm(11.3,11.8,b)*(1-sm(BD-.25,BD-.02,b));sus=b>=12.15
    hiz=abs(donus(t+.02)-donus(t-.02))/.04/(2*math.pi) if b<BD-.1 else 0;F=min(1,hiz/2.3)
    th=donus(t);zk=.10+3.6*(ucus**2 if b<12.6 else 1)
    if b>12.8: q=min(max((t-(DUS-.45))/.45,0),1);zk=3.7*(1-q*q)+.10
    sq=1-.38*math.exp(-td*9)*math.cos(td*26) if td>=0 else 1.
    sis=sm(2.0,2.7,b)*(b<3)
    for o in yan: o.scale=(max(.05,.55+.75*sis),)*3;o.hide_render=sis<.05
    for ad,c in C.items():
        L,yon,ol=YR_[ad];L=arr(*L);f=yuv((b+(.5 if ad in('teyze','zurnaci') else 0))%1,16)%1;pa=pb=0.;yaw=pit=uz=0.;a=ac(ad,t)
        if ad=='davulcu': pb=yuv(vur(O['davul'],t),4);pa=yuv(vur(O['cubuk'],t,.06,.08),4);pit=.06
        if ad=='zurnaci': pit=-.14 if any(s<=t<s+d for s,d in O['zurna']) else .05
        if ad=='kocek':
            if td<0: pa=pb=yuv(vur(O['zil'],t,.10,.12),4)
            else: f=yuv((t*.55)%1,16)%1;pa=pb=-3.
        elif sus: f=0.
        if ad!='kocek' and b>11:
            hed=arr(0,-.95)-L[:2];yy=math.atan2(hed[1],hed[0])-math.radians(yon);yy=(yy+math.pi)%(2*math.pi)-math.pi;yaw=yuv(max(-.85,min(.85,yy))*sm(11.2,11.7,b),6)
            pit=yuv(-.42*yukari+(.20 if L[2] else .05)*(1-yukari)*sus,8)
        key=(f,pa,pb,yaw,pit,uz);P=poz(ad,*key);v,fa,cz,bz,pe=ag(ad,key);me=c['me'];me.clear_geometry();me.from_pydata(v,[],fa)
        for q,d in(('cz',cz),('bz',bz),('pe',pe)): x=me.attributes.get(q) or me.attributes.new(q,'FLOAT','POINT');x.data.foreach_set('value',d.astype(np.float32))
        me.shade_smooth();me.update()
        if len(me.materials)==0: me.materials.append(c['KM']);me.materials.append(KON)
        R=K.rot(math.radians(yon));Z_=np.eye(3)
        if ad=='kocek':
            L=L+arr(0,0,zk+(.05*abs(math.sin(2*math.pi*b)) if b<10 else 0));R=K.rot(math.radians(yon)+th)@(K.rot(0,0,.10*math.sin(td*5)*min(1,td*2)) if td>0 else np.eye(3));Z_=np.diag([1/math.sqrt(max(sq,.3)),1/math.sqrt(max(sq,.3)),sq]);KR,KL=Z_@R,L
        elif not sus and ad!='davulcu': L=L+arr(0,0,.045*abs(math.sin(2*math.pi*b)))
        if ad in('gelin','teyze') and 0<=td<.35: L=L+arr(0,0,.22*math.sin(math.pi*td/.35))
        R=Z_@R;M=np.eye(4);M[:3,:3]=R*ol;M[:3,3]=L;c['ko'].matrix_world=Matrix(M);H=np.eye(4);H[:3,:3]=R@P['kR']*ol;H[:3,3]=L+R@P['kc']*ol;c['kf'].matrix_world=Matrix(H)
        bl=(t+FZ[ad]*3)%2.7;kp=abs(bl-1.5)<.07 and not sus;sas=ad!='kocek' and b>11.3
        if ad in('gelin','teyze') and a>.85 and nk in(6,7): kp=True
        if ad=='kocek' and 8<=b<10: kp=True
        if ad=='kocek' and td>=0: kp=True
        for e in c['goz']: gizle(e,kp);q=1.14 if sas else 1+.34*sis if ad=='zurnaci' else 1;e.scale=(1+.25*(q-1),q,q)
        for o in c['kap']: o.hide_render=not kp or (ad=='kocek' and td>=0)
        for o in c['kas']: o.hide_render=not(sas and td<0)
        gizle(c['ag'],a<.06);c['ag'].scale=(1,.55+.55*a,max(.15,1.25*a))
        if sas and a<.06 and yukari>.3: gizle(c['ag'],False);c['ag'].scale=(1,.55,.45)
        if ad=='davulcu':
            dav.location=L+R@arr(.56,0,.33)*ol;dav.rotation_euler=(0,0,math.radians(yon));q1=1-pb;q2=1-pa
            for e,j,q,yn_ in((tok,1,q1,1),(cub,0,q2,-1)): p=P['ayak'][j]+arr(.05,0,.07);e.location=L+R@p*ol;e.rotation_euler=(Matrix.Rotation(math.radians(yon),3,'Z')@Matrix.Rotation(.20,3,'Y')@Matrix.Rotation(yn_*(-.45+1.95*q),3,'X').to_3x3()).to_euler()
        if ad=='kocek':
            mw=lambda Q,p:Matrix([[*Q[k],p[k]] for k in range(3)]+[[0,0,0,1]])
            pap.matrix_world=mw(R*1.15,L+R@(P['kc']+arr(.10,0,-.335)))
            # etek: dönünce açılır; düşünce tersine döner, sonra iner
            ters=(1-sm(.66,.80,td)) if td>=0 else sm(DUS-.45,DUS-.25,t);dz=(1-.80*F)*(1-ters)-2.45*ters;dr=(1+.28*F)*(1-ters)+1.05*ters
            etk.matrix_world=mw(R@np.diag([dr,dr,dz if abs(dz)>.05 else .05]),L+R@arr(-.03+.27*ters,0,.47-.05*ters))
            for j in(0,1): zl[j].matrix_world=mw(R@K.rot(0,.3,0),L+R@(P['ayak'][j]+arr(.05,0,.115)));
            for o in spi: o.hide_render=td<0
            for i_,y in enumerate(yld): w=td*4+i_*2*math.pi/5;gizle(y,td<.78);y.location=L+R@(P['kc'])+arr(.44*math.cos(w),.44*math.sin(w),.42+.03*math.sin(w*2))
    for o in hal: o.hide_render=True
    yok=nk in(2,3,6,7)
    for o in(etk,pap,*zl): gizle(o,yok)
    C['kocek']['ko'].hide_render=yok
    if yok: gizle(kfk,True)
    else:
        for o in KSAB: o.hide_render=False
    for o,j in amp: o.data.materials[0]=isik('FFE27A' if (int(b*4)+j//2)%2 or sus else 'FF9E4A')
    for o,x,y,fz,h in kon: z=((fz-t*h*.55)%1)*3.6;o.location=(x+.10*math.sin(t*2+fz*9),y,z);o.rotation_euler=(t*5+fz*9,t*3+fz*20,fz*6);o.hide_render=z<.02 or b<8
    k0,k1=CK[n][1:];k=[lerp(x,y,g) for x,y in zip(k0,k1)];hd=arr(*k[:3]);vr=0.
    for s in O['davul']:
        if 0<=t-s<.15 and nk in(0,4,8,10): vr=.022*math.exp(-(t-s)*22)
    if 0<=td<.4: hd=hd+arr(0,0,.07*math.exp(-td*9)*math.cos(td*40))
    az,e_=math.radians(k[3]),math.radians(k[4]);cd=arr(math.cos(az)*math.cos(e_),math.sin(az)*math.cos(e_),math.sin(e_));cp=hd+(k[5]*(1-vr))*cd;co.location=cp;co.rotation_euler=(Vector(hd)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
os.makedirs(OUT,exist_ok=True);KARE=[i for i in KARE if i<NK]
for i in KARE:
    if os.path.exists(f'{OUT}/k{i:04d}.png'): continue
    z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
