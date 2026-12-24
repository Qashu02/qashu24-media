cd /home/claude/work/d2/rb; export SKIP=1
nohup node render.js ../out 1080 $1 > ../r_$1.log 2>&1 &
