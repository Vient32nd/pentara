from ic13 import *
from ic5 import hand,sun,horsehead
from ic6 import grose,petalp,chainf,RS
from ic7 import ancf,wavef,bellf
from ic8 import bub
from ic9 import sunr
from ic3 import skull
ALB=['#3a2812','#8a6a3c','#d4b888','#f6e8cc','#ffffff','#ffffff'];EBN=['#030205','#0c0910','#1e1824','#403648','#9a8cac','#ffffff'];POR=['#7a5a5c','#c8a4a0','#f0dcd6','#fff8f4','#ffffff','#ffffff'];SND=['#3a2008','#8a5a20','#d0984a','#f0c880','#ffeec0','#ffffff'];LEA=['#0a0c12','#1c222e','#3a4456','#6a788e','#b8c6d8','#ffffff'];AMB=['#5a1e02','#c05a08','#ff9a1e','#ffd060','#fff4c0','#ffffff'];WHG=['#6a5a30','#b8a468','#ece0b4','#fffaec','#ffffff','#ffffff']
FAM=('#fffbe0','#ffd060','#ff7a1a','#5a1402');FGR=('#f4ffe8','#8affb0','#1ab86a','#042a18');FRS=('#fff0f2','#ff8aa0','#e01a44','#2a0210');FSU=('#fffff0','#ffe07a','#ff9a1a','#5a2002')
def arch_(w,h,y0=.0):return [(-w,h),(-w,y0)]+[(-w*cos(a)*1.,y0-w*1.15*sin(a)) for a in np.linspace(.12,PI-.12,16)]+[(w,y0),(w,h)]
# ================================================================ người giữ đèn
def lanf(s,x,y,sc=1.,rot=0,glow=1.,fl=1.):
    A=at((x,y),rot,sc);s.glow(x,y,.95*sc,'#ffb04a',1.1*glow);s.obj(A(ring(0,-.80,.26,.06)),BRS,w=.04*sc,k=1.45,glow=.5,gc='#ffb84a')
    s.obj(A(smooth([(-.40,-.40),(-.44,.10),(-.38,.46),(.38,.46),(.44,.10),(.40,-.40)])),AMB,w=.20*sc,k=1.1,glow=glow,gc='#ffa03a',env=1.,sh=.4)
    c,sn=cos(rot),sin(rot);P=[(0,.34),(.04,.05),(-.03,-.34)];s.fire([(x+(a*c-b*sn)*sc,y+(a*sn+b*c)*sc) for a,b in P],.30*sc,1.4*fl,3,FAM,tur=.25,hot=.7)
    for q in(-.40,-.14,.14,.40):s.obj(A(taper([(q*.86,-.44),(q*1.10,.04),(q*.92,.48)],.05,.05,40,prof=lambda t:np.ones_like(t))),IRN,w=.03*sc,k=1.45,glow=.3,gc='#ffb84a')
    s.obj(A(poly([(-.50,-.38),(-.20,-.64),(.20,-.64),(.50,-.38)])),BRS,w=.09*sc,k=1.4,glow=.5,gc='#ffb84a');s.obj(A(rrect(-.54,-.42,1.08,.09,.03)),IRN,w=.04*sc,k=1.4);s.obj(A(smooth([(-.52,.44),(.52,.44),(.44,.68),(-.44,.68)])),BRS,w=.09*sc,k=1.35,glow=.4,gc='#ffb84a')
def mothf(s,x,y,sc,rot=0,k=1.,mat=None):
    A=at((x,y),rot,sc);M=mat or ['#5a1c02','#b85a10','#f8a03a','#ffd888','#fff8dc','#fff'];s.glow(x,y,.8*sc,'#ff9a3a',.8*k)
    for m in(1,-1):
        s.obj(A(smooth([(m*.05,.02),(m*.34,.12),(m*.62,.42),(m*.50,.74),(m*.26,.62),(m*.08,.30)])),M,w=.07*sc,k=1.05,glow=k,gc='#ff9a3a',sh=.4);s.obj(A(smooth([(m*.05,-.12),(m*.30,-.50),(m*.86,-.76),(m*1.04,-.46),(m*.84,.06),(m*.40,.16),(m*.06,.08)])),M,w=.09*sc,k=1.2,glow=k,gc='#ffb04a',sh=.5)
        s.lines(A(U(line([(m*.10,-.08),(m*.44,-.34),(m*.90,-.52)],.018),line([(m*.10,-.04),(m*.46,-.14),(m*.88,-.20)],.014),line([(m*.10,.10),(m*.32,.32),(m*.46,.60)],.014))),'#fff0c0',1.1,.5);s.obj(A(circ(m*.62,-.36,.12)),['#2a0a02','#6a2208','#c05a18','#ffb04a','#fff','#fff'],w=.05*sc,k=1.2,glow=.9,gc='#ffd08a')
        s.obj(A(taper([(m*.03,-.36),(m*.16,-.66),(m*.36,-.80)],.05,.01,24)),AMB,w=.02,k=1.3)
    s.obj(A(smooth([(0,-.40),(.10,-.24),(.08,.16),(.03,.56),(0,.64),(-.03,.56),(-.08,.16),(-.10,-.24)])),['#2a0e04','#6a3010','#c07a34','#f4c884','#fff','#fff'],w=.08*sc,k=1.3,glow=.5,gc='#ffb04a')
T1=('#ffb450','#ffe6a8')
@ic('tobias_b',*T1)
def _(s):
    s.bg((.3,-.3),rays=.8)
    for i,(x,y,r) in enumerate(((-.52,.52,.13),(-.16,.16,.20),(.38,-.38,.40))):s.fire([(x,y),(x-.30,y+.30),(x-.72,y+.72)],r*1.6,1.,i+2,FAM,tur=.35,hot=.4);orb(s,x,y,r,'#ffb450','#fffbe6',1.2,i)
    s.star(.38,-.38,1.,'#fff8e0',1.6,.2);s.sparks(32,0,0,1.05,'#ffd890',1.8,dirf=2.35)
@ic('tobias_q',*T1)
def _(s):
    s.bg((0,.2),rays=.9);[s.lines(ring(0,.72,r,.03,0,TAU,.28),'#ffb450',k,.7) for r,k in((.96,1.),(.70,1.5))];s.fire([(-.6,.80),(-.55,.4),(-.72,.0)],.4,.9,3,FAM,tur=.45);s.fire([(.6,.80),(.55,.42),(.70,.02)],.4,.9,6,FAM,tur=.45);lanf(s,.02,-.02,.98,.22,1.1);s.sparks(34,0,.2,1.05,'#ffd890',1.8)
@ic('tobias_e',*T1)
def _(s):
    s.bg((0,0),rays=.8);[s.ribbon([(-1.05,.80+o),(-.35,.30+o*.6),(.50,-.42)],w,c0='#fffbe6',c1='#ffa03a',c2='#4a1602',k=1.,seed=i,tp=(.7,.1)) for i,(o,w) in enumerate(((0,.34),(-.34,.10),(.26,.10)))];lanf(s,-.56,.44,.50,-.2,.7);mothf(s,.44,-.36,.62,.35,1.1);s.sparks(34,0,0,1.05,'#ffd890',1.8)
@ic('tobias_r',*T1)
def _(s):
    s.bg((0,0),rays=.9);s.slash(0,0,.92,-2.6,1.4,.20,c0='#fff4d0',c1='#ffa03a',c2='#3a1002',k=.9,seed=3,back=.7);mothf(s,.0,.02,.72,.0,1.3)
    for x,y,k,r in((-.66,-.58,.27,-.5),(.68,-.60,.25,.5),(-.72,.52,.24,-.9),(.70,.56,.28,.8)):mothf(s,x,y,k,r,1.)
    s.sparks(30,0,0,1.05,'#ffe0a0',1.7)
@ic('tobias_u',*T1)
def _(s):
    s.bg((0,0),rays=1.6);magic(s,0,0,1.,8,3,'#ffb450',.8);n=7
    for i in range(n):a=-PI/2+i*TAU/n;lanf(s,cos(a)*.70,sin(a)*.70,.31,0,.7,.8)
    lanf(s,0,.02,.70,0,1.3);s.star(0,.05,1.1,'#fff8e0',1.3,.0);s.sparks(44,0,0,1.1,'#ffe0a0',1.9)
# ================================================================ dược sư nửa đêm
def vialf(s,x,y,sc,rot=0,c='#5af0a0',kind=0,glow=1.):
    A=at((x,y),rot,sc);G=ramp(c);s.glow(x,y+.1*sc,.75*sc,c,.9*glow);body=[circ(0,.22,.46),poly([(0,-.34),(.52,.62),(-.52,.62)]),smooth([(-.26,-.28),(.26,-.28),(.30,.60),(.16,.70),(-.16,.70),(-.30,.60)])][kind];s.obj(A(U(body,rrect(-.13,-.60,.26,.50,.05))),['#1a2a34','#4a6a78','#9cc4cc','#e4faff','#fff','#fff'],w=.10*sc,k=.9,glow=.4*glow,gc=c,a=.75,env=1.,sh=.6)
    liq=[lambda f:(f.new_path(),f.arc(0,.22,.38,-.12,PI+.12),f.close_path(),f.fill()),poly([(-.22,.14),(.22,.14),(.42,.54),(-.42,.54)]),smooth([(-.21,.02),(.21,.02),(.23,.56),(.12,.62),(-.12,.62),(-.23,.56)])][kind];s.obj(A(liq),G,w=.12*sc,k=1.25,glow=1.2*glow,gc=c,nzk=.35,sh=0);s.obj(A(rrect(-.16,-.66,.32,.10,.03)),'silver',w=.03,k=1.4);s.obj(A(rrect(-.10,-.84,.20,.22,.04)),['#2a1408','#6a3c1a','#a87442','#dcb07a','#fff0d0','#fff'],w=.04*sc,k=1.2);s.flat(A(taper([(-.27,.02),(-.33,.24),(-.24,.46)] if kind==0 else [(-.12,-.2),(-.15,.1),(-.16,.3)],.05,.02,20)),'#ffffff',1.2,.7)
O_=('#5af0a0','#c08aff')
@ic('odette_b',*O_)
def _(s):
    s.bg((.2,-.2),rays=.8);s.ribbon([(-1.1,1.0),(-.5,.46),(.2,-.2)],.40,c0='#f0fff4',c1='#3ad88a',c2='#04301a',k=1.,seed=3,tp=(.8,.1));vialf(s,.20,-.20,.80,.75,'#5af0a0',2,1.1);[s.cryst(x,y,r,.24,.09,ramp('#8affc0'),glow=.7,seed=i) for i,(x,y,r) in enumerate(((.78,.10,1.4),(.10,-.84,-.2),(.80,-.62,.8)))];s.sparks(32,.1,-.1,1.05,'#a8ffd0',1.8)
@ic('odette_q',*O_)
def _(s):
    s.bg((0,.3),rays=.7);s.obj(smooth([(-1.05,.72),(-.60,.50),(0,.44),(.62,.50),(1.05,.74),(.60,.98),(0,1.04),(-.60,.98)]),['#042a10','#0e6a30','#2ad870','#a0ffc0','#f0fff4','#fff'],w=.18,k=1.1,glow=1.3,gc='#3af08a',nzk=.35);s.fire([(-.5,.62),(-.58,.2),(-.46,-.3)],.36,.8,3,FGR,tur=.5);s.fire([(.52,.62),(.60,.15),(.48,-.35)],.36,.8,6,FGR,tur=.5);vialf(s,0,-.10,.92,-.30,'#5af0a0',0,1.1);[bub(s,x,y,r,'#8affb8') for x,y,r in((-.62,.62,.13),(.44,.74,.16),(.74,.56,.09),(-.20,.82,.10))];s.sparks(30,0,.2,1.05,'#a8ffd0',1.7,dirf=-PI/2)
@ic('odette_e',*O_)
def _(s):
    s.bg((0,0),rays=1.);[s.arc(0,.05,r,a,a+3.6,w,c0='#f8f0ff',c1=c,c2='#1a0640',seed=i) for i,(r,a,w,c) in enumerate(((.92,.4,.16,'#c08aff'),(.74,2.6,.12,'#5af0a0')))];vialf(s,0,.04,.92,.10,'#b86aff',1,1.2);[s.ribbon([(x,1.05),(x*1.1,.3),(x*.9,-.7)],.06,c0='#fff',c1='#c08aff',c2='#1a0640',k=.9,seed=i,tp=(.4,.5)) for i,x in enumerate((-.86,.86))];s.star(-.14,-.10,.5,'#fff',1.4,.2);s.sparks(32,0,0,1.05,'#e0c0ff',1.8,dirf=-PI/2)
@ic('odette_r',*O_)
def _(s):
    s.bg((0,.2),rays=.6,c='#3a1a6a')
    for i,(P,w) in enumerate((([(-.20,.80),(-.72,.30),(-.62,-.42),(-.20,-1.05)],.62),([(.20,.80),(.74,.28),(.62,-.44),(.24,-1.08)],.62),([(0,.70),(-.10,.0),(.08,-.60),(0,-1.15)],.80))):s.fire(P,w,1.,i+3,('#f4e4ff','#b070f0','#6a2ab0','#160430'),tur=.55,hot=.1,tp=(.1,.6))
    skull(s,0,-.10,.58,['#2a1440','#6a4a90','#b89ad8','#ecdcff','#fff','#fff'],'#8affb0',1.,'#c08aff');vialf(s,0,.70,.40,1.4,'#b86aff',0,.8);s.sparks(30,0,0,1.05,'#e0c0ff',1.7)
@ic('odette_u',*O_)
def _(s):
    s.bg((0,0),rays=1.6);magic(s,0,0,1.,5,2,'#8affb0',.8);C=('#ff5a5a','#ffc83a','#5af0a0','#5ab8ff','#c06aff')
    for i,c in enumerate(C):a=-PI/2+i*TAU/5;x,y=cos(a)*.66,sin(a)*.66;s.ribbon([(x,y),(x*.5+y*.2,y*.5-x*.2),(0,0)],.16,c0='#fff',c1=c,c2='#0a0a1a',k=1.,seed=i,tp=(.2,.2));vialf(s,x*1.05,y*1.05,.42,a+PI/2,c,i%3,.9)
    s.glow(0,0,.5,'#fff',1.6);s.star(0,0,1.0,'#fff',2.,.2,6);s.sparks(46,0,0,1.1,'#e8ffe8',1.9)
# ================================================================ kiếm sĩ hoa hồng
def rapf(s,x,y,rot,sc=1.,glow=.9,L=1.75):
    A=at((x,y),rot,sc);s.obj(A(taper([(0,0),(0,-L)],.085,.012,40)),'silver',w=None,prof='chisel',k=1.8,glow=glow,gc='#ff6a88',env=.9);s.obj(A(rrect(-.035,.02,.07,.40,.03)),EBN,w=.03,k=1.4);s.obj(A(circ(0,.45,.065)),'gold',w=.04,k=1.45)
    s.obj(A(smooth([(-.26,.05),(-.20,-.09),(0,-.15),(.20,-.09),(.26,.05),(0,.10)])),'gold',w=.09*sc,k=1.4,glow=.5,gc='#ffb84a',env=.95);s.obj(A(taper([(.22,.03),(.30,.24),(.03,.42)],.05,.03,30,prof=lambda t:np.ones_like(t))),'gold',w=.03,k=1.45);s.obj(A(taper([(-.36,-.02),(0,.03),(.36,-.02)],.05,.05,30,prof=lambda t:np.ones_like(t))),'gold',w=.03,k=1.45)
J1=('#ff4a6a','#ffd0d8')
@ic('julian_b',*J1)
def _(s):
    s.bg((.3,-.3),rays=.8)
    for i,(o,a) in enumerate(((-.36,-.10),(.36,.10),(0,0))):s.ribbon([(-1.05+o,1.05+o),(-.2+o*.8,.2+o*.8),(.78+o*.35,-.78+o*.35)],.13 if o else .20,c0='#fff',c1='#ff4a6a',c2='#2a0210',k=1.,seed=i,tp=(.8,.05));
    rapf(s,-.36,.36,PI/4,1.,1.1);s.star(.80,-.80,.8,'#fff',1.8,.0);s.sparks(32,.2,-.2,1.05,'#ffb8c8',1.8,dirf=-PI/4)
@ic('julian_q',*J1)
def _(s):
    s.bg((.2,0),rays=.9);[s.slash(.35+i*.0,0,.95-.22*i,-1.1,1.1,.20,c0='#fff0f4',c1='#ff4a6a',c2='#2a0210',k=1.,seed=i,flip=0) for i in range(3)];s.ribbon([(-1.1,.0),(-.2,.0),(.9,.0)],.26,c0='#fff',c1='#ff6a88',c2='#3a0414',k=1.1,seed=5,tp=(.8,.05));rapf(s,-.46,.0,PI/2,1.0,1.1);grose(s,-.60,.0,.30,.2,RS,.7,2,True);s.star(1.0,.0,.9,'#fff',1.8,.2);s.sparks(34,.2,0,1.05,'#ffb8c8',1.9,dirf=0)
@ic('julian_e',*J1)
def _(s):
    s.bg((0,0),rays=.8);[s.slash(0,0,R,a,a+4.2,w,c0='#fff4f6',c1=c,c2='#2a0210',k=1.,seed=i,back=.7) for i,(R,a,w,c) in enumerate(((.96,.3,.26,'#ff4a6a'),(.62,3.2,.20,'#ffb0c0')))]
    for i in range(11):a=i*TAU/11+.3;r=.52+.32*(i%3)/2;s.obj(T(petalp(.36,.25),cos(a)*r,sin(a)*r,a*1.6),RS,w=.06,k=1.2,glow=.5,gc='#ff5a78',sh=.5)
    grose(s,0,0,.36,.3,RS,.8,3,False);s.sparks(30,0,0,1.05,'#ffc8d4',1.7)
@ic('julian_r',*J1)
def _(s):
    s.bg((0,0),rays=.9);tornado(s,0,-1.0,1.0,.92,.22,'#ff4a6a',8,3,1.)
    for i in range(12):a=i*2.4;y=-.85+i*.15;w=.86-.55*(y+1)/2;s.obj(T(petalp(.32,.22),cos(a)*w,y,a),RS,w=.05,k=1.25,glow=.5,gc='#ff5a78',sh=.5)
    grose(s,0,-.12,.44,.2,RS,1.,4,True);s.sparks(32,0,0,1.05,'#ffc8d4',1.8)
@ic('julian_u',*J1)
def _(s):
    s.bg((0,0),rays=1.6);[s.ribbon([(-cos(a)*1.15,-sin(a)*1.15),(0,0),(cos(a)*1.15,sin(a)*1.15)],.09,c0='#fff',c1='#ff4a6a',c2='#2a0210',k=1.,seed=i,tp=(.5,.5)) for i,a in enumerate(np.linspace(0,PI,6)[:-1]+.2)]
    for i in range(6):a=i*TAU/6+.5;grose(s,cos(a)*.74,sin(a)*.74,.22,a,RS,.5,i,False)
    grose(s,0,.02,.62,.3,RS,1.1,5,True);rapf(s,-.30,.62,.42,.94,1.1);s.star(.30,-.80,.9,'#fff',1.8,.1);s.sparks(44,0,0,1.1,'#ffd0da',1.9)
# ================================================================ nữ hoàng hải tặc
def canf(s,x,y,sc,rot=0,glow=.8,fire=True):
    A=at((x,y),rot,sc)
    if fire:c,sn=cos(rot),sin(rot);s.fire([(x+.66*c*sc,y+.66*sn*sc),(x+1.05*c*sc,y+1.05*sn*sc),(x+1.5*c*sc,y+1.5*sn*sc)],.62*sc,1.2,5,FAM,tur=.45,hot=.6)
    s.obj(A(smooth([(-.78,-.20),(-.66,-.30),(-.20,-.26),(.52,-.18),(.70,-.24),(.72,.24),(.52,.18),(-.20,.26),(-.66,.30),(-.78,.20)])),LEA,w=.20*sc,k=1.35,glow=glow*.4,gc='#3ad8d0',env=.95)
    for q,h in((-.56,.32),(-.12,.28),(.34,.23),(.66,.27)):s.obj(A(rrect(q-.05,-h,.10,h*2,.03)),BRS,w=.04*sc,k=1.45,glow=.4,gc='#ffb84a')
    s.obj(A(circ(-.88,0,.11)),BRS,w=.06*sc,k=1.45);s.obj(A(circ(.74,0,.20,.36,1.)),['#020304','#06080c','#10141c','#2a3240','#8a9ab0','#fff'],w=.04,k=1.)
def cutf(s,x,y,rot,sc=1.,glow=.9):
    A=at((x,y),rot,sc);s.obj(A(poly([(-.09,0),(-.13,-.50),(-.04,-1.00),(.26,-1.42),(.24,-1.0),(.13,-.50),(.09,0)])),'silver',w=None,prof='chisel',k=1.7,glow=glow,gc='#3ad8d0',env=.9);s.obj(A(rrect(-.05,.02,.10,.36,.04)),['#1a0a04','#4a2410','#8a4c24','#c88a50','#ffdcb0','#fff'],w=.04,k=1.3);s.obj(A(taper([(.18,-.02),(.30,.20),(.04,.42)],.08,.05,30,prof=lambda t:np.ones_like(t))),BRS,w=.04,k=1.45,glow=.5,gc='#ffb84a');s.obj(A(rrect(-.22,-.05,.44,.09,.04)),BRS,w=.04,k=1.45)
def cball(s,x,y,r):s.obj(circ(x,y,r),LEA,w=r,dome=.8,k=1.4,glow=.5,gc='#3ad8d0',env=1.,sh=.6)
M_=('#3ad8d0','#ffb060')
@ic('maren_b',*M_)
def _(s):
    s.bg((0,0),rays=.8);s.slash(-.05,.05,.96,-2.8,.4,.32,c0='#f0fffe',c1='#3ad8d0',c2='#04242a',k=1.05,seed=3);cutf(s,-.34,.52,.62,1.02,1.);s.fire([(.46,.40),(.74,.18),(1.05,-.05)],.34,1.1,5,FAM,tur=.4,hot=.6);cball(s,.44,.42,.17);s.star(.58,-.60,.7,'#eafffe',1.6,.2);s.sparks(32,0,0,1.05,'#a8fff6',1.8)
@ic('maren_q',*M_)
def _(s):
    s.bg((-.2,.1),rays=1.);canf(s,-.28,.30,.86,-.42,1.);[cball(s,x,y,r) for x,y,r in((.62,-.24,.15),(.84,-.66,.12),(.40,-.62,.13))];[s.ribbon([(x-.42,y+.30),(x-.2,y+.14),(x,y)],r*1.3,c0='#fff0d0',c1='#ff8a2a',c2='#3a1002',k=.9,seed=i,tp=(.8,.1)) for i,(x,y,r) in enumerate(((.62,-.24,.10),(.84,-.66,.08),(.40,-.62,.08)))];s.sparks(34,.3,-.2,1.05,'#ffd8a0',1.9)
@ic('maren_e',*M_)
def _(s):
    s.bg((.2,-.2),rays=.9);[s.ribbon([(-1.1+o,.9),(-.3+o*.8,.5),(.4+o*.4,-.3)],w,c0='#f0fffe',c1='#3ad8d0',c2='#04242a',k=.9,seed=i,tp=(.8,.1)) for i,(o,w) in enumerate(((0,.28),(.46,.10),(-.30,.08)))];chainf(s,[(-1.05,.85),(-.45,.55),(.0,.10),(.34,-.26)],1.1,12,.3);A=at((.42,-.40),.78,.86)
    for a in(0,2.094,-2.094):s.obj(A(T(taper([(0,.05),(0,-.40),(.10,-.66),(.34,-.64),(.40,-.42)],.13,.01,50),0,0,a)),LEA,w=None,prof='chisel',k=1.6,glow=.8,gc='#3ad8d0',env=.95)
    s.obj(A(circ(0,0,.15)),BRS,w=.06,k=1.45,glow=.6,gc='#ffb84a');s.star(.80,-.80,.7,'#eafffe',1.6,.2);s.sparks(32,.1,-.1,1.05,'#a8fff6',1.8)
@ic('maren_r',*M_)
def _(s):
    s.bg((0,.4),rays=.9);[s.slash(0,.70,R,i*1.3,i*1.3+4.4,.15,ell=.30,c0='#f0fffe',c1='#3ad8d0',c2='#04242a',k=1.,seed=i,back=.7) for i,R in enumerate((1.0,.72,.44))];ancf(s,.0,-.10,.10,.98,1.2);[s.ribbon([(x,-1.1),(x*.9,-.4),(x*.8,.3)],.06,c0='#fff',c1='#3ad8d0',c2='#04242a',k=.8,seed=i+4,tp=(.8,.2)) for i,x in enumerate((-.66,.68))];s.sparks(34,0,.5,1.05,'#a8fff6',1.9,dirf=-PI/2)
@ic('maren_u',*M_)
def _(s):
    s.bg((0,-.1),rays=1.4,c='#0a3a44');wavef(s,.02,.06,1.04,1,3,1.1);ancf(s,.10,-.24,-.18,.74,1.2);canf(s,-.66,.66,.46,-.6,.8);canf(s,.70,.70,.44,PI+.6,.8);s.star(.10,-.60,.7,'#eafffe',1.5,.2);s.sparks(42,0,0,1.1,'#c8fffa',1.9)
# ================================================================ danh ca thủy tinh
SG=('#5ab8ff','#ff7ac0','#ffd45a','#8a7aff','#5ae0c0','#ff9a6a')
def panef(s,x,y,w,h,rot=0,sc=1.,seed=0,glow=.8):
    """ô kính màu nhà thờ: vòm nhọn, chì viền, sáu mảnh màu"""
    A=at((x,y),rot,sc);P=arch_(w,h,-h*.30);cut_=[[(-w,h),(0,h),(0,h*.28),(-w,h*.05)],[(w,h),(0,h),(0,h*.28),(w,h*.05)],[(-w,h*.05),(0,h*.28),(0,-h*.34),(-w,-h*.30)],[(w,h*.05),(0,h*.28),(0,-h*.34),(w,-h*.30)],[(-w,-h*.30),(0,-h*.34),(0,-h*.30-w*1.2),(-w*.72,-h*.30-w*.80)],[(w,-h*.30),(0,-h*.34),(0,-h*.30-w*1.2),(w*.72,-h*.30-w*.80)]];m0=mk(A(poly(P)))
    for i,p in enumerate(cut_):s.obj(mk(A(poly(p)))*m0,ramp(SG[(i*2+seed)%6]),w=.05*sc,k=1.05,glow=glow*.6,gc=SG[(i*2+seed)%6],env=1.1,sh=.2,nzk=.25)
    s.obj(A(U(line([(0,h),(0,-h*.30-w*1.1)],.045*w/.4,False),line([(-w,h*.05),(0,h*.28),(w,h*.05)],.045*w/.4,False),line([(-w,-h*.30),(0,-h*.34),(w,-h*.30)],.045*w/.4,False),lambda c:(c.set_line_width(.075*w/.4),c.new_path(),[(c.line_to if i else c.move_to)(*q) for i,q in enumerate(P)],c.close_path(),c.stroke()))),LEA,w=.03*sc,k=1.5,glow=glow*.3,gc='#a8e0ff',sh=.5);s.obj(A(circ(0,h*.02,.13*w/.4)),'silver',w=.03,k=1.4,glow=glow,gc='#fff')
def notef(s,x,y,sc,rot=0,c='#a8e0ff',db=False):
    A=at((x,y),rot,sc);M=ramp(c);s.glow(x,y,.6*sc,c,.8)
    if db:s.obj(A(U(T(circ(0,0,.20,1.25,.86),-.42,.52,-.35),T(circ(0,0,.20,1.25,.86),.34,.36,-.35),rrect(-.26,-.56,.075,1.06,.02),rrect(.50,-.72,.075,1.06,.02),poly([(-.26,-.56),(.575,-.72),(.575,-.48),(-.26,-.32)]))),M,w=.08*sc,k=1.4,glow=1.1,gc=c,env=1.1)
    else:s.obj(A(U(T(circ(0,0,.22,1.25,.86),-.12,.50,-.35),rrect(.06,-.66,.075,1.14,.02),smooth([(.06,-.70),(.28,-.44),(.46,-.20),(.36,.10),(.32,-.16),(.12,-.36)]))),M,w=.08*sc,k=1.4,glow=1.1,gc=c,env=1.1)
C_=('#a8e0ff','#ffc8ec')
@ic('celestine_b',*C_)
def _(s):
    s.bg((.2,-.2),rays=.8);[s.arc(-.5,.5,r,-1.5,-.05,.09,c0='#fff',c1=c,c2='#14204a',seed=i) for i,(r,c) in enumerate(((.62,'#a8e0ff'),(.92,'#ffc8ec'),(1.22,'#a8e0ff')))];notef(s,.12,-.10,.98,.15,'#a8e0ff',False);notef(s,-.56,.52,.42,-.2,'#ffa8dc',False);s.star(.52,-.62,.7,'#fff',1.7,.2);s.sparks(30,0,0,1.05,'#e0f4ff',1.7)
@ic('celestine_q',*C_)
def _(s):
    s.bg((0,0),rays=1.1)
    for i,(r,c) in enumerate(((.96,'#7ac8ff'),(.70,'#ffa8dc'),(.44,'#ffffff'))):s.lines(ring(0,0,r,.05),c,1.1+.3*i,.8);s.lines(ring(0,0,r-.08,.014),'#fff',.9,.3)
    [s.bolt((cos(a)*.3,sin(a)*.3),(cos(a)*1.05,sin(a)*1.05),'#d8f0ff',.9,.10,.016,2,i) for i,a in enumerate(np.linspace(0,TAU,7)[:-1]+.3)];notef(s,0,.02,.66,0,'#c8ecff',True);s.star(0,0,.9,'#fff',1.2,.2);s.sparks(34,0,0,1.05,'#fff0fa',1.8)
@ic('celestine_e',*C_)
def _(s):
    s.bg((0,0),rays=.9);s.obj(circ(0,0,.30),ramp('#c8ecff'),w=.3,dome=.8,k=1.,glow=1.4,gc='#a8e0ff')
    for i in range(6):a=i*TAU/6;panef(s,sin(a)*.62,-cos(a)*.62,.20,.34,a,.92,i,.8)
    s.star(0,0,.9,'#fff',1.8,.2);s.lines(ring(0,0,1.0,.02),'#a8e0ff',1.,.7);s.sparks(30,0,0,1.05,'#fff0fa',1.7)
@ic('celestine_r',*C_)
def _(s):
    s.bg((0,.3),rays=.8)
    for i,(x,y,L) in enumerate(((-.70,-.30,.62),(-.36,.10,.86),(.02,-.10,1.05),(.40,.16,.82),(.74,-.26,.60),(-.56,.70,.44),(.22,.74,.46),(.66,.70,.40))):c=SG[i%6];s.ribbon([(x+.16,y-L-.2),(x+.08,y-L*.5),(x,y)],.07,c0='#fff',c1=c,c2='#14204a',k=.8,seed=i,tp=(.8,.1));s.cryst(x,y-.06*L,PI-.14,L*.72,L*.24,ramp(c),tip=.6,seed=i,glow=.7)
    s.lines(ring(0,.94,.92,.03,0,TAU,.14),'#a8e0ff',1.3,.7);s.sparks(34,0,.3,1.05,'#fff0fa',1.8,dirf=PI/2)
@ic('celestine_u',*C_)
def _(s):
    s.bg((0,-.1),rays=1.7)
    for x,k,r in((-.80,.86,-.10),(.80,.86,.10),(-.42,1.02,-.05),(.42,1.02,.05)):panef(s,x,.18,.30,.66,r,k,int(x*5)+4,.8)
    panef(s,0,.12,.42,.86,0,1.04,2,1.2);s.star(0,-.02,1.1,'#fff',1.9,.0);[s.cryst(x,y,r,.26,.10,ramp(c),glow=.7,seed=i) for i,(x,y,r,c) in enumerate(((-.84,-.74,-.7,'#ff7ac0'),(.86,-.76,.8,'#ffd45a'),(-.62,.92,-2.4,'#5ab8ff'),(.66,.92,2.3,'#8a7aff')))];s.sparks(44,0,0,1.1,'#ffffff',1.8)
# ================================================================ nhà trừ tà
def crossf(s,x,y,rot=0,sc=1.,glow=.9,mat='silver',c='#ff4a3a'):
    A=at((x,y),rot,sc);B=[(-.09,-.22),(-.13,-.62),(0,-.86),(.13,-.62),(.09,-.22),(.44,-.27),(.62,-.14),(.44,-.01),(.09,-.06),(.12,.62),(0,.92),(-.12,.62),(-.09,-.06),(-.44,-.01),(-.62,-.14),(-.44,-.27)];s.obj(A(poly(B)),mat,w=None,prof='chisel',k=1.75,glow=glow,gc=c,env=.95);s.obj(A(ring(0,-.14,.27,.045)),'gold',w=.03,k=1.45,glow=.4,gc='#ffb84a');s.obj(A(T(diamond(.12),0,-.14)),ramp(c),w=None,prof='chisel',k=1.6,glow=1.3,gc=c)
def revf(s,x,y,rot,sc=1.,glow=.8,flip=1):
    A=lambda f:T(f,x,y,rot,sc,flip,1);s.obj(A(smooth([(-.52,-.02),(-.34,-.04),(-.30,.18),(-.42,.62),(-.62,.78),(-.80,.70),(-.70,.40),(-.60,.12)])),['#1a0a06','#4a2014','#8a4428','#c88454','#ffe0c0','#fff'],w=.10*sc,k=1.25);s.obj(A(rrect(-.10,-.24,1.06,.17,.03)),'silver',w=.06*sc,k=1.6,glow=glow,gc='#ff6a5a',env=.95);s.obj(A(rrect(-.06,-.06,.78,.08,.03)),'silver',w=.03*sc,k=1.5);s.obj(A(poly([(-.62,-.22),(-.10,-.28),(-.06,.10),(-.40,.14),(-.60,.06)])),'silver',w=.06*sc,k=1.5,env=.95);s.obj(A(rrect(-.40,-.26,.36,.34,.09)),LEA,w=.09*sc,k=1.6,glow=.4,gc='#ff6a5a',bump=s.groove(A(U(line([(-.40,-.13),(-.04,-.13)],.03),line([(-.40,-.01),(-.04,-.01)],.03))),1.6));s.obj(A(ring(-.18,.18,.13,.035)),'gold',w=.03,k=1.4);s.obj(A(rrect(.90,-.30,.05,.08,.02)),'gold',w=.02,k=1.4);s.obj(A(T(poly([(-.02,-.09),(.02,-.09),(.02,-.03),(.07,-.03),(.07,.01),(.02,.01),(.02,.10),(-.02,.10),(-.02,.01),(-.07,.01),(-.07,-.03),(-.02,-.03)]),.42,-.155,PI/2)),'gold',w=.02,k=1.4)
def coff(s,x,y,sc,rot=0,glow=1.):
    A=at((x,y),rot,sc);O=[(-.26,-.92),(.26,-.92),(.52,-.44),(.30,.92),(-.30,.92),(-.52,-.44)];s.obj(A(poly(O)),EBN,w=.16*sc,k=1.35,glow=glow*.7,gc='#ff4a3a',env=.9);s.obj(A(lambda c:(c.set_line_width(.06),c.new_path(),[(c.line_to if i else c.move_to)(a*.90,b*.93) for i,(a,b) in enumerate(O)],c.close_path(),c.stroke())),'silver',w=.03*sc,k=1.5,glow=.5,gc='#ff8a7a');crossf(s,x+.05*sc*sin(rot),y-.02*sc,rot,.62*sc,1.)
G_=('#ff4a3a','#c8d4ff')
@ic('gideon_b',*G_)
def _(s):
    s.bg((.4,-.2),rays=.9);s.fire([(.52,-.22),(.80,-.32),(1.15,-.46)],.42,1.2,4,('#fffdf0','#ffd0b0','#ff4a3a','#3a0604'),tur=.4,hot=.6);revf(s,-.20,.20,-.32,1.0,1.);s.star(.72,-.32,.9,'#fff',1.8,.2);s.sparks(34,.5,-.2,1.05,'#ffd8d0',1.9,dirf=-.3)
@ic('gideon_q',*G_)
def _(s):
    s.bg((.2,-.2),rays=.9);[s.ribbon([(-1.1+o,1.05+o),(-.4+o*.8,.4+o*.8),(.4+o*.4,-.4+o*.4)],w,c0='#fff',c1=c,c2='#1a0a14',k=1.,seed=i,tp=(.8,.05)) for i,(o,w,c) in enumerate(((0,.42,'#ff4a3a'),(.26,.09,'#c8d4ff'),(-.26,.09,'#c8d4ff')))];crossf(s,.20,-.20,PI/4,.92,1.3);s.star(.76,-.76,.8,'#fff',1.8,.0);s.sparks(34,.1,-.1,1.05,'#ffd8d0',1.9,dirf=-PI/4)
@ic('gideon_e',*G_)
def _(s):
    s.bg((0,0),rays=.8);[s.slash(0,0,.94-.0*i,i*PI+.2,i*PI+2.4,.18,c0='#fff',c1='#ff4a3a',c2='#2a0404',k=.9,seed=i,back=.7) for i in range(2)]
    chainf(s,[(-1.05,.92),(-.46,.72),(.18,.60),(.44,.16),(-.06,-.12),(-.34,-.46),(.10,-.66),(.52,-.56)],1.15,24,.5);crossf(s,.66,-.46,.9,.52,1.2);s.sparks(32,0,0,1.05,'#ffe0dc',1.7)
@ic('gideon_r',*G_)
def _(s):
    s.bg((0,.3),rays=1.);magic(s,0,.78,.90,6,2,'#ff4a3a',.9,.28);[s.ribbon([(x,-1.1),(x,-.4),(x*.96,.5)],.12,c0='#fff',c1='#ff4a3a',c2='#2a0404',k=1.,seed=i,tp=(.7,.1)) for i,x in enumerate((-.66,.66))];coff(s,0,-.06,.92,.06,1.2);s.star(.02,-.18,.7,'#fff',1.4,.0);s.sparks(34,0,.6,1.05,'#ffd8d0',1.9,dirf=-PI/2)
@ic('gideon_u',*G_)
def _(s):
    s.bg((0,-.2),rays=1.7);s.ribbon([(0,-1.15),(0,-.2),(0,.95)],.62,c0='#ffffff',c1='#ff8a7a',c2='#4a0a08',k=1.,seed=3,tp=(.05,.1));magic(s,0,.80,.92,7,2,'#ff4a3a',.9,.26);[crossf(s,x,y,r,k,.8) for x,y,r,k in((-.78,.46,-.16,.44),(.78,.46,.16,.44),(-.46,.66,-.08,.40),(.46,.66,.08,.40))];bellf(s,0,-.16,.80,0,1.3);s.star(0,-.70,.7,'#fff',1.7,.0);s.sparks(44,0,0,1.1,'#ffe8e4',1.9)
# ================================================================ nữ pharaoh
def pyrf(s,x,y,sc,glow=.9):
    A=at((x,y),0,sc);s.obj(A(poly([(0,-.92),(.24,.66),(-1.0,.62)])),SND,w=.05*sc,k=1.35,glow=glow*.4,gc='#ffcc4a',bump=s.groove(A(U(*[line([(-1.0+i*.17,.62-i*.27),(.24-i*.042,.66-i*.275)],.018,False) for i in range(6)])),1.3));s.obj(A(poly([(0,-.92),(1.0,.60),(.24,.66)])),['#1a0c04','#4a2a0c','#8a5a22','#c08a44','#ffe0a0','#fff'],w=.05*sc,k=1.,bump=s.groove(A(U(*[line([(.24-i*.042,.66-i*.275),(1.0-i*.175,.60-i*.265)],.018,False) for i in range(6)])),1.3));s.obj(A(poly([(0,-.96),(.09,-.40),(-.36,-.42)])),'gold',w=None,prof='chisel',k=1.7,glow=glow,gc='#ffd45a');s.obj(A(poly([(0,-.96),(.36,-.42),(.09,-.40)])),'gold',w=None,prof='chisel',k=1.2,glow=glow*.5,gc='#ffd45a')
def rahe(s,x,y,sc,c='#2ad0e0',glow=1.):
    A=at((x,y),0,sc);eye(s,x,y-.05*sc,.62*sc,'#ffb42a',0,.60,0,'gold',glow=glow);s.obj(A(taper([(-.86,-.42),(-.40,-.66),(.20,-.66),(.88,-.36)],.13,.05,50)),'gold',w=.05*sc,k=1.45,glow=glow*.6,gc='#ffcc4a');s.obj(A(taper([(.40,-.14),(.76,-.02),(1.04,.02)],.12,.03,30)),'gold',w=.05*sc,k=1.45);s.obj(A(taper([(-.16,.32),(-.20,.60),(-.10,.90)],.14,.04,30)),'gold',w=.05*sc,k=1.45,glow=.4,gc='#ffcc4a');s.obj(A(taper([(.14,.32),(.30,.66),(.62,.84),(.88,.66),(.80,.44),(.62,.52)],.11,.05,60)),'gold',w=.05*sc,k=1.45,glow=.4,gc='#ffcc4a')
FSD=('#fff8dc','#ffd070','#c8803a','#3a1c08');S_=('#ffcc4a','#2ad0e0')
@ic('sabine_b',*S_)
def _(s):
    s.bg((.3,-.3),rays=.9);s.ribbon([(-1.1,1.1),(-.3,.3),(.36,-.36)],.34,c0='#fffbe6',c1='#ffb02a',c2='#4a2402',k=1.1,seed=3,tp=(.8,.02));sunr(s,.36,-.36,.40,18,.07,1.2,1) if 0 else sun(s,.36,-.36,.42,12,1.,True,1.3);s.star(.36,-.36,.9,'#fffbe0',1.4,.2);s.sparks(32,0,0,1.05,'#ffe8a0',1.8,dirf=2.35)
@ic('sabine_q',*S_)
def _(s):
    s.bg((0,.1),rays=.6,c='#7a4a14')
    for i,R in enumerate((1.02,.80,.58,.38,.20)):s.slash(0,.10,R,i*1.2,i*1.2+4.9,.21-.02*i,ell=.62,c0='#fff4d0',c1='#e0a850',c2='#4a2408',k=1.,seed=i,back=.75)
    s.obj(circ(0,.10,.15,1.,.62),['#0a0402','#1a0c04','#2a1608','#4a2a10','#8a5a2a','#fff'],w=.08,k=.7);hand(s,0,.06,.44,.05,SND,.7);s.sparks(30,0,.1,1.05,'#ffe0a0',1.6)
@ic('sabine_e',*S_)
def _(s):
    s.bg((0,0),rays=.8,c='#7a4a14');tornado(s,0,-1.02,1.0,.98,.20,'#e8b050',9,4,1.2,.16);[s.obj(T(diamond(.10),x,y,r),'gold',w=None,prof='chisel',k=1.6,glow=.9,gc='#ffcc4a') for x,y,r in((-.72,-.40,.4),(.66,-.10,-.5),(-.38,.40,.9),(.40,.66,.2))];sun(s,.02,-.36,.26,10,1.,True,1.);s.sparks(36,0,0,1.05,'#ffe8b0',1.8)
@ic('sabine_r',*S_)
def _(s):
    s.bg((0,-.1),rays=1.2);[s.fire([(x,.9),(x*1.1,.5),(x*1.25,.05)],.44,.9,i+3,FSD,tur=.5) for i,x in enumerate((-.72,.72))];pyrf(s,0,.10,.98,1.2);s.ribbon([(0,-1.15),(0,-.95),(0,-.72)],.12,c0='#fff',c1='#ffd45a',c2='#4a2402',k=1.1,seed=2);s.star(0,-.82,.9,'#fffbe0',2.,.0);[s.fire([(x,1.12),(x*1.05,.94),(x*1.2,.72)],.46,.9,i+8,FSD,tur=.5) for i,x in enumerate((-.7,-.25,.25,.7))];s.sparks(32,0,.4,1.05,'#ffe8a0',1.8,dirf=-PI/2)
@ic('sabine_u',*S_)
def _(s):
    s.bg((0,-.1),rays=1.8);s.obj(circ(0,-.06,.90),AMB,w=.3,dome=.5,k=.9,glow=1.4,gc='#ffb02a',nzk=.4);s.lines(ring(0,-.06,.94,.03),'#fff0b0',1.5,.8);rahe(s,-.02,-.02,.86,'#ffb42a',1.3);[s.obj(poly([(x-.09,1.1),(x+.09,1.1),(x+.06,.30),(x,.16),(x-.06,.30)]),SND,w=.05,k=1.4,glow=.6,gc='#ffcc4a') for x in(-.90,.90)];s.sparks(44,0,0,1.1,'#fff0b0',1.9)
# ================================================================ đại kiện tướng
def base_(w=.46,y=.86):return U(rrect(-w,y-.16,2*w,.16,.05),rrect(-w*.82,y-.29,1.64*w,.13,.05))
def chs(s,x,y,sc,k='pawn',mat=ALB,rot=0,glow=.8,gc='#fff0c8'):
    A=at((x,y),rot,sc);B=[(-.34,.60),(-.17,.20),(-.13,-.10),(.13,-.10),(.17,.20),(.34,.60)];O=lambda f,**q:s.obj(A(f),mat,**{**dict(w=.13*sc,k=1.3,glow=glow,gc=gc,env=.95,dome=.25),**q})
    if k=='pawn':O(smooth(B));O(rrect(-.24,-.18,.48,.10,.04),w=.05);O(circ(0,-.42,.26),dome=.7)
    if k=='rook':O(poly([(-.34,.60),(-.24,.10),(-.24,-.30),(.24,-.30),(.24,.10),(.34,.60)]));O(poly([(-.38,-.30),(-.38,-.74),(-.22,-.74),(-.22,-.60),(-.08,-.60),(-.08,-.74),(.08,-.74),(.08,-.60),(.22,-.60),(.22,-.74),(.38,-.74),(.38,-.30)]),w=.07,dome=0);O(rrect(-.30,-.32,.60,.08,.03),w=.04)
    if k=='bishop':O(smooth(B));O(rrect(-.24,-.18,.48,.09,.04),w=.05);O(cut(smooth([(0,-.92),(.22,-.56),(.20,-.28),(0,-.18),(-.20,-.28),(-.22,-.56)]),poly([(.02,-.50),(.30,-.78),(.34,-.70),(.07,-.44)])),dome=.5);O(circ(0,-.95,.07),w=.04)
    if k in('queen','king'):
        O(smooth([(-.36,.60),(-.17,.10),(-.14,-.30),(.14,-.30),(.17,.10),(.36,.60)]));O(rrect(-.26,-.36,.52,.09,.04),w=.05)
        if k=='queen':O(poly([(-.22,-.36),(-.36,-.80),(-.20,-.66),(-.12,-.92),(0,-.70),(.12,-.92),(.20,-.66),(.36,-.80),(.22,-.36)]),w=.09,dome=.2);[O(circ(a,b,.05),w=.03,dome=.6) for a,b in((-.36,-.84),(-.12,-.96),(.12,-.96),(.36,-.84))]
        else:O(poly([(-.20,-.36),(-.30,-.72),(.30,-.72),(.20,-.36)]),w=.09);O(U(rrect(-.045,-1.10,.09,.40,.02),rrect(-.15,-1.0,.30,.09,.02)),w=.04)
    if k=='knight':O(smooth([(-.32,.62),(-.26,.20),(-.10,-.06),(-.28,-.02),(-.44,.08),(-.52,-.06),(-.36,-.34),(-.16,-.62),(-.04,-.84),(.06,-.66),(.26,-.48),(.36,-.10),(.30,.30),(.34,.62)]),dome=.35,bump=s.groove(A(U(line([(.02,-.56),(.18,-.20),(.14,.30)],.028),line([(.12,-.52),(.27,-.16),(.23,.30)],.024),line([(-.40,-.02),(-.30,-.06)],.02))),1.7));s.flat(A(circ(-.15,-.40,.040)),'#2a1c10',1.,1.);s.flat(A(circ(-.16,-.41,.016)),'#ffffff',1.6,1.)
    O(base_(),w=.07,dome=0);s.lines(A(line([(-.44,.86),(.44,.86)],.012,False)),'#fff6d8',1.,.4)
def brd(s,y=.66,k=1.):
    for i in range(-5,5):
        for j in range(4):
            f=lambda a,b:(a*(.17+.10*b)*1.0,y-.10+b*b*.028+b*.09);p=[f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)];s.flat(poly(p),'#f4e6c0' if (i+j)%2 else '#141018',k,.92)
Y_=('#d8a24a','#fff0d0')
@ic('cyrus_b',*Y_)
def _(s):
    s.bg((.2,-.2),rays=.9);[s.ribbon([(-1.1+o,1.0+o),(-.4+o*.8,.42+o*.7),(.2+o*.3,-.1+o*.2)],w,c0='#fff',c1='#e8c880',c2='#2a1c08',k=1.,seed=i,tp=(.8,.05)) for i,(o,w) in enumerate(((0,.44),(.30,.10),(-.30,.10)))];chs(s,.16,-.10,.92,'pawn',ALB,.52,1.);s.star(.52,-.66,.7,'#fff',1.6,.2);s.sparks(32,.1,-.1,1.05,'#fff0d0',1.8,dirf=2.35)
@ic('cyrus_q',*Y_)
def _(s):
    s.bg((0,0),rays=1.);s.ribbon([(-.95,.95),(-.95,-.40),(-.80,-.86),(.0,-.92),(.40,-.60)],.20,c0='#fff',c1='#e8c880',c2='#2a1c08',k=1.,seed=3,tp=(.4,.1));chs(s,.14,.04,1.06,'knight',ALB,-.08,1.1);s.star(-.10,-.40,.5,'#fff',1.4,.2);s.sparks(32,0,0,1.05,'#fff0d0',1.7)
@ic('cyrus_e',*Y_)
def _(s):
    s.bg((0,0),rays=.9);[s.slash(0,0,.95,a,a+2.3,.20,c0='#fff',c1='#e8c880',c2='#2a1c08',k=1.,seed=i,back=.7) for i,a in enumerate((-2.7,.45))];chs(s,-.38,.14,.76,'rook',EBN,-.06,.9);chs(s,.40,.08,.78,'king',ALB,.06,1.);s.sparks(30,0,0,1.05,'#fff0d0',1.7)
@ic('cyrus_r',*Y_)
def _(s):
    s.bg((.1,0),rays=1.);[s.ribbon([(-1.15,y),(-.4,y*.9),(.5,y*.7)],w,c0='#fff',c1='#e8c880',c2='#2a1c08',k=1.,seed=i,tp=(.8,.1)) for i,(y,w) in enumerate(((-.62,.14),(-.1,.30),(.42,.18),(.80,.10)))];chs(s,.22,-.02,1.10,'rook',ALB,.16,1.1);[s.obj(poly([(x,y),(x+.12,y-.08),(x+.18,y+.06),(x+.05,y+.13)]),ALB,w=.04,k=1.2) for x,y in((.76,.70),(.62,.90),(.88,.40),(-.10,.94))];s.star(.52,-.70,.6,'#fff',1.5,.2);s.sparks(34,.2,.1,1.05,'#fff0d0',1.8,dirf=0)
@ic('cyrus_u',*Y_)
def _(s):
    s.bg((0,-.1),rays=1.7);brd(s,.62,1.);[chs(s,x,y,k,q,m,0,.7) for x,y,k,q,m in((-.76,.14,.52,'knight',EBN),(.76,.14,.52,'bishop',EBN),(-.44,.24,.60,'rook',EBN),(.46,.24,.62,'queen',EBN))];s.ribbon([(0,-1.15),(0,-.5),(0,.5)],.44,c0='#fff',c1='#f4e0a8',c2='#3a2a0a',k=.8,seed=3,tp=(.05,.1));chs(s,0,.08,1.0,'king',WHG,0,1.4,'#ffe6a8');s.star(0,-.86,.9,'#fff',2.,.0);s.sparks(42,0,0,1.1,'#fff6e0',1.9)
# ================================================================ nữ hoàng con rối
def dollm(s,x,y,sc,rot=0,glow=.8):
    A=at((x,y),rot,sc);s.obj(A(smooth([(0,-.80),(.46,-.62),(.62,-.16),(.50,.36),(.22,.74),(0,.84),(-.22,.74),(-.50,.36),(-.62,-.16),(-.46,-.62)])),POR,w=.30*sc,k=1.05,glow=glow,gc='#ff3a62',dome=.4,sh=.6)
    for m in(1,-1):s.obj(A(smooth([(m*.10,-.10),(m*.28,-.24),(m*.48,-.14),(m*.42,.02),(m*.24,.04)])),['#200008','#50040e','#a00c28','#ff3a62','#ffc0cc','#fff'],w=.04*sc,k=1.2,glow=1.2,gc='#ff3a62',sh=.3);s.lines(A(line([(m*.08,-.12),(m*.28,-.28),(m*.54,-.16)],.028)),'#30040c',.6,.0);s.flat(A(taper([(m*.30,.08),(m*.31,.30),(m*.28,.52)],.045,.01,20)),'#c0143a',1.,.9);s.lines(A(line([(m*.17,.40),(m*.19,.80)],.018)),'#5a2028',.5,0)
    s.flat(A(smooth([(-.12,.46),(0,.42),(.12,.46),(.05,.55),(-.05,.55)])),'#c0143a',1.1,1.);s.flat(A(U(line([(.10,-.78),(.20,-.58),(.12,-.44),(.26,-.30)],.018,False),line([(.20,-.58),(.36,-.54)],.013,False))),'#4a1a20',1.,.85)
def strf(s,P,c='#ff3a62',k=1.5):[s.lines(line([a,b],.014,False),c,k,.6) for a,b in P]
def ctrl(s,x,y,sc,rot=0):
    A=at((x,y),rot,sc);s.obj(A(rrect(-.80,-.07,1.60,.14,.05)),EBN,w=.05*sc,k=1.4,glow=.5,gc='#ff3a62');s.obj(A(rrect(-.07,-.34,.14,.68,.05)),EBN,w=.05*sc,k=1.4,glow=.5,gc='#ff3a62');[s.obj(A(circ(a,b,.085)),'gold',w=.05*sc,k=1.45,glow=.5,gc='#ffb84a') for a,b in((-.80,0),(.80,0),(0,-.36),(0,.36))];s.obj(A(T(diamond(.13),0,0)),ramp('#ff3a62'),w=None,prof='chisel',k=1.6,glow=1.3,gc='#ff3a62')
def needf(s,x,y,rot,sc=1.,glow=1.):
    A=at((x,y),rot,sc);s.obj(A(cut(taper([(0,.86),(0,.62),(0,-1.0)],.11,.01,50),rrect(-.018,.56,.036,.20,.018))),'silver',w=None,prof='chisel',k=1.8,glow=glow,gc='#ff5a78',env=.95)
V_=('#ff3a62','#ffd0da')
@ic('evangeline_b',*V_)
def _(s):
    s.bg((.2,-.2),rays=.8);[needf(s,x,y,PI/4+r,k,1.) for x,y,r,k in((-.30,-.26,-.16,.78),(.30,.34,.16,.78))];s.ribbon([(-1.1,.6),(-.5,1.0),(-.1,.3),(-.56,.56)],.05,c0='#fff',c1='#ff3a62',c2='#3a0410',k=1.,seed=3) if 0 else None;needf(s,.06,-.06,PI/4,1.10,1.2);s.obj(taper([(-.52,.52),(-.92,.66),(-.70,1.0),(-.26,.80),(.06,1.02),(.46,.86)],.045,.03,70,prof=lambda t:np.ones_like(t)),ramp('#ff3a62'),w=.02,k=1.3,glow=1.2,gc='#ff3a62');s.star(.78,-.78,.9,'#fff',1.8,.0);s.sparks(30,.1,-.1,1.05,'#ffc0cc',1.8,dirf=-PI/4)
@ic('evangeline_q',*V_)
def _(s):
    s.bg((0,0),rays=.9);strf(s,[((-1.05,-.9),(.3,.3)),((-1.05,-.2),(.3,.25)),((1.05,-.95),(-.2,.3)),((1.05,.0),(-.2,.3)),((0,-1.1),(.05,.2))],'#ff3a62',1.7)
    for i,(R,y) in enumerate(((.50,-.18),(.56,.10),(.50,.38))):s.obj(ring(0,y,R,.045,0,TAU,.34),ramp('#ff3a62'),w=.03,k=1.4,glow=1.1,gc='#ff3a62')
    hand(s,0,.24,.86,.0,POR,.8);s.obj(ring(.0,.62,.30,.05,0,TAU,.36),ramp('#ff3a62'),w=.03,k=1.4,glow=1.1,gc='#ff3a62');s.sparks(30,0,0,1.05,'#ffc0cc',1.7)
@ic('evangeline_e',*V_)
def _(s):
    s.bg((0,0),rays=.7);s.fire([(-.40,1.0),(-.80,.40),(-.62,-.40),(-.30,-1.1)],.70,.9,4,('#ffd0da','#ff3a62','#8a0c28','#1a0208'),tur=.5);dollm(s,-.40,.04,.70,-.14,.4);dollm(s,.34,.0,.92,.10,1.1);strf(s,[((.34,-1.1),(.34,-.72)),((.0,-1.1),(-.1,-.5)),((.72,-1.1),(.80,-.4))],'#ff3a62',1.5);s.sparks(30,0,0,1.05,'#ffc0cc',1.7)
@ic('evangeline_r',*V_)
def _(s):
    s.bg((0,.3),rays=1.);strf(s,[((x,-1.1),(x*.8,-.4)) for x in(-.5,-.2,.1,.4)],'#ff3a62',1.5);[s.lines(ring(0,.86,r,.03,0,TAU,.20),'#ff3a62',k,.7) for r,k in((.94,1.2),(.62,1.6))];hand(s,0,-.18,1.04,PI,POR,1.1);[s.obj(circ(x,y,.055),'gold',w=.03,k=1.4) for x,y in((-.16,.36),(.08,.40),(.26,.26))];s.star(0,.80,.8,'#fff',1.7,.0);s.sparks(34,0,.7,1.05,'#ffc0cc',1.9,dirf=-PI/2)
@ic('evangeline_u',*V_)
def _(s):
    s.bg((0,0),rays=1.5)
    for m in(1,-1):
        for i in range(4):x0=m*(1.12-i*.17);s.obj(taper([(m*(.95-i*.10),-1.1),(x0,-.2),(m*(1.10-i*.10),1.1)],.22,.22,40,prof=lambda t:np.ones_like(t)),['#1a0006','#5a0614','#b01232','#f03a5a','#ffa0b0','#fff'],w=.09,k=1.2,sh=.6)
    strf(s,[((-.50,-.62),(-.40,.0)),((.50,-.62),(.40,.0)),((-.24,-.62),(-.20,-.2)),((.24,-.62),(.20,-.2))],'#ff5a78',1.7);ctrl(s,0,-.70,.66,.05);dollm(s,0,.20,.80,0,1.3);s.star(0,.20,.6,'#fff',.7,.2);s.sparks(42,0,0,1.1,'#ffd0da',1.8)
# ================================================================ nữ hoàng ngàn mặt trời
def swh(s,x,y,r,rot=0,ry=1.,glow=1.2):
    """vành nhật luân: vòng vàng trắng, lưỡi quanh viền"""
    s.glow(x,y,r*1.3,'#ffb02a',1.);n=12
    for i in range(n):a=rot+i*TAU/n;s.obj(lambda c,a=a:(c.save(),c.translate(x,y),c.scale(1,ry),c.rotate(a),poly([(-.17*r,-.80*r),(.05*r,-1.30*r),(.20*r,-.80*r)])(c),c.restore()),WHG,w=None,prof='chisel',k=1.75,glow=glow*.5,gc='#ffc040',sh=.4)
    s.obj(ring(x,y,r*.80,r*.17,0,TAU,ry),'gold',w=r*.08,k=1.5,glow=glow,gc='#ffc040',env=.95);s.lines(ring(x,y,r*.80,r*.03,0,TAU,ry),'#fffbe0',1.5,.6);s.lines(ring(x,y,r*.62,r*.03,0,TAU,ry),'#ffd060',1.2,.6)
def smol(s,x,y,r,k=1.,sd=0):
    s.glow(x,y,r*2.,'#ffa020',.9*k);s.obj(circ(x,y,r),AMB,w=r,dome=.7,k=1.3*k,glow=1.5,gc='#ffb02a',nzk=.5,sh=0);s.lines(ring(x,y,r*1.03,r*.10),'#fff4c0',1.5,.8)
H_=('#ffc040','#fff4c8')
@ic('helianthe_b',*H_)
def _(s):
    s.bg((.4,-.4),rays=1.);[s.ribbon([(-1.1+o,1.1+o*.6),(-.2+o*.8,.2+o*.6),(.62+o*.2,-.62+o*.2)],w,c0='#fffef0',c1='#ffb02a',c2='#4a2002',k=1.1,seed=i,tp=(.8,.02)) for i,(o,w) in enumerate(((0,.40),(.38,.12),(-.38,.12)))];s.obj(T(spearhead(1.05,.42),.22,-.22,PI/4),WHG,w=None,prof='chisel',k=1.8,glow=1.4,gc='#ffc040');s.star(.76,-.76,1.,'#fffbe0',2.,.0);s.sparks(34,.2,-.2,1.05,'#ffe8a0',1.9,dirf=-PI/4)
@ic('helianthe_q',*H_)
def _(s):
    s.bg((0,0),rays=1.);s.slash(0,0,1.02,-2.9,.6,.30,c0='#fffef0',c1='#ffb02a',c2='#4a2002',k=1.1,seed=3);s.slash(0,0,1.02,.3,3.6,.30,c0='#fffef0',c1='#ff8a1a',c2='#4a1802',k=.9,seed=6);swh(s,0,0,.62,.2,1.,1.4);s.star(0,0,.6,'#fffbe0',1.4,.2);s.sparks(34,0,0,1.05,'#ffe8a0',1.8)
@ic('helianthe_e',*H_)
def _(s):
    s.bg((.3,-.1),rays=1.);[s.ribbon([(-1.15,.5+o),(-.35,.36+o*.7),(.10,-.20+o*.5),(.52,-.30+o*.2)],w,c0='#fffef0',c1=c,c2='#4a2002',k=1.1,seed=i,tp=(.7,.05)) for i,(o,w,c) in enumerate(((-.10,.30,'#ffb02a'),(.28,.22,'#ff8a1a'),(-.46,.12,'#ffe08a')))];wing(s,.30,-.02,.74,1,WHG,7,(.10,1.6),.24,.8,'#ffc040',.3);smol(s,.44,-.20,.24,1.,2);s.star(.44,-.20,1.,'#fffbe0',1.8,.2);s.sparks(36,0,0,1.05,'#ffe8a0',1.8,dirf=PI)
@ic('helianthe_r',*H_)
def _(s):
    s.bg((0,-.1),rays=1.2);s.fire([(.10,-.10),(.40,-.62),(.62,-1.15)],.95,.8,3,FSU,tur=.45,hot=.1);smol(s,0,.06,.46,.8,3);[s.fire([(x,1.0),(x*1.05,.72),(x*1.1,.40)],.36,1.,i+5,FSU,tur=.5) for i,x in enumerate((-.80,-.40,.40,.80))];s.lines(ring(0,.92,.96,.04,0,TAU,.16),'#ffd060',1.6,.8);s.star(-.10,-.04,.6,'#fffbe0',1.0,.2);s.sparks(36,0,.3,1.05,'#ffe8a0',1.9,dirf=-PI/2)
@ic('helianthe_u',*H_)
def _(s):
    s.bg((0,0),rays=2.)
    for i in range(9):a=i*TAU/9+.2;smol(s,cos(a)*.84,sin(a)*.84,.10+.03*(i%3),1.,i)
    s.glow(0,0,.9,'#ffb02a',1.6);swh(s,0,0,.66,.0,1.,1.4);s.obj(circ(0,0,.42),['#020103','#070408','#120a10','#241418','#5a3020','#ffd0a0'],w=.30,dome=.5,k=.8,env=.2,sh=0);s.lines(ring(0,0,.43,.035),'#fff4c8',2.4,1.2);s.star(.30,-.30,1.1,'#ffffff',2.2,.0);s.sparks(46,0,0,1.1,'#fff0c0',2.)
# ================================================================ ngũ nguyên thần
PEN=('#ff5a2a','#3a9aff','#22d08a','#ffc83a','#a06aff')
def gen_(s,x,y,rot,sc=1.,glow=1.2):
    """đại kiếm Genesis: lưỡi trắng vàng, năm ngọc ấn dọc sống"""
    A=at((x,y),rot,sc);s.obj(A(poly([(-.15,0),(-.20,-.55),(-.15,-1.18),(0,-1.52),(.15,-1.18),(.20,-.55),(.15,0)])),WHG,w=None,prof='chisel',k=1.7,glow=glow,gc='#ffe6a8',env=.95);s.obj(A(poly([(-.055,-.04),(-.05,-1.16),(0,-1.30),(.05,-1.16),(.055,-.04)])),EBN,w=.02*sc,k=1.2);[s.flat(A(T(diamond(.070),0,-.16-i*.23)),c,1.5,1.) for i,c in enumerate(PEN)]
    s.obj(A(poly([(-.50,-.12),(-.30,-.02),(0,-.10),(.30,-.02),(.50,-.12),(.36,.10),(.08,.10),(-.08,.10),(-.36,.10)])),'gold',w=.07*sc,k=1.5,glow=.7,gc='#ffd070',env=.95);s.obj(A(rrect(-.055,.08,.11,.42,.04)),['#0a1440','#1a2c80','#3a54c8','#8aa4ff','#e0e8ff','#fff'],w=.04*sc,k=1.35);s.obj(A(circ(0,.55,.10)),'gold',w=.05*sc,k=1.5,glow=.6,gc='#ffd070');s.obj(A(T(star(5,.16,.45),0,.0)),'gold',w=None,prof='chisel',k=1.6,glow=1.1,gc='#fff4c0')
def orb5(s,r,q,k=1.,x=0,y=0,sq=1.,a0=-PI/2,line_=1.):
    P=[(x+cos(a0+i*TAU/5)*r,y+sin(a0+i*TAU/5)*r*sq) for i in range(5)]
    if line_:[s.lines(line([P[i],P[(i+2)%5]],.022,False),'#fff0c0',1.3*line_,.7) for i in range(5)]
    for (a,b),c in zip(P,PEN):s.glow(a,b,q*2.2,c,.9*k);s.obj(circ(a,b,q),'gold',w=q*.3,k=1.45,glow=.6,gc=c);s.dim(mk(circ(a,b,q*.78)),1.);s.obj(circ(a,b,q*.76),ramp(c),w=q*.6,dome=.5,k=.95,glow=.35,gc=c,sh=0,spec=.6);s.lines(T(gram(5,2,q*.52,q*.10),a,b),'#fff',.9,.2)
    return P
TH_=('#ffcf6a','#ffffff')
@ic('theron_b',*TH_)
def _(s):
    s.bg((0,0),rays=1.1)
    for i,c in enumerate(PEN):s.slash(-.04,.06,1.02-.12*i,-2.85+.08*i,.45+.05*i,.13,c0='#ffffff',c1=c,c2='#10102a',k=1.05,seed=i+2)
    gen_(s,-.28,.40,PI/4+.05,.86,1.3);s.star(.64,-.60,.9,'#fff',1.9,.0);s.sparks(36,0,0,1.05,'#fff4d8',1.9)
@ic('theron_q',*TH_)
def _(s):
    s.bg((0,.4),rays=1.1);[s.fire([(x*.2,.92),(x*.8,.60),(x*1.20,.05)],.40,1.1,i+2,('#ffffff',c,c,'#0a0a1a'),tur=.35,hot=.15) for i,(x,c) in enumerate(zip((-.95,-.55,0,.55,.95),PEN))];s.ribbon([(0,-1.15),(0,-.2),(0,.9)],.34,c0='#fff',c1='#ffc85a',c2='#4a3408',k=.7,seed=3,tp=(.5,.05));gen_(s,0,-.52,PI,.96,1.4);s.star(0,.90,1.1,'#fff',2.2,.0);s.sparks(38,0,.8,1.1,'#fff4d8',2.,dirf=-PI/2)
@ic('theron_e',*TH_)
def _(s):
    s.bg((.2,-.1),rays=1.2);[s.ribbon([(-1.15,.55-.26*i),(-.4,.34-.18*i),(.4,-.08-.04*i)],.13,c0='#fff',c1=c,c2='#10102a',k=1.05,seed=i,tp=(.8,.05)) for i,c in enumerate(PEN)];s.obj(T(shield(.92,1.12),.34,-.02,.10),WHG,w=.13,dome=.5,k=1.2,glow=1.2,gc='#ffe6a8');s.obj(T(ring(0,0,.30,.05),.34,-.04),'gold',w=.03,k=1.5,glow=.8,gc='#ffd070');s.lines(T(gram(5,2,.27,.035),.34,-.04),'#ffd070',2.,.9);s.star(.34,-.04,.9,'#fff',1.4,.0);s.sparks(36,0,0,1.05,'#fff4d8',1.8,dirf=PI)
@ic('theron_r',*TH_)
def _(s):
    s.bg((0,0),rays=.9);s.lines(ring(0,.02,.74,.035),'#ffe6a8',1.6,.9);s.lines(ring(0,.02,.96,.014),'#fff',1.1,.5);orb5(s,.74,.20,1.1,0,.02);s.glow(0,.02,.30,'#fff0c8',.9);s.star(0,.02,.8,'#fff',1.4,.0);s.sparks(40,0,0,1.1,'#fff4d8',1.9)
@ic('theron_u',*TH_)
def _(s):
    s.bg((0,-.1),rays=1.4);s.lines(ring(0,-.08,.90,.03),'#ffe6a8',1.6,.9);orb5(s,.82,.17,1.1,0,-.06);s.ribbon([(0,-1.15),(0,-.2),(0,1.0)],.46,c0='#fff',c1='#ffc85a',c2='#4a3408',k=.65,seed=3,tp=(.05,.05));gen_(s,0,-.56,PI,1.02,1.6);s.star(0,.98,1.3,'#fff',2.4,.0);s.star(0,-.62,.7,'#fff',1.6,.4);s.sparks(50,0,0,1.15,'#fff8e4',2.1)
