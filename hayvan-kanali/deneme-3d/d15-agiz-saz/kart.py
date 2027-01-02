import json,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
import glob
M=json.load(open('saz.json'));a=ImageEnhance.Brightness(Image.open('../d14-kadife/ilk_kare2.png').convert('RGB').resize((720,1280))).enhance(.95)
fs=glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0];F=lambda s:ImageFont.truetype(fs,s)
K=[('istanbul','1','İSTANBUL','Ağız klarneti','düm ta tek · tek tek'),('karadeniz','2','KARADENİZ','Ağız kemençesi','hızlı, 7 zamanlı'),('akdeniz','3','AKDENİZ','Ağız curası + kaşık','kaşık havası, 9 zamanlı'),('halay','4','HALAY','Ağız zurnası + davul','güm · tek tek güm'),('ege','5','EGE ZEYBEĞİ','Ağız bağlaması','ağır, 9 zamanlı')]
k=[x[0] for x in K];T=[0]+[M[x][0]-.1 for x in k[1:]];E=T[1:]+[M['ege'][1]+.06];L=open('/tmp/claude-0/s/929839556212/scratchpad/l.txt','w')
for i,(ad,n,b,c,r) in enumerate(K):
    m=a.copy();d=ImageDraw.Draw(m,'RGBA');d.rounded_rectangle((40,70,680,330),30,fill=(18,10,40,225))
    d.text((360,125),f'{n}. {b}',font=F(50),fill='#ffd24a',anchor='mm');d.text((360,205),c,font=F(40),fill='white',anchor='mm');d.text((360,270),r,font=F(30),fill='#b9e6ff',anchor='mm')
    p=f'/tmp/claude-0/s/929839556212/scratchpad/krt{i}.png';m.save(p);L.write(f"file '{p}'\nduration {E[i]-T[i]:.3f}\n")
L.write(f"file '{p}'\n");L.close()
