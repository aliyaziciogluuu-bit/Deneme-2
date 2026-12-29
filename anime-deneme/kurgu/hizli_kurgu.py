# Koala v2: @promptragestudio tekniği. Plan ~1 sn, vuruşta donma + flaş + sarsıntı, yenilgide müzik susar.
import subprocess,sys
K='klipler/'
# (klip, baş, süre, efektler)  efekt: f=flaş, s=sarsıntı, h=donma(hit-stop), r=hızlı(0.7x süre), y=yavaş(1.4x)
P=[('d1',0.0,1.3,''),('d1',1.3,1.0,'r'),('d2c',0.4,1.1,'f'),('d2c',3.4,1.4,'s'),
   ('d3',0.0,0.9,'r'),('d3',1.6,0.9,'fhs'),('d3',3.2,1.1,''),
   ('d4',0.3,1.1,'hs'),('d4',2.9,1.1,''),
   ('d5',0.3,1.2,''),('d5',2.6,1.1,'s'),
   ('d6',0.0,1.0,'r'),('d6',2.0,1.1,'fhs'),('d6',3.6,1.0,'y'),
   ('d7',0.3,2.2,''),('d7',3.3,1.6,''),
   ('d8b',0.0,3.4,'')]
args=['ffmpeg','-nostdin','-v','error','-y']; fc=[]; t=0; vur=[]
for i,(k,a,d,e) in enumerate(P):
    args+=['-ss',str(a),'-t',str(d),'-i',K+'s_'+k+'.mp4']
    f=f'[{i}:v]scale=1188:2112,fps=30'
    if 'r' in e: f+=',setpts=0.7*PTS'
    if 'y' in e: f+=',setpts=1.4*PTS'
    if 'h' in e: f+=',tpad=start_mode=clone:start_duration=0.12'
    if 's' in e: f+=",crop=1080:1920:'54+30*sin(t*90)*exp(-t*5)':'96+30*cos(t*77)*exp(-t*5)'"
    else: f+=',crop=1080:1920'
    if 'f' in e: f+=",eq=brightness='if(lt(t,0.07),0.7,0)':eval=frame"
    f+=f',setsar=1,format=yuv420p[v{i}]'
    fc.append(f)
    dd=d*(0.7 if 'r' in e else 1.4 if 'y' in e else 1)+(0.12 if 'h' in e else 0)
    if 'f' in e or 'h' in e or 's' in e: vur.append(t)
    t+=dd
fc.append(''.join(f'[v{i}]' for i in range(len(P)))+f'concat=n={len(P)}:v=1:a=0[v]')
n=len(P); S='ses/'
args+=['-i',S+'muzik_aksiyon.mp3','-i',S+'vurus_dramatik.mp3','-i',S+'yumruk.mp3','-i',S+'buyu_patlama.mp3','-i',S+'zap.mp3','-i',S+'kilic.mp3','-i',S+'guc_dolma.mp3']
M,VD,YU,BP,ZA,KI,GD=range(n,n+7)
# müzik: yenilgi planlarında (d7) susar, sabahta yumuşak döner
sus=sum(d*(0.7 if 'r' in e else 1.4 if 'y' in e else 1)+(0.12 if 'h' in e else 0) for k,a,d,e in P[:14])
fc.append(f"[{M}:a]atrim=0:{t:.2f},volume='if(between(t,{sus:.2f},{sus+3.8:.2f}),0.03,0.6)':eval=frame[m]")
ef=[(VD,0.0,0.9),(GD,2.2,0.9),(ZA,3.3,0.45)]
for x in vur: ef.append((YU,x,1.0))
ef+= [(KI,vur[3]-0.1 if len(vur)>3 else 9,0.9),(BP,vur[-1] if vur else 12,0.9)]
lab=[]
for j,(src,at,vol) in enumerate(ef):
    fc.append(f'[{src}:a]atrim=0:1.6,volume={vol},adelay={int(at*1000)}|{int(at*1000)}[e{j}]'); lab.append(f'[e{j}]')
fc.append('[m]'+''.join(lab)+f'amix=inputs={len(lab)+1}:normalize=0:duration=first,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5[a]')
args+=['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-profile:v','high','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{t:.2f}','kurgu/koala_v2.mp4']
subprocess.run(args,check=True); print('süre',round(t,2),'plan',n,'vuruş',[round(x,1) for x in vur],'sessiz',round(sus,1))
