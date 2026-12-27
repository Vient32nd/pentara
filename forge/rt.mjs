import {open} from '/home/claude/anime/open.mjs';import fs from 'fs';
const id=process.argv[2],out=process.argv[3]||'/tmp/rt.png';const {b,p,errs}=await open('../forge/rt.html',900,1000);
const pose=id&&process.argv[4]==='bind'?{}:{shR:[.1,0,-.27],elR:[-.32,0,0],shL:[.1,0,.27],elL:[-.32,0,0],hips:[0,.12,0],spine:[0,-.12,0],thR:[-.05,0,-.09],thL:[-.05,0,.09],knR:[.12,0,0],knL:[.12,0,0],foR:[-.07,0,0],foL:[-.07,0,0]};
const V=[{cam:[1.5,1.25,5.4],at:[0,.99,0],fov:24},{cam:[.75,1.72,2.4],at:[0,1.54,0],fov:22}];const ims=[];
for(const v of V){const t=Date.now();const d=await p.evaluate(([id,o])=>RT.shot(id,o),[id,{...v,pose}]).catch(e=>{errs.push(String(e).slice(0,2500));return null});if(d){fs.writeFileSync(out.replace('.png',ims.length+'.png'),Buffer.from(d.split(',')[1],'base64'));ims.push(1)}console.log('shot',Date.now()-t,'ms')}
console.log(errs.slice(0,4).join('\n---\n').slice(0,3500));await b.close();
