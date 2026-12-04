#!/bin/bash
set -e
cd ${WORK:-.}/proj
mkdir -p out/seq
for a in $(seq 0 120 $(( ${N:-1200} - 1 ))); do
  b=$((a+119)); [ $b -ge ${N:-1200} ] && b=$(( ${N:-1200} - 1 ))
  rm -rf out/chunk; mkdir -p out/chunk
  npx remotion render src/Root.tsx ${COMP:-Bean} out/chunk --sequence --image-format=jpeg --jpeg-quality=94 --frames=$a-$b --gl=swangle --browser-executable=/usr/bin/google-chrome --concurrency=1 --timeout=120000 >/tmp/render_$a.log 2>&1
  for f in out/chunk/*.jpeg; do n=$(basename $f .jpeg); n=${n#element-}; mv $f out/seq/$(printf %04d $((10#$n))).jpg; done
  echo "done $a-$b $(date +%T)"
done
