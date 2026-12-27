/* ============================================================ HUY HIỆU HẠNG: vẽ vector theo thiết kế của chủ game, khung bảy cạnh, cánh mặt cắt, viên lục giác báo phân bậc */
const RKC=[ // kim loại: sáng, nhạt, vừa, đậm, vệt sẫm, viền; khảm: nhạt, vừa, đậm; lòng khiên: nhạt, vừa, đậm
 {m:['#fff3e9','#f8d8c3','#e6b092','#c98a6a','#6e403c','#6b3d3a'],a:['#e9a788','#c97a5c','#9c5140'],f:['#f0c0a2','#bd7a5e','#83483e'],n:2,g:'kite'},
 {m:['#ffffff','#eff6ff','#d6e2ef','#b7c8da','#5d7593','#56708f'],a:['#dcebff','#b5cbe4','#7f9abb'],f:['#dfecff','#b3c6db','#7c95b2'],n:2,g:'kite'},
 {m:['#fffbe6','#ffedb0','#fad67a','#e4ae48','#8b5b22','#855622'],a:['#ffe08a','#f0b84c','#c98a2c'],f:['#ffe697','#e3ab45','#b27526'],n:3,g:'kite'},
 {m:['#f6fffc','#d5f9f0','#a4ebde','#66cdc3','#1f7b80','#20757c'],a:['#7ff3e0','#34c9bd','#1b8f94'],f:['#6df2dc','#2db9b2','#197d88'],n:3,g:'gem'},
 {m:['#fbfdff','#dcecff','#b3d3ff','#7fadf3','#2f4f9e','#2f4d96'],a:['#9ed2ff','#5a98f5','#3566d0'],f:['#a9d6ff','#5491f0','#2b56ba'],n:4,g:'gem'},
 {m:['#fffbea','#ffefcd','#ffd9a0','#f3b46e','#7a3f47','#743a45'],a:['#ffb27c','#f47a50','#d94c49'],f:['#ffac70','#ec6a4c','#b04b4e'],n:4,g:'gem'},
 {m:['#fffdef','#fff0cf','#ffdca2','#f0be7c','#6f3b4b','#6e3348'],a:['#ff8ba0','#f5506e','#c42f52'],f:['#ff9dab','#ef4d6b','#a92748'],n:5,g:'gem',c:1},
 {m:['#fffdf2','#fff2d3','#ffe0a8','#f1c88b','#513e66','#54406d'],a:['#d3bdff','#a284ea','#8562d3'],f:['#e2d2ff','#a386e8','#8568c0'],n:5,g:'star',c:2},
 {m:['#ffffff','#f3f6ff','#dfe4fb','#ffdc9a','#3c4283','#3b3f7e'],a:['#a5f4ff','#6cb2ff','#8468ee'],f:['#c9f7ff','#7aa6ff','#5d4cc4'],n:6,g:'star',c:3}];
const rkSvg=(t,pip=3,tight=0)=>{const C=RKC[t],[H,L,M,T,D,K]=C.m,[A,B_,Z]=C.a,[f0,f1,f2]=C.f;let df='',n=0;const cx=475,
  p=q=>q.map((v,i)=>(i?'L':'M')+(+v[0].toFixed(1))+' '+(+v[1].toFixed(1))).join('')+'Z',
  G=(a,b,st)=>{const id='g'+n++;df+=`<linearGradient id="${id}" gradientUnits="userSpaceOnUse" x1="${a[0].toFixed(1)}" y1="${a[1].toFixed(1)}" x2="${b[0].toFixed(1)}" y2="${b[1].toFixed(1)}">${st.map(([o,c,q])=>`<stop offset="${o}" stop-color="${c}"${q!=null?` stop-opacity="${q}"`:''}/>`).join('')}</linearGradient>`;return`url(#${id})`},
  F=(q,fill,x='')=>`<path d="${p(q)}" fill="${fill}"${x}/>`,S=(q,c,w,x='')=>`<path d="${q.map((v,i)=>(i?'L':'M')+(+v[0].toFixed(1))+' '+(+v[1].toFixed(1))).join('')}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"${x}/>`,
  lp=(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k],
  // nét thuôn: mảnh ở mũi, đậm ở gốc
  tp=(q,w0,w1,c=K)=>{let o='';const N=[];for(let i=0;i<q.length;i++){const a=q[max_(0,i-1)],b=q[min_(q.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;N.push([-(b[1]-a[1])/l,(b[0]-a[0])/l])}const w=i=>(w0+(w1-w0)*i/(q.length-1))/2;return`<path d="${p([...q.map((v,i)=>[v[0]+N[i][0]*w(i),v[1]+N[i][1]*w(i)]),...q.map((v,i)=>[v[0]-N[i][0]*w(i),v[1]-N[i][1]*w(i)]).reverse()])}" fill="${c}"/>`},
  max_=Math.max,min_=Math.min;
  // một lưỡi cánh: mũi T, gốc trên U, gãy bụng dưới Q, gốc dưới V, sống R1 R2
  const wing=(b)=>{const{T:t,U,Q,V,R}=b,o=[-3,10],hue=b.i;let s='';
    s+=F([t,Q,V,...R.slice().reverse()].map(v=>[v[0]+o[0],v[1]+o[1]]),G(t,Q,[[0,L],[.5,M],[1,T]]));
    // mặt trên
    s+=F([t,U,V,...R.slice().reverse()],G(t,lp(U,V,.5),[[0,H],[.38,L],[.74,M],[.82,T]]))+F([t,U,V,...R.slice().reverse()],G(t,lp(U,V,.5),[[.80,D,0],[.885,D,.80],[.915,D,.72],[.965,D,0]]));
    // khía mảnh trên mặt trên
    const k=b.k||9,dx=.866,dy=-.5;let h='';for(let i=0;i<k;i++){const u=.12+i*.72/k,a=lp(t,U,u),r=R.length>1?(u<.55?lp(t,R[0],u/.55*.95):lp(R[0],R[1],(u-.55)/.45)):lp(t,R[0],u),e=.50+((i*37)%23)/52,m=lp(a,r,e);
      const ex=U[0]-t[0],ey=U[1]-t[1],q=((t[0]-m[0])*ey-(t[1]-m[1])*ex)/(dx*ey-dy*ex),l=Math.min((10+((i*53)%23))*(b.s||1),Math.abs(q)*.86);if(l>4)h+=`M${m[0].toFixed(1)} ${m[1].toFixed(1)}l${(l*dx).toFixed(1)} ${(l*dy).toFixed(1)}`}
    s+=`<path d="${h}" stroke="${K}" stroke-opacity=".24" stroke-width="2.4" stroke-linecap="round"/>`;
    // mặt dưới: khảm màu hoặc kim loại ngả sẫm
    s+=F([t,...R,V,Q],hue?G(lp(t,Q,.3),V,[[0,A],[.42,B_],[.78,Z],[1,A]]):G(lp(t,Q,.25),lp(Q,V,.75),[[0,L],[.30,M],[.62,T],[.86,D],[1,T]]));
    s+=S([t,...R],H,1.6,' stroke-opacity=".85"');
    s+=tp([t,U],1.6,b.w||4.4)+tp([t,Q],2.2,4.6)+(b.e?tp([Q,V],4.6,3):'');return s};
  const W={};
  // toạ độ đo từ bản thiết kế
  W[2]=[{T:[144,318],U:[279,361],Q:[218,443],V:[284,430],R:[[232,405],[277,420]],k:6,i:0,e:1},{T:[207,474],U:[284,456],Q:[279,538],V:[322,520],R:[[246,503],[300,498]],k:4,s:.8,i:1,e:1}];
  W[3]=[{T:[92,262],U:[286,366],Q:[196,430],V:[292,440],R:[[212,376],[284,420]],k:9,i:1,e:1},{T:[112,404],U:[292,446],Q:[206,524],V:[312,520],R:[[196,474],[300,498]],k:7,i:0,e:1},{T:[188,540],U:[316,532],Q:[272,612],V:[352,578],R:[[238,576],[330,562]],k:4,s:.8,i:1,e:1}];
  W[4]=[{T:[85,140],U:[332,318],Q:[246,372],V:[318,432],R:[[210,268],[312,392]],k:12,i:1,e:0},{T:[39,276],U:[300,406],Q:[212,528],V:[300,446],R:[[190,410],[290,440]],k:11,i:0,e:0},{T:[77,421],U:[306,458],Q:[196,576],V:[318,540],R:[[170,486],[306,504]],k:9,i:1,e:0},{T:[179,549],U:[330,534],Q:[282,620],V:[366,584],R:[[236,584],[344,566]],k:5,s:.8,i:0,e:1}];
  W[5]=[{T:[146,45],U:[262,186],Q:[213,247],V:[250,262],R:[[186,140],[240,232]],k:9,i:1,e:0},{T:[60,108],U:[262,290],Q:[181,338],V:[268,392],R:[[158,248],[250,376]],k:12,i:0,e:1},{T:[22,248],U:[290,398],Q:[138,416],V:[284,450],R:[[160,390],[262,440]],k:12,i:1,e:0},{T:[52,400],U:[290,452],Q:[180,527],V:[318,536],R:[[150,464],[302,516]],k:10,i:0,e:1},{T:[148,550],U:[322,528],Q:[257,619],V:[352,580],R:[[212,583],[336,563]],k:6,s:.85,i:1,e:1}];
  W[6]=[{T:[196,-34],U:[300,150],Q:[262,210],V:[300,240],R:[[236,84],[292,206]],k:8,i:0,e:0},{T:[108,24],U:[262,190],Q:[206,254],V:[252,272],R:[[166,136],[240,240]],k:10,i:1,e:0},{T:[34,96],U:[264,292],Q:[172,342],V:[268,394],R:[[146,246],[250,378]],k:12,i:0,e:1},{T:[0,240],U:[290,398],Q:[128,418],V:[284,450],R:[[150,388],[262,440]],k:12,i:1,e:0},{T:[34,398],U:[290,452],Q:[172,530],V:[318,536],R:[[142,466],[302,516]],k:10,i:0,e:1},{T:[136,554],U:[322,528],Q:[252,626],V:[354,582],R:[[206,588],[338,564]],k:6,s:.85,i:1,e:1}];
  // lưỡi đứng phía trước
  const tall=()=>{const t=[239,77],q=[288,199],r=[330,217],b=[344,262],e=[272,394],l=[215,255];return F([t,q,r,b,e,l],G([215,150],[320,330],[[0,H],[.5,L],[1,M]]))+F([q,r,b,[299,272]],G([286,226],[342,244],[[0,L],[.30,T],[.48,D],[.60,D],[.80,T],[1,M]]))+F([[290,292],e,[262,372],[272,290]],G([262,300],[290,390],[[0,M],[.6,T],[1,D]]))+F([[241,108],[299,266],[291,294],[248,240]],G([240,150],[300,290],[[0,A,.55],[.30,A],[.66,Z],[1,A]]))+S([e,l,t,q,r,b],K,5.6)};
  const half=(()=>{let s='';for(const b of W[C.n])s+=wing(b);if(C.n>4)s+=tall();return s})();
  const mir=x=>x+`<g transform="matrix(-1 0 0 1 ${cx*2} 0)">${x}</g>`;
  let o='';
  // vầng cung sau vương miện
  if(C.c>1)o+=`<path d="M${cx-76} 95A268 268 0 0 0 ${cx-216} 194" fill="none" stroke="${G([cx-216,194],[cx-76,95],[[0,M],[1,L]])}" stroke-width="17"/><path d="M${cx+76} 95A268 268 0 0 1 ${cx+216} 194" fill="none" stroke="${G([cx+76,95],[cx+216,194],[[0,L],[.55,M],[.80,D],[1,T]])}" stroke-width="17"/>`;
  if(C.c>2)o+=`<path d="M${cx-122} 62A300 300 0 0 0 ${cx-262} 184M${cx+122} 62A300 300 0 0 1 ${cx+262} 184" fill="none" stroke="${T}" stroke-width="4" stroke-dasharray="26 9"/>`;
  // vương miện
  if(C.c>1){const a=C.c>2?-46:-12;
    o+=F([[297,115],[402,176],[cx,262],[338,246]],G([297,120],[440,240],[[0,H],[.6,L],[1,M]]))+F([[653,115],[548,176],[cx,262],[612,246]],G([653,120],[510,240],[[0,H],[.55,L],[1,M]]));
    o+=F([[cx,a],[402,176],[cx,262]],G([410,60],[cx,250],[[0,H],[.45,L],[.85,M],[1,T]]))+F([[cx,a],[548,176],[cx,262]],G([cx,60],[556,230],[[0,L],[.45,M],[.64,D],[.71,D],[.84,T],[1,L]]));
    o+=S([[297,115],[402,176],[cx,a],[548,176],[653,115]],C.c>2?K:H,C.c>2?5:3)+F([[cx,32],[511,133],[cx,205],[439,134]],G([440,60],[515,190],[[0,A],[.5,Z],[1,A]]));
    if(C.c>2){o+=F([[cx,30],[cx,214],[437,134]],H,' fill-opacity=".22"');for(const[x,y,w,h]of[[336,60,13,30],[614,60,13,30]])o+=F([[x,y-h],[x+w,y],[x,y+h],[x-w,y]],G([x-w,y-h],[x+w,y+h],[[0,H],[.5,A],[1,Z]]))+S([[x,y-h],[x+w,y],[x,y+h],[x-w,y],[x,y-h]],K,3.4)}}
  if(C.c===1){const q=[[355,202],[402,139],[434,153],[cx,80],[515,153],[548,139],[595,202],[560,236],[390,236]];
    o+=F(q,G([360,150],[590,220],[[0,L],[.4,M],[.62,T],[1,M]]))+F([[cx,80],[515,153],[548,139],[595,202],[560,236],[cx,236]],G([cx,120],[590,200],[[0,M],[.22,T],[.36,D],[.46,D],[.60,T],[1,M]]))+F([[cx,118],[506,168],[cx,214],[444,168]],G([446,130],[506,200],[[0,A],[.55,B_],[1,Z]]))+S([...q,q[0]],K,6.4)}
  o+=mir(half);
  // đuôi khiên
  const pd=[[381,596],[410,688],[cx,777],[540,688],[569,596]];
  o+=F([[381,596],[410,688],[cx,777],[cx,640]],G([390,640],[462,752],[[0,L],[.52,L],[.70,T],[.82,D],[.88,D],[.96,M],[1,L]]))+F([[569,596],[540,688],[cx,777],[cx,640]],G([cx,690],[548,640],[[0,D],[.16,D],[.42,T],[.70,M],[1,L]]))+F([[cx,690],[cx,777],[497,747]],G([cx,700],[497,760],[[0,T],[1,M]]))+S(pd,K,5.8);
  // khung bảy cạnh
  const Oa=[cx,172],Ob=[297,268],Oc=[270,415],Od=[312,545],Oe=[cx,682],Ia=[cx,226],Ib=[330,304],Ic=[314,418],Id=[349,500],Ie=[cx,607],X=v=>[cx*2-v[0],v[1]];
  o+=S([[270,424],Od,Oe,X(Od),X([270,424])],K,7);
  const Ma=[cx,193],Mb=[310,283],Mc=[287,417],Md=[326,526],Me=[cx,654];
  o+=F([Oa,Ob,Mb,Ma],G([300,280],[cx,180],[[0,H],[.6,L],[1,M]]))+F([Ob,Oc,Mc,Mb],G([284,270],[278,416],[[0,H],[1,L]]))+F([Oc,Od,Md,Mc],G([276,420],[322,540],[[0,M],[.45,T],[.85,D],[1,D]]))+F([Od,Oe,Me,Md],G([316,536],[cx,668],[[0,D],[.28,D],[.50,T],[.75,M],[1,T]]));
  o+=F([Oa,X(Ob),X(Mb),Ma],G([cx,180],[650,280],[[0,M],[.4,L],[1,H]]))+F([X(Ob),X(Oc),X(Mc),X(Mb)],G([660,272],[674,416],[[0,L],[.6,M],[1,T]]))+F([X(Oc),X(Od),X(Md),X(Mc)],G([674,420],[628,540],[[0,T],[.5,M],[1,L]]))+F([X(Od),Oe,Me,X(Md)],G([634,536],[cx,668],[[0,L],[.4,H],[.7,M],[1,T]]));
  o+=F([Ma,Mb,Ib,Ia],G([330,296],[cx,212],[[0,L],[.55,M],[.86,T],[1,D,.9]]))+F([Mb,Mc,Ic,Ib],G([300,290],[312,418],[[0,H],[.65,L],[1,M]]));
  o+=F([Mc,Md,Id,Ic],G([290,430],[344,532],[[0,L],[.28,M],[.50,T],[.68,D],[.75,D],[.90,T],[1,M]]))+F([Md,Me,Ie,Id],G([330,512],[456,640],[[0,T],[.10,D],[.17,D],[.31,T],[.45,M],[.60,L],[.78,M],[.92,T],[1,D]]));
  o+=F([Ma,X(Mb),X(Ib),Ia],G([cx,206],[628,290],[[0,D],[.16,D],[.34,T],[.50,M],[.66,D,.85],[.74,D,.85],[.88,T],[1,L]]))+F([X(Mb),X(Mc),X(Ic),X(Ib)],G([638,290],[652,418],[[0,L],[.18,M],[.50,T],[.80,D],[1,D]]));
  o+=F([X(Mc),X(Md),X(Id),X(Ic)],G([660,420],[606,520],[[0,D],[.16,D],[.36,T],[.52,L],[.64,H],[.76,M],[.92,D],[1,D]]))+F([X(Md),Me,Ie,X(Id)],G([622,512],[500,636],[[0,D],[.12,T],[.28,L],[.48,H],[.66,L],[.84,T],[1,D]]));
  // gờ ngoài và nét khắc trên khung
  o+=S([[289,440],Md,Me,X(Md),[661,440]],H,3,' stroke-opacity=".85"')+S([Mc,Mb,Ma,X(Mb)],K,1.6,' stroke-opacity=".22"');
  let hx='';for(const[x,y,l]of[[322,296,40],[372,262,30],[408,243,44],[344,268,18],[430,216,22]])hx+=`M${x} ${y}l${l} ${(-l*.54).toFixed(1)}`;o+=`<path d="${hx}" stroke="${K}" stroke-opacity=".30" stroke-width="2.4" stroke-linecap="round"/>`;
  hx='';for(let i=0;i<9;i++){const x=490+i*16,y=192+i*8.6;hx+=`M${x} ${(y+15).toFixed(1)}l14 -7.6`}o+=`<path d="${hx}" stroke="${H}" stroke-opacity=".62" stroke-width="2.6" stroke-linecap="round"/>`;
  o+=F([[641,468],[649,470],[640,496],[631,500]],H);
  // lòng khiên
  const I=[Ia,Ib,Ic,Id,Ie,X(Id),X(Ic),X(Ib)];df+=`<clipPath id="c"><path d="${p(I)}"/></clipPath><radialGradient id="f" gradientUnits="userSpaceOnUse" cx="405" cy="296" r="330"><stop offset="0" stop-color="${f0}"/><stop offset=".42" stop-color="${f1}"/><stop offset="1" stop-color="${f2}"/></radialGradient><radialGradient id="h" gradientUnits="userSpaceOnUse" cx="392" cy="290" r="130"><stop offset="0" stop-color="${H}" stop-opacity=".62"/><stop offset="1" stop-color="${H}" stop-opacity="0"/></radialGradient>`;
  o+=`<path d="${p(I)}" fill="url(#f)"/><g clip-path="url(#c)"><path d="${p([Ia,Ib,Ic,[cx,400]])}" fill="url(#h)"/><g fill="none" stroke="${H}" stroke-opacity=".30" stroke-width="3">${[132,147,163].map(r=>`<path d="M${cx-r} 420A${r} ${r} 0 0 1 ${cx+r} 420"/>`).join('')}</g>${S([[337,443],[372,500],[cx,583],[578,500],[613,443]],M,5,' stroke-opacity=".78"')}</g>`+S([...I,I[0]],K,7.4);
  // hình giữa
  if(C.g==='star'){const N=8,R=[163,161,163,161,162,161,163,161],c=[cx,402];let s='';for(let i=0;i<N;i++){const a=i*Math.PI/4,r=77,d=(q,l)=>[c[0]+Math.sin(q)*l,c[1]-Math.cos(q)*l],t=d(a,R[i]),u=d(a-Math.PI/8,r),v=d(a+Math.PI/8,r),dk=i===3||i===4||i===5;s+=F([c,u,t],G(t,u,[[0,H],[.6,H],[1,L]]))+F([c,v,t],G(t,v,[[0,H],[.45,L],[1,i===2||i===3?T:M]]))+S([t,lp(t,c,.52)],K,dk?3.4:1.6,` stroke-opacity="${dk?.9:.28}"`)}
    s=`<g stroke="${H}" stroke-width="3" stroke-linejoin="round">${F([...Array(16)].map((_,i)=>{const a=i*Math.PI/8,r=i%2?77:R[i/2];return[c[0]+Math.sin(a)*r,c[1]-Math.cos(a)*r]}),L)}</g>`+s;
    const g=[[cx,294],[543,401],[cx,510],[407,402]],m=[cx,386],q=[502,399],w=[cx,430];
    s+=F(g,B_)+F([g[0],m,g[3]],G([418,392],[474,340],[[0,L],[.45,M],[.70,T],[.92,D],[1,D]]))+F([g[0],g[1],q,m],G([480,320],[536,400],[[0,A],[.5,B_],[1,Z]]))+F([g[3],m,q,w],G([412,404],[500,416],[[0,A],[.24,D],[.52,T],[.74,A],[1,Z]]))+F([g[3],w,g[2]],G([410,410],[474,500],[[0,A],[.45,Z],[1,A]]))+F([g[1],g[2],w,q],G([540,404],[474,500],[[0,Z],[.30,A],[.60,B_],[1,A]]))+F([q,g[1],[cx,478]],Z,' fill-opacity=".45"')+S([g[0],m,w,g[2]],H,1.8,' stroke-opacity=".55"')+S([g[3],w,q,g[1]],H,1.6,' stroke-opacity=".45"')+S([...g,g[0]],A,4)+S([g[3],g[0]],H,2,' stroke-opacity=".7"');o+=s}
  else if(C.g==='kite'){const g=[[cx,271],[579,383],[cx,538],[372,383]],c=[[cx,352],[505,374],[cx,422],[445,380]];
    o+=F(g,G([400,300],[540,500],[[0,H],[.35,A],[.7,B_],[1,Z]]))+F([g[0],c[0],c[3],g[3]],G([400,330],[cx,370],[[0,L],[.6,A],[1,H]]))+F([g[0],g[1],c[1],c[0]],G([cx,300],[560,390],[[0,H],[.5,A],[1,B_]]))+F([g[3],c[3],c[2],[cx,460]],G([380,384],[cx,430],[[0,D],[.34,D],[.72,T],[1,A]]))+F([g[3],[cx,460],g[2]],G([400,400],[cx,520],[[0,A],[.45,Z],[1,B_]]))+F([g[1],c[1],c[2],[cx,460]],G([570,384],[480,440],[[0,H],[.42,L],[.70,T],[.92,D],[1,D]]))+F([g[1],[cx,460],g[2]],G([560,392],[480,520],[[0,L],[.30,M],[.55,D,.85],[.72,Z],[1,A]]));
    o+=F(c,G(c[3],[500,400],[[0,H],[.45,A],[.8,D],[1,T]]))+S([...c,c[0]],H,2.6)+S([[388,383],[cx,518],[564,383]],H,2,' stroke-opacity=".5"')+S([...g,g[0]],H,5.4)}
  else{const g=[[396,258],[554,258],[619,332],[619,432],[cx,560],[331,432],[331,332]],i=[[421,322],[529,322],[574,388],[cx,484],[376,388]],k=[[421,354],[438,331],[518,331],[526,350],[cx,428]];
    o+=F(g,B_)+F([g[6],g[0],i[0],i[4],g[5]],G([340,300],[420,400],[[0,H],[.45,L],[.8,L],[1,A]]))+F([g[0],g[1],i[1],i[0]],G([410,262],[540,330],[[0,A],[.5,B_],[1,A]]))+F([g[1],g[2],g[3],i[2],i[1]],G([560,270],[612,420],[[0,A],[.25,M],[.72,T],[1,B_]]));
    o+=F([g[5],i[4],i[3],g[4]],G([340,430],[cx,540],[[0,A],[.20,D],[.42,Z],[.72,B_],[1,A]]))+F([g[3],i[2],i[3],g[4]],G([612,430],[cx,540],[[0,A],[.35,B_],[.52,D,.8],[.62,Z],[.80,A],[1,B_]]))+F([[396,258],[380,300],[345,336],[331,332]],H,' fill-opacity=".6"');
    o+=F(i,G([400,330],[540,470],[[0,Z],[.35,B_],[.7,Z],[1,B_]]))+F([i[4],[cx,408],i[3]],G([380,390],[cx,470],[[0,D],[.35,Z],[1,B_]]))+F([i[2],[cx,408],i[3]],G([570,392],[480,470],[[0,A],[.5,B_],[1,Z]]));
    o+=F(k,A)+F([k[0],k[1],[cx,331],k[4]],G([424,340],[cx,400],[[0,H],[.6,L],[1,M]]))+F([[cx,331],k[2],k[3],k[4]],G([cx,336],[520,400],[[0,A],[.55,B_],[1,Z]]))+S([k[0],k[4],k[3]],H,4)+S([i[4],i[3],i[2]],H,5)+S([i[4],i[0],i[1],i[2]],H,3,' stroke-opacity=".75"')+S([...g,g[0]],H,6.4)+S([[410,264],[486,264]],'#ffffff',6)}
  // viên lục giác báo phân bậc
  const w=pip>3?41:49;for(let i=0;i<pip;i++){const x=cx+(i-(pip-1)/2)*w,a=pip>3?13.5:16,y=633-Math.abs(i-(pip-1)/2)*(pip>3?8:0),q=[[x,y-35],[x+a,y-19],[x+a,y+19],[x,y+35],[x-a,y+19],[x-a,y-19]];o+=F(q,G([x-a,y],[x+a,y],[[0,H],[.35,L],[.62,M],[.86,T],[1,D]]))+S([[x-3,y-24],[x-3,y+24]],H,2.4,' stroke-opacity=".9"')+S([...q,q[0]],K,6)}
  const[x0,y0,w_,h_]=!tight?[-20,-66,990,870]:C.n>4?[C.n>5?-20:0,C.c>2?-62:C.c>1?-24:28,C.n>5?990:950,C.c>2?846:C.c>1?808:756]:C.n>3?[20,118,910,664]:C.n>2?[72,160,806,624]:[128,162,694,622];
  return`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${x0} ${y0} ${w_} ${h_}"><defs>${df}</defs>${o}</svg>`};
const _rk={},rkImg=(t,p=3,cls='',tight=0)=>{const k=t+'_'+p+'_'+tight,u=_rk[k]||(_rk[k]='data:image/svg+xml,'+encodeURIComponent(rkSvg(t,p,tight)).replace(/'/g,'%27'));return `<img class="rk ${cls}" src="${u}" alt="" draggable="false">`};
// vành sáng chia ô dưới chân huy hiệu và rương: số ô sáng theo tiến độ
const ringSvg=(k,n=28,c=['#fff3b4','#ffc53a','#b8541e'])=>{const R=300,r=214,q=.27,on=Math.round(clamp(k)*n),P=(a,l)=>[(Math.sin(a)*l+310).toFixed(1),(-Math.cos(a)*l*q+92).toFixed(1)];let a='',b='',o='';for(let i=0;i<n;i++){const g=.028,A=Math.PI+(i+g*3)*2*Math.PI/n-Math.PI,Bb=A+(1-g*6)*2*Math.PI/n,d=`M${P(A,r)}L${P(A,R)}L${P((A+Bb)/2,R)}L${P(Bb,R)}L${P(Bb,r)}L${P((A+Bb)/2,r)}Z`;if(i<on){a+=d;const f=Math.cos((A+Bb)/2)<.2;if(f)b+=`M${P(A,R)}L${P(Bb,R)}l0 7L${P(A,R)[0]} ${+P(A,R)[1]+7}Z`}else o+=d}return `<svg class="ring" viewBox="0 0 620 190" aria-hidden="true"><defs><linearGradient id="rgA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c[1]}"/><stop offset=".6" stop-color="${c[0]}"/><stop offset="1" stop-color="${c[1]}"/></linearGradient></defs><path d="${o}" fill="#8ea6ff" fill-opacity=".12" stroke="#a9baff" stroke-opacity=".34" stroke-width="1.2"/><path d="${b}" fill="${c[2]}"/><path d="${a}" fill="url(#rgA)"/></svg>`};
