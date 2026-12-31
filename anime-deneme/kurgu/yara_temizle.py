# an_final 1.15-2.55 sn: sırttaki kırmızı yarayı yeşil enerji ışığına çevirir (kan yasağı) -> klipler/an_final_temiz.mp4
import cv2,numpy as np,subprocess,sys
S='/tmp/claude-0/s/300773791732/scratchpad/yara/'
c=cv2.VideoCapture('klipler/an_final.mp4'); fps=c.get(5); W,H=720,1280
W,H=int(c.get(3)),int(c.get(4))
p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i','klipler/an_final.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-c:a','copy','klipler/an_final_temiz.mp4'],stdin=subprocess.PIPE)
i=0; T=[]
while 1:
    ok,f=c.read()
    if not ok: break
    t=i/fps
    if 1.15<=t<=2.47:
        b,g,r=[x.astype(np.int16) for x in cv2.split(f)]
        # kırmızı/kahve: r belirgin yüksek; sarı yama g yüksek olduğu için dışarıda
        kir=((r-g>5)&(r-b>3)&(g<r*0.8)&(r<170)).astype(np.uint8)
        kir=cv2.morphologyEx(kir,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        k=max(5,int(W*0.03))|1
        kapali=cv2.morphologyEx(kir,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(k,k)))
        n,l,st,_=cv2.connectedComponentsWithStats(kapali)
        m=np.zeros((H,W),np.uint8)
        if n>1:
            B=1+np.argmax(st[1:,4]); mx,my=_[B]
            for j in range(1,n):
                if st[j,4]>=25 and np.hypot(_[j][0]-mx,_[j][1]-my)<max(0.75*max(st[B,2],st[B,3]),40): m[l==j]=1
            # delikleri (siyah merkez) doldur
            cn,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(m,cn,-1,1,-1)
        m=cv2.dilate(m,np.ones((5,5),np.uint8))
        beyaz=(np.minimum(np.minimum(r,g),b)>120)          # öndeki pamuklar kalsın
        m[beyaz]=0
        a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6)[...,None]
        d=cv2.distanceTransform(m,cv2.DIST_L2,5); d=np.clip(d/max(1,d.max()),0,1)[...,None]
        renk=np.array([150,235,90],np.float32)*(1-d)+np.array([235,255,225],np.float32)*d   # kenar zümrüt, merkez beyaz
        o=f.astype(np.float32)*(1-a)+renk*a
        hale=cv2.GaussianBlur(m.astype(np.float32),(0,0),W*0.03)[...,None]*np.array([90,170,50],np.float32)
        f=np.clip(o+hale*.7,0,255).astype(np.uint8)
        k=0.93 if 1.22<t<1.30 else .8 if 1.30<=t<1.34 else .55 if 1.34<=t<1.38 else 0   # vuruş flaşı
        f=(f*(1-k)+np.array([235,255,225])*k).astype(np.uint8)
        T.append(cv2.resize(f,(180,320)))
    p.stdin.write(f.tobytes()); i+=1
p.stdin.close(); p.wait()
while len(T)%12: T.append(np.zeros((320,180,3),np.uint8))
cv2.imwrite(S+'temiz.jpg',np.vstack([np.hstack(T[q:q+12]) for q in range(0,len(T),12)]))
