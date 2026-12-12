const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const reqs=[];p.on('response',async r=>{const u=r.url();if(/equipment|character.*\.json|api/i.test(u)&&!/\.(png|jpg|js|css|woff)/.test(u)){reqs.push(u);try{const t=await r.text();if(/equip/i.test(u)||/inventory_type|"slot"/.test(t)){require('fs').writeFileSync('/tmp/claude-0/s/233639358346/scratchpad/arm2/eq_'+reqs.length+'.json',t)}}catch(e){}}});
await p.goto('https://worldofwarcraft.blizzard.com/fr-fr/forever/eu/armory/character/tim-jedusor',{waitUntil:'domcontentloaded',timeout:60000});
await p.waitForTimeout(15000);
console.log(reqs.join('\n'));
const t=await p.evaluate(()=>document.body.innerText);require('fs').writeFileSync('/tmp/claude-0/s/233639358346/scratchpad/arm2/text.txt',t);
const links=await p.evaluate(()=>[...document.querySelectorAll('a[href*="item"]')].map(a=>a.href+' | '+a.innerText.replace(/\s+/g,' ')));console.log(links.slice(0,40).join('\n'));
await b.close()})();
