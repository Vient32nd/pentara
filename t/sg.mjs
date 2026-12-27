import {open} from './run3.mjs';const L=process.argv[2].split(','),TT=(process.argv[3]||'2.2').split(',').map(Number);const {b,p,errs}=await open(620,700,{ev:1,seed:7});
await p.evaluate(L=>{NA.S().tut=1;NA.S().set.q='2';NA.setQ&&NA.setQ();for(const h of L)NA.S().own[h]=1;NA.S().sel=L[0];EV('go("menu")')},L);await p.addStyleTag({content:'#ui>*:not(canvas),#top,#ui{visibility:hidden!important}'});await p.evaluate(()=>{window.__raf=window.requestAnimationFrame;window.requestAnimationFrame=()=>0});
for(const h of L){const e0=errs.length;await p.evaluate(async h=>{EV('LB.mode="detail";cur="detail"');await EV(`setLobby('${h}')`)},h);await p.waitForFunction(h=>EV(`LB.id==='${h}'&&!!LB.J`),h,{timeout:90000}).catch(()=>{});
await p.evaluate(()=>EV('G.mode="";LB.J.xi=-1;LB.J.act=null;LB.J.sf=null;LB.nx=99;showOff(1);window.__t=0'));let n=0;for(const t of TT){await p.evaluate(t=>EV(`while(window.__t<${t}){uT.value+=.04;lobby(.04);window.__t+=.04}LB.zm=0;draw()`),t);await p.screenshot({path:`/tmp/q/${h}_${n++}.jpg`,type:'jpeg',quality:85})}
if(errs.length>e0)console.log(h,errs.slice(e0,e0+2).join('|').slice(0,300))}
await b.close();
