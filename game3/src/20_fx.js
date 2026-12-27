/* ============================================================ RENDERER */
const canvas=$('#gl');
let renderer;try{renderer=new THREE.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'})}catch(e){window.bootFail&&bootFail('Trình duyệt này chưa bật WebGL nên chưa chạy được đồ họa 3D. Thử bật tăng tốc phần cứng hoặc mở bằng Chrome / Edge.');throw e}
renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.02;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
const mobile=matchMedia('(pointer:coarse)').matches&&!matchMedia('(pointer:fine)').matches;
const camera=new THREE.PerspectiveCamera(80,1,.05,900);
const uT={value:0};                 // đồng hồ dùng chung cho mọi shader
let scene=new THREE.Scene();        // cảnh hiện hành (sảnh hoặc võ đài)
const Q={lv:2,auto:true};           // 0 thấp, 1 vừa, 2 cao
let composer,rp,bloom,grade;
/* độ phân giải tự co giãn: đo nhịp khung hình thật, máy đuối thì hạ dần từng nấc, rảnh thì nâng lại */
// chương trình đổ bóng giữ lại suốt phiên: chiêu dùng lần hai khỏi dịch lại
// giữ lại một bản của mỗi loại hiệu ứng để thư viện không cấp mã chương trình mới ở lần dùng sau
{const H=new Map(),d=THREE.Material.prototype.dispose;THREE.ShaderMaterial.prototype.dispose=function(){const k=this.vertexShader+this.fragmentShader;if(H.size<400&&!H.has(k)){H.set(k,this);return}if(H.get(k)===this)return;d.call(this)}}
const pinP=()=>{const L=renderer.info.programs;if(L&&L.length!==pinP.n){pinP.n=L.length;}if(L&&(pinP.c||0)<520)for(const q of L)if(!q.pk){q.pk=1;q.usedTimes++;pinP.c=(pinP.c||0)+1}};
// dịch sẵn đúng dạng mà cảnh thật sẽ dùng (vẽ vào bộ đệm hậu kỳ), không chặn khung hình
const warmC=(o,s)=>{const t=renderer.getRenderTarget();renderer.setRenderTarget(composer?composer.readBuffer:null);let q;try{q=renderer.compileAsync(o,camera,s)}finally{renderer.setRenderTarget(t)}pinP();return q};
const GPUN=(()=>{try{const g=renderer.getContext(),e=g.getExtension('WEBGL_debug_renderer_info');return String(g.getParameter(e?e.UNMASKED_RENDERER_WEBGL:g.RENDERER))}catch(e){return ''}})(),GPUL=/swiftshader|llvmpipe|basic render|software/i.test(GPUN)?0:/intel(?!.*arc)|uhd|iris|mali|adreno [2-6]|radeon\(tm\) graphics|vega \d\b/i.test(GPUN)?1:2;
const RS={k:1,n:0,s:0,w:0,pr:1,set(k){this.k=k;const p=this.pr*k;renderer.setPixelRatio(p);renderer.setSize(innerWidth,innerHeight,false);if(composer){composer.setPixelRatio(p);composer.setSize(innerWidth,innerHeight)}try{if(Q.auto)localStorage.pt_rs=JSON.stringify([Q.lv,+k.toFixed(2)])}catch(e){}},
  tick(raw){if(!Q.auto||document.hidden||raw>.25)return;this.s+=raw;if(++this.n<(this.s>.9?22:50))return;const a=this.s/this.n;this.n=this.s=0;if(this.w>0){this.w--;return}if(a>.0205){if(this.k>.62){this.set(max(.6,this.k-(a>.03?.2:.1)));this.w=1}else if(a>.027&&Q.lv>0&&!TEST){Q.lv--;this.k=.85;setupComposer();this.w=3}}else if(a<.0142&&this.k<1&&(this.up=(this.up||0)+1)>5){this.up=0;this.set(min(1,this.k+.1));this.w=2}}};
const GRADE={uniforms:{tDiffuse:{value:null},uT,vig:{value:.35},chr:{value:0},ink:{value:0},sat:{value:1},tint:{value:new THREE.Color(1,1,1)},ta:{value:0},flash:{value:new THREE.Color(1,1,1)},fa:{value:0},blur:{value:0},warp:{value:0},asp:{value:1.7},ln:{value:0},lc:{value:new THREE.Color(1,1,1)},sw:{value:[0,1,2,3,4].map(()=>new THREE.Vector4(0,0,0,0))}},
  vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:`uniform sampler2D tDiffuse;uniform float uT,vig,chr,ink,sat,ta,fa,blur,warp;uniform vec3 tint,flash,lc;uniform float asp,ln;uniform vec4 sw[5];varying vec2 u;float H1(float n){return fract(sin(n*91.7)*4758.5);}
  void main(){vec2 d=u-.5;float r=length(d);vec2 q=u+d*sin(r*26.-uT*9.)*warp*.05;vec3 c;float hi=0.;
   for(int i=0;i<5;i++){if(sw[i].w<.002)continue;vec2 e=(u-sw[i].xy)*vec2(asp,1.);float l=length(e),x=(l-sw[i].z)/(.03+sw[i].z*.28);float w=exp(-x*x*3.)*sw[i].w;q-=e/max(l,.001)*w*x*.11/vec2(asp,1.);hi+=w*smoothstep(-.2,.5,x)*smoothstep(1.4,.5,x);}
   if(blur>.004){c=vec3(0.);for(int i=0;i<8;i++){float k=float(i)/7.*blur*.22;c+=vec3(texture2D(tDiffuse,q-d*(k+chr*.02)).r,texture2D(tDiffuse,q-d*k).g,texture2D(tDiffuse,q-d*(k-chr*.02)).b);}c/=8.;}
   else c=vec3(texture2D(tDiffuse,q-d*chr*.03).r,texture2D(tDiffuse,q).g,texture2D(tDiffuse,q+d*chr*.03).b);
   if(!(c.r+c.g+c.b<900.))c=vec3(0.);
   float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,sat);c=mix(c,l*tint*1.5,ta);c*=1.-vig*smoothstep(.3,.85,r)*1.3;c+=c*hi*.9;if(ln>.01){float an=atan(d.y,d.x*asp)*26.;float f=floor(uT*22.);float a=floor(an),z=fract(an);float v=mix(H1(a+f*7.),H1(a+1.+f*7.),z);c=mix(c,lc*1.25,smoothstep(.62,.95,v)*smoothstep(.3,.72,length(d*vec2(asp,1.)))*ln);}c=mix(c,flash,fa);
   if(ink>.004){vec2 px=vec2(1./(900.*asp),1./900.)*1.25;
    #define LQ(o) dot(min(texture2D(tDiffuse,q+(o)*px).rgb,1.),vec3(.3,.59,.11))
    float a1=LQ(vec2(-1.,-1.)),a2=LQ(vec2(1.,-1.)),a3=LQ(vec2(-1.,1.)),a4=LQ(vec2(1.,1.)),a5=LQ(vec2(0.,2.2)),a6=LQ(vec2(2.2,0.)),a7=LQ(vec2(0.,-2.2)),a8=LQ(vec2(-2.2,0.));
    float ed=length(vec2(a2+a4-a1-a3+(a6-a8)*.6,a3+a4-a1-a2+(a5-a7)*.6));vec2 g=u*vec2(asp,1.);
    #define VN(p) mix(mix(H1(dot(floor(p),vec2(1.,57.))),H1(dot(floor(p)+vec2(1.,0.),vec2(1.,57.))),smoothstep(0.,1.,fract(p.x))),mix(H1(dot(floor(p)+vec2(0.,1.),vec2(1.,57.))),H1(dot(floor(p)+vec2(1.,1.),vec2(1.,57.))),smoothstep(0.,1.,fract(p.x))),smoothstep(0.,1.,fract(p.y)))
    vec2 g1=g*7.,g2=g*26.,g3=g*vec2(240.,60.);float w=VN(g1)*.6+VN(g2)*.4,pp=VN(g3);float L=(a1+a2+a3+a4+a5+a6+a7+a8)/8.;L=clamp((L-.05)*1.25+(w-.5)*.22,0.,1.);
    float s1=smoothstep(.62,.50,L)*.20+smoothstep(.40,.30,L)*.27+smoothstep(.22,.13,L)*.33;s1=max(s1,smoothstep(.10,.34,ed*(.7+.6*w))*.86);
    vec3 pa=vec3(.955,.930,.865)*(.965+.05*pp)-.05*smoothstep(.45,1.,r)*w;vec3 ik=mix(pa,vec3(.045,.050,.065),clamp(s1,0.,.96));
    vec3 cc=c;float mx=max(cc.r,max(cc.g,cc.b)),mn=min(cc.r,min(cc.g,cc.b)),st=(mx-mn)/max(mx,.04);float rd=smoothstep(.45,.75,st)*smoothstep(.16,.34,mx)*smoothstep(.62,.40,cc.b/max(cc.r,.02))*step(cc.g,cc.r*.96);ik=mix(ik,mix(ik*vec3(1.05,.86,.62),cc*1.05,.65),rd*.85);
    float rv=smoothstep(0.,.18,ink*1.45-length(d*vec2(asp,1.))*.95-(1.-w)*.28);c=mix(c,ik,rv);c=mix(c,vec3(.05,.05,.06),smoothstep(.0,.5,rv)*smoothstep(1.,.5,rv)*.55);}
   c+=(fract(sin(dot(u*uT,vec2(12.98,78.2)))*43758.5)-.5)*.012;gl_FragColor=vec4(c,1.);}`};
function setupComposer(){const w=innerWidth,h=innerHeight;if(composer){composer.dispose?.();composer=null}
  const auto=mobile?0:1.35;const pr=[mobile?1:.85,mobile?1.2:1,min(devicePixelRatio||1,1.5)][Q.lv];RS.pr=pr;renderer.setPixelRatio(pr*RS.k);renderer.setSize(w,h,false);
  renderer.shadowMap.enabled=Q.lv>0;camera.aspect=w/h;camera.updateProjectionMatrix();if(Q.lv===0)return;
  const rt=new THREE.WebGLRenderTarget(w*pr,h*pr,{type:THREE.HalfFloatType,samples:Q.lv>1?(pr>1.2||GPUL<2?2:4):0});composer=new EffectComposer(renderer,rt);composer.setPixelRatio(pr*RS.k);composer.setSize(w,h);
  rp=new RenderPass(scene,camera);bloom=new UnrealBloomPass(new THREE.Vector2(w/2,h/2),.44,.5,.98);{const h=bloom.materialHighPassFilter;h.fragmentShader=h.fragmentShader.replace('vec4 texel = texture2D( tDiffuse, vUv );','vec4 texel=texture2D(tDiffuse,vUv);{float s=texel.r+texel.g+texel.b;if(!(s>=0.&&s<600.))texel=vec4(0.);else texel.rgb*=min(1.,26./max(s,1e-4));}')}{const z=bloom.setSize.bind(bloom);bloom.setSize=(a,b)=>z(max(2,a*.5),max(2,b*.5))}grade=new ShaderPass(GRADE);GU=grade.uniforms;GU.uT=uT;
  composer.addPass(rp);composer.addPass(bloom);composer.addPass(new OutputPass());composer.addPass(grade)}
let GU=GRADE.uniforms;
const SWV=[];// các sóng đang chạy: vị trí thế giới
function wave(p,str=.6,rad=8,dur=.6){if(SWV.length>4)SWV.shift();SWV.push({p:p.clone(),s:str,r:rad,d:dur,t:0})}
function waveUpd(dt){G.ink=max(0,(G.ink||0)-dt);if(GU.ink)GU.ink.value=lerp(GU.ink.value,G.ink>.35?1:0,1-Math.exp(-dt*(G.ink>.35?3.2:6)));const a=GU.sw.value;GU.asp.value=innerWidth/innerHeight;for(let i=SWV.length-1;i>=0;i--)if((SWV[i].t+=dt)>SWV[i].d)SWV.splice(i,1);for(let i=0;i<5;i++){const w=SWV[i];if(!w){a[i].w=0;continue}_v.copy(w.p).applyMatrix4(camera.matrixWorldInverse);if(_v.z>-.4){_v.set(0,0,0)}else _v.applyMatrix4(camera.projectionMatrix);const k=w.t/w.d,ds=max(1.5,w.p.distanceTo(camera.position)),R=w.r*ease(k)/ds/Math.tan(camera.fov*PI/360)*.5;a[i].set(_v.x*.5+.5,_v.y*.5+.5,min(1.6,R),w.s*(1-k)**1.3*S.set.shake)}}
let shF=0;function draw(){lodUpd(camera);{const m=renderer.shadowMap,h=G.mode&&(RS.k<1||Q.lv<2);m.autoUpdate=!h;if(h&&(shF^=1))m.needsUpdate=true}if(composer){rp.scene=scene;rp.camera=camera;composer.render()}else renderer.render(scene,camera);pinP()}
addEventListener('resize',()=>setupComposer());

