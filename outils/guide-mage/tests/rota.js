const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const w of [1280,390]){const p=await b.newPage({viewport:{width:w,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await p.goto('file:///home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html');await p.waitForTimeout(500);
for(const s of ['af','fp','gv']){await p.click(`.rt-tabs .tab[data-s=${s}]`);await p.waitForTimeout(200);
const el=await p.$('#jouer');await p.mouse.move(0,0);await el.screenshot({path:`rota-${s}-${w}.png`});}
// interact: click some seg buttons on gv
const sw=await p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);console.log(w,sw,errs);await p.close()}
await b.close()})();
