/* ============================================================ ÂM THANH: bản thu thật chồng lớp, dàn nhạc, trọng tài */
const Snd={ctx:null,buf:{},pack:{},last:{},li:{},pn:0,ds:0,n:0,
  // tên gọi trong game -> các bản thu, chọn luân phiên để không nghe lặp
  MAP:{hit:['hit1','hit2','hit3'],hith:['hith1','hith2','hith3'],hurt:['hurt1','hurt2','hurt3'],guard:['guard1','guard2'],dash:['dash1','dash2'],land:['land1','land2'],step:['step1','step2','step3','step4'],hoof:['hoof1','hoof2','hoof3'],
    boom:['boom1','boom2'],boomb:['boom1','boom2'],bigboom:['bigboom1','bigboom2'],sword:['sword1','sword2','sword3'],swordh:['swordh1','swordh2'],dagger:['dagger1','dagger2','dagger3'],chain:['chain1','chain2','chain3'],bow:['bow1','bow2'],card:['card1','card2'],cshake:['cshake1','cshake2','cshake3'],cfly:['cfly1','cfly2','cfly3'],shot:['shot1','shot2'],
    zap:['zap1','zap2','zap3'],thunder:['thunder1','thunder2'],fire:['fire1','fire2'],ice:['ice1','ice2'],wind:['wind1','wind2'],leaf:['leaf1','leaf2'],rock:['rock1','rock2'],dark:['dark1','dark2'],star:['star1','star2'],holy:['holy1','holy2'],eye:['eye1','eye2'],tick:['tick1'],laugh:['jester'],ult:['ult1','ult2'],cast:['cast1','cast2'],bolt:['bolt1','bolt2'],taiko:['taiko1','taiko2','taiko3'],bark:['bark1','bark2'],watch:['watch1','watch2'],steam:['steam1','steam2'],clank:['clank1','clank2']},
  GAP:{cfly:.05,cpop:.05,hit:.06,hurt:.12,hith:.09,crit:.12,step:.12,hoof:.07,tick:.09,zap:.08,boom:.11,booms:.09,bigboom:.45,thunder:.24,ult:.5,bell:.35,hover:.05,holy:.34,dark:.2,eye:.25,star:.12,roar:3.6,roars:.9,chain:.13,bow:.09,fire:.09,fireb:.3,form:.9,parry:.12,guard:.08,sword:.09,swordh:.12,bolt:.08,flap:.14,shield:.2,rock:.1,wind:.18,laser:.12,iceb:.25,ice:.15,laugh:.5,taiko:.06,howl:1.2,bark:.10,gallop:.5,watch:.12,hypno:.4,snap:.2,ghoul:1.,taikor:.8,steam:.10,gearup:.4,clank:.09},
  LV:{roar:.62,chain:.62,bow:.72,form:.55,holy:.72,star:.85,roars:.8,fireb:.85,bigboom:.9,ult:.9,parry:.8,sword:.85,swordh:.85,swirl:.8,fire:.85},heat:{},
  // chọn bản thu; cùng một tiếng dồn dập thì tự nhỏ dần cho tai đỡ mệt
  sel(k,v,now){const gap=this.GAP[k]||.045,l=this.last[k]??-9;if(now-l<gap||v<.02)return null;const h=(this.heat[k]||0)*Math.exp(-(now-l)/.55)+1;this.heat[k]=h;this.last[k]=now;const L=this.MAP[k];let n=k;if(L){let i=floor(random()*L.length);if(L.length>1&&i===this.li[k])i=(i+1)%L.length;this.li[k]=i;n=L[i]}return{n,v:v*(this.LV[k]||1)/h**.62}},
  init(){if(this.ctx){if(this.ctx.state==='suspended')this.ctx.resume().catch(()=>{});return}
    try{const C=window.AudioContext||window.webkitAudioContext,c=this.ctx=new C({latencyHint:'interactive'});
      const lim=c.createDynamicsCompressor();lim.threshold.value=-3;lim.knee.value=2;lim.ratio.value=16;lim.attack.value=.002;lim.release.value=.12;lim.connect(c.destination);
      const glue=c.createDynamicsCompressor();glue.threshold.value=-16;glue.knee.value=10;glue.ratio.value=2.6;glue.attack.value=.012;glue.release.value=.2;glue.connect(lim);this.out=glue;
      const G_=(v,to)=>{const g=c.createGain();g.gain.value=v;g.connect(to);return g};
      this.g=G_(1,glue);this.vo=G_(1,lim);this.m=G_(1,glue);this.am=G_(1,glue);
      this.mf=c.createBiquadFilter();this.mf.type='lowpass';this.mf.frequency.value=20000;this.md=G_(1,this.mf);this.mf.connect(this.m);
      // hồi âm đấu trường: thưa dần, tối dần
      const L=c.sampleRate*1.7|0,ir=c.createBuffer(2,L,c.sampleRate);for(let k=0;k<2;k++){const d=ir.getChannelData(k);let z=0;for(let i=0;i<L;i++){const t=i/L,a=.75-.62*t;z+=(random()*2-1-z)*a*a;d[i]=i<900?0:z*(1-t)**3.4*Math.exp(-t*2.2)}}
      this.rv=c.createConvolver();this.rv.buffer=ir;this.rv.connect(G_(1.6,glue));this.wet=G_(1,this.rv);
      this.vol();(async()=>{for(const k of['ui','fx1','voice','fx2','fx3'])PHN?await this.load(k):this.load(k)})();Music.set(Music.mode,1);
      document.addEventListener('visibilitychange',()=>{document.hidden?c.suspend():c.resume()})}catch(e){this.ctx=null}},
  vol(){if(!this.ctx)return;const v=S.set.vol,m=S.set.mus,t=this.ctx.currentTime;this.g.gain.setTargetAtTime(v*.8,t,.03);this.vo.gain.setTargetAtTime(v*.85,t,.03);this.am.gain.setTargetAtTime(v*.8,t,.03);this.m.gain.setTargetAtTime(m*m*1.8+m*.37,t,.03)},
  // tải trước dạng chữ, giải mã dần để không giật khung hình
  get(n){return this.pack[n]||(this.pack[n]=(async()=>{if(n!=='ui')await calm(G.mode?1500:12e3);for(let k=0;;k++)try{return await jget(`snd/${n}.json`)}catch(e){if(k>1){delete this.pack[n];return null}await wait(800*(k+1))}})())},
  dec(s){return new Promise((ok,no)=>{const p=this.ctx.decodeAudioData(b64(s).buffer,ok,no);p&&p.catch&&p.catch(()=>{})})},
  async load(n){const o=await this.get(n);if(!o||!this.ctx)return;for(const k in o){try{this.buf[k]=await this.dec(o[k])}catch(e){}o[k]=null}},
  p(k,v=1,o={}){const pn=this.pn,ds=this.ds;this.pn=this.ds=0;const c=this.ctx;if(!c||c.state!=='running'||S.set.vol<.01||this.n>34)return;const now=c.currentTime,q0=this.sel(k,v,now);if(!q0)return;const b=this.buf[q0.n];if(!b)return;v=q0.v;
    const s=c.createBufferSource(),g=c.createGain();s.buffer=b;s.playbackRate.value=(o.r||1)*(o.x?1:rnd(.955,1.05));g.gain.value=v;let q=s;
    if(ds>14){const f=c.createBiquadFilter();f.type='lowpass';f.frequency.value=max(1800,17000*Math.exp(-(ds-14)/26));q.connect(f);q=f}q.connect(g);q=g;
    if(abs(pn)>.04&&c.createStereoPanner){const w=c.createStereoPanner();w.pan.value=pn;q.connect(w);q=w}q.connect(this.g);if(!o.dry&&ds>2){const w=c.createGain();w.gain.value=min(.34,.05+ds*.009);q.connect(w);w.connect(this.wet)}
    this.n++;s.onended=()=>{this.n--;try{q.disconnect()}catch(e){}};s.start(now+(o.at||0));return s},
  // trọng tài hô, nhạc tự nhỏ lại
  say(k,at=0){const c=this.ctx,b=this.buf['v_'+k];if(!c||!b||c.state!=='running')return;if(this.vs)try{this.vs.stop()}catch(e){}const s=this.vs=c.createBufferSource();s.buffer=b;s.connect(this.vo);s.start(c.currentTime+at);Music.duck(.42,b.duration*.8+at)}};
// âm lượng theo khoảng cách, kèm hướng trái phải so với tai người chơi
const dv=p=>{const c=camera.position,e=camera.matrixWorld.elements,x=p.x-c.x,y=p.y-c.y,z=p.z-c.z,d=hypot(x,y,z);Snd.ds=d;Snd.pn=d<2.2?0:clamp((x*e[0]+z*e[2])/d,-1,1)*.72*min(1,(d-2.2)/3);return clamp(1.1-d/64,.16,1)};
/* nhạc: vòng lặp liền mạch, chuyển bài mờ dần */
const Music={mode:'menu',cur:null,TR:{menu:'lobby',circus:'battle2',castle:'battle2',eye:'battle1',lava:'battle1',clock:'battle3',ice:'battle3',star:'battle3',neon:'battle4',sakura:'battle3',abyss:'battle3',library:'battle2',naraka:'battle2',arena:'battle1',jungle:'battle1',airship:'battle4',heaven:'battle3'},buf:{},
  async set(m,force){const same=this.mode===m;this.mode=m;const t=this.TR[m]||'lobby';if(Snd.ctx){const h=(this.hold||0)-Snd.ctx.currentTime;if(m==='menu'&&h>0){clearTimeout(this.ht);this.ht=setTimeout(()=>{if(this.mode==='menu'){this.hold=0;this.set('menu',1)}},h*1000);return}if(this.st&&m!=='menu'){this.stop(this.st,.4);this.st=null}this.hold=0}if(!Snd.ctx||(same&&!force&&this.cur&&this.cur.t===t))return;const id=this.id=(this.id||0)+1;this.amb(m);if(this.cur&&this.cur.t===t)return;this.fade(1.1);
    const o=await this.fetch('m-'+t);if(id!==this.id||!o)return;this.cur={t,...this.loop(o,Snd.md,1,t==='lobby'?1.6:.5)}},
  async fetch(n){if(this.buf[n])return this.buf[n];const o=await Snd.get(n);if(!o||!o.d||!Snd.ctx)return this.buf[n]||null;try{const b=await Snd.dec(o.d);const r={b,t:o.t};delete Snd.pack[n];const ks=Object.keys(this.buf).filter(k=>k.startsWith('m-')&&k!=='m-lobby');if(n.startsWith('m-')&&n!=='m-lobby'&&ks.length>1)delete this.buf[ks[0]];return this.buf[n]=r}catch(e){return null}},
  loop(o,to,v,fi){const c=Snd.ctx,s=c.createBufferSource(),g=c.createGain(),n=c.currentTime+.02;s.buffer=o.b;s.loop=true;s.loopStart=.55;s.loopEnd=.55+o.t;g.gain.setValueAtTime(.0001,n);g.gain.linearRampToValueAtTime(v,n+fi);s.connect(g);g.connect(to);s.start(n,.5);return{s,g}},
  stop(q,t){if(!q)return;const n=Snd.ctx.currentTime;q.g.gain.cancelScheduledValues(n);q.g.gain.setValueAtTime(q.g.gain.value,n);q.g.gain.linearRampToValueAtTime(0,n+t);q.s.stop(n+t+.05)},
  fade(t=1){this.stop(this.cur,t);this.cur=null},
  async amb(m){const id=this.aid=(this.aid||0)+1;if(this.ac){this.stop(this.ac,1);this.ac=null}if(!MAPS.some(x=>x.id===m))return;const o=await this.fetch('a-'+m);if(o&&id===this.aid)this.ac=this.loop(o,Snd.am,1,1.5)},
  duck(v,t){if(!Snd.ctx)return;const n=Snd.ctx.currentTime,g=Snd.md.gain;g.cancelScheduledValues(n);g.setTargetAtTime(v,n,.05);g.setTargetAtTime(1,n+t,.45)},
  // bịt tiếng nhạc khi tạm dừng, ngưng đọng thời gian hoặc sắp gục
  tone(f){if(!Snd.ctx||this.tf===f)return;this.tf=f;Snd.mf.frequency.setTargetAtTime(f,Snd.ctx.currentTime,.12)},
  async sting(k){if(!Snd.ctx)return;const id=this.id=(this.id||0)+1;this.fade(.5);this.amb('');this.hold=Snd.ctx.currentTime+(k==='win'?7.2:8.6);this.mode='menu';clearTimeout(this.ht);this.ht=setTimeout(()=>{if(this.mode==='menu'){this.hold=0;this.set('menu',1)}},(k==='win'?7.2:8.6)*1000);
    const o=await this.fetch('m-'+k);if(!o||id!==this.id)return;const c=Snd.ctx,s=c.createBufferSource(),g=c.createGain();s.buffer=o.b;s.connect(g);g.connect(Snd.md);s.start();this.st={s,g}}};
