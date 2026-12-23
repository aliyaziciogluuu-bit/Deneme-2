import cv2, numpy as np, sys
cap=cv2.VideoCapture(sys.argv[1]); fps=cap.get(5)
w,h=int(cap.get(3)),int(cap.get(4))
out=cv2.VideoWriter(sys.argv[2],cv2.VideoWriter_fourcc(*'mp4v'),fps,(w,h))
n=0
while True:
    ok,f=cap.read()
    if not ok: break
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    blue=cv2.inRange(hsv,(95,90,60),(125,255,255))
    blue=cv2.morphologyEx(blue,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    reg=cv2.dilate(cv2.morphologyEx(blue,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)),np.ones((25,25),np.uint8))
    white=cv2.inRange(hsv,(0,0,115),(180,125,255))
    m=cv2.bitwise_and(white,reg)
    m=cv2.dilate(m,np.ones((7,7),np.uint8))
    f=cv2.inpaint(f,m,7,cv2.INPAINT_TELEA)
    out.write(f); n+=1
print(n)
