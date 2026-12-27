process.env.PENTARA_FAKE='1';const R='/home/claude/pentara/api/';const A={};for(const n of['auth','friend','save','duel'])A[n]=await import(R+n+'.js');
let ok=0,bad=0;const T=(n,c,x)=>{c?ok++:(bad++,console.log('SAI',n,JSON.stringify(x||'').slice(0,300)))};
const call=async(n,b,tk,qs='')=>{const r=await A[n][b?'POST':'GET'](new Request('http://h/api/'+n+qs,{method:b?'POST':'GET',headers:{host:'h','x-forwarded-for':'1.1.1.'+(call.i=(call.i||0)+1)%250,...(tk?{authorization:'Bearer '+tk}:{})},body:b?JSON.stringify(b):undefined}));return{s:r.status,...await r.json()}};
const U={};for(const n of['Lan Anh','Minh Đức','minhtri99','Bình']){const j=await call('auth',{mode:'up',name:n,pass:'matkhau1'});U[n]=j.token;T('đăng ký '+n,j.token,j)}
const a=U['Lan Anh'],b=U['Minh Đức'],c=U['minhtri99'];
let j=await call('friend',null,a,'?op=find&q=minh');T('tìm theo vài chữ',j.L?.length===2,j);T('không lộ dữ liệu riêng',j.L.every(x=>!x.p&&!x.save&&!x.s),j);
j=await call('friend',null,a,'?op=find&q='+encodeURIComponent('minh duc'));T('tìm không dấu',j.L?.[0]?.n==='Minh Đức',j);const ib=j.L[0].i;
j=await call('friend',null,a,'?op=find&q=m');T('một chữ thì không tìm',j.L.length===0,j);
j=await call('friend',{op:'add',i:ib},a);T('gửi lời mời',j.rel==='out',j);
j=await call('friend',null,b,'?op=ping');T('bên kia thấy 1 lời mời',j.q===1,j);
j=await call('friend',null,b);T('danh sách lời mời',j.I?.[0]?.n==='Lan Anh'&&!j.L.length,j);const ia=j.I[0].i;
j=await call('friend',{op:'ok',i:ia},b);T('nhận lời',j.rel==='fr',j);
j=await call('friend',null,a);T('hai bên là bạn',j.L?.[0]?.n==='Minh Đức'&&j.L[0].on===1,j);
j=await call('friend',{op:'add',i:ib},a);T('gửi lại vẫn là bạn',j.rel==='fr',j);
j=await call('friend',null,c,'?op=find&q=lan');const x=j.L[0].i;await call('friend',{op:'add',i:x},c);j=await call('friend',null,a);const ic=j.I[0].i;j=await call('friend',{op:'no',i:ic},a);T('từ chối',j.rel==='',j);j=await call('friend',null,a);T('hết lời mời',j.I.length===0&&j.L.length===1,j);
j=await call('friend',{op:'add',i:ic},a);j=await call('friend',{op:'add',i:x},c);T('hai bên cùng gửi thì thành bạn',j.rel==='fr',j);
let s=await call('save',null,a);const S=s.save;S.st={ko:12,dmg:99999,top:640,pt:3600,h:{rhen:[5,2],vermilia:[9,1],'<b>':[1,1]},rp:900};S.win=14;S.loss=3;j=await call('save',{v:s.v,save:S},a);T('lưu thống kê',!j.e,j);
j=await call('friend',null,b,'?op=card&i='+ia);T('xem thống kê bạn',j.c?.st?.ko===12&&j.c.st.h.vermilia[0]===9&&!j.c.st.h['<b>']&&j.rel==='fr'&&!j.c.own&&j.c.best===900,j);T('không lộ mật khẩu',!JSON.stringify(j).includes('s1$'),j);
j=await call('friend',null,a,'?op=card&i=me');T('thống kê của mình',j.rel==='me'&&j.c.own,j);
s=await call('save',null,b);T('kết bạn không làm lệch bản lưu',s.v===1,s);
j=await call('friend',{op:'inv',i:ib},a);const rm=j.room;T('rủ đấu',rm,j);j=await call('friend',null,b,'?op=ping');T('bạn nhận lời rủ',j.inv?.room===rm&&j.inv.n==='Lan Anh',j);
j=await call('friend',{op:'invq',i:ib,room:rm},a);T('đang chờ',j.s==='wait',j);j=await call('friend',{op:'invok',i:ia,room:rm},b);T('nhận đấu',j.pair?.host===0&&j.pair.fr===1&&!j.pair.k,j);j=await call('friend',{op:'invq',i:ib,room:rm},a);T('bên rủ có cặp',j.pair?.host===1&&j.pair.room===rm,j);
j=await call('duel',{op:'sig',room:rm,d:'x1'},a);j=await call('duel',{op:'sig',room:rm},b);T('trao tin nối máy',j.d==='x1',j);
j=await call('friend',{op:'inv',i:ic},b);T('không rủ được người lạ',j.e==='who',j);
j=await call('friend',{op:'del',i:ib},a);j=await call('friend',null,b);T('hủy bạn hai bên',j.L.length===0,j);
j=await call('friend',{op:'add',i:'../../x'},a);T('mã lạ bị chặn',j.e==='who',j);j=await call('friend',null,null);T('chưa đăng nhập',j.e==='auth',j);
console.log('đúng',ok,'sai',bad)
