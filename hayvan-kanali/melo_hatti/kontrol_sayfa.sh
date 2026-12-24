d=/home/user/Deneme-2/hayvan-kanali/deneme-3d/$1; o=$2; t=$(mktemp -d); u=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $d/video.mp4); i=0
for x in $(python3 -c "import numpy as n;print(' '.join(f'{v:.1f}' for v in n.arange(0.05,$u,${3:-1.4})))"); do ffmpeg -v error -ss $x -i $d/video.mp4 -frames:v 1 -vf "scale=216:-1,drawtext=text='$x':fontcolor=yellow:fontsize=26:x=4:y=4:borderw=2" $t/$(printf %03d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -pattern_type glob -i "$t/*.jpg" -vf "tile=8x$(( (i+7)/8 ))" -frames:v 1 $o; rm -r $t
