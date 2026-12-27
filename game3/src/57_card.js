/* ============================================================ BÀI MA THUẬT: lá bài nạm vàng, cơn lốc bài, kiếm vàng */
const cardMat=(o={})=>{const m=new THREE.ShaderMaterial({uniforms:{m:{value:TX.fx_cards},t:uT,c:{value:col(o.c||'#b14bff')},a:{value:o.a??1},cell:{value:o.k??0},fl:{value:0},nr:{value:o.near??1.2}},defines:o.inst?{IC:1}:{},
  vertexShader:`varying vec2 u;varying vec3 vN,vE;varying float vk,vf;uniform float cell,fl;
#ifdef IC
attribute float ic,fa;
#endif
void main(){u=uv;vec4 p=vec4(position,1.);vec3 n=normal;vk=cell;vf=fl;
#ifdef IC
p=instanceMatrix*p;n=mat3(instanceMatrix)*n;vk=ic;vf=fa;
#endif
vN=normalize(normalMatrix*n);vec4 q=modelViewMatrix*p;vE=-q.xyz;gl_Position=projectionMatrix*q;}`,
  fragmentShader:`uniform sampler2D m;uniform float t,a,nr;uniform vec3 c;varying vec2 u;varying vec3 vN,vE;varying float vk,vf;
void main(){bool F=gl_FrontFacing;float k=F?floor(vk+.5):4.;vec2 q=F?u:vec2(1.-u.x,u.y);vec4 s=texture2D(m,vec2((k+clamp(q.x,.006,.994))*.2,q.y));if(s.a<.4)discard;
vec3 n=normalize(vN)*(F?1.:-1.),v=normalize(vE),r=reflect(-v,n);float mx=max(s.r,max(s.g,s.b)),mn=min(s.r,min(s.g,s.b)),sat=(mx-mn)/(mx+.02);
float gd=smoothstep(.02,.22,s.g-s.b)*smoothstep(.10,.45,mx),ne=smoothstep(.45,.85,sat)*smoothstep(.12,.5,mx)*(1.-gd);
float sh=pow(max(0.,dot(r,normalize(vec3(.45,.75,.55)))),5.)+.7*pow(max(0.,dot(r,normalize(vec3(-.7,.25,.65)))),9.);
float bd=smoothstep(.55,1.,sin((q.x*1.4+q.y*2.2+r.x*2.6+r.y*1.8)*3.3+t*1.6));
vec3 o=s.rgb*(.52+.45*max(0.,dot(n,normalize(vec3(.3,.8,.5)))));o+=s.rgb*gd*(sh*2.6+bd*.7)+vec3(1.,.86,.6)*gd*sh*sh*.5;o+=s.rgb*ne*(1.5+.45*sin(t*6.+q.y*7.));o+=s.rgb*bd*.12;
o=mix(o,s.rgb*2.2+c*1.5+vec3(.25),clamp(vf,0.,1.)*.72);float al=a*smoothstep(nr*.45,nr,length(vE));if(al<.01)discard;gl_FragColor=vec4(o,al);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`,transparent:true,depthWrite:(o.a??1)>.6,side:THREE.DoubleSide});return m};
const cglow=()=>TX.cglow||(TX.cglow=tex(cv(160,224,g=>{g.lineJoin='round';for(let i=0;i<13;i++){g.strokeStyle=`rgba(255,255,255,${.035+.012*i})`;g.lineWidth=40-i*3;g.beginPath();g.roundRect(32,32,96,160,10);g.stroke()}g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=2.5;g.stroke()})));
const suitT=k=>{const T=TX.suits||(TX.suits=[]);return T[k]||(T[k]=tex(cv(128,128,g=>{g.fillStyle='#fff';g.shadowColor='#fff';for(const b of[26,14,6]){g.shadowBlur=b;g.globalAlpha=b>20?.35:b>10?.5:1;psuit(g,k,64,64,30)}})))};
const cardQ=(k=0,o={})=>new THREE.Mesh(GEO.plane,cardMat({k,...o}));
// lá bài đang bay: xoay tít như đĩa, nghiêng về phía người nhìn
const vCard=(s=1,c='#b14bff',k=floor(random()*4),still=0)=>{const g=new THREE.Group(),w=new THREE.Group(),q=new THREE.Group(),m=cardQ(k,{c}),h=new THREE.Mesh(GEO.plane,addM(cglow(),c,{b:2.1}));m.scale.set(.52*s,.78*s,1);h.scale.set(.52*s*1.66,.78*s*1.40,1);q.add(m,h);w.add(q);if(!still){w.rotation.x=PI/2-.72;const z=rnd(TAU);m.onBeforeRender=()=>{q.rotation.z=z+uT.value*21}}g.add(w,glowS(c,1.5*s,.55));return g};
const suitPop=(p,k,s=1,c)=>{c=c||(k%3?'#ff3a6a':'#b46bff');for(let i=0;i<2;i++){const m=new THREE.Sprite(biasS(new THREE.SpriteMaterial({map:suitT(k),color:fxC(i?'#ffffff':c,1.5),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false})));m.position.copy(p);FX.add(m,i?.22:.46,z=>{m.scale.setScalar(s*(i?1.1:1.5)*(.35+ease(z)*(i?.7:1.25)));m.material.opacity=(1-z)**1.4})}film('burst',p,s*2.2,.34,{c,g0:.5,g1:1.1,pw:.65,off:.4})};
// đám lá bài dựng chung một lượt vẽ
function cardCloud(n,o={}){const g=GEO.plane.clone();g.userData={};const ic=new Float32Array(n),fa=new Float32Array(n);for(let i=0;i<n;i++)ic[i]=o.cell?o.cell(i):floor(random()*4);g.setAttribute('ic',new THREE.InstancedBufferAttribute(ic,1));const f=new THREE.InstancedBufferAttribute(fa,1);f.setUsage(THREE.DynamicDrawUsage);g.setAttribute('fa',f);const m=new THREE.InstancedMesh(g,cardMat({inst:1,...o}),n);m.frustumCulled=false;m.userData.fa=f;return m}
const _cm=new THREE.Matrix4(),_cq=new THREE.Quaternion(),_ce=new THREE.Euler(),_cs=V(),_cp=V();
const setCard=(m,i,p,q,s)=>m.setMatrixAt(i,_cm.compose(p,q,_cs.set(s*.667,s,s)));
// tung bài lả tả
function flyCards(p,n,o={}){n=Q.lv?n:n>>1;const m=cardCloud(n,{c:o.c}),P=[...Array(n)].map(()=>({p:p.clone().add(V(rnd(-1,1),rnd(-1,1),rnd(-1,1)).multiplyScalar(o.r||.35)),v:V(rnd(-1,1),rnd(-.25,1),rnd(-1,1)).normalize().multiplyScalar((o.v||7)*rnd(.45,1)),a:rnd(TAU),b:rnd(TAU),w:rnd(5,13)*(random()<.5?-1:1),s:(o.s||.34)*rnd(.7,1.25)}));
  return FX.add(m,o.d||1.25,(k,dt)=>{for(let i=0;i<n;i++){const x=P[i],d=max(0,1-dt*2.4);x.v.multiplyScalar(d);x.v.y-=(o.g??3.2)*dt;x.p.addScaledVector(x.v,dt);x.a+=x.w*dt;x.b+=x.w*.6*dt;setCard(m,i,x.p,_cq.setFromEuler(_ce.set(x.a,x.b,x.a*.3)),x.s*(k<.06?k/.06:k>.65?max(.001,(1-k)/.35):1))}m.instanceMatrix.needsUpdate=true})}
// cột lốc bài xoáy quanh một điểm
function cardVortex(p,n,o={}){n=Q.lv?n:n>>1;const m=cardCloud(n,{c:o.c,near:1.8}),R=o.r||1.25,H=o.h||3.1;return FX.add(m,o.d||.85,k=>{const e=ease(k);for(let i=0;i<n;i++){const u=i/n,a=i*2.399+e*11*(o.dir||1),y=((u+e*.9)%1),r=R*(.55+.45*sin(y*PI))*(k<.12?k/.12:1)*(k>.7?1-(k-.7)/.3*.9:1);_cp.set(p.x+cos(a)*r,p.y+y*H,p.z+sin(a)*r);setCard(m,i,_cp,_cq.setFromEuler(_ce.set(.35*sin(i),-a+PI/2,.25+.3*sin(i*3))),(o.s||.46)*(k<.1?k*10:k>.75?max(.001,(1-k)*4):1)*(sin(y*PI)**.5*.85+.15))}m.instanceMatrix.needsUpdate=true})}
// tia sáng mềm giữa hai điểm
function lance(a,b,c,w=.16,d=.24){const g=new THREE.BufferGeometry(),m=new THREE.Mesh(g,boltM()),P=[a.clone(),a.clone().lerp(b,.5),b.clone()],c1=fxC(c,1.5),c2=col('#ffffff').multiplyScalar(1.6);m.frustumCulled=false;m.renderOrder=6;const mk=k=>stripG(g,[[P,w*3.4*k,c1],[P,w*.9*k,c2]]);mk(1);return FX.add(m,d,k=>{mk(1-k*.7);m.material.opacity=(1-k)**1.3})}
// kiếm vàng: lưỡi bốn mặt có sống, chắn tay cong, chuôi quấn, núm ngọc; mũi hướng +z
let SWG=null;function vBlade(c='#ffd76a',s=1){if(!SWG){const fl=(P,T)=>{const g=new THREE.BufferGeometry(),p=[];for(const t of T)for(const i of t)p.push(...P[i]);g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.computeVertexNormals();return g};
    const L=1.55,w=.085,h=.026,P=[[0,0,L],[w*.72,0,L-.22],[w,0,.12],[-w,0,.12],[-w*.72,0,L-.22],[0,h,L-.24],[0,h,.12],[0,-h,L-.24],[0,-h,.12]];SWG={bl:fl(P,[[0,1,5],[1,2,6],[1,6,5],[0,5,4],[4,5,6],[4,6,3],[0,7,1],[1,7,8],[1,8,2],[0,4,7],[4,8,7],[4,3,8]]),gd:lock([[-.30,0,.20],[-.20,0,.07],[0,0,.05],[.20,0,.07],[.30,0,.20]],.040,{flat:.8,n:14,s:8,prof:t=>.55+.45*sin(t*PI)}),gr:new THREE.CylinderGeometry(.026,.030,.34,10).rotateX(PI/2).translate(0,0,-.13),pm:new THREE.SphereGeometry(.050,12,10).translate(0,0,-.33)};for(const k in SWG)SWG[k].userData.keep=1}
  const ev=HENV.rt?HENV.rt.texture:null,g=new THREE.Group(),M=(k,m,r,e,i)=>new THREE.MeshStandardMaterial({color:k,metalness:m,roughness:r,envMap:ev,envMapIntensity:1.5,emissive:e,emissiveIntensity:i,side:THREE.DoubleSide});g.add(new THREE.Mesh(SWG.bl,M('#ffe9b8',1,.14,c,.55)),new THREE.Mesh(SWG.gd,M('#f0b44a',1,.22,'#6a3a08',.3)),new THREE.Mesh(SWG.gr,M('#3a1a6a',.3,.5,'#1a0838',.4)),new THREE.Mesh(SWG.pm,M('#a24bff',.1,.1,'#a24bff',1.2)));const h=new THREE.Mesh(GEO.plane,addM(TX.streak,c,{b:1.4}));h.rotation.set(-PI/2,0,PI/2);h.scale.set(2.5,.55,1);h.position.z=.7;g.add(h);g.scale.setScalar(s);return g}
