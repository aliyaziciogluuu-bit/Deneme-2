from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,random
W='/tmp/claude-0/s/300773791732/scratchpad/koro/kimlik/';F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
def kes(ad): im=Image.open(W+ad+'.png');return im.crop(im.getbbox())
def hale(im,r,c='#FFFFFF'):
    a=im.split()[3].filter(ImageFilter.MaxFilter(r*2+1));o=Image.new('RGBA',im.size,c);o.putalpha(a.filter(ImageFilter.GaussianBlur(1)));o.alpha_composite(im);return o
# profil
n=1600;p=Image.new('RGBA',(n,n),'#FFC93C');d=ImageDraw.Draw(p)
for i in range(24):
    if i%2: a=i*15;d.pieslice([-900,-900,n+900,n+900],a,a+15,fill='#FFB52E')
z=Image.open(W+'zirt.png');z=hale(z,9);z=z.crop((270,230,1330,1290)).resize((n,n),Image.LANCZOS);p.alpha_composite(z);p.convert('RGB').resize((800,800),Image.LANCZOS).save('profil.png')
q=p.convert('RGB').resize((98,98),Image.LANCZOS)
# kapak
w,h=2560,1440;k=Image.new('RGBA',(w,h));d=ImageDraw.Draw(k)
for y in range(h): g=min(1,y/950);d.line([(0,y),(w,y)],fill=(int(70+140*g),int(165+62*g),int(236+12*g)))
for x,y,r in((260,330,90),(360,290,120),(480,340,90),(2080,250,80),(2190,210,110),(2300,260,85),(1180,170,60),(1260,140,80),(1345,175,60)): d.ellipse([x-r*1.3,y-r*.75,x+r*1.3,y+r*.75],fill='#FFFFFF')
for c,y0,A,f,o in(('#8CC29A',900,80,.0032,0),('#6FB070',960,55,.0048,1.6)): d.polygon([(0,h)]+[(x,y0-A*math.sin(x*f+o)) for x in range(0,w+20,20)]+[(w,h)],fill=c)
for x,y in((150,880),(360,930),(2210,870),(2400,930)): d.rectangle([x,y,x+120,y+90],fill='#F7E6CB',outline='#4A3326',width=6);d.polygon([(x-18,y+4),(x+60,y-56),(x+138,y+4)],fill='#D2583F',outline='#4A3326',width=6);d.rectangle([x+45,y+30,x+75,y+62],fill='#7FC1E0',outline='#4A3326',width=5)
d.rectangle([0,1010,w,h],fill='#86BF5E');random.seed(2)
for _ in range(700): x,y=random.randint(0,w),random.randint(1020,h);d.line([x,y,x+4,y-16],fill=random.choice(['#74AE4E','#97CC6E']),width=5)
gm=kes('gemi');
for x,y,s in((120,470,360),(2150,430,330)): g=gm.resize((s,int(s*gm.height/gm.width)),Image.LANCZOS);k.alpha_composite(g,(x,y))
u=hale(Image.open(W+'uclu.png'),7);u=u.crop(u.getbbox());H=630;u=u.resize((int(H*u.width/u.height),H),Image.LANCZOS);print(u.size);k.alpha_composite(u,(2053-u.width,512))
d=ImageDraw.Draw(k);f=ImageFont.truetype(F,156)
for m,y,c in(('CÜMBÜŞ',640,'#FFFFFF'),('TAYFA',800,'#FFD84A')): d.text((530,y),m,font=f,fill=c,anchor='lm',stroke_width=16,stroke_fill='#1B1230')
d.text((534,897),'Türkü, şamata ve tuhaf misafirler',font=ImageFont.truetype(F,40),fill='#FFFFFF',anchor='lm',stroke_width=7,stroke_fill='#1B1230')
k.convert('RGB').save('kapak.png');k.crop((507,508,2053,931)).convert('RGB').save(W+'guvenli.png')
o=Image.new('RGB',(1560,1400),'#222');o.paste(k.convert('RGB').resize((1540,866)),(10,10));o.paste(k.crop((507,508,2053,931)).convert('RGB').resize((1080,295)),(10,890));o.paste(p.convert('RGB').resize((430,430)),(1110,890));o.paste(q,(10,1210));o.save(W+'on.png')
