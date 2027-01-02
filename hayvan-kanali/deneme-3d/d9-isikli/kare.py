"""Işıklı (içi görünen) Zırt ile röportaj, deneme karesi: kare.py ÇIKTI boy% örnek"""
import sys,os
A9=sys.argv[1:];B9=os.path.dirname(os.path.abspath(__file__));sys.argv=['x',A9[0],'[]',A9[1],A9[2]];__file__=B9+'/../d8-konser/sahne.py';exec(open(__file__).read())
I=open(B8+'/ilkkare.py').read().split('def koy')[1].split('\n');exec('def koy'+'\n'.join(I[:4]))
def hl(s): return tuple((int(s[i:i+2],16)/255)**2.2 for i in(0,2,4))+(1,)
MT={}
def mat(ad,ic,kenar,us=2.2,guc=1.,sey=0.):
    """iç koyu, kenar parlak ışıma; sey>0: saydamlık"""
    if ad in MT: return MT[ad]
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');w=n.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;p=n.new('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=us
    x=n.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=hl(ic);x.inputs[7].default_value=hl(kenar);l.new(w.outputs['Facing'],p.inputs[0]);l.new(p.outputs[0],x.inputs[0]);l.new(x.outputs[2],e.inputs[0]);e.inputs[1].default_value=guc
    if sey: t=n.new('ShaderNodeBsdfTransparent');s=n.new('ShaderNodeMixShader');q=n.new('ShaderNodeMath');q.operation='MAXIMUM';q.inputs[1].default_value=1-sey;l.new(p.outputs[0],q.inputs[0]);l.new(q.outputs[0],s.inputs[0]);l.new(t.outputs[0],s.inputs[1]);l.new(e.outputs[0],s.inputs[2]);l.new(s.outputs[0],o.inputs[0])
    else: l.new(e.outputs[0],o.inputs[0])
    m.cycles.emission_sampling='NONE';MT[ad]=m;return m
def bos():
    if 'bos' not in MT: m=bpy.data.materials.new('bos');m.use_nodes=True;n=m.node_tree.nodes;n.clear();m.node_tree.links.new(n.new('ShaderNodeBsdfTransparent').outputs[0],n.new('ShaderNodeOutputMaterial').inputs[0]);MT['bos']=m
    return MT['bos']
def kar(s,t,g): a=[int(s[i:i+2],16) for i in(0,2,4)];b=[int(t[i:i+2],16) for i in(0,2,4)];return ''.join('%02X'%int(x+(y-x)*g) for x,y in zip(a,b))
def isikla(c,parlak):
    def gez(o):
        for q in o.children: yield q;yield from gez(q)
    goz=[x for g in c['r'].children_recursive if g.type=='EMPTY' and len(g.children)==6 and g.children[0].data and g.children[0].data.materials[0].name.startswith('e2B1D1A') for x in g.children]
    for o in gez(c['r']):
        if o.type not in('MESH','CURVE') or not o.data.materials: continue
        o.data=o.data.copy();D=o.data.materials;ad=D[0].name.split('.')[0].lstrip('e');ten=ad==c['ten']
        if o in goz:
            i=[x for x in o.parent.children].index(o);D[0]=[mat('gk'+parlak,parlak,'FFFFFF',1),mat('gb'+parlak,kar('04101E',parlak,.13),parlak,3.),mat('gi'+ad,kar(ad,'FFFFFF',.15),'FFFFFF',1.6),mat('gp','02060C','0A1A2A'),mat('gs','FFFFFF','FFFFFF'),mat('gs','FFFFFF','FFFFFF')][i];continue
        if ad in('2B1D1A',) or o.parent in c['ks'] or ad=='FF9FB8': D[0]=mat('cz'+parlak,kar(parlak,'FFFFFF',.55),'FFFFFF',1) if ad!='FF9FB8' else mat('ynk','E0608A','FF9FB8',1)
        elif ten: D[0]=mat('t'+parlak,kar('050B18',parlak,.17),parlak,1.9,1.45)
        else: D[0]=mat('k'+ad,kar('080810',ad,.62),kar(ad,'FFFFFF',.35),2.4,1.1)
        for j in range(1,len(D)): D[j]=bos()
    return c
for k,t,p in(('zirt','5FD6C2','35F2E2'),('miril','A583E6','B98CFF'),('gum','F08A3C','FF8A3A'),('sip','5AA8F2','4FA6FF'),('cirt','F7CF3A','FFD83A')):
    s=[o.data.materials[0].name.split('.')[0] for o in C[k]['r'].children_recursive if o.type=='MESH' and o.data.materials];C[k]['ten']=max(set(s),key=s.count) if k!='zirt' else t;isikla(C[k],p)
YK=[(.19,-.02,.56),(.46,-.12,.74),(.56,-.20,1.06)];DUR=([(.18,-.02,.56),(.32,-.10,.44),(.34,-.16,.26)],[(-.18,-.02,.56),(-.32,-.10,.44),(-.34,-.16,.26)])
koy('gum',.80,.6,.16,(0,0,-.1),DUR,bx=-.2,bz=.0,m=0);TKM.hide_render=True
for o in TKM.children_recursive: o.hide_render=True
koy('miril',-.84,.35,.30,(0,.16,.1),kp=1)
koy('zirt',.0,-.7,0,(0,-.02,0),([(.19,-.02,.56),(.44,-.20,.50),(.30,-.42,.66)],[(-.19,-.02,.56),(-.44,-.18,.44),(-.56,-.34,.62)]),s=1.35,bx=.10,bz=.05,bu=1.08,m=1.,ks=.06)
TRL.location=(-.58,-.42,.80);TRL.rotation_euler=(1.35,-.1,-.2)
for a in('sip','cirt'): gizle(C[a]['r'],True)
# --- iç çizgiler: kafa kafesi, çene, dişler, gırtlak (Zırt'ın kafasına bağlı)
CZ=mat('tel','D8FFFB','FFFFFF',1,1.1);CI=mat('telince','2BA79F','5FF0E4',1,.8);f=C['zirt']['f']
def tel(P,r=.004,m=None): o=boru(P,r,m or CZ,0);o.parent=f;return o
def elips(y,a,b,cx=0,cz=0,a0=0,a1=2*math.pi,n=40): return [(cx+a*math.cos(a0+(a1-a0)*i/n),y,cz+b*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
kx,ky,kz=.49,.415,.435
for u in(-.9,-.6,-.3,0,.3,.6,.9): tel([(kx*math.sin(u)*math.cos(v),-ky*math.cos(u)*math.cos(v),kz*math.sin(v)) for v in [-.95+1.7*i/24 for i in range(25)]],.0022,CI)
for v in(-.7,-.4,-.1,.2,.5): tel([(kx*math.sin(u)*math.cos(v),-ky*math.cos(u)*math.cos(v),kz*math.sin(v)) for u in [-1.3+2.6*i/30 for i in range(31)]],.0022,CI)
gizle(C['zirt']['a'],True)
AZ=-.235
tel(elips(-.425,.100,.062,0,AZ),.0065);tel(elips(-.428,.078,.044,0,AZ),.0035)
kr=kure(.098,(0,-.405,AZ),mat('agiz','04060E','0A2030',2),0,(1,.18,.62));kr.parent=f
for r,(z,a,b) in enumerate(((AZ+.026,.062,.013),(AZ-.026,.056,.012))):
    for i in range(6): x=-a+2*a*(i+.5)/6;e=elips(-.440,.0092,b,x,z,0,2*math.pi,10);tel(e,.0028)
for i in range(7): z=AZ-.085-.030*i;tel(elips(-.40+.02*i,.050-.003*i,.012,0,z),.0026,CI if i%2 else CZ)   # gırtlak halkaları
tel([(-.042,-.40,AZ-.08),(-.032,-.28,AZ-.27)],.0026);tel([(.042,-.40,AZ-.08),(.032,-.28,AZ-.27)],.0026)
for s in(-1,1): tel([(s*.33,-.28,-.06),(s*.27,-.33,-.20),(s*.17,-.37,-.31),(s*.05,-.39,-.345)],.0030,CI)   # çene
# --- sahne: mor perde, altın kenar, mikrofon
W1,H1=900,1400;x=np.linspace(0,1,W1) if 'np' in globals() else None
import numpy as np
x=np.linspace(0,1,W1);k=.5+.5*np.sin(x*2*math.pi*13+1.2*np.sin(x*17));k=.34+.66*k**1.3;y=np.linspace(0,1,H1)[:,None];ss=np.exp(-((x[None]-.5)/.33)**2-((y-.42)/.42)**2)
P=(k[None]*(.28+.85*ss))[...,None]*np.array([116,38,150.]);per=Image.fromarray(np.clip(P,0,255).astype('uint8'))
PRD=[]
def sahne9():
    PO=duzlem(7.2,7.2*H1/W1*.72,(0,2.4,2.2),resm('perde',per,True),(math.pi/2,0,0));duzlem(9,6,(0,0,.012),mat('zemin','0B0714','3A1C4A',1.2))
_ad={o.name for o in bpy.data.objects};grup(sahne9,(KS,0,0));PRD=[o.name for o in bpy.data.objects if o.name not in _ad]
SI=mat('mik','0A0A12','5A5F78',1.6);MV=mat('mikk','0E5E63','38E0D8',2.5)
ob=[kure(.085,(KS+.02,-1.62,.545),SI,0,(1,1,1.1)),boru([(KS+.02,-1.62,.46),(KS+.02,-1.62,-.5)],.017,SI,0)]
kutu((.165,.16,.155),(KS+.02,-1.64,.385),MV,.02,0)
for o in bpy.data.objects:
    k=o
    while k.parent: k=k.parent
    if o.name in [q.name for q in ob] or (o.type=='MESH' and abs(o.location.x-KS-.02)<.01 and o.location.y<-1.6): o.hide_render=False
S.render.film_transparent=False;bpy.context.view_layer.update();[setattr(o,'hide_render',True) for o in bpy.data.objects if o.type in('MESH','CURVE') and o.matrix_world.translation.z>2.2 and abs(o.matrix_world.translation.x-KS)<4 and o.name not in PRD];kamera((KS,-.5,.93),-90,2,4.15);os.makedirs(A9[0],exist_ok=True);S.render.filepath=A9[0]+'/isik.png';bpy.ops.render.render(write_still=True);print('TAMAM')
