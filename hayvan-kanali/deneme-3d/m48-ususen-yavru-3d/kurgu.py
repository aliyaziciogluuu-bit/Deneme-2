# Kurgu: her cümlenin planı. Z[i] = i. cümlenin başlangıcı (0'dan), Z[16] = son
V9=eval(os.environ.get('V9','(1.05,2.7,.64,0.,.9,-.6,-.26)'))
Z=json.load(open(BU+'/zaman.json'));N=int(round(Z[-1]*FPS))
YON=math.radians(-58);EV=np.array([OD.x,-.6,.02])
KAM=dict(on=(0,0,.42,-64,17,3.3),genis=(0,0,.45,-60,24,4.7),yakin=(.1,0,.52,-62,12,2.7))
def kare(i):
    t=i/FPS;n=max(k for k in range(16) if Z[k]<=t+1e-6);a=Z[n];L=Z[n+1]-a;q=t-a;u=q/L
    ku=dict(h=0.,tit=1.,kulak=.85,yaw=.10,pit=.16,rol=.10);yer=EV.copy();yon=YON;yuv=0.;sog=.14;kr=1.;goz_a=1.;uyku=False;kas=1;aglar=0.;goster={};pufs=[];oda=True;disari=False;icte=False;anne=None;yv=False;miyav=0.;bas_pamuk=False
    var=lambda ad,s=0.,e=99.:goster.__setitem__(ad,(a+s,a+e))
    # kamera: hedef ileri/sol/z, az, el, uzaklık → başlangıç ve bitiş
    k0=(.12,0,.45,-64,16,3.25);k1=(.12,0,.45,-60,14,2.95)
    if n==0:
        kes=CUT0
        if q<kes: miyav=sm(1.12,1.22,q)*(1-sm(1.50,1.62,q));disari=True;oda=False;v_=q-DUS;ez=math.exp(-((v_-.09)/.10)**2)*(v_>-.05)+.35*sm(0,.12,v_)*(1-sm(.5,1.1,v_));ku.update(kulak=.85+.25*ez,pit=.16+.22*ez-.20*sm(.55,1.0,v_),rol=.10+.13*math.sin(v_*34)*sm(.30,.36,v_)*(1-sm(.62,.80,v_)),kd=(0,0,-.10*ez))
        else: sog=.24;var('biberon',kes+.55);k0=(.25,0,.45,-66,18,3.9);k1=(.3,0,.45,-60,15,3.3);u=(q-kes)/(L-kes);ku.update(pit=.05)
    elif n==1: sog=.24+.18*sm(0,1.2,q);goster['biberon']=(0,99);var('unlem',.15);goz_a=.62;ku.update(tit=1.6,rol=.10+.08*math.sin(q*5));k0=(.12,0,.76,-62,13,4.1);k1=(.12,0,.80,-57,11,3.75)
    elif n in(2,3): icte=True;oda=False
    elif n==4: sog=.40;var('ilik',.55);kr=1;k0=(.1,.10,.46,-64,18,3.9);k1=(.1,.13,.48,-60,15,3.6);ku.update(yaw=.10+.35*sm(.6,.9,q))
    elif n==5: sog=.30;goster['soba']=(a+.15,99);var('carpi',L*.52);kk=sm(L*.45,L*.62,q);ku.update(yaw=.45-.8*kk,kulak=.4+.5*kk,h=.35*kk);yer=EV+K.rot(YON)@np.array([0,-.10*kk,0]);k0=(0,.34,.66,-62,20,5.5);k1=(0,.24,.66,-58,17,5.3)
    elif n==6: sog=.28;var('ilik',.15);kk=sm(L*.50,L*.80,q);ku.update(yaw=.50-.55*kk,rol=.10-.14*kk,tit=1-.6*kk,kulak=.85-.4*kk,h=.55*math.sin(math.pi*kk));yer=EV+K.rot(YON)@np.array([0,.06-.36*kk,.05*abs(math.sin(kk*math.pi*3))]);k0=(.05,.23,.44,-66,20,4.1);k1=(.05,.06,.48,-60,16,4.7)
    elif n==7: goster['ilik']=(0,99);var('saat',.1);sog=.28*(1-u);kr=1-sm(.1,.8,u);ku.update(yaw=.15,rol=-.22,tit=.5*(1-u),kulak=.45*(1-u));yer=EV+K.rot(YON)@np.array([0,-.06,0]);goz_a=.65+.35*u;var('tel',L*.45);k0=(-.05,-.10,.68,-62,15,4.6);k1=(-.05,-.12,.68,-58,14,4.2);kas=0 if u>.6 else 1
    elif n==8:
        kr=0;ku.update(tit=0,kulak=.1,h=.55,pit=.10,yaw=-.35,rol=0);kas=0;m_=L*ORAN8;goster['ilik']=(0,99);k0=(.2,-.20,.36,-66,18,4.3);k1=(.2,-.22,.36,-60,15,4.0)
        if q<m_: var('mamak',.1);var('tik',.6)
        else: var('sut',m_);var('carpi',m_+.35)
    elif n==9:
        kr=0;goster['biberon']=(0,99);ku.update(tit=0,kulak=.2,pit=-.02,yaw=-.35,rol=0,h=.25);kas=0;d_=L*.36;yon=YON+.80;k0=(.05,.30,.55,-60,16,4.9);k1=(.05,.30,.55,-56,14,4.5)
        if q<d_: k0=(.12,-.02,.60,-58,17,5.0);k1=(.12,-.02,.60,-55,15,4.8);yon=YON+V9[0];yuv=V9[1];yer=EV+np.array([-.10,-.12,V9[2]]);ku.update(kulak=.3,h=.6,pit=V9[3],yaw=V9[4],rol=V9[5],kd=(.02,0,V9[6]));var('carpi',.0);kas=1
        else: ku.update(h=0.);var('tik',d_+.30);pufs.append((a+d_,yn(0,0,.3)))
    elif n==10: kr=0;kas=0;ku.update(tit=0,kulak=.12,pit=.22,yaw=-.05,rol=-.16,kuy=0);goster['yatak']=(a+.0,99);goster['ilik']=(0,99);goster['mamak']=(0,99);uyku=True;var('kalp1',.7);var('kalp2',1.1);yer=EV+np.array([0,0,.10]);k0=(0,-.07,.48,-60,20,4.7);k1=(0,-.05,.50,-56,23,5.3)
    elif n==11:
        kr=0;goster['yatak']=(0,99);goster['ilik']=(0,99);aglar=1.;yer=EV+np.array([0,0,.10]);ku.update(tit=.25,kulak=.6,pit=-.12,yaw=0,rol=.06*math.sin(q*6),h=.2);k0=(.1,0,.60,-62,14,3.3);k1=(.1,0,.62,-58,13,3.0)
        if q>L*.45: u=(u-.45)/.55;var('damla',L*.45);var('carpi',L*.45+.45);yon=YON+.95;ku.update(h=.45,yaw=-.75);k0=(-.05,-.11,.56,-62,17,5.2);k1=(-.05,-.10,.56,-57,15,5.0)
    elif n==12:
        kr=0;goster['yatak']=(0,99);yer=EV+np.array([0,0,.10]);ku.update(tit=0,kulak=.25,pit=.05,h=.3);kas=0;k0=(-.1,-.34,.66,-64,18,5.0);k1=(0,-.14,.50,-58,17,3.9);m_=L*.50
        if q<m_: anne='yala';uyku=True
        else: goster['pamuk']=(a+m_,99);bas_pamuk=True;yon=YON+.95;ku.update(h=.55,yaw=-.75);k0=(-.05,-.22,.52,-62,18,6.0);k1=(-.05,-.20,.52,-57,16,5.7);kas=0
    elif n==13:
        kr=0;kas=0;yon=YON+.95;ku.update(tit=0,kulak=0,h=1.,pit=0,yaw=-.45,rol=0,yuru=q*.55);goster['tasima']=(a-1,99);var('tabela',.45);yer=EV+K.rot(YON)@np.array([.10,-.42+.50*u,0]);k0=(0,-.16,.80,-63,14,6.5);k1=(.05,-.08,.84,-58,13,6.1)
    elif n==14: oda=False;disari=True;anne='gel';yv=True;kr=.0;kas=0;ku.update(tit=0,kulak=.1,yaw=-.45,pit=0,rol=0,h=.1)
    elif n==15: oda=False;disari=True;miyav=max(sm(.55,.68,q)*(1-sm(1.0,1.12,q)),sm(1.45,1.58,q)*(1-sm(2.0,2.15,q)))
    if n in(8,9,10,11,12,13,14): sog=0.
    # canlılık: baş hep hafif oynar, ünlemde irkilir, iyileşince zıplar
    if not uyku and n not in(0,15): ku['yaw']+=.07*math.sin(t*1.3)+.03*math.sin(t*2.9);ku['pit']+=.04*math.sin(t*1.9+1);ku['rol']+=.035*math.sin(t*1.6+2)
    if n in(1,5): w_=q-(.15 if n==1 else L*.52);yer=yer+np.array([0,0,.07*math.exp(-((w_-.10)/.07)**2)])
    if n in(8,13): yer=yer+np.array([0,0,sum(.09*max(0,math.sin(math.pi*min(max((q-z_)/.30,0),1))) for z_ in((.15,.50) if n==8 else(.35,.70)))])
    # --- kurulum ---
    kon=(t*0)
    if disari:
        # 0. cümle ilk karesi = 15. cümle son karesi
        s=q if n==0 else(q-L if n==15 else q);yer=kc0+0;tt=t if n==0 else t-Z[-1]
        cd=cd0;ds=3.55-.30*sm(0,2.2,s)*(n==0)+(.9*(1-sm(-L,-.02,s)) if n==15 else 0);hd=hed0.copy()
        if n==14: sun.color=(1,.97,.88);ds=6.6-1.0*u;hd=hed0+np.array([-.45,.10,.10])
        cp=hd+ds*cd;sun.color=(1,.96,.86) if n==14 else (.86,.93,1);so.rotation_euler=(math.radians(48),math.radians(-24),math.radians(-20));ax=tt
    elif icte:
        yer=np.array(IC)+np.array([0,0,0]);yon=0;ku.update(h=.75,tit=.6,yaw=0,pit=.02,rol=0,kulak=.5);sog=.80;kr=0;kas=0
        g=u*.5 if n==2 else .5+.5*u;hd=np.array(IC)+np.array([.13,0,.60]);ds=5.7-.4*sm(0,.8,u) if n==2 else 4.9-.3*u
        cp=hd+ds*np.array([.10,-.985,.08]);sun.color=(1,1,1);so.rotation_euler=(math.radians(60),0,0);ax=t
    else:
        g=u*u*(3-2*u);k=[x+(y-x)*g for x,y in zip(k0,k1)];hd=np.array(OD)+np.array(yn(k[0],k[1],k[2]));az,el=math.radians(k[3]),math.radians(k[4]);cp=hd+k[5]*np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)]);sun.color=(1,1,1);so.rotation_euler=(math.radians(38),math.radians(20),math.radians(-18));ax=t
    co.location=cp;co.rotation_euler=(Vector(hd)-Vector(cp)).to_track_quat('-Z','Y').to_euler()
    P=poz(ax,agla=aglar,**ku);ag_yaz(kme,P,KM);R=koy(ko,kf,P,yer,yon,1.,yuv);SOG.default_value=sog
    M_=np.eye(4);M_[:3,:3]=R;M_[:3,3]=np.array(yer)+R@np.array([0,0,P['gz']]);gv.matrix_world=Matrix(M_)
    for o in kbas+ksirt: o.scale=(max(kr,1e-4),)*3
    bl=t%2.7;kirp=1-.93*max(0,1-abs(bl-1.35)/.085)
    if n in(0,15): kirp=1
    for e in goz: gizle(e,uyku);e.scale=(1,1,kirp*goz_a*.92)
    for o in kapali: o.hide_render=not uyku
    for o in kaslar: o.hide_render=not kas or uyku
    yas[0].hide_render=aglar==0;yas[1].hide_render=not(kr>.5 or aglar);gizle(ag,aglar==0 and miyav<.03);ag.scale=(1,1,.55+.45*abs(math.sin(q*5))) if aglar else (1,max(miyav,.05),max(miyav*.95,.05))
    if aglar:
        for j,o in enumerate(yas): w=(q*1.1+j*.5)%1;y_=(-1,1)[j]*(.165+.03*w);z_=-.085-.12*w;o.location=yp(y_,z_,.008)
    else: yas[1].location=yp(.165,-.095,.010)
    # anne
    gizle(af,anne is None);ao.hide_render=anne is None
    if anne=='yala': Pa=poz(ax,h=1.,tit=0,kulak=0,yaw=.62,pit=.50+.16*math.sin(q*7),rol=.1);yl=EV+K.rot(YON)@np.array([-.34,-.86,0]);dil.scale=(1.5,1.4,1.4)
    elif anne=='gel': s_=1.0*q;Pa=poz(ax,h=1.,tit=0,kulak=0,yaw=.1,pit=.05,rol=0,yuru=s_/1.45);yl=np.array([-2.75,.82,.04])+np.array([1,-.18,0])*min(s_*.62,1.75);dil.scale=YOK
    if anne: ag_yaz(ame,Pa,AM,.015);koy(ao,af,Pa,yl,YON+.12 if anne=='yala' else -.42,1.45 if anne=='yala' else 1.5)
    gizle(yuva,not yv)
    # eşyalar
    for ad,e in ES.items(): gizle(e,True)
    for ad,(s,b_) in goster.items():
        un2=ad=='unlem2';ad='unlem' if un2 else ad
        z=zipla(t-s)
        if z is None: continue
        e=ES[ad];gizle(e,False);e.scale=[max(x,1e-4) for x in z]
        if ad=='biberon':
            Ry=K.rot(yon)@K.rot(0,0,yuv);agz=Vector(np.array(yer)+Ry@(P['kc']+P['kR']@np.array([.335,0,-.125])));yo=Ry@np.array([.72,0,0])+K.rot(YON)@np.array([.10,.42,0])+np.array([0,0,-.42 if yuv==0 else .75]);yo=Vector(yo).normalized();e.location=agz+yo*.60;e.rotation_euler=(-yo).to_track_quat('Z','Y').to_euler()
        if ad in('unlem','kalp1','kalp2','damla','carpi','tik'): e.location.z=dict(unlem=1.02 if not un2 else 1.10,kalp1=1.25,kalp2=1.4,damla=1.22,carpi=.92 if n==8 else 1.28,tik=.82 if n==8 else 1.28)[ad]+.03*math.sin(t*6)
        if ad=='pamuk':
            Rk=K.rot(yon);e.location=Vector(np.array(yer)+Rk@np.array([-.60-.015*math.sin((q-L*.5)*7),-.10,.17+.05*math.sin((q-L*.5)*7)]))
        if ad in('carpi','tik'): h_=yn(.62,-.52) if n==8 else(yn(-.2,.05) if yuv else yn(-.25,-.16));e.location.x=OD.x+h_[0];e.location.y=h_[1]
        if ad=='tik' and n==9: e.scale=[x*.75 for x in e.scale];e.location.z-=.22
        if ad=='carpi' and n==5: h_=yn(.45,.76);e.location.x=OD.x+h_[0];e.location.y=h_[1];e.location.z=1.16;e.scale=[x*.95 for x in e.scale]
        if ad=='carpi' and n==11: h_=yn(.20,-.56);e.location.x=OD.x+h_[0];e.location.y=h_[1];e.location.z=.33;e.scale=[x*.55 for x in e.scale]
        if ad in('carpi','tik') and n==8: e.scale=[x*.78 for x in e.scale];e.location.z-=.04
        if ad=='damla': h_=yn(.12,-.52);e.location.x=OD.x+h_[0];e.location.y=h_[1];e.location.z=.32;e.scale=[x*(1.05+.05*math.sin(t*5)) for x in e.scale]
        if ad not in('unlem','kalp1','kalp2','damla','carpi','tik','tel','pamuk') and s>.01: pufs.append((s,tuple(e.location-OD)))
    for x in akrep: gizle(x,'saat' not in goster or t<goster['saat'][0]+.03)
    if 'saat' in goster:
        for x,hz in zip(akrep,(1.,12.)): x.rotation_euler=(0,-(-u*2*math.pi/12*2*hz),KOY);x.location=ES['saat'].location+Vector((math.sin(KOY)*.075,-math.cos(KOY)*.075,0));x.scale=ES['saat'].scale
    v_=t-DUS;gizle(topak,not(disari and n==0 and -.30<v_<0))
    if disari and n==0:
        kafa=np.array(yer)+R@P['kc'];topak.location=Vector(kafa+np.array([0,0,.34+13*min(v_,0)**2]))
        if v_>=0: pufs.append((DUS,tuple(Vector(kafa+np.array([0,0,.26]))-OD)))
    et=[(t-s,p) for s,p in pufs if 0<=t-s<.6]
    for o,ac,r,z in puf:
        if et: w,p=et[-1];d=(.16 if n==0 else .34)+.60*(1-(1-w/.6)**3);bb=r*(.45 if disari else .32)*min(w/.05,1)*(1-sm(.10,.5,w));o.hide_render=False;o.scale=(max(bb,1e-4),)*3;o.location=OD+Vector(p)+Vector((d*math.cos(ac),d*math.sin(ac),(.08+z+.3*w)*(.5 if n==0 else 1)))
        else: o.hide_render=True
    # iç organlar
    gizle(organ,not icte)
    if icte:
        w=sm(.1,.55,u) if n==2 else 1;sutm.scale=(max(w,1e-3),1,max(w,1e-3))
        for o in buz: gizle(o,not(n==2 and u>.5));o.scale=(1+.12*math.sin(t*5),)*3
        def yolda(Y,x): x=min(max(x,0),.999)*(len(Y)-1);j=int(x);f=x-j;return [Y[j][k]+(Y[j+1][k]-Y[j][k])*f for k in range(3)]
        for j,o in enumerate(dmA): x=(u*3.0-j*.22);o.hide_render=not(n==2 and 0<x<1);o.location=np.array(yolda(yemek,x))+[0,-.06,0]
        for j,o in enumerate(dmB): x=(u*2.2-.35-j*.2);o.hide_render=not(n==3 and 0<x);x=min(x,1);o.location=np.array(yolda(nefes,x))+[0,-.06 if x<1 else -.10,0]+(np.array([[0,0,-.02],[.03,0,-.08],[-.04,0,-.07]][j]) if x>=1 else 0)
        kz=n==3 and u>.55 and (t*4)%1<.6;akc[0].hide_render=kz;akc[1].hide_render=not kz
    # kar
    for o,m_q,m_u,f0,hz in kar:
        o.hide_render=not disari
        if disari:
            y_=((f0-ax*hz/3.0)%1)*2-1;o.location=Vector(cp0-cd0*m_q+rt*(m_u+.02*math.sin(ax*2*math.pi/3+f0*9))*m_q*.40+up*y_*m_q*.40);o.hide_render=o.location.z<.12 or n==14
    S.render.filepath=f'{OUT}/k{i:04d}.png';bpy.ops.render.render(write_still=True)
akrep=[]
for w,h in((.030,.20),(.020,.29)): 
    bb=set(bpy.data.objects);kutu((w,.01,h),(0,0,h/2),isik('2B1D1A'),0,0);akrep.append(bos('akrep',topla(bb)))
CUT0=Z[1]*.56;DUS=.42;ORAN8=.45
os.makedirs(OUT,exist_ok=True)
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
W.cycles.sampling_method='NONE'
# karıncalanmayı bitirir: yüzeyler birbirine rastgele ışın sektirmez
for o in bpy.data.objects:
    if o.type!='LIGHT': o.visible_diffuse=False;o.visible_glossy=False
S.cycles.use_adaptive_sampling=False
import time
if __name__=='__main__' and not os.environ.get('DENE'):
    for i in KARE:
        if os.path.exists(f'{OUT}/k{i:04d}.png'): continue
        z=time.time();kare(i);print('KARE',i,round(time.time()-z,1),flush=True)
