const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('https://worldofwarcraft.blizzard.com/fr-fr/forever/eu/armory/character/tim-jedusor',{waitUntil:'domcontentloaded',timeout:60000});
await p.waitForTimeout(12000);
const h=await p.evaluate(()=>document.querySelector('.CharacterProfile-items, [class*="CharacterProfile-item"]')?.closest('div')?.parentElement?.outerHTML||'');
require('fs').writeFileSync('/tmp/claude-0/s/233639358346/scratchpad/arm2/items.html',h);
const r=await p.evaluate(()=>[...document.querySelectorAll('[href]')].map(a=>a.getAttribute('href')).filter(h=>/item/i.test(h)));console.log(r.join('\n'));
const n=await p.evaluate(()=>[...document.querySelectorAll('*')].filter(e=>e.children.length==0&&/Anneau de rumination|Fermoir/.test(e.textContent)).map(e=>{let x=e;for(let i=0;i<4&&x.parentElement;i++)x=x.parentElement;return x.outerHTML.slice(0,1500)}));console.log(n.join('\n----\n'));
await b.close()})();
