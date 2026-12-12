const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [w,h,mob] of [[1280,900,false],[390,844,true]]){
const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1,hasTouch:mob,isMobile:mob});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html');await p.waitForTimeout(800);
const n=await p.evaluate(()=>[document.querySelectorAll('[data-tt]').length,[...document.querySelectorAll('[data-tt]')].filter(e=>!JSON.parse(document.getElementById('ttdata').textContent)[e.dataset.tt]).map(e=>e.outerHTML.slice(0,80))]);
console.log(w,'n',n[0],'missing',n[1].length,n[1].slice(0,5));
const sels=['.pd-it[data-k="head"]','label.it[data-tt="13253"]','.mi[data-tt="22267"]','.qx-ic[data-tt="11962"]','.qx-a .qx-ic','.wn'];
let i=0;for(const s of sels){const el=p.locator(s).first();await el.scrollIntoViewIfNeeded();
if(mob)await el.tap();else await el.hover();await p.waitForTimeout(200);
const r=await p.evaluate(()=>{const t=document.getElementById('tt');const b=t.getBoundingClientRect();return {on:t.classList.contains('on'),l:b.left,r:b.right,t:b.top,bo:b.bottom,txt:t.textContent.slice(0,40)}});
console.log(w,s,JSON.stringify(r));
await p.screenshot({path:`tt_${w}_${i++}.png`});}
console.log(w,'sw',await p.evaluate(()=>document.documentElement.scrollWidth),'errs',errs);await ctx.close();}
await b.close();})();
