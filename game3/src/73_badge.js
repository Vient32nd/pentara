/* ============================================================ BỎ HUY HIỆU THĂNG HẠNG: tướng chỉ còn nâng cấp bằng bụi ấn */
/* bản lưu cũ còn mảnh trùng, huy hiệu, hạng tướng thì quy hết ra bụi ấn: một huy hiệu bằng ba mảnh trùng */
let RKG=0;
function noRk(s){if(!s||!s.bdg&&!s.rk)return s;const b=s.bdg||{},r=s.rk||{},C=[1,2,3,4,6,8,12];let n=0;
  for(const k in DUPE){const l=k.toLowerCase();n+=((b['d_'+l]||0)+(b['b_'+l]||0)*3)*DUPE[k]}
  for(const h in r){const c=CID[h];if(c)n+=C.slice(0,r[h]).reduce((a,x)=>a+x,0)*3*DUPE[c.rar==='C'?'R':c.rar==='GX'?'SX':c.rar]}
  const{bdg,rk,...o}=s;o.dust=min(5e5,(s.dust||0)+n);RKG=o.dust-(s.dust||0);return o}
