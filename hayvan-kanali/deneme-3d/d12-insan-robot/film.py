"""Hareketli deneme: film.py ÇIKTI "[kareler]" boy% örnek STİL(1|2) kafalar.npz insan.npz"""
import sys,os,json
Q_=sys.argv[1:];KR=eval(Q_[1]);ST=int(Q_[4]);BF=os.path.dirname(os.path.abspath(__file__));KF=dict(__import__('numpy').load(Q_[5]).items())
s=open(BF+'/kare.py').read().split("kamera(*KAM)")[0]
def d(a,b,n=1):
    global s;assert a in s,a;s=s.replace(a,b,n)
LID=[];TEN=[''];TEL={};SIM=[''];HB={};KL={};DUR=(-.25,.15,.5,.85,1.2) if ST==1 else (-.40,.0,.35,.7,1.05)
# ağız ve boğaz içi ayrı
d("def ic(ac,isk):","""def bogaz_ic(isk,z0,z1,y,r,alt,o_=1.):
    kalin([(0,y,z1-.01),(0,y+.02,alt)],[r*.9,r],bo('E0567C',parla=.2))
    for j in range(4): z=z1-.025-.045*j;boru([((r+.008)*math.cos(a),y+.01+(r+.008)*math.sin(a),z) for a in[2*math.pi*k/20 for k in range(21)]],.012,bo('FFC2D4',parla=.5),0)
    for k,(x,c,f) in enumerate(((-.062,isk,0),(.0,'FFF6C0',2.1),(.062,isk,4.2))):
        Q=[(x*o_,y-.095,z0+(z1-z0)*i/12) for i in range(13)];P=[boru(Q,.024*o_,mk('cz'+c,c,kenar='FFFFFF',parla=1.,kg=.9),0),boru([(a,b-.024,d) for a,b,d in Q],.007,isik('FFFFFF'),0)];TEL.setdefault(SIM[0],[]).append((P,Q,f))
    for z in(z0,z1): kure(1,(0,y-.05,z),bo('E0567C',parla=.2),0,(.110*o_,.085,.026))
def ic(ac,isk):""")
i=s.index("def gozler(")
s=s[:i]+'''def ic_ag(ac):
    h=.055+.085*ac;T=bo('FF6F96',parla=.25)
    if ac<-.1: return
    k=min(1,h/.10);boru([(.118*math.sin(u),-.300+.10*(1-math.cos(u)),-.200+.028*math.sin(u)**2+.01*(1-k)) for u in[-1.1+.22*j for j in range(11)]],.026*k,bo('FFFFFF',parla=.6),0)
    kure(1,(0,-.215,-.175-h*.84),T,0,(.108*(.7+.3*k),.135,.058*k));kure(1,(0,-.20,-.175-h*.62),T,0,(.085,.06,.045*k));boru([(0,-.335,-.175-h*.62),(0,-.25,-.175-h*.42)],.005,bo('D8466F'),0)
def ic_bog(isk): kalin([(0,.03,-.36),(0,.02,-.47)],[.085,.070],bo('FF6F96',parla=.25));bogaz_ic(isk,-.475,-.695,.02,.072,-.95)
'''+s[i:]
d("def kar(h,g)","    LID.append([kure(.150,(s*.165,-.285,.055),bo(TEN[0]),0,(1,1.14,1.05)) for s in(-1,1)]+kirpik(-.165,-.462,.04,.10)+kirpik(.165,-.462,.04,.10))\ndef kar(h,g)")
def kirpik(x,y,z,r): return [boru([(x-r,y+.045,z+.01),(x-r*.5,y,z-.025),(x,y-.014,z-.035),(x+r*.5,y,z-.025),(x+r,y+.045,z+.01)],.010,bo('2A1420'),0)]
# kol: omuzdan dönen grup
d("def kisi(","""_kol=kol
def kol(P,kum,ten,ad,rot,s,man,r=1.): p0=P[0];KL.setdefault(SIM[0],[]).append(grup(lambda:_kol([tuple(a-b for a,b in zip(p,p0)) for p in P],kum,ten,ad,rot,s,man,r),None,p0))
def kisi(""")
d("    def f():\n        ag('g_'+k","    def f():\n        SIM[0]=k;TEN[0]=ten\n        ag('g_'+k")
i=s.index("            o=ag('k_'+k");j=s.index("        q=grup(kf")
s=s[:i]+'''            G_=[]
            for i,a_ in enumerate(DUR):
                def dr():
                    n=f'{ST}{k}{i}';Z_=KF;me=bpy.data.meshes.new(n);me.from_pydata(Z_[n+'_v'].tolist(),[],Z_[n+'_f'].tolist());yeni(n,me,mk('c'+ten,ten,True,'FFF0D0',kg=.45),0);me.attributes.new('ag','FLOAT','POINT').data.foreach_set('value',Z_[n+'_a']);ic_ag(a_)
                G_.append(grup(dr))
            ic_bog(isk);gozler(iris,*bak_,kas,ky,kadin=kad);bas();HB[k]=dict(d=G_,l=LID[-1])
'''+s[j:]
d("for o in q.children_recursive]","for o in q.children_recursive];HB[k]['q']=q")
if ST==1:
    d("mat('ADD',.16,","mat('ADD',.25,")
    d(",.405)",",.125)");d("(0,0,.38),kafarot,1.68","(0,-.02,.10),kafarot,1.28")
    i=s.index("        at=n.new('ShaderNodeAttribute')");j=s.index("        t=n.new('ShaderNodeTexCoord')");blok=s[i:j];s=s[:i]+s[j:]
    blok=blok.replace("((.013,kar(h,.70)),(.0,'7E1636'))","((.013,{'FFA3C0':'E0244F'}.get(h,'D9607E')),)");k_="        gg=n.new('ShaderNodeNewGeometry')";assert k_ in s
    s=s.replace(k_,"        son=v.outputs[0]\n"+blok+k_).replace("l.new(v.outputs[0],u.inputs[1])","l.new(son,u.inputs[1])")
    d("# ---- fon","exec(open(BI+'/stil1.py').read())\n# ---- fon")
    d("exec(open(BI+'/dizilis.py').read())","""D_=open(BI+'/dizilis.py').read()
for a,b in(("(0,-.6,-1.22),(0,0,0),1.06","(0,-.6,-.80),(0,0,0),1.06"),("(.98,.9,.30),(0,0,0),.90","(.92,.9,.42),(0,0,0),.95"),("(-1.0,.9,.34),(0,0,0),.90","(-.94,.9,.42),(0,0,0),.95"),("(.02,2.0,1.50)","(.02,2.0,1.45)"),("KAM=((0,-.3,.16),-90,1,10.3)","KAM=((0,-.3,.20),-90,1,8.9)"),("R_(9))","R_(16))")): assert a in D_,a;D_=D_.replace(a,b)
exec(D_)""")
sys.argv=['x',Q_[0],Q_[2],Q_[3],Q_[6]];__file__=BF+'/kare.py';exec(s)
J=json.load(open(BF+'/ses5.json'));B=J['B'];SE=dict(solist='cay',kadin='bardak',bas='tencere',genc='cezve');KG={}
for k,h in HB.items():
    g=h['q'].parent;KG[k]=g;h['g0']=(tuple(g.location),g.scale[0]);h['q0']=(tuple(h['q'].location),tuple(h['q'].rotation_euler))
kamera(*KAM);co=S.camera;os.makedirs(Q_[0],exist_ok=True)
def kam(h,d): e=math.radians(1);h=arr(*h);p=h+d*arr(0,-math.cos(e),math.sin(e));co.location=p;co.rotation_euler=(Vector(h)-Vector(p)).to_track_quat('-Z','Y').to_euler()
YAK=((0,-.5,-.52),5.9) if ST==2 else ((.02,-.5,-.45),5.5)
for i in KR:
    t=i/30;v=t/B;f=v%1;z_=math.exp(-5*f);yon=math.cos(math.pi*v)
    for j,(k,h) in enumerate(HB.items()):
        a=max(J['ag'][SE[k]][i],.85*(i<2));p,sc=h['g0'];g=KG[k];x=-1 if j%2 else 1;zip_=abs(math.sin(math.pi*v))
        g.location=(p[0]+.035*yon*x,p[1],p[2]+.07*zip_);g.rotation_euler=(0,.030*yon*x,0);g.scale=(sc*(1+.025*z_),sc,sc*(1-.030*z_))
        q=h['q'];l,r=h['q0'];q.location=(l[0],l[1],l[2]+.02*zip_);q.rotation_euler=(r[0]-.05*a+.05*z_,r[1]+.075*yon*x,r[2]+.05*math.sin(math.pi*v/2+j))
        n=min(4,int(a*4.99)) if a>.18 else 0
        for m,G in enumerate(h['d']): gizle(G,m!=n)
        kp=(i+37+j*17)%78<4
        for o in h['l']: o.hide_render=not kp
        for P,Q,fz in TEL[k]:
            for o,dy in zip(P,(0,-.024)):
                for u,(b,c) in enumerate(zip(o.data.splines[0].bezier_points,Q)): b.co=(c[0]+.040*a*math.sin(fz+u*1.35+i*2.1)*math.sin(math.pi*u/12),c[1]+dy,c[2])
        for m,g2 in enumerate(KL[k]): s_=1 if g2.location.x>0 else -1;on=1 if k!='genc' else .6;g2.rotation_euler=(-.10*z_*on,s_*(.02-.16*math.sin(math.pi*v+m*(k=='genc')*math.pi)*on),0)
    if v<4: kam((0,-.3,KAM[0][2]),KAM[3]-.5*v/4)
    else: kam(YAK[0],YAK[1]-.35*(v-4)/4)
    S.render.filepath=Q_[0]+'/k%04d.png'%i;bpy.ops.render.render(write_still=True)
print('TAMAM')
