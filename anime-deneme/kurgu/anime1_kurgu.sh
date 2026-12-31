#!/bin/bash
# Seedance 1. parça: hit-stop + flaş (yakalama), sarsıntı (duvar, yer, kesik), son 1,7 sn yakın kadraj (çift koala gizleme), -14 LUFS
I=klipler/an_1.mp4; O=kurgu/koala_anime_1.mp4; H=5.0; S=0.12
ffmpeg -nostdin -v error -y -i $I -filter_complex "
[0:v]split=3[a][b][c];
[a]trim=0:$H,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=$S[v1];
[b]trim=$H:13.3,setpts=PTS-STARTPTS[v2];
[c]trim=13.3,setpts=PTS-STARTPTS,crop=405:720:215:0,scale=720:1280:flags=lanczos[v3];
[v1][v2][v3]concat=n=3:v=1,
eq=brightness=0.45:contrast=1.3:enable='between(t,5.0,5.09)',
scale=780:1386,crop=720:1280:'30+if(between(t,7.45,7.8)+between(t,8.05,8.35)+between(t,14.15,14.5),22*sin(t*95),0)':'53+if(between(t,7.45,7.8)+between(t,8.05,8.35)+between(t,14.15,14.5),16*cos(t*80),0)'[v];
[0:a]atrim=0:$H,asetpts=PTS-STARTPTS[a1];[0:a]atrim=$H,asetpts=PTS-STARTPTS[a2];
anullsrc=r=48000:cl=stereo,atrim=0:$S[sil];[a1][sil][a2]concat=n=3:v=0:a=1,loudnorm=I=-14:TP=-1.5[ao]" \
 -map "[v]" -map "[ao]" -c:v libx264 -crf 18 -pix_fmt yuv420p -profile:v high -c:a aac -b:a 192k -ar 48000 -movflags +faststart $O
