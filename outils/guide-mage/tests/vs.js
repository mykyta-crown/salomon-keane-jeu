const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const w of [1440,820,390]){const p=await b.newPage({viewport:{width:w,height:1000}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html#versus');await p.waitForTimeout(1500);
const r=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cur:(document.getElementById('tbcur')||{}).textContent,act:[...document.querySelectorAll('.sn-nav a[aria-current],.sn-nav a.on,.sn-nav a.act')].map(a=>a.textContent)}));
console.log(w,JSON.stringify(r),errs);
const el=await p.$('#versus');await el.screenshot({path:`vs-${w}.png`});await p.close()}
await b.close()})();
