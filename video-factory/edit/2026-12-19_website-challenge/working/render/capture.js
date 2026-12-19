// node capture.js <out.mp4> | --still t1,t2 <outdir>
const http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');const {chromium}=require('playwright');
const types={".css":"text/css",".woff2":"font/woff2",'.html':'text/html','.png':'image/png','.jpg':'image/jpeg','.ttf':'font/ttf','.svg':'image/svg+xml'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p==='/')p=path.join(__dirname,'index.html');fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);r.end();return;}r.writeHead(200,{'Content-Type':types[path.extname(p)]||'application/octet-stream'});r.end(d);});});
srv.listen(0,async()=>{const port=srv.address().port;const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
 await pg.goto(`http://127.0.0.1:${port}/`);await pg.evaluate(()=>document.fonts.ready);
 const el=await pg.$('#stage');
 if(process.argv[2]==='--still'){const ts=process.argv[3].split(',').map(Number),od=process.argv[4];fs.mkdirSync(od,{recursive:true});
  for(const t of ts){await pg.evaluate(t=>window.render(t),t);await el.screenshot({path:`${od}/t${t.toFixed(2)}.png`});}
 } else { const out=process.argv[2];const END=await pg.evaluate(()=>window.END);const N=Math.ceil(END*30);
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
  for(let i=0;i<N;i++){await pg.evaluate(t=>window.render(t),i/30);const buf=await el.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('frames',N);}
 await b.close();srv.close();});
