// node cover2.js FRAME.jpg OUT.png  (cover from a frame of the opening shot, Jasmine's pick 2026-12-29)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/cover2.html');
await p.evaluate(async s=>{const i=document.getElementById('fg');i.src=s;await i.decode();},'file://'+process.argv[2]);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.locator('#stage').screenshot({path:process.argv[3]});await b.close();})();
