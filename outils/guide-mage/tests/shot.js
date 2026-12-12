const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const w of [1280,720,390]){const p=await b.newPage({viewport:{width:w,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html');await p.waitForTimeout(1800);
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
console.log(w,'scrollWidth',sw,'errors',errs);
await p.screenshot({path:`s${w}.png`,fullPage:false});
if(w===390){await p.locator('#reals').screenshot({path:'reals390.png'})}
if(w===1280){await p.locator('#reals').screenshot({path:'reals1280.png'});await p.locator('#logs').screenshot({path:'logs1280.png'})}
await p.close()}
await b.close()})();
