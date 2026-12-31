/* ============================================================ CHUYỂN ĐỘNG GHI SẴN: lấy mẫu, chuyển tiếp mượt, trộn lên khung xương */
const MOF={},MON=57,_mI=[0,4,8,12,16,20,24,28,32,36],_mL=['hips','spine','chest','head','shR','elR','haR','shL','elL','haL'];
function moClip(n){let c=MOF[n];if(c)return c;const s=MO[n];if(!s)return null;const b=atob(s[2]),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);const w=new Int16Array(u.buffer),N=s[1],f=new Float32Array(N*MON);for(let i=0;i<N;i++)for(let j=0;j<MON;j++)f[i*MON+j]=w[i*MON+j]/(j<40?32767:8192);return MOF[n]={d:s[0],n:N,f}}
const _mT=new Float32Array(MON);
function moSample(n,t,loop,mir,out){const c=moClip(n);if(!c)return 0;let x=t/c.d;x=loop?((x%1)+1)%1:clamp(x);x*=c.n-1;const i=min(c.n-2,floor(x)),u=x-i,a=i*MON,b=a+MON,f=c.f,o=mir?_mT:out;for(let j=0;j<MON;j++)o[j]=f[a+j]+(f[b+j]-f[a+j])*u;for(let k=0;k<40;k+=4){const l=1/(hypot(o[k],o[k+1],o[k+2],o[k+3])||1);o[k]*=l;o[k+1]*=l;o[k+2]*=l;o[k+3]*=l}
  if(mir){const Q=(d,s)=>{out[d]=o[s];out[d+1]=-o[s+1];out[d+2]=-o[s+2];out[d+3]=o[s+3]};for(let k=0;k<16;k+=4)Q(k,k);for(let k=0;k<12;k+=4){Q(16+k,28+k);Q(28+k,16+k)}out[40]=-o[40];out[41]=o[41];out[42]=o[42];for(const[d,s]of[[43,50],[50,43]]){out[d]=-o[s];out[d+1]=o[s+1];out[d+2]=o[s+2];out[d+3]=o[s+3];out[d+4]=-o[s+4];out[d+5]=-o[s+5];out[d+6]=o[s+6]}}return 1}
function moMix(a,b,u){for(let k=0;k<40;k+=4){const s=a[k]*b[k]+a[k+1]*b[k+1]+a[k+2]*b[k+2]+a[k+3]*b[k+3]<0?-1:1;let l=0;for(let i=0;i<4;i++){a[k+i]+=(b[k+i]*s-a[k+i])*u;l+=a[k+i]**2}l=1/(sqrt(l)||1);for(let i=0;i<4;i++)a[k+i]*=l}for(let i=40;i<MON;i++)a[i]+=(b[i]-a[i])*u}
/* mo: danh sách đoạn [tên, từ, đến, tốc độ, lật gương] */
const moLen=m=>m.reduce((s,q)=>s+(q[2]-q[1])/(q[3]||1),0);
/* dáng nền khi đứng: trộn hai đoạn thở, trọng số [thân+chân, tay phải, tay trái] */
const MOB={
 calm:{c:'idA',w:[1,1,1]},sword:{c:'idA',c2:'idS',u:.42,w:[1,1,1]},low:{c:'idA',c2:'idS',u:.7,w:[1,1,1]},box:{c:'idA',a:'jab',w:[1,1,1]},boxm:{c:'idA',a:'jab',m:1,w:[1,1,1]},
 cast:{c:'idA',a:'idP',au:.42,w:[1,1,1]},castm:{c:'idA',a:'idP',au:.42,m:1,w:[1,1,1]},staff:{c:'idA',w:[1,0,.85]},staffg:{c:'idA',a:'idL',w:[1,0,.8]},prop:{c:'idA',w:[1,.15,.15]},gun:{c:'idA',c2:'idS',u:.3,w:[1,.6,.55]},own:{c:'idA',c2:'idS',u:.25,w:[1,0,0]},bow:{c:'idA',c2:'idS',u:.25,w:[1,0,0]},
 fold:{c:'idF',w:[1,1,1]},talk:{c:'idN',w:[1,1,1]},heavy:{c:'idA',c2:'idS',u:.3,w:[1,1,1]},R0:{c:'idA',c2:'idS',u:.25,w:[1,0,.9]},L0:{c:'idA',c2:'idS',u:.25,w:[1,.9,0]}};
const _mA=new Float32Array(MON),_mB=new Float32Array(MON),_mW=[0,0,0,0];
function moArms(o,b,u=1){for(let k=16;k<40;k+=4){let s=0,l=0;for(let i=0;i<4;i++)s+=o[k+i]*b[k+i];s=s<0?-1:1;for(let i=0;i<4;i++){o[k+i]+=(b[k+i]*s-o[k+i])*u;l+=o[k+i]**2}l=1/(sqrt(l)||1);for(let i=0;i<4;i++)o[k+i]*=l}}
function moUpd(J,dt,c,at,e){const P=J.p,T=J.stn,M=P.mo||(P.mo={o:new Float32Array(MON),s:new Float32Array(MON),q:new Float32Array(MON),b:new Float32Array(MON),w:0,al:1,k:null,f:.1,g:0});let on=0;
  // lớp nền: thở, dồn chân; chạy thì vung tay theo nhịp bước
  const ps=e.pose,sf=ps&&SHB[J.id],B=MOB[sf||T.mb]||MOB.calm,b=M.b;moSample(B.c,J.t*.92,1,B.m,b);if(B.c2){moSample(B.c2,J.t*.8,1,B.m,_mA);moMix(b,_mA,B.u)}if(B.a){moSample(B.a,B.a==='jab'?0:J.t*.9,1,B.m,_mA);moArms(b,_mA,B.au)}
  if(e.r>.01){moSample('jog',(P.ph+MOPH)*MO.jog[0],1,0,_mA);if(e.rn>.6){moSample('spr',(P.ph+MOPS)*MO.spr[0],1,0,_mB);moMix(_mA,_mB,(e.rn-.6)*1.6)}moMix(b,_mA,e.r)}
  M.g=clamp(M.g+(e.g?dt/.10:-dt/.22));if(M.g>0){moSample('idH',J.t,1,0,_mA);moMix(b,_mA,M.g)}
  const bw=e.b*(J.sf&&J.sf.pt?.15:1),W=_mW;W[0]=B.w[0]*bw;W[1]=lerp(lerp(B.w[1],.65*(B.w[1]>.3?1:.5),e.r)*bw,1,M.g);W[2]=lerp(lerp(B.w[2],.8*(B.w[2]>.3?1:.5),e.r)*bw,1,M.g);if(ps){if(sf&&ps==='show')W[0]=W[1]=W[2]=bw;else{W[0]=(J.sw??.62)*bw;W[1]=W[2]=ps==='show'?.22*bw:0}}if(e.nb>0){W[0]*=1-e.nb*.55;W[1]*=1-e.nb;W[2]*=1-e.nb}
  if(c&&c.mo){let t=at,i=0;while(i<c.mo.length-1){const q=c.mo[i],l=(q[2]-q[1])/(q[3]||1);if(t<l)break;t-=l;i++}const q=c.mo[i],l=(q[2]-q[1])/(q[3]||1);on=t<l+(c.hd||0)?1:0;const key=J.act.id+':'+i;if(M.k!==key){M.s.set(M.w>.02?M.o:b);M.al=0;M.f=i?.10:.085;if(M.w<=.02)M.o.set(b);M.k=key}
    moSample(q[0],q[1]+min(t,l)*(q[3]||1),0,q[4],M.q);if(M.al<1){M.al=min(1,M.al+dt/M.f);const u=M.al*M.al*(3-2*M.al);M.o.set(M.s);moMix(M.o,M.q,u)}else M.o.set(M.q)}
  M.w=clamp(M.w+(on?dt/.09:-dt/.34));const a=M.w*M.w*(3-2*M.w);W[3]=a;if(a>0){moMix(b,M.o,a);for(let i=0;i<3;i++)W[i]=lerp(W[i],c&&c.pw?c.pw[i]:1,a)}return W}
const _mq=new THREE.Quaternion(),moQ=(o,k)=>_mq.set(o[k],o[k+1],o[k+2],o[k+3]);
/* đứng ở sảnh: tướng tay không thì thả dáng tự nhiên hoàn toàn, tướng cầm đạo cụ giữ tay riêng, chỉ mượn nhịp thở và chân */
const SHB={erebus:'castm',phaedra:'castm',damien:'fold',rhen:'fold',jaxon:'fold',drake:'sword',cerberus:'heavy',seiran:'low',grumak:'heavy',ignara:'talk',astraea:'castm',ophaniel:'cast',felix:'talk',umbra:'low',silas:'cast',varek:'heavy'};
let MOPH=0,MOPS=0;
