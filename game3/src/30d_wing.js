/* ============================================================ CÁNH MỀM: gốc cánh vỗ trước, khuỷu rồi đầu cánh trễ theo sau, lông rung theo gió */
const WGF={theron:.34},WCO={thessaly:1},WGX=/^(ravenna|lorelei)$/;
const WGL=`uniform vec4 uWa,uWb;uniform vec2 uWc;uniform mat4 uWm,uWi;uniform float uWt;
vec3 wgR(vec3 v,float r){float a=uWb.w*(uWa.x*smoothstep(0.,.62,r)+uWa.y*smoothstep(.38,1.,r)),b=uWb.w*(uWa.z*smoothstep(0.,.55,r)+uWa.w*smoothstep(.42,1.,r)),c=uWb.x*r,s=sin(c),k=cos(c);v=vec3(v.x,k*v.y-s*v.z,s*v.y+k*v.z);s=sin(b);k=cos(b);v=vec3(k*v.x-s*v.y,s*v.x+k*v.y,v.z);s=sin(a);k=cos(a);return vec3(k*v.x+s*v.z,v.y,k*v.z-s*v.x);}
void wgK(inout vec3 p,inout vec3 n){float k=uWc.x;if(k<.002)return;float g=uWb.w,a=-g*uWc.y*k,s=sin(a),c=cos(a);p=vec3(c*p.x-s*p.y,s*p.x+c*p.y,p.z);n=vec3(c*n.x-s*n.y,s*n.x+c*n.y,n.z);
 float d=p.x*g;if(d>0.){float q=3.75*(1.-exp(-d/.95))*k,r=mix(d/max(q,1e-3),.47+.05*min(d,2.),k*k);s=sin(q);c=cos(q);p=vec3(g*(s*r-s*p.z),p.y,(1.-c)*r+c*p.z);n=vec3(c*n.x-g*s*n.z,n.y,g*s*n.x+c*n.z);}p.z-=.33*k;p.y-=.02*k;}
float wgS(vec3 p){return clamp(length(p.xy)/uWb.z,0.,1.);}
`;
const WGP=`{vec3 wp=(uWm*vec4(transformed,1.)).xyz;float r=wgS(wp);wp=wgR(wp,r);wp.z+=uWb.y*r*r*(sin(uWt*6.3+wp.x*8.+wp.y*12.)+.6*sin(uWt*9.7-wp.y*17.+wp.x*5.));
#ifdef PLM
{float fv=uv.y*uv.y,fh=wp.x*23.+wp.y*9.;wp.z+=fv*(.007+uWb.y*1.7)*(sin(uWt*1.9+fh)+.55*sin(uWt*3.3+fh*1.7+uv.y*2.))-fv*uWb.x*.10;wp.y+=fv*.006*sin(uWt*1.5+fh*.8);}
#endif
vec3 wn=vec3(0.,0.,1.);wgK(wp,wn);transformed=(uWi*vec4(wp,1.)).xyz;}
`;
function wingPatch(m,u,key){const b0=m.onBeforeCompile,k0=m.customProgramCacheKey.bind(m);m.onBeforeCompile=(s,r)=>{b0&&b0.call(m,s,r);Object.assign(s.uniforms,u);
  s.vertexShader=WGL+s.vertexShader.replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\n{vec3 wq=(uWm*vec4(position,1.)).xyz;vec3 wn=wgR(transpose(mat3(uWi))*objectNormal,wgS(wq));wq=wgR(wq,wgS(wq));wgK(wq,wn);objectNormal=normalize(transpose(mat3(uWm))*wn);}').replace('#include <project_vertex>',"\n"+WGP+'#include <project_vertex>')};m.customProgramCacheKey=()=>'W'+key+k0();return m}
// gắn lưới vào cánh: vật liệu riêng dùng chung bộ số uốn của cánh đó
function wingMesh(J,n,k,q,s,m){const N=n.N,W=n.W||(n.W={a:{value:new THREE.Vector4()},b:{value:new THREE.Vector4(0,0,.01,N.side||1)},s:new Float32Array(12),c:{value:new THREE.Vector2(0,/b/.test(k)?-.10:.22)}});n.inn.updateMatrix();s.updateMatrix();const M=n.inn.matrix.clone().multiply(s.matrix);
  if(q.wsp===undefined){const p=q.g.attributes.position,v=V();let r=0;for(let i=0;i<p.count;i+=3){v.fromBufferAttribute(p,i).applyMatrix4(M);r=max(r,v.x*v.x+v.y*v.y)}q.wsp=sqrt(r)}
  W.b.value.z=max(W.b.value.z,q.wsp);const u={uWa:W.a,uWb:W.b,uWc:W.c,uWm:{value:M},uWi:{value:M.clone().invert()},uWt:uT};s.material=wingPatch(m(),u,'');if(s.material.userData.pl&&!WGF[J.id])s.material.defines={...(s.material.defines||{}),PLM:1};J.mats['w:'+k+':'+q.mat+':'+n.inn.children.length]=s.material;
  if(s.castShadow){const d=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking,side:THREE.DoubleSide});d.customProgramCacheKey=()=>'d';s.customDepthMaterial=wingPatch(d,u,'d')}}
// nhịp vỗ: nhịp xuống nhanh, nhịp lên chậm và khép bớt; ba đoạn cánh là ba lò xo nối đuôi
function wingUpd(J,o,N,s,P,v,t,dt,hov){const W=o.W;
  // khép kén: mới hiện ra thì đang cuộn trong cánh, một lát sau mới bung
  if(WCO[J.id]){if(J.cwt===undefined||J.cw===undefined){J.cwt=1;J.cw=1;J.cwh=1.0}if(J.cwf!==t){J.cwf=t;if(J.cwh>0){J.cwh-=dt;if(J.cwh<=0)J.cwt=0}if(s.dead)J.cwt=0;const u=J.cwt,k=u?J.cwk||8:5.2;J.cw=u?min(1,J.cw+(1.02-J.cw)*(1-Math.exp(-k*dt))):max(0,J.cw-dt*(.6+k*.6*J.cw));const c=J.cw*J.cw*(3-2*J.cw);if(c>.01){J.spine.rotateX(.26*c);J.chest.rotateX(.30*c);J.head.rotateX(.42*c);if(!s.dead&&(s.calm||!s.lx&&!s.lz)){J.hips.position.y+=.10*c;for(const S of['L','R']){const q=S==='L'?1:.86;J['th'+S].rotateX(-1.25*q*c);J['kn'+S].rotateX(1.75*q*c)}}}}W.c.value.x=J.cw*J.cw*(3-2*J.cw)}
  const cq=1-(J.cw||0),C=W.s,fx=WGF[J.id]??1,n_=N.anim==='wingn',air=!s.ground&&!s.dead,ph=(N.ph||0)+(n_?(N.i||0)*.7:0),am=n_?(N.am||.11)/.11*.75:1;
  W.k=lerp(W.k??0,air?1:0,1-Math.exp(-dt*7));W.f=(W.f??rnd(9))+dt*lerp(n_?1.5:1.35,n_&&hov?2.6:8.2,W.k);
  // lúc đứng yên thỉnh thoảng rũ cánh một cái
  W.r=(W.r??rnd(2,6))-dt;if(W.r<-1.5)W.r=rnd(5,11);const ru=W.r<0?sin(-W.r/1.5*PI):0,rq=ru*sin(-W.r*15)*.10*(1-W.k);
  const f=W.f-ph,st=sin(f+.38*sin(f)),up=max(0,cos(f)),A=lerp(.19,.44,W.k)*am,op=(v[42]-.55)*.5+(n_?P.act*.12:0)+W.k*.20;
  const y=(op+A*st-ru*.12*(1-W.k)-clamp(s.yr||0,-4,4)*.035*N.side+P.szv*.10)*cq,z=(n_?(N.up??.4):.35)*(op+A*st)*cq-(s.dead?.5:0)-clamp(s.vy||0,-9,9)*.012;
  const n=max(1,Math.ceil(dt/.016)),h=min(.02,dt/n);for(let i=0;i<n;i++){const S=(j,T,k,d)=>{C[j+1]+=((T-C[j])*k-C[j+1]*d)*h;C[j]+=C[j+1]*h},q=1+W.k*2.2;S(0,y,150*q,20);S(2,C[0],52*q,6.6);S(4,C[2],30*q,4.7);S(6,z,150*q,20);S(8,C[6],52*q,6.6);S(10,C[8],30*q,4.7)}
  const L=(x,m)=>clamp(x,-m,m)*fx,fold=up*lerp(.11,.34,W.k)*am;
  W.a.value.set(L((C[2]-C[0])*1.9+.05*sin(f-1.1)*am,.62),L((C[4]-C[2])*2.3+.08*sin(f-2)*am+fold*.45,.72),L((C[8]-C[6])*1.8-fold*.35,.6),L((C[10]-C[8])*2.2-fold*.7-.03*(1-W.k)+.035*sin(f-1.7)*am,.8));
  W.a.value.multiplyScalar(cq);W.b.value.x=cq*L(-C[1]*.035+rq,.35);W.b.value.y=(.0035+.006*W.k+min(.006,abs(P.szv)*.004)+abs(rq)*.06)*fx;
  o.g.quaternion.copy(o.q0).multiply(eq(_q1,0,N.side*C[0],N.side*C[6]))}
