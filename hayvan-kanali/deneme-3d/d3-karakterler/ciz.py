"""Karakter denemeleri. kullanım: ciz.py ÇIKTI.png cay|uzayli|nine boy% örnek"""
import sys,os,math
BU=os.path.dirname(os.path.abspath(__file__));DD=os.path.join(BU,'..','cizgi3d-deneme');sys.path.insert(0,DD)
CIK,NE,BOY,ORN_=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);sys.argv=['x','/tmp','[]',str(BOY),str(ORN_)]
src=open(DD+'/sahne.py').read().replace("os.path.dirname(os.path.abspath(__file__))","'%s'"%DD).replace("(.50,.47,.60,1)","(.68,.62,.80,1)").replace("(.50,.53,.40,1)","(.33,.37,.22,1)")
exec(src.split("# --- oda ---")[0]);ON='/tmp/claude-0/s/300773791732/scratchpad/koro/'
arr=lambda *x:np.array(x,float)
def grup(f,p=(0,0,0),rot=(0,0,0),s=1,par=None):
    b=set(bpy.data.objects);f();e=bpy.data.objects.new('g',None);S.collection.objects.link(e)
    for o in bpy.data.objects:
        if o not in b and o!=e and o.parent is None: o.parent=e
    e.location=p;e.rotation_euler=rot;e.scale=(s,)*3 if not isinstance(s,tuple) else s;e.parent=par;return e
def boru(pts,r,m,k=.010,uc=None):
    cu=bpy.data.curves.new('b','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=6;cu.use_fill_caps=True;s=cu.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for i,p in enumerate(pts): q=s.bezier_points[i];q.co=p;q.handle_left_type=q.handle_right_type='AUTO';q.radius=1 if uc is None else 1+(uc-1)*i/(len(pts)-1)
    o=bpy.data.objects.new('b',cu);S.collection.objects.link(o);cu.materials.append(m)
    if k: cizgi(o,k)
    return o
def kes(o,co,no):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no,clear_outer=True);bm.to_mesh(o.data);bm.free();return o
def resm(ad,im,isikli=False):
    if not isikli: return resim('krk_%s_%d'%(ad,os.getpid()),im,1)
    yol=ON+ad+str(os.getpid())+'.png';im.save(yol);m,n,l=nodes(ad);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(yol);e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');l.new(t.outputs[0],e.inputs[0]);l.new(e.outputs[0],o.inputs[0]);return m
KO='2B1D1A'
def goz(x,y,z,r,iris='6B4226',kapak=0,bak=(0,0),don=0.):
    """öne (-y) bakan göz; kapak 0..1 üst göz kapağı"""
    def f():
        for a,c,dy,dx,dz in((1.10,KO,0,0,0),(1.,'FFFFFF',-.08*r,0,0),(.66,iris,-.21*r,bak[0]*r,bak[1]*r),(.42,'160E0E',-.33*r,bak[0]*r,bak[1]*r),(.17,'FFFFFF',-.45*r,bak[0]*r-.20*r,bak[1]*r+.24*r),(.09,'FFFFFF',-.45*r,bak[0]*r+.20*r,bak[1]*r-.20*r)):
            o=kure(r*a,(dx,dy,dz),isik(c),0,(.90,.30,1.06));o.visible_shadow=False
    g=grup(f,(x,y,z),(0,0,don));return g
def kas(x,y,z,w,eg,c=KO,r=.011,kav=.02): return boru([(x-w,y,z-eg),(x,y-.01,z+kav),(x+w,y,z+eg)],r,isik(c),0)
def agiz(y,z,w,tip='gul',c='7A1F2B',x=0):
    if tip=='gul': return boru([(x-w,y+.01,z+.35*w),(x-.5*w,y-.005,z-.05*w),(x,y-.01,z-.20*w),(x+.5*w,y-.005,z-.05*w),(x+w,y+.01,z+.35*w)],.0095,isik(KO),0)
    if tip=='ters': return boru([(x-w,y+.01,z-.3*w),(x,y-.01,z+.15*w),(x+w,y+.01,z-.3*w)],.0095,isik(KO),0)
    def f():
        o=kure(w,(0,0,0),isik(c),.008,(1,.35,.95));kes(o,(0,0,.18*w),(0,0,1));q=kure(w*.62,(0,-.10*w,-.50*w),isik('F08A92'),0,(1,.35,.62));d=kutu((w*1.15,.02,w*.2),(0,-.30*w,.07*w),isik('FFFFFF'),.008,0)
    return grup(f,(x,y,z))
def yanak(x,y,z,r,c='FF9AA0'): o=kure(r,(x,y,z),isik(c),0,(1,.25,.62));o.visible_shadow=False;return o
def kol(pts,r,m,el,re,k=.009): boru(pts,r,m,k);kure(re,pts[-1],el,k)
def kamera(h,az,el,d):
    cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.lens=50;cam.sensor_height=30;a,e=math.radians(az),math.radians(el);h=arr(*h);cp=h+d*arr(math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e));co.location=cp;co.rotation_euler=(Vector(h)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
def buhar(x,y,z,s=1): boru([(x,y,z),(x+.05*s,y,z+.10*s),(x-.05*s,y,z+.21*s),(x+.03*s,y,z+.33*s)],.014*s,isik('FFFFFF'),0,.25)
so.rotation_euler=(math.radians(50),math.radians(-14),math.radians(-24));sun.color=(1,.96,.90)
# =================================================================== ÇAY TAKIMI
def cay():
    im=Image.new('RGB',(1600,1600),'#F6D9A8');d=ImageDraw.Draw(im)
    for x in range(0,1600,160):
        for y in range(0,1600,160): d.ellipse([x+66,y+66,x+94,y+94],fill='#EFC88C');d.ellipse([x+146,y+146,x+174,y+174],fill='#EFC88C')
    d.rectangle([430,330,1170,1010],fill='#8A5A35');d.rectangle([460,360,1140,980],fill='#9ED9F2')
    d.ellipse([930,410,1060,540],fill='#FFF0B0')
    d.polygon([(460,980),(460,800),(640,690),(800,800),(960,670),(1140,790),(1140,980)],fill='#7FB36A')
    d.rectangle([786,360,814,980],fill='#8A5A35');d.rectangle([460,656,1140,682],fill='#8A5A35')
    for s in(0,1):
        for i in range(7): x=(400+i*46) if s==0 else (1200-i*46);L=1020-i*i*13;d.rectangle([x-25,300,x+25,L],fill=['#E4574F','#FFF3E0'][i%2]);d.ellipse([x-25,L-25,x+25,L+25],fill=['#E4574F','#FFF3E0'][i%2])
    d.rectangle([370,280,1230,318],fill='#6B4630');duzlem(5.2,5.2,(0,2.2,1.35),resm('mutfak',im,True),(math.pi/2,0,0))
    im=Image.new('RGB',(1600,1600),'#FFF7EA');d=ImageDraw.Draw(im);b=100
    for i in range(16):
        for j in range(16):
            c=['#FFF7EA','#F2A29B','#F2A29B','#D9463F'][(i%2)+(j%2)];d.rectangle([i*b,j*b,i*b+b,j*b+b],fill=c)
    duzlem(5.2,5.2,(0,-.65,0),resm('ortu',im))
    # --- çaydanlık dede ---
    R=duz('D6402F');KR=duz('F6EBDD');AL=duz('F2C14E')
    def dede():
        donel([(0,0),(.34,0),(.47,.06),(.53,.20),(.50,.36),(.38,.48),(.34,.50),(0,.50)],(0,0,0),R,.016,64);donel([(.335,.49),(.375,.49),(.375,.53),(.335,.53)],(0,0,0),AL,.008,64)
        donel([(0,.52),(.27,.52),(.36,.58),(.385,.70),(.35,.82),(.25,.89),(0,.89)],(0,0,0),KR,.014,64);donel([(0,.885),(.24,.885),(.20,.94),(.08,.975),(0,.98)],(0,0,0),R,.012,48);kure(.050,(0,0,1.02),AL,.009)
        for a in range(9): t=2*math.pi*a/9+.17;kure(.030,(.385*math.cos(t),.385*math.sin(t),.70),duz('D6402F'),0,(.6,.6,1))
        boru([(.42,-.05,.20),(.62,-.06,.28),(.68,-.06,.46),(.80,-.07,.54)],.070,R,.014,.55);boru([(-.44,0,.34),(-.68,0,.36),(-.70,0,.12),(-.47,0,.12)],.036,duz('3A2A28'),.012)
        boru([(-.35,0,.80),(-.56,0,.84),(-.58,0,.62),(-.37,0,.62)],.026,duz('3A2A28'),.010)
        for s in(-1,1): goz(s*.155,-.475,.315,.098,'7A4A2A',bak=(.16,-.20),don=s*.22);kas(s*.16,-.53,.45,.085,-s*.030,'F4F1EC',.026,.018)
        for s in(-1,1): boru([(s*.01,-.56,.20),(s*.10,-.565,.185),(s*.19,-.53,.15),(s*.265,-.485,.19)],.038,duz('F4F1EC'),.009,.35)
        o=kure(.050,(0,-.565,.235),duz('B93226'),.008,(1.1,.8,.85));agiz(-.555,.115,.050,'ac')
    [kutu((.05,.95,.05),(x_,.42,.16),duz('3A2A28'),.01,.008) for x_ in(-.78,-.52,-.26)];donel([(0,0),(.46,0),(.46,.12),(0,.12)],(-.52,.42,0),duz('8C96A6'),.013,48);grup(dede,(-.52,.42,.185),(0,0,.16),1.08);buhar(.42,.34,.78,1.1)
    # --- ince belli ---
    def ince():
        donel([(0,0),(.20,.0),(.31,.035),(.33,.055),(.20,.030),(0,.030)],(0,0,0),duz('FFFFFF'),.010,64);donel([(.285,.0325),(.315,.045),(.318,.052),(.285,.040)],(0,0,0),duz('D6402F'),0,64)
        pr=[(0,.04),(.115,.04),(.155,.07),(.172,.15),(.160,.24),(.132,.33),(.128,.38),(.150,.47),(.178,.56)]
        donel(pr[:-1]+[(.158,.50),(0,.50)],(0,0,0),duz('B3261A'),.013,64);donel([(.150,.47),(.178,.56),(.184,.60),(.170,.60),(.155,.50)],(0,0,0),duz('E6F4F8'),.010,64);donel([(0,.505),(.158,.505)],(0,0,0),isik('E0604A'),0,64);donel([(.130,.372),(.139,.376),(.130,.382)],(0,0,0),duz('F2C14E'),.006,64)
        for s in(-1,1):
            goz(s*.066,-.150,.185,.052,'3E8E7E',bak=(-.25,.05),don=s*.3);
            for j in range(3): boru([(s*(.098+.006*j),-.145,.215-.012*j),(s*(.130+.008*j),-.160,.243-.020*j)],.0055,isik(KO),0)
            kas(s*.068,-.150,.268,.032,s*.006,KO,.0065,.010);yanak(s*.112,-.140,.125,.024)
        boru([(-.030,-.172,.112),(-.012,-.178,.120),(0,-.178,.115),(.012,-.178,.120),(.030,-.172,.112)],.011,isik('FF5A6E'),0);boru([(-.022,-.174,.106),(0,-.179,.097),(.022,-.174,.106)],.011,isik('FF5A6E'),0)
        for s,p in((-1,[(-.16,-.02,.20),(-.26,-.06,.16),(-.19,-.13,.11)]),(1,[(.16,-.02,.22),(.27,-.05,.28),(.25,-.08,.40)])): kol(p,.014,duz('B3261A'),duz('FFFFFF'),.030,.007)
    grup(ince,(.56,-.02,0),(0,0,-.16),1.45);buhar(.50,-.02,.93,.62)
    # --- kaşık abla ---
    def kasik():
        g=duz('D5DCE4');boru([(0,0,.02),(0,0,.25),(0,0,.44)],.022,g,.010);o=kure(.13,(0,0,.57),g,.012,(.92,.42,1.28));o=kure(.105,(0,-.030,.57),duz('EEF3F7'),0,(.92,.32,1.25))
        for s in(-1,1): goz(s*.046,-.060,.60,.040,'8A5FBF',bak=(-.35,-.05),don=s*.2);kas(s*.048,-.085,.665,.028,-s*.008,KO,.006,.008);yanak(s*.074,-.058,.545,.018)
        agiz(-.068,.515,.026,'ac');o=kure(.118,(0,.012,.60),duz('7B4FB0'),.009,(1.05,.50,1.22));kes(o,(0,-.012,0),(0,-1,0))
        for s in(-1,1): q=kure(.030,(s*.030,-.045,.408),duz('7B4FB0'),.006,(1.2,.6,.8));q.rotation_euler=(0,s*.5,0)
        kol([(-.02,0,.33),(-.11,-.05,.37),(-.075,-.09,.49)],.012,g,duz('FFFFFF'),.026,.007);kol([(.02,0,.33),(.10,-.04,.28),(.04,-.07,.24)],.012,g,duz('FFFFFF'),.026,.007)
    grup(kasik,(.90,.34,0),(0,.06,-.20),1.5)
    # --- şeker ---
    def seker():
        W_=duz('FFFFFF');kutu((.34,.30,.32),(0,0,.25),W_,.045,.013);random.seed(3)
        for _ in range(26): x,z=random.uniform(-.14,.14),random.uniform(.13,.38);q=kure(.006,(x,-.151,z),isik('DCE6F2'),0)
        for s in(-1,1): goz(s*.074,-.150,.275,.060,'5A3A22',bak=(0,.10));kas(s*.078,-.160,.362,.030,-s*.012,KO,.0075,.006);yanak(s*.128,-.148,.205,.028);boru([(s*.07,0,.09),(s*.07,-.005,.02)],.020,W_,.008);kure(.036,(s*.075,-.025,.022),duz('E4574F'),.008,(1,1.35,.7))
        agiz(-.155,.178,.040,'ac');kol([(-.17,-.02,.22),(-.245,-.04,.30),(-.235,-.06,.41)],.018,W_,W_,.034,.008);kol([(.17,-.02,.22),(.24,-.06,.16),(.19,-.12,.12)],.018,W_,W_,.034,.008)
    grup(seker,(.06,-.80,0),(0,0,-.03),1.2);grup(lambda:kutu((.30,.27,.27),(0,0,.135),duz('FFFFFF'),.04,.012),(-.78,-.55,0),(0,0,.4),.62);grup(lambda:kutu((.30,.27,.27),(0,0,.135),duz('FFFFFF'),.04,.012),(-.58,-.75,0),(0,0,-.3),.62)
    kamera((.03,0,.66),-90,10,6.25)
# =================================================================== UZAYLI
def koygunduz():
    im=Image.new('RGB',(2000,2000));d=ImageDraw.Draw(im)
    for y in range(2000): g=min(1,y/1250);d.line([(0,y),(2000,y)],fill=(int(96+120*g),int(186+50*g),int(236+10*g)))
    for x,y,r in((430,420,80),(520,390,105),(630,430,80),(1380,560,70),(1470,530,95),(1570,565,70),(980,300,55),(1050,285,70),(1120,305,50)): d.ellipse([x-r*1.3,y-r*.8,x+r*1.3,y+r*.8],fill='#FFFFFF')
    for c,y0,A,f,p in(('#8CC29A',1120,90,.0040,0),('#6FB070',1210,70,.0062,1.6),('#5C9E58',1290,40,.009,.5)): d.polygon([(0,2000)]+[(x,y0-A*math.sin(x*f+p)) for x in range(0,2020,20)]+[(2000,2000)],fill=c)
    for x,y,w,h in((560,1170,150,110),(790,1200,120,90),(1290,1160,150,115),(1480,1210,120,90)):
        d.rectangle([x,y,x+w,y+h],fill='#F7E6CB',outline='#4A3326',width=5);d.polygon([(x-18,y+4),(x+w/2,y-62),(x+w+18,y+4)],fill='#D2583F',outline='#4A3326',width=5)
        for q in(.2,.6): d.rectangle([x+w*q,y+30,x+w*(q+.2),y+66],fill='#7FC1E0',outline='#4A3326',width=4)
    duzlem(9,9,(0,5.5,1.2),resm('gun',im,True),(math.pi/2,0,0))
    im=Image.new('RGB',(1600,1600),'#86BF5E');d=ImageDraw.Draw(im);random.seed(4)
    for _ in range(900): x,y=random.randint(0,1600),random.randint(0,1600);d.line([x,y,x+random.randint(-5,5),y-random.randint(8,18)],fill=random.choice(['#74AE4E','#97CC6E']),width=4)
    duzlem(12,11,(0,0,0),resm('cim',im))
def cicek(x,y,c):
    boru([(x,y,0),(x+.01,y,.13)],.008,duz('4C8B4C'),0)
    for i in range(5): kure(.026,(x+.01+.032*math.cos(i*1.257),y-.01,.14+.032*math.sin(i*1.257)),duz(c),.005,(1,.6,1))
    kure(.018,(x+.01,y-.028,.14),duz('F2C14E'),0)
def uzayli():
    koygunduz();T=duz('5FD6C2');T2=duz('8FEADB')
    def zirt():
        o=kure(.44,(0,0,1.02),T,.016,(1.10,.92,.98));kure(.20,(0,-.02,.46),T,.014,(1.05,.9,1.25))
        for s in(-1,1):
            goz(s*.175,-.345,1.02,.150,'2F3E9E',bak=(-.10*s,-.02),don=s*.34);yanak(s*.315,-.290,.83,.060,'FF9FB8');kas(s*.19,-.385,1.235,.060,-s*.018,'2C7F74',.013,.016)
            boru([(s*.16,0,1.40),(s*.22,-.01,1.58),(s*.34*(1 if s>0 else .8),-.03,1.70-.05*(s>0))],.020,T,.010,.7);kure(.062,(s*.35*(1 if s>0 else .8),-.03,1.73-.05*(s>0)),isik('FFE27A'),.010)
            o=kure(.095,(s*.47,0,1.03),T,.011,(.9,.6,1.2));boru([(s*.10,0,.30),(s*.12,-.01,.08)],.058,T,.012);kure(.088,(s*.125,-.05,.055),duz('3A3F55'),.011,(1,1.4,.68))
            p=kure(.040,(s*.30,-.325,1.24),T2,0,(1,.3,.8))
        agiz(-.405,.775,.072,'ac')
        # köylü yeleği, kuşak
        o=donel([(.215,.27),(.245,.36),(.235,.52),(.175,.66),(.16,.66),(.22,.52),(.225,.36),(.20,.27)],(0,-.01,0),duz('6B4A33'),.011,48);kes(o,(0,-.155,0),(0,-1,0));donel([(.185,.27),(.222,.27),(.222,.35),(.185,.35)],(0,-.015,0),duz('D6402F'),.009,48)
        kol([(.19,-.02,.56),(.36,-.10,.50),(.40,-.24,.60)],.046,T,T,.062,.011);kol([(-.19,-.02,.56),(-.38,-.06,.62),(-.47,-.14,.82)],.046,T,T,.062,.011)
        for a in(-.5,0,.5): kure(.026,(-.47+.06*math.sin(a),-.15,.885+.02*math.cos(a)),T,.008,(.8,.8,1.5))
        def cb():
            donel([(0,0),(.055,0),(.085,.012),(.088,.02),(0,.014)],(0,0,0),duz('FFFFFF'),.006,40);donel([(0,.02),(.040,.02),(.052,.05),(.040,.095),(.050,.13),(0,.13)],(0,0,0),duz('B3261A'),.007,40);donel([(.048,.125),(.058,.165),(.054,.165),(.046,.13)],(0,0,0),duz('E6F4F8'),.005,40)
        grup(cb,(.41,-.30,.625),s=1.35)
        # kasket
        o=kure(.33,(0,.02,1.385),duz('7A6A58'),.012,(1.15,1.05,.50));kes(o,(0,0,-.02),(0,0,-1));kure(.20,(0,-.27,1.385),duz('65574A'),.010,(1.25,.85,.20))
    grup(zirt,(-.06,-.45,0),(0,0,.10))
    # uçan daire samana saplanmış
    for i,(x,y,r) in enumerate(((.95,1.5,.62),(.55,1.7,.45),(1.35,1.75,.5))): kure(r,(x,y,r*.35),duz('EBC45A'),.014,(1.1,1,.95))
    random.seed(2)
    for i in range(44): a=random.uniform(-2.9,-.2);z=random.uniform(.05,.75);r=.68*math.sqrt(max(.05,1-(z/.85)**2));x,y=.95+r*math.cos(a),1.5+r*.9*math.sin(a);boru([(x,y,z),(x+random.uniform(-.10,.10),y-.05,z+random.uniform(.03,.14))],.010,duz(random.choice(['D9A93E','F6D884'])),0)
    def ufo():
        donel([(0,-.10),(.34,-.09),(.66,.0),(.70,.03),(.62,.07),(.30,.15),(0,.16)],(0,0,0),duz('B9C4D6'),.015,64);o=kure(.30,(0,0,.13),duz('9BE8F5'),.012,(1,1,.95));kes(o,(0,0,0),(0,0,-1))
        for i in range(12): a=2*math.pi*i/12;kure(.042,(.60*math.cos(a),.60*math.sin(a),.045),isik(['FF6B6B','FFE27A','7BE08A'][i%3]),.008)
    grup(ufo,(.80,1.42,1.02),(.30,.48,0),1.0);[kure(r_,(x_,1.35,z_),isik('FFFFFF'),.010) for x_,z_,r_ in((1.02,1.52,.07),(1.10,1.68,.095),(1.02,1.88,.12))]
    # meraklı tavuk
    def tavuk():
        W_=duz('FFFFFF');kure(.17,(0,0,.24),W_,.011,(1.25,.95,1));kure(.105,(-.15,-.02,.43),W_,.010);o=kure(.09,(.20,.02,.33),W_,.010,(.9,.5,1.3))
        for q in(-.03,.02,.065): kure(.030,(-.15+q,-.01,.535-.2*abs(q)),duz('D6402F'),.006,(.8,.5,1.1))
        o=donel([(0,0),(.030,0),(0,.07)],(-.245,-.03,.42),duz('F2A03A'),.006,16);o.rotation_euler=(0,-math.pi/2,0);goz(-.175,-.115,.455,.034,'3A2A20',bak=(-.1,.2));kure(.024,(-.215,-.06,.365),duz('D6402F'),.005,(.7,.6,1.2))
        for s in(-1,1): boru([(s*.05,-.02,.10),(s*.05,-.03,.0)],.012,duz('F2A03A'),.005)
    grup(tavuk,(.68,-.35,0),(0,0,.25),1.15)
    for x,y,c in((-.95,-.5,'FF7FA5'),(-.78,-.9,'FFFFFF'),(.38,-1.05,'FFFFFF'),(.98,-.85,'FF7FA5'),(-.5,-1.15,'C79BEF'),(-1.0,.3,'FFFFFF')): cicek(x,y,c)
    kamera((.12,0,.98),-90,7,6.1)
# =================================================================== NİNE İLE DEDE
def nine():
    koygunduz();ten=duz('F6C9A4');ten2=duz('EDB48C')
    # taş ev duvarı
    im=Image.new('RGB',(1800,1500),'#F3E4CB');d=ImageDraw.Draw(im);random.seed(6)
    for y in range(900,1500,100):
        x=-random.randint(0,90)
        while x<1800: w=random.randint(110,210);d.rounded_rectangle([x+5,y+5,x+w-5,y+95],26,fill=random.choice(['#CDB79A','#BFA98C','#D8C4A8','#C6AE90']));x+=w
    d.rectangle([700,210,1100,700],fill='#7A4B2C');d.rectangle([730,240,1070,670],fill='#8FD0EA');d.rectangle([890,240,910,670],fill='#7A4B2C');d.rectangle([730,445,1070,465],fill='#7A4B2C')
    for s in(0,1): d.rectangle([540 if s==0 else 1110,200,690 if s==0 else 1260,710],fill='#3E8E8A',outline='#2B5F5C',width=10)
    d.rectangle([670,690,1130,735],fill='#7A4B2C');duzlem(3.6,3.0,(0,1.0,1.5),resm('tas',im),(math.pi/2,0,0))
    for i in range(9): x=-.44+.11*i;kure(.075,(x,.82,1.60+.02*(i%2)),duz('4C8B4C'),.008);kure(.048,(x+.02,.74,1.66+.03*(i%3)),duz(['E4574F','FF8FB0','FFFFFF'][i%3]),.007)
    kutu((2.3,.62,.09),(0,.18,.46),duz('B87B49'),.02,.013);kutu((2.3,.08,.16),(0,.50,.78),duz('B87B49'),.02,.013)
    for x in(-1.0,1.0): kutu((.11,.5,.42),(x,.2,.21),duz('8E5A35'),.02,.012);kutu((.09,.08,.5),(x,.5,.62),duz('8E5A35'),.02,.012)
    kir=duz('EFEDEA')
    kutu((4.2,.62,.10),(0,.80,2.66),duz('8E5A35'),.02,.013)
    for i in range(19): o=donel([(.115,-.34),(.115,.34)],(-1.9+.21*i,.72,2.80),duz(['D2583F','C24B34'][i%2]),.011,24);o.rotation_euler=(math.radians(62),0,0)
    def bas(nine_):
        kure(.37,(0,0,0),ten,.015,(1.04,.95,1.0));kure(.085,(0,-.375,-.045),ten2,.011,(1.15,.9,.95))
        for s in(-1,1):
            goz(s*.140,-.325,.045,.082,'5A3A22' if nine_ else '4F7A4A',bak=(-.42,0) if nine_ else (.42,0),don=s*.32);yanak(s*.245,-.285,-.095,.055)
            o=donel([(.100,-.006),(.113,-.006),(.113,.006),(.100,.006)],(0,0,0),duz('3A2A28' if not nine_ else 'C8912E'),0,40);o.rotation_euler=(math.pi/2,0,s*.18);o.location=(s*.145,-.415,.035)
            if not nine_: o=kure(.085,(s*.375,.0,-.01),ten,.011,(.55,.7,1.15))
        boru([(-.040,-.43,.045),(0,-.445,.060),(.040,-.43,.045)],.008,duz('3A2A28' if not nine_ else 'C8912E'),0)
    def ninec():
        kure(.36,(0,.02,.78),duz('8E5FB5'),.015,(1.02,.90,1.12));o=kure(.40,(0,-.05,.56),duz('6A4796'),.014,(1.05,1.05,.62));kutu((.36,.03,.34),(0,-.43,.50),duz('FFF3DC'),.03,.010)
        for i in range(4): kure(.020,(0,-.33-.02*i*(i<2),.98-.075*i),duz('FFD75E'),.004)
        for s in(-1,1): boru([(s*.14,-.38,.45),(s*.14,-.44,.14)],.062,duz('E9DCCB'),.011);kure(.088,(s*.14,-.50,.07),duz('C4302B'),.011,(1,1.45,.72))
        def k():
            bas(True);o=kure(.43,(0,.035,.02),duz('FFF6E6'),.013,(1.02,.95,1.04));kes(o,(0,-.13,0),(0,-1,0))
            for i in range(17): a=-.72+(2*math.pi-1.7+.0)*0+math.radians(-35+250*i/16);kure(.024,(.415*math.cos(a),-.155,.02+.420*math.sin(a)),duz(['E4574F','3DA5D9','F2B84B'][i%3]),.005)
            for s in(-1,1): q=kure(.060,(s*.055,-.27,-.385),duz('FFF6E6'),.009,(1.2,.6,.8));q.rotation_euler=(0,s*.5,0)
            for s in(-1,1): boru([(s*.02,-.335,.262),(s*.10,-.325,.245),(s*.19,-.28,.17)],.030,kir,.007,.6);kas(s*.15,-.405,.168,.055,-s*.028,'D8D3CC',.014,.010)
            agiz(-.372,-.190,.060,'ters')
        grup(k,(0,-.06,1.43),(.05,-.05,-.22),1.06)
        kol([(-.30,-.06,.98),(-.42,-.22,.78),(-.22,-.42,.76)],.068,duz('8E5FB5'),ten,.066,.012);kol([(.30,-.06,.98),(.42,-.22,.78),(.20,-.44,.72)],.068,duz('8E5FB5'),ten,.066,.012)
        for s in(-1,1): boru([(s*.16,-.50,.74),(-s*.10,-.54,.92)],.009,duz('D9B36A'),.004)
        kutu((.20,.05,.20),(0,-.53,.70),duz('E4574F'),.03,.009);kutu((.204,.054,.05),(0,-.53,.70),duz('FFF3DC'),.01,0)
    def dedec():
        kure(.36,(0,.02,.78),duz('FFFFFF'),.015,(1.02,.90,1.15));o=kure(.375,(0,.03,.78),duz('5C6E86'),.013,(1.04,.92,1.12))
        kes(o,(0,-.20,0),(0,-1,0));boru([(0,-.345,1.02),(0,-.36,.55)],.004,isik('C9C4BE'),0)
        for i in range(4): kure(.014,(.02,-.335-.008*i,1.0-.10*i),duz('C9C4BE'),.003)
        o=kure(.37,(0,-.05,.54),duz('4A4038'),.014,(1.02,1.05,.60))
        for s in(-1,1): boru([(s*.15,-.38,.44),(s*.15,-.44,.14)],.085,duz('4A4038'),.012);kure(.096,(s*.15,-.50,.075),duz('2F2622'),.011,(1,1.45,.75))
        def k():
            bas(False)
            for s in(-1,1): boru([(s*.01,-.43,-.120),(s*.11,-.42,-.135),(s*.21,-.36,-.175),(s*.29,-.30,-.125)],.052,kir,.010,.32);kas(s*.15,-.41,.175,.070,-s*.034,'EFEDEA',.026,.010);kure(.085,(s*.345,.02,.10),kir,.009,(.5,.9,1.1))
            agiz(-.375,-.225,.050,'ters');o=kure(.385,(0,.03,.165),duz('6E5C48'),.013,(1.04,1.04,.62));kes(o,(0,0,-.01),(0,0,-1));kure(.22,(0,-.34,.190),duz('5C4C3B'),.010,(1.30,.75,.17));kure(.030,(0,.03,.408),duz('5C4C3B'),.006)
        grup(k,(0,-.06,1.43),(.05,.05,.22),1.06)
        kol([(.30,-.06,.98),(.46,-.20,.82),(.38,-.46,.80)],.070,duz('FFFFFF'),ten,.068,.012);kol([(-.30,-.06,.98),(-.38,-.30,.84),(-.06,-.44,.76)],.070,duz('FFFFFF'),ten,.068,.012)
        boru([(.38,-.50,0),(.38,-.50,.78),(.38,-.49,.90),(.30,-.50,.95),(.24,-.50,.89)],.026,duz('8E5A35'),.009)
    grup(ninec,(-.53,.0,0),(0,0,-.20),.98);grup(dedec,(.53,.0,0),(0,0,.20),1.0)
    for x,y,c in((-1.05,-.9,'FF7FA5'),(1.05,-.95,'FFFFFF'),(-.1,-1.0,'FFFFFF'),(.15,-1.15,'C79BEF')): cicek(x,y,c)
    def kalp():
        for s in(-1,1): kure(.085,(s*.058,0,.05),isik('FF5D73'),.010,(1,.5,1))
        o=donel([(0,-.16),(.128,.03),(0,.06)],(0,0,0),isik('FF5D73'),.010,32);o.scale=(1,.5,1)
    kamera((0,0,1.02),-90,6,7.0)
dict(cay=cay,uzayli=uzayli,nine=nine)[NE]()
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False;S.render.filepath=CIK;bpy.ops.render.render(write_still=True)
