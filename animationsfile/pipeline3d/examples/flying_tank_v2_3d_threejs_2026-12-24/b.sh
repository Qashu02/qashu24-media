cd /home/claude/work/d2 && python3 build3.py && npx esbuild main.js --bundle --format=iife --outfile=bundle.js 2>&1 | grep -iA4 error
