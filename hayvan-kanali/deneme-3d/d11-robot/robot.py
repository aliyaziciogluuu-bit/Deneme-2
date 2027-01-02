"""Robot Korosu: cam boğazlı, dili ve ses telleri görünen kendi robotlarımız. robot.py ÇIKTI boy% örnek"""
import sys,os,math
A_=sys.argv[1:];BR=os.path.dirname(os.path.abspath(__file__));sys.argv=['x',A_[0],'[]',A_[1],A_[2]]
exec(open(BR+'/../d2-kaptas/film.py').read().split("# ================= KÖY MEYDANI")[0].replace("os.path.dirname(os.path.abspath(__file__))","'%s/../d2-kaptas'"%BR))
exec("def cam_mat"+open(BR+'/../d4-zirt-1/film.py').read().split("def cam_mat")[1].split("def egoz")[0])
exec("def kamera"+open(BR+'/../d3-karakterler/ciz.py').read().split("def kamera")[1].split("def buhar")[0])
so.rotation_euler=(math.radians(50),math.radians(-14),math.radians(-24))
def yuv(P,n=3):   # köşe yuvarlama (Chaikin)
    for _ in range(n):
        Q=[P[0]]
        for a,b in zip(P,P[1:]): Q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        P=Q+[P[-1]]
    return P
def halka(rx,ry,z,r,m,k=.0,y0=0,a0=0,a1=2*math.pi,n=24): return boru([(rx*math.cos(a0+(a1-a0)*i/n),y0+ry*math.sin(a0+(a1-a0)*i/n),z) for i in range(n+1)],r,m,k)
def goz(x,y,z,r,iris,bx,bz):
    kure(r,(x,y,z),isik('FFFFFF'),.014,(1,.35,1.08));kure(r*.60,(x+bx*r,y-r*.30,z+bz*r),isik(iris),0,(1,.25,1.05));kure(r*.36,(x+bx*r*1.05,y-r*.43,z+bz*r),isik('17101A'),0,(1,.25,1.05));kure(r*.17,(x+bx*r-.16*r,y-r*.53,z+bz*r+.24*r),isik('FFFFFF'),0,(1,.3,1));kure(r*.08,(x+bx*r+.18*r,y-r*.53,z+bz*r-.16*r),isik('FFFFFF'),0,(1,.3,1))
def agiz(y,z,w,h,rim,dis=True):
    """koyu ağız boşluğu, metal kenar, üst diş, oluklu dil, küçük dil"""
    kure(1,(0,y,z),isik('5A1428'),0,(w,.05,h));kure(1,(0,y-.02,z+h*.10),isik('2E0817'),0,(w*.80,.05,h*.66))
    boru([(w*math.cos(a),y-.05,z+h*math.sin(a)) for a in[2*math.pi*i/40 for i in range(41)]],.022,rim,.012)
    kure(1,(0,y-.055,z-h*.50),duz('FF6F91'),.008,(w*.66,.07,h*.42));kure(1,(0,y-.085,z-h*.20),duz('FF6F91'),0,(w*.48,.05,h*.30))
    boru([(0,y-.128,z-h*.10),(0,y-.135,z-h*.38),(0,y-.126,z-h*.66)],.007,isik('C93F66'),0)
    boru([(0,y-.07,z+h*.72),(0,y-.075,z+h*.40)],.016,duz('FF8FA8'),.006);kure(.030,(0,y-.078,z+h*.34),duz('FF8FA8'),.006)
    if dis:
        for s in(-1,1): kutu((w*.42,.05,h*.26),(s*w*.215,y-.065,z+h*.72),isik('FFFDF4'),.018,.007)
def bogaz(z0,z1,r,isk,ac=.5):
    """cam boru: arkada koyu iç, altta soluk borusu, üstte dil kökü, ortada parlak ses telleri"""
    h=z1-z0;d=donel([(r*.97,z0),(r*.97,z1)],(0,0,0),isik('241B52'),0);kes(d,(0,0,0),(0,-1,0));donel([(r,z0),(r,z1)],(0,0,0),cam_mat('9FE8FF',.13),0)
    for s in(-1,1): boru([(s*r,0,z0),(s*r,0,z1)],.013,isik('2B1D1A'),0)
    zc=z0+h*.46;a_=r*.66;b_=h*.27
    for i,(k,c) in enumerate(((1.28,'4A2A78'),(1.12,isk))): kure(1,(0,.05-.02*i,zc),isik(c),0,(a_*k,.02,b_*k))
    boru([(0,0,z0),(0,0,z0+h*.17)],r*.50,duz('E0567C'),.009);boru([(0,0,z1-h*.19),(0,-.02,z1+.02)],r*.54,duz('FF6F91'),.009)
    for z in(z0+h*.06,z0+h*.14): halka(r*.53,r*.53,z,.013,isik('FFC2D2'),0)
    kure(1,(0,-.03,zc),isik('FFFBE0'),0,(a_*.62,.02,b_*.90))
    for s in(-1,1):   # iki ses teli
        boru([(s*a_*.16,-r*.45,zc+b_*.98),(s*a_*(.16+.78*ac),-r*.5,zc),(s*a_*.16,-r*.45,zc-b_*.98)],r*.135,duz('FF3D70'),.010)
        boru([(s*a_*.20,-r*.62,zc+b_*.80),(s*a_*(.17+.76*ac),-r*.66,zc),(s*a_*.20,-r*.62,zc-b_*.80)],r*.030,isik('FFC9D8'),0)
    boru([(-r*.76,-r*.70,z0+h*.14),(-r*.76,-r*.70,z1-h*.14)],.020,isik('FFFFFF'),0);boru([(r*.80,-r*.64,z0+h*.60),(r*.80,-r*.64,z1-h*.16)],.011,isik('FFFFFF'),0)
def yaka(z,r,m): donel([(0,z-.045),(r*1.18,z-.045),(r*1.24,z),(r*1.18,z+.045),(0,z+.045)],(0,0,0),m,.012)
def el(x,y,z,m,s=1,r=.085):
    kure(r,(x,y,z),m,.012)
    for a in(-.9,0,.9): boru([(x+r*.7*math.sin(a),y,z+r*.7*math.cos(a)),(x+r*1.75*math.sin(a),y-.02,z+r*1.75*math.cos(a))],r*.30,m,.010)
def kol(P,m,mel):
    boru(P,.048,m,.012)
    for i in range(1,8):
        g=i/8;k=min(int(g*(len(P)-1)),len(P)-2);f=g*(len(P)-1)-k;q=[lerp(a,b,f) for a,b in zip(P[k],P[k+1])];kure(.060,q,m,.008,(1,1,.55))
    el(*P[-1],mel)
ACIK='EAF2F7'
def teneke():   # solist: mercan, teneke kutu kafa
    R=duz('FF5A4D');G=duz(ACIK);kutu((1.06,.62,.80),(0,.05,-.62),R,.18,.016);[(boru([(s*.24,0,-1.0),(s*.26,0,-1.42)],.085,G,.012),kutu((.34,.46,.18),(s*.27,-.06,-1.46),R,.07,.013)) for s in(-1,1)];kutu((.56,.06,.30),(0,-.27,-.68),duz('FFE6B8'),.05,.010)
    for i,c in enumerate(('FFD23F','4FE0C0','7FB2FF')): kure(.055,(-.16+.16*i,-.31,-.68),isik(c),.009)
    yaka(-.19,.34,G);bogaz(-.15,.44,.34,'FFA51E',.70);yaka(.47,.34,G)
    kutu((1.24,.80,1.02),(0,0,1.02),R,.22,.018);kutu((1.06,.06,.84),(0,-.385,1.02),duz('FFD9C7'),.15,.010)
    for s in(-1,1): goz(s*.25,-.43,1.24,.195,'2F6BE0',-.10*s,.06);boru([(s*.10,-.50,1.50+.02),(s*.25,-.50,1.57),(s*.40,-.50,1.50)],.030,isik('7A1F1A'),.0);kutu((.13,.34,.34),(s*.68,0,1.05),G,.05,.014);halka(.0,.0,0,.001,G) if 0 else None;kure(.06,(s*.44,-.43,.95),isik('FF9C9C'),0,(1.2,.2,.75))
    agiz(-.43,.84,.27,.175,G);boru([(0,0,1.52),(0,0,1.74)],.030,G,.010);kure(.10,(0,0,1.82),isik('FFD23F'),.014)
    kol([(.50,0,-.34),(.80,-.12,-.30),(.92,-.28,.10),(.86,-.34,.42)],G,R);kol([(-.50,0,-.34),(-.80,-.12,-.30),(-.92,-.28,.10),(-.86,-.34,.42)],G,R)
def bidon():   # bas: iri mavi varil
    R=duz('3E7BFF');G=duz(ACIK);donel(yuv([(0,-1.75),(.62,-1.75),(.72,-.7),(.66,-.25),(.44,-.12),(0,-.10)]),(0,0,0),R,.016);halka(.71,.71,-.62,.035,G,.010)
    yaka(-.07,.33,G);bogaz(-.03,.36,.33,'2FD9AE',.95);yaka(.40,.33,G)
    donel(yuv([(0,.43),(.58,.43),(.70,.62),(.72,.95),(.62,1.24),(.34,1.40),(0,1.44)]),(0,0,0),R,.018)
    for s in(-1,1): goz(s*.22,-.62,1.08,.155,'7A3B12',.10*s,-.05);boru([(s*.07,-.68,1.27),(s*.34,-.62,1.33)],.040,isik('14306E'),0);kure(.09,(s*.74,0,.90),G,.012,(.7,1,1))
    agiz(-.70,.72,.33,.16,G,False);kure(.05,(0,0,1.50),G,.010)
def vida():   # tiz: uzun sarı
    R=duz('FFC62E');G=duz(ACIK);donel(yuv([(0,-1.75),(.34,-1.75),(.30,-.30),(.20,-.14),(0,-.12)]),(0,0,0),R,.016)
    yaka(-.08,.22,G);bogaz(-.04,.66,.22,'FF6AC8',.60);yaka(.70,.22,G)
    donel(yuv([(0,.73),(.30,.73),(.36,.84),(.36,1.52),(.30,1.64),(0,1.66)]),(0,0,0),R,.016);donel(yuv([(0,1.66),(.44,1.66),(.44,1.76),(.30,1.84),(0,1.86)]),(0,0,0),G,.014)
    for s in(-1,1): goz(s*.155,-.33,1.38,.14,'1E9E6A',0,.12);boru([(s*.07,-.42,1.60),(s*.24,-.38,1.62)],.022,isik('7A5200'),0)
    agiz(-.36,1.02,.155,.19,G)
def piko():   # minik: nane yeşili ampul kafa
    R=duz('35D6A6');G=duz(ACIK);kure(.36,(0,0,-.46),R,.014,(1,.9,1));yaka(-.16,.24,G);bogaz(-.12,.26,.24,'FFA51E',.7);yaka(.29,.24,G);[kure(.15,(s*.17,-.06,-.86),R,.012,(1,1.25,.6)) for s in(-1,1)];kure(.50,(0,0,.74),R,.016,(1.08,.92,.96))
    for s in(-1,1): goz(s*.19,-.42,.88,.165,'8A3FE0',.08,.10);boru([(s*.34,0,1.10),(s*.48,0,1.34)],.024,G,.009);kure(.07,(s*.50,0,1.40),isik('FF7AD1'),.011);kure(.05,(s*.33,-.42,.68),isik('FF9FB8'),0,(1.2,.25,.8))
    agiz(-.44,.58,.18,.135,G)
# ---- sahne
W1,H1=1080,1920;yy,xx=np.mgrid[0:H1,0:W1];r=np.hypot((xx-W1*.5)/W1,(yy-H1*.44)/H1*1.25);g=np.clip(1-r/.72,0,1)[...,None]**1.2;an=np.arctan2(yy-H1*.44,xx-W1*.5);isn=(.5+.5*np.sign(np.sin(an*11)))[...,None]*.16*g
P=np.array([44,24,84.])*(1-g)+np.array([196,92,190.])*g;P=P*(1+isn);duzlem(9.2,9.2*16/9,(0,3.2,.55),isres('fon',Image.fromarray(np.clip(P,0,255).astype('uint8'))),(math.pi/2,0,0))
ROB=dict(vida=grup(vida,None,(.88,.95,.50),(0,.07,-.06),.95),bidon=grup(bidon,None,(-.90,.70,.62),(0,-.07,.10),.90),teneke=grup(teneke,None,(0,-.35,.0),(0,-.035,0),1.0),piko=grup(piko,None,(.74,-.95,-.90),(0,.06,-.12),.82))
# sahne
kutu((6,3.4,.5),(0,.1,-1.83),duz('6A3FA0'),.03,.016);kutu((6,.06,.10),(0,-1.64,-1.62),duz('FFD23F'),.02,.010)
for i in range(7): kure(.085,(-1.35+.45*i,-1.70,-1.86),isik(('FFE27A','8FF3E3','FFB3D1')[i%3]),.012)
# mikrofon
boru([(-.62,-1.25,-1.6),(-.62,-1.25,-.62)],.030,duz('4A4560'),.010);kure(.15,(-.62,-1.25,-.44),duz('5B5675'),.014,(1,1,1.1));halka(.155,.155,0,.022,duz(ACIK),.006).location=(-.62,-1.25,-.50)
def nota(c): kure(.075,(0,0,0),isik(c),.011,(1.25,.5,.95));boru([(.08,0,.01),(.08,0,.32)],.016,isik(c),.008);boru([(.08,0,.32),(.17,0,.27),(.18,0,.16)],.020,isik(c),.008)
for x,z,c,a in((-1.18,-.62,'FFE27A',-.2),(-.98,2.28,'8FF3E3',.2),(-.55,2.12,'FFB3D1',-.1)): grup(lambda:nota(c),None,(x,.4,z),(0,a,0),1.1)
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False
kamera((0,-.3,.50),-90,2,8.0);os.makedirs(A_[0],exist_ok=True);S.render.filepath=A_[0]+'/robot.png';bpy.ops.render.render(write_still=True);print('TAMAM')
