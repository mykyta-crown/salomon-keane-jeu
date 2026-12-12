const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [w,h] of [[1440,1000],[720,1000],[390,844]]){
const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///tmp/claude-0/s/233639358346/scratchpad/redesign/out.html');await p.waitForTimeout(700);
await p.evaluate(()=>document.getElementById('donjons').scrollIntoView());await p.waitForTimeout(400);
await p.screenshot({path:`dj_${w}_a.png`});
await p.evaluate(()=>window.scrollBy(0,innerHeight*.9));await p.waitForTimeout(300);
await p.screenshot({path:`dj_${w}_b.png`});
const miss=await p.evaluate(()=>{const D=JSON.parse(document.getElementById('ttdata').textContent);const m=[];for(const d of JSON.parse(document.getElementById('djdata').textContent))for(const x of d.b)for(const l of x.loot)if(!D[l.i])m.push(l.i);return m});
// switch to scholomance and click a node
await p.click('#djt-scholomance');await p.waitForTimeout(300);
await p.evaluate(()=>document.getElementById('djPanel').scrollIntoView());await p.waitForTimeout(300);
await p.click('#djMap .dj-node[data-n="8"]');await p.waitForTimeout(800);
await p.screenshot({path:`dj_${w}_c.png`});
console.log(w,'sw',await p.evaluate(()=>document.documentElement.scrollWidth),'miss',miss,errs);await ctx.close();}
await b.close();})();
