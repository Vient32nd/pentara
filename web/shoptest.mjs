process.env.PENTARA_FAKE='1';const A='/home/claude/pentara/api/';const M={};for(const n of['auth','save','shop','pay','duel','daily'])M[n]=await import(A+n+'.js');const{fake}=await import('/home/claude/pentara/lib/io.js');const{ADMIN}=await import('/home/claude/pentara/lib/admin.js');const{hash}=await import('/home/claude/pentara/lib/core.js');ADMIN.p=hash('quantri-thu');
const call=async(n,m,b,t,h={})=>{const r=await M[n.split('?')[0]][m](new Request('http://localhost:4173/api/'+n,{method:m,headers:{host:'localhost:4173','content-type':'application/json',...(t?{authorization:'Bearer '+t}:{}),...h},body:m==='GET'?undefined:JSON.stringify(b)}));return[r.status,await r.json()]};
let ok=0,bad=0;const T=(n,c,x)=>{if(c)ok++;else{bad++;console.log('SAI',n,JSON.stringify(x)?.slice(0,400))}};
let r=await call('auth','POST',{mode:'up',name:'Người Mua',pass:'matkhau1'});const t=r[1].token,v0=r[1].v;T('hạng mùa mới',r[1].r.rp===0&&r[1].r.m,r[1].r);
r=await call('auth','POST',{mode:'in',name:'admin',pass:'quantri-thu'});const ad=r[1].token;T('admin',r[1].a===1,r);
r=await call('shop','GET',0,t);T('cửa hàng',r[1].top.length===6&&r[1].shop.length===12&&r[1].pay===0,r);
r=await call('shop','POST',{op:'order',id:'t1',v:10000},t);T('chưa bật nhận tiền',r[1].e==='nopay',r);
r=await call('shop','POST',{op:'adm'},t);T('người thường không xem được',r[0]===403,r);
r=await call('shop','POST',{op:'pay',pay:{on:1,bank:'TPB',acc:'0123 4567 890',name:'nguyen van thu'}},ad);const key=r[1].payc?.key;T('lưu tài khoản nhận',key?.length===48&&r[1].payc.acc==='01234567890'&&r[1].payc.name==='NGUYEN VAN THU',r);
r=await call('shop','POST',{op:'order',id:'t1',v:9000},t);T('giá đã đổi',r[1].e==='newprice',r);
r=await call('shop','POST',{op:'order',id:'t1',v:10000},t);const c=r[1].c;T('tạo đơn',/^PTR.{7}$/.test(c)&&r[1].bin==='970423'&&!JSON.stringify(r).includes(key),r);
const pay=(o,k=key)=>call('pay','POST',{id:1,gateway:'TPBank',accountNumber:'01234567890',code:null,transferType:'in',...o},0,{authorization:'Apikey '+k});
r=await pay({content:c,transferAmount:10000},'saikhoa');T('sai khóa',r[0]===401,r);
r=await pay({content:'chuyen tien an trua',transferAmount:50000});T('tiền không liên quan',r[1].success===true,r);
r=await pay({content:c,transferAmount:5000});T('thiếu tiền',r[1].success===true,r);r=await call('shop?o='+c,'GET',0,t);T('chưa cộng khi thiếu',r[1].s==='wait',r);
r=await pay({content:'MBVCB.123 '+c.toLowerCase()+' CT tu 0999 toi 0123',transferAmount:10000});T('đủ tiền',r[0]===200&&r[1].success===true,r);
r=await call('shop?o='+c,'GET',0,t);T('đã cộng',r[1].s==='paid'&&r[1].save.gold===1500,r);
await Promise.all([pay({content:c,transferAmount:10000}),pay({content:c,transferAmount:10000})]);r=await call('save','GET',0,t);T('gọi lại không cộng thêm',r[1].save.gold===1500,r[1].save.gold);
r=await call('shop?o='+c,'GET',0,ad);T('đơn người khác',r[0]===404,r);
fake.rc.clear();r=await call('save','GET',0,t);T('còn nguyên khi mất bộ đệm',r[1].save.gold===1500,r[1].save?.gold);r=await pay({content:c,transferAmount:10000});r=await call('save','GET',0,t);T('gọi lại sau khi mất bộ đệm',r[1].save.gold===1500,r[1].save.gold);
r=await call('shop','POST',{op:'order',id:'t3',v:50000},t);const c2=r[1].c;r=await call('shop','POST',{op:'ok',c:c2},t);T('không tự duyệt được',r[0]===403,r);r=await call('shop','POST',{op:'ok',c:c2},ad);T('admin duyệt tay',r[1].log[0].s==='paid',r);r=await call('save','GET',0,t);T('quà duyệt tay',r[1].save.gold===8300&&r[1].save.free.s===4,r[1].save);
r=await call('shop','POST',{op:'buy',id:'b5',v:6000},t);T('mua nền sảnh',r[1].save?.gold===2300&&r[1].save.bgs.sun===1,r);r=await call('shop','POST',{op:'buy',id:'b5',v:6000},t);T('không mua trùng',r[1].e==='own',r);r=await call('shop','POST',{op:'buy',id:'b6',v:8000},t);T('thiếu xu',r[1].e==='gold',r);
r=await call('save','GET',0,t);const s=r[1];s.save.bg='sun';r=await call('save','POST',{v:s.v,save:s.save},t);r=await call('save','GET',0,t);T('giữ nền đang dùng',r[1].save.bg==='sun'&&r[1].save.bgs.sun===1,r);
r=await call('shop','POST',{op:'adm'},ad);const cfg={top:r[1].top,shop:r[1].shop};T('nhật ký đơn',r[1].log.length>=2&&r[1].banks.length>5,r[1].log);cfg.top[0].v=12000;cfg.shop[0].on=0;r=await call('shop','POST',{op:'set',cfg},ad);T('admin đổi giá',r[1].top[0].v===12000,r);r=await call('shop','GET',0,t);T('ẩn món',r[1].shop.length===11&&r[1].top[0].v===12000,r);
for(const f of[x=>x.top[0].v=100,x=>x.top[0].g=[],x=>x.shop[1].id='<x>',x=>x.shop[1].g=[{k:'bg',id:'zz',n:1}]]){const q=structuredClone(cfg);f(q);r=await call('shop','POST',{op:'set',cfg:q},ad);T('chặn cấu hình sai',r[0]===400,r)}
// ghép trận
r=await call('auth','POST',{mode:'up',name:'Người Hai',pass:'matkhau1'});const t2=r[1].token;r=await call('duel','POST',{op:'wait'},t);T('chờ một mình',r[1].n===0,r);r=await call('duel','POST',{op:'wait'},t2);const p2=r[1].pair;T('ghép cặp',p2?.host===1&&p2.foe.n==='Người Mua',r);r=await call('duel','POST',{op:'wait'},t);const p1=r[1].pair;T('bên kia cũng thấy',p1?.room===p2.room&&p1.host===0,r);
await call('duel','POST',{op:'sig',room:p1.room,d:'A'},t);r=await call('duel','POST',{op:'sig',room:p1.room,d:'B'},t2);T('trao đổi kết nối',r[1].d==='A',r);r=await call('duel','POST',{op:'sig',room:'xx'},t2);T('sai phòng',r[0]===404,r);
r=await call('duel','POST',{op:'end',t:p1.k,win:1},t);T('quá nhanh',r[1].e==='fast',r);const N=Date.now;Date.now=()=>N()+60e3;r=await call('duel','POST',{op:'end',t:p1.k,win:1},t);T('thắng',r[1].d>=20&&r[1].r.w===1,r);r=await call('duel','POST',{op:'end',t:p2.k,win:0},t2);T('thua không âm',r[1].r.rp===0&&r[1].r.l===1,r);r=await call('duel','POST',{op:'end',t:p1.k,win:1},t);T('dùng lại vé',r[1].e==='used',r);
Date.now=()=>N()+33*864e5;r=await call('save','GET',0,t);T('sang tháng thì về đầu',r[1].r.rp===0&&r[1].r.o>0&&r[1].r.w===0,r[1].r);
console.log('đúng',ok,'sai',bad,'· lượt ghi bền',fake.puts);process.exit(0)
