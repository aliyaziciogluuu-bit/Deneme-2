import json,subprocess,time,sys
from concurrent.futures import ThreadPoolExecutor
NU="Anadolu köyünde yaşayan 78 yaşında, şefkatli, tatlı dilli bir Türk anneannesi. Sesi yaşlı, sıcak, hafif titrek ve hafif Anadolu şiveli. Torununa konuşur gibi, doğal ve neşeli. Robot ya da spiker gibi değil. Son cümleyi torununa yemek yedirirken söylenen eski bir tekerleme gibi, ezgiyle şarkı söyleyerek oku."
DU="Anadolu köyünde yaşayan 80 yaşında, huysuz ama sevimli bir Türk dedesi. Sesi yaşlı, tok, çatlak ve hafif Anadolu şiveli. Söylenir gibi, telaşlı ve doğal konuşur. Spiker gibi değil."
NT="Terliksiz mi geldin? ... Üşütürsün! Otur, ye! ... Onlar da gelsin! Yemek çok! ... Ye yavrum yeee, bir lokma daha yeee!"
DT="Hanım! Bahçeye bir şey düştü! ... Bunun eli ayağına dolaşmış! ... Kapat şunu! Komşu uyuyor!"
def al(a):
    ad,ses,st,tx=a;g=json.dumps({"input":{"text":tx,"voice":ses,"style":st,"output_format":"wav"}})
    r=json.loads(subprocess.run(["curl","-sS","-X","POST","https://api.replicate.com/v1/models/google/gemini-3.8-flash-tts/predictions","-H","Content-Type: application/json","-d",g],capture_output=True,text=True).stdout)
    while r.get('status') in('starting','processing'): time.sleep(2);r=json.loads(subprocess.run(["curl","-sS",r['urls']['get']],capture_output=True,text=True).stdout)
    if r.get('status')!='succeeded': return ad,str(r)[:300]
    o=r['output'];o=o if isinstance(o,str) else o[0];subprocess.run(["curl","-sSL","-o",ad+".wav",o]);return ad,r['metrics']
K3="Anadolu köyünde yaşayan 50 yaşında, çok misafirperver, heyecanlı ve ısrarcı bir Türk komşu kadını. Sesi canlı, ince ve hafif Anadolu şiveli. Doğal ve neşeli konuşur, spiker gibi değil."
# PARA HARCAR: önce onay al. (dosya, ses, tarif, metin)
L=[("nineX","Gacrux",NU,"...")]
with ThreadPoolExecutor(4) as e: [print(x) for x in e.map(al,L)]
