#!/bin/bash
sc=$1; shift
for f in "$@"; do npx remotion still src/Root.tsx Bean out/stills/f$(printf %04d $f).png --frame=$f --scale=$sc --gl=swangle --browser-executable=/usr/bin/google-chrome >/tmp/still.log 2>&1 || { echo "fail $f"; tail -5 /tmp/still.log; }; done
