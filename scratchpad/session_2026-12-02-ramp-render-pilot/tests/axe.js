const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const SC=process.env.SC;const axe=fs.readFileSync('/tmp/axe/node_modules/axe-core/axe.min.js','utf8');
const b=await chromium.launch({args:['--allow-file-access-from-files']});
const out={};
for(const [name,vp,pre] of [['desktop',{width:1280,height:900},null],['phone',{width:390,height:844},null],['open-all',{width:1280,height:900},'open'],['dialog',{width:1280,height:900},'dialog'],['plain-ot',{width:1280,height:900},'ot']]){
const p=await b.newPage({viewport:vp});await p.goto('file://'+SC+'/ramp3/index-t.html');await p.waitForSelector('#hero .ov');
if(pre==='open')await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
if(pre==='dialog'){await p.click('[data-how="3"]');await p.waitForTimeout(150);}
if(pre==='ot'){await p.selectOption('#selRole','ot');await p.waitForTimeout(100);}
await p.evaluate(axe);
const r=await p.evaluate(()=>axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}}));
console.log(name,'violations',r.violations.length,'incomplete',r.incomplete.length,'passes',r.passes.length);
r.violations.forEach(v=>console.log(' ',v.impact,v.id,v.nodes.length,'|',v.help,'|',v.nodes.slice(0,2).map(n=>n.target.join(' ')+' :: '+(n.any[0]||n.all[0]||n.none[0]||{}).message).join(' || ').slice(0,420)));
r.incomplete.forEach(v=>console.log('  incomplete',v.id,v.nodes.length));
await p.close();}
await b.close()})()
