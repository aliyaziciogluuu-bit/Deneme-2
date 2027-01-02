"""Söyledikçe renklenen sözler (ASS). Hece zamanları notadan."""
import sys
B=60/116;S_=.02;src=open('ses2.py').read();i=src.index("NT=dict(G=67");j=src.index("K1=dict(");exec(src[i:j])
BT=lambda b,v=0:S_+(b-13)*2*B+v*B
L=[(17,0,(17,18,19,20),['Ka','di','fe','den ','ke','se','si']),(21,0,(21,22,23,24,251),['Kah','ve','den ','ge','lir ','se','si']),(25,1,(252,26,27,28),['O','tur','muş ','ku','mar ','oy','nar']),
(29,0,(29,30),['Ci','ğe','ri','min']),(31,0,(31,32,33,34),['Ah ','ci','ğe','ri','min ','kö','şe','si']),(35,1,(352,36,37,38,391),['A','man ','yol','la\\N','Bey','oğ','lu\'','na ','yol','la']),
(39,1,(352,36,41,38),['A','man ','yol','la\\N','Ka','dı','köy\'','e ','yol','la']),(43,0,(431,44),['yol','la ','yol','la']),(45,0,(45,46),['yar ','yol','la'])]
f=lambda t:f'0:{int(t//60):02d}:{t%60:05.2f}'
o='''[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: S,Inter,104,&H0032D2FF,&H00FFFFFF,&H00301018,&H80000000,-1,0,0,0,100,100,0,0,1,9,3,2,50,50,420,1
Style: U,Inter,104,&H00FFFFFF,&H00FFFFFF,&H00301018,&H80000000,-1,0,0,0,100,100,0,0,1,8,3,8,60,60,150,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
'''
say=[]
for n,(b,v,br,H) in enumerate(L):
    t=BT(b,v);Z=[];q=t
    for k in br:
        for (a,d),h in zip(oku(D_[k][0]),D_[k][1].split()):
            if h!='-': Z.append(q)
            q+=d*B
    assert len(Z)==len(H),(H,len(Z));e=q;bas=max(0,t-.12);x='{\\k%d}'%round((t-bas)*100)
    for k,h in enumerate(H): x+='{\\kf%d}%s'%(round(((Z+[e])[k+1]-Z[k])*100),h)
    son=min(e+.25,BT(L[n+1][0],L[n+1][1])-.13 if n+1<len(L) else 99);o+=f'Dialogue: 0,{f(bas)},{f(son)},S,,0,0,0,,{x}\n'
o+=f'Dialogue: 1,{f(0)},{f(BT(17)-.1)},U,,0,0,0,,{{\\c&H32D2FF&}}KLARNET YOK!{{\\c&HFFFFFF&}}\\NHepsi ağız\n'
o+=f'Dialogue: 1,{f(BT(45))},{f(BT(47))},U,,0,0,0,,Sıradaki türkü\\N{{\\c&H32D2FF&}}hangisi olsun?\n'
open('soz.ass','w').write(o)
