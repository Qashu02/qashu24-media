#!/bin/bash
# renders the folders one after another, 2 processes each, resumable: queue.sh "dir nframes" ...
for job in "$@"; do set -- $job; d=$1; n=$2; h=$((n/2)); cd $d/rb; export SKIP=1
 for t in 1 2 3; do node render.js ../out 1080 0-$h > ../r_a.log 2>&1 & node render.js ../out 1080 $h-$n > ../r_b.log 2>&1 & wait; [ $(ls ../out | wc -l) -ge $n ] && break; done
 echo "$d done $(ls ../out|wc -l) $(date)" >> /home/claude/work/queue.log; done
