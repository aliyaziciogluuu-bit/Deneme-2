# Koala v3 "film": @promptragestudio yapısı — zafer, arkadan saldırı, yenilgi (müzik susar), çocuğun eli, diriliş, kuyruklu yıldız, sabah döngüsü.
import subprocess
K='klipler/s_'
# (klip, baş, süre, efekt, etiket) f=flaş s=sarsıntı h=donma r=hızlı y=yavaş
P=[('d1',0.0,1.3,'','ac'),('d1',1.3,1.0,'r',''),('d2c',0.4,1.1,'f','guc'),('d2c',3.4,1.2,'s',''),
   ('d3',0.0,0.9,'r',''),('d3',1.6,0.9,'fhs','vur'),('d3',3.2,1.0,'',''),
   ('d4',0.3,1.1,'hs','vur'),('d4',2.9,1.0,'',''),
   ('d5',0.3,1.1,'',''),('d5',2.6,1.0,'s','kilic'),
   ('d6',0.0,1.0,'r',''),('d6',2.0,1.1,'fhs','patla'),
   ('d7',0.3,1.4,'',''),
   ('e1',0.0,1.0,'hs','vur'),('e1',1.0,1.2,'y',''),('e1',3.4,1.5,'','sus'),
   ('e2',0.0,1.6,'',''),('e2',2.4,2.0,'','kalp'),
   ('e3',0.0,1.1,'r','guc'),('e3',1.6,1.1,'fhs','patla_son'),
   ('d8b',0.0,3.6,'f','sabah')]
def sure(d,e): return d*(0.7 if 'r' in e else 1.4 if 'y' in e else 1)+(0.12 if 'h' in e else 0)
args=['ffmpeg','-nostdin','-v','error','-y']; fc=[]; t=0; ann={}
for i,(k,a,d,e,lab) in enumerate(P):
    args+=['-ss',str(a),'-t',str(d),'-i',K+k+'.mp4']
    f=f'[{i}:v]scale=1188:2112,fps=30'
    if 'r' in e: f+=',setpts=0.7*PTS'
    if 'y' in e: f+=',setpts=1.4*PTS'
    if 'h' in e: f+=',tpad=start_mode=clone:start_duration=0.12'
    f+=(",crop=1080:1920:'54+34*sin(t*90)*exp(-t*5)':'96+34*cos(t*77)*exp(-t*5)'" if 's' in e else ',crop=1080:1920')
    if 'f' in e: f+=",eq=brightness='if(lt(t,0.07),0.75,0)':eval=frame"
    fc.append(f+f',setsar=1,format=yuv420p[v{i}]')
    if lab: ann.setdefault(lab,[]).append(t)
    if 'h' in e or ('s' in e and lab!='vur'): ann.setdefault('sars',[]).append(t)
    t+=sure(d,e)
fc.append(''.join(f'[v{i}]' for i in range(len(P)))+f'concat=n={len(P)}:v=1:a=0[v]')
n=len(P); S='ses/'
src=['muzik_aksiyon','vurus_dramatik','yumruk','buyu_patlama','zap','kilic','guc_dolma','kalp_atisi']
for s in src: args+=['-i',S+s+'.mp3']
I={s:n+j for j,s in enumerate(src)}
s0=ann['sus'][0]; s1=ann['guc'][-1]
fc.append(f"[{I['muzik_aksiyon']}:a]aloop=loop=1:size=2000000,atrim=0:{t:.2f},volume='if(between(t,{s0-0.2:.2f},{s1:.2f}),0.0,0.6)':eval=frame,afade=t=out:st={t-2:.2f}:d=2[m]")
ef=[('vurus_dramatik',0.0,0.9),('guc_dolma',ann['guc'][0]-0.2,0.9),('zap',ann['guc'][0]+0.8,0.4),('kilic',ann['kilic'][0],0.9),
    ('kalp_atisi',ann['sus'][0]+0.6,1.0),('kalp_atisi',ann['kalp'][0],1.1),('guc_dolma',ann['guc'][-1]-0.6,1.0),
    ('buyu_patlama',ann['patla'][0],0.9),('buyu_patlama',ann['patla_son'][0],1.0),('vurus_dramatik',ann['patla_son'][0],0.8)]
for x in ann['vur']: ef.append(('yumruk',x,1.0))
L=[]
for j,(s,at,v) in enumerate(ef):
    fc.append(f"[{I[s]}:a]atrim=0:{3.0 if s=='kalp_atisi' else 1.6},volume={v},adelay={int(at*1000)}|{int(at*1000)}[e{j}]"); L.append(f'[e{j}]')
fc.append('[m]'+''.join(L)+f'amix=inputs={len(L)+1}:normalize=0:duration=first,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5[a]')
args+=['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-profile:v','high','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{t:.2f}','kurgu/koala_v3.mp4']
subprocess.run(args,check=True); print('süre',round(t,1),'plan',n,'ort',round(t/n,2),{k:[round(x,1) for x in v] for k,v in ann.items()})
