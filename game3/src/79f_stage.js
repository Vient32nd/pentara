/* ============================================================ MÀN DÁNG NHIỀU GIAI ĐOẠN cho mọi tướng dưới bậc Tối thượng.
   Mỗi màn: mở dáng, bước tới, chuyển mình, xoay, tuyệt đỉnh, kết dáng, thu về. Dáng ghép từ thân + tay phải + tay trái + đầu, đặt tay bằng IK. */
const PSF='odette nell wren ivy ignara tuyet arden maren odile zephyra tamae grace elowen arachne isolde celestine isadora vivienne rowena nadia linnea ottilie astraea scarlett cordelia octavia sabine lucinda eleanora juno nerissa regina vesta ravenna lorelei marisol ilaria ingrid orsolya meli lenore phil leon rosalba tamsin noelle rosalind amara odessa thalia'.split(' ');
{
const PSG={ // khí chất
 0:'octavia isadora regina astraea lucinda odile ilaria',1:'nadia orsolya odessa linnea thalia marisol zephyra tamae',2:'ravenna vivienne lenore arachne juno ignara',3:'cordelia amara eleanora maren scarlett leon nerissa arden',4:'tuyet sabine celestine grace rosalind rowena vesta lorelei ingrid meli rosalba',5:'nell wren ivy odette elowen isolde ottilie phil tamsin noelle',
 10:'valdemar vesper alistair edmund dorian auguste cornelius gideon desmond leopold barnaby',11:'seiran umbra julian drake lucan piers zane jasper kane',12:'magnus caspian ragnar aurelius dunmore varek torrin brannoc bastian rowan hugo voltar barth rhen ophaniel',13:'jaxon ethan orion cassius octavio kai blaise wukong nezha cupid rainer silvan archer',14:'mortimer cyrus thorne tobias ezra wuchang equinox bram hector yama bao quill',15:'damien cassian axiom'},GR_={};for(const k in PSG)for(const i of PSG[k].split(' '))GR_[i]=+k;
const SKIP=/^(grumak|cerberus)$/,ok=id=>{const c=CID[id];return c&&!/^(EX|SX|GX)$/.test(c.rar)&&!SKIP.test(id)};
/* ---- thân ---- */
const m_=(a,b)=>({...a,...b}),B={
 // nữ: dồn trọng tâm một chân, hông và vai ngược chiều nhau
 a:{hp:[-.092,-.030,0],hips:[-.02,.20,-.20],spine:[-.04,-.10,.17],chest:[-.15,-.24,.13],fR:[.075,.0,-.10],fL:[.075,.21,.55],lgL:[0,.55,.35]},
 b:{hp:[.092,-.030,0],hips:[-.02,-.20,.20],spine:[-.04,.10,-.17],chest:[-.15,.24,-.13],fL:[-.075,.0,.10],fR:[-.075,.21,-.55],lgR:[0,.55,.35]},
 A:{hp:[-.115,-.040,0],hips:[-.03,.26,-.25],spine:[-.05,-.12,.21],chest:[-.18,-.30,.16],fR:[.095,.0,-.12],fL:[.100,.25,.62],lgL:[0,.62,.45]},
 B:{hp:[.115,-.040,0],hips:[-.03,-.26,.25],spine:[-.05,.12,-.21],chest:[-.18,.30,-.16],fL:[-.095,.0,.12],fR:[-.100,.25,-.62],lgR:[0,.62,.45]},
 // nghiêng ba phần tư, lưng cong nhẹ, mặt quay lại
 q:{hp:[-.075,-.025,0],hips:[-.04,.95,-.15],spine:[-.07,-.18,.12],chest:[-.20,-.30,.10],fR:[.03,.0,.62],fL:[-.02,.20,1.15],lgL:[0,.50,.10]},
 Q:{hp:[.075,-.025,0],hips:[-.04,-.95,.15],spine:[-.07,.18,-.12],chest:[-.20,.30,-.10],fL:[-.03,.0,-.62],fR:[.02,.20,-1.15],lgR:[0,.50,.10]},
 // hai nhịp bước chéo chân
 w:{hp:[.085,-.035,.01],hips:[-.01,-.42,.17],spine:[-.04,.18,-.13],chest:[-.15,.32,-.09],fL:[-.075,.19,.04],fR:[.035,-.17,-.14],lgR:[0,.62,0]},
 v:{hp:[-.085,-.035,.01],hips:[-.01,.42,-.17],spine:[-.04,-.18,.13],chest:[-.15,-.32,.09],fR:[.075,.19,-.04],fL:[-.035,-.17,.14],lgL:[0,.62,0]},
 // hạ thấp, chân sau duỗi dài
 l:{hp:[.05,-.18,.03],hips:[.0,-.50,.10],spine:[-.08,.18,-.12],chest:[-.22,.30,-.10],fL:[-.01,.30,.10],fR:[-.02,-.30,-.70],lgR:[0,.72,0]},
 // nhón chân, một gối co, ngực mở
 r:{hp:[-.050,.024,0],hips:[-.10,.24,-.12],spine:[-.09,-.08,.11],chest:[-.26,-.16,.09],fR:[.05,.02,-.08],fL:[.0,.02,.35],lgR:[0,.55,0],lgL:[.20,.80,.30]},
 // nhún chào, chân bắt chéo sau
 c:{hp:[.02,-.13,-.02],hips:[.08,-.18,.05],spine:[.10,.06,-.03],chest:[.02,.12,-.03],fL:[-.02,.10,.12],fR:[.12,-.24,-.35],lgR:[0,.78,.10]},
 // quỳ một gối
 k:{hp:[.02,-.42,.02],hips:[.06,-.20,.02],spine:[.04,.08,0],chest:[-.06,.14,0],fL:[.03,.26,.12],fR:[-.03,-.33,-.3],lgR:[0,1.1,0]},
 /* nam: lưng thẳng, vai mở, trọng tâm rơi vào một chân nhưng hông không đẩy */
 m:{hp:[-.036,-.014,0],hips:[0,.18,-.042],spine:[-.01,-.06,.036],chest:[-.12,-.16,.032],fR:[.010,.0,-.18],fL:[.030,.10,.38],lgL:[0,.05,0]},
 n:{hp:[.036,-.014,0],hips:[0,-.18,.042],spine:[-.01,.06,-.036],chest:[-.12,.16,-.032],fL:[-.010,.0,.18],fR:[-.030,.10,-.38],lgR:[0,.05,0]},
 z:{hp:[0,-.045,0],hips:[.02,-.18,0],spine:[.01,.07,0],chest:[-.10,.14,0],fL:[.050,.10,.26],fR:[-.050,-.08,-.50]},
 x:{hp:[.012,-.030,.03],hips:[.03,-.20,.02],spine:[.03,.09,-.01],chest:[-.07,.14,-.01],fL:[-.010,.20,.08],fR:[.0,-.18,-.25],lgR:[0,.48,0]},
 y:{hp:[-.012,-.030,.03],hips:[.03,.20,-.02],spine:[.03,-.09,.01],chest:[-.07,-.14,.01],fR:[.010,.20,-.08],fL:[.0,-.18,.25],lgL:[0,.48,0]},
 L:{hp:[.01,-.17,.05],hips:[.08,-.36,.01],spine:[.08,.14,0],chest:[-.04,.26,0],fL:[.03,.32,.12],fR:[-.04,-.30,-.80],lgR:[0,.56,0]},
 K:{hp:[.02,-.43,.02],hips:[.08,-.16,0],spine:[.12,.06,0],chest:[.04,.10,0],fL:[.04,.26,.14],fR:[-.04,-.34,-.35],lgR:[0,1.1,0]},
 t:{hp:[-.035,-.018,0],hips:[-.01,.72,-.04],spine:[.0,-.14,.02],chest:[-.10,-.20,.02],fR:[.01,.03,.28],fL:[.05,.10,.90],lgL:[0,.10,0]},
 o:{hp:[0,.0,0],hips:[-.03,-.10,0],spine:[-.04,.04,0],chest:[-.20,.08,0],fL:[.0,.07,.20],fR:[-.0,-.06,-.40]}};
/* ---- tay phải (tay cầm vũ khí): [cổ tay, khuỷu, hướng vũ khí, độ nghiêng gậy, gậy nhấc khỏi đất] ---- */
const R={lo:[[-.36,1.00,.12],[-1,.05,-.45],[-.38,-.84,.38],[.02,.08,1]],up:[[-.28,1.28,.28],[-1,-.45,-.15],[-.12,.98,.15],[.03,.06,1]],fa:[[-.12,1.36,.27],[-1,-.6,.05],[.42,.86,.25],[.0,-.14,1]],sh:[[-.31,1.32,.17],[-1,-.55,-.15],[-.34,.50,-.80],[-.10,.20,1]],ou:[[-.57,1.26,.10],[-.6,-.75,-.4],[-.88,.34,.32],[.0,.34,1]],sk:[[-.25,1.87,.05],[-1,0,.1],[-.16,.98,.10],[.0,.12,1],1],cr:[[.10,1.14,.38],[-.9,-.55,.1],[.88,-.12,.45],[.12,-.62,1],1],fr:[[-.16,1.28,.50],[-1,-.6,0],[-.05,.16,.98],[.85,.05,1],1],pl:[[-.18,1.10,.36],[-1,-.2,-.1],[-.02,-.98,.12],[.02,.02,1]],bk:[[-.42,1.12,-.12],[-1,.05,-.4],[-.50,-.35,-.75],[-.25,.30,1]]},
/* ---- tay trái: [cổ tay, khuỷu, hướng ngón, lòng bàn tay, kiểu bàn tay] ---- */
L={hip:[[.20,1.045,.05],[1,.10,-.42],[-.72,-.50,.30],0,'soft'],hair:[[.125,1.55,.07],[1,.42,.05],[-.45,.86,-.15],0,'orchid'],lip:[[.055,1.355,.215],[.75,-.9,.1],[-.40,.90,.10],0,'orchid'],off:[[.37,1.20,.36],[.9,-.65,-.1],[.36,.24,.90],[0,1,0],'soft'],sk:[[.21,1.88,.05],[1,.15,.05],[-.22,.96,.12],0,'orchid'],sd:[[.55,1.25,.10],[.6,-.7,-.4],[.93,.10,.30],[0,-.9,.3],'orchid'],dr:[[.31,.95,.05],[.9,.12,-.45],[.42,-.82,.32],0,'orchid'],he:[[.055,1.225,.205],[1,-.35,0],[-.90,.28,.15],0,'soft'],be:[[.20,1.40,.42],[.9,-.85,0],[.05,.88,.42],0,'orchid'],
 po:[[.25,1.00,.05],[1,.08,-.40],[-.35,-.86,.30],0,'relax'],la:[[.085,1.27,.205],[1,-.35,-.05],[-.70,.60,.20],0,'relax'],ch:[[.05,1.36,.21],[.8,-.95,.1],[-.45,.88,.10],0,'relax'],pt:[[.15,1.33,.52],[1,-.6,0],[-.06,.10,.99],0,'relax'],bh:[[.08,1.02,-.17],[1,.05,-.50],[-.85,-.40,-.10],0,'relax'],fi:[[.33,.97,.12],[1,.02,-.40],[.12,-.88,.42],0,'fist'],fc:[[.09,1.26,.24],[1,-.30,0],[-.88,.40,.15],0,'fist'],sw:[[.11,1.60,.09],[1,.45,.1],[-.35,.86,-.30],0,'relax'],op:[[.50,1.12,.24],[.7,-.55,-.35],[.78,-.05,.60],[0,.8,.5],'relax'],se:[[.05,1.30,.32],[.95,-.6,0],[-.10,.98,.12],0,'seal'],ga:[[.16,1.30,.36],[1,-.65,0],[-.10,.86,.48],0,'fist'],rs:[[.24,1.84,.08],[1,.05,.1],[.0,1,.05],0,'fist']},
H={f:[.05,-.02,0],d:[.13,-.08,.13],e:[.09,.10,-.15],u:[-.13,0,.05],U:[-.20,.04,0],g:[.04,-.42,.15],G:[.04,.42,-.15],s:[.03,-.16,.19],S:[.03,.16,-.15],n:[.16,0,0],c:[-.05,-.08,.02],C:[-.05,.10,-.03]};
/* ---- các màn: [thân, tay phải, tay trái, đầu, giây, độ nhanh, dời sân khấu {z,x,y,w,c}, hiệu ứng] ----
   w là góc xoay người tính bằng vòng, c là độ áp sát của máy quay; P đánh dấu tuyệt đỉnh, E đánh dấu kết dáng */
const T_={
 // Nữ hoàng: đứng yên cho người khác nhìn, rồi mới bước
 0:[['a','lo','hip','d',1.0,7,{}, 'g'],['w','lo','dr','c',.50,9,{z:.14}],['v','lo','dr','C',.50,9,{z:.30},'dust'],['w','bk','dr','c',.55,8,{z:.42}],['q','up','hair','g',1.25,6.5,{z:.40},'up'],['r','sk','sd','u',1.0,8,{z:.24,w:1},'spin'],['l','ou','sk','U',2.5,7.5,{z:.10,w:1,c:1},'P'],['A','sh','hip','s',2.0,7,{z:.16,w:1,c:.4},'E']],
 // Vũ nữ: vòng tay liền mạch, xoay hai lần ngược chiều
 1:[['c','bk','he','n',.95,7,{},'g'],['r','sk','sd','u',.95,8,{y:.04,w:.5},'spin'],['q','ou','sk','G',.85,7.5,{x:-.10,w:1}],['l','cr','sd','s',1.0,9,{x:.10,w:1},'arc'],['v','ou','he','C',.55,9,{w:.5}],['r','up','sk','U',.70,8,{w:0},'spin'],['A','sk','sk','U',2.4,7,{y:.05,c:1},'P'],['q','fa','hair','g',2.0,6.5,{c:.5},'E']],
 // Đêm nhung: quay lưng, ngoái lại, rồi tiến tới
 2:[['Q','bk','hair','G',1.35,6,{w:.36},'g'],['b','lo','hip','c',.80,7,{w:0}],['w','lo','hip','c',.50,9,{z:.16},'dust'],['v','lo','dr','C',.50,9,{z:.32}],['b','up','be','e',1.15,7,{z:.40,c:.5}],['l','cr','hip','s',.95,11,{z:.34},'arc'],['r','sk','he','u',.80,8.5,{z:.2,w:1},'spin'],['B','ou','off','c',2.4,7,{z:.1,w:1,c:1},'P'],['B','lo','lip','e',2.0,6.5,{z:.14,w:1,c:.7},'E']],
 // Nữ tướng: chào, ra lệnh, một nhát dứt khoát
 3:[['a','up','he','n',1.0,8,{},'g'],['w','lo','dr','c',.48,10,{z:.16},'dust'],['a','fr','hip','c',1.0,10,{z:.26}],['l','cr','sd','s',.85,14,{z:.34},'arc'],['q','ou','hip','g',.85,10,{z:.24},'arc2'],['r','sk','he','u',.80,9,{z:.12,w:1},'spin'],['l','sk','hip','U',2.4,8,{w:1,c:1},'P'],['A','sh','hip','c',2.0,7.5,{w:1,c:.35},'E']],
 // Phu nhân: từ tư thế quỳ đứng dậy như nước dâng
 4:[['k','pl','he','n',1.05,6.5,{},'g'],['c','up','off','d',.80,6,{}],['a','up','off','s',1.05,6,{z:.10},'up'],['q','fa','dr','g',1.10,6,{z:.16}],['w','lo','dr','c',.55,8,{z:.24,w:.5}],['r','ou','sk','u',.85,7,{z:.16,w:1},'spin'],['b','sk','off','U',2.5,6.5,{c:1,w:1,y:.03},'P'],['A','up','he','s',2.0,6,{w:1,c:.5},'E']],
 // Trong trẻo: nhẹ chân, xoay váy, ngẩng nhìn trời
 5:[['c','lo','dr','n',.90,8,{},'g'],['r','up','sd','s',.75,9,{y:.10}],['a','lo','he','d',.85,8,{},'dust'],['r','ou','sd','u',.90,8.5,{y:.06,w:1},'spin'],['w','fr','off','c',.80,9,{z:.18,w:1}],['r','sk','sd','S',.75,8.5,{z:.10,y:.12,w:1}],['a','sk','sk','U',2.4,7.5,{w:1,c:1},'P'],['c','up','he','s',2.0,7,{w:1,c:.5},'E']],
 // Quý ông: chỉnh ve áo, bước ba bước, vuốt tóc
 10:[['m','lo','bh','n',.95,7,{},'g'],['n','lo','la','f',.95,8,{}],['x','lo','po','c',.50,9,{z:.14},'dust'],['y','lo','po','C',.50,9,{z:.30}],['m','up','sw','S',1.10,7,{z:.38,c:.4}],['t','ou','op','g',.85,8,{z:.28,w:1},'spin'],['z','ou','op','u',2.4,7.5,{z:.14,w:1,c:1},'P'],['m','sh','po','C',2.0,7,{z:.16,w:1,c:.4},'E']],
 // Kiếm khách: quay lưng, rút, một nhát, thu
 11:[['t','bk','po','g',1.20,6.5,{w:.42},'g'],['n','lo','fi','n',.70,8,{w:0}],['z','fr','bh','f',1.00,10,{z:.12}],['L','cr','op','c',.80,15,{z:.36},'arc'],['L','ou','ga','C',.80,14,{z:.26,x:.08},'arc2'],['t','up','se','g',.80,9,{z:.14,w:1},'spin'],['L','ou','se','c',2.4,8.5,{z:.08,w:1,c:1},'P'],['m','up','bh','n',2.0,6.5,{w:1,c:.4},'E']],
 // Thống lĩnh: quỳ cắm vũ khí, đứng dậy, hiệu lệnh
 12:[['K','pl','fi','n',1.15,7,{},'g'],['z','up','fi','f',.90,7,{},'gnd'],['x','lo','fi','c',.60,8,{z:.16},'dust'],['z','fr','fi','c',1.00,9,{z:.24}],['L','cr','op','c',.85,12,{z:.32},'arc'],['z','sk','fi','U',.85,9,{z:.16},'up'],['z','sk','rs','U',2.4,8,{c:1},'P'],['n','lo','fc','C',2.0,7,{c:.4},'E']],
 // Lãng tử: vác vũ khí, ngoắc tay, xoay người
 13:[['n','sh','po','S',1.00,7,{},'g'],['m','sh','be','C',.95,9,{}],['x','lo','po','c',.48,10,{z:.16},'dust'],['y','ou','op','C',.60,10,{z:.30}],['L','cr','op','c',.80,14,{z:.36},'arc'],['t','sk','po','g',.80,9,{z:.22,w:1},'spin'],['z','ou','sk','u',2.4,8.5,{z:.10,w:1,c:1},'P'],['n','sh','ch','S',2.0,7.5,{z:.14,w:1,c:.5},'E']],
 // Hiền giả: kết ấn, nâng khí, mở vòng tay
 14:[['m','up','se','n',1.15,6.5,{},'g'],['m','up','off','d',1.00,6.5,{},'up'],['x','fr','off','c',.80,7.5,{z:.14}],['t','ou','sd','g',.90,7.5,{z:.18,w:.5},'spin'],['z','cr','sd','c',.85,9,{z:.12,w:1},'arc'],['o','sk','off','u',.85,7.5,{y:.06,w:1}],['o','ou','sd','U',2.5,6.5,{y:.12,w:1,c:1},'P'],['m','lo','bh','C',2.0,6.5,{w:1,c:.4},'E']],
 // Đấu sĩ: thủ thế, tung quyền, hạ tấn
 15:[['z','up','ga','n',.90,9,{},'g'],['L','up','pt','c',.60,16,{z:.20},'dust'],['L','fr','ga','c',.70,16,{z:.32},'arc'],['L','cr','fi','C',.75,14,{z:.28},'arc2'],['K','pl','fi','n',.85,11,{z:.16},'gnd'],['t','ou','fi','g',.80,10,{z:.10,w:1},'spin'],['z','sk','fi','U',2.4,9,{w:1,c:1},'P'],['n','lo','fi','C',2.0,7.5,{w:1,c:.4},'E']]},
 // đứng ở sảnh: ba dáng, chừng tám giây dồn chân đổi dáng một lần
 S_={0:[['a','lo','hip','c'],['q','up','he','g'],['b','lo','dr','e']],1:[['a','fa','hip','s'],['b','lo','hair','e'],['q','ou','dr','g']],2:[['B','lo','hip','e'],['a','sh','lip','s'],['Q','lo','dr','G']],3:[['a','sh','hip','c'],['b','lo','hip','C'],['q','up','dr','g']],4:[['a','up','he','s'],['b','up','dr','e'],['q','up','off','g']],5:[['a','up','he','s'],['b','lo','dr','e'],['a','lo','hip','d']],
  10:[['m','lo','po','C'],['n','up','la','c'],['t','lo','bh','g']],11:[['n','lo','po','c'],['m','sh','bh','C'],['t','lo','fi','g']],12:[['z','up','fi','c'],['n','lo','fi','c'],['m','up','po','C']],13:[['n','sh','po','S'],['m','lo','po','C'],['t','sh','la','g']],14:[['m','up','bh','C'],['n','up','off','c'],['m','up','ch','n']],15:[['z','lo','fi','c'],['n','up','fi','c'],['m','lo','po','C']]},
 NX={0:[0,4,2],1:[1,2,0],2:[2,0,1],3:[3,0,2],4:[4,0,1],5:[5,4,1],10:[10,13,14],11:[11,13,12],12:[12,11,10],13:[13,11,10],14:[14,10,12],15:[15,12,11]},
 grp=id=>GR_[id]??(PSF.includes(id)?4:10),
 pose=(J,s,I)=>{const[b,r,l,h]=s,w=J.nodes.weapon,st=w&&w.N.staff,a=R[r],q=L[l],o={...B[b],hR:a[0],eR:a[1],hL:q[0],eL:q[1],dL:q[2],head:H[h],hs:[w?'fist':q[4],q[4]]};if(q[3])o.nL=q[3];if(st){if(r==='pl'||r==='fa')o.hR=[-.37,r==='pl'?1.08:1.30,.24];o.st=a[3];if(a[4])o.pl=[0]}else o.dR=a[2];if(!w&&r!=='pl')o.hs[0]=PSF.includes(J.id)?'orchid':'relax';o.wg=[.8,.3];return mkP(o,I,J)};
/* tạo clip khi cần, mỗi tướng lệch nhịp và đổi tay phụ một chút để hai tướng cùng khí chất không giống hệt nhau */
const ALT={hip:'dr',he:'off',po:'bh',op:'sd',dr:'hip'},mkT=(J,id,k)=>{const n=CH.findIndex(c=>c.id===id),g=NX[grp(id)][k%3],q=T_[g],I=J.clips.idle,sp=.94+(n*7%5)*.03,K=[],M=[],E=[];let t=0;
  q.forEach((s,i)=>{const d=s[4]/ (i<q.length-2?sp:1),L_=s[2],v=(n+i)%4===3&&ALT[L_]&&i>0&&i<q.length-2?[s[0],s[1],ALT[L_],s[3]]:s,p=pose(J,v,I);K.push([t,p,s[5],s[5]>11?.70:.90]);
   // giữ dáng vẫn thở: ngực nâng, đầu nghiêng rất chậm
   if(d>.9){const h=p.slice();h[18]-=.02;h[21]-=.045;h[22]*=1.08;h[24]-=.03;h[25]*=.72;h[31]-=.006;h.hs=p.hs;h.on=p.on;K.push([t+d*.45,h,3.0,1])}
   M.push([t,s[6]]);if(s[7])E.push([t,s[7],d]);t+=d});
  K.push([t,J.clips.show,6.5,.95]);M.push([t,{w:Math.round(q[q.length-1][6].w||0)}]);t+=.9;J.clips['z'+k]={d:t,k:K};return{M,E,d:t,l:n%2}};
/* đường đi trên sân khấu: nối mượt giữa các mốc */
{const mv0=shMove;shMove=function(J,dt){const f=J.sf;if(!f||!f.pt){return mv0(J,dt)}const o=J.so||(J.so={y:0,x:0,z:0,w:0,c:0}),P=f.pt;let i=0;while(i<P.length-1&&P[i+1][0]<=f.t)i++;const a=i?P[i-1][1]:{},b=P[i][1],d=(P[i+1]?P[i+1][0]:P[i][0]+.9)-P[i][0],u=ease(clamp((f.t-P[i][0])/min(d,1.05))),g=(k)=>lerp(a[k]||0,b[k]||0,u);
  o.y=g('y');o.x=g('x')*f.s;o.z=g('z');o.w=g('w')*TAU*f.s;o.c=lerp(o.c,g('c'),1-Math.exp(-dt*4));J.wrap.position.set(o.x,o.y,o.z);return o}}
{const st=shStart;shStart=function(J,c,big){if(!ok(c.id)||J.qd||!J.clips.idle)return st(J,c,big);const k=J.sk_=((J.sk_??-1)+1)%3,q=(J.zt||(J.zt={}))[k]||(J.zt[k]=mkT(J,c.id,k)),ev=[],T=(t,f)=>{ev.push([t,f]);ev.sort((a,b)=>a[0]-b[0])},E=(SHE[c.id]||'arc star').split(' '),s=q.l?-1:1;
  for(const[t,e,d]of q.E){if(e==='g')shGather(J,c,E,T,t);else if(e==='P')shPeak(J,c,E,T,t-.25);else if(e==='E')T(t+.35,()=>{shFx(J,c,'gnd',0,1);const L=Q.lv>1?12:7;for(let j=0;j<L;j++){const a=j/L*TAU,v=VC(E[1],j%2?c.c:c.c2,.22,1.4),w=V(cos(a)*2.3,sin(a)*2,.3);v.position.set(0,1.25*J.S,0);FX.add(v,.95,(z,dt)=>{v.position.addScaledVector(w,dt*(1-z*.7));fcam(v);v.rotateZ(z*3+j);v.scale.setScalar(max(.01,1-z*z))})}});else if(e==='arc2')T(t+.12,()=>shFx(J,c,'arc',-.8*s,1));else T(t+(e==='arc'?.12:.2),()=>shFx(J,c,e,.7*s,1))}
  play({J},'z'+k);J.sf={t:0,ev,pt:q.M,s};return true}}
/* dáng đứng ở sảnh: đổi dáng chậm rãi khi rảnh */
{const m0=mkClips;mkClips=function(id,J){const C=m0(id,J);if(!CID[id]||!ok(id)||J.qd||id==='arden')return C;J.sw=PSF.includes(id)?.06:.20;const own=!D12[id],P=S_[grp(id)].map(s=>pose(Object.assign(J,{id:J.id??id}),s,C.idle));C.sh_=own?[C.show,P[1],P[2]]:P;C.show=C.sh_[0];C.win=pose(J,T_[NX[grp(id)][0]].find(s=>s[7]==='P'),C.idle);return C}}
{const u0=shUpd;shUpd=function(J,dt){const L=J.clips&&J.clips.sh_;if(L&&!J.sf&&!J.act){J.iT=(J.iT||0)+dt;if(J.iT>8){J.iT=0;J.iN=((J.iN||0)+1)%L.length;J.clips.show=L[J.iN]}}return u0(J,dt)}}
}
