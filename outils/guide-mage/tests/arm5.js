const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:1000}});
await p.goto('https://worldofwarcraft.blizzard.com/fr-fr/forever/eu/armory/character/tim-jedusor',{waitUntil:'domcontentloaded',timeout:60000});
await p.waitForSelector('.CharacterProfile-item',{timeout:30000});await p.waitForTimeout(3000);
const base=await p.evaluate(()=>document.body.innerText);const out=[];
const n=(await p.$$('.CharacterProfile-item')).length;
for(let i=0;i<n;i++){const it=(await p.$$('.CharacterProfile-item'))[i];
 const name=await it.innerText();const ic=await it.evaluate(e=>(e.querySelector('.GameIcon-icon')||{}).style?.backgroundImage||'');
 await it.click();await p.waitForTimeout(1200);
 const t=await p.evaluate(()=>document.body.innerText);
 out.push({name,ic,t:t.replace(/^[\s\S]*?\n/,'').slice(0)});
 await p.keyboard.press('Escape');await p.waitForTimeout(500);

}
fs.writeFileSync('/tmp/claude-0/s/233639358346/scratchpad/arm2/click.json',JSON.stringify({base,out},null,1));
await b.close()})();
