#!/bin/bash
# (SFXDB: effects level)
# om_build.sh <project dir> <slug> : render (2 parts in parallel) + sfx + mix + one-word subtitles -> <project>/out/<slug>.mp4, then the frame check
set -e; P=$(realpath $1); E=$(dirname $(realpath $0)); export PYTHONPATH=$E; . /home/claude/env.sh; cd $P; mkdir -p out
D=$(python3 -c "import json;print(json.load(open('audio/timing.json'))['segments'][-1]['end']+json.load(open('conf.json')).get('tail',2.2))"); M=$(python3 -c "print(round($D/2*30)/30)")
python3 scene.py --t0 0 --t1 $M --out out/c1.mp4 >out/c1.log 2>&1 & A=$!; python3 scene.py --t0 $M --out out/c2.mp4 >out/c2.log 2>&1 & B=$!; wait $A; wait $B
printf "file 'c1.mp4'\nfile 'c2.mp4'\n" > out/list.txt; ffmpeg -y -v error -f concat -safe 0 -i out/list.txt -c copy out/film.mp4
python3 sfx.py audio/sfx.wav; (cd $(dirname $P) && python3 $S/scripts/mix_soundtrack.py --project $(basename $P) --sfx-db ${SFXDB:--5} | tail -1); python3 $E/om_ass.py . out/subs.ass
ffmpeg -y -v error -i out/film.mp4 -i audio/mix.m4a -vf "ass=out/subs.ass" -c:v libx264 -preset veryfast -crf 20 -maxrate 4200k -bufsize 8400k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/$2.mp4
ls -l out/$2.mp4; ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of csv=p=0 out/$2.mp4; python3 $E/om_glitch.py out/$2.mp4
