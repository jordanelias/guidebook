const {chromium}=require('playwright');
(async()=>{const SC=process.env.SC;const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1280,height:900}});await p.goto('file://'+SC+'/ramp3/index-t.html');await p.waitForSelector('#hero .ov');
console.log((await p.locator('body').ariaSnapshot()).slice(0,3800));
// keyboard: tab through first 14 stops
const stops=[];for(let i=0;i<16;i++){await p.keyboard.press('Tab');stops.push(await p.evaluate(()=>{const e=document.activeElement;const cs=getComputedStyle(e);return (e.tagName+' '+(e.id||'')+' '+(e.textContent||'').trim().slice(0,24)+' | outline '+cs.outlineStyle+' '+cs.outlineWidth)}));}
console.log(stops.join('\n'));
await b.close()})()
