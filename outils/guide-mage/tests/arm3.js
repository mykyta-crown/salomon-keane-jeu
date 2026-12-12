const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:1000}});
await p.goto('https://worldofwarcraft.blizzard.com/fr-fr/forever/eu/armory/character/tim-jedusor',{waitUntil:'domcontentloaded',timeout:60000});
await p.waitForSelector('.CharacterProfile-item',{timeout:30000});await p.waitForTimeout(3000);
const out=[];
const items=await p.$$('.CharacterProfile-item');
for(const it of items){try{await it.hover();await p.waitForTimeout(900);
const t=await p.evaluate(()=>{const e=[...document.querySelectorAll('div')].filter(x=>x.offsetParent&&/Niveau d.objet/.test(x.innerText)&&x.innerText.length<1500).map(x=>x.innerText);return e.sort((a,b)=>a.length-b.length).pop()||''});
const ic=await it.evaluate(e=>{const x=e.querySelector('.GameIcon-icon');return x?x.style.backgroundImage:''});
out.push({t,ic});}catch(e){out.push({err:e.message})}}
fs.writeFileSync('/tmp/claude-0/s/233639358346/scratchpad/arm2/hover.json',JSON.stringify(out,null,1));
await b.close()})();
