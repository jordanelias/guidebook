const {chromium}=require('playwright');
(async()=>{const SC=process.env.SC;const b=await chromium.launch({args:['--allow-file-access-from-files']});
for(const [name,vp,pre] of [['desktop-open',{width:1280,height:900},'open'],['phone-open',{width:390,height:844},'open'],['dialog',{width:1280,height:900},'dialog']]){
const p=await b.newPage({viewport:vp});await p.goto('file://'+SC+'/ramp3/index-t.html');await p.waitForSelector('#hero .ov');
if(pre==='open')await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
if(pre==='dialog'){await p.click('[data-how="3"]');await p.waitForTimeout(150);}
const r=await p.evaluate(()=>{
const parse=c=>{const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return null;const a=m[1].split(/[ ,\/]+/).map(Number);return {r:a[0],g:a[1],b:a[2],a:a.length>3?a[3]:1}};
const lum=({r,g,b})=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
const blend=(f,b)=>({r:f.r*f.a+b.r*(1-f.a),g:f.g*f.a+b.g*(1-f.a),b:f.b*f.a+b.b*(1-f.a),a:1});
const bgOf=e=>{let stack=[];for(let n=e;n;n=n.parentElement){const c=parse(getComputedStyle(n).backgroundColor);if(c&&c.a>0){stack.push(c);if(c.a>=1)break}}let base={r:255,g:255,b:255,a:1};for(let i=stack.length-1;i>=0;i--)base=blend(stack[i],base);return base};
const out=[];const seen=new Set();
document.querySelectorAll('body *').forEach(e=>{if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')return;const t=[...e.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).map(n=>n.textContent.trim()).join(' ');if(!t)return;
const cs=getComputedStyle(e);let fg=parse(cs.color);const bg=bgOf(e);fg=blend(fg,bg);const L1=lum(fg),L2=lum(bg);const ratio=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);const px=parseFloat(cs.fontSize),bold=parseInt(cs.fontWeight)>=700;const large=px>=24||(px>=18.66&&bold);const need=large?3:4.5;
if(ratio<need){const k=e.tagName+'.'+e.className+cs.color+'/'+JSON.stringify(bg);if(!seen.has(k)){seen.add(k);out.push([ratio.toFixed(2),need,e.tagName+'.'+e.className,t.slice(0,30),cs.color])}}});
// non-text: control borders vs their surroundings
const ui=[];document.querySelectorAll('select,button.btn,button.x,.chip,.tc').forEach(e=>{if(!e.offsetParent)return;const cs=getComputedStyle(e);const bc=parse(cs.borderTopColor),bg=bgOf(e.parentElement);if(!bc)return;const L1=lum(blend(bc,bg)),L2=lum(bg);const ratio=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);if(ratio<3&&e.matches('select,button')){const k=e.tagName+e.className;if(!seen.has(k)){seen.add(k);ui.push([ratio.toFixed(2),k])}}});
const bgb=parse(getComputedStyle(document.body).backgroundColor),fgb=parse(getComputedStyle(document.body).color);const ratioBody=(Math.max(lum(bgb),lum(fgb))+.05)/(Math.min(lum(bgb),lum(fgb))+.05);
return {fails:out,ui,bodyRatio:ratioBody.toFixed(2)}});
console.log(name,JSON.stringify(r));await p.close()}
await b.close()})()
