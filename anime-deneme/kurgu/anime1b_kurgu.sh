#!/bin/bash
# Seedance 1. parça (v2, göz düzeltmeli): hit-stop + flaş (yakalama 5.8), sarsıntı (duvar, yer, kesik), -14 LUFS
I=klipler/an_1b.mp4; O=kurgu/koala_anime_1.mp4; H=5.8; S=0.12
ffmpeg -nostdin -v error -y -i $I -filter_complex "
[0:v]split=2[a][b];
[a]trim=0:$H,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=$S[v1];
[b]trim=$H,setpts=PTS-STARTPTS[v2];
[v1][v2]concat=n=2:v=1,
eq=brightness=0.45:contrast=1.3:enable='between(t,5.8,5.89)',
scale=780:1386,crop=720:1280:'30+if(between(t,8.05,8.4)+between(t,8.75,9.05)+between(t,14.2,14.55),22*sin(t*95),0)':'53+if(between(t,8.05,8.4)+between(t,8.75,9.05)+between(t,14.2,14.55),16*cos(t*80),0)'[v];
[0:a]atrim=0:$H,asetpts=PTS-STARTPTS[a1];[0:a]atrim=$H,asetpts=PTS-STARTPTS[a2];
anullsrc=r=32000:cl=stereo,atrim=0:$S[sil];[a1][sil][a2]concat=n=3:v=0:a=1,loudnorm=I=-14:TP=-1.5[ao]" \
 -map "[v]" -map "[ao]" -c:v libx264 -crf 18 -pix_fmt yuv420p -profile:v high -c:a aac -b:a 192k -ar 48000 -movflags +faststart $O
