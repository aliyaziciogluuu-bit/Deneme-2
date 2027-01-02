"""İlk kare: Güm davula vurur, herkes havaya fırlar. ilkkare.py ÇIKTI boy% örnek"""
import sys,os
A8=sys.argv[1:];sys.argv=['x',A8[0],'[]',A8[1],A8[2]];exec(open(os.path.dirname(os.path.abspath(__file__))+'/sahne.py').read())
def koy(k,x,y,z,rot=(0,0,0),kol=None,f=(0,0,0),s=1.,**y_):
    c=C[k];c['r'].location=(KS+x,y,z);c['r'].rotation_euler=rot;c['r'].scale=(c['s']*s,)*3;c['f'].rotation_euler=f;yuz(c,**y_)
    if kol: c['kol'][0].poz(kol[0]);c['kol'][1].poz(kol[1])
YK=[(.19,-.02,.56),(.46,-.12,.74),(.56,-.20,1.06)];YS=[(-a,b,c) for a,b,c in YK]
gk=[(.27,-.02,.58),(.52,-.24,.50),(.24,-.52,.44)],[(-.27,-.02,.58),(-.56,-.18,.66),(-.60,-.30,.98)]
koy('gum',0,-1.05,0,kol=gk,f=(.05,0,0),s=1.04,bz=-.1,bu=1.1,m=1.,ks=.03,ss=1.1)
TKM.location=(.20,-.60,.46);TKM.rotation_euler=(1.35,-.5,0)
koy('zirt',.10,-.55,1.30,(0,.06,0),(YK,YS),bu=1.18,bz=.1,m=1.,ks=.06)
TRL.location=(.60,-.24,1.16);TRL.rotation_euler=(1.35,.4,.2)
koy('miril',-.92,-.75,1.22,(0,.62,0),kp=1,m=.0)
for o,p in zip(Z3,((.08,-.2,1.78),(-.10,-.2,2.02))): o.location=p;o.rotation_euler=(0,-.62,0)
koy('sip',.66,-.75,.72,(0,.16,0),(YK,YS),bu=1.15,bz=.05,m=.8,ks=.05)
koy('cirt',.80,-.45,1.82,(0,-.32,0),(YK,YS),bu=1.15,bz=-.1,m=1.,ks=.05)
# vuruş çizgileri ve sıçrayan notalar
def patla():
    for i in range(18):
        a=2*math.pi*i/18+.1;r0,r1=.62+.05*(i%2),.84+.16*(i%2);boru([(r0*math.cos(a),0,r0*math.sin(a)*.95),(r1*math.cos(a),0,r1*math.sin(a)*.95)],.020,isik('FFF3B0'),.008,.5)
grup(patla,(KS,-.72,.62))
def nota(c):
    kure(.060,(0,0,0),isik(c),.011,(1.25,.5,.95));boru([(.065,0,.01),(.065,0,.26)],.013,isik(c),.008);boru([(.065,0,.26),(.14,0,.22),(.15,0,.13)],.016,isik(c),.008)
for x,z,c,r in((-.84,.72,'FFE27A',-.2),(-.98,2.06,'FFB3D1',-.15)): grup(lambda:nota(c),(KS+x,-.5,z),(0,r,0),1.15)
kamera((KS,-.5,1.26),-90,3,6.6);os.makedirs(A8[0],exist_ok=True);S.render.filepath=A8[0]+'/ilk8.png';bpy.ops.render.render(write_still=True);print('TAMAM')
