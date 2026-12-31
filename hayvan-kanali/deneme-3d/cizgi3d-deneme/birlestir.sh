#!/bin/bash
# kareler + CC0 müzik + olay sesleri → video.mp4 (kullanım: birlestir.sh KARE_KLASÖRÜ)
E=../../sesler/efekt; M=../../sesler/muzik/komik_sevimli.ogg
AD=(0.17 0.36 0.55 0.74 0.93 1.12 1.31 1.50 1.69 1.88 2.07); F="";L=""
for i in "${!AD[@]}"; do ms=$(python3 -c "print(int(${AD[$i]}*1000))"); F+="sine=f=$((150+i%2*25)):d=0.05,volume=0.10,afade=t=out:st=0.005:d=0.045,adelay=$ms:all=1[s$i];"; L+="[s$i]"; done
ffmpeg -nostdin -v error -y -framerate 30 -i "$1/k%04d.png" -i $M -i $E/pop.wav -i $E/whoosh.wav -filter_complex "[0:v]hqdn3d=1.2:1:2:2,scale=1080:1920:flags=lanczos,format=yuv420p[v];${F}[1:a]atrim=0:5,volume=-9dB,afade=t=out:st=4.5:d=0.5[m];[2:a]asplit[p1][p2];[p1]volume=0dB,adelay=2300:all=1[a];[p2]volume=-9dB,asetrate=30000,aresample=44100,adelay=3570:all=1[b];[3:a]volume=-8dB,adelay=3080:all=1[c];${L}[m][a][b][c]amix=inputs=$((${#AD[@]}+4)):normalize=0,loudnorm=I=-15:TP=-1.5,aresample=44100,atrim=0:5[s]" -map "[v]" -map "[s]" -t 5 -c:v libx264 -crf 16 -preset slow -profile:v high -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k video.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 video.mp4; ffmpeg -nostdin -v error -i video.mp4 -f null - && echo ÇÖZÜM_TAMAM
