/* ============================================================ CHỌN TƯỚNG TRƯỚC TRẬN: lộ sân, bảy giây để chọn */
const PK={on:0,T:7,
  // chỉ số tướng của mình, gửi cho máy bên kia
  mine(t,h=S.sel){const c=CID[h],lv=S.own[h]||1,k=1+.035*(lv-1),m=relicMods(S.eq,S.relics);return{t,h,lv,max:c.hp*k*(1+(m.hp||0)),pow:k*c.pw,sp:c.sp*(1+(m.sp||0)),mod:m,p:1}},
  async run(c){if(this.on)return null;this.on=1;const P=$('#pkP');if(c.rnd){let k;do k=floor(random()*MAPS.length);while(k===this.last&&MAPS.length>1);c.map=this.last=k}
    if(!can(c.me))c.me=can(S.sel)?S.sel:'rhen';this.c=c;this.me=c.me;this.lk=0;P.hidden=false;P.classList.remove('go','lk');
    const m=MAPS[c.map],N=$('#pkN');$('#pkD').textContent='Đang bốc sân';$('#pkC').textContent='';$('#pkL').innerHTML='';$('#pkV').innerHTML='';
    m.props.forEach(x=>loadProp(x).catch(()=>{delete propP[x]}));
    // lướt qua vài sân rồi dừng ở sân thật
    if(!matchMedia('(prefers-reduced-motion:reduce)').matches)for(let i=0,k=c.map+8;i<9;i++){const x=MAPS[(k+i*5)%MAPS.length];P.style.setProperty('--bg',`url(${THUMB[x.id]||`art/map-${x.id}.webp`})`);N.textContent=x.n;Snd.p('click',.4);await wait(55+i*i*3)}
    P.style.setProperty('--bg',`url(art/bg-${m.id}.webp)`);N.textContent=m.n;$('#pkD').textContent=mbN(m)?mbNT:m.d;P.classList.add('go');Snd.p('ready');this.draw(1);
    const e=performance.now()+this.T*1e3;let s=99;P.style.setProperty('--t',this.T+'s');
    await new Promise(r=>{const f=()=>{const l=e-performance.now(),n=max(0,Math.ceil(l/1e3));if(n!==s){s=n;$('#pkC').textContent=n;if(n<4&&n)Snd.p('tick',.8)}if(this.lk||l<=0||c.pv&&!NP.on)return r();setTimeout(f,60)};f()});
    this.lk=1;P.classList.add('lk');c.me=this.me;if(c.mode!=='tower'||can(c.me)){S.sel=c.me;FT.me=c.me;save()}this.draw();
    if(c.pv){if(NP.on)NP.put(this.mine('pk',c.me));$('#pkGo').textContent='Đang chờ đối thủ';for(let i=0;i<150&&NP.on&&!NP.pk;i++)await wait(100);const h=NP.pk;if(!NP.on||!h){NP.close();this.end();toast('Đối thủ đã rời phòng chọn tướng');go(c.fr?'me':'rank');return null}NP.hi=h;c.foe=h.h;c.lv=h.lv}
    this.end();return c},
  end(){this.on=0},
  pick(h){if(this.lk||!can(h)||h===this.me)return;this.me=h;Snd.p('click');loadHero(h).catch(()=>{});this.draw()},
  draw(first){const c=this.c,m=MAPS[c.map],me=CID[this.me],f=c.mode==='rank'?null:CID[c.foe],L=CHA().filter(x=>can(x.id)).sort((a,b)=>mbP(b.id,m)-mbP(a.id,m));
    const side=(x,t,w)=>`<div class="pks ${w}">${x?heroX(x,t):rdX('N',t,3,'','Đang chọn')}<h3>${x?x.n:'Đối thủ'}</h3>${x?mbN(m)?'':mbT(x.id,m,1):'<em class="mb m0">Lộ ra khi vào trận</em>'}</div>`;
    $('#pkV').innerHTML=side(me,'Bạn','a')+side(f,c.nick?esc(c.nick):'Đối thủ','b');
    const q=$('#pkL'),sc=[...q.querySelectorAll('.pkr')].map(e=>e.scrollTop),B=h=>mbH(h,'pk',m,this.me).replace('data-pk=',`aria-pressed="${h.id===this.me}" ${this.lk?'disabled':''} data-pk=`);
    q.className=mbN(m)?'one':'';q.innerHTML=mbN(m)?`<section class="n"><h4>Tướng của bạn</h4><div class="pkr">${L.map(B).join('')}</div></section>`:mbCut(L,m).map(([t,k,A])=>`<section class="${k}"><h4>${t}<i>${A.length}</i></h4><div class="pkr">${A.map(B).join('')||'<p>Bạn chưa có tướng nào ở nhóm này</p>'}</div></section>`).join('');q.querySelectorAll('.pkr').forEach((e,i)=>e.scrollTop=sc[i]||0);$('#pkGo').textContent=this.lk?'Đã chốt':`Chốt ${me.s}`;$('#pkGo').disabled=!!this.lk},
  bind(){$('#pkP').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.pk)this.pick(b.dataset.pk);else if(b.id==='pkGo'&&!this.lk&&$('#pkP').classList.contains('go')){this.lk=1;Snd.p('start')}});
    addEventListener('keydown',e=>{if(!this.on)return;if(e.key==='Enter'&&$('#pkP').classList.contains('go')&&!this.lk){e.preventDefault();this.lk=1;Snd.p('start')}},true)}};
