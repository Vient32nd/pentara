process.env.PENTARA_FAKE='1';const A='/home/claude/pentara/api/';const M={};for(const n of['auth','save','shop','pay','duel','daily'])M[n]=await import(A+n+'.js');const{fake}=await import('/home/claude/pentara/lib/io.js');const{ADMIN}=await import('/home/claude/pentara/lib/admin.js');const{hash}=await import('/home/claude/pentara/lib/core.js');ADMIN.p=hash('quantri-thu');
const call=async(n,m,b,t,h={})=>{const r=await M[n.split('?')[0]][m](new Request('http://localhost:4173/api/'+n,{method:m,headers:{host:'localhost:4173','content-type':'application/json',...(t?{authorization:'Bearer '+t}:{}),...h},body:m==='GET'?undefined:JSON.stringify(b)}));return[r.status,await r.json()]};
let ok=0,bad=0;const T=(n,c,x)=>{if(c)ok++;else{bad++;console.log('SAI',n,JSON.stringify(x)?.slice(0,400))}};
const P=await import('/home/claude/pentara/lib/price.js');
let r=await call('auth','POST',{mode:'up',name:'Người Mua',pass:'matkhau1'});const t=r[1].token;r=await call('auth','POST',{mode:'up',name:'Người Ba',pass:'matkhau1'});const t3=r[1].token;
r=await call('auth','POST',{mode:'in',name:'admin',pass:'quantri-thu'});const ad=r[1].token;
M.friend=await import(A+'friend.js');M.live=await import(A+'live.js');
r=await call('shop','GET',0,t);T('gói đầu',r[1].top[0].f===1&&r[1].top[0].g[0].id==='scarlett',r[1].top?.[0]);
await call('shop','POST',{op:'pay',pay:{on:1,bank:'TPB',acc:'01234567890',name:'NGUYEN VAN THU'}},ad);
r=await call('shop','POST',{op:'order',id:'f1',v:49000},t);const c=r[1].c;r=await call('shop','POST',{op:'ok',c},ad);r=await call('save','GET',0,t);T('nhận gói đầu',r[1].save.own.scarlett===1&&r[1].g===200&&r[1].fp===1&&Object.keys(r[1].tr).length===1,r[1]);
r=await call('shop','GET',0,t);T('hết gói đầu',!r[1].top.some(x=>x.f),r[1].top);r=await call('shop','POST',{op:'order',id:'f1',v:49000},t);T('không mua lại',r[1].e==='first',r);
r=await call('live','GET');const wk=r[1].wk;T('tướng tuần',wk.length===4,wk);console.log(wk);
await call('shop','POST',{op:'send',to:'Người Mua',k:'gem',n:9000},ad);r=await call('daily','POST',{op:'mail'},t);const g0=r[1].g;const h=Object.keys(P.PRG).find(x=>P.PRG[x]>=4000&&!wk.includes(x));
r=await call('shop','POST',{op:'part',h,p:0},t);T('mua mảnh',r[1].g===g0-P.partGem(h),r);r=await call('shop','POST',{op:'hero',h,v:P.partGem(h)*5},t);T('giá trừ mảnh đã có',r[1].e==='newprice',r);r=await call('shop','POST',{op:'hero',h,v:P.partGem(h)*4},t);T('mua tướng',r[1].save?.own[h]===1&&r[1].g===g0-P.partGem(h)*5,r);
r=await call('shop','POST',{op:'hero',h,v:0},t);T('không mua trùng',r[1].e==='ownh',r);r=await call('shop','POST',{op:'hero',h:'theron',v:0},t);T('GX không bán',r[1].e==='gone',r);
r=await call('shop','POST',{op:'gbuy',id:'m9',v:40},t);T('tướng ngẫu nhiên',r[1].gift[0].k==='rnd'&&Object.keys(r[1].tr).length===2,r);
// mã
r=await call('shop','POST',{op:'codeset',codes:[{c:'tet-2027',g:[{k:'gem',n:50},{k:'rnd',n:1}],m:1,on:1}]},t);T('người thường không tạo mã',r[0]===403,r);
r=await call('shop','POST',{op:'codeset',codes:[{c:'tet-2027',g:[{k:'gem',n:50},{k:'gold',n:10}],m:1,on:1},{c:'ALLIN',g:[{k:'dust',n:5}],m:0,on:1},{c:'HETHAN',g:[{k:'dust',n:5}],e:5,on:1}]},ad);T('tạo mã',r[1].codes?.length===3&&r[1].codes[0].c==='TET2027',r);
let z=await Promise.all([call('shop','POST',{op:'code',c:'tet2027'},t),call('shop','POST',{op:'code',c:'TET 2027'},t3),call('shop','POST',{op:'code',c:'tet2027'},t)]);T('một lượt',z.filter(x=>x[1].gift).length===1,z);
r=await call('shop','POST',{op:'code',c:'allin'},t);T('mã mở',!!r[1].gift,r);r=await call('shop','POST',{op:'code',c:'allin'},t);T('dùng lại',r[1].e==='usedcode',r);r=await call('shop','POST',{op:'code',c:'hethan'},t);T('hết hạn',r[1].e==='oldcode',r);
// hỗ trợ
r=await call('friend','POST',{op:'say',x:'Mình nạp mà chưa thấy gem'},t);T('gửi',r[1].m?.length===1,r);r=await call('friend','POST',{op:'supl'},t);T('chặn',r[0]===403,r);r=await call('friend','POST',{op:'supl'},ad);T('admin thấy',r[1].w===1&&r[1].L[0].n==='Người Mua',r);const i=r[1].L[0].i;
r=await call('friend','POST',{op:'supr',i},ad);T('đọc',r[1].w===0&&r[1].m.length===1,r);r=await call('friend','POST',{op:'supa',i,x:'Đã cộng rồi nhé'},ad);T('đáp',r[1].m?.length===2,r);r=await call('friend?op=ping','GET',0,t);T('báo',r[1].sp===1,r);r=await call('friend','POST',{op:'sup'},t);T('xem',r[1].m.length===2,r);r=await call('friend?op=ping','GET',0,t);T('hết báo',!r[1].sp,r);
r=await call('live','POST',{op:'off',off:{},wk:{on:0,p:30,h:[]}},t);T('thường không sửa',r[0]===403,r);r=await call('live','POST',{op:'off',off:{},wk:{on:0,p:30,h:[]}},ad);r=await call('live','GET');T('tắt',r[1].wk.length===0,r[1].wk);
await call('live','POST',{op:'off',off:{},wk:{on:1,p:30,h:['balgor','theron']}},ad);r=await call('live','GET');T('chọn tay',r[1].wk.join()==='balgor'&&r[1].wp===30,r[1].wk);await call('shop','POST',{op:'send',to:'Người Ba',k:'gem',n:20000},ad);await call('daily','POST',{op:'mail'},t3);r=await call('shop','POST',{op:'hero',h:'balgor',v:Math.round(P.partGem('balgor')*.7)*5},t3);T('giá theo phần trăm mới',r[1].save?.own.balgor===1,r);
r=await call('live','POST',{op:'sw',k:'mon',on:0},t);T('thường không tắt',r[0]===403,r);await call('live','POST',{op:'sw',k:'mon',on:0},ad);
for(const q of[{op:'hero',h:'lumen',v:1},{op:'gbuy',id:'m1',v:27},{op:'chest',k:'b'},{op:'part',h:'lumen',p:0},{op:'order',id:'g1',v:10000}]){r=await call('shop','POST',q,t3);T('khóa '+q.op,r[1].e==='monoff',r)}
r=await call('live','POST',{op:'plv'},t3);T('khóa pass',r[1].e==='monoff',r);r=await call('shop','GET',0,t3);T('ẩn gói',r[1].top.length===0&&r[1].shop.length>5,r);
await call('live','POST',{op:'sw',k:'mon',on:1},ad);await call('live','POST',{op:'sw',k:'promo',on:0},ad);r=await call('live','GET');T('tắt khuyến mãi',r[1].mon===1&&r[1].promo===0&&!r[1].wk.length,r[1]);r=await call('shop','POST',{op:'part',h:'balgor',p:0},t);T('giá gốc',r[1].save||r[1].e==='gem',r);await call('live','POST',{op:'sw',k:'promo',on:1},ad);r=await call('live','GET');T('mở lại',r[1].wk.join()==='balgor',r[1].wk);
const C={};for(let k=0;k<40000;k++){const h=P.rollTrial(()=>0);C[h]=(C[h]||0)+1}console.log(Object.entries(C).sort((a,b)=>b[1]-a[1]).map(([h,n])=>h+' '+(n/400).toFixed(2)).join(', '));
console.log(ok,'đúng',bad,'sai');
