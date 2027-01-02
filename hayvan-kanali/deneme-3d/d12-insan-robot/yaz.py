import sys
from PIL import Image,ImageDraw,ImageFont
i=Image.open(sys.argv[1]).convert('RGB');d=ImageDraw.Draw(i);f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',118)
p=[('dudu','#FFE27A'),('dudu','#FFFFFF'),('!','#FFE27A')];x=(1080-sum(f.getlength(t) for t,_ in p))/2
for t,c in p: d.text((x,96),t,font=f,fill=c,stroke_width=13,stroke_fill='#3A1A4F');x+=f.getlength(t)
i.save(sys.argv[2])
