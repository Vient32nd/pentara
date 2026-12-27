/* ============================================================ BÀN TAY: mười ngón có khớp thật
   hệ trục riêng của bàn tay: f dọc theo ngón, n phía lòng bàn tay, t phía ngón cái
   ngón: [xòe về phía ngón cái, gập gốc, gập giữa, gập ngọn]; ngón cái: [đối chưởng, dang, gập giữa, gập ngọn] (độ) */
const DG=PI/180,FGN=[];for(const s of['L','R'])for(let f=0;f<5;f++)for(let i=0;i<3;i++)FGN.push(`q${f}${i}${s}`);
const HS={
 relax:[[26,38,16,18],[4,17,26,14],[1,25,33,18],[-3,32,38,21],[-9,36,40,22]],
 soft:[[22,42,10,12],[6,8,16,8],[2,15,24,13],[-3,23,31,17],[-10,24,30,16]],
 half:[[42,27,28,26],[4,38,52,28],[1,44,58,32],[-3,49,62,34],[-8,52,62,34]],
 fist:[[58,26,46,52],[2,80,98,58],[0,83,100,60],[-3,85,100,60],[-7,86,98,58]],
 cast:[[16,44,4,-2],[10,-10,8,4],[2,-2,14,8],[-6,8,22,12],[-17,2,18,10]],
 push:[[18,46,0,-4],[12,-18,10,6],[3,-14,12,8],[-7,-10,15,9],[-19,-12,14,8]],
 claw:[[34,58,18,44],[13,2,48,38],[3,6,52,40],[-8,10,54,41],[-20,8,50,38]],
 gather:[[36,33,20,24],[9,26,44,26],[2,32,50,30],[-6,38,54,32],[-14,40,52,30]],
 seal:[[60,20,40,30],[2,2,5,3],[-1,3,6,3],[-3,84,96,52],[-7,86,94,50]],
 point:[[52,24,42,34],[2,-2,4,2],[0,76,94,54],[-3,82,96,56],[-7,84,94,54]],
 orchid:[[46,34,18,22],[12,4,14,8],[1,50,34,16],[-6,20,24,13],[-18,6,16,9]],
 lotus:[[56,30,14,20],[4,46,38,18],[1,4,10,6],[-5,8,15,8],[-14,6,14,8]],
 hook:[[14,20,20,22],[3,26,86,42],[1,30,88,44],[-2,34,86,44],[-6,58,82,46]],
 loose:[[20,34,18,20],[7,22,44,22],[2,28,48,26],[-4,34,52,28],[-10,38,50,28]],
 pinch:[[50,30,22,26],[3,46,46,18],[1,40,44,22],[-5,32,38,20],[-13,24,30,17]],
 limp:[[20,30,14,14],[2,28,40,22],[0,34,46,25],[-3,38,50,27],[-6,40,50,27]]};
const _hb=new THREE.Matrix4(),_h1=V(),_h2=V(),_h3=V(),_hq=new THREE.Quaternion(),_hq2=new THREE.Quaternion(),TRO=50*DG;
// trục của ngón cái theo góc đối chưởng a và góc dang b, trả về hướng d và phía đệm ngón p trong hệ (f,n,t)
const thD=(a,b)=>{const ca=cos(a),sa=sin(a),cb=cos(b),sb=sin(b),cr=cos(TRO),sr=sin(TRO);return[[cb,sb*sa,sb*ca],[sr*sb,cr*ca-sr*cb*sa,-cr*sa-sr*cb*ca]]};
function rigHand(J,H,BW,G){for(const s of['L','R']){const sg=s==='L'?1:-1,nx=-sg,B=BW['ha'+s],iB=B.clone().invert(),K={s,nx,J:[],F:[],v:new Float32Array(20),w:new Float32Array(20),rt:rnd(1,4),r0:-9};
  H.fg[s].forEach((P,f)=>{const p=P.map(q=>V(...q).applyMatrix4(iB)),F={p:[-p[0].y,nx*p[0].x,p[0].z],L:[],a:[0,0,0],j:[]};let par=J['ha'+s],PM=B.clone(),q=new THREE.Quaternion(),pq=new THREE.Quaternion();
   for(let i=0;i<3;i++){const d=V(...P[i+1]).sub(V(...P[i])),L=d.length();d.divideScalar(L);F.L.push(L);const g=new THREE.Group();g.name=`q${f}${i}${s}`;_hq.setFromRotationMatrix(PM).invert();const l=d.clone().applyQuaternion(_hq);let th=0,a=0;
    if(!f&&!i){const n=nx*l.x,t=l.z,fd=-l.y;th=atan2(n,t);a=Math.acos(clamp(fd,-1,1));thumbQ(q,nx,th,a)}
    else{if(!i){_hq2.setFromRotationMatrix(_hb.makeBasis(V(0,0,-sg),V(0,1,0),V(-nx,0,0)));F.q0=_hq2.clone();l.applyQuaternion(_hq2.clone().invert())}th=Math.asin(clamp(-l.z,-1,1));a=atan2(l.x,-l.y);q.setFromEuler(new THREE.Euler(0,0,a)).multiply(_hq2.setFromEuler(new THREE.Euler(th,0,0)));if(!i)q.premultiply(F.q0)}
    g.position.copy(i?V(0,-F.L[i-1],0):p[0]);g.quaternion.copy(q);par.add(g);J[g.name]=g;F.a[i]=a;F.j.push(g);const M=PM.clone().multiply(new THREE.Matrix4().compose(g.position,q,V(1,1,1)));BW[g.name]=M;par=g;PM=M;const o=f*4;if(!f){if(!i){K.v[0]=th/DG;K.v[1]=a/DG}else K.v[o+1+i]=th/DG}else{if(!i)K.v[o]=a*-sg/DG;K.v[o+1+i]=th/DG}}
   K.F.push(F)});
  // kích cỡ tay suy từ bốn khớp gốc ngón
  const y=[1,2,3,4].reduce((a,f)=>a+K.F[f].p[0],0)/4;K.k=y/.0755;K.px=.0162*K.k;K.py=y*.985;K.sh={};J['hd'+s]=K}}
function thumbQ(q,nx,a,b){const[d,p]=thD(a,b),D=_h1.set(nx*d[1],-d[0],d[2]),P=_h2.set(nx*p[1],-p[0],p[2]),X=_h3.crossVectors(D,P).normalize();return q.setFromRotationMatrix(_hb.makeBasis(X,D.negate(),P.negate()))}
/* khép tay quanh cán: từng đốt gập tới khi đệm ngón chạm mặt trụ; ngón cái dò tư thế vòng ra ngoài cán */
const segLn=(p,q,c,A)=>{const u=[q[0]-p[0],q[1]-p[1],q[2]-p[2]],w=[p[0]-c[0],p[1]-c[1],p[2]-c[2]],b=u[0]*A[0]+u[1]*A[1]+u[2]*A[2],a=u[0]*u[0]+u[1]*u[1]+u[2]*u[2],d=u[0]*w[0]+u[1]*w[1]+u[2]*w[2],e=A[0]*w[0]+A[1]*w[1]+A[2]*w[2],D=a-b*b;const s=D<1e-9?0:clamp((b*e-d)/D),x=w[0]+u[0]*s,y=w[1]+u[1]*s,z=w[2]+u[2]*s,t=x*A[0]+y*A[1]+z*A[2];return hypot(x-t*A[0],y-t*A[1],z-t*A[2])};
function gripShape(K,c,A,r,o={}){const k=K.k,R1=[.0140*k,.0112*k,.0080*k],S=[];const add=(p,d,l)=>[p[0]+d[0]*l,p[1]+d[1]*l,p[2]+d[2]*l];
  for(let f=1;f<5;f++){const F=K.F[f],sp=[0,3,1,-2,-6][f]*DG,cs=cos(sp),sn=sin(sp),dir=T=>[cs*cos(T),sin(T),sn*cos(T)],th=[0,0,0];let p=F.p,T=0;const mx=[84,106,70],mn=[o.m0??4,10,8];for(let i=0;i<3;i++){let a=mn[i];for(;a<mx[i];a+=1.5){const d=dir(T+a*DG),q0=add(p,d,F.L[i]*(i?.15:.35)),q1=add(p,d,F.L[i]*(i===2?.80:1));if(segLn(q0,q1,c,A)<=r+R1[i]*(i===2&&f===4?.95:1))break}th[i]=a;T+=a*DG;p=add(p,dir(T),F.L[i])}
    // ngọn ngón không bao giờ duỗi thẳng đơ khi nắm
    if(th[1]>=mx[1]&&th[2]>=mx[2])th[2]=62;S.push([sp/DG,...th])}
  const F=K.F[0],tg=[c[0]-A[0]*0+(o.tf??.002)*k,c[1]+(r+.0075*k),c[2]+(o.tz??.034)*k],ax=(tg[2]-c[2])/(A[2]||1);tg[0]+=A[0]*ax;tg[1]+=A[1]*ax;let bc=1e9,B=null;
  for(let a=12;a<=84;a+=4)for(let b=10;b<=52;b+=3){const[d,p]=thD(a*DG,b*DG);let q=F.p;const q1=add(q,d,F.L[0]);let pen=max(0,r+.0125*k-segLn(add(q,d,F.L[0]*.4),q1,c,A));const D=T=>[d[0]*cos(T)+p[0]*sin(T),d[1]*cos(T)+p[1]*sin(T),d[2]*cos(T)+p[2]*sin(T)];let t1=0,t2=-6;for(;t1<58;t1+=3){const e=D(t1*DG);if(segLn(add(q1,e,F.L[1]*.2),add(q1,e,F.L[1]),c,A)<=r+.0105*k)break}const e1=D(t1*DG),q2=add(q1,e1,F.L[1]);pen+=max(0,r+.0100*k-segLn(q1,q2,c,A));for(;t2<72;t2+=3){const e=D((t1+t2)*DG);if(segLn(q2,add(q2,e,F.L[2]*.85),c,A)<=r+.0082*k)break}const e2=D((t1+t2)*DG),q3=add(q2,e2,F.L[2]);const dd=hypot(q3[0]-tg[0],q3[1]-tg[1],q3[2]-tg[2]),co=dd*dd*5200+pen*pen*90000+((a-46)/60)**2*.35+((b-34)/40)**2*.35+(max(0,t1-36)/40)**2+(max(0,t2-46)/40)**2;if(co<bc){bc=co;B=[a,b,t1,t2]}}
  return[B,...S]}
// vị trí và trục cán trong lòng bàn tay (toạ độ bàn tay), r là bán kính cán
const GRTL=.20,gripAt=(K,r,z=0)=>({p:V(K.nx*(K.px+r),-K.py-z*sin(GRTL),z*cos(GRTL)),a:V(0,-sin(GRTL),cos(GRTL))});
const toC=(K,v)=>[-v.y,K.nx*v.x,v.z];
function setHand(K,life,t,dt,name,k=1){const T=K.sh[name]||HS[name]||HS.relax,W=[17,17,15,13.2,12];
  // thỉnh thoảng các ngón nhấc nhẹ rồi khép lại lần lượt, như đang nắm lại cho chắc tay
  K.rt-=dt;if(K.rt<0){K.rt=rnd(2.6,6.5);K.r0=t;K.ra=rnd(.7,1.25)}const gr=name.startsWith('grip')?1:0;const n=Math.ceil(dt/.0085),h=dt/max(1,n);
  for(let f=0;f<5;f++){const w0=W[f]*k,F=K.F[f],o=f*4,u=(t-K.r0-(4-f)*.075)/.42,rp=f&&u>0&&u<1?sin(u*PI)**2*(gr?-13:11)*(K.ra||1)*life:0;for(let i=0;i<4;i++){const tg=T[f][i]+(i?rp*(i===1?.55:i===2?1:.5):0)+life*(gr?.9:2.4)*sin(t*(1.05+f*.13+i*.07)+f*1.9+i*.8+(K.s==='L'?2:0))*(i?1:.4);for(let r=0;r<n;r++){K.w[o+i]+=((tg-K.v[o+i])*w0*w0-2*.74*w0*K.w[o+i])*h;K.v[o+i]+=K.w[o+i]*h}}
    poseF(K,f)}}
function poseF(K,f){const F=K.F[f],o=f*4,v=K.v;if(!f){thumbQ(F.j[0].quaternion,K.nx,v[0]*DG,v[1]*DG);for(let i=1;i<3;i++)F.j[i].quaternion.setFromEuler(_hE.set(0,0,F.a[i])).multiply(_hq2.setFromEuler(_hE.set(v[1+i]*DG,0,0)));return}
  F.j[0].quaternion.copy(F.q0).multiply(_hq.setFromEuler(_hE.set(0,0,v[o]*DG*K.nx))).multiply(_hq2.setFromEuler(_hE.set(v[o+1]*DG,0,0)));for(let i=1;i<3;i++)F.j[i].quaternion.setFromEuler(_hE.set(0,0,F.a[i])).multiply(_hq2.setFromEuler(_hE.set(v[o+1+i]*DG,0,0)))}
const _hE=new THREE.Euler();

// bán kính cán đo từ chính lưới vũ khí quanh chỗ nắm
function wpnR(H,nm,gy=0){const c=H.wr||(H.wr={}),k=nm+gy;if(c[k]!==undefined)return c[k];const R=[],v=V();for(const q of H.M[nm]||[]){const p=q.g.attributes.position;for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(q.mw);if(abs(v.y-gy)<.036)R.push(hypot(v.x,v.z))}}R.sort((a,b)=>a-b);return c[k]=R.length?clamp(R[floor(R.length*.62)],.0085,.021):.0125}
/* đặt vũ khí nằm gọn trong lòng bàn tay rồi khép ngón quanh cán */
function gripInit(J,H){const T=STN[H.id]||{};J.hold={};for(const nm of['weapon','weapon2']){const n=J.nodes[nm];if(!n||!n.N.local||n.N.anim||!/^ha[LR]$/.test(n.N.parent))continue;const s=n.N.parent.slice(-1),K=J['hd'+s],gy=T.gy||0,r=T.gr||wpnR(H,nm,gy),P=gripAt(K,r),rx=(n.N.rot||[0])[0];if(abs(rx-PI/2-.12)<.01)n.g.rotation.set(PI/2+GRTL,0,0);const ax=V(0,1,0).applyQuaternion(n.g.quaternion);n.g.position.copy(P.p).addScaledVector(ax,-gy);n.q0.copy(n.g.quaternion);n.p0.copy(n.g.position);const cs=H.gs||(H.gs={}),k=s+r.toFixed(4)+rx;K.sh.grip=cs[k]||(cs[k]=gripShape(K,toC(K,P.p),toC(K,ax),r,T.go||{}));J.hold[s]=n;J.gr=r}
  // quạt bài kẹp ở đầu ngón
  if(J.nodes.cards&&J.hdL){const n=J.nodes.cards,k=J.hdL.k;n.g.position.set(J.hdL.nx*.036*k,-.080*k,.030*k);n.p0.copy(n.g.position)}
  if(J.gr&&T.i&&T.i.on!==undefined){const K=J.hdL,P=gripAt(K,J.gr),cs=H.gs,k='on'+J.gr.toFixed(4);K.sh.grip2=cs[k]||(cs[k]=gripShape(K,toC(K,P.p),toC(K,P.a),J.gr,T.go||{}))}
  const D=HSD[T.cls]||HSD.cast,U=T.hs||[];J.hsT=[U[0]||D[0],U[1]||D[1],U[2]||D[2]]}
/* dáng tay mặc định theo loại vũ khí: tay phải lúc rảnh, tay trái lúc rảnh, lúc ra chiêu */
const HSD={fist:['fist','fist','fist'],golem:['fist','fist','fist'],sword:['relax','half','push'],kat:['relax','half','push'],dag:['relax','relax','cast'],staff:['relax','gather','cast'],wand:['relax','soft','cast'],fan:['soft','orchid','orchid'],gun:['loose','loose','fist'],bow:['loose','relax','hook'],cast:['gather','gather','cast']};
// tay nào ra đòn: 1 phải, 2 trái, 3 cả hai
const HACT={castR:1,quick:1,slashA:1,slashB:1,castL:2,quickL:2,castB:3,up:3,slam:3,wide:3,ult:3};
function handUpd(J,dt,t,o){for(const[s,i]of[['R',0],['L',1]]){const K=J['hd'+s];let n;if(o.limp)n=J.hold[s]?'grip':'limp';else if(J.hold[s])n='grip';else if(i&&o.on&&K.sh.grip2)n='grip2';else if(o.hs&&o.hs[i])n=o.hs[i];else if(o.act){const m=HACT[o.act]||3,me=m&(i?2:1),T=J.hsT;n=!me?(T[i]==='fist'?'fist':'half'):o.ph===0?(T[2]==='fist'?'fist':T[2]==='hook'?'hook':'gather'):o.ph===1?T[2]:T[i]}else if(o.guard)n=J.hsT[2]==='fist'?'fist':'push';else if(o.run)n=J.hsT[i]==='fist'?'fist':'half';else n=J.hsT[i];setHand(K,o.life,t,dt,n,o.act?1.25:.8)}}
