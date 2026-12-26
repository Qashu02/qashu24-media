cd /home/claude/work/w11 && rm -f bundle.js && python3 ../common/tpl.py && python3 build3.py && npx esbuild main.js --bundle --format=iife --outfile=bundle.js 2>&1 | grep -iA4 error
