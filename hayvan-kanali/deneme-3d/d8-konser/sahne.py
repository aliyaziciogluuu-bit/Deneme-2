"""Zırt Korosu konseri: akşam, köy meydanı, tahta sahne. Karakterler d7-koro/film.py'den (çamursuz). Sahne x=KS."""
B8=os.path.dirname(os.path.abspath(__file__))
exec(open(B8+'/../d7-koro/film.py').read().split("CM=duz('7A5230')")[0].replace("os.path.dirname(os.path.abspath(__file__))","'%s/../d7-koro'"%B8))
KS=90.;C={}
for ad,fn,s in(('gum',gum,.66),('sip',sip,.66),('miril',miril,.60),('zirt',zirt,.64),('cirt',cirt,.66)): fn(0);c=C[ad]=AK[-1];c['s']=c['r'].scale[0]*s
Z3=[o for o in C['miril']['r'].children if o.location.z>1.6];TRL=[o for o in C['zirt']['r'].children if abs(o.location.x-.53)<.005 and abs(o.location.z-.84)<.005][0];TKM=[o for o in C['gum']['r'].children if o.location.x>.4 and o.type=='EMPTY' and abs(o.location.z-.74)<.01][0]
def meydan():
    im=Image.new('RGB',(64,1024));d=ImageDraw.Draw(im);a,b,c=(38,34,92),(122,70,140),(255,158,110)
    for y in range(1024):
        g=y/1023;p,q,u=(a,b,g/.62) if g<.62 else (b,c,(g-.62)/.38);d.line([(0,y),(64,y)],fill=tuple(int(p[i]+(q[i]-p[i])*u) for i in range(3)))
    duzlem(14,7.5,(0,7,3.3),resm('aksam',im,True),(math.pi/2,0,0))
    for x,y,r,k in((-2.6,6.2,2.2,'4A3F7A'),(2.4,6.3,2.5,'54478A'),(0,6.0,1.9,'40366C')): kure(r,(x,y,-.7),isik(k),0,(1.5,.2,.9))
    random.seed(4)
    for x,z in((-1.9,1.18),(-1.15,1.02),(1.35,1.10),(2.1,1.25)):   # uzak köy evleri
        kutu((.46,.1,.34),(x,5.6,z),isik('7C5A86'),.01,.008);o=donel([(0,.0),(.36,0),(0,.26)],(x,5.55,z+.17),isik('B2506A'),.008,4);o.rotation_euler=(0,0,math.pi/4);kutu((.10,.02,.12),(x,5.53,z),isik('FFD98A'),0,0)
    kure(.34,(1.35,6.7,4.5),isik('F2DC9C'),0)
    for i in range(26): kure(random.uniform(.014,.030),(random.uniform(-2.6,2.6),6.8,random.uniform(3.0,6.2)),isik('FFFFFF'),0)
    im=Image.new('RGB',(1200,900),'#B9794A');d=ImageDraw.Draw(im)
    for y in range(0,900,100): d.rectangle([0,y,1200,y+94],fill=random.choice(['#C4844F','#BA7A48','#CB8C58']));d.line([(0,y+97),(1200,y+97)],fill='#7A4B2C',width=7)
    duzlem(3.4,2.6,(0,-.6,.0),resm('tahta',im));kutu((3.4,.10,.34),(0,-1.93,-.17),duz('8E5A35'),.01,.013);duzlem(16,10,(0,1,-.36),isik('3F6B4A'))
    for s in(-1,1): boru([(s*1.28,.55,0),(s*1.28,.55,2.9)],.055,duz('8E5A35'),.012)
def isikl(x0,z0,x1,z1,sark,y,n=9):
    P=[(lerp(x0,x1,i/n),y,lerp(z0,z1,i/n)-sark*4*(i/n)*(1-i/n)) for i in range(n+1)]
    for p,q in zip(P,P[1:]): boru([p,q],.010,isik('2B2140'),0)
    for i,p in enumerate(P[1:-1]): kure(.058,(p[0],p[1]-.02,p[2]-.07),isik(['FFE27A','FF8A6B','8FF3E3','FFB3D1'][i%4]),.009,(.9,.9,1.15))
grup(lambda:(meydan(),isikl(-1.28,2.9,1.28,2.9,.34,.5),isikl(-1.9,3.35,1.28,2.9,.22,.9,8)),(KS,0,0))
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE';S.cycles.use_adaptive_sampling=False
for o in bpy.data.objects:
    if o.type in('LIGHT','CAMERA'): continue
    k=o
    while k.parent: k=k.parent
    if k not in[c['r'] for c in C.values()] and not(k.type=='EMPTY' and abs(k.location.x-KS)<.01): o.hide_render=True
def yuz(c,bx=0,bz=.05,kp=0,bu=1.,m=0,ks=0,ss=0,ters=False):
    """göz, kaş, ağız, yanak"""
    bak(c['G'],bx,bz,kp,bu);ac=m>.12;gizle(c['a'],not ac);gizle(c['kp'],ac);c['kp'].rotation_euler=(0,math.pi if ters else 0,0);gx=c['agb'][0];c['a'].scale=(max(1,gx*.85)*(.75+.3*m),1,1.5*(.25+.85*m))
    for o in c['ks']: o.location.z=c['kz']+ks
    for o in c['ss']: gizle(o,ss<.15);o.scale=(max(.05,ss),)*3
