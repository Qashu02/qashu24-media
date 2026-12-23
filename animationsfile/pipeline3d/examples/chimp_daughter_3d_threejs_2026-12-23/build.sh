cd /home/claude/work/v
{ sed -n 1,6p main_cher.js; echo "import {B,skin} from './lib.js';import {home,school,garden,DOOR} from './home.js';"; sed -n 7,31p main_cher.js; cat body2.js; sed -n 73,109p main_cher.js; cat shots2.js; sed -n 208,214p main_cher.js; cat thumb.js; } > main.js && npx esbuild main.js --bundle --format=iife --outfile=bundle.js 2>&1 | grep -iA3 error
