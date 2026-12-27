/* ============================================================ HÌNH KHỐI DÙNG CHUNG */
new THREE.Sprite().geometry.userData.keep=1;
const lathe=(pts,o={})=>{if(pts[pts.length-1][1]<pts[0][1])pts=[...pts].reverse();const g=new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(max(.0001,p[0]),p[1])),o.seg||22,o.a||0,o.l||TAU);g.scale(1,1,o.z||1);return g};
// lọn tóc / đuôi / sừng: ống dẹt thon theo đường cong
function lock(pts,w,o={}){const c=new THREE.CatmullRomCurve3(pts.map(p=>V(...p))),n=o.n||9,s=o.s||6,P=[],I=[],U=[];const fr=c.computeFrenetFrames(n,false);
  for(let i=0;i<=n;i++){const t=i/n,q=c.getPoint(t),r=w*(o.prof?o.prof(t):(t<.25?lerp(.7,1,t/.25):(1-(t-.25)/.75)**.75))+.0008;for(let j=0;j<s;j++){const a=j/s*TAU,x=cos(a)*r,y=sin(a)*r*(o.flat??.5);P.push(q.x+fr.normals[i].x*y+fr.binormals[i].x*x,q.y+fr.normals[i].y*y+fr.binormals[i].y*x,q.z+fr.normals[i].z*y+fr.binormals[i].z*x);
    U.push(j/s,t);
    if(i<n){const A=i*s+j,B=i*s+(j+1)%s;I.push(A,A+s,B,B,A+s,B+s)}}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g}
const cardM=(k)=>{const m=new THREE.MeshStandardMaterial({map:TX.cards[k%4],roughness:.32,metalness:.45,emissive:'#fff',emissiveMap:TX.cards[k%4],emissiveIntensity:.42,alphaTest:.5,side:THREE.DoubleSide});m.userData.keep=1;return m};
function eyeTex(c,slit=1){return tex(cv(512,256,(g)=>{g.fillStyle='#efe6e8';g.fillRect(0,0,512,256);g.strokeStyle='rgba(190,40,70,.5)';for(let i=0;i<46;i++){g.lineWidth=rnd(.6,2);let x=rnd(512),y=rnd(256);g.beginPath();g.moveTo(x,y);for(let k=0;k<5;k++)g.lineTo(x+=rnd(-20,20),y+=rnd(-16,16));g.stroke()}
  const q=g.createRadialGradient(128,128,6,128,128,58);q.addColorStop(0,'#fff6c8');q.addColorStop(.35,c);q.addColorStop(1,'#1a0420');g.fillStyle=q;circ(g,128,128,58);g.fill();for(let i=0;i<60;i++){const a=i/60*TAU;g.strokeStyle=i%2?'rgba(255,255,255,.28)':'rgba(0,0,0,.3)';g.lineWidth=2;g.beginPath();g.moveTo(128+cos(a)*18,128+sin(a)*18);g.lineTo(128+cos(a)*56,128+sin(a)*56);g.stroke()}
  g.fillStyle='#08020c';g.beginPath();g.ellipse(128,128,slit?9:20,slit?42:20,0,0,TAU);g.fill();g.fillStyle='#fff';circ(g,108,104,9);g.fill()}))}
const eyeMs={};function eyeball(r,c='#ff3df2',em_=.55){const k=c+em_;if(!eyeMs[k]){const t=eyeTex(c);eyeMs[k]=new THREE.MeshStandardMaterial({map:t,emissiveMap:t,emissive:'#fff',emissiveIntensity:em_,roughness:.15});eyeMs[k].userData.keep=1}const m=new THREE.Mesh(GEO.sph,eyeMs[k]);m.scale.setScalar(r);return m}
