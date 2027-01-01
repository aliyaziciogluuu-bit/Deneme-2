"""Nano Banana ekibi + aynalanmış köy arka planı → orta şeride (1546x423) sığan kanal kapağı."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
W='/tmp/claude-0/s/300773791732/scratchpad/koro/kimlik/';F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf';w,h=2560,1440
im=Image.open('adaylar/kapak_nb.jpg').convert('RGB');k=im.width/1500
sol=im.crop((0,0,int(526*k),im.height));bg=Image.new('RGB',(sol.width*2,sol.height));bg.paste(sol,(0,0));bg.paste(ImageOps.mirror(sol),(sol.width,0))
s=w/bg.width;bg=bg.resize((w,int(bg.height*s)),Image.LANCZOS);y0=int((bg.height-h)*.50);c=bg.crop((0,y0,w,y0+h)).convert('RGBA')
# kilim şeridi: ekibin alt kenarını kapatır
e=Image.open(W+'ekip.png');s=.655/k;e=e.resize((int(e.width*s),int(e.height*s)),Image.LANCZOS);bb=e.getbbox();X=1880-bb[2];Y=534-bb[1]
g=Image.new('RGBA',(w,h),(0,0,0,0));g.paste((60,15,40,255),(X+6,Y+10),e.split()[3]);c.alpha_composite(g.filter(ImageFilter.GaussianBlur(16)));c.alpha_composite(e,(X,Y));d=ImageDraw.Draw(c)
T=Y+e.height-14;print('ekip',X+bb[0],Y+bb[1],X+bb[2],'kilim',T)
d.rectangle([0,T,w,h],fill='#8E1F2B')
def serit(y,b,zemin,ic):
    d.rectangle([0,y,w,y+b],fill=zemin);a=b*1.25;x=-a/2
    while x<w+a: d.polygon([(x,y+b/2),(x+a/2,y+6),(x+a,y+b/2),(x+a/2,y+b-6)],fill=ic);d.polygon([(x+a*.25,y+b/2),(x+a/2,y+b*.27),(x+a*.75,y+b/2),(x+a/2,y+b*.73)],fill=zemin);x+=a
def dis(y,b,r,ters=0):
    for x in range(0,w,b): d.polygon([(x,y+(0 if ters else b)),(x+b/2,y+(b if ters else 0)),(x+b,y+(0 if ters else b))],fill=r)
y=T
for zz in range(3): d.rectangle([0,y,w,y+12],fill='#F2C14E');dis(y+12,26,'#F6EBD8',1);serit(y+44,92,'#1E6173','#F6EBD8');dis(y+142,26,'#F2C14E');serit(y+172,80,'#8E1F2B','#F2C14E');y+=252
d.rectangle([0,T,w,T+4],fill='#1B1230')
x0=690
for m,yy,cc,bo in(('TAYFA',796,'#FFD84A',138),('ŞAMATA',640,'#FFFFFF',138)): d.text((x0,yy),m,font=ImageFont.truetype(F,bo),fill=cc,anchor='lm',stroke_width=16,stroke_fill='#1B1230')
d.text((x0+4,889),'Türkü, şenlik ve tuhaf misafirler',font=ImageFont.truetype(F,36),fill='#FFFFFF',anchor='lm',stroke_width=7,stroke_fill='#1B1230')
c=c.convert('RGB');c.save('kapak.jpg',quality=92);c.save('kapak.png')
o=Image.new('RGB',(1560,1480),'#222');o.paste(c.resize((1540,866)),(10,10));o.paste(c.crop((507,508,2053,931)).resize((1540,421)),(10,890));o.paste(c.crop((0,508,2560,931)).resize((900,149)),(10,1322));o.save(W+'on.png')
v=c.crop((646,508,1914,931));v.save('telefonda_gorunen.jpg',quality=93)     # Studio uygulamasında görünen alan (3:1), 01.01.2027 21:25 ekran görüntüsünden
