"""Ses sürelerinden sahne kesimlerini (zaman.json) çıkarır; kesim = cümle arasının ortası, videonun kurgu hattıyla aynı."""
import sys,json,pathlib
K=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(K.parents[1]))
import video
c,top,_,_=video.cizelge(K)
z=[0.]+[round(x['bas']-c[i]['ara']/2,3) for i,x in enumerate(c[1:])]+[round(top,3)]
json.dump(z,open(K/'zaman.json','w'));print(z)
