import cv2, numpy as np
im=cv2.imread('adaylar/an_sahne4.jpg'); ox,oy=700,1850
up=(ox+168,oy+182); low=(ox+296,oy+348); new=(ox+322,oy+258)
m=np.zeros(im.shape[:2],np.uint8); cv2.circle(m,(low[0]+4,low[1]),74,255,-1); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); nm=np.zeros_like(m); cv2.circle(nm,(ox+200,oy+290),82,255,-1); m[(g<70)&(nm>0)]=0; m=cv2.erode(cv2.dilate(m,None),None)
out=cv2.inpaint(im,m,9,cv2.INPAINT_TELEA)
# yumuşak doku: inpaint alanına yakın kürkten gürültü ekleme yerine hafif bulanıklık
r=48; x0,y0=up[0]-r,up[1]-r
patch=im[y0:y0+2*r,x0:x0+2*r].astype(np.float32)
yy,xx=np.mgrid[-r:r,-r:r]; d=np.sqrt(xx**2+yy**2)
a=np.clip((r-d)/(r*0.45),0,1)[...,None]
nx,ny=new[0]-r,new[1]-r
reg=out[ny:ny+2*r,nx:nx+2*r].astype(np.float32)
out[ny:ny+2*r,nx:nx+2*r]=(patch*a+reg*(1-a)).astype(np.uint8)
cv2.imwrite('adaylar/an_sahne5.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,95])
cv2.imwrite('/tmp/claude-0/s/300773791732/scratchpad/yuz5.png',out[1850:2350,700:1300])
