#!/bin/bash
# mux.sh wN name -> /home/claude/work/wN/name.mp4
cd /home/claude/work/$1; python3 ../common/cuts.py $1 caps; python3 ../common/cuts.py $1 mix; N=$(python3 ../common/cuts.py $1 seq)
ffmpeg -y -loglevel error -framerate 30 -i seq/%04d.jpg -i a/mixc.wav -vf "scale=1440:2560:flags=lanczos,format=yuv420p" -c:v libx264 -preset veryfast -crf 21.5 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest _t.mp4
ffmpeg -y -loglevel error -i _t.mp4 -c:v copy -af volume=-1.4dB -c:a aac -b:a 192k -movflags +faststart $2.mp4; rm _t.mp4
ffprobe -v error -show_entries format=duration,size:stream=width,height,avg_frame_rate,nb_frames -of default=nw=1 $2.mp4
ffmpeg -hide_banner -nostats -i $2.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2; echo $N
