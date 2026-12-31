const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');
(async()=>{const s=http.createServer((q,r)=>{const p=path.join(__dirname,q.url.split('?')[0]);fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':p.endsWith('html')?'text/html':p.endsWith('js')?'text/javascript':'font/ttf'});r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('console',m=>console.log(m.type(),m.text().slice(0,1500)));p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`http://localhost:${s.address().port}/index.html?w=360`);await p.evaluate(()=>init());
await p.evaluate(()=>{frame(45)});console.log(JSON.stringify(await p.evaluate(()=>window.DBG())));
await b.close();s.close()})()
