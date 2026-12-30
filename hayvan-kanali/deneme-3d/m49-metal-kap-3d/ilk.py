"""m49 ilk kare: dili buz tutmuş metal kaba yapışan yavru. kullanım: ilk.py ÇIKTI boy% örnek"""
import sys,os,math
BU9=os.path.dirname(os.path.abspath(__file__));M8=os.path.join(BU9,'..','m48-ususen-yavru-3d')
CIK,BOY,ORN=sys.argv[1:4];AY=eval(os.environ.get('AY','{}'))
os.environ['DENE']='1';sys.argv=[sys.argv[0],os.path.dirname(CIK),'[0]',BOY,ORN]
kod=open(M8+'/film.py').read().replace("BU=os.path.dirname(os.path.abspath(__file__))","BU=M8").replace('for y_,x_,r_ in((.0,.33,.15),(.17,.27,.13),(-.17,.27,.13))','for y_,x_,r_ in()').replace("exec(open(BU+'/kurgu.py').read())","exec(open(BU+'/kurgu.py').read().replace('bpy.ops.render.render(write_still=True)','pass'))")
exec(kod)
def serit(pts,yan,w,k,mat,dis):   # yassı dil: orta çizgi boyunca elips kesit
    V=[];F=[];n=12;pts=[np.array(p,float) for p in pts];N=len(pts)
    for i,p in enumerate(pts):
        T=pts[min(i+1,N-1)]-pts[max(i-1,0)];T/=np.linalg.norm(T);y=yan-T*np.dot(yan,T);y/=np.linalg.norm(y);u=np.cross(T,y);q=i/(N-1);ww=w(q)
        for j in range(n): a=2*math.pi*j/n;V.append(tuple(p+y*math.cos(a)*ww+u*math.sin(a)*k))
    for i in range(N-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    F+=[tuple(range(n))[::-1],tuple(range((N-1)*n,N*n))]
    me=bpy.data.meshes.new('dl');me.from_pydata(V,[],F);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);me.shade_smooth();return yeni('dl',me,mat,dis)
kare(0)
A=dict(don=.65,on=.92,kd=(-.02,0,-.03),pit=.12,yaw=-.72,rol=.16,h=.45,ds=3.55,hz=.24,ho=.60,w0=.056,w1=.115,agz=1.25,kz=.10,yo=.14,yz=0.,ux=.08,cz=.05,uz=-.015);A.update(AY)
yon=YON+A['don'];yer=np.array([0,0,.05]);P=poz(0,h=A['h'],tit=1.,kulak=.95,yaw=A['yaw'],pit=A['pit'],rol=A['rol'],kd=A['kd'])
ag_yaz(kme,P,KM);R=koy(ko,kf,P,yer,yon);M_=np.eye(4);M_[:3,:3]=R;M_[:3,3]=yer+R@np.array([0,0,P['gz']]);gv.matrix_world=Matrix(M_)
gizle(topak,True)
for o in puf: o[0].hide_render=True
gizle(ag,False);ag.scale=(1,A['agz'],A['agz'])
# kap
b=set(bpy.data.objects);G=duz('B9C4D0');rk=.24;hk=.17
donel([(0,0),(rk+.03,0),(rk+.045,.025),(rk-.01,.10),(rk,hk),(rk+.035,hk+.012),(rk+.035,hk+.035),(rk-.02,hk+.035),(rk-.03,hk-.02),(0,hk-.02)],(0,0,0),G,.013,64)
donel([(0,hk-.012),(rk-.028,hk-.012)],(0,0,0),isik('D6F1FF'),0,48)
for a,w in((-1.15,.05),(-.95,.025)): pass
donel([(rk+.034,.028),(rk+.004,.085),(rk-.004,.10)],(0,0,0),isik('8D9AAA'),0,64)
random.seed(3)
for a,L_ in((-2.9,.07),(-2.45,.11),(-2.2,.06),(-1.75,.10),(-1.45,.05),(-1.0,.12),(-.72,.06),(-.2,.09)): donel([(0,0),(.020,0),(.014,-L_*.45),(0,-L_)],((rk+.03)*math.cos(a),(rk+.03)*math.sin(a),hk+.012),isik('F2FBFF'),.004,12)   # buz sarkıtı
for i in range(9): a=random.uniform(0,6.28);r=random.uniform(.03,rk-.07);kutu((random.uniform(.05,.09),.008,.004),(r*math.cos(a),r*math.sin(a),hk-.009),isik('FFFFFF'),0,0).rotation_euler=(0,0,a)
kap=bos('kap',topla(b));kp=yer+R@np.array([A['on'],0,0]);kap.location=(kp[0],kp[1],A['kz'])
# dil: ağızdan kabın yakın kenarına, gerilmiş
agz=yer+R@(P['kc']+P['kR']@np.array([K.yuzey(0,-.14)-.02,0,-.145]))
uc=np.array([kp[0],kp[1],A['kz']+hk+.052])+R@np.array([-(rk-.01),0,0]);uc2=uc+R@np.array([A['ux'],0,A['uz']]);yn_=R@np.array([0,1.,0])
_c=uc+(agz-uc)*.12+np.array([0,0,A['cz']]);pts=[(1-q)**2*agz+2*q*(1-q)*_c+q*q*uc2 for q in np.linspace(0,1,30)]
serit(pts,yn_,lambda q:A['w0']+(A['w1']-A['w0'])*q**1.3 if q<.82 else (A['w1']*.82**0*math.sqrt(max(0.02,1-((q-.82)/.185)**2))),.014,isik('F58C98'),.010)
serit([p+np.array([0,0,.016])+cd0*.004 for p in pts[2:22]],yn_,lambda q:.007,.003,isik('D9606F'),0)
for sg in(-1,1):   # yapışma yerinde buz: dilin iki yanını saran beyaz kırağı
    for i,(x,r) in enumerate(((-.055,.030),(-.015,.042),(.035,.036),(.075,.024))): p=uc+R@np.array([x,sg*(.118-.006*i),.004]);kure(r,tuple(p),isik('FFFFFF') if i%2 else isik('E4F6FF'),.007 if i==9 else 0,(1,1,.75))
yas[1].scale=(.7,1.3,1.6);bpy.context.view_layer.update();_m=yas[1].matrix_world.copy();_m.translation=Vector(np.array(_m.translation)+cd0*A['yo']+np.array([0,0,A['yz']]));yas[1].matrix_world=_m   # iri gözyaşı
# titreşim/çekme çizgileri
# kamera
hd=yer+R@np.array([A['ho'],0,A['hz']]);cp=hd+A['ds']*cd0;co.location=cp;co.rotation_euler=(Vector(hd)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
for o in bpy.data.objects:
    if o.type!='LIGHT': o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
S.render.filepath=CIK;bpy.ops.render.render(write_still=True)
