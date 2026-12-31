#!/bin/bash
# Koala anime: 1. parça (an_1d) + 2. parça (an_2). Hit-stop+flaş (yakalama 4,8 sn), sarsıntılar, tek dosya, -14 LUFS
S=0.12; H=4.8
SH(){ echo "scale=780:1386,crop=720:1280:'30+if($1,22*sin(t*95),0)':'53+if($1,16*cos(t*80),0)'"; }
A1="between(t,7.07,7.4)+between(t,7.57,7.85)+between(t,14.12,14.45)"
A2="between(t,0.03,0.4)+between(t,1.9,2.2)+between(t,11.0,11.5)"
ffmpeg -nostdin -v error -y -i klipler/an_1d.mp4 -i klipler/an_2.mp4 -filter_complex "
[0:v]split=2[a][b];[a]trim=0:$H,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=$S[v1];[b]trim=$H,setpts=PTS-STARTPTS[v2];
[v1][v2]concat=n=2:v=1,eq=brightness=0.45:contrast=1.3:enable='between(t,4.8,4.89)',$(SH "$A1"),setsar=1[p1];
[1:v]$(SH "$A2"),setsar=1[p2];
[0:a]atrim=0:$H,asetpts=PTS-STARTPTS[a1];[0:a]atrim=$H,asetpts=PTS-STARTPTS[a2];anullsrc=r=32000:cl=stereo,atrim=0:$S[sil];
[1:a]aresample=32000[b2];
[p1][p2]concat=n=2:v=1:a=0[v];
[a1][sil][a2][b2]concat=n=4:v=0:a=1,loudnorm=I=-14:TP=-1.5[ao]" -map "[v]" -map "[ao]" -c:v libx264 -crf 18 -pix_fmt yuv420p -profile:v high -c:a aac -b:a 192k -ar 48000 -movflags +faststart kurgu/koala_anime_tam.mp4
