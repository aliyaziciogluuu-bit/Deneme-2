import sys
from PIL import Image,ImageDraw,ImageFont
m=Image.open(sys.argv[1]).convert('RGB');d=ImageDraw.Draw(m);f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',84)
for y,t,c in((1400,'Gece gece kim','white'),(1500,'çalıyor bu klarneti!','#ffd232')): d.text((540,y),t,font=f,fill=c,anchor='mm',stroke_width=10,stroke_fill='#160b2b')
m.save('ilk_kare.png')
