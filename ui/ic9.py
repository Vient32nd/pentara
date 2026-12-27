from ic8 import *
from ic8 import _cr
from ic6 import glyph,IRN
from motif import eye
E1=('#4ab8ff','#ffd05a');B1=('#ff6a1a','#ff2a3a');A1=('#ffd35a','#fff2c0');N1=('#4aff8a','#ffd05a')
STL=['#0a1424','#1e3450','#46688e','#86aed0','#d0e8fa','#ffffff'];CYF=('#ffffff','#a8e4ff','#2a8ae0','#061a3a');AUR=['#4a2204','#9a5a10','#e0a02a','#ffd468','#fff4c8','#ffffff'];FWF=['#050307','#180e16','#38242c','#684a4c','#b89088','#ffe8dc'];VIP=['#04160a','#0c3a1c','#1f8a42','#62d872','#c8ffb0','#ffffff'];STO=['#1c1e1a','#46483e','#808272','#b8baa6','#e6e6d8','#ffffff']
FN='DejaVu Serif'
def sg(s,ch,sz,x,y,rot=0,mat=STL,c='#4ac0ff',glow=1.):
    s.glow(x,y,sz*.55,c,.7);s.obj(mk(T(glyph(ch,sz,0,0,FN),x,y,rot)),mat,w=.05,k=1.35,glow=glow,gc=c,sh=.7,ol=1.)
def cog(s,x,y,r,n=14,hole=.55,mat=STL,rot=0,glow=.6,gc='#4ac0ff'):
    P=[]
    for i in range(n*4):R=r if i%4 in(1,2) else r*.84;a=(i-.5)/(n*4)*TAU+rot;P.append((x+cos(a)*R,y+sin(a)*R))
    s.obj(cut(poly(P),circ(x,y,r*hole)),mat,w=.09*r+.02,k=1.35,glow=glow,gc=gc,env=.9);s.lines(ring(x,y,r*(hole+.09),.018),gc,1.6,.7)
@ic('ethan_b',*E1)
def _(s):
    s.bg((0,0),rays=.8);s.ribbon([(-1.05,.85),(-.4,.45),(.2,.1),(.95,-.75)],.40,c0='#ffffff',c1='#4ac0ff',c2='#0a2a5a',k=1.,seed=3,tp=(.7,.3));sg(s,'π',.66,-.58,.44,-.2);sg(s,'∑',.62,.60,-.48,.15);sg(s,'∞',.56,.56,.56,.1);sg(s,'∫',1.60,-.02,-.02,.0,STL,'#4ac0ff',1.3);s.star(.16,-.60,.6,'#fff',1.5,.2);s.sparks(30,0,0,1.05,'#a8e4ff',1.7)
@ic('ethan_q',*E1)
def _(s):
    s.bg((0,0),rays=.7);magic(s,0,0,.98,4,1,'#4ac0ff',.6)
    for k in(1,-1):s.obj(poly([(k*.92,-.86),(k*.52,-.86),(k*.52,-.70),(k*.74,-.70),(k*.74,.70),(k*.52,.70),(k*.52,.86),(k*.92,.86)]),STL,w=.10,k=1.35,glow=1.,gc='#4ac0ff',env=.9);s.lines(line([(k*.64,-.78),(k*.83,-.78),(k*.83,.78),(k*.64,.78)],.022,False),'#a8ecff',2.,.9)
    for j in range(3):
        for i in range(3):c='7031942865'[(i*4+j*3+1)%10];x,y=(i-1)*.36,(j-1)*.50;s.glow(x,y,.20,'#4ac0ff',.7);s.obj(mk(glyph(c,.46,x,y,FN)),'gold' if i==j else 'white',w=.03,k=1.3,glow=.8,gc='#ffc04a' if i==j else '#4ac0ff',sh=.5)
    s.sparks(26,0,0,1.05,'#a8e4ff',1.6,r0=.7)
@ic('ethan_e',*E1)
def _(s):
    s.bg((0,.1),rays=.8,c='#4a2a10')
    for x,sd in((-.26,2),(.04,5),(.32,9)):s.smoke(mk(taper([(x,-.10),(x+.12,-.42),(x-.08,-.72),(x+.08,-1.02)],.26,.06,50)),'#c8d8ea',1.2,sd,1.1,'#ffffff',.7)
    s.obj(ring(.62,.30,.30,.13),'white',w=.07,k=1.2);W_=['#5a6a80','#a8b8cc','#e4ecf6','#ffffff','#ffffff','#ffffff'];s.obj(smooth([(-.66,-.12),(.62,-.12),(.54,.50),(.36,.84),(-.40,.84),(-.58,.50)]),W_,w=.30,k=1.1,glow=.4,gc='#ffb06a');s.obj(poly([(-.63,.16),(.59,.16),(.555,.46),(-.60,.46)]),ramp('#2a6ad8'),w=.05,k=1.1,sh=.2);cog(s,-.02,.31,.13,10,.45,'gold',0,.4,'#ffc04a')
    s.obj(circ(-.02,-.12,.64,1.,.20),W_,w=.05,k=1.2);s.obj(circ(-.02,-.11,.55,1.,.145),['#1a0a04','#3a1a0a','#6a3414','#a8622a','#ffc890','#fff'],w=.06,k=1.,glow=.4,gc='#ff9a4a');s.bolt((-.95,-.70),(-.40,.02),'#8ae0ff',1.4,.14,.03,3,2);s.bolt((.98,-.62),(.44,.06),'#ffd05a',1.3,.14,.03,3,5);s.star(-.36,-.18,.4,'#fff',1.4,.2);s.sparks(28,0,-.1,1.05,'#ffd8a0',1.6)
@ic('ethan_r',*E1)
def _(s):
    s.bg((0,.2),rays=.8);hf=lambda u:.10+1.18*math.exp(-((u/.42)**2))
    for i in range(11):
        u=(i-5)/5;h=hf(u);x=u*.92;m=mk(rrect(x-.068,.84-h,.136,h,.015));s.add(m,'#1a6ad8',.75);s.flat(rrect(x-.068,.84-h,.136,.05,.01),'#c8f0ff',1.5,.9);s.lines(rrect(x-.068,.84-h,.136,h,.015),'#6ad0ff',.8,.4)
    s.lines(line([(u*.96,.80-hf(u)) for u in np.linspace(-1.05,1.05,40)],.040),'#ffd05a',2.4,1.2);s.obj(line([(-1.02,.86),(1.02,.86)],.05),STL,w=.02,k=1.3);sg(s,'∫',1.72,.02,.02,.10,STL,'#4ac0ff',1.3);s.star(.20,-.62,.7,'#fff',1.6,.2);s.sparks(30,0,0,1.05,'#a8e4ff',1.7)
@ic('ethan_u',*E1)
def _(s):
    s.bg((0,0),rays=1.2)
    for i in range(-4,5):s.lines(line([(i*.25,-1),(i*.25,1)],.007,False),'#2a7ac8',.7,.2);s.lines(line([(-1,i*.25),(1,i*.25)],.007,False),'#2a7ac8',.7,.2)
    cog(s,0,0,.96,22,.72,STL,0,.9);cog(s,0,0,.66,14,.56,'gold',.1,.7,'#ffc04a')
    for i in range(6):a=i/6*TAU+.3;cog(s,cos(a)*.80,sin(a)*.80,.17,9,.42,'gold' if i%2 else STL,a,.5,'#ffc04a' if i%2 else '#4ac0ff')
    s.glow(0,0,.5,'#4ac0ff',1.5);sg(s,'∫',1.06,.0,-.01,0,STL,'#4ac0ff',1.5);s.star(-.30,-.34,.5,'#fff',1.5,.2);s.sparks(34,0,0,1.05,'#a8e4ff',1.8,r0=.6)
# ================================================================ chó ba đầu
def wolfh(s,x,y,sc,rot=0,glow=.7,gc='#ff5a1a',ec='#ffc83a',open_=1.):
    A=lambda f:T(f,x,y,rot,sc)
    for k in(1,-1):
        s.obj(A(poly([(k*.26,-.52),(k*.50,-1.12),(k*.74,-.36)])),FWF,w=.10*sc,k=1.3,glow=glow*.6,gc=gc);s.obj(A(poly([(k*.36,-.52),(k*.50,-.90),(k*.62,-.42)])),['#1a0406','#4a0c10','#8a2420','#d8604a','#ffc0a0','#fff'],w=.05*sc,k=1.1,sh=.2)
    P=[(0,-.58),(.24,-.62),(.44,-.50),(.66,-.34),(.62,-.18),(.86,.02),(.68,.08),(.80,.30),(.56,.28),(.58,.50),(.34,.44),(.27,.60),(.23,.74),(0,.80)];P=P+[(-a,b) for a,b in P[-2:0:-1]]
    s.obj(A(poly(P)),FWF,w=.28*sc,k=1.25,glow=glow,gc=gc,nzk=.22)
    s.obj(A(smooth([(0,-.34),(.13,-.10),(.20,.18),(.25,.40),(.20,.56),(0,.62),(-.20,.56),(-.25,.40),(-.20,.18),(-.13,-.10)])),['#0a0609','#241820','#4c343c','#8a6a6a','#d8b8ae','#fff4ea'],w=.16*sc,k=1.3,nzk=.12)
    s.obj(A(smooth([(-.115,.30),(0,.26),(.115,.30),(.07,.42),(0,.46),(-.07,.42)])),['#020102','#08060a','#1c181e','#4a444c','#c0b8c0','#fff'],w=.06*sc,k=1.3,sh=.4)
    for k in(1,-1):
        s.obj(A(taper([(k*.08,-.10),(k*.28,-.30),(k*.56,-.38)],.13,.03,30)),FWF,w=.04*sc,k=1.4,sh=.6);e=A(poly([(k*.15,-.04),(k*.30,-.19),(k*.49,-.20),(k*.38,-.05),(k*.24,.02)]));s.flat(e,ec,1.8,1.);s.flat(A(rrect(k*.31-.018,-.17,.036,.15,.015)),'#2a0602',1.,1.);a,b=k*.31,-.10;s.glow(x+(cos(rot)*a-sin(rot)*b)*sc,y+(sin(rot)*a+cos(rot)*b)*sc,.24*sc,ec,1.3)
    if open_:
        s.flat(A(smooth([(-.25,.54),(0,.60),(.25,.54),(.19,.86),(0,.96),(-.19,.86)])),'#3a0406',1.,1.);s.obj(A(smooth([(-.08,.70),(.08,.70),(.06,.92),(0,.98),(-.06,.92)])),ramp('#e0303a'),w=.05*sc,k=1.1,sh=.2)
        for k in(1,-1):
            for a,b,h,w in((.205,.55,.21,.05),(.115,.58,.11,.035),(.040,.59,.08,.03)):s.obj(A(poly([(k*(a-w),b),(k*(a+w*.5),b),(k*(a-w*.2),b+h)])),'bone',w=None,prof='chisel',k=1.5,sh=.3)
            s.obj(A(poly([(k*.17,.90),(k*.10,.92),(k*.15,.76)])),'bone',w=None,prof='chisel',k=1.5,sh=.3)
        s.obj(A(smooth([(-.21,.86),(0,.96),(.21,.86),(.12,1.06),(0,1.10),(-.12,1.06)])),FWF,w=.08*sc,k=1.2,sh=.4)
WFR=('#fff0d0','#ffb04a','#ff4a12','#4a0804');WFP=('#ffe8ff','#d07aff','#6a1ae0','#14042a');WFC=('#ffe0e0','#ff5a6a','#c01030','#30030a')
@ic('cerberus_b',*B1)
def _(s):
    s.bg((0,0),rays=.8)
    for i,c in enumerate(('#ff7a2a','#ff2a4a','#a04aff')):s.slash(-.05+i*.08,-.06+i*.06,1.0,-2.5+i*.08,-.1+i*.08,.20,c0='#ffffff',c1=c,c2='#2a0408',k=1.,seed=i+2,back=.6)
    for sg_ in(1,-1):
        for i in range(7):q=(i-3)/3;h=.62 if abs(i-3)==2 else .40;x=q*.66;y=sg_*(-.60+.22*q*q);s.obj(poly([(x-.105,y),(x+.105,y),(x+q*.03,y+sg_*h)]),'bone',w=None,prof='chisel',k=1.6,glow=.8,gc='#ff6a2a',sh=.6)
        s.obj(taper([(-.94,sg_*-.30),(-.5,sg_*-.62),(0,sg_*-.72),(.5,sg_*-.62),(.94,sg_*-.30)],.20,.20,50),['#2a0406','#6a1014','#b02a2a','#f0705a','#ffc8b0','#fff'],w=.08,k=1.25,glow=.5,gc='#ff5a2a')
    s.star(0,0,.6,'#ffe0a0',1.5,.2);s.sparks(30,0,0,1.05,'#ffb07a',1.7)
@ic('cerberus_q',*B1)
def _(s):
    s.bg((0,.3),rays=.8)
    for x,c,sd in((-.62,WFC,3),(.62,WFP,5),(0,WFR,8)):s.fire([(x*.9,-.30),(x*.55,.26),(x*.10,.92)],.50 if x else .62,1.2,sd,c,tur=.4,hot=.4)
    wolfh(s,-.60,-.42,.46,.18,.5,'#ff2a4a');wolfh(s,.60,-.42,.46,-.18,.5,'#a04aff');wolfh(s,0,-.40,.60,0,.9);s.glow(0,.86,.4,'#fff0c0',1.6);s.sparks(30,0,.4,1.05,'#ffb07a',1.7)
@ic('cerberus_e',*B1)
def _(s):
    s.bg((0,0),rays=.9)
    for i in range(4):x=-.62+i*.40;P=[(x+.30,-1.0),(x+.10,-.34),(x-.12,.30),(x-.40,.96)];s.obj(taper(P,.24,.24,60,prof=lambda t:np.sin(np.clip(t,0,1)*PI)**.8+.02),['#3a0602','#a81c08','#ff5a1a','#ffb04a','#fff0b0','#fff'],w=None,prof='chisel',k=1.7,glow=1.2,gc='#ff5a1a',sh=.7)
    s.slash(0,0,1.0,2.3,4.4,.16,c0='#fff0d0',c1='#ff7a2a',c2='#3a0804',k=.8,seed=4);s.star(.34,-.52,.7,'#fff0c0',1.6,.2);s.sparks(40,0,0,1.1,'#ffb07a',1.8,dirf=2.1)
@ic('cerberus_r',*B1)
def _(s):
    s.bg((0,0),rays=1.2)
    for r,c in((.98,'#a04aff'),(.84,'#ff2a4a'),(.70,'#ff7a2a')):s.lines(ring(0,.02,r,.034),c,1.8,.9);s.lines(ring(0,.02,r,.012),'#ffffff',1.2,.4)
    wolfh(s,0,-.06,.66,0,1.1);s.sparks(40,0,0,1.1,'#ffb07a',1.8,r0=.7)
@ic('cerberus_u',*B1)
def _(s):
    s.bg((0,.1),rays=1.4);flames(s,0,1.0,1.15,7,WFR,1.5,1.2,4);wolfh(s,-.54,-.02,.58,.20,.7,'#ff2a4a');wolfh(s,.54,-.02,.58,-.20,.7,'#a04aff');wolfh(s,0,-.08,.80,0,1.1);flames(s,0,1.06,.60,6,WFR,1.6,.8,9,.8);s.sparks(40,0,0,1.1,'#ffb07a',1.8,dirf=-PI/2)
# ================================================================ thánh sáu đầu
def sunr(s,x,y,r,n=24,w=.06,glow=.7,med=0,rot=0):
    for i in range(n):a=i/n*TAU+rot;L=(.34 if i%4==0 else .22 if i%2==0 else .14)*r/.6;s.obj(T(poly([(-.040*r/.6,0),(0,-L),(.040*r/.6,0)]),x+cos(a)*r*.99,y+sin(a)*r*.99,a+PI/2),AUR,w=None,prof='chisel',k=1.6,glow=glow*.6,gc='#ffc23a',sh=.4)
    s.obj(ring(x,y,r,w*r/.6),AUR,w=.04*r,k=1.4,glow=glow,gc='#ffc23a',env=.9);s.obj(ring(x,y,r*.80,w*.45*r/.6),AUR,w=.02,k=1.3,sh=.4)
    for i in range(med):a=i/med*TAU+rot-PI/2;s.obj(circ(x+cos(a)*r*.62,y+sin(a)*r*.62,r*.155),AUR,w=.03,k=1.35,glow=.4,gc='#ffc23a');s.obj(circ(x+cos(a)*r*.62,y+sin(a)*r*.62,r*.095),'white',w=.03,k=1.2,glow=1.2,gc='#ffe9a0',sh=.2)
def goldf(s,x,y,sc,rot=0,glow=.7,tn=0):
    """gương mặt vàng nhắm hờ mắt; tn quay sang bên"""
    A=lambda f:T(f,x,y,rot,sc);d=tn*.16
    for i in range(5):q=(i-2)*.36;s.obj(A(poly([(q*.95-.09,-.70+abs(q)*.10),(q*1.12,-1.18+abs(q)*.34),(q*.95+.09,-.70+abs(q)*.10)])),AUR,w=None,prof='chisel',k=1.6,glow=.4,gc='#ffc23a',sh=.4)
    s.obj(A(smooth([(0,-.80),(.40,-.72),(.60,-.34),(.58,.06),(.46,.46),(.24,.80),(0,.92),(-.24,.80),(-.46,.46),(-.58,.06),(-.60,-.34),(-.40,-.72)])),AUR,w=.34*sc,k=1.2,glow=glow,gc='#ffc23a',env=.9,nzk=.04);s.obj(A(line([(-.60,-.50),(-.30,-.66),(0,-.71),(.30,-.66),(.60,-.50)],.13)),AUR,w=.05,k=1.4,sh=.6)
    for k in(1,-1):
        s.obj(A(taper([(d+k*.08,-.20),(d+k*.26,-.30),(d+k*.46,-.18)],.075,.02,30)),AUR,w=.03,k=1.4,sh=.6);s.flat(A(taper([(d+k*.10,-.03),(d+k*.26,.035),(d+k*.44,-.05)],.030,.022,30)),'#3a1c04',1.,.95);s.flat(A(taper([(d+k*.13,-.045),(d+k*.26,.005),(d+k*.41,-.06)],.026,.010,30)),'#fff8d8',2.,1.);a,b=d+k*.26,-.02;s.glow(x+(cos(rot)*a-sin(rot)*b)*sc,y+(sin(rot)*a+cos(rot)*b)*sc,.16*sc,'#fff0b0',.8)
    s.obj(A(smooth([(d,-.18),(d+.055,.10),(d+.12,.24),(d,.30),(d-.12,.24),(d-.055,.10)])),AUR,w=.08,k=1.4,sh=.6);s.obj(A(smooth([(d*.8-.20,.46),(d*.8-.05,.42),(d*.8,.435),(d*.8+.05,.42),(d*.8+.20,.46),(d*.8,.56)])),AUR,w=.05,k=1.3,sh=.5);s.flat(A(line([(d*.8-.17,.470),(d*.8,.480),(d*.8+.17,.470)],.016)),'#5a3008',1.,.9);s.obj(A(T(diamond(.10),d*.5,-.48)),'white',w=None,prof='chisel',k=1.5,glow=1.3,gc='#fff0b0',sh=.2)
@ic('aurelius_b',*A1)
def _(s):
    s.bg((0,0),rays=1.2)
    for i in range(6):a=i/6*TAU-PI/2;c,d=cos(a),sin(a);s.ribbon([(c*1.05,d*1.05),(c*.6,d*.6),(c*.12,d*.12)],.20,c0='#ffffff',c1='#ffd35a',c2='#6a3a04',k=1.1,seed=i,tp=(.2,.8));s.star(c*.74,d*.74,.42,'#fff4d0',1.6,a)
    s.obj(circ(0,0,.24),AUR,w=.10,k=1.3,glow=1.2,gc='#ffc23a');s.star(0,0,1.0,'#fffbe8',2.4,.0,6);s.sparks(30,0,0,1.05,'#fff0b0',1.7)
@ic('aurelius_q',*A1)
def _(s):
    s.bg((0,.4),rays=.9)
    for i in range(6):
        a=PI+(i+.5)/6*PI;x,y=cos(a)*.80,.26+sin(a)*.86;s.ribbon([(x,y),(x*.5,y*.5+.33),(0,.66)],.11,c0='#ffffff',c1='#ffd35a',c2='#7a4a08',k=1.1,seed=i,tp=(.6,.4));sunr(s,x,y,.155,12,.10,.8,0,i);s.glow(x,y,.16,'#fff4d0',1.5)
    s.star(0,.66,1.0,'#fffbe8',2.4,.2,6);s.glow(0,.66,.5,'#ffd35a',1.6);s.sparks(36,0,.6,1.05,'#fff0b0',1.8)
@ic('aurelius_e',*A1)
def _(s):
    s.bg((0,.1),rays=1.1);s.ribbon([(0,1.05),(0,.2),(0,-1.05)],1.0,c0='#fffbe8',c1='#ffd35a',c2='#8a5a10',k=.9,seed=3,tp=(.1,.1));s.obj(T(shield(1.24,1.44),0,.04),AUR,w=.12,k=1.35,glow=.9,gc='#ffc23a',env=.95);s.obj(T(shield(.98,1.16),0,.03),['#6a5a3a','#b8a878','#f0e4c0','#fffaf0','#fff','#fff'],w=.18,dome=.6,k=1.,sh=.3);sunr(s,0,-.02,.28,16,.07,.8);s.obj(circ(0,-.02,.13),'white',w=.06,k=1.2,glow=1.4,gc='#ffe9a0',sh=.2);s.star(-.34,-.40,.6,'#fff',1.7,.2);s.sparks(34,0,0,1.05,'#fff0b0',1.7,dirf=-PI/2)
@ic('aurelius_r',*A1)
def _(s):
    s.bg((0,0),rays=1.);
    for i in range(3):s.slash(0,0,1.02,i*TAU/3,i*TAU/3+1.7,.16,c0='#ffffff',c1='#ffd35a',c2='#6a3a04',k=.9,seed=i+3,back=.7)
    sunr(s,0,0,.66,28,.07,1.,6);s.glow(0,0,.4,'#fff0b0',1.4);s.star(0,0,.62,'#fffbe8',2.,.2,6);s.sparks(30,0,0,1.05,'#fff0b0',1.7,r0=.7)
@ic('aurelius_u',*A1)
def _(s):
    s.bg((0,-.1),rays=1.7);sunr(s,0,-.10,.74,32,.06,.9);goldf(s,-.66,.24,.36,-.12,.4,-1);goldf(s,.66,.24,.36,.12,.4,1);goldf(s,-.40,.10,.46,-.06,.5,-.7);goldf(s,.40,.10,.46,.06,.5,.7);goldf(s,0,-.62,.32,0,.5);goldf(s,0,.16,.66,0,1.1);s.sparks(40,0,0,1.1,'#fff0b0',1.8,r0=.7)
# ================================================================ Medusa
def viph(s,x,y,sc,rot=0,glow=.8,open_=True):
    """đầu rắn nhìn thẳng, há miệng"""
    A=lambda f:T(f,x,y,rot,sc)
    if open_:
        s.obj(A(smooth([(-.50,.08),(.50,.08),(.46,.52),(.24,.88),(0,.96),(-.24,.88),(-.46,.52)])),VIP,w=.14*sc,k=1.2,glow=glow*.5,gc='#4aff8a');s.flat(A(smooth([(-.40,.06),(.40,.06),(.36,.48),(.18,.78),(0,.84),(-.18,.78),(-.36,.48)])),'#5a0a14',1.,1.);s.obj(A(smooth([(-.10,.36),(.10,.36),(.08,.70),(0,.78),(-.08,.70)])),ramp('#e0405a'),w=.06*sc,k=1.1,sh=.2)
        for k in(1,-1):s.obj(A(taper([(0,.62),(k*.05,.84),(k*.18,1.06)],.045,.012,24)),ramp('#ff3a4a'),w=.02,sh=.3)
    s.obj(A(smooth([(0,-.80),(.34,-.72),(.70,-.40),(.78,-.06),(.56,.16),(.24,.24),(0,.26),(-.24,.24),(-.56,.16),(-.78,-.06),(-.70,-.40),(-.34,-.72)])),VIP,w=.34*sc,k=1.25,glow=glow,gc='#4aff8a',nzk=.10,env=.8,bump=s.groove(A(U(*[line([(-.5+.2*i,-.62+.05*abs(i-2.5)),(-.4+.2*i,-.46+.05*abs(i-2.5)),(-.3+.2*i,-.62+.05*abs(i-2.5))],.018) for i in range(5)],*[line([(-.4+.2*i,-.44),(-.3+.2*i,-.28),(-.2+.2*i,-.44)],.018) for i in range(4)])),1.2))
    for k in(1,-1):
        s.obj(A(taper([(k*.14,-.20),(k*.36,-.38),(k*.66,-.34)],.14,.04,30)),VIP,w=.04,k=1.4,sh=.6);e=A(smooth([(k*.20,-.10),(k*.40,-.24),(k*.60,-.18),(k*.46,-.02),(k*.30,.0)]));s.flat(e,'#ffd02a',1.8,1.);s.flat(A(smooth([(k*.41,-.22),(k*.435,-.11),(k*.41,-.01),(k*.385,-.11)])),'#1a0a00',1.,1.);a,b=k*.41,-.11;s.glow(x+(cos(rot)*a-sin(rot)*b)*sc,y+(sin(rot)*a+cos(rot)*b)*sc,.24*sc,'#ffd02a',1.2);s.flat(A(circ(k*.11,.10,.030)),'#04140a',1.,.9)
        if open_:s.obj(A(taper([(k*.24,.14),(k*.27,.40),(k*.19,.66)],.13,.01,30)),'bone',w=.04*sc,k=1.35,sh=.5);s.obj(A(poly([(k*.20,.80),(k*.10,.84),(k*.15,.62)])),'bone',w=None,prof='chisel',k=1.5,sh=.3)
def vipb(s,P,w,glow=.4):
    s.obj(taper(P,w*.9,w,90),VIP,w=w*.38,k=1.3,glow=glow,gc='#4aff8a',env=.8,nzk=.1);D=np.array(_cr(P,80));t=np.gradient(D,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);N=np.stack([-t[:,1],t[:,0]],1)
    for j in range(16):i=int((j+.5)/16*79);a=D[i]+N[i]*w*.34;b=D[i]-N[i]*w*.34;m=D[i]+t[i]*w*.22;s.flat(line([tuple(a),tuple(m),tuple(b)],.014),'#05200e',1.,.55)
@ic('medusa_b',*N1)
def _(s):
    s.bg((0,0),rays=.8);vipb(s,[(-1.05,.95),(-.62,.62),(-.82,.10),(-.42,-.22),(-.10,-.10)],.26,.3)
    for i in range(3):s.fire([(.2+.2*i,.7),(.35+.2*i,.3),(.2+.3*i,-.2)],.18,.8,i,TOXF,tur=.5)
    viph(s,.12,-.10,.86,-.12,1.);s.sparks(28,0,0,1.05,'#c8ffb0',1.7)
@ic('medusa_q',*N1)
def _(s):
    s.bg((0,0),rays=1.2,c='#3a3408')
    for i in range(7):a=i/7*TAU+.3;L=[(cos(a)*.52,sin(a)*.36),(cos(a+.10)*.74,sin(a+.10)*.62),(cos(a-.06)*.88,sin(a-.06)*.84),(cos(a+.12)*1.15,sin(a+.12)*1.1)];s.obj(taper(L,.10,.02,40),STO,w=.03,k=1.3,sh=.5,nzk=.3)
    s.obj(smooth([(-1.0,.02),(-.55,-.50),(0,-.66),(.55,-.50),(1.0,.02),(.55,.50),(0,.64),(-.55,.50)]),VIP,w=.16,k=1.2,glow=.6,gc='#4aff8a',nzk=.2,env=.7);eye(s,0,0,.78,'#ffc81a',0,.62,1,'dark',None,1.2,(0,0),.52);s.glow(0,0,.5,'#ffd02a',1.2);s.star(-.22,-.20,.5,'#fff',1.6,.2);s.sparks(34,0,0,1.05,'#fff0a0',1.8,r0=.6)
@ic('medusa_e',*N1)
def _(s):
    s.bg((0,0),rays=.8)
    for i in range(5):s.ribbon([(-1.1,-.70+i*.34),(-.2,-.62+i*.32),(.9,-.80+i*.36)],.05,c0='#ffffff',c1='#8affb0',c2='#0a3a1c',k=.6,seed=i,tp=(.7,.2))
    vipb(s,[(-.98,.86),(-.40,.92),(.10,.62),(-.14,.26),(-.62,.10),(-.66,-.34),(-.18,-.52),(.26,-.40)],.30,.5);viph(s,.46,-.34,.56,-.35,1.,False)
    for k in(1,-1):s.obj(taper([(.62,.02),(.70+k*.03,.16),(.76+k*.10,.28)],.035,.01,20),ramp('#ff3a4a'),w=.02,sh=.3)
    s.sparks(28,0,0,1.05,'#c8ffb0',1.7)
@ic('medusa_r',*N1)
def _(s):
    s.bg((0,.2),rays=1.);magic(s,0,.72,.94,6,2,'#4aff8a',.9,.26)
    for x,y,k,r,b in((-.70,-.30,.40,.24,-.86),(.70,-.30,.40,-.24,.86)):vipb(s,[(b,1.0),(b*1.05,.50),(x*1.12,.12),(x,y+.10)],.24,.3);viph(s,x,y,k,r,.6)
    vipb(s,[(-.16,1.02),(.22,.62),(-.14,.24),(0,-.20)],.34,.4);viph(s,0,-.42,.62,0,1.1)
    for a in(-1.1,1.1,-.6,.6):shardrock(s,sin(a)*.62,.88-cos(a)*.10,.09,int(a*10)+20,STN)
    s.sparks(30,0,.2,1.05,'#c8ffb0',1.7,dirf=-PI/2)
@ic('medusa_u',*N1)
def _(s):
    s.bg((0,-.1),rays=1.5)
    for i in range(9):
        a=PI+(i+.5)/9*PI;c,d=cos(a),sin(a);q=.10*(1 if i%2 else -1);P=[(c*.30,-.10+d*.36),(c*.52+q*d,-.10+d*.60-q*c),(c*.76-q*d,-.06+d*.80+q*c),(c*.90,-.02+d*.92)];s.obj(taper(P,.17,.11,50),VIP,w=.05,k=1.3,glow=.4,gc='#4aff8a',sh=.6);viph(s,c*.90,-.02+d*.92,.155,a+PI/2,.4,False)
    SKM=['#1a2a1c','#4a6a48','#8aac7c','#c0dcac','#ecffdc','#ffffff'];s.obj(smooth([(0,-.56),(.36,-.44),(.50,-.10),(.44,.26),(.26,.62),(0,.82),(-.26,.62),(-.44,.26),(-.50,-.10),(-.36,-.44)]),SKM,w=.30,k=1.15,glow=.8,gc='#4aff8a',nzk=.05)
    s.obj(line([(-.48,-.22),(-.24,-.40),(0,-.46),(.24,-.40),(.48,-.22)],.11),'gold',w=.04,k=1.4,glow=.5,gc='#ffc23a');s.obj(T(diamond(.12),0,-.46),ramp('#2aff7a'),w=None,prof='chisel',k=1.6,glow=1.2,gc='#4aff8a',sh=.2)
    for k in(1,-1):
        s.obj(taper([(k*.07,-.10),(k*.24,-.22),(k*.44,-.18)],.07,.02,30),VIP,w=.03,k=1.3,sh=.5);s.flat(smooth([(k*.09,.04),(k*.24,-.07),(k*.42,-.05),(k*.30,.08),(k*.18,.09)]),'#ffd63a',2.,1.);s.flat(smooth([(k*.25,-.06),(k*.27,.01),(k*.25,.08),(k*.23,.01)]),'#201000',1.,1.);s.glow(k*.25,.01,.26,'#ffd63a',1.5)
    s.obj(smooth([(0,.0),(.045,.20),(.09,.30),(0,.34),(-.09,.30),(-.045,.20)]),SKM,w=.06,k=1.3,sh=.4);s.obj(smooth([(-.17,.50),(-.05,.46),(0,.475),(.05,.46),(.17,.50),(0,.60)]),['#04200c','#0e4a22','#2a8a4a','#6ad07a','#d0ffd0','#fff'],w=.05,k=1.3,sh=.4)
    s.sparks(40,0,0,1.1,'#c8ffb0',1.8,r0=.7)
