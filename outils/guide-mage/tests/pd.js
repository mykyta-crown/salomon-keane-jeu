const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const w of [1440,820,390]){const p=await b.newPage({viewport:{width:w,height:1100}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html');await p.waitForTimeout(1200);
const r=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,avg:document.getElementById('avg').textContent,items:document.querySelectorAll('.pd-it[data-k]').length,det:document.getElementById('det').innerText.slice(0,60),h:document.getElementById('perso').offsetHeight}));
console.log(w,JSON.stringify(r),errs);
const el=await p.$('#perso');await el.screenshot({path:`pd-${w}.png`});
if(w===1440){await p.hover('.pd-it[data-k="r2"]');await p.waitForTimeout(400);await p.screenshot({path:'pd-hover.png'});}
await p.close()}
await b.close()})();
