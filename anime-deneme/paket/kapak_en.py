# Koala kapakları: videodan kare + yazı, 1080x1920
import subprocess,io
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='../hayvan-kanali/fontlar/Anton-TR.ttf'
def yap(ad,klip,t,satirlar,y):
    b=subprocess.check_output(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-i',f'klipler/{klip}.mp4','-frames:v','1','-f','image2pipe','-c:v','png','-'])
    im=Image.open(io.BytesIO(b)).convert('RGB').resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
    g=Image.new('L',(1,1920),0)
    for i in range(1920): g.putpixel((0,i),int(170*max(0,min(1,(i-y+260)/300))))
    im.paste((0,8,6),(0,0),g.resize(im.size)); d=ImageDraw.Draw(im)
    for m,boy,renk in satirlar:
        f=ImageFont.truetype(F,boy)
        while d.textlength(m,font=f)>940: boy-=4; f=ImageFont.truetype(F,boy)
        x0,y0,x1,y1=d.textbbox((0,0),m,font=f,stroke_width=10)
        d.text(((1080-x1-x0)/2,y-y0),m,font=f,fill=renk,stroke_width=10,stroke_fill=(0,0,0)); y+=y1-y0+18
    im.save(f'paket/{ad}.jpg',quality=93)
yap('kapak_A_EN','an_dovus',14.6,[('WHILE HE SLEEPS',150,'white'),('IT FIGHTS',240,(255,214,40))],1230)
