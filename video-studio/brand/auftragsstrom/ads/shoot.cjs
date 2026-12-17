const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
for(const f of fs.readdirSync(__dirname).filter(x=>x.endsWith('.html'))){const h=f.includes('9x16')?1920:1350;
const p=await b.newPage({viewport:{width:1080,height:h}});await p.goto('file://'+__dirname+'/'+f);await p.waitForTimeout(1200);
const over=await p.evaluate(()=>document.body.scrollHeight>innerHeight);if(over)console.log('OVERFLOW',f);
await p.screenshot({path:__dirname+'/'+f.replace('.html','.png')});}await b.close()})();
