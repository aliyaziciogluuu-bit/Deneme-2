import cv2,numpy as np,onnxruntime as ort,subprocess,sys,time
src,out,sn=sys.argv[1],sys.argv[2],float(sys.argv[3]); W,H=1920,1080; t0=time.time()
im=cv2.imread(src); h,w=im.shape[:2]; s=max(W*1.10/w,H*1.10/h); im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4 if s>1 else cv2.INTER_AREA)
h,w=im.shape[:2]; y0=(h-int(H*1.1))//2; x0=(w-int(W*1.1))//2; im=im[y0:y0+int(H*1.1),x0:x0+int(W*1.1)]; h,w=im.shape[:2]
x=cv2.resize(im,(924,518))[:,:,::-1].astype(np.float32)/255; x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
o=ort.InferenceSession(sys.argv[4],providers=['CPUExecutionProvider']); d=o.run(None,{o.get_inputs()[0].name:x})[0][0]
lo,hi=np.percentile(d,2),np.percentile(d,98); d=np.clip((d-lo)/(hi-lo),0,1).astype(np.float32)
d=cv2.dilate(d,np.ones((7,7))); d=cv2.resize(d,(w,h),interpolation=cv2.INTER_CUBIC); d=cv2.GaussianBlur(d,(0,0),9)
cv2.imwrite(out+'_d.jpg',(d*255).clip(0,255).astype(np.uint8))
Y,X=np.mgrid[0:H,0:W].astype(np.float32); n=int(sn*30)
p=subprocess.Popen(f'ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 17 -pix_fmt yuv420p {out}'.replace('-nostdin ','').split(),stdin=subprocess.PIPE)
for k in range(n):
    u=k/(n-1)*2-1; z=1+.03*(u+1)/2
    mx=(X-W/2)/z+w/2; my=(Y-H/2)/z+h/2
    dd=cv2.remap(d,mx,my,cv2.INTER_LINEAR)
    f=dd-.45
    mx=mx+u*34*f-(mx-w/2)*.035*f*(u+1)/2; my=my-(my-h/2)*.035*f*(u+1)/2
    p.stdin.write(cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).tobytes())
p.stdin.close(); p.wait(); print(out,n,'kare',round(time.time()-t0,1),'sn')
