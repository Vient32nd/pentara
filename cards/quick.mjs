// quick.mjs id,id|all out.jpg [W] : xem nhanh bố cục (1 lượt vẽ), không nền
import {open} from '/tmp/t/run3.mjs';import fs from 'fs';import {execSync} from 'child_process';
const lib=fs.readFileSync('/home/claude/cards/lib.js','utf8');const {CFG,DEF}=await import('/home/claude/cards/cfg.mjs?'+Date.now());
const W=+(process.argv[4]||300),H=Math.round(W*4/3),ms=4,{b,p,errs}=await open(640,360,{ev:1});await p.evaluate(l=>{EV(l);NA.S().set.q='2';NA.setQ&&NA.setQ();for(const c of NA.CH)NA.S().own[c.id]=1},lib);
let ids=process.argv[2]==='all'?await p.evaluate(()=>NA.CH.map(c=>c.id)):process.argv[2].split(',');
for(const id of ids){const c={...DEF,id,...CFG[id]};const t0=Date.now();const r=await p.evaluate(async([c,W,H,ms])=>EV('(async(c,W,H,ms)=>{const J=await CC.hero(c);const wp=n=>CC.wp(J,n),C=CID[c.id],c1=C.c,c2=C.c2;CC.cam(W,H,c.cam);if(c.fx){const f=eval("({"+c.fx+"}).fx");await f({...CC,J,wp,C,c1,c2,V})}return CC.shot(J,W,H,c.cam,ms,!!c.fx)})')(c,W,H,ms),[{...c,fx:c.fx&&c.fx.toString()},W,H,ms]).catch(e=>{errs.push(id+' '+String(e.stack||e).slice(0,900));return null});
 if(r){fs.writeFileSync(`raw/q-${id}.h`,Buffer.from(r.h,'base64'));fs.writeFileSync(`raw/q-${id}.f`,r.f?Buffer.from(r.f,'base64'):Buffer.alloc(W*H*8))}process.stdout.write(id+(r?' ':' LỖI ')+(Date.now()-t0)+'ms ')}
console.log(errs.filter(e=>!/KHR/.test(e)).slice(0,5).join('\n').slice(0,2200));await b.close();
fs.writeFileSync('raw/q.json',JSON.stringify({ids,W,H,bg:Object.fromEntries(ids.map(i=>[i,(CFG[i]||{}).bg||[7,1]]))}));
execSync(`python3 quick.py ${process.argv[3]}`,{stdio:'inherit',cwd:'/home/claude/cards'});
