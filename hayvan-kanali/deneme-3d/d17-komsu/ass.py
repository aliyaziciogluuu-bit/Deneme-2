import json
AD=dict(sukran='ŞÜKRAN TEYZE',hikmet='HİKMET AMCA',sakir='ŞAKİR',nazli='NAZLI',cemal='TIKIR CEMAL',riza='PALA RIZA',mualla='MUALLA',koro='KORO')
h=lambda t:f'0:{int(t//60):02d}:{t%60:05.2f}'
o=open('soz.ass').read().split('Dialogue:')[0]
for a,b,c,m in json.load(open('soz.json')): o+=f"Dialogue: 0,{h(b)},{h(c+.12)},S,{{\\c&H32D2FF&\\fs56}}{AD[a]}{{\\r}}\\N{m}\n"
open('soz.ass','w').write(o)
