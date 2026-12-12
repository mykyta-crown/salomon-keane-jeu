const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const q of ['catalyst']){const r=await p.goto('https://www.wowhead.com/forever/items/name:'+q,{waitUntil:'domcontentloaded',timeout:45000});console.log(r.status());await p.waitForTimeout(6000);
const l=await p.evaluate(()=>[...document.querySelectorAll('a[href*="/item="]')].map(a=>a.getAttribute('href')+' | '+a.innerText.trim()).filter(x=>x.length>12));console.log([...new Set(l)].slice(0,30).join('\n'));}
await b.close()})();
