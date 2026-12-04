const {chromium}=require('playwright');
(async()=>{const SC=process.env.SC;const b=await chromium.launch({args:['--allow-file-access-from-files']});const errs=[];
const d=await b.newPage({viewport:{width:1440,height:900},colorScheme:'dark'});d.on('pageerror',e=>errs.push(e.message));
await d.goto('file://'+SC+'/ramp3/index-t.html?role=ot&len=ft&jur=FI');await d.waitForSelector('#hero .ov');
console.log('state',await d.evaluate(()=>[selRole.value,selScale.value,selLen.value,selJur.value,fsum.textContent]));
await d.screenshot({path:SC+'/r2-dark.png'});
await d.evaluate(()=>{s2.open=true});await d.waitForTimeout(100);
console.log('mine',await d.evaluate(()=>(document.querySelector('.mineline')||{}).innerText));
await d.evaluate(()=>document.getElementById('c2').scrollIntoView());await d.screenshot({path:SC+'/r2-s2.png'});
// reading with no translation (Finland)
const id=await d.evaluate(()=>{const b=document.querySelector('#c2 tr.mine [data-read]');return b?b.dataset.read:null});console.log('read id',id);
if(id){await d.click('#c2 tr.mine [data-read]');await d.waitForTimeout(150);await d.screenshot({path:SC+'/r2-pop.png'});console.log('pop',await d.evaluate(()=>dbody.innerText.slice(0,500)));await d.keyboard.press('Escape');}
await d.evaluate(()=>{window.dispatchEvent(new Event('beforeprint'))});console.log('print open',await d.evaluate(()=>[...document.querySelectorAll('details.sec')].every(x=>x.open)));
console.log('roles',await d.evaluate(()=>[document.querySelector('#c2 table').getAttribute('role'),document.querySelector('#c2 tbody tr').getAttribute('role'),document.querySelector('#c2 tbody td').getAttribute('role')]));
console.log('errs',errs);await b.close()})()
