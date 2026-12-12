# em7: kapanış sorusunu yalnız ekran yazısı olarak son anlatımdan sonra gösterir; son 0,4 sn'de söner (döngü karesi temiz kalır)
import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D = "/home/user/Deneme-2/evdeki-makine/videolar/em7-su-borusu-donunca"
srt = open(f"{D}/altyazi.srt").read().strip().split("\n\n")[-1].split("\n")[1]
def sn(x): h, m, s = x.replace(",", ".").split(":"); return int(h)*3600+int(m)*60+float(s)
t0 = sn(srt.split(" --> ")[1]) + 0.1
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/video.mp4"]))
t1 = dur - 0.4
print("soru", round(t0,2), "→", round(t1,2), "süre", round(dur,2))
f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 64)
satirlar = ["Senin evinde dış duvardan", "geçen boru var mı? 👇".replace(" 👇", "")]
W = 1080; yuk = 92; H = yuk*len(satirlar)+60
im = Image.new("RGBA", (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
gen = max(f.getlength(s) for s in satirlar) + 80
d.rounded_rectangle(((W-gen)/2, 0, (W+gen)/2, H), 28, fill=(12,22,45,215))
for i, s in enumerate(satirlar):
    d.text((W/2, 30+i*yuk+yuk/2), s, font=f, fill=(255,255,255,255), anchor="mm", stroke_width=3, stroke_fill=(0,0,0,255))
im.save("/tmp/claude-0/s/798670318420/scratchpad/em7_soru.png")
src = f"{D}/video.mp4"; tmp = f"{D}/_soru_tmp.mp4"
fl = (f"[1:v]format=rgba,fade=t=in:st={t0}:d=0.25:alpha=1,fade=t=out:st={t1-0.3}:d=0.3:alpha=1[s];"
      f"[0:v][s]overlay=0:H*0.2:enable='between(t,{t0},{t1})'[v]")
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-loop","1","-t",str(dur),"-i","/tmp/claude-0/s/798670318420/scratchpad/em7_soru.png",
                "-filter_complex",fl,"-map","[v]","-map","0:a","-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-c:a","copy","-shortest",tmp], check=True)
subprocess.run(["mv", tmp, src], check=True); print("tamam")
