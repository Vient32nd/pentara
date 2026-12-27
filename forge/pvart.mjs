import {open} from '/home/claude/anime/open.mjs';import fs from 'fs';const [,,mode,ids,out='/tmp/art.jpg',cw='300',ch='400',cols='8']=process.argv;const {b,p,errs}=await open('../forge/rt.html',900,900);const L=ids.split(',');
if(mode==='art'){const d=await p.evaluate(([a,w,h,n])=>RT.art(a,w,h,n),[L,+cw,+ch,+cols]).catch(e=>{errs.push(String(e).slice(0,2500));return null});if(d)fs.writeFileSync(out,Buffer.from(d.split(',')[1],'base64'))}
else for(const id of L){const d=await p.evaluate(i=>RT.dump(i),id).catch(e=>{errs.push(String(e).slice(0,1500));return null});if(d)fs.writeFileSync(`/home/claude/forge/out/${id}/pose.json`,JSON.stringify(d))}
console.log(errs.slice(0,5).join('\n').slice(0,3000)||'ok');await b.close();
