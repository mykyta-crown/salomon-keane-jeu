const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const w of [1280,390]){const p=await b.newPage({viewport:{width:w,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html');await p.waitForTimeout(500);
const el=await p.$('#quetes');await el.screenshot({path:`quest-${w}.png`});
const sw=await p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);console.log(w,sw,errs);await p.close()}
await b.close()})();
