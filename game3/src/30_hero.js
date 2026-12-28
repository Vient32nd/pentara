/* ============================================================ TƯỚNG: nạp mô hình dựng sẵn, vật liệu PBR, vải và tóc bay */
const JH=['hips','spine','chest','neck','head','shL','shR','elL','elR','haL','haR','thL','thR','knL','knR','foL','foR','slL','slR'],JQ=['hq','tHL','tHR','kHL','kHR','fHL','fHR'];
const HRO={},hroP={},heroGL=new GLTFLoader();let hairN=null,decP=null;
const heroU={rimD:{value:V(-.55,.45,-.7)},rimK:{value:1}};
const b64=s=>{const I=atob(s),U=new Uint8Array(I.length);for(let i=0;i<U.length;i++)U[i]=I.charCodeAt(i);return U};
// bộ giải nén lưới: ưu tiên bản WebAssembly, không được thì dùng bản JavaScript thuần
const meshDec=()=>decP||(decP=(async()=>{let d=JSMeshDec;try{if(MeshoptDecoder.supported){await MeshoptDecoder.ready;d=MeshoptDecoder}}catch(e){}heroGL.setMeshoptDecoder(d)})());
async function heroTex(s,name){const im=await createImageBitmap(new Blob([b64(s)],{type:'image/webp'}),{premultiplyAlpha:'none',colorSpaceConversion:'none'});const t=new THREE.Texture(im);t.flipY=false;t.colorSpace=/_n\./.test(name)?THREE.NoColorSpace:THREE.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return t}

/* vải: nếp nhăn + vân dệt dùng chung */
const flatN=()=>{const t=new THREE.DataTexture(new Uint8Array([128,128,150,255]),1,1);t.needsUpdate=true;t.userData={keep:1};return t};
const CLT={n:{value:flatN()},w:{value:flatN()}};
for(const[k,f]of[['n','cloth_n'],['w','weave_n']])new THREE.TextureLoader().load(`art/${f}.webp`,t=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.NoColorSpace;t.anisotropy=8;t.userData={keep:1};CLT[k].value=t});
const isCloth=/^(aodai|brocade|cape|cloth|coat|day|night|gown|harl2?|ivory|kimono|lime|lining|satin2?|scarf|silk|viol|white|rag|red|wing|lace)$/,isSilk=/^(aodai|gown|harl2?|lining|satin2?|silk|brocade|day|night|kimono)$/,isSuit=/^(suit|glove|leather2?|boot)$/;
/* vá shader: gió, tông màu, viền sáng, chi tiết nhỏ */
const HNOI=`float hsh(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float hno(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hsh(i),hsh(i+vec3(1,0,0)),f.x),mix(hsh(i+vec3(0,1,0)),hsh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hsh(i+vec3(0,0,1)),hsh(i+vec3(1,0,1)),f.x),mix(hsh(i+vec3(0,1,1)),hsh(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
const SW0={value:new THREE.Vector4()};
function heroPatch(m,o,U){m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uSw:U.sw||SW0,uS2:U.s2||SW0,uS3:U.s3||SW0,uClN:CLT.n,uWvN:CLT.w,uT,uRimC:U.rc,uRimD:heroU.rimD,uRimK:heroU.rimK,uGl:U.gl,uGc:U.gc});
  s.vertexShader='attribute vec2 _fx;varying float vTo;varying vec3 vBp;varying vec2 vBn;uniform vec4 uSw,uS2,uS3;uniform float uT;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvTo=_fx.x*1.6;vBp=position;vBn=abs(normal.xz);').replace('#include <project_vertex>',`{float w=_fx.y*2.;if(w>.002){float g=uSw.w,h=min(w,1.6);vec3 d=h<.5?uSw.xyz*h*1.55:h<1.?mix(uSw.xyz*.775,uS2.xyz*1.02,(h-.5)*2.):mix(uS2.xyz*1.02,uS3.xyz*1.5,min(1.,(h-1.)*1.7));
   float an=atan(position.x,position.z+.02),r1=uS2.w*w,p=uT*(1.7+g*2.2);d.xz+=vec2(position.z,-position.x)*r1;
   float a1=sin(p-position.y*5.2+an*2.),a2=sin(p*1.63-position.y*9.+an*5.+1.3),a3=sin(p*2.9-position.y*15.+an*9.);
   vec2 o=normalize(position.xz+vec2(1e-4,2e-4));float am=(.010+.030*g)*w,tn=(a1*.62+a2*.30+a3*.13*(.3+g));
   d.xz+=o*tn*am+vec2(o.y,-o.x)*(a2*.45+a1*.25)*am;d.y+=(a1*.22+a3*.10)*am;${o.k==='hair'?`{float hw=min(w,1.25);hw*=hw;float cl=floor(an*3.6)*1.73,gu=.55+g*1.25+.35*sin(uT*.41+cl*.3);d.xz*=1.28;d.x+=(sin(uT*1.25-position.y*3.1+cl)*.021+sin(uT*2.7-position.y*7.+cl*2.1)*.006)*hw*gu;d.z+=(cos(uT*1.02-position.y*2.6+cl*1.4)*.017-.006)*hw*gu;d.y+=abs(sin(uT*1.25-position.y*3.1+cl))*.007*hw*gu;}`:''}if(d.z<0.&&position.y<1.06)d.z*=mix(1.,.28,smoothstep(.03,.13,position.z));transformed+=d;}}\n#include <project_vertex>`);
  let f='varying float vTo;varying vec3 vBp;varying vec2 vBn;uniform vec3 uRimC,uRimD,uGc;uniform float uRimK,uGl;\n'+HNOI+'\n'+s.fragmentShader;
  f=f.replace('#include <color_fragment>','#include <color_fragment>\ndiffuseColor.rgb*='+(o.k==='skin'?'mix(1.,min(1.,vTo),.75)':o.k==='hair'?'mix(1.,vTo,.46)':'vTo')+';');
  if(o.k==='hair')f=f.replace('#include <color_fragment>','#include <color_fragment>').replace('#include <map_fragment>',`#include <map_fragment>
  float hU=vMapUv.x,hV=vMapUv.y,hF=clamp(1.7-fwidth(hU*330.)*.9,0.,1.),hS=hno(vec3(hU*330.,hV*4.,1.3)),hC=hno(vec3(hU*58.,hV*1.8,7.1));float hK=mix(.5,hS*.62+hC*.38,hF);
  #ifdef HV2
  float hL=step(vMapUv.x,.4999),hX=fract(vMapUv.x*8.)*2.-1.,hE=abs(hX);
  hF=clamp(1.7-fwidth(hU*430.)*.9,0.,1.);hS=hno(vec3(hU*430.,hV*5.,1.3));float hW=hno(vec3(hU*96.,hV*2.6,4.7));hC=hno(vec3(hU*150.,hV*1.6,7.1));hK=mix(.5,hS*.6+hW*.4,hF);
  {float g=smoothstep(.10,.95,hV),ed=smoothstep(mix(.80,.12,g),1.04,hE)*mix(.55,1.05,g),tp=smoothstep(.55,1.,hV);float cut=max(ed,tp*tp*.86);
   if(hL>.5&&mix(.5,hS*.45+hW*.55,hF)<cut*.92)discard;}
  #else
  {float tp=smoothstep(.70,1.,hV);if(hF>.05&&(hK<tp*tp*.66*hF||hC<.20*smoothstep(.45,.8,hV)*hF))discard;}
  #endif
  diffuseColor.rgb*=(.83+.34*mix(.5,hK,.9))*mix(.70,1.04,smoothstep(.02,.42,hV));`);
  if(o.noise)f=f.replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>\n{float q=hno(vBp*${(o.ns||38).toFixed(1)})*.6+hno(vBp*${((o.ns||38)*3.1).toFixed(1)})*.4;roughnessFactor=clamp(roughnessFactor+(q-.5)*${(o.noise*2.4).toFixed(3)},.04,1.);}`);
  if(o.bump)f=f.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>\n{vec3 q=vBp*${(o.bs||420).toFixed(1)};float e=.35;float n0=hno(q);vec3 gr=vec3(hno(q+vec3(e,0,0))-n0,hno(q+vec3(0,e,0))-n0,hno(q+vec3(0,0,e))-n0);float fw=clamp(1.6-length(fwidth(q))*1.1,0.,1.);normal=normalize(normal-gr*${(o.bump*1.1).toFixed(3)}*fw);}`);
  if(o.k==='cloth'){const S=o.ws.toFixed(2),W=(o.ww||34).toFixed(1);f='uniform sampler2D uClN,uWvN;\nvec3 clG(vec3 p1,vec3 p2,vec3 N,vec2 uv,vec2 n){vec3 r1=cross(p2,N),r2=cross(N,p1);float d=dot(p1,r1);d=(d<0.?-1.:1.)/(abs(d)+1e-12);vec2 a=dFdx(uv),b=dFdy(uv);return ((r1*a.x+r2*b.x)*n.x+(r1*a.y+r2*b.y)*n.y)*d;}\n'+f;
   f=f.replace('#include <color_fragment>',`#include <color_fragment>
   float clK=smoothstep(.25,.75,vBn.x/(vBn.x+vBn.y+1e-5));vec2 cu1=vBp.xy*${S},cu2=vBp.zy*${S}+.37;vec3 cA=texture2D(uClN,cu1).rgb,cB=texture2D(uClN,cu2).rgb;float cH=mix(cA.b,cB.b,clK);vec3 wA=texture2D(uWvN,vBp.xy*${W}).rgb,wB=texture2D(uWvN,vBp.zy*${W}).rgb;
   diffuseColor.rgb*=(1.+(cH-.5)*${(o.wc??.34).toFixed(2)})*(.94+.12*mix(wA.b,wB.b,clK));`);
   f=f.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
   {vec3 p1=dFdx(-vViewPosition),p2=dFdy(-vViewPosition);vec3 g1=mix(clG(p1,p2,normal,vBp.xy,cA.rg*2.-1.),clG(p1,p2,normal,vBp.zy,cB.rg*2.-1.),clK),g2=mix(clG(p1,p2,normal,vBp.xy,wA.rg*2.-1.),clG(p1,p2,normal,vBp.zy,wB.rg*2.-1.),clK);vec3 g=g1*${o.wk.toFixed(2)}+g2*${(o.wv??.22).toFixed(2)};float l=length(g);g*=min(1.,1.1/max(l,1e-4));normal=normalize(normal-g);}`);
   f=f.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
   {vec3 Vd=normalize(vViewPosition);float nv=clamp(dot(normal,Vd),0.,1.),fz=pow(1.-nv,2.4);
    #if NUM_DIR_LIGHTS>0
    for(int i=0;i<NUM_DIR_LIGHTS;i++){vec3 Ld=directionalLights[i].direction;float nl=dot(normal,Ld),wr=clamp((nl+.5)/1.5,0.,1.);float ad=max(0.,wr*wr-max(nl,0.))*.55,tr=pow(clamp(dot(-Vd,normalize(Ld+normal*.45)),0.,1.),2.)*${(o.tr??.18).toFixed(2)};reflectedLight.directDiffuse+=directionalLights[i].color*diffuseColor.rgb*RECIPROCAL_PI*(ad+tr+fz*${(o.fz??.45).toFixed(2)}*clamp(nl*.5+.5,0.,1.))*min(1.,vTo);}
    #endif
    reflectedLight.indirectDiffuse*=1.+fz*${((o.fz??.45)*1.3).toFixed(2)};reflectedLight.directSpecular*=${o.sp.toFixed(2)};reflectedLight.indirectSpecular*=${(o.sp*.9).toFixed(2)};}`)}
  if(o.k==='hair')f=f.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
  {vec3 p1=dFdx(-vViewPosition),p2=dFdy(-vViewPosition);vec2 u1=dFdx(vMapUv),u2=dFdy(vMapUv);vec3 T=normalize(p2*u1.x-p1*u2.x+1e-7);T=normalize(T-normal*dot(T,normal));vec3 Vd=normalize(vViewPosition);float sh=(hK-.5)*.62;float ao=min(1.,vTo);
   reflectedLight.directSpecular*=.07;reflectedLight.indirectSpecular*=.24;vec3 hc=diffuseColor.rgb;float lm=max(hc.r,max(hc.g,hc.b));vec3 sc=mix(hc/max(lm,.08),vec3(1.),.40)*mix(.34,.12,smoothstep(.35,.9,lm));
   #if NUM_DIR_LIGHTS>0
   for(int i=0;i<NUM_DIR_LIGHTS;i++){vec3 Ld=directionalLights[i].direction;vec3 H=normalize(Ld+Vd);float n0=dot(normal,Ld),nl=clamp(n0*.6+.4,0.,1.);float t1=dot(normalize(T+normal*(.08+sh)),H),t2=dot(normalize(T+normal*(-.16+sh*1.3)),H);float s1=pow(sqrt(max(0.,1.-t1*t1)),70.),s2=pow(sqrt(max(0.,1.-t2*t2)),13.);
     reflectedLight.directSpecular+=directionalLights[i].color*nl*nl*(s1*sc*(.45+hK)+s2*hc*.20)*ao;
     float wr=clamp((n0+.55)/1.55,0.,1.);reflectedLight.directDiffuse+=directionalLights[i].color*hc*RECIPROCAL_PI*(max(0.,wr*wr-max(n0,0.))*.75+pow(clamp(dot(-Vd,normalize(Ld+normal*.3)),0.,1.),2.5)*.55*smoothstep(.2,.8,hV))*ao;}
   #endif
  }`);
  if(o.k==='skin')f=f.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
  {vec3 Vd=normalize(vViewPosition);
   #if NUM_DIR_LIGHTS>0
   for(int i=0;i<NUM_DIR_LIGHTS;i++){float nl=dot(normal,directionalLights[i].direction);float w=smoothstep(-.35,.25,nl)*(1.-smoothstep(.0,.5,nl));reflectedLight.directDiffuse+=directionalLights[i].color*diffuseColor.rgb*vec3(.30,.085,.05)*w*RECIPROCAL_PI*1.4;}
   #endif
   reflectedLight.indirectDiffuse+=diffuseColor.rgb*vec3(.16,.07,.06)*pow(1.-clamp(dot(normal,Vd),0.,1.),2.);}`);
  f=f.replace('#include <opaque_fragment>',`{vec3 Vd=normalize(vViewPosition);float fr=pow(1.-clamp(dot(normalize(normal),Vd),0.,1.),${o.k==='skin'?'3.4':'2.6'});vec3 Rd=normalize((viewMatrix*vec4(uRimD,0.)).xyz);float b=smoothstep(-.1,.75,dot(normalize(normal),Rd));outgoingLight+=uRimC*fr*b*uRimK*${(o.rim??1).toFixed(2)}*min(1.,vTo+.2);outgoingLight+=uGc*uGl*(fr*1.6+.12);float qs=outgoingLight.r+outgoingLight.g+outgoingLight.b;if(!(qs>=0.&&qs<240.))outgoingLight=diffuseColor.rgb*.15;}\n#include <opaque_fragment>`);
  s.fragmentShader=f};m.customProgramCacheKey=()=>'h'+(o.k||'')+[o.noise,o.bump,o.ns,o.bs,o.rim,o.ws,o.wk,o.sp,o.fz,o.wv,o.tr].join();return m}
/* lông vũ: mờ, có gân giữa, sợi tơ xiên hai bên, mép xơ và khía; toạ độ ngang tính từ uv của phiến lông */
const isPlume=/^(plum|leafd)/;
function plumePatch(m){const b0=m.onBeforeCompile,k0=m.customProgramCacheKey.bind(m);m.onBeforeCompile=(s,r)=>{b0&&b0.call(m,s,r);
  s.vertexShader='varying vec2 vFU;varying vec3 vFP;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvFU=uv;vFP=position;');
  let f='varying vec2 vFU;varying vec3 vFP;\n'+s.fragmentShader;
  f=f.replace('#include <color_fragment>',`#include <color_fragment>
  float pw=min(vFU.x,1.-vFU.x)*8.,px=pw<1.?1.-.34*pw:pw<3.?.66-.66*(pw-1.):-.66-.34*(pw-3.),pa=abs(px),pv=vFU.y;
  float pq=pv*118.-pa*13.+px*1.2,pF=clamp(1.5-fwidth(pq)*.62,0.,1.),pS=.5+.5*sin(pq*6.2832*.5),pN=hno(vec3(floor(pq*.5)*.73,px>0.?3.:9.,floor(vFP.x*9.)+floor(vFP.y*9.)*.37)),pB=hno(vec3(pv*13.-pa*1.9,px>0.?1.7:6.1,vFP.x*4.+vFP.y*3.));
  float pE=.985-.17*smoothstep(.60,.80,pB)-.10*pN*smoothstep(.10,.5,pv);if(pa>pE&&pv>.12&&pF>.02)discard;
  float pR=smoothstep(.085,.035,pa)*(1.-smoothstep(.80,.97,pv));
  diffuseColor.rgb*=mix(1.,(.74+.40*pS)*(.90+.22*pN),pF*.9)*mix(.62,1.10,smoothstep(0.,.45,pv))*mix(1.05,.80,smoothstep(.45,1.,pa))*(1.-.28*smoothstep(.09,.13,pa)*smoothstep(.24,.13,pa));
  diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*1.25+vec3(.075,.066,.055),pR);`);
  f=f.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
  {float hh=(pS*.00042+pR*.0011)*pF;vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),r1=cross(sy,normal),r2=cross(normal,sx);float dt_=dot(sx,r1);vec3 gg=sign(dt_)*(dFdx(hh)*r1+dFdy(hh)*r2);vec3 nn=abs(dt_)*normal-gg;if(dot(nn,nn)>1e-20)normal=normalize(mix(normal,normalize(nn),.75));}`);
  f=f.replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\nmaterial.specularColor*=.38;material.roughness=max(material.roughness,.72);');
  s.fragmentShader=f};m.customProgramCacheKey=()=>'pl'+k0();m.userData.pl=1;return m}
function heroMat(name,d,T,U){let m=heroMat0(name,d,T,U);if(isPlume.test(name)&&!(U.vo&&!U.nv))m=plumePatch(m);return U.vo&&!U.nv&&!VOIDM.test(name)?voidPatch(m,name,U):m}
function heroMat0(name,d,T,U){const L=c=>new THREE.Color(c),map=d.tex?T[d.tex]:null,sk=/^f_skin|bodyskin/.test(name),hair=/hair|beard|tail/.test(name)&&d.tex,clo=isCloth.test(name)&&d.metal<.8,slk=clo&&isSilk.test(name),sui=isSuit.test(name);if(U.vo&&VOIDM.test(name)){const v=voidMat(name,d,map,U);return/^cos/.test(name)?voidPatch(v,name,U):v}let m;const base={color:map&&d.c.toLowerCase().startsWith('#fff')?L('#fff'):L(d.c),map,metalness:d.metal,roughness:d.rough};if(clo){base.metalness=min(d.metal,name==='brocade'?.35:.05);base.roughness=slk?.58:.88}else if(sui)base.roughness=max(d.rough,.62);const plm=isPlume.test(name);if(plm){base.roughness=.9;base.metalness=0}
  if(name==='f_iris')m=new THREE.MeshPhysicalMaterial({...base,roughness:.08,clearcoat:1,clearcoatRoughness:.03,emissive:L('#fff'),emissiveMap:map,emissiveIntensity:d.eye??.55,transparent:true,polygonOffset:true,polygonOffsetFactor:-1});
  else if(/f_(brow|lash|line)/.test(name))m=new THREE.MeshStandardMaterial({...base,transparent:true,depthWrite:false,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2});
  else if(Q.lv>0&&!clo&&!sui&&!plm&&(d.coat>.2||d.sheen>.2))m=new THREE.MeshPhysicalMaterial({...base,clearcoat:d.coat||0,clearcoatRoughness:.09,sheen:d.sheen?d.sheen*.8:0,sheenRoughness:.45,sheenColor:L(d.c).lerp(L('#fff'),.35)});
  else m=new THREE.MeshStandardMaterial(base);if(d.alpha){m.transparent=true;m.depthWrite=false;m.side=THREE.DoubleSide;m.alphaTest=.02}
  if(hair){m.normalMap=T.hair_n;m.normalScale=new THREE.Vector2(.42,.42);m.side=THREE.DoubleSide}if(d.emit&&name!=='f_iris'){m.emissive=L(d.ec||d.c);m.emissiveIntensity=d.emit*.75}
  if(clo||plm||/cape|cloth|lining|lace|wing|leaf|silk/.test(name))m.side=THREE.DoubleSide;m.envMapIntensity=(sk?.75:hair?.55:plm?.5:1)*heroU.envK;m.name=name;m.userData.keep=1;m.userData.ei=m.emissiveIntensity;
  if(clo||sui)return heroPatch(m,clo?{k:'cloth',ws:2.7,wk:slk?.24:.34,wv:slk?.08:.24,wc:.20,sp:slk?.62:.22,fz:slk?.40:.58,tr:name==='wing'?.5:.2,rim:.5}:{k:'cloth',ws:5.2,wk:.30,wv:/suit|glove/.test(name)?.2:.05,sp:.55,fz:.22,tr:0,wc:.22,rim:.55},U);
  if(hair&&d.hv)m.defines={...(m.defines||{}),HV2:1};return heroPatch(m,{k:sk?'skin':hair?'hair':'',noise:d.noise,bump:d.bump,bs:d.bs,rim:sk?.75:hair?.30:d.metal>.5?.9:.8},U)}
heroU.envK=.85;
// nạp tướng theo yêu cầu, mỗi tướng chỉ nạp một lần
// mô hình phải nạp kèm theo tướng: rồng, người song hành
const EXH=id=>({drake:['dragon'],blaise:['dragon'],jaxon:['dragon'],ondine:['dragon'],alaric:['dragon'],leoric:['dragon'],wuchang:['raven'],theron:['helianthe'],paradox:['lumen']})[id]||[],KIN={theron:'helianthe',paradox:'lumen'};
// giữ tối đa vài tướng trong bộ nhớ, tướng lâu không dùng thì nhả ra
const HLRU=[],heroUse=id=>{const i=HLRU.indexOf(id);if(i>=0)HLRU.splice(i,1);HLRU.push(id)};
function trimHeroes(keep=[],most=8){for(let i=0;i<HLRU.length&&HLRU.length>most;){const id=HLRU[i];if(keep.includes(id)||!HRO[id]){i++;continue}HLRU.splice(i,1);const H=HRO[id];delete HRO[id];delete hroP[id];for(const k in H.M)for(const q of H.M[k]){const a=AGEO.get(q.g);if(a)a.dispose();AGEO.delete(q.g);q.g.dispose()}for(const k in H.T)if(k!=='hair_n'&&H.T[k].dispose)H.T[k].dispose()}}
// mỗi mô hình chỉ có một lượt tải; ai cần cũng dùng chung lượt đó
const HG={},HN={hair_n:1};function hget(id){return HG[id]||(HG[id]=(o=>{o.ac=new AbortController();NQ.n++;o.p=jget(`hero/${id}.json`,{sig:o.ac.signal,on:k=>{o.k=k;hwP(id,k)}}).finally(()=>{NQ.n--});o.p.catch(()=>{if(HG[id]===o)delete HG[id]});return o})({k:0}))}
// đổi sang tướng khác thì bỏ lượt tải dở của tướng cũ, trừ khi trận đấu đang cần
function hdrop(keep){for(const k in HG)if(!HN[k]&&!keep.includes(k))HG[k].ac.abort()}
function loadHero(id,lob){heroUse(id);if(!lob)HN[id]=1;return hroP[id]||(hroP[id]=(async()=>{await meshDec();const get=async n=>{for(let k=0;;k++){const q=hget(n);try{const o=await q.p;delete HG[n];delete HN[n];return o}catch(e){if(k>1||q.ac.signal.aborted)throw e;}await wait(500*(k+1))}};
  if(!hairN)hairN=get('hair_n').then(q=>heroTex(q.d,'x_n.'));const[o,hn]=await Promise.all([get(id),hairN]);const T={hair_n:hn};const[g]=await Promise.all([heroGL.parseAsync(b64(o.glb).buffer,''),...Object.entries(o.tex).map(async([k,v])=>T[k]=await heroTex(v,k))]);
  const M={};g.scene.updateMatrixWorld(true);g.scene.traverse(q=>{if(!q.isMesh)return;let n=q;while(n.parent&&n.parent!==g.scene)n=n.parent;const G=q.geometry;G.userData.keep=1;(M[n.name]=M[n.name]||[]).push({g:G,mat:q.material.name,mw:q.matrixWorld.clone(),morph:q.morphTargetDictionary})});delete o.glb;delete o.tex;return HRO[id]={...o,T,M}})().catch(e=>{delete hroP[id];hairN=null;throw e}))}

/* ---------- ánh sáng xưởng phim cho giáp và ngọc ---------- */
const HENV={k:'',rt:null};function heroEnv(k,o={}){if(HENV.k===k)return HENV.rt.texture;if(HENV.rt)HENV.rt.dispose();HENV.k=k;HENV.rt=envMk(o);return HENV.rt.texture}
function envMk(o={}){const s=new THREE.Scene(),B=(x,y,z,w,h,c,i)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:col(c).multiplyScalar(i),side:2,fog:false}));m.position.set(x,y,z);m.lookAt(0,1,0);s.add(m)};
  s.background=col(o.bg||'#0b0a12');const c1=o.c1||'#a070ff',c2=o.c2||'#ff8a70',q=o.k??1;B(4,6,6,3.2,3.2,o.key||'#fff2e6',16*q);B(-6,3,5,1.2,5,'#cfd8ff',5*q);B(-6,5,-5,3,3,c1,14*q);B(6,4,-5,3,3,c2,11*q);B(0,9,0,5,5,o.top||'#ffffff',2.5*q);B(0,-3,2,8,8,o.gr||'#5a4030',.8);B(6.5,2,2,.8,5,'#ffe0c0',5*q);
  const pm=new THREE.PMREMGenerator(renderer),t=pm.fromScene(s,.015,.1,60);pm.dispose();s.traverse(q=>{if(q.isMesh){q.geometry.dispose();q.material.dispose()}});return t}

/* ---------- khung xương ---------- */
const _dn=V(0,-1,0);
/* trống đồng: mặt và thân dùng hoạ tiết khắc nổi riêng, mọi bản sao dùng chung vật liệu */
const DRM={};function drumMat(k){if(DRM[k])return DRM[k];let left=2,m;const L=(u,c)=>{const t=new THREE.TextureLoader().load(`art/${u}.webp`,()=>{if(--left<1)m.visible=true});t.colorSpace=c?THREE.SRGBColorSpace:THREE.NoColorSpace;t.anisotropy=8;t.wrapS=THREE.RepeatWrapping;return t},b=L(k,1);m=new THREE.MeshStandardMaterial({map:b,normalMap:L(k+'-n'),normalScale:new THREE.Vector2(1.15,1.15),metalness:.55,roughness:.46,emissive:col('#ff9a50'),emissiveMap:b,emissiveIntensity:.07});m.userData.keep=1;m.name='drum';m.visible=false;return DRM[k]=m}
function drumParts(R,full){const g=new THREE.Group(),add=(q,m)=>{const x=new THREE.Mesh(q,m);x.castShadow=x.receiveShadow=true;x.frustumCulled=false;g.add(x);return x},K=(n,f)=>DRM['g'+n]||(DRM['g'+n]=f());
  if(!full){const d=add(K('d',()=>new THREE.CircleGeometry(1,96)),drumMat('drum'));d.scale.setScalar(R);add(K('r',()=>new THREE.TorusGeometry(1,.014,10,110)),drumMat('drum')).scale.setScalar(R);const b=add(K('bk',()=>new THREE.CircleGeometry(1,96).rotateY(PI)),drumMat('drum'));b.scale.setScalar(R);b.position.z=-.012*R;return g}
  const pr=[[.80,-.62],[.835,-.60],[.83,-.52],[.755,-.36],[.715,-.24],[.700,-.10],[.705,.02],[.735,.06],[.800,.10],[.880,.16],[.945,.25],[.965,.34],[.945,.43],[.900,.49],[.880,.52],[.90,.545],[.985,.560],[1.0,.575],[.99,.590]];
  const t=add(K('b',()=>{const q=new THREE.LatheGeometry(pr.map(p=>new THREE.Vector2(p[0],p[1])),96),u=q.attributes.uv,n=pr.length;for(let i=0;i<u.count;i++)u.setY(i,(pr[i%n][1]+.62)/1.21);return q}),drumMat('drumb'));t.scale.setScalar(R);
  const d=add(K('d',()=>new THREE.CircleGeometry(1,96)),drumMat('drum'));d.scale.setScalar(R*.992);d.rotation.x=-PI/2;d.position.y=.590*R;
  // bốn quai kép hình bện
  const h=K('h',()=>new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[.70,-.16],[.80,-.13],[.885,-.02],[.93,.10],[.925,.20]].map(p=>V(p[0],p[1],0))),20,.020,8));for(let i=0;i<4;i++)for(const k of[-1,1]){const a=add(h,drumMat('drumb'));a.scale.setScalar(R);a.rotation.y=i*PI/2+.4+k*.045}
  // bốn con cóc nhỏ ngồi quanh mặt trống
  for(let i=0;i<4;i++){const a=i*PI/2+.785,q=new THREE.Group(),S=(x,y,z,r,sx=1,sy=1,sz=1)=>{const m=new THREE.Mesh(K('s',()=>new THREE.SphereGeometry(1,16,12)),drumMat('drumb'));m.position.set(x,y,z);m.scale.set(r*sx,r*sy,r*sz);m.castShadow=true;q.add(m)};S(0,.030,0,.045,.8,.62,1.1);S(0,.046,.044,.028,1,.75,1);S(.016,.064,.052,.009);S(-.016,.064,.052,.009);for(const k of[-1,1]){S(k*.036,.018,-.022,.022,.7,.7,1.5);S(k*.034,.014,.034,.014,.8,1,1.2)}q.scale.setScalar(R);q.position.set(sin(a)*R*.90,.590*R,cos(a)*R*.90);q.rotation.y=a+PI/2;g.add(q)}
  return g}
function drumRig(J){for(const[k,R,f]of[['halo',.56,0],['drumx',.36,1]]){const n=J.nodes[k];if(!n)continue;n.inn.children.slice().forEach(x=>{n.inn.remove(x)});const g=drumParts(R,f);if(!f)g.position.copy(n.inn.position).negate();n.inn.add(g)}}
function rigHero(H,o={}){const j=H.joints,P=n=>V(...j[n]),R=new THREE.Group(),J={root:R,H,id:H.id,skins:[],nodes:{},mats:{},S:1,o1:V(1,1,1)},BW={},qI=new THREE.Quaternion(),o1=V(1,1,1);
  const jq=(a,b)=>new THREE.Quaternion().setFromUnitVectors(_dn,P(b).sub(P(a)).normalize()),G=(par,n,v)=>{const g=new THREE.Group();g.name=n;g.position.copy(v);par.add(g);J[n]=g;return g},d=(a,b)=>P(b).sub(P(a)),L=(a,b)=>V(0,-d(a,b).length(),0);
  G(R,'hips',P('hips'));G(J.hips,'spine',d('hips','spine'));G(J.spine,'chest',d('spine','chest'));G(J.chest,'neck',d('chest','neck'));G(J.neck,'head',d('neck','head'));
  for(const n of['hips','spine','chest','neck','head'])BW[n]=new THREE.Matrix4().makeTranslation(...j[n]);
  for(const s of['L','R']){G(J.chest,'sh'+s,d('chest','sh'+s));const q1=jq('sh'+s,'el'+s),q2=jq('el'+s,'ha'+s),q3=jq('th'+s,'kn'+s),q4=jq('kn'+s,'fo'+s);G(J['sh'+s],'el'+s,L('sh'+s,'el'+s));G(J['el'+s],'ha'+s,L('el'+s,'ha'+s));G(J['el'+s],'sl'+s,L('el'+s,'ha'+s));G(J.hips,'th'+s,d('hips','th'+s));G(J['th'+s],'kn'+s,L('th'+s,'kn'+s));G(J['kn'+s],'fo'+s,L('kn'+s,'fo'+s));
    for(const[n,q]of[['sh',q1],['el',q2],['ha',q2],['th',q3],['kn',q4],['fo',qI]])BW[n+s]=new THREE.Matrix4().compose(P(n+s),q,o1);BW['sl'+s]=BW['ha'+s].clone()}
  if(j.hq){J.qd=1;G(J.hips,'hq',d('hips','hq'));BW.hq=new THREE.Matrix4().makeTranslation(...j.hq);for(const s of['L','R']){const q1=jq('tH'+s,'kH'+s),q2=jq('kH'+s,'fH'+s);G(J.hq,'tH'+s,d('hq','tH'+s));G(J['tH'+s],'kH'+s,L('tH'+s,'kH'+s));G(J['kH'+s],'fH'+s,L('kH'+s,'fH'+s));for(const[n,q]of[['tH',q1],['kH',q2],['fH',qI]])BW[n+s]=new THREE.Matrix4().compose(P(n+s),q,o1)}J.m1=d('tHL','kHL').length();J.m2=d('kHL','fHL').length();J.hz=j.fHL[2];J.ha=j.fHL[1]}
  J.hy=j.hips[1];J.an=j.foL[1];J.l1=d('thL','knL').length();J.l2=d('knL','foL').length();J.fx=abs(j.foL[0]);J.fz=j.foL[2];J.BW=BW;if(H.fg)rigHand(J,H,BW,G);{const B=H.fg?[...JH,...JQ.map(n=>J[n]?n:'hips'),...FGN]:J.qd?[...JH,...JQ]:JH;J.sk=new THREE.Skeleton(B.map(n=>J[n]),B.map(n=>BW[n].clone().invert()))}
  const U=J.U={sw:{value:new THREE.Vector4()},s2:{value:new THREE.Vector4()},s3:{value:new THREE.Vector4()},gl:{value:0},gc:{value:col('#fff')},rc:{value:col(H.c1||'#9fb0ff').lerp(col('#fff'),.35)}};if(H.mats.vflm||H.mats.cosc)U.vo=1;if(H.id==='lumen'){U.wh={value:.16};U.nv=1}if(H.id==='paradox')U.wh={value:2.5};
  const mat=n=>J.mats[n]||(J.mats[n]=heroMat(n,H.mats[n],H.T,U));
  for(const k in H.M)for(const q of H.M[k]){const m=mat(q.mat),fc=/^f_/.test(q.mat);if(k==='skin'||k==='face'){const s=new THREE.SkinnedMesh(q.g,m);s.applyMatrix4(q.mw);if(q.morph){s.updateMorphTargets();(J.morph=J.morph||[]).push([s,q.morph])}s.frustumCulled=false;s.castShadow=!/f_(brow|lash|line|iris|mouth|white)|gem|glow|hair|vflm|^gold/.test(q.mat);s.receiveShadow=true;s.name=q.mat;R.add(s);s.bind(J.sk,q.mw.clone());if(/f_(brow|lash|line)/.test(q.mat))s.renderOrder=3;if(q.mat==='vflm')s.renderOrder=4;if(q.mat==='f_iris')s.renderOrder=2;s.userData.face=fc;J.skins.push(s)}
   else{const N=H.nodes[k]||{parent:'chest',pivot:[0,0,0]};let n=J.nodes[k];if(!n){const g=new THREE.Group(),inn=new THREE.Group();g.name=k;g.add(inn);n=J.nodes[k]={g,inn,N,q0:null,p0:null};if(N.local){g.position.set(...(N.pos||[0,0,0]));g.rotation.set(...(N.rot||[0,0,0]));J[N.parent].add(g)}else if(N.parent==='root'){R.add(g);if(N.at&&N.anim!=='orbit')g.position.set(...N.at)}else{const at=N.at||N.pivot||[0,0,0],m0=new THREE.Matrix4().makeTranslation(...at);if(N.at&&N.rot)m0.multiply(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(...N.rot)));BW[N.parent].clone().invert().multiply(m0).decompose(g.position,g.quaternion,g.scale);if(!N.at)inn.position.set(-at[0],-at[1],-at[2]);J[N.parent].add(g)}if(N.hide)g.visible=false;n.q0=g.quaternion.clone();n.p0=g.position.clone()}
    const s=new THREE.Mesh(q.g,m);s.applyMatrix4(q.mw);s.castShadow=!/gem|glow|vein|tail|^v(cor|acc|hole)/.test(q.mat);s.receiveShadow=true;s.frustumCulled=false;n.inn.add(s);if((N.anim==='flap'||N.anim==='wingn')&&!WGX.test(H.id))wingMesh(J,n,k,q,s,()=>heroMat(q.mat,H.mats[q.mat],H.T,U))}}
  if(H.id==='lacviet')drumRig(J);if(U.vo&&H.id!=='lumen')voidAura(J);if(J.hdR)gripInit(J,H);J.setEnv=t=>{for(const k in J.mats)if('envMap'in J.mats[k]&&!J.mats[k].isMeshBasicMaterial)J.mats[k].envMap=t};J.free=()=>J.sk.dispose();return J}
// ẩn hiện kiểu bóng ma mà vẫn khôi phục đúng vật liệu
function ghostJ(J,c){J.root.traverse(o=>{if(!o.isMesh)return;if(c){if(o.userData.om)return;J.om=J.om||new Map();J.om.set(o,[o.material,o.castShadow,o.visible]);o.userData.om=1;o.material=ghostM(c);o.castShadow=false;if(/f_(brow|lash|line|iris)/.test(o.name))o.visible=false}else if(o.userData.om){const q=J.om.get(o);o.material=q[0];o.castShadow=q[1];o.visible=q[2];o.userData.om=0}})}
// bóng ma đứng im sao từ dáng hiện tại (chiêu cuối của Umbra)
function ghostClone(f,c){const g=skClone(f.J.root);let sk=null;g.traverse(x=>{if(!x.isMesh)return;if(x.isSkinnedMesh){if(sk)x.skeleton=sk;else sk=x.skeleton}x.material=ghostM(c);x.castShadow=false;x.renderOrder=0;if(/f_(brow|lash|line|iris)/.test(x.name))x.visible=false});g.visible=true;return g}

/* ---------- tay góc nhìn thứ nhất: cắt cánh tay từ chính mô hình tướng ---------- */
const ARMJ=new Set([...['shL','shR','elL','elR','haL','haR','slL','slR'].map(n=>JH.indexOf(n)),...Array.from({length:30},(_,i)=>JH.length+JQ.length+i)]),AGEO=new Map();
const SLJ=new Set(['slL','slR'].map(n=>JH.indexOf(n)));
function armGeo(g,cut){if(AGEO.has(g))return AGEO.get(g);const si=g.attributes.skinIndex,sw=g.attributes.skinWeight,n=si.count,ok=new Uint8Array(n),W4=new Float32Array(n*4),ix=g.index.array,out=[];for(let i=0;i<n;i++){let s=0;for(let q=0;q<4;q++){const x=ARMJ.has(si.getComponent(i,q))?sw.getComponent(i,q):0;W4[i*4+q]=x;s+=x}ok[i]=s>.86?1:0;if(cut){let z=0;for(let q=0;q<4;q++)if(SLJ.has(si.getComponent(i,q)))z+=sw.getComponent(i,q);if(z>cut)ok[i]=0}if(s>0)for(let q=0;q<4;q++)W4[i*4+q]/=s}
  for(let i=0;i<ix.length;i+=3)if(ok[ix[i]]&&ok[ix[i+1]]&&ok[ix[i+2]])out.push(ix[i],ix[i+1],ix[i+2]);if(!out.length){AGEO.set(g,null);return null}const r=new THREE.BufferGeometry();for(const k in g.attributes)if(k!=='skinWeight')r.setAttribute(k,g.attributes[k]);r.setAttribute('skinWeight',new THREE.BufferAttribute(W4,4));r.setIndex(out);r.userData.keep=1;AGEO.set(g,r);return r}
