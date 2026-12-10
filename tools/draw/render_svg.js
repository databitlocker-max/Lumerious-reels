const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const f of process.argv.slice(3)){await p.goto('file://'+path.resolve(f));await p.waitForTimeout(150);await p.screenshot({path:path.join(process.argv[2],path.basename(f).replace('.svg','.png'))});}
await b.close();})();
