/* ============================================================ BẬC HẠNG: chín bậc, sáu bậc đầu chia nhỏ, mỗi tháng một mùa */
const TIER=[[0,'Đồng','#e6a88a'],[300,'Bạc','#d9e4f2'],[600,'Vàng','#f6cb63'],[1000,'Bạch Kim','#74e6d5'],[1400,'Kim Cương','#93c3ff'],[1900,'Tinh Anh','#ff9f6e'],[2400,'Cao Thủ','#ff8297'],[2900,'Chiến Tướng','#c9afff'],[3500,'Thách Đấu','#aeecff']],ROM=['I','II','III','IV','V'];
const tierOf=rp=>{let i=0;while(TIER[i+1]&&rp>=TIER[i+1][0])i++;const a=TIER[i],b=TIER[i+1];if(i<6){const n=(b[0]-a[0])/100,d=min(n-1,floor((rp-a[0])/100)),up=a[0]+(d+1)*100;return{i,p:n-d,c:a[2],b:a[1],n:a[1]+' '+ROM[n-1-d],k:(rp-a[0]-d*100)/100,to:up,nx:d+1<n?a[1]+' '+ROM[n-2-d]:b[1]+(i<5?' '+ROM[(TIER[i+2][0]-b[0])/100-1]:'')}}return{i,p:3,c:a[2],b:a[1],n:a[1],k:b?(rp-a[0])/(b[0]-a[0]):1,to:b?b[0]:0,nx:b?b[1]:''}};
const vnNow=()=>new Date(Date.now()+252e5),monthOf=()=>vnNow().toISOString().slice(0,7),daysLeft=()=>{const d=vnNow();return Math.ceil((Date.UTC(d.getUTCFullYear(),d.getUTCMonth()+1,1)-d)/864e5)};
// máy đấu mạnh dần theo điểm hạng: trộn giữa bốn mức khó có sẵn
const botD=rp=>{const x=clamp(rp/1050,0,2.999),i=floor(x),t=x-i,a=DIFF[i],b=DIFF[i+1],o={...a};for(const k in a)if(typeof a[k]==='number')o[k]=lerp(a[k],b[k],t);return o},botLv=rp=>clamp(1+floor(rp/380),1,10);
const RK={on:0,
  me(){if(NET.u)return NET.u.r;const r=S.lr;return r&&r.m===monthOf()?r:S.lr={rp:0,w:0,l:0,s:0,m:monthOf()}},
  draw(){if(NET.on&&!NET.u){$('#rkA').innerHTML='<p>Đăng nhập để đấu hạng.</p>';$('#rkB').innerHTML='';return}const r=this.me(),t=tierOf(r.rp),n=r.w+r.l,[y,m]=monthOf().split('-');
    const v=this.v??t.i,own=v===t.i,T=TIER[v],fig=(i,c)=>i<0||i>8?'<span></span>':`<figure class="${c}">${rkImg(i,i===t.i?t.p:3)}<figcaption>${TIER[i][1]}</figcaption></figure>`,ar=(d,p)=>`<button class="ra" data-v="${v+d}" aria-label="${d<0?'Bậc thấp hơn':'Bậc cao hơn'}" ${v+d<0||v+d>8?'disabled':''}><svg viewBox="0 0 34 60" aria-hidden="true"><path d="${p}"/></svg></button>`;
    $('#rkA').innerHTML=`<div class="rc">${ar(-1,'M25 5L8 30l17 25M17 30l5-7 5 7-5 7z')}${fig(v-1,'s')}<figure class="c">${rkImg(v,own?t.p:3)}${ringSvg(own?t.k:r.rp>=T[0]?1:0)}<figcaption>${own?t.n:T[1]}</figcaption></figure>${fig(v+1,'s')}${ar(1,'M9 5l17 25L9 55M17 30l-5-7-5 7 5 7z')}</div>
     ${own?`<p class="kp"><b>${fmt(r.rp)}</b>${t.to?`<i>/${fmt(t.to)}</i>`:''}<span>${t.to?`Còn ${fmt(t.to-r.rp)} điểm lên ${t.nx}`:'Bạn đang ở bậc cao nhất'}${n?`. Mùa này ${r.w} thắng, ${r.l} thua${r.s>1?`, thắng liền ${r.s} trận`:''}`:''}</span></p>`:`<p class="kp"><b>${fmt(T[0])}</b><i>điểm</i><span>${r.rp>=T[0]?'Bạn đã vượt qua bậc này':`Bạn đang có ${fmt(r.rp)} điểm`}</span></p>`}
     ${this.on?`<div class="kf" role="status"><span id="rkS">Đang tìm đối thủ</span><b id="rkC">0:00</b></div><button class="btn" id="rkX">Hủy tìm trận</button>`:`<button class="cta" id="rkGo">Tìm trận</button>`}<button class="lnk" data-go="roster" id="rkH">Ra trận với ${CID[S.sel].n} ${mbT(S.sel,MAPS[rkMap(rkSlot())])}</button>`;
    {const q=MAPS[rkMap(rkSlot())];$('#rkB').innerHTML=`<div class="rkm" style="--bg:url(art/bg-${q.id}.webp)"><span><small>Sân đang mở, đổi sau ${rkLeft()} phút</small><b>${q.n}</b></span></div>${mbBox(q,S.sel)}<p>Mùa tháng ${+m}, ${y}. Còn ${daysLeft()} ngày, sau đó mọi người cùng về Đồng III. Lúc vắng người, đối thủ có thể do game điều khiển.${r.o?` Mùa trước bạn dừng ở ${tierOf(r.o).n}.`:''}</p>`}},
  say(t){const e=$('#rkS');if(e)e.textContent=t},
  stop(){if(!this.on)return;this.on=0;window.bnStop();$('#rank').classList.remove('seek');clearInterval(this.tm);if(NET.u)NET.api('duel',{op:'stop'});NP.close();if(cur==='rank')this.draw()},
  // tìm người thật trước, quá lâu không có ai thì gặp máy cùng hạng
  async find(){if(this.on)return;const id=this.on=Date.now(),alive=()=>this.on===id&&cur==='rank';loadHero(S.sel).catch(()=>{});this.draw();$('#rank').classList.add('seek');window.bnPlay($('#rank'));Snd.p('start');this.tm=setInterval(()=>{const s=floor((Date.now()-id)/1000),e=$('#rkC');if(e)e.textContent=floor(s/60)+':'+String(s%60).padStart(2,'0')},500);
    let pair=null;if(NET.u){if(NET.d)await NET.push();const t0=Date.now();while(alive()&&Date.now()-t0<13e3){const j=await NET.api('duel',{op:'wait',since:id-4e3});if(!alive())return;if(j.e==='auth'){this.stop();NET.wall(NERR.auth);return}if(j.pair){pair=j.pair;break}await wait(j.e?2200:1300)}}else await wait(1500);
    if(!alive())return;
    if(pair&&window.RTCPeerConnection){this.say('Gặp '+pair.foe.n+', đang nối hai máy');const ok=await NP.link(pair).catch(()=>0);if(!alive()){NP.close();return}if(ok){this.on=0;clearInterval(this.tm);const h=NP.hi;startMatch({mode:'rank',pv:1,me:S.sel,foe:h.h,map:pair.mp%MAPS.length,diff:1,lv:h.lv,nick:String(pair.foe.n),tk:pair.k,frp:pair.foe.rp});return}NP.close();this.say('Không nối được, đang tìm trận khác')}
    let f,tk=null;if(NET.u){NET.api('duel',{op:'stop'});const j=await NET.api('duel',{op:'find'});if(!alive())return;if(j.e){this.stop();if(j.e==='auth')NET.wall(NERR.auth);else toast(nerr(j));return}f=j.foe;tk=j.t}else f={n:'Kẻ Giữ Ấn',h:rFoe(S.sel),rp:max(0,this.me().rp+floor(rnd(-60,60)))};
    this.on=0;clearInterval(this.tm);startMatch({mode:'rank',me:S.sel,foe:CID[f.h]?f.h:rFoe(S.sel),map:rkMap(rkSlot()),diff:f.rp<700?0:f.rp<1500?1:f.rp<2600?2:3,D:botD(f.rp),lv:botLv(f.rp),nick:String(f.n),bot:1,tk,frp:f.rp})},
  // chơi không có máy chủ thì tự tính điểm trên máy
  local(c,win){const r=this.me(),i=tierOf(r.rp).i,g=clamp(((c.frp||0)-r.rp)/400,-1,1),s=win?(r.s||0)+1:0,d=win?Math.round(26+g*6)+(s>=3?4:0):-Math.round([8,13,16,18,20,22,24,25,26][i]-g*4),rp=max(0,r.rp+d),q=rp-r.rp;S.lr={...r,rp,w:r.w+(win?1:0),l:r.l+(win?0:1),s};save();return{r:S.lr,d:q}}};
/* ============================================================ ĐẤU TRỰC TIẾP GIỮA HAI MÁY
   Mỗi máy tự quyết máu của tướng mình; bên kia gửi vị trí, hướng nhìn và lệnh ra chiêu. */
const NP={on:0,pc:null,host:0,s:null,
  async link(p){this.close();const pc=this.pc=new RTCPeerConnection({iceServers:[{urls:['stun:stun.l.google.com:19302','stun:stun.cloudflare.com:3478']}]});this.host=p.host;this.room=p.room;this.hi=null;this.s=null;this.rdy=0;this.done=0;this.q=[];
    let open;const up=new Promise(r=>open=r),wire=c=>{if(c.label==='s')this.cs=c;else this.ce=c;c.onmessage=e=>{let m;try{m=JSON.parse(e.data)}catch(x){return}this.at=performance.now();c.label==='s'?this.state(m):this.ev(m)};c.onopen=()=>{if(this.cs&&this.ce&&this.cs.readyState==='open'&&this.ce.readyState==='open')open(1)};c.onclose=()=>this.lost()};
    pc.onconnectionstatechange=()=>{if(['failed','closed','disconnected'].includes(pc.connectionState)){open(0);if(pc.connectionState!=='disconnected')this.lost()}};
    const ice=()=>new Promise(r=>{if(pc.iceGatheringState==='complete')return r();pc.addEventListener('icegatheringstatechange',()=>pc.iceGatheringState==='complete'&&r());setTimeout(r,2200)}),dead=Date.now()+15e3;
    const get=async d=>{let first=d;while(Date.now()<dead&&this.pc===pc){const j=await NET.api('duel',{op:'sig',room:p.room,d:first||''});first='';if(j.d)return JSON.parse(j.d);await wait(700)}throw new Error('hết giờ')};
    if(p.host){wire(pc.createDataChannel('s',{ordered:false,maxRetransmits:0}));wire(pc.createDataChannel('e'));await pc.setLocalDescription(await pc.createOffer());await ice();await pc.setRemoteDescription(await get(JSON.stringify(pc.localDescription)))}
    else{pc.ondatachannel=e=>{wire(e.channel);if(e.channel.readyState==='open')e.channel.onopen()};await pc.setRemoteDescription(await get());await pc.setLocalDescription(await pc.createAnswer());await ice();await NET.api('duel',{op:'sig',room:p.room,d:JSON.stringify(pc.localDescription)})}
    if(!await Promise.race([up,wait(max(1000,dead-Date.now())).then(()=>0)]))return 0;this.on=1;
    const c=CID[S.sel],lv=S.own[S.sel]||1,k=(1+.035*(lv-1))*rkK(S.sel),m=relicMods(S.eq,S.relics);this.put({t:'hi',h:S.sel,lv,max:c.hp*k*(1+(m.hp||0)),pow:k*c.pw,sp:c.sp*(1+(m.sp||0)),mod:m});
    for(let i=0;i<60&&!this.hi;i++)await wait(100);return this.hi&&this.on?1:0},
  put(m){try{this.ce&&this.ce.readyState==='open'&&this.ce.send(JSON.stringify(m))}catch(e){}},
  close(){const pc=this.pc;this.on=0;this.pc=this.cs=this.ce=null;if(pc)try{pc.close()}catch(e){}},
  lost(){if(!this.on)return;if(G.mode==='rank'&&G.cfg.pv&&!this.done&&G.phase!=='end'){this.done=1;this.close();toast('Đối thủ đã rời trận');G.paused=false;$('#pause').hidden=true;if(G.f[0])G.f[0].wins=2;finish(true)}else this.close()},
  bye(){this.done=1;this.put({t:'bye'});setTimeout(()=>this.close(),250)},
  async ready(){this.put({t:'rdy'});for(let i=0;i<450&&this.on;i++){if(this.rdy)return 1;await wait(100)}return 0},
  // gắn chỉ số thật của đối thủ vào tướng bên này
  dress(f){const h=this.hi,c=f.ch,n=(v,a,b)=>clamp(+v||a,a,b);f.net=1;f.D=null;f.max=f.hp=n(h.max,c.hp*.9,c.hp*2.4);f.pow=n(h.pow,.5*c.pw,2.4*c.pw);f.sp=n(h.sp,c.sp*.9,c.sp*1.4);f.mod={};for(const k in h.mod||{})if(typeof h.mod[k]==='number')f.mod[k]=clamp(h.mod[k],0,300)},
  state(m){if(m.r!==G.round||!this.on)return;if(this.s&&m.n<=this.s.n&&m.r===this.s.r)return;m.at=performance.now();this.s=m},
  ev(m){const me=G.f[0],f=G.f[1];
    if(m.t==='hi'){if(CID[m.h])this.hi={...m,lv:clamp(floor(+m.lv)||1,1,10)};return}if(m.t==='rdy'){this.rdy=1;return}if(m.t==='bye'){this.lost();return}
    if(!f||!f.net||G.cfg.pv!==1)return;
    if(m.t==='ko'){if(m.r!==G.round)return;if(G.phase==='fight'){this.real=1;ko(me,f);this.real=0}else if(G.phase==='ko'&&G.win===f&&this.host&&!this.dbl){this.dbl=1;f.wins--;me.wins++;G.win=me}return}
    if(m.t==='tu'){if(m.r===G.round&&G.phase==='fight')timeUp(m.w?f:me);return}
    if(m.r!==G.round||G.phase!=='fight'||f.dead)return;
    f.yaw=+m.y||0;f.pitch=clamp(+m.x||0,-1.5,1.5);
    if(m.t==='j')doJump(f);else if(m.t==='d'){f.sta=100;f.dash=null;doDash(f,V(+m.a||0,0,+m.b||0))}
    else if(m.t==='c'){if(!['b','q','e','r','u',...xsOf(f.ch)].includes(m.s))return;if(m.p&&f.pos.distanceTo(_w.set(...m.p))<14)f.pos.set(...m.p);for(const k of['stun','freeze','seal','stone','charm'])delete f.st[k];f.guard=0;if(m.s==='b'){f.atk=0;f.cast=null;f.hide=0;tryBasic(f)}else{f.cast=null;f.cd[m.s]=0;f.en=100;if(G.cine)this.q.push(m);else tryCast(f,m.s)}}},
  cast(s){const f=G.f[0];this.put({t:'c',s,r:G.round,y:f.yaw,x:f.pitch,p:f.pos.toArray().map(v=>+v.toFixed(2))})},
  act(t,d){const f=G.f[0];this.put({t,r:G.round,y:f.yaw,x:f.pitch,...(d?{a:+d.x.toFixed(2),b:+d.z.toFixed(2)}:{})})},
  // mỗi khung hình: gửi trạng thái mình, kéo đối thủ về đúng chỗ họ báo
  drive(f,dt){const me=G.f[0],now=performance.now();if(now-(this.ls||0)>45&&this.cs&&this.cs.readyState==='open'&&this.cs.bufferedAmount<4e4){this.ls=now;const r=v=>+v.toFixed(2);this.sn=(this.sn||0)+1;try{this.cs.send(JSON.stringify({n:this.sn,r:G.round,p:me.pos.toArray().map(r),v:me.vel.toArray().map(r),w:[r(me.wish.x),r(me.wish.z)],y:+me.yaw.toFixed(3),x:+me.pitch.toFixed(3),h:r(me.hp),e:r(me.en),s:r(me.sta),g:me.guard?1:0,m:me.st.shield?r(me.st.shield.v):0}))}catch(e){}}
    if(G.phase==='fight'&&this.at&&now-this.at>9000){this.lost();return}if(this.q.length&&!G.cine&&G.phase==='fight'){this.ev(this.q.shift())}
    const s=this.s;if(!s||s.r!==G.round||f.dead){f.wish.set(0,0,0);return}const age=min(.25,(now-s.at)/1000),k=1-Math.exp(-14*dt);let dy=((s.y-f.yaw+PI)%TAU+TAU)%TAU-PI;f.yaw+=dy*min(1,k*1.4);f.pitch=lerp(f.pitch,s.x,k);f.wish.set(s.w[0],0,s.w[1]);
    if(!G.frozenOwner(f)){_w.set(s.p[0]+s.v[0]*age,s.p[1]+min(0,s.v[1])*age,s.p[2]+s.v[2]*age);const d=f.pos.distanceTo(_w);if(d>5)f.pos.copy(_w);else f.pos.lerp(_w,1-Math.exp(-(d>1.2?16:9)*dt))}
    f.guard=s.g?max(f.guard,.01):0;if(G.phase==='fight'){f.hp=clamp(s.h,1,f.max);f.en=s.e;f.sta=s.s;if(s.m>0&&!f.st.shield)f.st.shield={t:1,v:s.m,d:1}}}};
