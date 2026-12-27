/* ============================================================ KHO ĐỘNG TÁC: mỗi chiêu một động tác riêng, một tay ra đòn, tay kia giữ thăng bằng
   đoạn: [tên, từ, đến, tốc độ, lật]; điểm chạm rơi vào khoảng 0,13 giây sau khi bấm */
const LEX=(()=>{const L={},R=(n,m,o)=>{L[n+'R']={mo:m,...o};L[n+'L']={mo:m.map(q=>[q[0],q[1],q[2],q[3],q[4]?0:1]),...o}};
  R('thr',[['thr',.20,1.22,1.25]]);                       // ném qua đầu
  R('palm',[['cross',.09,.86,.95]]);                      // đẩy thẳng, vặn hông
  R('jab',[['jab',.10,.74,1]],{});                        // đấm nhanh
  R('hook',[['hook',.06,.47,1.12],['hookx',.02,.60,1]]);  // vung vòng ngang người
  R('claw',[['scr',.42,1.55,1.4]]);                       // cào từ trên xuống
  R('cut',[['swA',.33,1.38,1.32]]);                       // chém chéo
  R('rise',[['rA',.05,.43,1],['rAx',0,.86,1.15]]);        // chém hất từ dưới lên
  R('fall',[['rB',.06,.53,1],['rBx',0,.86,1.15]]);        // bổ xuống
  R('spin',[['rC',.12,1.60,1.42]]);                       // xoay người chém
  R('duo',[['rA',.05,.40,1.15],['rB',.10,.53,1.15],['rBx',0,.80,1.15]]); // hai nhát liền
  R('gnd',[['plant',.42,.92,2.3],['plant',.92,1.22,.9],['plant',2.02,2.62,1.7]]); // chống tay xuống đất
  R('drop',[['land',.02,1.05,1]]);                        // đáp đất, trụ gối
  R('push',[['spE',.20,.53,1.25],['shoot',0,.50,.9]]);    // chĩa tay ra trước
  R('bash',[['shd',.03,.80,1.1]]);                        // hất cẳng tay che ngực
  R('rush',[['sdash',.02,.95,1.25]]);                     // rút chém lao tới
  R('combo',[['hvy',.10,2.05,1.25]]);
  R('ucut',[['rC',.0,1.9,1.05]]);R('uthr',[['thr',0,1.33,.85]]);R('ugnd',[['plant',.15,.95,1.25],['plant',.95,1.55,.75]]);R('ucmb',[['hvy',0,2.0,1.15]]);R('uclaw',[['scr',.05,1.7,1.05]]);R('upush',[['spE',0,.53,.75],['shoot',0,.5,.6]]);
  return L})();
/* bảng động tác theo tướng: chiêu 1, chiêu 2, chiêu 3, tuyệt kỹ, đòn thường (có thể luân phiên) */
const MOA={
 damien:['thrR','roar','gndR','ucmbR',['clawR','clawL']],grace:['thrR','callL','callR','uthrR',['palmL','jabL']],felix:['clawL','spinR','hookL','uclawR',['jabL','palmR']],
 equinox:['thrL','spinL','callL','upushR',['jabL','palmR']],drake:['cutR','callL','riseR','ucutR',['cutR','fallR','riseR']],
 ophaniel:['palmR','bashL','callL','upushL',['palmL','jabL']],elowen:['thrL','spinL','roar','upushL',['jabL','palmR']],arachne:['clawR','callR','gndL','uclawL',['clawL','hookR']],
 nezha:['thrL','rushR','thrR','ucmbR',['cutR','riseR','fallR']],blaise:['gndL','bashL','callL','ugndL',['cutR','riseR','fallR']],wuchang:['hookL','spinL','callL','upushL',['jabL','palmL']],
 varek:['duoR','spinR','clawL','ucmbR',['hookR','hookL','palmR']],ezra:['palmL','sealB','sealB','ugndR',['palmR','palmL','hookR']],jaxon:['hookL','dropR','clawR','ucutL',['jabL','palmR','hookL']],
 brannoc:['thrR','rushR','gndR','uthrR',['cutR','fallR']],wukong:['thrL','dropL','thrR','ucmbR',['cutR','riseR','spinR']],isolde:['thrL','dropR','gndL','upushL',['jabL','palmL']],
 mortimer:['spinR','bashL','callL','ucmbR',['cutR','fallR']],yama:['hookL','bashL','fallR','uclawR',['palmL','jabL']],ethan:['palmL','bashR','hookR','upushL',['jabL','palmR']],
 cerberus:['roar','rushR','roar','uclawR',['clawR','clawL']],aurelius:['palmR','spinR','thrL','upushR',['palmL','palmR']],medusa:['roar','rushR','clawL','uclawR',['clawR','clawL']],
 silas:['pushL','spinR','jabL','uthrL',['jabL','thrL']],torrin:['gndR','rushR','dropR','ucmbR',['fallR','fallL']],scarlett:['gndL','dash','roar','uthrL','castR'],
 dunmore:['thrL','rushR','hookL','uclawR',['cutR','fallR']],vermilia:['clawL','spinL','callR','upushL',['hookL','jabL']],astoria:['fallR','rushR','gndL','ucutR',['cutR','riseR']],
 tobias:['callL','rushR','callR','ucmbR',['jabL','thrR']],odette:['thrR','spinR','thrL','ucmbR',['thrR','thrL']],julian:['thrR','spinL','spinR','ucmbR',['jabR','jabL','thrR']],maren:['bashL','dash','fallR','ucmbR',['jabL','jabL','cutR']],
 celestine:['palmR','spinR','callR','upushL',['palmR','jabL']],gideon:['thrR','thrL','fallR','uthrR',['jabR']],sabine:['gndL','spinR','callR','upushL',['thrL','palmL']],cyrus:['callL','rushR','bashL','uthrL',['jabL','thrL']],
 evangeline:['clawR','spinR','fallL','ucmbR',['clawR','clawL','palmR']],helianthe:['spinL','callR','fallL','ugndR',['palmL','thrL']],theron:['fallR','rushR','callL','ugndR',['cutR','riseR','jabL','fallR']],
 erebus:['clawL','callR','thrL','ugndR',['palmR','clawL']],phaedra:['hookL','callR','spinR','ugndR',['palmR','jabL']],mirelle:['palmL','spinR','hookR','upushL',['jabL','palmL']],cordelia:['gndL','rushR','bashL','uthrL','castR'],
 lucan:['thrR','rushR','comboR','uthrR',['cutR','fallL']],ambrose:['thrL','bashL','clawL','uclawL',['palmL','jabL']],kane:['rushR','roar','gndL','ucutR',['cutR','riseR','fallR']],
 cassian:['thrR','spinR','spinL','ucmbR',['thrR','thrL']],octavia:['cutR','spinR','thrL','upushL',['cutR','riseR']],
 rhen:['palmR','roar','callR','ugndR',['palmL','jabL','hookR']],grumak:['gndR','roar','dropR','uthrR',['fallR','hookL']],thorne:['gndL','bashL','hookL','ugndL',['palmL','jabL']],
 seiran:['rushR','spinR','duoR','ucmbR',['cutR','riseR','fallR']],axiom:['pushL','bashL','roar','ugndL','castR'],ignara:['gndR','rushL','thrR','uclawR',['hookR','palmL']],
 tuyet:['thrR','spinL','callL','ugndR',['hookR','jabL']],umbra:['duoR','dropL','thrL','ucutR',['cutR','fallL','riseR']],vesper:['hookL','spinL','thrL','uthrL',['jabL','hookL']],
 valdemar:['clawL','spinR','gndL','upushL',['cutR','riseR']],voltar:['thrR','rushL','palmL','uthrR',['palmL','jabL']],tamae:['palmL','spinL','hookR','upushL',['jabL','hookR']],
 kairon:['pushL','spinL','callL','upushL',['palmL','jabL']],ozrath:['clawL','bashL','callL','uclawL',['palmL','jabL']],astraea:['palmR','spinL','callR','upushR',['palmL','jabL']],
 cupid:['castR','dash','castR','ult','castR'],arden:['castR','dash','up','ult','castR']};
const SLI={q:0,e:1,r:2,u:3},moAct=(f,s,d)=>{const J=f.J,m=MOA[f.ch.id];if(!J||J.qd||!m)return d;const x=m[SLI[s]];return J.clips[x]?x:d};
const moBas=(f,d)=>{const J=f.J,m=MOA[f.ch.id];if(!J||J.qd||!m)return d;let x=m[4];if(Array.isArray(x)){f.bi=((f.bi??-1)+1)%x.length;x=x[f.bi]}return J.clips[x]?x:d};
/* gắn kho động tác vào bộ clip của từng tướng; vài động tác tự dựng: gọi trời một tay, gầm bung ngực, kết ấn */
function addMoves(C,M,I,id){const ly=C.wide.k[C.wide.k.length-1][1],base=I;for(const n in LEX){const q=LEX[n],p=I.slice();p[42]=.75;p[43]=.8;C[n]={d:moLen(q.mo),k:[[0,p,16,.85]],mo:q.mo}}
  const T=STN[id]||{},stf=T.cls==='staff',wl={wg:[1.05,.9]};
  const callR=M({shR:[-2.72,0,-.20],elR:[-.34,0,0],haR:[-.25,0,0],shL:[.30,0,.42],elL:[-.55,0,0],haL:[-.2,0,0],spine:[-.06,.10,.05],chest:[-.14,.22,.06],head:[-.22,.10,0],hips:[-.03,.16,-.05],hp:[.03,-.02,.02],fL:[0,.12,.15],fR:[0,-.12,-.35],...wl}),
        callL=M({shL:[-2.72,0,.20],elL:[-.34,0,0],haL:[-.25,0,0],shR:stf?[-.35,0,-.42]:[.30,0,-.42],elR:stf?[-1.0,0,0]:[-.55,0,0],spine:[-.06,-.10,-.05],chest:[-.14,-.22,-.06],head:[-.22,-.10,0],hips:[-.03,-.16,.05],hp:[-.03,-.02,.02],fR:[0,.12,-.15],fL:[0,-.12,.35],...wl});
  const dn=(q,s)=>{const a=q.slice(),k=s?9:0;a[k]=-1.35;a[k+2]*=1.6;a[k+3]=-.10;a[18]=.16;a[21]=.12;a[24]=-.02;a[31]-=.05;a[27]=.05;return a};
  C.callR={d:1.05,k:[[0,callR,17,.72],[.42,dn(callR,0),19,.7],[.74,base,9,.95]],nb:1};C.callL={d:1.05,k:[[0,callL,17,.72],[.42,dn(callL,1),19,.7],[.74,base,9,.95]],nb:1};
  const coil=M({shR:[-.75,0,-.10],elR:[-1.75,0,0],shL:[-.75,0,.10],elL:[-1.75,0,0],spine:[.22,0,0],chest:[.20,0,0],head:[.16,0,0],hips:[.12,0,0],hp:[0,-.13,0]}),roar=M({shR:[.30,0,-.62],elR:[-.62,0,0],haR:[.3,0,0],shL:[.30,0,.62],elL:[-.62,0,0],haL:[.3,0,0],spine:[-.10,.06,0],chest:[-.26,.10,0],head:[-.26,-.04,0],hips:[-.04,-.10,0],hp:[0,-.07,.05],fL:[.02,.16,.20],fR:[-.02,-.12,-.35],wg:[1.4,1]});
  if(stf)for(const q of[coil,roar]){q[0]=-.42;q[2]=-.40;q[3]=-1.05}
  C.roar={d:.98,k:[[0,coil,30,.9],[.13,roar,26,.52],[.62,base,8,.95]],nb:1};
  const sb=M({hR:[-.05,1.24,.27],eR:[-1,-.35,0],dR:[.05,.99,.12],nR:[1,0,0],hL:[.05,1.24,.27],eL:[1,-.35,0],dL:[-.05,.99,.12],nL:[-1,0,0],spine:[.04,0,0],chest:[-.05,0,0],head:[.10,0,0],hp:[0,-.03,0],hips:[.02,-.08,0]});C.sealB={d:1.0,k:[[0,sb,20,.8],[.68,base,8,.95]],nb:1};
  C.ult0=C.ult;const u=(MOA[id]||[])[3];if(u&&C[u]&&!T.ku){C.ult={...C[u],k:C[u].k};C.sig=C.ult}
  if(['equinox','arachne','torrin','grumak','astraea','phaedra','isolde','elowen'].includes(id))C.win=id==='grumak'||id==='torrin'?roar:callR}

const MBD={sword:'sword',kat:'low',dag:'low',fist:'box',cast:'cast',fan:'cast',wand:'cast',staff:'staff',gun:'gun',bow:'bow',golem:'heavy'};
const MBS={tobias:'staff',odette:'cast',julian:'sword',maren:'sword',celestine:'castm',gideon:'heavy',sabine:'castm',cyrus:'staff',evangeline:'castm',helianthe:'castm',theron:'heavy',erebus:'castm',damien:'heavy',rhen:'heavy',astoria:'L0',vermilia:'R0',cassian:'sword',ethan:'talk',medusa:'castm',phaedra:'castm',cerberus:'heavy',valdemar:'heavy',astraea:'castm',tamae:'castm',silas:'cast',mirelle:'staff',lucan:'own',torrin:'heavy',yama:'cast'};
