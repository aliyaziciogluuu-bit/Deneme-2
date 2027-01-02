"""d12'nin 5,57 sn'lik sesi + her sesin ağız hareketi kaydı (.tele): 3B kafa sesi çıkaran hareketin aynısını yapar. Kullanım: ses.py <public/koro klasörü>"""
import os,sys,shutil
B13=os.path.dirname(os.path.abspath(__file__));HD=sys.argv[1];os.makedirs(HD,exist_ok=True);KIM=dict(cay='solist',bardak='kadin',tencere='bas',cezve='genc');SEK={v:[] for v in KIM.values()};SN=[None]
def tele_yaz(a):
    ad=GC+hashlib.md5(repr(a).encode()).hexdigest()[:12]
    if not os.path.exists(ad+'.tele'):
        r=subprocess.run([CH,'render','notes',ad+'.json',ad+'_t',a[2],'--tele',ad+'.tele'],capture_output=True,text=True);assert not r.returncode,r.stderr
    SN[0]=ad+'.tele'
def kayit(k,t):
    f=os.path.basename(SN[0]);shutil.copy(SN[0],HD+'/'+f);SEK[KIM[k]].append(dict(f=f,t=round(t-.3,4),r=SES[k][2]))
s=open(B13+'/../d12-insan-robot/ses5.py').read().replace('os.path.dirname(os.path.abspath(__file__))',"B13+'/../d12-insan-robot'").replace("exec(open(__file__).read().split(\"OL.clear()\\n# 0.\")[0])","exec(open(__file__).read().split(\"OL.clear()\\n# 0.\")[0]);_c0=calis\ndef calis(*a):\n    y=_c0(*a);tele_yaz(a) if a[0]=='notes' else None;return y")
s=s.replace("e,y=_s5(k,t,P,g,**kw)","e,y=_s5(k,t,P,g,**kw);kayit(k,t)").replace("BN+'/ses5.wav'","HD+'/ses.wav'").replace("BN+'/ses5.json'","HD+'/ses.json'").replace("dict(son=SON,","dict(sek=SEK,son=SON,")
exec(s)
