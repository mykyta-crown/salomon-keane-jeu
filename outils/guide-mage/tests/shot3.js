const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const w of [1280,390]){const p=await b.newPage({viewport:{width:w,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html');await p.waitForTimeout(1200);
console.log(w,'sw',await p.evaluate(()=>document.documentElement.scrollWidth),errs);
await p.evaluate(()=>document.querySelector('.nav').style.position='static');
await p.locator('#plan').screenshot({path:`plan${w}.png`});await p.locator('#stuff').screenshot({path:`stuff${w}.png`});
await p.close()}
await b.close()})();
