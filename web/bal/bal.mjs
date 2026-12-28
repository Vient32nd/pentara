// bal.mjs phần/tổng tệpRa [ids] : hai máy đánh nhau, đo số lần hạ được / bị hạ
import {open} from './run3.mjs';import fs from 'fs';
const [,,part='0/1',out='/tmp/bal0.json',ids='']=process.argv;const [i0,n0]=part.split('/').map(Number);
const H=JSON.parse(fs.readFileSync('/tmp/heroes.json'));const L=(ids?ids.split(','):H.map(h=>h.id)).filter((_,i)=>i%n0===i0);
const PAN=['valdemar','astraea','cordelia','bastian'];const SEC=+(process.env.SEC||50);
let R={};let S=null;const go=async()=>{if(S)await S.b.close().catch(()=>{});S=await open(320,180,{ev:1,seed:11});await S.p.evaluate(()=>{window.requestAnimationFrame=()=>0;NA.S().tut=1;EV('try{em=()=>{}}catch(e){}try{draw=()=>{}}catch(e){}try{rehearse=async()=>{}}catch(e){}ko=(s,e)=>{e.K=(e.K||0)+1;e.hp=e.max;e.dead=false}');})};
let n=0;for(const id of L){R[id]=[];for(const f of PAN){if(f===id)continue;if(n++%6===0)await go();const t0=Date.now();
 const r=await Promise.race([S.p.evaluate(async([a,b,SEC])=>{if(NA.G.mode)NA.leave(1);NA.S().own={[a]:1};await NA.startMatch({mode:'duel',me:a,foe:b,map:7,diff:2,lv:1});
  return EV(`(()=>{const D={...DIFF[2],hp:1,dmg:1};G.ui=0;G.phase='fight';G.pt=0;const[p,b]=G.f;for(const f of G.f){f.D=D;f.K=0;f.T=0;f.dead=false;const k=f.ch.hp/f.max;f.max=f.hp=f.ch.hp;f.pow=f.ch.pw;f.en=0}
  const N=Math.round(${SEC}/.04);const h=[p.hp,b.hp];let er=0;for(let i=0;i<N;i++){G.time=80;G.hs=0;G.slow=0;if(G.cine)G.cine.d=0;G.phase='fight';try{game(.04)}catch(e){er++;if(er>30)break}G.f.forEach((f,j)=>{if(f.hp<h[j])f.T+=h[j]-f.hp;if(f.hp<f.max*.30){f.hp=f.max}h[j]=f.hp})}
  return [b.T/b.max+0,p.T/p.max,er]})()`)},[id,f,SEC]),new Promise(r=>setTimeout(()=>r(null),60000))]).catch(e=>{console.log('loi',id,f,String(e).slice(0,160));return null});
 if(!r){n=0;continue}R[id].push([f,+r[0].toFixed(2),+r[1].toFixed(2),r[2]]);if(process.env.V)console.log(id,f,r,Date.now()-t0)}
 fs.writeFileSync(out,JSON.stringify(R))}
console.log('xong',S.errs.slice(0,3).join('\n').slice(0,300));await S.b.close();
