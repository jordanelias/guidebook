const {chromium}=require('playwright');
(async()=>{const SC=process.env.SC;const b=await chromium.launch({args:['--allow-file-access-from-files']});const errs=[];
const d=await b.newPage({viewport:{width:1440,height:900}});d.on('pageerror',e=>errs.push(e.message));d.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await d.goto('file://'+SC+'/ramp3/index-t.html');await d.waitForSelector('#hero .ov');
await d.screenshot({path:SC+'/r1-top.png'});
// role leak test
await d.selectOption('#selRole','ot');await d.selectOption('#selRole','policy');await d.selectOption('#selRole','designer');
console.log('leak scale/words',await d.evaluate(()=>[selScale.value,selWords.value]));
await d.selectOption('#selRole','disabled');console.log('words after disabled',await d.evaluate(()=>selWords.value));
await d.selectOption('#selRole','designer');
// DOM order = visual order
await d.selectOption('#selRole','policy');console.log('policy dom',await d.evaluate(()=>[...document.querySelectorAll('#secs>details')].map(x=>x.id).join(',')));
console.log('url',await d.evaluate(()=>location.search));
await d.selectOption('#selRole','designer');
console.log('counts',await d.evaluate(()=>[...document.querySelectorAll('details.sec summary')].map(s=>s.innerText.replace(/\n/g,' ')).join(' | ')),'rows',await d.evaluate(()=>document.querySelectorAll('#c2 tbody tr').length));
await d.click('nav a[href="#s2"]');await d.waitForTimeout(250);console.log('hash',await d.evaluate(()=>location.hash));
await d.screenshot({path:SC+'/r1-s2.png'});
await d.evaluate(()=>{filt.open=true});await d.selectOption('#selLens','need:'+(await d.evaluate(()=>[...selLens.options].map(o=>o.value).find(v=>v.startsWith('need:')))).slice(5));
console.log('counts lens',await d.evaluate(()=>[...document.querySelectorAll('details.sec summary')].map(s=>s.innerText.replace(/\n/g,' ')).join(' | ')),'live',await d.evaluate(()=>live.textContent));
console.log('errors',errs);
const m=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true});m.on('pageerror',e=>errs.push(e.message));await m.goto('file://'+SC+'/ramp3/index-t.html');await m.waitForSelector('#hero .ov');await m.screenshot({path:SC+'/r1-ph.png'});
await m.evaluate(()=>{document.getElementById('s2').open=true});await m.waitForTimeout(100);await m.evaluate(()=>document.getElementById('c2').scrollIntoView());await m.screenshot({path:SC+'/r1-ph2.png'});
console.log('phone',JSON.stringify(await m.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}))),errs);await b.close()})()
