"""İnsan Robot Korosu ilk kare: kare.py ÇIKTI boy% örnek ağ.npz"""
import sys,os,math
A_=sys.argv[1:];BI=os.path.dirname(os.path.abspath(__file__));sys.argv=['x',A_[0],'[]',A_[1],A_[2]]
exec(open(BI+'/../d2-kaptas/film.py').read().split("# ================= KÖY MEYDANI")[0].replace("os.path.dirname(os.path.abspath(__file__))","'%s/../d2-kaptas'"%BI))
exec("def kamera"+open(BI+'/../d3-karakterler/ciz.py').read().split("def kamera")[1].split("def buhar")[0])
Z=np.load(A_[3]);AG=-.265;so.rotation_euler=(math.radians(48),math.radians(-16),math.radians(-32));sun.angle=.25;sun.energy=3.2
def mk(ad,h,cam=False,kenar='FFFFFF',parla=0.,kg=.55):
    """yumuşak gölgeli boya; cam: z<-0.125 altı saydam (çene ve boyun), sınırda metal şerit"""
    if ad in M: return M[ad]
    m,n,l=nodes(ad);o=n.new('ShaderNodeOutputMaterial');c=lin(h);e=n.new('ShaderNodeEmission');e.inputs[0].default_value=tuple(c[i]*(.42,.40,.52)[i] for i in range(3))+(1,);e.inputs[1].default_value=1+parla;d=n.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=tuple(v*.78 for v in c[:3])+(1,)
    a=n.new('ShaderNodeAddShader');l.new(e.outputs[0],a.inputs[0]);l.new(d.outputs[0],a.inputs[1])
    w=n.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5
    def mat(op,x,y=None):
        q=n.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((x,y)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: l.new(v,q.inputs[i])
        return q.outputs[0]
    ke=n.new('ShaderNodeEmission');ke.inputs[0].default_value=lin(kenar);f=mat('POWER',w.outputs['Facing'],3.2);mx=n.new('ShaderNodeMixShader');l.new(mat('MULTIPLY',f,kg),mx.inputs[0]);l.new(a.outputs[0],mx.inputs[1]);l.new(ke.outputs[0],mx.inputs[2]);son=mx.outputs[0]
    if cam:
        at=n.new('ShaderNodeAttribute');at.attribute_name='ag'
        for es,h2 in((.013,kar(h,.70)),(.0,'7E1636')):
            z2=n.new('ShaderNodeEmission');z2.inputs[0].default_value=lin(h2);y2=n.new('ShaderNodeMixShader');l.new(mat('LESS_THAN',at.outputs['Fac'],es),y2.inputs[0]);l.new(son,y2.inputs[1]);l.new(z2.outputs[0],y2.inputs[2]);son=y2.outputs[0]
        t=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');l.new(t.outputs['Object'],s.inputs[0]);z=mat('ADD',s.outputs[2],.405);pass
        g=n.new('ShaderNodeEmission');g.inputs[0].default_value=tuple(.80*x+.20*y for x,y in zip(c[:3],lin('FFFFFF')))+(1,);tr=n.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=tuple(.80+.20*v for v in c[:3])+(1,);q=n.new('ShaderNodeMixShader');l.new(mat('ADD',.16,mat('MULTIPLY',mat('POWER',w.outputs['Facing'],1.6),.60)),q.inputs[0]);l.new(tr.outputs[0],q.inputs[1]);l.new(g.outputs[0],q.inputs[2])
        b=n.new('ShaderNodeMixShader');l.new(mat('GREATER_THAN',z,0.),b.inputs[0]);l.new(q.outputs[0],b.inputs[1]);l.new(son,b.inputs[2])
        r=n.new('ShaderNodeEmission');r.inputs[0].default_value=lin('FFE9B8');v=n.new('ShaderNodeMixShader');l.new(mat('LESS_THAN',mat('ABSOLUTE',z),.010),v.inputs[0]);l.new(b.outputs[0],v.inputs[1]);l.new(r.outputs[0],v.inputs[2])
        gg=n.new('ShaderNodeNewGeometry');tt=n.new('ShaderNodeBsdfTransparent');u=n.new('ShaderNodeMixShader');l.new(gg.outputs['Backfacing'],u.inputs[0]);l.new(v.outputs[0],u.inputs[1]);l.new(tt.outputs[0],u.inputs[2]);son=u.outputs[0]
    l.new(son,o.inputs[0]);M[ad]=m;return m
def bo(h,**k): return mk('b'+h,h,**k)
def ag(ad,m): me=bpy.data.meshes.new(ad);me.from_pydata(Z[ad+'_v'].tolist(),[],Z[ad+'_f'].tolist());return yeni(ad,me,m,0)
def kalin(P,R_,m):   # değişen kalınlıkta boru
    o=boru(P,1.,m,0)
    for q,r in zip(o.data.splines[0].bezier_points,R_): q.radius=r
    return o
def ic(ac,isk):
    """dişler, dil; cam boğazda dil kökü, soluk borusu, parlak ses telleri"""
    h=.055+.085*ac;T=bo('FF6F96',parla=.25)
    boru([(.118*math.sin(u),-.300+.10*(1-math.cos(u)),-.200+.028*math.sin(u)**2) for u in[-1.1+.22*k for k in range(11)]],.026,bo('FFFFFF',parla=.6),0)
    kure(1,(0,-.215,-.175-h*.84),T,0,(.108,.135,.058));kure(1,(0,-.20,-.175-h*.62),T,0,(.085,.06,.045));boru([(0,-.335,-.175-h*.62),(0,-.25,-.175-h*.42)],.005,bo('D8466F'),0)
    kalin([(0,.03,-.36),(0,.02,-.47)],[.085,.070],T);kalin([(0,.02,-.70),(0,.04,-.95)],[.070,.075],bo('E0567C',parla=.2))
    for z in(-.72,-.765,-.81,-.855): boru([(.080*math.cos(a),.03+.080*math.sin(a),z) for a in[2*math.pi*k/20 for k in range(21)]],.012,bo('FFC2D4',parla=.5),0)
    for k,(x,c,f) in enumerate(((-.062,isk,0),(.0,'FFF6C0',2.1),(.062,isk,4.2))):   # titreşen ışıklı ses telleri
        Q=[(x+.026*math.sin(f+i*1.35)*math.sin(math.pi*i/12),-.075,-.475-.215*i/12) for i in range(13)];boru(Q,.024,mk('cz'+c,c,kenar='FFFFFF',parla=1.,kg=.9),0);boru([(a,b-.024,d) for a,b,d in Q],.007,isik('FFFFFF'),0)
    for z in(-.475,-.695): kure(1,(0,-.03,z),bo('E0567C',parla=.2),0,(.110,.085,.026))
def gozler(iris,bx,bz,kas,ky=0.,en=1.,kadin=0):
    for s in(-1,1):
        x=s*.165;y=-.285;R=.138;kure(R,(x,y,.055),bo('FFFFFF',parla=.8,kg=.0),0,(1,.86,1.06));n_=lambda r,k,m,dx=0,dz=0:kure(r,(x+bx+dx,y-k-.018,.055+bz+dz),m,0,(1,.35,1.05))
        n_(.086,.088,isik(kar(iris,.62)));n_(.076,.094,isik(iris));n_(.050,.106,isik('17101A'));n_(.022,.122,isik('FFFFFF'),-.026,.032);n_(.010,.120,isik('FFFFFF'),.026,-.028)
        boru([(s*.085,-.415,.235+ky),(s*.165,-.418,.262+ky),(s*.255,-.365,.225+ky)],.022 if not kadin else .014,bo(kas),0)
        kure(1,(s*.285,-.300,-.125),bo('FF8C9E',parla=.35,kg=.0),0,(.060,.030,.040))
        if kadin: [boru([(s*(.255+.012*i),-.345+.016*i,.115-.030*i),(s*(.310+.012*i),-.360+.020*i,.155-.038*i)],.0085,bo('2A1420'),0) for i in range(3)]
def kar(h,g): return ''.join('%02X'%int(int(h[i:i+2],16)*g) for i in(0,2,4))
def sac(h,co=(0,-.20,.29),no=(0,-1,-.95),g=1.): o=kure(1,(0,.05,.085),bo(h),0,(.475*g,.455,.455));kes(o,A3(co,o),no);kes(o,A3((0,0,-.25),o),(0,0,-1));return o
def A3(c,o): return tuple(a-b for a,b in zip(c,o.location))
def eller(ad,w,rot,m,s): 
    def f(): ag(ad,m)
    g=grup(f,None,w,rot);g.scale=(s*1.12,1.12,1.12);return g
def kol(P,kum,ten,ad,rot,s,man,r=1.):
    kalin(P,[.165*r,.135*r,.105*r],bo(kum));g=arr(*P[2])+(arr(*P[2])-arr(*P[1]))*.02;boru([tuple(arr(*P[1])*.10+arr(*P[2])*.90),tuple(g)],.118*r,bo(man),0);e=arr(*P[2])+(arr(*P[2])-arr(*P[1]))*.10;eller(ad,tuple(e),rot,mk('t'+ten,ten,kenar='FFF3DC',kg=.5),s)
def kisi(k,ten,isk,iris,gomlek,kollar,bas,kafarot,yel=None,ac=.95,bak_=(0,0),kas='2A1A14',ky=0.,man='FFFFFF',r=1.,kad=0):
    def f():
        ag('g_'+k,bo(gomlek))
        if yel: ag('y_'+k,bo(yel))
        donel([(.20*r,-1.0),(.255*r,-1.02),(.245*r,-.90),(.205*r,-.90)],(0,.125,0),bo(man if yel else gomlek),0)
        for P,ad,rot,s in kollar: kol(P,gomlek,ten,ad,rot,s,man,r)
        def kf():
            o=ag('k_'+k,mk('c'+ten,ten,True,'FFF0D0',kg=.45));V=o.data;V.attributes.new('ag','FLOAT','POINT').data.foreach_set('value',Z['k_'+k+'_a'])
            ic(ac,isk);gozler(iris,*bak_,kas,ky,kadin=kad);bas()
        q=grup(kf,None,(0,0,.38),kafarot,1.68);[setattr(o,'visible_shadow',False) for o in q.children_recursive]
    return f
def kasket():
    sac('5A3320',(0,-.16,.20),(0,-1,-.55));o=kure(1,(0,.05,.36),bo('3F5C9A'),0,(.52,.52,.25));kes(o,A3((0,0,.32),o),(0,0,-1));kure(1,(0,-.40,.335),bo('2F467A'),0,(.34,.20,.034));boru([(.485*math.cos(a),.05+.475*math.sin(a),.325) for a in[2*math.pi*i/30 for i in range(31)]],.030,bo('2F467A'),0);kure(.042,(0,.05,.61),bo('2F467A'),0)
    for s in(-1,1): kalin([(s*.20,-.36,.30),(s*.33,-.30,.24),(s*.40,-.20,.12)],[.02,.05,.02],bo('5A3320'))
def fes():
    sac('6B6470',(0,.02,.20),(0,-1,-.35),1.05);donel(yuvr([(.36,.34),(.375,.36),(.30,.80),(.27,.83),(.0,.835)]),(0,.05,0),bo('E23B42'),0);boru([(0,.05,.84),(.20,-.08,.85),(.36,-.20,.70),(.37,-.22,.56)],.014,bo('2A2430'),0);kalin([(.37,-.22,.58),(.375,-.225,.38)],[.024,.06],bo('2A2430'))
    for s in(-1,1): kalin([(0,-.440,-.125),(s*.10,-.440,-.135),(s*.20,-.385,-.120),(s*.265,-.335,-.060),(s*.235,-.365,-.020)],[.030,.048,.034,.018,.008],bo('5A5460'))
def yuvr(P):
    for _ in range(2):
        Q=[P[0]]
        for a,b in zip(P,P[1:]): Q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        P=Q+[P[-1]]
    return P
def kadin_():
    H='8A3B2A';sac(H,(0,-.22,.33),(0,-1,-1.1),1.04)
    for s in(-1,1):
        kalin([(s*.02,-.36,.40),(s*.22,-.385,.30),(s*.40,-.22,.10)],[.05,.075,.03],bo(H))
        for i,(x,y,z,r) in enumerate(((.46,-.02,-.16,.105),(.49,-.09,-.31,.100),(.49,-.16,-.46,.092),(.46,-.22,-.59,.082))): kure(r,(s*x,y,z),bo(H),0,(1,1,1.05))
        kure(.050,(s*.44,-.245,-.675),bo('FFD23F',parla=.3),0);kalin([(s*.44,-.25,-.70),(s*.435,-.26,-.80)],[.055,.012],bo(H))
    for i in range(6): a=i*math.pi/3;kure(.072,(.36+.085*math.cos(a),-.26,.32+.085*math.sin(a)),bo('FFFFFF',parla=.3),0,(1,.5,1))
    kure(.050,(.36,-.31,.32),bo('FFD23F',parla=.4),0)
def genc():
    H='2E3A66';sac(H,(0,-.18,.30),(0,-1,-.9),1.03)
    for P,R in(([(-.34,-.20,.28),(-.20,-.38,.42),(.06,-.40,.46),(.30,-.30,.33)],[.07,.13,.13,.03]),([(-.20,-.15,.46),(.02,-.26,.60),(.26,-.24,.58),(.36,-.20,.70)],[.10,.14,.11,.015]),([(-.30,-.05,.40),(-.28,-.10,.58),(-.14,-.14,.72)],[.10,.10,.015])): kalin(P,R,bo(H))
# ---- fon
W1,H1=1080,1920;yy,xx=np.mgrid[0:H1,0:W1];g=np.clip(1-np.hypot((xx-W1*.5)/W1,(yy-H1*.34)/H1*1.15)/.78,0,1)[...,None]**1.3;P=np.array([104,58,150.])*(1-g)+np.array([255,164,132.])*g
rs=np.random.default_rng(3);im=Image.fromarray(np.clip(P,0,255).astype('uint8'));b=Image.new('RGB',(W1,H1));d=ImageDraw.Draw(b)
for i in range(34): x,y,r=rs.integers(0,W1),rs.integers(0,1100),rs.integers(16,52);c=[(255,236,170),(255,200,160),(255,240,220)][i%3];d.ellipse((x-r,y-r,x+r,y+r),fill=tuple(int(v*rs.uniform(.15,.42)) for v in c))
from PIL import ImageFilter,ImageChops
b=b.filter(ImageFilter.GaussianBlur(6));k_=np.asarray(b,float);im=Image.fromarray(np.clip(np.asarray(im,float)*(1-k_.max(-1,keepdims=True)/255)+k_*1.1,0,255).astype('uint8'));duzlem(9,16,(0,5,-.4),isres('fon2',im),(math.pi/2,0,0))
exec(open(BI+'/dizilis.py').read())
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False;pass
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False
kamera(*KAM);os.makedirs(A_[0],exist_ok=True);S.render.filepath=A_[0]+'/insan.png';bpy.ops.render.render(write_still=True);print('TAMAM')
