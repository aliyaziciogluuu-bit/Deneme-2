"""yaz.py girdi çıktı"""
import sys
from PIL import Image,ImageDraw,ImageFont
i=Image.open(sys.argv[1]).convert('RGB');d=ImageDraw.Draw(i);F=lambda b:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',b)
d.text((540,330),'Terliğimi\nneden çaldın?',font=F(112),fill='#FFE14D',anchor='mm',align='center',stroke_width=14,stroke_fill='#1B1230',spacing=18)
i.save(sys.argv[2])
