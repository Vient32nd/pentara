// Thử toàn bộ backend với kho giả
process.env.PENTARA_FAKE='1';const A='/home/claude/pentara/api/';const M={};for(const n of['auth','save','board','duel','health'])M[n]=await import(A+n+'.js');const {fake}=await import('/home/claude/pentara/lib/io.js');
const call=async(n,m,b,t,h={})=>{const r=await M[n.split('?')[0]][m](new Request('http://localhost:4173/api/'+n,{method:m,headers:{host:'localhost:4173','content-type':'application/json',...(t?{authorization:'Bearer '+t}:{}),...h},body:m==='GET'?undefined:JSON.stringify(b)}));return[r.status,await r.json()]};
let ok=0,bad=0;const T=(n,c,x)=>{if(c)ok++;else{bad++;console.log('SAI',n,JSON.stringify(x)?.slice(0,300))}};
let r=await call('health','GET');T('health',r[0]===200&&r[1].blob&&r[1].cache,r);
r=await call('auth','POST',{mode:'up',name:'Ab',pass:'123456'});T('tên ngắn',r[1].e==='name',r);
r=await call('auth','POST',{mode:'up',name:'<b>x</b>',pass:'123456'});T('tên lạ',r[1].e==='name',r);
r=await call('auth','POST',{mode:'up',name:'Vĩnh Đẹp Trai',pass:'123'});T('mật khẩu ngắn',r[1].e==='pass',r);
r=await call('auth','POST',{mode:'up',name:'  Vĩnh   Đẹp Trai ',pass:'matkhau1',save:{v:1,gold:1e12,own:{rhen:9,'__proto__':1,'x y':2},parts:{vesper:[1,2,-5,'a']},sel:'rhen',tower:3,eq:['claw','<script>'],set:{a:1},evil:{}}});const t1=r[1].token;T('đăng ký',r[0]===200&&t1&&r[1].name==='Vĩnh Đẹp Trai',r);T('làm sạch',r[1].save.gold===5e6&&r[1].save.own.rhen===5&&!('x y'in r[1].save.own)&&r[1].save.parts.vesper.join()==='1,2,0,0,0'&&r[1].save.eq[1]===null&&!r[1].save.evil&&!r[1].save.set,r[1].save);
r=await call('auth','POST',{mode:'up',name:'vĩnh đẹp trai',pass:'khacroi1'});T('trùng tên',r[0]===409&&r[1].e==='taken',r);
r=await call('auth','POST',{mode:'in',name:'VĨNH ĐẸP TRAI',pass:'sai-mat-khau'});T('sai mật khẩu',r[0]===401&&r[1].e==='wrong',r);
r=await call('auth','POST',{mode:'in',name:'Không Có Ai',pass:'sai-mat-khau'});T('tên không có',r[0]===401&&r[1].e==='wrong',r);
r=await call('auth','POST',{mode:'in',name:'VĨNH ĐẸP TRAI',pass:'matkhau1'});const t2=r[1].token;T('đăng nhập',r[0]===200&&t2,r);
r=await call('save','GET',0,t2);T('đọc',r[0]===200&&r[1].save.tower===3&&!JSON.stringify(r[1]).includes('s1$'),r);const v=r[1].v;
r=await call('save','GET',0,t2.slice(0,-2)+'xx');T('thẻ giả',r[0]===401,r);r=await call('save','GET',0,'');T('không thẻ',r[0]===401,r);
r=await call('save','POST',{v,save:{...r,v:1,gold:10,own:{rhen:2,vesper:1},sel:'vesper',tower:5}},t2);T('lưu',r[0]===200&&r[1].v===v+1,r);
r=await call('save','POST',{v,save:{v:1,gold:1,own:{rhen:1}}},t1);T('bản cũ',r[0]===409&&r[1].e==='stale'&&r[1].save.tower===5,r);
r=await call('save','POST',{v:v+1,save:{v:2}},t1);T('save hỏng',r[1].e==='save',r);
r=await call('save','POST',{v:1},t1,{origin:'https://evil.example'});T('trang lạ',r[0]===403,r);
r=await call('board?k=tower','GET');T('bảng tháp',r[1].rows.length===1&&r[1].rows[0].tw===5&&!r[1].rows[0].t,r);
r=await call('duel','POST',{op:'find'},t1);T('tìm đối thủ',r[0]===200&&r[1].foe.n&&r[1].t,r);const tk=r[1].t;
r=await call('duel','POST',{op:'end',t:tk,win:1},t1);T('quá nhanh',r[1].e==='fast',r);
const now=Date.now;Date.now=()=>now()+60e3;r=await call('duel','POST',{op:'end',t:tk,win:1},t1);T('thắng hạng',r[0]===200&&r[1].d>0&&r[1].r.w===1,r);
r=await call('duel','POST',{op:'end',t:tk,win:1},t1);T('dùng lại vé',r[1].e==='used',r);
r=await call('duel','POST',{op:'end',t:t1,win:1},t1);T('vé giả',r[1].e==='ticket',r);
r=await call('board?k=rp','GET');T('bảng hạng',r[1].rows[0]?.w===1,r);
// mất bộ đệm: đọc lại từ kho bền
fake.rc.clear();Date.now=()=>now()+120e3;r=await call('save','GET',0,t1);T('sau khi mất bộ đệm',r[0]===200&&r[1].name,r);
// 200 người, mỗi người 30 lần lưu trong 1 giờ: đếm lượt ghi
fake.blob.clear();fake.rc.clear();fake.puts=0;let base=now()+4e8;const st=[];for(let i=0;i<40;i++){Date.now=()=>base+i*4e6;const q=await call('auth','POST',{mode:'up',name:'Người '+i,pass:'matkhau1'},0,{'x-forwarded-for':'1.1.1.'+i});if(q[0]!==200)console.log(q);st.push({t:q[1].token,v:q[1].v,t0:base+i*4e6})}const p0=fake.puts;
for(const s of st){for(let k=1;k<=20;k++){Date.now=()=>s.t0+k*90e3;const q=await call('save','POST',{v:s.v,save:{v:1,gold:k,own:{rhen:1},sel:'rhen',tower:k%9},end:k===20},s.t);if(q[0]===200)s.v=q[1].v;else console.log(k,q)}}
console.log('40 lượt đăng ký:',p0,'lượt ghi. 40 phiên 30 phút × 20 lần lưu = 800 lần lưu:',fake.puts-p0,'lượt ghi');
Date.now=now;for(let i=0;i<14;i++)r=await call('auth','POST',{mode:'in',name:'Người 1',pass:'saisaisai'});T('chặn dò',r[0]===429,r);
console.log('đúng',ok,'sai',bad);process.exit(0);
