const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const w of [1280,390]){const p=await b.newPage({viewport:{width:w,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html');await p.waitForTimeout(1200);
console.log(w,'sw',await p.evaluate(()=>document.documentElement.scrollWidth),errs);
await p.locator('#talents').screenshot({path:`tal${w}.png`});
if(w===1280){await p.click('#tab-g');await p.waitForTimeout(300);await p.locator('#talents').screenshot({path:'talg.png'});}
await p.close()}
await b.close()})();
