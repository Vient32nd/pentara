/* ============================================================ ĐỒ VẬT 3D: một tờ ảnh dựng sẵn, mỗi ô một món */
const I3='coin,coins1,coins2,coins3,dust,dust2,gift,x,r-core,r-claw,r-glass,r-boot,r-fang,r-rage,r-ward,r-pinion,r-lens,r-cell,i-atk,i-sh,i-en,i-spd,i-tp,i-horn,b-R,b-SR,b-SSR,b-UR,b-EX,h0,h1,h2,h3,h4,h5,h6,h7,k0,k1,k2,k3,k4,k5,k6,k7,k8,bag,map,soul,lock,gear,shop,b-SX'.split(',');
const ic3=(n,s)=>{const i=max(0,I3.indexOf(n));return `<i class="i3" style="--x:${i%8};--y:${floor(i/8)}${s?`;--w:${s}px`:''}"></i>`};
const HALLS={hall:'Thánh Đường Ngũ Ấn',crimson:'Huyết Nguyệt Điện',jade:'Rừng Cổ Ngọc',frost:'Băng Cung',sakura:'Đền Nguyệt Anh',sun:'Thái Dương Điện',void:'Vực Tinh Không'};
