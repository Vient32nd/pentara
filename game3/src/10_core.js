import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {clone as skClone} from 'three/addons/utils/SkeletonUtils.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';

/* ============================================================ TIỆN ÍCH */
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const PI=Math.PI,TAU=PI*2,{sin,cos,abs,min,max,sqrt,floor,hypot,atan2,random}=Math;
const clamp=(v,a=0,b=1)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t;
const rnd=(a=1,b)=>b===undefined?random()*a:a+random()*(b-a),pick=a=>a[floor(random()*a.length)];
const ease=t=>1-(1-t)**3,easeIO=t=>t<.5?4*t*t*t:1-((-2*t+2)**3)/2,back=t=>1+2.7*(t-1)**3+1.7*(t-1)**2;
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),UP=V(0,1,0);
const col=c=>new THREE.Color(c);
function rng(seed){let s=seed>>>0;return()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const hash2=(x,y)=>{const n=sin(x*127.1+y*311.7)*43758.5453;return n-floor(n)};
function vnoise(x,y){const i=floor(x),j=floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);
  return lerp(lerp(hash2(i,j),hash2(i+1,j),u),lerp(hash2(i,j+1),hash2(i+1,j+1),u),v)}
const fbm=(x,y,o=4)=>{let s=0,a=.5;for(let i=0;i<o;i++){s+=a*vnoise(x,y);x*=2.03;y*=2.03;a*=.5}return s};
/* nạp dữ liệu: bản web đóng gói .bin (nén gzip rồi trộn khoá), bản thường là .json */
async function getR(p,sig){for(let i=0;;i++){const c=new AbortController(),t=setTimeout(()=>c.abort(),45e3),x=()=>c.abort();if(sig)sig.addEventListener('abort',x);try{const r=await fetch(p,{...(i>1?{cache:'reload'}:{}),signal:c.signal});if(r.ok||i>3||r.status<500&&r.status!==429)return r}catch(e){if(i>3||sig&&sig.aborted)throw e}finally{clearTimeout(t)}await new Promise(r=>setTimeout(r,350*2**i))}}
// đọc dần để biết đã tải được bao nhiêu phần
async function bodyOf(r,on){const n=+r.headers.get('content-length')||0;if(!on||!n||!r.body||!r.body.getReader)return r.arrayBuffer();const R=r.body.getReader(),L=[];let g=0;for(;;){const{done,value}=await R.read();if(done)break;L.push(value);g+=value.length;on(min(1,g/n))}const u=new Uint8Array(g);let o=0;for(const x of L){u.set(x,o);o+=x.length}return u.buffer}
async function jget(p,o={}){const r=await getR(p,o.sig);if(!r.ok)throw Error(p+' '+r.status);if(!/\.bin(\?|$)/.test(p)){const j=await r.json();if(!j.z)return j;const t=atob(j.z),u=new Uint8Array(t.length);for(let i=0;i<u.length;i++)u[i]=t.charCodeAt(i);return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).json()}const b=await bodyOf(r,o.on),n=b.byteLength,u=new Uint8Array(b);let s=(0x9E3779B9^Math.imul(n,0x5bd1e995))>>>0||1;for(let i=0;i<n;i++){if((i&3)===0){s^=s<<13;s>>>=0;s^=s>>>17;s^=s<<5;s>>>=0}u[i]^=s>>>((i&3)*8)&255}return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).json()}
/* thứ tự dùng mạng: mô hình và tranh đang xem đi trước, mọi thứ tải ngầm phải chờ */
const NQ={n:0},PHN=matchMedia('(pointer:coarse)').matches&&min(screen.width,screen.height)<600;
const seeing=()=>{for(const m of document.images)if(!m.complete&&m.dataset.a){const r=m.getBoundingClientRect();if(r.width&&r.bottom>0&&r.top<innerHeight)return true}return false};
async function calm(ms=2e4){const t=Date.now();while((NQ.n||seeing())&&Date.now()-t<ms)await new Promise(r=>setTimeout(r,220))}
const fmt=n=>Math.round(n).toLocaleString('vi-VN');

/* ============================================================ LƯU TIẾN TRÌNH */
const KEY='ngu-an-save-1';
const newSave=()=>({v:1,gold:300,dust:60,own:{rhen:1},parts:{},relics:{},eq:[null,null,null],sel:'rhen',wish:null,pity:0,tower:0,
  free:{b:3,s:1,g:0},win:0,loss:0,hint:0,
  set:{sens:1,vol:.7,mus:.45,q:'auto',fov:76,shake:matchMedia('(prefers-reduced-motion:reduce)').matches?0:1}});
let S=newSave();
try{const j=JSON.parse(localStorage.getItem(KEY));if(j&&j.v===1){const n=newSave();S={...n,...j,free:{...n.free,...j.free},set:{...n.set,...j.set}}}}catch(e){}
let onSave=null;const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}onSave&&onSave()};



/* ============================================================ TEXTURE VẼ BẰNG CANVAS */
function cv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c}
function tex(c,rep,srgb=true){const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;if(rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rep,rep)}t.anisotropy=4;return t}
const TX={};
const poly=(g,x,y,r,n,a=0,skip=1)=>{g.beginPath();for(let i=0;i<=n;i++){const t=a+i*skip*TAU/n;g[i?'lineTo':'moveTo'](x+cos(t)*r,y+sin(t)*r)}g.closePath()};
const circ=(g,x,y,r)=>{g.beginPath();g.arc(x,y,r,0,TAU)};
function psuit(g,k,x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.beginPath();
  if(k===0){g.moveTo(0,-1);g.bezierCurveTo(1.3,.1,.9,.9,.15,.45);g.lineTo(.35,1);g.lineTo(-.35,1);g.lineTo(-.15,.45);g.bezierCurveTo(-.9,.9,-1.3,.1,0,-1)}
  else if(k===1){g.moveTo(0,1);g.bezierCurveTo(-1.6,-.2,-.7,-1.3,0,-.45);g.bezierCurveTo(.7,-1.3,1.6,-.2,0,1)}
  else if(k===2){g.moveTo(0,-1);g.lineTo(.7,0);g.lineTo(0,1);g.lineTo(-.7,0)}
  else{g.arc(0,-.45,.42,0,TAU);g.moveTo(-.05,.2);g.arc(-.45,.2,.42,0,TAU);g.moveTo(.87,.2);g.arc(.45,.2,.42,0,TAU);g.moveTo(-.3,1);g.lineTo(.3,1);g.lineTo(0,0)}
  g.fill();g.restore()}
// ấn chú riêng từng nhân vật: n cạnh sao, motif trung tâm
function sigil(n,skip,motif,size=512){return cv(size,size,(g,w)=>{const c=w/2;g.strokeStyle=g.fillStyle='#fff';g.shadowColor='#fff';g.shadowBlur=w*.012;g.lineCap='round';
  const R=k=>c*k;for(const[r,l]of[[.96,5],[.9,1.6],[.72,3],[.68,1.2],[.36,2.4]]){g.lineWidth=l*w/512;circ(g,c,c,R(r));g.stroke()}
  g.lineWidth=2.4*w/512;poly(g,c,c,R(.7),n,-PI/2,skip);g.stroke();if(skip>1){g.globalAlpha=.5;poly(g,c,c,R(.7),n,-PI/2+PI/n,skip);g.stroke();g.globalAlpha=1}
  for(let i=0;i<72;i++){const a=i/72*TAU,r=i%6?.93:.905;g.lineWidth=1.3*w/512;g.beginPath();g.moveTo(c+cos(a)*R(r),c+sin(a)*R(r));g.lineTo(c+cos(a)*R(.96),c+sin(a)*R(.96));g.stroke()}
  const rr=rng(n*91+skip*7+(motif.length||motif+3)*31);for(let i=0;i<24;i++){const a=i/24*TAU;g.save();g.translate(c+cos(a)*R(.81),c+sin(a)*R(.81));g.rotate(a+PI/2);g.lineWidth=2.6*w/512;g.beginPath();const u=w*.014;
    for(let k=0;k<3+floor(rr()*2);k++){g.moveTo((rr()*2-1)*u,(rr()*2-1)*u*1.6);g.lineTo((rr()*2-1)*u,(rr()*2-1)*u*1.6)}g.stroke();g.restore()}
  for(let i=0;i<n;i++){const a=-PI/2+i*TAU/n;g.shadowBlur=w*.02;circ(g,c+cos(a)*R(.7),c+sin(a)*R(.7),w*.017);g.fill()}
  g.save();g.translate(c,c);const u=R(.27);g.lineWidth=4*w/512;if(typeof motif==='number'){const im=cellTex(motif).image;g.shadowBlur=w*.02;g.drawImage(im,-u*1.12,-u*1.12,u*2.24,u*2.24)}else MOTIF[motif](g,u);g.restore()})}
const MOTIF={
  arrow(g,u){g.beginPath();g.arc(-u*.15,0,u*.92,-1.15,1.15);g.stroke();const x=-u*.15+cos(1.15)*u*.92,y=sin(1.15)*u*.92;g.beginPath();g.moveTo(x,-y);g.lineTo(-u*.42,0);g.lineTo(x,y);g.stroke();g.beginPath();g.moveTo(-u*.95,0);g.lineTo(u*.85,0);g.stroke();g.beginPath();g.moveTo(u*1.12,0);g.lineTo(u*.72,-u*.2);g.lineTo(u*.82,0);g.lineTo(u*.72,u*.2);g.closePath();g.fill();for(const k of[-1,1]){g.beginPath();g.moveTo(-u*.95,0);g.lineTo(-u*1.12,k*u*.2);g.moveTo(-u*.78,0);g.lineTo(-u*.95,k*u*.2);g.stroke()}},
  chain(g,u){for(let i=0;i<6;i++){g.save();g.rotate(i*PI/3);g.translate(0,-u*.74);g.rotate(PI/2);g.beginPath();g.ellipse(0,0,u*.44,u*.2,0,0,TAU);g.stroke();g.restore()}g.beginPath();g.moveTo(0,-u*.42);g.lineTo(u*.3,-u*.05);g.lineTo(0,u*.46);g.lineTo(-u*.3,-u*.05);g.closePath();g.fill();for(const k of[-1,1]){g.beginPath();g.moveTo(k*u*.12,-u*.2);g.quadraticCurveTo(k*u*.46,-u*.3,k*u*.4,-u*.62);g.stroke()}},
  wing(g,u){for(const k of[-1,1])for(let i=0;i<6;i++){const a=-.15+i*.30,l=u*(1.14-i*.13);g.save();g.scale(k,1);g.rotate(a);g.beginPath();g.moveTo(u*.08,0);g.quadraticCurveTo(l*.55,-u*.20,l,-u*.02);g.quadraticCurveTo(l*.55,u*.10,u*.08,0);g.stroke();g.restore()}g.beginPath();g.ellipse(0,-u*.72,u*.3,u*.1,0,0,TAU);g.stroke();g.beginPath();g.moveTo(0,-u*.4);g.lineTo(u*.09,u*.1);g.lineTo(0,u*.9);g.lineTo(-u*.09,u*.1);g.closePath();g.fill()},
  mask(g,u){g.beginPath();g.moveTo(-u*.72,-u*.66);g.bezierCurveTo(-u*.8,u*.4,-u*.4,u,0,u*1.04);g.bezierCurveTo(u*.4,u,u*.8,u*.4,u*.72,-u*.66);g.bezierCurveTo(u*.3,-u*.9,-u*.3,-u*.9,-u*.72,-u*.66);g.stroke();g.beginPath();g.moveTo(0,-u*.83);g.lineTo(0,u*1.02);g.stroke();for(const k of[-1,1]){g.beginPath();g.moveTo(k*u*.16,-u*.12);g.quadraticCurveTo(k*u*.36,-u*.44,k*u*.56,-u*.18);g.quadraticCurveTo(k*u*.36,-u*.02,k*u*.16,-u*.12);g.fill()}g.beginPath();g.moveTo(-u*.38,u*.36);g.quadraticCurveTo(0,u*.86,u*.38,u*.36);g.quadraticCurveTo(0,u*.6,-u*.38,u*.36);g.fill()},
  sunmoon(g,u){g.save();g.beginPath();g.rect(0,-u*1.4,u*1.4,u*2.8);g.clip();circ(g,0,0,u*.56);g.fill();for(let i=0;i<16;i++){const a=(i+.5)*PI/8,l=i%2?u*1.08:u*.84;g.beginPath();g.moveTo(cos(a-.09)*u*.64,sin(a-.09)*u*.64);g.lineTo(cos(a)*l,sin(a)*l);g.lineTo(cos(a+.09)*u*.64,sin(a+.09)*u*.64);g.fill()}g.restore();g.beginPath();g.arc(0,0,u*.98,PI/2,PI*1.5);g.arc(u*.30,0,u*.98,PI*1.40,PI*.60,true);g.closePath();g.fill();g.beginPath();g.moveTo(0,-u*1.12);g.lineTo(0,u*1.12);g.stroke()},
  dragon(g,u){const P=[];for(let i=0;i<=60;i++){const t=i/60,a=t*TAU*1.18+.5,r=u*(1.02-.62*t);P.push([cos(a)*r,sin(a)*r])}for(let i=0;i<60;i++){const t=i/60;g.lineWidth=u*(.05+.16*sin(min(1,t*1.5)*PI*.62));g.beginPath();g.moveTo(...P[i]);g.lineTo(...P[i+1]);g.stroke();if(i%4===0&&i<52){const[x,y]=P[i],l=hypot(x,y);g.lineWidth=u*.035;g.beginPath();g.moveTo(x,y);g.lineTo(x+x/l*u*.24-y/l*u*.1,y+y/l*u*.24+x/l*u*.1);g.stroke()}}const[x,y]=P[60],b=atan2(y-P[56][1],x-P[56][0]);g.save();g.translate(x,y);g.rotate(b);g.beginPath();g.moveTo(-u*.14,-u*.16);g.lineTo(u*.30,-u*.10);g.lineTo(u*.40,0);g.lineTo(u*.12,u*.03);g.lineTo(u*.32,u*.13);g.lineTo(-u*.1,u*.17);g.closePath();g.fill();g.lineWidth=u*.045;for(const k of[-.10,-.0]){g.beginPath();g.moveTo(k*u,-u*.13);g.quadraticCurveTo(-u*.2+k*u,-u*.24,-u*.42+k*u,-u*.40);g.stroke()}g.restore()},
  seal(g,u){poly(g,0,0,u,5,-PI/2,2);g.stroke();circ(g,0,0,u*.22);g.fill()},
  rock(g,u){poly(g,0,0,u,6,0);g.stroke();for(let i=0;i<6;i++){g.beginPath();g.moveTo(0,0);g.lineTo(cos(i*PI/3)*u,sin(i*PI/3)*u);g.stroke()}},
  leaf(g,u){for(let i=0;i<6;i++){g.rotate(PI/3);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(u*.45,-u*.5,0,-u);g.quadraticCurveTo(-u*.45,-u*.5,0,0);g.stroke()}},
  wind(g,u){for(let i=0;i<3;i++){g.rotate(TAU/3);g.beginPath();for(let t=0;t<1;t+=.05)g.lineTo(cos(t*4)*u*t,sin(t*4)*u*t);g.stroke()}},
  gear(g,u){for(let i=0;i<8;i++){g.rotate(PI/4);g.strokeRect(-u*.14,-u,u*.28,u*.25)}circ(g,0,0,u*.74);g.stroke();circ(g,0,0,u*.3);g.fill()},
  flame(g,u){g.beginPath();g.moveTo(0,-u);g.bezierCurveTo(u*1.1,0,u*.6,u,0,u);g.bezierCurveTo(-u*.7,u,-u*.9,u*.1,-u*.3,-u*.3);g.bezierCurveTo(-u*.2,0,u*.05,-.2*u,0,-u);g.stroke();circ(g,0,u*.45,u*.2);g.fill()},
  snow(g,u){for(let i=0;i<6;i++){g.rotate(PI/3);g.beginPath();g.moveTo(0,0);g.lineTo(0,-u);g.moveTo(0,-u*.55);g.lineTo(u*.25,-u*.8);g.moveTo(0,-u*.55);g.lineTo(-u*.25,-u*.8);g.stroke()}},
  moon(g,u){g.beginPath();g.arc(0,0,u,.6,TAU-.6);g.arc(u*.55,0,u*.72,TAU-1,1,true);g.closePath();g.fill()},
  suit(g,u){psuit(g,0,0,-u*.62,u*.38);psuit(g,1,u*.62,0,u*.38);psuit(g,3,0,u*.62,u*.38);psuit(g,2,-u*.62,0,u*.38)},
  bat(g,u){g.scale(u,u);g.beginPath();g.moveTo(0,-.2);g.lineTo(.12,-.42);g.lineTo(.2,-.15);g.quadraticCurveTo(.6,-.7,1,-.3);g.quadraticCurveTo(.75,-.1,.72,.2);g.quadraticCurveTo(.5,.02,.35,.3);g.quadraticCurveTo(.15,.2,0,.62);g.quadraticCurveTo(-.15,.2,-.35,.3);g.quadraticCurveTo(-.5,.02,-.72,.2);g.quadraticCurveTo(-.75,-.1,-1,-.3);g.quadraticCurveTo(-.6,-.7,-.2,-.15);g.lineTo(-.12,-.42);g.closePath();g.fill()},
  bolt(g,u){g.beginPath();[[.25,-1],[-.5,.15],[-.05,.15],[-.25,1],[.5,-.2],[.05,-.2]].forEach((p,i)=>g[i?'lineTo':'moveTo'](p[0]*u,p[1]*u));g.closePath();g.fill()},
  fox(g,u){for(let i=0;i<9;i++){g.save();g.rotate((i-4)*.33);g.beginPath();g.moveTo(0,u*.5);g.quadraticCurveTo(u*.22,-u*.4,0,-u);g.quadraticCurveTo(-u*.22,-u*.4,0,u*.5);g.stroke();g.restore()}},
  clock(g,u){circ(g,0,0,u);g.stroke();for(let i=0;i<12;i++){g.save();g.rotate(i*PI/6);g.fillRect(-u*.03,-u*.96,u*.06,u*(i%3?.12:.24));g.restore()}g.beginPath();g.moveTo(0,0);g.lineTo(0,-u*.7);g.moveTo(0,0);g.lineTo(u*.42,u*.24);g.stroke()},
  eye(g,u){g.beginPath();g.moveTo(-u,0);g.quadraticCurveTo(0,-u*1.05,u,0);g.quadraticCurveTo(0,u*1.05,-u,0);g.stroke();circ(g,0,0,u*.42);g.stroke();g.beginPath();g.ellipse(0,0,u*.1,u*.36,0,0,TAU);g.fill()},
  star(g,u){poly(g,0,0,u,8,-PI/2,3);g.stroke();circ(g,0,0,u*.2);g.fill()}};
const SIG={};const sig=ch=>SIG[ch.id]||(SIG[ch.id]=tex(sigil(ch.sg[0],ch.sg[1],ch.sg[2])));

const ATLAS_N=4;
const F={glow:0,spark:1,smoke:2,star:3,card:4,ring:5,shard:6,leaf:7,flame:8,bat:9,eye:10,num:11,snow:12,petal:13,streak:14,hex:15,feather:16,link:17,scale:18,mask:19,ember:20,moon:21,sun:22,rune:23,crystal:24,bubble:25,drop:26,gear:27,bfly:28,flareh:29,swirl:30,neb:31,heart:32,rose:33,web:34,skull:35,cloud:36,tali:37,lotus:38,claw:39,fang:40,bone:41,flask:42,seal:43,coin:44,soul:45,spider:46,mand:47};
function cardFace(k,c1='#7d2bff',ink='#2a0f4a'){return cv(128,192,(g,w,h)=>{g.fillStyle='#f3e9d2';g.beginPath();g.roundRect(0,0,w,h,12);g.fill();g.strokeStyle=c1;g.lineWidth=5;g.beginPath();g.roundRect(8,8,w-16,h-16,8);g.stroke();
  g.fillStyle=k%2?'#c11f4a':ink;psuit(g,k,w/2,h/2,34);psuit(g,k,24,30,9);g.save();g.translate(w-24,h-30);g.rotate(PI);psuit(g,k,0,0,9);g.restore()})}
function cardBack(c1='#4b1d8f',c2='#e6b85c'){return cv(256,384,(g,w,h)=>{g.fillStyle=c1;g.beginPath();g.roundRect(0,0,w,h,20);g.fill();g.strokeStyle=c2;g.lineWidth=5;g.beginPath();g.roundRect(14,14,w-28,h-28,12);g.stroke();g.lineWidth=1.5;
  g.save();g.beginPath();g.roundRect(20,20,w-40,h-40,9);g.clip();g.globalAlpha=.35;for(let i=-20;i<30;i++){g.beginPath();g.moveTo(i*22,0);g.lineTo(i*22+h,h);g.moveTo(i*22,0);g.lineTo(i*22-h,h);g.stroke()}g.globalAlpha=1;g.restore();
  g.fillStyle=c1;circ(g,w/2,h/2,78);g.fill();g.drawImage(tintC(sigil(5,2,'seal',256),c2),w/2-74,h/2-74,148,148)})}
const tintC=(c,k)=>cv(c.width,c.height,(g,w,h)=>{g.drawImage(c,0,0);g.globalCompositeOperation='source-in';g.fillStyle=k;g.fillRect(0,0,w,h)});
function initTex(){TX.flare=tex(cv(256,256,g=>{g.translate(128,128);g.globalCompositeOperation='lighter';for(const[a,l,w]of[[0,124,3.2],[PI/2,124,3.2],[PI/4,70,2],[-PI/4,70,2]]){g.save();g.rotate(a);const q=g.createLinearGradient(-l,0,l,0);q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(.5,'#fff');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.beginPath();g.moveTo(-l,0);g.quadraticCurveTo(0,-w*2,l,0);g.quadraticCurveTo(0,w*2,-l,0);g.fill();g.restore()}const q=g.createRadialGradient(0,0,0,0,0,40);q.addColorStop(0,'#fff');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(-40,-40,80,80)}));TX.cards=[0,1,2,3].map(k=>tex(cardFace(k)));TX.cback=tex(cardBack());
  TX.glow=tex(cv(128,128,g=>{const q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'#fff');q.addColorStop(.2,'rgba(255,255,255,.7)');q.addColorStop(.5,'rgba(255,255,255,.18)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128)}));
  TX.streak=tex(cv(512,32,g=>{const q=g.createLinearGradient(0,0,512,0);q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(.38,'rgba(255,255,255,.14)');q.addColorStop(.5,'#fff');q.addColorStop(.62,'rgba(255,255,255,.14)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.beginPath();g.ellipse(256,16,256,9,0,0,TAU);g.filter='blur(3px)';g.fill()}));
  TX.noise=tex(cv(256,256,g=>{const d=g.createImageData(256,256);for(let y=0;y<256;y++)for(let x=0;x<256;x++){const wr=(a,b)=>{const u=x/256,v=y/256;return lerp(lerp(fbm(a,b,5),fbm(a-8,b,5),u),lerp(fbm(a,b-8,5),fbm(a-8,b-8,5),u),v)};
    const n=clamp((wr(x/32,y/32)-.2)*1.55)*255,i=(y*256+x)*4;d.data[i]=d.data[i+1]=d.data[i+2]=n;d.data[i+3]=255}g.putImageData(d,0,0)}),1,false)}
