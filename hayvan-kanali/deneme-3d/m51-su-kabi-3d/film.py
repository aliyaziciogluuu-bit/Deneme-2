"""Çamurlu suya koşan yavru — bütün film. kullanım: film.py ÇIKTI "[kareler]" boy% örnek
Çizim takımı m48'den, bahçe ilk.py'den gelir. Zamanlar zaman.json: Z[i] = i. cümlenin başlangıcı, Z[15] = son.
Son cümlenin ikinci yarısı (geri sarma) burada çizilmez; gerisar.py hazır karelerden kurar."""
import os
BUM=os.path.dirname(os.path.abspath(__file__));M8=os.path.join(BUM,'..','m48-ususen-yavru-3d');D=os.path.join(BUM,'..','cizgi3d-deneme')
kod=open(M8+'/film.py').read()
for a,b in [("BU=os.path.dirname(os.path.abspath(__file__))","BU=M8"),("exec(open(BU+'/kurgu.py').read())",""),
 ('"os.path.dirname(os.path.abspath(__file__))","\'%s\'"%D)','"os.path.dirname(os.path.abspath(__file__))","\'%s\'"%D).replace("(.50,.47,.60,1)","(.74,.74,.84,1)").replace("(.50,.53,.40,1)","(.27,.27,.17,1)").replace("def cizgi(o,k=.012):","def cizgi(o,k=.012):\\n    k=k*CIZ").replace("KON=kontur()","KON=kontur();CIZ=.55")')]:
    assert kod.count(a)==1,a;kod=kod.replace(a,b)
exec(kod)
for o in list(bpy.data.objects):
    if o.type!='LIGHT': o.hide_render=True
Z=json.load(open(BUM+'/zaman.json'));N=int(round(Z[-1]*FPS));GS=1.15   # GS: geri sarma süresi (sn)
lerp=lambda a,b,g:a+(b-a)*g
arr=lambda *x:np.array(x,float)
def grup(f,ad='g',p=(0,0,0)):
    b=set(bpy.data.objects);f();return bos(ad,topla(b),p)
# ================= BAHÇE (ilk.py ile aynı) =================
ilk=open(BUM+'/ilk.py').read();par=ilk[ilk.index("B0=Vector"):ilk.index("# ---- yavru")]
i=par.index("kutu((1.75,.62,.12)");j=par.index("sah=bos(");par=par[:i]+"b_=set(bpy.data.objects)\n"+par[i:j]+"donel([(.2630,.047),(.2555,.086),(.2500,.086)],(-.86,1.42,.12),isik('6FA8D6'),0,64)\nkaplar=bos('kaplar',topla(b_))\n"+par[j:]
exec(par);BB=np.array(B0);kaplar.parent=None
b=set(bpy.data.objects);exec(ilk[ilk.index("def leke("):ilk.index("# ön patilerin")])
lek=bos('lek',topla(b))
for o in lek.children: o.location=Vector(o.location)-B0
el_m=duz('F2BE96')
def el(kol='4E7FC4'):   # uzanan açık el, parmaklar +x, avuç -y
    for z,x in[(.10,.26),(.035,.30),(-.03,.28),(-.09,.22)]: tel([(0,-.02,z*.9),(.13,-.03,z),(x,-.02,z*.95)],.034,el_m,None);kure(.034,(x,-.02,z*.95),el_m,0)
    kure(.13,(0,0,0),el_m,.011,(1.05,.6,1.0));tel([(-.02,-.05,.09),(.05,-.06,.17),(.12,-.05,.20)],.036,el_m,None);kure(.036,(.12,-.05,.20),el_m,0)
    o=donel([(0,0),(.105,0),(.12,1.6),(0,1.6)],(-.08,0,0),duz(kol),.012);o.rotation_euler=(0,-math.pi/2,0);o=donel([(0,-.02),(.125,-.02),(.125,.07),(0,.07)],(-.08,0,0),duz('FFFDF6'),.011);o.rotation_euler=(0,-math.pi/2,0)
def semsiye():   # sap ucu (0,0,0)'da; yanında tutan yumruk ve kol
    pr=[(1.02*math.sin(q),1.05+.46*math.cos(q)-.0) for q in np.linspace(math.pi/2,0.02,14)]
    for k in range(8):
        a0,a1=k*math.pi/4,(k+1)*math.pi/4;V=[];F=[];m=len(pr)
        for a in np.linspace(a0,a1,7): V+=[(r*math.cos(a),r*math.sin(a),z) for r,z in pr]
        for x in range(6):
            for y in range(m-1): F.append((x*m+y,(x+1)*m+y,(x+1)*m+y+1,x*m+y+1))
        me=bpy.data.meshes.new('ss');me.from_pydata(V,[],F);yeni('ss',me,duz(['FFD23F','FF8A5B'][k%2]),.012)
    tel([(0,0,1.5),(0,0,-.05)],.022,duz('6B5344'),None);kure(.05,(0,0,1.54),duz('6B5344'),.006)
    kure(.105,(0,0,.08),el_m,.011,(1,1,1.15))
    for z in(.02,.08,.14): kure(.042,(-.075,-.05,z),el_m,.008,(1.2,.8,.8))
    o=donel([(0,0),(.10,0),(.13,1.6),(0,1.6)],(.05,0,.06),duz('4E7FC4'),.012);o.rotation_euler=(0,1.35,0)
sem=grup(semsiye,'sem')
def terlik():   # ev terliği + paça: komik ayrıntı
    for y in(-.17,.17):
        kutu((.46,.22,.07),(0,y,.05),duz('F49AB8'),.03);kure(.125,(-.12,y,.10),duz('F7B5CB'),.010,(1.15,.92,.75));kure(.045,(-.20,y,.20),duz('FFFFFF'),.006)
        donel([(0,0),(.10,0),(.12,1.5),(0,1.5)],(.10,y,.10),duz('5B6FA8'),.012)
ter=grup(terlik,'ter')
def araba():
    kutu((1.7,2.6,.62),(0,0,.62),duz('E4574F'),.14);kutu((1.4,1.4,.62),(0,.25,1.15),duz('BFE6F5'),.16);kutu((1.46,1.46,.10),(0,.25,1.46),duz('E4574F'),.05)
    for x in(-.80,.80):
        for y in(-.80,.85):
            o=donel([(0,-.11),(.33,-.11),(.33,.11),(0,.11)],(x,y,.33),duz('3A3A46'),.012);o.rotation_euler=(0,math.pi/2,0);o=donel([(0,-.13),(.17,-.13),(.17,.13),(0,.13)],(x,y,.33),duz('D5DCE4'),.008);o.rotation_euler=(0,math.pi/2,0)
    for x in(-.52,.52): kure(.13,(x,-1.29,.72),isik('FFF3B0'),.010,(1,.35,1))
    kutu((1.5,.12,.16),(0,-1.32,.40),duz('D5DCE4'),.05)
    o=kure(.62,(-.25,-1.55,-.004),duz('7A5A3C'),.006,(1.3,.72,.035));o=kure(.58,(-.25,-1.55,.004),isik('B99B76'),0,(1.3,.72,.04))
    for j,h in enumerate(('E88FB8','F0C860','7CCB9A','6FA8E6','A98BDB')): kure(.26*(1-.16*j),(-.25,-1.55,.022+.0015*j),isik(h),0,(1.35,.62,.01))
arb=grup(araba,'arb');dmy=donel([(0,-.045),(.022,-.040),(.036,-.022),(.038,0),(.028,.028),(.012,.058),(0,.085)],(0,0,0),isik('9BE34A'),.006,24)
def tac(m):   # patinin sıçrattığı su: taç
    random.seed(20+m)
    for i in range(11):
        an=i*2*math.pi/11+.3*m;h=.13+.13*random.random();dx,dy=math.cos(an),math.sin(an)*.75
        for w_,r_ in((.35,.009),(.62,.013),(.88,.010),(1.12,.016)): kure(r_*(.8+.6*random.random()),(dx*(.10+.15*w_),dy*(.10+.15*w_),.02+h*1.25*math.sin(min(w_,1.2)*1.5)),isik('F6ECD8' if r_>.011 else 'DCC59F'),0,(.85,.85,1.25))
sic=[grup(lambda m=m:tac(m),'sic') for m in(0,1)]
def halka():
    n=36
    for r in(.13,.20): tel([(r*1.25*math.cos(k*2*math.pi/n),r*.85*math.sin(k*2*math.pi/n),0) for k in range(n+1)],.010,isik('F1E3CC'),None)
hal=[grup(halka,'hal') for _ in range(4)]
for o in hal[1].children: o.data.materials.clear();o.data.materials.append(isik('E3F5FD'))
random.seed(31);YAG=[(random.uniform(2.0,6.2),random.uniform(-.20,.20),random.random(),random.uniform(.09,.17),random.choice([2,3])) for _ in range(120)]
yag=[]
for q_,u_,f_,l_,h_ in YAG: o=tel([(0,0,0),(-.03,0,-l_)],.0045,isik('CFE9F7'),None);o.visible_shadow=False;yag.append(o)
# ================= EV İÇİ =================
RB=arr(0,240,0);b=set(bpy.data.objects)
im=Image.new('RGB',(2400,1800),'#E8C79A');d=ImageDraw.Draw(im);random.seed(4)
for y in range(0,1800,120):
    d.rectangle([0,y,2400,y+4],fill='#D3AC7A');x=random.randint(0,500)
    while x<2400: d.rectangle([x,y,x+4,y+120],fill='#D3AC7A');x+=random.randint(500,900)
duzlem(9,7,(0,-1.0,0),resim('zem',im,1));duzlem(9,3.6,(0,2.0,1.8),duz('F8E6CC'),(math.pi/2,0,0));duzlem(7,3.6,(-2.7,-1.0,1.8),duz('F3DBC0'),(math.pi/2,0,math.pi/2))
kutu((9,.06,.20),(0,1.97,.10),duz('FFFFFF'),.01);kutu((.06,7,.20),(-2.67,-1.0,.10),duz('FFFFFF'),.01)
def dis_resim(w,h,yer_):   # kapıdan / pencereden görünen yağmurlu bahçe
    im=Image.new('RGB',(w,h),'#B9D6E6');d=ImageDraw.Draw(im);random.seed(6)
    for x in range(-60,w,int(w*.28)): d.ellipse([x,h*.30,x+w*.5,h*.72],fill='#8FC7A0')
    d.rectangle([0,h*yer_,w,h],fill='#A9D69A')
    if yer_<.7: d.ellipse([w*.10,h*.74,w*.92,h*.93],fill='#7A5A3C');d.ellipse([w*.13,h*.752,w*.89,h*.917],fill='#B99B76');d.ellipse([w*.40,h*.80,w*.70,h*.86],fill='#E88FB8');d.ellipse([w*.44,h*.812,w*.66,h*.85],fill='#7CCB9A');d.ellipse([w*.49,h*.82,w*.61,h*.84],fill='#6FA8E6')
    return im
KX=1.10
pn=duzlem(1.10,2.2,(KX,1.985,1.12),isik('FFFFFF'),(math.pi/2,0,0));pn.data.materials.clear();pn.data.materials.append(resim('kapi',dis_resim(550,1100,.55),1))
for x in(-.60,.60): kutu((.12,.14,2.34),(KX+x,1.95,1.17),duz('FFFFFF'),.02)
kutu((1.32,.14,.12),(KX,1.95,2.32),duz('FFFFFF'),.02);kutu((.07,1.05,2.18),(KX+.62,1.42,1.12),duz('7FC4B8'),.02);kure(.045,(KX+.56,1.0,1.10),duz('F2C14B'))
pn=duzlem(1.05,.95,(-1.05,1.985,1.85),isik('FFFFFF'),(math.pi/2,0,0));pn.data.materials.clear();pn.data.materials.append(resim('penc',dis_resim(550,500,.85),1))
for x in(-.56,.56): kutu((.09,.12,1.10),(-1.05+x,1.95,1.85),duz('FFFFFF'),.02)
for z in(1.33,2.37): kutu((1.24,.14,.10),(-1.05,1.95,z),duz('FFFFFF'),.02)
kutu((.05,.08,.95),(-1.05,1.95,1.85),duz('FFFFFF'),.01)
kure(1,(.25,-.55,.0),duz('F4B8A8'),.008,(1.55,.95,.02));kure(1,(.25,-.55,.006),duz('FBE3D4'),0,(1.30,.78,.02))
donel([(0,0),(.17,0),(.22,.32),(.25,.32),(.25,.39),(0,.39)],(2.15,1.55,0),duz('6FA8D6'))
for i in range(7): an=i*2.4;kure(.20,(2.15+math.cos(an)*.13,1.55+math.sin(an)*.13,.56+.09*i),duz(['8CC98A','7ABF82'][i%2]),.01,(1,1,.75))
im=Image.new('RGB',(900,560),'#FFF7E6');d=ImageDraw.Draw(im);f_=ImageFont.truetype(FONT,118)   # duvarda kanal tabelası
d.multiline_text((450,300),'AVLUDAKİ\nKOMŞULAR',font=f_,fill='#B5521E',anchor='mm',align='center',spacing=10)
for x_ in(70,830): d.ellipse([x_-26,60-14,x_+26,60+34],fill='#EF8E6B');[d.ellipse([x_-34+22*k-9,30-9,x_-34+22*k+13,30+13],fill='#EF8E6B') for k in range(4)]
kutu((.70,.06,.46),(-.02,1.95,1.42),duz('B5784A'),.02);duzlem(.62,.386,(-.02,1.915,1.42),resim('tab',im,1),(math.pi/2,0,0))
oda=bos('evici',topla(b),RB)
ddu=[]
for i in range(14): o=tel([(0,0,0),(-.02,0,-.13)],.006,isik('E6F4FB'),None);ddu.append((o,random.random(),random.uniform(-.48,.48)))
def ekap(rk,hk,h,icr,serit=None):
    donel([(0,0),(rk*1.10,0),(rk,hk),(rk*.90,hk),(rk*.82,hk*.30),(0,hk*.26)],(0,0,0),duz(h),.013,64);donel([(0,hk*.80),(rk*.875,hk*.80)],(0,0,0),isik(icr),.004,48)
    if serit: donel([(rk*1.085,hk*.30),(rk*1.062,hk*.55),(rk*1.03,hk*.55)],(0,0,0),isik(serit),0,64)
kdar=grup(lambda:ekap(.165,.20,'F2F2F2','7CC4EC','6FA8D6'),'kdar')
def genis():
    ekap(.31,.13,'FFFDF6','7CC4EC')
    for z in(.115,): donel([(.300,z),(.316,z),(.314,z+.018),(.300,z+.018)],(0,0,0),isik('E8B93C'),0,64)
    for k in range(12): a=k*math.pi/6;r=.327;kure(.022,(r*math.cos(a),r*math.sin(a),.060),isik('E4574F' if k%2 else '5B9BD5'),0,(.6,.6,1))
kgen=grup(genis,'kgen')
def dantel():
    donel([(0,.004),(.47,.004),(.47,.010),(0,.010)],(0,0,0),duz('FFFFFF'),.006,64)
    for k in range(18): a=k*math.pi/9;kure(.075,(.47*math.cos(a),.47*math.sin(a),.004),duz('FFFFFF'),.006,(1,1,.10))
dan=grup(dantel,'dan')
def mamakabi():
    ekap(.20,.16,'EF8E6B','8A5A34');random.seed(8)
    for i in range(24): an=random.uniform(0,6.28);q=random.uniform(0,.13);kure(.030,(q*math.cos(an),q*math.sin(an),.135+.012*(i%3)),duz(['9C6A3E','7E5230'][i%2]),.004)
mam=grup(mamakabi,'mam')
tane=[kure(.034,(0,0,0),duz(h),.005) for h in('9C6A3E','7E5230','9C6A3E','8A5A34')]
def acikkapi():
    duzlem(.98,2.34,(1.15,1.775,1.42),isik('FFE3A8'),(math.pi/2,0,0));o=kutu((.07,.92,2.30),(.66,1.33,1.42),duz('7FC4B8'),.02);kure(.045,(.60,.98,1.35),duz('F2C14B'))
akp=grup(acikkapi,'akp')
def tuvalet():   # kedi kumu kabı + kürek
    kutu((.95,.66,.26),(0,0,.14),duz('6FA8D6'),.05);kutu((1.02,.73,.06),(0,0,.27),duz('8DBFE6'),.025);kutu((.84,.55,.02),(0,0,.295),duz('E9DDC6'),.005);random.seed(12)
    for i in range(46): kure(random.uniform(.012,.024),(random.uniform(-.38,.38),random.uniform(-.24,.24),.305),duz(['CDBB98','F3EAD8','B9A57F'][i%3]),0)
    for x,y in((-.18,.05),(.16,-.08)): kure(.10,(x,y,.30),duz('DCCBA8'),.006,(1.2,.9,.55))
    tel([(.30,.05,.36),(.46,.14,.60)],.022,duz('E4574F'),None);kutu((.16,.14,.05),(.27,.03,.33),duz('E4574F'),.02)
tuv=grup(tuvalet,'tuv')
def kokuf():
    for x in(-.22,0,.22): tel([(x+.05*math.sin(q*7),0,.42*q) for q in np.linspace(0,1,18)],.018,isik('8DBB4A'),None)
kok=grup(kokuf,'kok')
def klozet():
    donel([(0,0),(.20,0),(.15,.14),(.17,.26),(.30,.44),(.31,.50),(.24,.50),(.18,.34),(0,.30)],(0,0,0),duz('FFFFFF'),.013);donel([(.20,.50),(.32,.50),(.33,.53),(.32,.55),(.20,.55),(.19,.53)],(0,0,0),duz('F1DDBF'),.010);donel([(0,.40),(.22,.40)],(0,0,0),isik('9AD3F0'),0)
    kutu((.62,.24,.55),(0,.42,.80),duz('FFFFFF'),.05);kutu((.66,.28,.07),(0,.42,1.10),duz('F4F4F4'),.03);kutu((.10,.05,.06),(-.18,.28,.98),duz('D5DCE4'),.02)
    donel([(0,1.135),(.075,1.135),(.095,1.40),(.085,1.40),(.07,1.16),(0,1.16)],(.08,.40,0),duz('CDEBFA'),.008);donel([(0,1.33),(.084,1.33)],(.08,.40,0),isik('5BB8F0'),.004)
    tel([(.10,.40,1.18),(.17,.38,1.56)],.013,isik('E4574F'),None)
klo=grup(klozet,'klo')
def okf():   # iki uçlu kırmızı ok, +x boyunca, boy 1
    r=isik('E53935');kutu((.66,.03,.055),(0,0,0),r,.01,.010)
    for s in(-1,1):
        o=donel([(0,0),(.085,0),(0,.17)],(s*.33,0,0),r,.012,24);o.rotation_euler=(0,s*math.pi/2,0)
ok=grup(okf,'ok');ok2=grup(okf,'ok2')
def sorui():
    P=[(.13*math.cos(a),0,.40+.13*math.sin(a)) for a in np.linspace(math.pi*.95,-math.pi*.35,18)]+[(.02,0,.24),(0,0,.17)]
    k=isik('2B1D1A');tel(P,.062,k,None);kure(.062,P[0],k,0);kure(.068,(0,0,.03),k,0);k=isik('FFD60A');b_=[(x,-.05,z) for x,y,z in P];tel(b_,.044,k,None);kure(.044,b_[0],k,0);kure(.044,b_[-1],k,0);kure(.050,(0,-.05,.03),k,0)
def parilti():
    for r,w in((0,.05),(math.pi/2,.05)): o=kure(.20,(0,0,0),isik('FFF3A8'),.012,(.16,.10,1));o.rotation_euler=(0,r,0)
def kuru():   # zehir işareti
    kure(.17,(0,0,.10),isik('FFFFFF'),.020,(1,.45,.92));kutu((.17,.12,.10),(0,0,-.07),isik('FFFFFF'),.03,.018)
    for x in(-.065,.065): kure(.048,(x,-.085,.09),isik('2B1D1A'),0,(1,.4,1.1))
    for x in(-.04,0,.04): kutu((.010,.02,.06),(x,-.075,-.08),isik('2B1D1A'),0,0)
def simsek():
    P=[(0,.10),(.07,.02),(.01,.0),(.08,-.11)]
    tel([(x,0,z) for x,z in P],.018,isik('E53935'),None)
def doga():
    im=Image.new('RGB',(900,900),'#BFE3F2');d=ImageDraw.Draw(im);d.ellipse([-250,330,650,1000],fill='#8FCB8B');d.ellipse([300,400,1250,1100],fill='#A9D69A');d.rectangle([0,620,900,900],fill='#A9D69A')
    f1,f2=ImageFont.truetype(FONT,104),ImageFont.truetype(FONT,96)
    for z_,(xy_,tx_,ff) in enumerate((((450,190),'YABAN',f1),((450,300),'KEDİSİNDE',f2),((225,560),'AV',f2),((720,425),'SU',f2))): d.text(xy_,tx_,font=ff,fill='#FFFFFF' if z_>1 else '#FFD60A',anchor='mm',stroke_width=12,stroke_fill='#2B1D1A')
    d.polygon([(700,470),(760,470),(850,650),(900,760),(900,900),(560,900),(640,740),(690,600)],fill='#5BB8F0');[d.arc([640,y_,800,y_+40],200,340,fill='#E3F5FD',width=9) for y_ in(620,710,800)]
    d.ellipse([130,640,330,760],fill='#A08B7A');d.ellipse([90,665,190,755],fill='#A08B7A');d.ellipse([150,625,200,680],fill='#D9A8A0');d.ellipse([112,695,130,713],fill='#1B1212');d.arc([300,610,430,740],20,170,fill='#A08B7A',width=14)
    y_=600;d.line([(380,y_),(570,y_)],fill='#E53935',width=26)
    for x_,q_ in((325,1),(625,-1)): d.polygon([(x_,y_),(x_+70*q_,y_-46),(x_+70*q_,y_+46)],fill='#E53935')
    o=donel([(0,0),(.36,0),(.36,.03),(0,.03)],(0,.02,0),isik('FFFFFF'),.016,64);o.rotation_euler=(math.pi/2,0,0)
    V=[(.325*math.cos(a),-.02,.325*math.sin(a)) for a in np.linspace(0,2*math.pi,64,endpoint=False)];me=bpy.data.meshes.new('dg');me.from_pydata(V,[],[tuple(range(64))]);uv=me.uv_layers.new()
    for li in me.polygons[0].loop_indices: x_,_,z_=V[me.loops[li].vertex_index];uv.data[li].uv=(.5+x_/.65,.5+z_/.65)
    yeni('dg',me,resim('doga',im,1),0,False)
for ad,f in dict(doga=doga,soru=sorui,par=parilti,par2=parilti,kuru=kuru,sim1=simsek,sim2=simsek,el=el,el2=lambda:el('4E7FC4')).items(): ES.pop(ad,None);e=esya(ad,f,(0,0,0))
dlk=kure(.040,(K.yuzey(0,-.13)+.02,0,-.150),isik('F08A92'),.005,(1.5,.8,.40));dlk.parent=kf
SAH=[akp,*tane,kaplar,lek,sem,ter,arb,dmy,*sic,*hal];EVG=[oda,kdar,kgen,dan,mam,tuv,kok,klo,ok,ok2]
for o in bpy.data.objects:
    if o.type!='LIGHT': o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False
if S.world and 'Background' in S.world.node_tree.nodes: S.world.node_tree.nodes['Background'].inputs[0].default_value=lin('CFE8F7')
# ---------- yavru ----------
YK=math.radians(-62);Y0_=YK-.45;OL=.86
F1,W1,W2,W3,TV=arr(.80,.72,0),arr(.30,.72,0),arr(-1.02,.62,0),arr(.55,-.95,.022),arr(-2.13,1.12,0)
TVG=TV+arr(-.40,.10,0)   # sır açılana dek yalnız kenarı görünür
ile=lambda y:arr(math.cos(y),math.sin(y),0)
def yavru(t,yer,yon,h=.7,tit=0,kulak=.15,yaw=0,pit=.05,rol=0,kd=(-.02,0,-.075),yuru=None,kuy=1.,kas=0,goza=1.,uyku=False,yasv=0,agz=0,sog=0,icer=0.,pati=0.,kirpma=True):
    P=poz(t,h=h,tit=tit,kulak=kulak,yaw=yaw,pit=pit,rol=rol,kd=kd,yuru=yuru,kuy=kuy);kR=P['kR']
    if pati: P['ayak'][0]=P['ayak'][0]+pati*arr(.17,.0,.13)
    P['kR']=kR/.84;ag_yaz(kme,P,KM,.012);P['kR']=kR*.84;R=koy(ko,kf,P,yer,yon,OL);gizle(kf,False);ko.hide_render=False;SOG.default_value=sog
    for o in kbas: o.hide_render=True
    bl=t%2.9;kp=1-.93*max(0,1-abs(bl-1.6)/.085) if kirpma else 1;kp=1 if kp>.62 else .07;kpl=uyku or kp<.1
    for e in goz: gizle(e,kpl);e.scale=(1,1,goza)
    for o in kapali: o.hide_render=not kpl
    for o in kaslar: o.hide_render=not kas
    yas[0].hide_render=True;yas[1].hide_render=not yasv;yas[1].scale=(.7,1.3,1.6)
    gizle(ag,not agz);ag.scale=(1,.85,.8)
    dlk.hide_render=icer<=0;dlk.scale=(max(icer,.05),1,1)
    return P,R
# ---------- KARE ----------
def kare(i):
    t=i/FPS;n=max(k for k in range(15) if Z[k]<=t+1e-6);a=Z[n];L=Z[n+1]-a;q=t-a;u=q/L
    for g in SAH+EVG: gizle(g,True)
    for e in ES.values(): gizle(e,True)
    gizle(gv,True)
    disari=n in(0,1,2);G=[];sp=[];ku={};yer=None;yon=YK;bas=RB;yagis_ort=None
    k0=k1=(0,0,.4,-60,24,4.2)
    ic=lambda ad,sx,sy,s=0.,e=99.,ol=1.,d=1.0:G.append((ad,sx,sy,ol,s,e,d))
    def koyg(g,p,s=(1,1,1),rz=0.):
        gizle(g,False);g.location=Vector(bas+np.array(p,float));g.scale=s if isinstance(s,tuple) else (s,)*3;g.rotation_euler=(0,0,rz)
    def puf_(g,p,s,rz=0.):
        z=zipla(q-s)
        if z: koyg(g,p,tuple(max(x,1e-3) for x in z),rz)
    def ele(ad,p,rot,s=1.): e=ES[ad];gizle(e,False);e.location=Vector(bas+np.array(p,float));e.rotation_euler=rot;e.scale=(s,)*3
    sal=lambda c,g,f=16,A=.32:A*math.exp(-((q-c)/g)**2)*math.sin((q-c)*f)   # hayır diye baş sallama
    uz=lambda p,y,r=.66:np.array(p,float)-r*ile(y)   # kabın arkasındaki duruş
    if n==0:
        bas=BB;koyg(kok,(.49,-.50,.05),(.9,.9,.95+.18*math.sin(t*5)),math.radians(30));koyg(kaplar,(0,0,0));koyg(lek,(0,0,0));g=sm(.35,1.5,q);yer=arr(.02,-.02,.03*(1-g));yon=Y0_
        ku=dict(h=1.-.25*g,tit=1,kulak=.95,yaw=.25-.12*g,pit=.02+.30*g,rol=.12*(1-g)+.05*math.sin(q*5)*g,kas=1,agz=1,yasv=1,sog=.16,yuru=.08+.52*sm(0,.55,q)+.62*sm(1.7,2.3,q),kirpma=q>1)
        yer=yer+ile(yon)*(.10*sm(0,.5,q)+.16*sm(1.7,2.3,q));sp=[(-.18,0),(-.10,1),(.42,0),(.50,1),(2.05,0),(2.2,1)];k0=(.04,-.06,.36,-60,31,3.55);k1=(.08,-.16,.34,-58,28,3.05)
        if u>.62: u=(u-.62)/.38;k0=(-.08,.25,.36,-62,27,4.6);k1=(-.06,.18,.36,-61,26,4.35)
    elif n==1:
        bas=BB
        if u<.52: koyg(arb,(1.45,.95,0));k0=(1.05,-.45,.42,-72,13,3.7);k1=(1.10,-.50,.38,-70,12,3.2);u/=.52;w=(q*1.7)%1;gizle(dmy,False);dmy.location=Vector(BB+arr(1.18,-.46,.30-.26*max(0,(w-.25)/.75)**2));dmy.scale=(min(1,w/.25+.05),)*3;ic('unlem',.62,.42,.45,99,.62);hal[0].location=Vector(BB+arr(1.18,-.46,.035));gizle(hal[0],False);hal[0].scale=(.2+.7*w,)*3
        else:
            v=(u-.52)/.48;koyg(kok,(.56,-.52,.05),(.8,.8,.50+.10*math.sin(t*5)),math.radians(30));koyg(lek,(0,0,0));koyg(kaplar,(0,0,0));yer=arr(.12,-.10,0);yon=Y0_;ku=dict(h=.55,tit=1,kulak=.8,yaw=.12,pit=.34+.16*v,kd=(.0,0,-.09-.05*v),kas=1,sog=.16,kirpma=False);u=v;k0=(.30,-.36,.40,-58,27,3.1);k1=(.32,-.38,.39,-57,26,2.85);ic('kuru',.55,-.30,L*.52+.12,99,.85)
    elif n==2:
        bas=BB;koyg(kok,(.49,-.50,.05),(.9,.9,.95+.18*math.sin(t*5)),math.radians(30));koyg(lek,(0,0,0));koyg(kaplar,(0,0,0));yer=arr(.10,-.08,0);yon=Y0_;g=sm(.10,.60,q);r=sm(.55,.85,q)
        ku=dict(h=.55+.25*r,tit=1-r,kulak=.8-.65*r,yaw=.12+.30*r,pit=.50-.55*r,kd=(.0,0,-.14+.07*r),kas=int(q<.8),agz=int(q>.75),sog=.16*(1-r),kirpma=False)
        koyg(sem,(.62+1.6*(1-g),.10+.25*(1-g),.30+.10*math.exp(-q*3)*math.sin(q*18)));sem.rotation_euler=(0,-.30+.30*(1-g),0);koyg(ter,(1.14+1.5*(1-g),.10+.2*(1-g),.10*abs(math.sin(q*13))*(1-g)),1.,-.5)
        yagis_ort=(arr(.30,0),1.0) if g>.7 else None;k0=(.30,-.02,.62,-62,15,5.0);k1=(.32,-.02,.64,-61,14,4.7)
    elif n==3:
        kes=L*.44;koyg(mam,F1)
        if q<kes: koyg(kdar,W1);ele('el',W1+arr(-.40-1.5*sm(.12,.60,q),-.10,.13),(0,0,.1),1.);k0=(.36,.72,.16,-62,34,2.6);k1=(.34,.72,.15,-60,32,2.2);u=q/kes;ic('par',-.10,.22,.05,99,.8);ic('par2',.34,-.08,.28,99,.55)
        else: koyg(kdar,W1);u=(q-kes)/(L-kes);v=q-kes;yer=uz(W1,YK);ku=dict(h=.75,kulak=.35,pit=.30-.30*sm(.25,.6,v),yaw=-.10+.65*sm(.3,.7,v),kas=1,rol=.10*sm(.4,.8,v));k0=(.30,.85,.42,-61,22,4.0);k1=(.30,.85,.44,-60,21,3.7);ic('soru',-.60,.36,kes+.30,99,.95)
    elif n==4:
        koyg(mam,F1);koyg(kdar,W1);kes=L*.52
        for k,o in enumerate(tane):
            w=(q-.22-.30*k)/.38
            if w>0:
                e_=min(w,1);hp=arr(.05*math.cos(k*2.1),.05*math.sin(k*2.1),0);p=lerp(F1+arr(-.08,-.02,.17),W1+hp+arr(0,0,.162),e_)+arr(0,0,.30*math.sin(math.pi*e_)+(.006*math.sin(t*6+k) if w>=1 else 0));o.location=Vector(RB+p);o.scale=(1,1,1);o.hide_render=False
        dw=[(q-.22-.30*k)/.38-1 for k in range(4)];dw=[x for x in dw if 0<=x<1]
        if dw: gizle(hal[1],False);hal[1].location=Vector(RB+W1+arr(0,0,.166));hal[1].scale=(.15+.42*dw[-1],)*3
        if q<kes:
            u=q/kes;k0=(.50,.70,.14,-64,40,2.75);k1=(.48,.70,.14,-60,37,2.35);z=zipla(q-.12)
            if z: koyg(ok,(.53,.42,.05),(max(z[0],.01)*.60,)*3,0)
        else:
            v=q-kes;u=v/(L-kes);yer=uz(W1,YK,.62);ku=dict(h=.65,kulak=.8,pit=.30-.30*sm(.25,.55,v),yaw=.50*sm(.3,.6,v)+sal(.95,.16,24,.18),rol=.12*sm(.3,.6,v),kas=1,goza=1-.40*sm(.2,.5,v),kirpma=False);k0=(.20,.78,.56,-60,17,3.7);k1=(.20,.80,.58,-58,16,3.4);ic('doga',-.38,.46,kes+.12,99,1.02)
    elif n==5:
        koyg(tuv,TVG);koyg(mam,F1);g=sm(.10,L*.30,q);pw=lerp(W1,W2,g);koyg(kdar,pw);y=(q-L*.22)/(L*.30);y=min(max(y,0),1);y=y*y*(3-2*y);A_,B_=uz(W1,YK),uz(W2,YK);yer=lerp(A_,B_,y);d_=np.linalg.norm(B_-A_);don=sm(L*.18,L*.26,q)*(1-sm(L*.47,L*.56,q));yon=YK-1.75*don
        kok_=sm(L*.55,L*.62,q)*(1-sm(L*.70,L*.76,q));ku=dict(h=.9-.3*kok_,kulak=.2+.6*sm(L*.75,L*.82,q),pit=.05+.42*kok_,kd=(.0,0,-.075-.10*kok_),yaw=sal(L*.86,.20,20),kas=int(q>L*.74),yuru=y*d_/OL if 0<y<1 else None)
        if q<L*.46: ele('el',pw+arr(-.50-1.9*sm(L*.31,L*.46,q),-.06,.12),(0,0,.12),1.)
        for k,o in enumerate(tane):   # su tazelenir: taneler sıçrayıp kaybolur
            w=min(max((q-.04*k)/.34,0),1)
            if w<1: o.location=Vector(RB+pw+arr(.05*math.cos(k*2.1)*(1+2.5*w),.05*math.sin(k*2.1),.162+.42*w));o.scale=(1-w*w,)*3;o.hide_render=False
        k0=k1=(yer[0]-.16*sm(0,L*.3,q)*(1-sm(L*.45,L*.6,q))+.04,.80,.36,-62,23,4.3-.4*sm(L*.5,L,q));ic('carpi',.70,.36,L*.78,99,.52)
    elif n==6:
        koyg(tuv,TVG);koyg(kdar,W2);yer=uz(W2,YK,.50);g=sm(.10,.55,q);tk=max(0,math.sin(q*5.2))*.5+.5;ku=dict(h=.45,kulak=.5+.4*g,pit=.10+.30*g-.10*sm(L*.72,L*.80,q),kd=(.05*g,0,-.075-.215*g+.07*tk*g),kas=int(q>.5),goza=1-.3*g,yaw=sal(L*.88,.16,24,.25),kirpma=False);k0=(-1.05,.66,.36,-62,14,2.7);k1=(-1.04,.66,.38,-61,12,2.05)
        if q>.6: G.append(('sim1',-.80,-.06+.02*math.sin(t*20),.85,.6,L*.8,.6));G.append(('sim2',.80,-.06-.02*math.sin(t*20),.85,.7,L*.8,.6))
    elif n==7:
        s_=.12;koyg(tuv,TVG);koyg(kdar,W2,max(1-sm(0,.14,q),1e-3));puf_(dan,W2,L*.50);puf_(kgen,W2,s_);yer=uz(W2,YK,.80);g=sm(L*.55,L*.70,q);ku=dict(h=.8,kulak=.05,pit=.25-.12*g,yaw=.12*math.sin(q*3),rol=.14*g,agz=int(q>L*.55),goza=1.08);ust=q<L*.55;k0,k1=((-1.26,.86,.22,-98,45,5.1),(-1.28,.86,.22,-91,42,4.6)) if ust else ((-.98,.76,.36,-62,24,3.7),(-.98,.76,.34,-60,23,3.2));u=q/(L*.55) if ust else (q-L*.55)/(L*.45);ic('par',-.52,-.05,L*.55,99,.75);ic('par2',.56,.02,L*.62,99,.6);ic('kalp1',.60,.52,L*.70,99,.55)
    elif n==8:
        kes=L*.40
        if q<kes: koyg(tuv,TVG);koyg(dan,W2);koyg(kgen,W2);yer=uz(W2,YK,.80);g=sm(.05,.35,q)*(1-sm(.62,.85,q));ku=dict(h=.8-.25*g,kulak=.2+.6*(q>.7),pit=.05+.42*g,kd=(.02*g,0,-.075-.10*g),yaw=sal(kes*.86,.18,22),kas=int(q>.7));k0=(-1.05,.80,.34,-84,17,3.7);k1=(-1.05,.80,.34,-80,16,3.3);u=q/kes;ic('carpi',.60,.25,kes*.60,99,.62)
        else:
            disari=True;bas=BB;v=q-kes;T_=L-kes;u=v/T_;koyg(kok,(.49,-.50,.05),(.9,.9,.95+.18*math.sin(t*5)),math.radians(30));koyg(lek,(0,0,0));koyg(akp,(0,0,0));g=min(v/(T_*.74),1);A_=arr(1.02,1.28,0);B_=arr(.06,-.10,0);yer=lerp(A_,B_,g);y_=math.atan2(*(B_-A_)[[1,0]]);yon=y_;d_=np.linalg.norm(B_-A_);fr=sm(T_*.70,T_*.85,v)
            ku=dict(h=1.,kulak=.3,pit=.02+.30*fr,yaw=.05,agz=1,yuru=g*d_/OL+.25*fr,sog=.10*fr,rol=.05*math.sin(v*18)*(1-fr));yer=yer+arr(0,0,.05*abs(math.sin(v*11))*(1-fr));s0=kes+T_*.70;sp=[(s0,0),(s0+.14,1),(s0+.34,0),(s0+.48,1)];k0=(.62,.80,.62,-62,20,5.8);k1=(-.10,-.06,.36,-60,27,3.9)
    elif n==9:
        koyg(dan,W2);koyg(kgen,W2);koyg(tuv,TV);kes=L*.40;yer=uz(W2,YK,.80)
        if q<kes: ku=dict(h=1.,kulak=.05,pit=.03,yaw=.22,rol=.05*math.sin(q*4),uyku=True);k0=(-1.20,1.05,.50,-60,12,2.6);k1=(-1.20,1.05,.51,-59,11,2.35);u=q/kes;gizle(tuv,True)
        else: v=q-kes;u=min(v/(L*.42),1);ku=dict(h=.8,kulak=.85,pit=.02,yaw=-.75*sm(.1,.45,v),kas=1,goza=1.1,agz=int(v>.4));k0=(-1.05,.90,.42,-60,17,2.9);k1=(-1.60,1.02,.38,-61,25,4.6);koyg(kok,TV+arr(0,0,.36+.04*math.sin(t*4)),(1,1,.85+.15*math.sin(t*5)),YK+math.pi/2);ic('unlem',.66,.26,kes+.55,99,.55)
    elif n==10:
        koyg(tuv,TV+arr(-9,0,0));puf_(klo,W2+arr(-.35,.45,0),.06,.35);yer=arr(-.12,.62,0);yon=YK-.55;ku=dict(h=1.,kulak=.05,pit=-.10,yaw=-.35+.25*sm(L*.55,L*.75,q),rol=.16*sm(L*.4,L*.6,q),goza=1.08);k0=(-.50,.86,.60,-62,18,4.9);k1=(-.50,.86,.60,-60,17,4.6);ic('soru',.52,.42,L*.45,99,.75)
    elif n==11:
        koyg(mam,F1);koyg(tuv,TV);g=sm(.10,L*.52,q);pw=lerp(W2,W3,g)+arr(0,0,.28*math.sin(math.pi*g));koyg(kgen,pw);puf_(dan,W3-arr(0,0,0),L*.50)
        ek=2.6*sm(L*.54,L*.72,q);ele('el',pw+arr(.60+ek,-.02,.10),(0,0,math.pi-.05),1.1);y=sm(L*.35,L*.92,q);A_=uz(W2,YK,.80);B_=uz(W3,YK,.86);yer=lerp(A_,B_,y);d_=np.linalg.norm(B_-A_);v_=math.atan2(*(B_-A_)[[1,0]]);dn_=sm(L*.30,L*.40,q)*(1-sm(L*.86,L*.97,q));yon=lerp(YK,v_,dn_);ku=dict(h=.95,kulak=.15,yuru=y*d_/OL if 0<y<1 else None,pit=.05,yaw=0)
        k0=(-.70,.35,.35,-62,30,5.6);k1=(-.14,.0,.20,-61,33,9.0)
        z=zipla(q-L*.60)
        if z: m1=(W3+F1)/2;koyg(ok,(m1[0]+.10,m1[1],.30),(z[0]*.95,)*3,math.atan2(*(F1-W3)[[1,0]]))
        if q>L*.70: z=zipla(q-L*.70);m1=(W3+TV)/2;koyg(ok2,(m1[0],m1[1]-.12,.30),(z[0]*1.9,z[0]*1.2,z[0]*1.2),math.atan2(*(TV-W3)[[1,0]]))
    elif n==12:
        koyg(dan,W3);koyg(kgen,W3);kes=L*.50;yer=uz(W3,YK,.80)
        if q<kes: g=sm(.05,.35,q)*(1-sm(.60,.85,q));ku=dict(h=.8-.2*g,kulak=.15,pit=.0+.45*g,kd=(.02*g,0,-.075-.12*g),yaw=.0,goza=1.05);k0=(.50,-.80,.56,-62,18,3.7);k1=(.50,-.78,.58,-61,16,3.3);u=q/kes
        else: v=q-kes;lp=.5+.5*math.sin(v*15);ku=dict(h=.35,kulak=.05,pit=.50+.05*lp,kd=(.12,0,-.20),icer=.4+.8*lp,uyku=v>L*.18,kirpma=False);u=v/(L-kes);k0=(.52,-.88,.42,-60,17,3.0);k1=(.52,-.88,.40,-58,16,2.65);ic('kalp1',.60,.55,kes+.35,99,.62);ic('kalp2',-.60,.66,kes+.60,99,.5);hal[1].location=Vector(RB+W3+arr(0,0,.112));gizle(hal[1],False);hal[1].scale=(.30+.75*((v*2.4)%1),)*3
    elif n==13:
        koyg(dan,W3);koyg(kgen,W3);YN=arr(.88,.47,0)*.60;yer=uz(W3,YK,.60)+YN;g=sm(L*.28,L*.58,q);ku=dict(h=.75,kulak=.05,pit=.18-.12*sm(L*.6,L*.8,q),yaw=-.20,rol=.10*g,pati=(1.25*math.sin(math.pi*min(g/.7,1)/2)-.30*sm(.7,1,g)),uyku=q>L*.72,kirpma=False)
        r_=K.rot(YK);pp=yer+r_@arr(.36,.10,0)*OL;gl=sm(0,L*.24,q);ele('el',pp+arr(.88,.47,0)*(.20+1.2*(1-gl))+arr(.02,-.03,.055),(-math.pi/2,0,math.radians(-150)),1.05);k0=(.42+.40,-.62+.21,.32,-60,22,3.7);k1=(.40+.42,-.62+.22,.34,-58,21,3.2);ic('kalp1',.70,.78,L*.60,99,.62);ic('kalp2',-.66,.62,L*.74,99,.5)
    else:   # kapı önünde yağmuru izliyor; sonrası geri sarma (gerisar.py)
        yer=arr(KX-.20,1.26,0);yon=math.radians(146);ku=dict(h=.55,kulak=.15,yaw=-.55+1.95*sm(.15,.60,q),pit=-.02);k0=(KX-.12,1.50,.75,-72,15,4.2);k1=(KX-.12,1.50,.72,-73,14,3.8);u=min(q/max(L-GS,.1),1)
    # --- ışık ve kamera ---
    gizle(sah,not disari);gizle(oda,disari)
    sun.color=(1,.98,.93);so.rotation_euler=(math.radians(42),math.radians(-20),math.radians(-15)) if disari else (math.radians(38),math.radians(18),math.radians(-18))
    g=u*u*(3-2*u);k=[lerp(x,y,g) for x,y in zip(k0,k1)];hd=bas+arr(*k[:3]);az,e_=math.radians(k[3]),math.radians(k[4]);cd=arr(math.cos(az)*math.cos(e_),math.sin(az)*math.cos(e_),math.sin(e_));ds=k[5];cp=hd+ds*cd
    co.location=cp;co.rotation_euler=(Vector(hd)-Vector(cp)).to_track_quat('-Z','Y').to_euler();sg=np.cross(-cd,[0,0,1]);sg/=np.linalg.norm(sg);yk=np.cross(sg,-cd);RZ=az+math.pi/2
    # --- yavru ---
    if yer is None: gizle(kf,True);ko.hide_render=True
    else: P,R=yavru(t,bas+yer,yon,**ku)
    # --- sıçrama ---
    for m in(0,1):
        et=[q-s for s,x in sp if x==m and 0<=q-s<.62]
        if et and yer is not None:
            w=.10+.9*et[-1]/.62;c=bas+yer+R@(P['ayak'][m]*OL);p=Vector((c[0],c[1],.03));gizle(sic[m],w>.98);sic[m].location=p;sic[m].scale=(.55+.75*w,.55+.75*w,max(1.25*math.sin(math.pi*w**.75),.02));gizle(hal[m+2],False);hal[m+2].location=p+Vector((0,0,.006));hal[m+2].scale=(.5+1.5*w,)*3
    # --- yağmur ---
    for o,(q_,u_,f_,l_,h_) in zip(yag,YAG):
        o.hide_render=not disari
        if disari:
            y=((f_-t*h_*.8)%1)*2-1;p=cp-cd*q_+sg*u_*q_+yk*y*.33*q_;o.location=p
            o.hide_render=bool(p[2]<.05 or (yagis_ort is not None and np.hypot(*(p[:2]-bas[:2]-yagis_ort[0]))<yagis_ort[1] and p[2]<1.4))
    for o,f_,x_ in ddu:
        o.hide_render=disari
        if not disari: y=(f_-t*1.6)%1;o.location=Vector(RB+arr(KX+x_,1.96,.18+1.95*y))
    # --- ikonlar ---
    for ad,sx,sy,ol,s,e2,d in G:
        if q>=e2: continue
        z=zipla(q-s)
        if z is None: continue
        e=ES[ad];gizle(e,False)
        for o_ in [e,*e.children_recursive]: o_.visible_shadow=False
        uzk=ds-d;e.location=Vector(hd+cd*d+sg*sx*.16875*uzk+yk*(sy*.30*uzk+.010*math.sin(t*6)));e.rotation_euler=(0,(.25*math.sin(t*5) if ad.startswith('par') else 0),RZ);f=ol*uzk/3.4;e.scale=[max(x*f,1e-4) for x in z]
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
os.makedirs(OUT,exist_ok=True)
import time
if __name__=='__main__':
    son=int(math.ceil((Z[15]-GS)*FPS))
    for i in KARE:
        if i>=son or os.path.exists(f'{OUT}/k{i:04d}.png'): continue
        z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
