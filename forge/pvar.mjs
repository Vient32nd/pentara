import {open} from '/home/claude/anime/open.mjs';import fs from 'fs';
// node pvar.mjs id out '[{pose},{pose}]' w h cols '{cam...}' : so các biến thể dáng
const [,,id,out,js,cw='300',ch='420',cols='4',ex='{}']=process.argv;const {b,p,errs}=await open('../forge/rt.html',900,900);
const C=JSON.parse(js).map(q=>({id,ry:.25,fov:26,cam:[.6,1.25,5.2],at:[0,1.02,0],pre:110,p:q,...JSON.parse(ex)}));const d=await p.evaluate(([c,w,h,n])=>RT.sheet(c,w,h,n),[C,+cw,+ch,+cols]).catch(e=>{errs.push(String(e).slice(0,1500));return null});if(d)fs.writeFileSync(out,Buffer.from(d.split(',')[1],'base64'));console.log(errs.slice(0,4).join('\n').slice(0,1500)||'ok');await b.close();
