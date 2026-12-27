process.env.PENTARA_FAKE='1';const A='/home/claude/pentara/api/';const M={};for(const n of['auth','save','daily'])M[n]=await import(A+n+'.js');const {fake}=await import('/home/claude/pentara/lib/io.js');
const call=async(n,m,b,t)=>{const r=await M[n][m](new Request('http://localhost:4173/api/'+n,{method:m,headers:{host:'localhost:4173','content-type':'application/json',...(t?{authorization:'Bearer '+t}:{})},body:m==='GET'?undefined:JSON.stringify(b)}));return[r.status,await r.json()]};
let ok=0,bad=0;const T=(n,c,x)=>{if(c)ok++;else{bad++;console.log('SAI',n,JSON.stringify(x)?.slice(0,400))}};const now=Date.now;let off=0;Date.now=()=>now()+off;const D=864e5;
let r=await call('auth','POST',{mode:'up',name:'Admin',pass:'chiemten1'});T('không cho đăng ký tên admin',r[0]===409,r);
r=await call('auth','POST',{mode:'up',name:'Người Thử',pass:'matkhau1'});const t=r[1].token;T('người thường không có cờ',!r[1].a,r);
r=await call('daily','GET',0,'');T('không thẻ',r[0]===401,r);
const seen=[];for(let i=1;i<=16;i++){r=await call('daily','GET',0,t);T('ngày '+i,r[1].day===i&&!r[1].got,r);r=await call('daily','POST',{op:'claim'},t);T('nhận '+i,r[0]===200&&r[1].got===1&&Array.isArray(r[1].gift),r);seen.push(i+':'+(r[1].gift?r[1].gift.map(g=>g.k+(g.id?'/'+g.id:'')+'x'+g.n).join('+'):'?'));if(i===7)T('ngày 7 có Vincent',r[1].save.own.valdemar===1,r[1].save?.own);const q=await call('daily','POST',{op:'claim'},t);T('nhận hai lần bị chặn',q[0]===409&&q[1].e==='claimed',q);off+=D*(i===3?4:1)}
console.log(seen.join('\n'));r=await call('save','GET',0,t);console.log(JSON.stringify(r[1].save));
r=await call('daily','POST',{op:'reset'},t);T('người thường không sửa được',r[0]===403,r);
r=await call('auth','POST',{mode:'in',name:'admin',pass:'saibet123'});T('admin sai mật khẩu',r[0]===401,r);
r=await call('auth','POST',{mode:'in',name:'admin',pass:process.env.AP});const ta=r[1].token;T('admin vào được',r[0]===200&&r[1].a===1&&!JSON.stringify(r).includes('s1$'),r);
r=await call('daily','GET',0,ta);const c=r[1].cfg;c.d[0]=[{k:'gold',n:999}];r=await call('daily','POST',{op:'set',cfg:c},ta);T('admin sửa',r[0]===200&&r[1].cfg.d[0][0].n===999,r);
for(const x of[{k:'gold',n:1e9},{k:'hero',id:'<x>',n:1},{k:'evil',n:1},{k:'gold',n:-5}]){const q=structuredClone(c);q.a[2]=[x];r=await call('daily','POST',{op:'set',cfg:q},ta);T('chặn quà sai',r[1].e==='gift',r)}
fake.rc.clear();r=await call('daily','GET',0,ta);T('cấu hình còn sau khi mất bộ đệm',r[1].cfg.d[0][0].n===999,r);
r=await call('auth','POST',{mode:'pw',old:'sai',pass:'matkhaumoi1'},ta);T('đổi sai cũ',r[1].e==='old',r);r=await call('auth','POST',{mode:'pw',old:process.env.AP,pass:'matkhaumoi1'},ta);T('đổi mật khẩu',r[0]===200,r);const tn=r[1].token;
r=await call('daily','POST',{op:'reset'},ta);T('phiên cũ hết hạn',r[0]===401,r);r=await call('daily','POST',{op:'reset'},tn);T('khôi phục',r[0]===200&&r[1].cfg.d[0][0].n===300,r);
r=await call('auth','POST',{mode:'in',name:'admin',pass:process.env.AP});T('mật khẩu cũ hết dùng',r[0]===401,r);r=await call('auth','POST',{mode:'in',name:'admin',pass:'matkhaumoi1'});T('mật khẩu mới',r[0]===200&&r[1].a===1,r);
console.log('đúng',ok,'sai',bad);
