"""Afiş karakterleri, her biri ayrı saydam PNG: karakter.py ÇIKTI boy% örnek"""
import sys,os
A8=sys.argv[1:];sys.argv=['x',A8[0],'[]',A8[1],A8[2]];__file__=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/sahne.py';exec(open(__file__).read())
exec([l for l in open(B8+'/ilkkare.py').read().split('\n') if l.startswith('def koy')][0]+'\n'+'\n'.join(open(B8+'/ilkkare.py').read().split('def koy')[1].split('\n')[1:4]))
YK=[(.19,-.02,.56),(.46,-.12,.74),(.56,-.20,1.06)];YS=[(-a,b,c) for a,b,c in YK]
koy('gum',-.44,.0,.56,(0,-.04,.18),([(.27,-.02,.58),(.54,-.20,.56),(.30,-.52,.66)],[(-.27,-.02,.58),(-.56,-.18,.66),(-.60,-.30,.98)]),s=1.10,bx=.1,bz=.0,bu=1.,m=0)
TKM.location=(.30,-.58,.68);TKM.rotation_euler=(.9,-.45,0)
koy('sip',.70,-.05,.86,(0,.06,-.15),([(.18,-.02,.56),(.34,-.24,.56),(.10,-.44,.70)],[(-.18,-.02,.56),(-.40,-.16,.54),(-.10,-.46,.70)]),s=1.05,bx=-.2,bz=.35,bu=1.1,m=.0,ks=.05)
koy('miril',-.72,-.55,.02,(0,.12,.15),kp=1)
[gizle(o,True) for o in Z3];koy('cirt',.77,-.55,.02,(0,-.05,-.2),([(.16,-.02,.56),(.42,-.20,.62),(.50,-.34,.96)],[(-.16,-.02,.56),(-.36,-.20,.50),(-.30,-.40,.66)]),s=1.05,bx=-.15,bz=.2,bu=1.,m=.5,ks=.03)
koy('zirt',-.03,-1.05,.10,(0,-.03,.08),([(.19,-.02,.56),(.44,-.14,.80),(.50,-.20,1.16)],[(-.19,-.02,.56),(-.50,-.16,.50),(-.24,-.30,.30)]),s=1.18,bx=.05,bz=.18,bu=1.05,m=.55,ks=.02)
TRL.location=(.52,-.26,1.36);TRL.rotation_euler=(1.35,.15,.2)
S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
KR={c['r']:k for k,c in C.items()}
kamera((KS,-.5,.80),-90,1,6.0);os.makedirs(A8[0],exist_ok=True)
def kok(o):
    while o.parent: o=o.parent
    return o
H={o:o.hide_render for o in bpy.data.objects}
for k in C:
    for o,h in H.items():
        if o.type not in('LIGHT','CAMERA'): o.hide_render=h or KR.get(kok(o))!=k
    S.render.filepath=f'{A8[0]}/a_{k}.png';bpy.ops.render.render(write_still=True);print('TAMAM',k,flush=True)
