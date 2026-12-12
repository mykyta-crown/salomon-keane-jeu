const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:900}});
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html');await p.waitForTimeout(600);
await p.evaluate(()=>document.getElementById('jouer').scrollIntoView());await p.waitForTimeout(600);
console.log(await p.evaluate(()=>['spe','jouer','logs'].map(i=>[i,Math.round(document.getElementById(i).getBoundingClientRect().top)]).concat([[scrollY,document.getElementById('tbcur').textContent]])));
await p.evaluate(()=>document.getElementById('menu').click());await p.waitForTimeout(400);
console.log(await p.evaluate(()=>['spe','jouer'].map(i=>[i,Math.round(document.getElementById(i).getBoundingClientRect().top)]).concat([[document.getElementById('tbcur').textContent]])));
await b.close();})();
