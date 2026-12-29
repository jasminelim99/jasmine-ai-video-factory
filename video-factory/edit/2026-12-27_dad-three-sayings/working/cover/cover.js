// node cover.js OUT.png [object-position-x]
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/cover.html');if(process.argv[3])await p.evaluate(x=>document.getElementById('img').style.setProperty('--x',x),process.argv[3]);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.locator('#stage').screenshot({path:process.argv[2]});await b.close();})();
