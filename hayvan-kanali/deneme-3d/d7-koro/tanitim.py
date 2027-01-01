"""Zırt Korosu: beş uzaylı yan yana. kullanım: tanitim.py ÇIKTI_KLASÖRÜ boy% örnek [tek kişi]"""
import sys,os
B7=os.path.dirname(os.path.abspath(__file__));A7=sys.argv[1:];sys.argv=['x',A7[0],'[]',A7[1],A7[2]]
s_=open(B7+'/../d4-zirt-1/film.py').read().split("# =================== NİNE, DEDE")[0].replace("os.path.dirname(os.path.abspath(__file__))","'%s/../d4-zirt-1'"%B7);s_=s_.replace("# saman ve tarla","ORT=set(bpy.data.objects)\n# saman ve tarla",1);exec(s_)
ESKI=[o for o in bpy.data.objects if o not in ORT and o.type not in('LIGHT','CAMERA')]
for o in ESKI: o.hide_render=True
for o in ORT:
    if o.type=='MESH' and len(o.data.vertices)==4 and (o.matrix_world.translation.y>2 or o.location.y>2): o.hide_render=True
random.seed(1);duzlem(40,20,(0,9,6),isik('A9DCF3'),(math.pi/2,0,0));duzlem(40,14,(0,1.9,-.03),isik('8CC26A'))
def terlik(c,c2): return lambda:(kure(.13,(0,0,0),duz('F0C987'),.011,(.80,1.75,.22)),(lambda o:(kes(o,(0,0,0),(0,0,-1)),kes(o,(0,.055,0),(0,1,0))))(kure(.125,(0,-.085,.005),duz(c),.012,(.92,1.02,.85))),kure(.040,(0,-.10,.120),duz(c2),.008))
def uzayli(x,y,sc,renk,acik,kasr,terl_,govde=(1.05,.9,1.25),kafa=(1.10,.92,.98),kz=1.02,gr=.150,ga=.175,gz=0.,iris='2F3E9E',bak_=(0,0),kapali=0.,agz_='ac',agb=(1.2,1.),agy=-.245,kollar=None,kasac=(0,0),aks=(),yan=(0,0,0),kulak=True,kasz=.215):
    T=duz(renk);T2=duz(acik);r=bosl7();r.location=(x,y,0);r.scale=(sc,)*3
    grup(lambda:(kure(.20,(0,-.02,.46),T,.014,govde),[boru([(s*.10*govde[0],0,.30),(s*.12*govde[0],-.01,.08)],.058,T,.012) for s in(-1,1)]),par=r)
    for s in(-1,1): grup(terlik(*terl_),(s*.145*max(1,govde[0]*.9),-.08,.035),s=1.45,par=r)
    f=grup(lambda:(kure(.44,(0,0,0),T,.016,kafa),[(yanak(s*.315*kafa[0]/1.1,-.290-(.05 if kafa[0]>1.2 else 0),-.19,.060,'FF9FB8'),kulak and kure(.095,(s*.47*kafa[0]/1.1,0,.01),T,.011,(.9,.6,1.2)),kure(.040,(s*.30*kafa[0]/1.1,-.325,.22*kafa[2]),T2,0,(1,.3,.8))) for s in(-1,1)]),(0,0,kz),yan,par=r)
    G=[egoz(s*ga,-.345,gz,gr,iris,s*.34,f) for s in(-1,1)];bak(G,*bak_,kapali)
    for s in(-1,1): grup(lambda s=s:kas(0,0,0,.060,-s*kasac[0],kasr,.014,.016),(s*(ga+.015),-.385,kasz+kasac[1]),par=f)
    a=grup(lambda:agiz(0,0,.072,'ac') if agz_=='ac' else agiz(0,0,.060,agz_),(0,-.405,agy),par=f);a.scale=(agb[0],1,agb[1])
    for P in kollar: k=Kol(.046,T,T,.062,r,parmak=True);k.poz(P)
    return r,f,T,T2
def bosl7(): e=bpy.data.objects.new('u',None);S.collection.objects.link(e);return e
def top(p,r,c,k=.010): return kure(r,p,isik(c),k)
def zirt(x):
    r,f,T,T2=uzayli(x,-.1,1.,'5FD6C2','8FEADB','2C7F74',('3D7BD9','E4574F'),bak_=(0,.05),kasac=(.02,.02),agz_='gul',agb=(1.3,1.3),agy=-.215,kollar=[[(.19,-.02,.56),(.42,-.20,.50),(.52,-.44,.66)],[(-.19,-.02,.56),(-.40,-.02,.46),(-.20,-.20,.40)]])
    grup(lambda:(kes(donel([(.215,.27),(.245,.36),(.235,.52),(.175,.66),(.16,.66),(.22,.52),(.225,.36),(.20,.27)],(0,-.01,0),duz('6B4A33'),.011,48),(0,-.155,0),(0,-1,0)),donel([(.185,.27),(.222,.27),(.222,.35),(.185,.35)],(0,-.015,0),duz('D6402F'),.009,48)),par=r)
    for s in(-1,1): grup(lambda s=s:(boru([(0,0,0),(s*.06,-.01,.18),(s*.15,-.03,.30)],.020,T,.010,.7),top((s*.16,-.03,.33),.062,'FFE27A')),(s*.17,0,.38),par=f)
    grup(terlik('3D7BD9','E4574F'),(.53,-.50,.84),(1.35,0,.25),1.15,par=r)   # koro şefinin değneği: terlik
    # köy kasketi
    grup(lambda:(kes(kure(.33,(0,.02,.35),duz('7A6A58'),.012,(1.10,1.05,.50)),(0,0,-.02),(0,0,-1)),kure(.20,(0,-.27,.345),duz('65574A'),.010,(1.2,.85,.20))),(0,0,0),par=f)
def gum(x):
    r,f,T,T2=uzayli(x,.12,1.30,'F2903F','FFC07A','8A4515',('5B8C3A','FFD34A'),govde=(1.55,1.2,1.35),kafa=(1.28,.95,.84),kz=.98,gr=.105,ga=.165,gz=.06,iris='5A3A22',bak_=(0,0),kasac=(.018,.02),agb=(2.0,1.25),agy=-.17,kollar=[[(.27,-.02,.58),(.50,-.18,.52),(.46,-.44,.72)],[(-.27,-.02,.58),(-.50,-.18,.46),(-.36,-.46,.52)]],kasz=.20)
    for s in(-1,1): grup(lambda s=s:(boru([(0,0,0),(s*.09,0,.10),(s*.10,0,.24)],.050,T,.011,.55),top((s*.10,0,.27),.050,'FF6B4A')),(s*.27,0,.28),par=f)
    def davul():
        o=donel([(0,-.13),(.25,-.13),(.265,-.11),(.265,.11),(.25,.13),(0,.13)],(0,0,0),duz('B23A2E'),.013,48);q=donel([(0,.131),(.235,.131),(.235,.142),(0,.142)],(0,0,0),duz('FFF3DC'),.008,48)
        for i in range(12): a=i*math.pi/6;boru([(.27*math.cos(a),.27*math.sin(a),-.11),(.27*math.cos(a+.26),.27*math.sin(a+.26),.11)],.010,duz('FFE0A0'),0)
    grup(davul,(.0,-.40,.43),(math.pi/2+.0,0,0),.92,par=r);boru([(-.22,-.16,.70),(-.05,-.30,.62),(.20,-.34,.50)],.022,duz('6B4A33'),.008).parent=r
    grup(lambda:(boru([(0,0,-.10),(0,-.02,.16)],.020,duz('8E5A35'),.008),kure(.055,(0,-.02,.20),duz('FFF3DC'),.009)),(.46,-.47,.74),(0,.35,0),par=r)
def cirt(x):
    r,f,T,T2=uzayli(x,-.45,.66,'FFD93B','FFF0A0','9A7410',('E4574F','FFFFFF'),govde=(.85,.8,1.15),kafa=(.92,.88,1.16),kz=1.06,gr=.165,ga=.170,gz=.12,iris='3F7F4A',bak_=(0,.15),kasac=(.03,.14),agb=(2.1,2.5),agy=-.22,kollar=[[(.16,-.02,.56),(.38,-.16,.70),(.56,-.30,.96)],[(-.16,-.02,.56),(-.38,-.16,.70),(-.56,-.30,.96)]],kasz=.28)
    grup(lambda:(boru([(0,0,0),(.09,0,.10),(-.08,0,.20),(.08,0,.30),(0,0,.42)],.022,T,.010,.8),top((0,0,.46),.070,'FF5A4A')),(0,0,.48),par=f)
    grup(lambda:(kure(.07,(-.085,0,0),duz('E4574F'),.010,(1.25,.6,.9)),kure(.07,(.085,0,0),duz('E4574F'),.010,(1.25,.6,.9)),kure(.040,(0,-.03,0),duz('B23A2E'),.008)),(0,-.215,.60),par=r)
def miril(x):
    r,f,T,T2=uzayli(x,-.05,.98,'B48AE8','D6BBFA','5A3A8E',('FF9CC4','FFFFFF'),govde=(1.15,.95,1.2),kafa=(1.14,.94,.94),kz=.97,gr=.150,ga=.180,gz=-.01,iris='5A3A8E',bak_=(0,-.25),kapali=.0,kasac=(-.02,-.03),agz_='ac',agb=(.75,1.0),agy=-.27,kollar=[[(.20,-.02,.54),(.36,-.16,.46),(.16,-.36,.44)],[(-.20,-.02,.54),(-.36,-.16,.50),(-.14,-.36,.56)]],yan=(.06,.22,0),kasz=.20)
    # inik göz kapakları
    for s in(-1,1):
        o=kure(.166,(s*.180,-.340,-.01),T,.010,(1.03,.80,1.03));kes(o,(0,-.0,.0),(0,0,-1));o.parent=f;o.rotation_euler=(.10,0,s*.34)
    for s in(-1,1): grup(lambda s=s:(boru([(0,0,0),(s*.12,-.02,.10),(s*.22,-.05,-.02)],.022,T,.010,.7),top((s*.235,-.05,-.07),.058,'E6D2FF')),(s*.27,0,.30),par=f)
    def takke():
        for i,(a,b) in enumerate((((.36,.0),(.33,.11)),((.33,.11),(.26,.22)),((.26,.22),(.16,.33)),((.16,.33),(.07,.42)))): o=donel([(a[0]-.01,a[1]),a,b,(b[0]-.01,b[1])],(0,0,0),duz(['5AA9E6','FFFFFF'][i%2]),.010,48);o.location.x=.03*i
        boru([(.11,0,.40),(.24,-.02,.40),(.33,-.05,.26)],.055,duz('5AA9E6'),.011,.6);kure(.075,(.345,-.06,.20),duz('FFFFFF'),.010);donel([(.33,-.03),(.385,-.02),(.39,.03),(.33,.05)],(0,0,0),duz('FFFFFF'),.011,48)
    grup(takke,(0,.02,.245),par=f)
    grup(lambda:kutu((.46,.15,.34),(0,0,0),duz('FFF6EA'),.07,.012),(.02,-.33,.44),(0,.18,0),par=r)
    for j,(a,b,c) in enumerate(((.30,1.72,.075),(.50,1.96,.105))): grup(lambda:[boru([p,q],.020,isik('FFFFFF'),.010) for p,q in(((-c,0,c),(c,0,c)),((c,0,c),(-c,0,-c)),((-c,0,-c),(c,0,-c)))],(a,-.2,b),(0,-.12,0),par=r)
def sip(x):
    r,f,T,T2=uzayli(x,-.25,.84,'5AA9F0','A9D6FF','1F4F8A',('F2C14E','E4574F'),govde=(.95,.85,1.2),kafa=(1.05,.92,1.0),kz=1.02,gr=.190,ga=.190,gz=.0,iris='2FA0A0',bak_=(-.1,.15),kasac=(.040,.06),agz_='ters',agb=(1.5,1.6),agy=-.27,kollar=[[(.18,-.02,.56),(.34,-.14,.48),(.12,-.36,.48)],[(-.18,-.02,.56),(-.34,-.14,.44),(-.08,-.36,.44)]],kasz=.26)
    grup(lambda:donel([(.235,0),(.17,.10),(.09,.22),(.03,.36),(0,.42)],(0,0,0),T,.014,48),(0,0,.355),par=f);grup(lambda:(boru([(0,0,0),(.03,0,.08),(.10,-.02,.13)],.018,T,.009),top((.13,-.02,.12),.055,'CFF3FF')),(0,0,.75),par=f)
    for s in(-1,1):
        boru([(s*.24,-.475,-.10),(s*.275,-.45,-.20),(s*.28,-.41,-.30)],.026,isik('BFEBFF'),.007,1.3).parent=f;kure(.045,(s*.30,-.43,-.37),isik('BFEBFF'),.008,(1,.7,1.2)).parent=f
    grup(lambda:kutu((.20,.02,.22),(0,0,0),duz('FFFFFF'),.008,.010),(.02,-.37,.34),(0,.12,0),par=r)
K=[gum,miril,zirt,sip,cirt];X=[-2.10,-.98,0.,1.02,1.80]
for f_,x in zip(K,X): f_(x)
for o in bpy.data.objects:
    if o.type not in('LIGHT','CAMERA','EMPTY'): o.visible_diffuse=False;o.visible_glossy=False
S.render.resolution_x,S.render.resolution_y=1920,1180;S.cycles.use_adaptive_sampling=False
kamera((-.28,0,1.0),-90,4,5.9);S.camera.data.sensor_height=30;S.camera.data.sensor_fit='VERTICAL'
os.makedirs(A7[0],exist_ok=True);S.render.filepath=A7[0]+'/koro.png';bpy.ops.render.render(write_still=True);print('TAMAM')
from PIL import ImageFont
from bpy_extras.object_utils import world_to_camera_view as wv
im=Image.open(A7[0]+'/koro.png').convert('RGB');d=ImageDraw.Draw(im);q=im.width/1920;F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',int(64*q))
for x,y,ad,c in zip(X,(.12,-.05,-.1,-.25,-.45),('Güm','Mırıl','Zırt','Şıp','Cırt'),('FFC07A','D6BBFA','8FF3E3','A9D6FF','FFE25A')):
    p=wv(S,S.camera,Vector((x,y-.3,0)));d.text((p.x*im.width,im.height-58*q),ad,font=F,fill='#'+c,anchor='mm',stroke_width=max(1,int(8*q)),stroke_fill='#1B1230')
im.save(A7[0]+'/koro.png')
