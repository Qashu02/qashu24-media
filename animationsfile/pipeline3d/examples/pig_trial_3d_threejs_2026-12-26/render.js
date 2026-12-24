const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');
(async()=>{const [,,out,w,...fr]=process.argv;fs.mkdirSync(out,{recursive:true});
const s=http.createServer((q,r)=>{const p=path.join(__dirname,q.url.split('?')[0]);fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':p.endsWith('html')?'text/html':p.endsWith('js')?'text/javascript':'font/ttf'});r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:400,height:700}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()=='error')console.log(m.text().slice(0,400))});
await p.goto(`http://localhost:${s.address().port}/index.html?w=${w}`);let t=Date.now();await p.evaluate(()=>init());console.log('init',Date.now()-t);
let L=[];for(const a of fr){if(a=='thumb'){L.push(a)}else if(a.includes('-')){let[x,y,st,of]=a.split(/[-:+]/).map(Number);for(let i=x;i<y;i+=(st||1))L.push(i)}else L.push(+a)}
t=Date.now();let n=0;for(const f of L){const o=f=='thumb'?out+'/thumb.jpg':`${out}/${String(f).padStart(4,'0')}.jpg`;if(fs.existsSync(o)&&process.env.SKIP)continue;const d=await p.evaluate(f=>f=='thumb'?thumb():frame(f),f);fs.writeFileSync(o,Buffer.from(d.split(',')[1],'base64'));n++}
console.log(n,'frames',(Date.now()-t)/n,'ms each');await b.close();s.close()})().catch(e=>{console.log(e);process.exit(1)})
