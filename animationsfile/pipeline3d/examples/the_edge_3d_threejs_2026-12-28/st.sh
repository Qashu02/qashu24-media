# stills: list of frames
rm -f s/*; mkdir -p s; SKIP= node render.js s 540 $@ ; cd s; for f in 0*.jpg 1*.jpg; do [ -f $f ] && convert $f -gravity NorthWest -pointsize 40 -fill yellow -undercolor black -annotate +4+4 ${f%.jpg} $f; done; montage [01]*.jpg -tile 6x -geometry 400x+4+4 m.jpg
