"""ilk kareye BUM! yazısı: yaz.py girdi çıktı"""
import sys
from PIL import Image,ImageDraw,ImageFont
i=Image.open(sys.argv[1]).convert('RGB');l=Image.new('RGBA',(700,360),(0,0,0,0));ImageDraw.Draw(l).text((350,180),'BUM!',font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',190),fill='#FFE14D',stroke_width=18,stroke_fill='#1B1230',anchor='mm');l=l.rotate(7,resample=3);i.paste(l,(60,60),l);i.save(sys.argv[2])
