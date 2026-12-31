import cv2, numpy as np
im=cv2.imread('adaylar/an_sahne4.jpg'); ox,oy=700,1850
up=(ox+168,oy+182); low=(ox+296,oy+348)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
nm=np.zeros(g.shape,np.uint8); cv2.circle(nm,(ox+200,oy+290),82,255,-1)
m=np.zeros(g.shape,np.uint8)
cv2.circle(m,up,56,255,-1); cv2.circle(m,(low[0]+2,low[1]),72,255,-1)
m[(g<70)&(nm>0)]=0
out=cv2.inpaint(im,m,25,cv2.INPAINT_NS)
bl=cv2.GaussianBlur(out,(31,31),0); mm=cv2.GaussianBlur(m,(31,31),0)[...,None]/255.0
out=(out*(1-mm)+bl*mm).astype(np.uint8)
r=48; patch=im[up[1]-r:up[1]+r,up[0]-r:up[0]+r].astype(np.float32)
yy,xx=np.mgrid[-r:r,-r:r]; a=np.clip((r-np.sqrt(xx**2+yy**2))/(r*0.45),0,1)[...,None]
for c in ((ox+231,oy+150),(ox+321,oy+214)):
    reg=out[c[1]-r:c[1]+r,c[0]-r:c[0]+r].astype(np.float32)
    out[c[1]-r:c[1]+r,c[0]-r:c[0]+r]=(patch*a+reg*(1-a)).astype(np.uint8)
cv2.imwrite('adaylar/an_sahne6.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,95])
cv2.imwrite('/tmp/claude-0/s/300773791732/scratchpad/yuz6.png',out[1850:2350,700:1300])
