const { chromium } = require('playwright'); const fs=require('fs');
const icon='<img src="data:image/png;base64,'+fs.readFileSync('../logo_badge.png').toString('base64')+'" style="width:100%;height:100%">';
const photo='data:image/jpeg;base64,'+fs.readFileSync('photo_clean.jpg').toString('base64');
const stripes='repeating-linear-gradient(-45deg,#FFCD11 0 22px,#111 22px 44px)';
function ad({w,h,head,sub,btn,tag,fs,pos}){const tall=h>1400;return `<style>*{margin:0;box-sizing:border-box}body{width:${w}px;height:${h}px;font-family:Inter,sans-serif;position:relative;overflow:hidden;background:#111}
.bg{position:absolute;inset:0;background:url('${photo}') center ${pos}/cover}
.top{position:absolute;left:0;right:0;top:0;height:${h*0.62}px;background:linear-gradient(180deg,rgba(17,17,17,.97) 0%,rgba(17,17,17,.88) 60%,rgba(17,17,17,0) 100%)}
.bot{position:absolute;left:0;right:0;bottom:0;height:${h*0.34}px;background:linear-gradient(0deg,rgba(17,17,17,.99) 0%,rgba(17,17,17,.94) 62%,rgba(17,17,17,0) 100%)}
.stripe{position:absolute;left:0;right:0;height:26px;background:${stripes}}
.tag{position:absolute;left:56px;right:56px;top:${tall?70:56}px;background:#FFCD11;color:#111;font-weight:900;font-size:46px;letter-spacing:.5px;padding:14px 20px;border-radius:10px;text-transform:uppercase;text-align:center;line-height:1.05;white-space:nowrap}
h1{position:absolute;left:56px;right:40px;top:${tall?200:172}px;color:#fff;font-weight:900;font-size:${fs}px;line-height:.98;letter-spacing:-3px;text-transform:uppercase}
h1 em{font-style:normal;color:#FFCD11}
.sub{position:absolute;left:56px;right:56px;bottom:${tall?250:228}px;color:#fff;font-weight:800;font-size:54px;line-height:1.08;letter-spacing:-1px}
.btn{position:absolute;left:56px;bottom:${tall?96:84}px;background:#FFCD11;color:#111;font-weight:900;font-size:50px;padding:26px 62px;border-radius:14px;letter-spacing:1px}
.logo{position:absolute;right:56px;bottom:${tall?64:52}px;display:flex;align-items:center;gap:14px}
.logo .i{width:172px;height:172px;filter:drop-shadow(0 4px 12px rgba(0,0,0,.45))}.logo .t{color:#fff;font-weight:900;font-size:34px;line-height:.95;letter-spacing:-.5px}.logo .t b{display:block;color:#FFCD11;font-size:15px;letter-spacing:5px;font-weight:800;margin-top:4px}
</style><div class="bg"></div><div class="top"></div><div class="bot"></div><div class="stripe" style="top:0"></div><div class="stripe" style="bottom:0"></div>
<div class="tag">${tag}</div><h1>${head}</h1><div class="sub">${sub}</div><div class="btn">${btn}</div><div class="logo"><div class="i">${icon}</div></div>`;}
const tag='Excavation &amp; equipment owners';
const ads=[
 {n:'p1_parked',tag,fs:104,pos:'55%',head:'Your <em>machines</em> are parked. The loan isn&rsquo;t.',sub:'Every idle day still costs you. We get it working in 7 days.',btn:'BOOK MY CALL'},
 {n:'p2_crew',tag,fs:108,pos:'55%',head:'Paying your crew to <em>stand around?</em>',sub:'Wages going out. No jobs coming in. We fix that in 7 days.',btn:'BOOK MY CALL'},
 {n:'p3_competitor',tag,fs:96,pos:'55%',head:'Your competitor got <em>the job.</em> You never even heard about it.',sub:'They show up on Google. You don&rsquo;t. We fix that in 7 days.',btn:'BOOK MY CALL'},
 {n:'p4_schedule',tag,fs:120,pos:'55%',head:'<em>Empty schedule</em> next week?',sub:'10 booked calls in 90 days, or you don&rsquo;t pay. Live in 7 days.',btn:'BOOK MY CALL'},
 {n:'p5_burning',tag,fs:112,pos:'55%',head:'Idle excavator = <em>money burning.</em>',sub:'Payments, insurance, wages. All while it sits. Let&rsquo;s get it working.',btn:'BOOK MY CALL'},
 {n:'p6_phone',tag,fs:104,pos:'55%',head:'How long will you <em>wait</em> for the phone to ring?',sub:'Stop waiting. 10 booked calls in 90 days, or you don&rsquo;t pay.',btn:'BOOK MY CALL'}
];
(async()=>{const b=await chromium.launch();
const only=(process.env.ONLY||'').split(',').filter(Boolean);
for(const a of ads.filter(x=>!only.length||only.includes(x.n))){for(const [sz,w,h] of [['4x5',1080,1350],['9x16',1080,1920]]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});await p.setContent(ad({w,h,...a}));await p.waitForTimeout(500);await p.screenshot({path:`${a.n}_${sz}.png`});await p.close();}}
await b.close();})();
