"""ilk kareye açılış yazısı: yaz.py girdi çıktı"""
import sys
from PIL import Image,ImageDraw,ImageFont
i=Image.open(sys.argv[1]).convert('RGB');d=ImageDraw.Draw(i);f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',int(i.width*.083))
d.text((i.width/2,i.height*.095),'Çamurla eve\ngirilmez!',font=f,fill='#FFE14D',stroke_width=11,stroke_fill='#1B1230',anchor='mm',align='center');i.save(sys.argv[2])
