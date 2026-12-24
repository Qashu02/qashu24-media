cd /home/claude/work/w2; rm -rf mo; node render.js mo 300 $@ |tail -1; ffmpeg -y -loglevel error -pattern_type glob -i 'mo/*.jpg' -vf "tile=9x4,scale=2000:-1" -frames:v 1 mo.jpg
