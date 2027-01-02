import json,sys,numpy as np
d=json.load(open(sys.argv[1]))
for k,v in d.items():
    a=np.array(v);w=np.degrees(np.arccos(np.clip((a[1:,3:6]*a[:-1,3:6]).sum(1),-1,1)))+np.degrees(np.arccos(np.clip((a[1:,:3]*a[:-1,:3]).sum(1),-1,1)))
    print(k.ljust(8),'kare başına dönüş: orta',round(float(np.median(w)),2),'en çok',round(float(w.max()),2),'| ani sıçrama (>3x orta ve >2°):',int(((w>2)&(w>3*np.median(w))).sum()),'| nod/tilt en çok',np.degrees(abs(a[:,6:]).max(0)).round(1).tolist())
