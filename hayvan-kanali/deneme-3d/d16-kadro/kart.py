import sys
from PIL import Image,ImageDraw,ImageFont
P=sys.argv[1];F=lambda n,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{n}.otf',s)
K=[('solist','ŞAKİR','Solist','Kendini yıldız sanır,|hep saçını düzeltir'),('kadin','NAZLI','Kadın ses','Tatlı görünür,|lafı gediğine koyar'),('bas','PALA RIZA','Kalın ses','Az konuşur, her şeye|"düm" diye cevap verir'),
('k1','HİKMET AMCA','Ağız klarneti','Klarneti kayıp,|ağzıyla idare ediyor'),('davulcu','TIKIR CEMAL','Ağız darbukası','Konuşurken bile|ritmi durduramaz'),('genc','EFE','Genç ses','Kulaklığında hep|başka şarkı çalar'),
('k3','PERİHAN HOCA','Koro şefi','Yanlış notayı duyunca|kaşı havaya kalkar'),('k2','MUALLA','Üst ses','Herkesin sırrını bilir,|hiç tutamaz'),('k4','UYKUCU SALİH','Pes ses','Ayakta uyur,|ritme uygun horlar')]
W,H=1080,1920;m=Image.new('RGB',(W,H),'#1d1038');d=ImageDraw.Draw(m);d.text((W/2,70),'KORONUN KADROSU',font=F('Black',68),fill='#ffd232',anchor='mm')
cw,ch=340,580
for i,(a,n,g,k) in enumerate(K):
    x=20+(i%3)*(cw+10);y=135+(i//3)*(ch+10);im=Image.open(f'{P}/{a}.png').convert('RGB');im=im.crop((70,130,470,530)).resize((cw,cw));m.paste(im,(x,y));d.rectangle((x,y+cw,x+cw,y+ch),fill='#301c58');c=x+cw/2
    s=42
    while d.textlength(n,font=F('Black',s))>cw-24: s-=1
    d.text((c,y+cw+42),n,font=F('Black',s),fill='white',anchor='mm');d.text((c,y+cw+92),g,font=F('SemiBold',28),fill='#ffd232',anchor='mm')
    for j,l in enumerate(k.split('|')): d.text((c,y+cw+144+j*36),l,font=F('Medium',26),fill='#dcd2f5',anchor='mm')
m.save('kadro.png')
