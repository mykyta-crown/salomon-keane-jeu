const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const w of [1280,390]){const p=await b.newPage({viewport:{width:w,height:1000}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html');await p.waitForTimeout(1200);
await p.screenshot({path:`top-${w}.png`});
const s=await p.$('#soir');await s.screenshot({path:`soir2-${w}.png`});
console.log(w,await p.evaluate(()=>[document.documentElement.scrollWidth,document.getElementById('avg').textContent,document.getElementById('gotN').textContent]),errs);await p.close()}
await b.close()})();
