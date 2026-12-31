#!/bin/bash
# Koala anime v2: an_1d + an_dovus + an_final (yara yeşil ışığa çevrildi: yara_temizle.py) + döngü
F=0.12
SH(){ echo "scale=780:1386,crop=720:1280:'30+if($1,22*sin(t*95),0)':'53+if($1,16*cos(t*80),0)'"; }
FL(){ echo "eq=brightness=0.45:contrast=1.3:enable='$1'"; }
P1="$(FL 'between(t,4.8,4.89)'),$(SH 'between(t,7.07,7.4)+between(t,7.57,7.85)+between(t,14.12,14.45)')"
P2="$(FL 'between(t,2.5,2.59)+between(t,10.5,10.59)'),$(SH 'between(t,0.4,0.8)+between(t,2.5,2.9)+between(t,7.4,7.8)+between(t,10.5,11.0)')"
P3="$(SH 'between(t,1.15,1.6)+between(t,2.45,2.6)+between(t,9.0,9.4)+between(t,11.9,12.5)')"
seg(){ # giriş etiket bas son
 echo "[$1]trim=$3:$4,setpts=PTS-STARTPTS[$2];[$1a]atrim=$3:$4,asetpts=PTS-STARTPTS[$2a];"; }
fr(){ echo "[$1]tpad=stop_mode=clone:stop_duration=$F[$1f];anullsrc=r=48000:cl=stereo,atrim=0:$F[$1s];[$1a][$1s]concat=n=2:v=0:a=1[$1fa];"; }
ffmpeg -nostdin -v error -y -i klipler/an_1d.mp4 -i klipler/an_dovus.mp4 -i klipler/an_final_temiz.mp4 -loop 1 -t 0.8 -framerate 24 -i kurgu/ilk_kare_anime.png -filter_complex "
[0:v]fps=24,$P1,setsar=1,split=2[x0][x1];[0:a]aresample=48000,asplit=2[x0a][x1a];
[1:v]fps=24,$P2,setsar=1,split=4[y0][y1][y2][y3];[1:a]aresample=48000,asplit=4[y0a][y1a][y2a][y3a];
[2:v]fps=24,$P3,setsar=1,split=3[z0][z1][z2];[2:a]aresample=48000,asplit=3[z0a][z1a][z2a];
$(seg x0 a1 0 4.8)$(seg x1 a2 4.8 15.1)$(seg y0 b1 0 2.5)$(seg y1 b2 2.5 10.5)$(seg y2 b3 10.5 12)$(seg y3 b4h 12.9 15.1)[b4h]setpts=PTS/1.7,fps=24[b4];[b4ha]atempo=1.7[b4a];$(seg z0 c1 0.35 2.6)$(seg z1 c2h 2.6 7.25)[c2h]setpts=PTS/1.7,fps=24[c2];[c2ha]atempo=1.7[c2a];$(seg z2 c3 7.25 15.1)
$(fr a1)$(fr b1)$(fr b2)
[a1f][a1fa][a2][a2a][b1f][b1fa][b2f][b2fa][b3][b3a][b4][b4a][c1][c1a][c2][c2a][c3][c3a]concat=n=9:v=1:a=1[vv][aa];
[vv]settb=1/24[m];[3:v]format=yuv420p,setsar=1,fps=24,settb=1/24[s];
[m][s]xfade=transition=fade:duration=0.6:offset=40.988[v];
[aa]afade=t=out:st=40.638:d=0.8,apad=pad_dur=0.4,loudnorm=I=-14:TP=-1.5[ao]" -map "[v]" -map "[ao]" -shortest -c:v libx264 -crf 18 -pix_fmt yuv420p -profile:v high -c:a aac -b:a 192k -ar 48000 -movflags +faststart kurgu/koala_anime_v4.mp4
