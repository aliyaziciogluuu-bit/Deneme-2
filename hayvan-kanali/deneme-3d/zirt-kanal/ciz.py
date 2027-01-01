"""Kanal görselleri için saydam karakter kesitleri. ciz.py ÇIKTI zirt|uclu|gemi"""
import sys,os
CK_,NE_=sys.argv[1],sys.argv[2];D4=os.path.dirname(os.path.abspath(__file__))+'/../d4-zirt-1';sys.argv=['x','/tmp/claude-0/s/300773791732/scratchpad/koro/kimlik/b','[]','100','24']
s=open(D4+'/film.py').read().replace("os.path.dirname(os.path.abspath(__file__))","'%s'"%D4);a="S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)";assert a in s
s=s.replace(a,"KANCA()")
def KANCA():
    S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
    kok={'zirt':[zk],'uclu':[zk,nk_,dk_],'gemi':[ufo]}[NE_];acik=set()
    for k in kok: acik|={k,*k.children_recursive}
    for o in bpy.data.objects:
        if o.type not in('CAMERA','LIGHT') and o not in acik: o.hide_render=True
    if NE_=='zirt':
        gizle(cay_,True);h=arr(0,-.5,.99);d=3.05;S.render.resolution_x=S.render.resolution_y=1600;zkf.rotation_euler=(0,.07,0);bak(ZG,0,.02,0,1.05);gizle(zac,False);gizle(zkp,True);zac.scale=(1.35,1,1.25);[setattr(o,'rotation_euler',(0,0,0)) for o in ANT]
    elif NE_=='uclu':
        h=arr(0,-.3,.98);d=4.6;S.render.resolution_x,S.render.resolution_y=1900,1500;bak(ZG,0,.02,0,1.04);bak(NG,.25,0,0);bak(DG,-.25,0,0);nb.rotation_euler=(0,-.05,.15);db.rotation_euler=(0,.05,-.15);gizle(zac,False);gizle(zkp,True);zac.scale=(1.25,1,1.1);gizle(nac,False);gizle(nkp,True);nac.scale=(1,1,.9)
    else: h=arr(*ufo.location)+arr(0,0,.25);d=3.2;ufo.rotation_euler=(.2,.12,0);S.render.resolution_x,S.render.resolution_y=1200,800
    cp=h+d*arr(0,-.9976,.07);co.location=cp;co.rotation_euler=(Vector(h)-Vector(cp)).to_track_quat('-Z','Y').to_euler();S.render.filepath=CK_;bpy.ops.render.render(write_still=True)
exec(s)
kare(int((O['c8']+.1 if NE_=='gemi' else O['s2']+1.2)*30))
