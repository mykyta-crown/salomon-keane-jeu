const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();let k=0;
p.on('response',async r=>{const t=r.request().resourceType();if(t==='xhr'||t==='fetch'){const u=r.url();if(/google|doubleclick|bing|navbar/.test(u))return;let body='';try{body=await r.text()}catch(e){};console.log(t,r.status(),u.slice(0,200),body.length);if(/rumination/i.test(body)){fs.writeFileSync('/tmp/claude-0/s/233639358346/scratchpad/arm2/eqapi.json',body);console.log('  -> has rumination')}}});
await p.goto('https://worldofwarcraft.blizzard.com/fr-fr/forever/eu/armory/character/tim-jedusor',{waitUntil:'domcontentloaded',timeout:60000});
await p.waitForSelector('.CharacterProfile-item',{timeout:30000});await p.waitForTimeout(4000);await b.close()})();
