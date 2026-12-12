const {chromium}=require('playwright');
const f=process.argv[2]||'file:///tmp/claude-0/s/233639358346/scratchpad/redesign/out.html';
(async()=>{const b=await chromium.launch();
for(const [w,h] of [[1440,900],[720,900],[390,844]]){
const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto(f);await p.waitForTimeout(900);
await p.screenshot({path:`sh_${w}_a.png`});
await p.evaluate(()=>document.getElementById('jouer').scrollIntoView());await p.waitForTimeout(500);
await p.screenshot({path:`sh_${w}_b.png`});
if(w<1100){await p.click('#menu');await p.waitForTimeout(400);await p.screenshot({path:`sh_${w}_c.png`});}
const info=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cur:document.getElementById('tbcur').textContent,act:[...document.querySelectorAll('.sn-nav a[aria-current=true]')].map(a=>a.textContent),tt:document.querySelectorAll('[data-tt]').length,route:document.getElementById('route').children.length,qx:document.getElementById('qx-grid').children.length}));
console.log(w,JSON.stringify(info),errs);await ctx.close();}
await b.close();})();
