# biểu tượng đợt 12: khung cảnh dùng chung, vật thể riêng từng tướng
from ic14 import *
from ic3 import bat
from ic5 import dragon,serp,moonc
from ic6 import lotusf,lantern,tali
from ic8 import scyf,vinef
from ic9 import wolfh
from ic11 import plumf,birdf
from ic13 import bh
BRZ=['#1a0c06','#5a3414','#b07a34','#ecc070','#fff0c8','#ffffff'];IVO=['#5a4a38','#a8987c','#e4d8bc','#fff8e4','#ffffff','#ffffff'];ICE=['#04182e','#165a92','#52b4ee','#b4eaff','#f4fdff','#ffffff'];OBS=['#020104','#0c0814','#241a34','#584470','#b8a0d0','#ffffff'];COR=['#3a0a0a','#a02a1e','#ff6a50','#ffb09a','#fff0ea','#ffffff'];WD_=['#160a04','#42240f','#7c4a22','#ba8248','#ecc68e','#fff4dc']
ob=lambda s,A,f,m,w=.05,**k:s.obj(A(f),m,w=w,k=k.pop('k',1.35),glow=k.pop('glow',.5),**k)
# ---- vật thể: f(s,x,y,rot,sc) với rot=0 là mũi hướng lên
def bee_(s,x,y,r,sc):
    A=at((x,y),r,sc);[s.obj(A(smooth([(m*.05,-.05),(m*.46,-.40),(m*.80,-.28),(m*.60,.04)])),['#6a5a20','#c8b060','#fff0b8','#ffffff','#fff','#fff'],w=.05*sc,k=1.1,glow=.7,gc='#ffd060',a=.8) for m in(1,-1)]
    ob(s,A,smooth([(0,-.42),(.24,-.22),(.27,.12),(.12,.48),(0,.72),(-.12,.48),(-.27,.12),(-.24,-.22)]),'gold',.16*sc,gc='#ffb020');[s.flat(A(line([(-.25+d,y0),(0,y0+.06),(.25-d,y0)],.085)),'#1a0c04') for y0,d in((-.06,0),(.14,.02),(.33,.08))];ob(s,A,circ(0,-.48,.17),WD_,.1*sc)
def comb_(s,x,y,r,sc):
    A=at((x,y),r,sc);P=[(0,0)]+[(cos(i*PI/3)*.44,sin(i*PI/3)*.44) for i in range(6)];[ob(s,A,ngon(6,.25,0,a,b),AMB,.10*sc,k=1.2,glow=.8,gc='#ffb020') for a,b in P];[ob(s,A,ring(a,b,.24,.05),'gold',.03*sc) for a,b in P]
def sick_(s,x,y,r,sc):scyf(s,x,y,r,sc,.9,False)
def whea_(s,x,y,r,sc):
    A=at((x,y),r,sc);ob(s,A,line([(0,.9),(.03,.1),(0,-.5)],.05),WHG,.03*sc)
    for i in range(6):
        for m in(1,-1):s.obj(A(T(leaf(.34,.15),m*.05,.10-.15*i,m*.55)),WHG,w=.05*sc,k=1.3,glow=.5,gc='#ffd060')
    s.obj(A(T(leaf(.40,.16),0,-.72)),WHG,w=.05*sc,k=1.4,glow=.6,gc='#ffd060')
def falc_(s,x,y,r,sc):
    M=['#1a0c04','#5a3214','#a86a30','#e0b070','#fff0d0','#fff'];[wing(s,x+m*.10*sc,y-.05*sc,.82*sc,m,M,8,glow=.4,gc='#a8f070') for m in(1,-1)];A=at((x,y),0,sc)
    ob(s,A,smooth([(0,-.46),(.17,-.34),(.24,.05),(.13,.52),(0,.66),(-.13,.52),(-.24,.05),(-.17,-.34)]),['#4a3418','#a88450','#ecd4a0','#fff6dc','#fff','#fff'],.13*sc);[ob(s,A,T(leaf(.62,.20),m*.10,.50,PI+m*.3),M,.06*sc) for m in(1,0,-1)];ob(s,A,circ(0,-.48,.20),M,.11*sc);ob(s,A,poly([(-.07,-.50),(.07,-.50),(.0,-.24)]),'gold',.03*sc);[s.obj(A(T(eyeshape(.12,.08),m*.10,-.54,m*.4)),ramp('#c8ff6a'),w=.02,k=1.5,glow=1.5,gc='#a8f070') for m in(1,-1)]
def feat_(mat,gc):
    def f(s,x,y,r,sc):s.obj(at((x,y),r,sc)(T(feather(1.7,.42),0,.85)),mat,w=.10*sc,k=1.3,glow=.6,gc=gc);s.lines(at((x,y),r,sc)(line([(0,.8),(.02,-.7)],.02)),gc,.9,.4)
    return f
def cran_(s,x,y,r,sc):
    A=at((x,y),r,sc);P=['#a88a7a','#e8d0c0','#fff4ea','#ffffff','#fff','#fff'];R_=['#5a0c08','#b02a1c','#f05a44','#ffa890','#fff','#fff']
    ob(s,A,poly([(0,.20),(-.95,-.50),(-.30,-.02)]),P,None,prof='chisel',k=1.3,gc='#ff9a88');ob(s,A,poly([(0,.20),(.95,-.50),(.30,-.02)]),P,None,prof='chisel',k=1.2,gc='#ff9a88');ob(s,A,poly([(0,.28),(-.34,.02),(0,-.14),(.34,.02)]),R_,None,prof='chisel',k=1.3);ob(s,A,poly([(.05,.10),(.24,-.62),(.44,-.78),(.36,-.46),(.18,.08)]),P,None,prof='chisel');ob(s,A,poly([(-.08,.12),(-.40,.80),(-.20,.24)]),P,None,prof='chisel')
def hamm_(hm,gm,gc):
    def f(s,x,y,r,sc):
        A=at((x,y),r,sc);ob(s,A,rrect(-.07,-.30,.14,1.30,.05),WD_,.05*sc);ob(s,A,rrect(-.62,-.86,1.24,.62,.07),hm,.11*sc,gc=gc);[ob(s,A,rrect(q-.08,-.92,.16,.74,.04),'gold',.04*sc) for q in(-.42,.42)];s.obj(A(rrect(-.26,-.66,.52,.22,.04)),gm,w=.05*sc,k=1.3,glow=1.2,gc=gc);ob(s,A,circ(0,1.0,.10),'gold',.05*sc)
    return f
def ingo_(s,x,y,r,sc):s.fire([(x,y+.2*sc),(x-.1*sc,y-.3*sc),(x+.1*sc,y-.9*sc)],.6*sc,.8,3,tur=.4);s.obj(at((x,y),r,sc)(poly([(-.62,.30),(-.44,-.26),(.44,-.26),(.62,.30)])),['#4a0a02','#c03008','#ff7a1a','#ffd060','#fff8d8','#fff'],w=.14*sc,k=1.3,glow=1.3,gc='#ff6a1a')
def prl_(s,x,y,r,sc):
    A=at((x,y),r,sc);[s.obj(A(T(leaf(1.1,.42),0,.35,a)),['#5a2a3a','#c07a8a','#ffc0c8','#fff0ee','#fff','#fff'],w=.08*sc,k=1.3,glow=.5,gc='#ffb8d8') for a in np.linspace(-1.2,1.2,7)];s.obj(A(circ(0,.05,.36)),['#6a8a9a','#b0d4dc','#eefaff','#ffffff','#fff','#fff'],w=.30*sc,k=1.1,glow=1.,gc='#8affee');s.star(x-.1*sc,y-.08*sc,.4*sc,'#fff',1.4,.2)
def tri_(m,gc):
    def f(s,x,y,r,sc):
        A=at((x,y),r,sc);ob(s,A,rrect(-.05,-.25,.10,1.35,.04),'gold',.04*sc);ob(s,A,T(spearhead(.90,.24),0,-.28),m,.07*sc,gc=gc);[ob(s,A,taper([(q*.04,-.22),(q*.34,-.30),(q*.40,-.62),(q*.34,-.98)],.10,.0,30),m,.05*sc,gc=gc) for q in(1,-1)];ob(s,A,circ(0,-.24,.12),'gold',.06*sc)
    return f
def note_(s,x,y,r,sc):notef(s,x,y,sc,r,'#a8b8ff',int(abs(x*10))%2)
def viol_(s,x,y,r,sc):
    A=at((x,y),r,sc);V=['#1c0604','#5a1c0a','#a8481c','#e89048','#ffe0a8','#fff'];ob(s,A,smooth([(0,-.30),(.26,-.22),(.22,.05),(.16,.18),(.34,.40),(.30,.72),(0,.84),(-.30,.72),(-.34,.40),(-.16,.18),(-.22,.05),(-.26,-.22)]),V,.12*sc,gc='#8a9aff');ob(s,A,rrect(-.05,-.95,.10,1.3,.03),'dark',.03*sc);ob(s,A,circ(0,-1.0,.09),V,.04*sc);s.lines(A(U(*[line([(q,-.9),(q,.62)],.012,False) for q in(-.03,0,.03)])),'#dfe4ff',1.2,.5)
def rapi_(s,x,y,r,sc):rapf(s,x,y,r,sc,.9)
def axe_(s,x,y,r,sc):
    A=at((x,y),r,sc);ob(s,A,rrect(-.06,-.80,.12,1.85,.05),WD_,.05*sc);[ob(s,A,smooth([(q*.05,-.70),(q*.40,-.92),(q*.66,-.86),(q*.78,-.40),(q*.66,.06),(q*.40,.10),(q*.05,-.14)]),ICE,.10*sc,k=1.25,gc='#5ac0ff') for q in(1,-1)];s.obj(A(diamond(.17)) if 0 else A(T(diamond(.17),0,-.42)),ramp('#5ac0ff'),w=None,prof='chisel',k=1.6,glow=1.1,gc='#5ac0ff')
def run_(s,x,y,r,sc):
    A=at((x,y),r,sc);ob(s,A,smoothish([(-.40,.85),(-.46,-.3),(-.24,-.86),(.24,-.90),(.44,-.35),(.42,.85)]),'stone',.14*sc,k=1.2,gc='#5ac0ff');s.lines(A(U(line([(-.12,.5),(-.12,-.5)],.05,False),line([(-.12,-.5),(.18,-.22)],.05,False),line([(-.12,-.1),(.18,.18)],.05,False))),'#6ad0ff',1.8,.9)
def fan_(s,x,y,r,sc,c1='#5ad0ff',c2='#ffb04a'):
    A=at((x,y),r,sc)
    for i in range(9):a=(i-4)*.26;s.obj(A(T(poly([(-.02,0),(-.17,-1.02),(0,-1.12),(.17,-1.02),(.02,0)]),0,.45,a)),ramp(c1 if i%2 else c2),w=.05*sc,k=1.2,glow=.5,gc=c1)
    ob(s,A,circ(0,.45,.10),'gold',.05*sc)
def cora_(s,x,y,r,sc):
    A=at((x,y),r,sc)
    for P,w in(([(0,.9),(.02,.2),(-.04,-.8)],.20),([(0,.4),(.30,.05),(.36,-.5)],.14),([(0,.55),(-.32,.2),(-.42,-.3)],.14),([(.30,.0),(.58,-.15),(.66,-.42)],.10),([(-.03,-.1),(-.26,-.4),(-.24,-.75)],.10)):s.obj(A(taper(P,w,.06,30)),COR,w=.07*sc,k=1.25,glow=.6,gc='#ff6a50')
def lanc_(s,x,y,r,sc):
    A=at((x,y),r,sc);ob(s,A,poly([(-.17,.55),(0,-1.15),(.17,.55)]),ICE,.12*sc,gc='#4ac8f0');s.lines(A(U(*[line([(-.16+.10*i/5,.45-.3*i),(.15-.10*i/5,.28-.3*i)],.035,False) for i in range(5)])),'#ff8a78',1.3,.4);ob(s,A,T(poly([(-.36,0),(.36,0),(.17,-.20),(-.17,-.20)]),0,.66),'gold',.06*sc);ob(s,A,rrect(-.05,.64,.10,.42,.04),'dark',.03*sc)
def obsi_(s,x,y,r,sc):s.cryst(x-sin(r)*.8*sc,y+cos(r)*.8*sc,r,1.7*sc,.50*sc,OBS,tip=.5,seed=int(x*9)+3,glow=.9,gc='#ff4a10',rc='#ff6a2a')
def swor_(m,gc,g='gold'):
    def f(s,x,y,r,sc):sword(s,x,y,r,sc*1.1,1.5,.30,m,g,'dark',.8,gc)
    return f
def lion_(s,x,y,r,sc):
    A=at((x,y),r,sc);G=['#3a1804','#9a5210','#f0a828','#ffdc78','#fff8d8','#fff']
    for i in range(18):a=i/18*TAU;s.obj(A(T(leaf(.62,.26),sin(a)*.34,-cos(a)*.34,a)),G if i%2 else ['#4a1002','#a83a08','#ff8a2a','#ffc880','#fff','#fff'],w=.07*sc,k=1.25,glow=.5,gc='#ffb020')
    ob(s,A,smooth([(0,-.48),(.30,-.40),(.42,-.10),(.30,.22),(.18,.46),(0,.54),(-.18,.46),(-.30,.22),(-.42,-.10),(-.30,-.40)]),G,.20*sc,gc='#ffb020');[ob(s,A,circ(m*.36,-.40,.12),G,.05*sc) for m in(1,-1)];ob(s,A,smooth([(-.13,-.06),(0,-.20),(.13,-.06),(.17,.20),(0,.32),(-.17,.20)]),WHG,.08*sc);s.flat(A(poly([(-.10,.10),(.10,.10),(0,.21)])),'#2a0c04')
    for m in(1,-1):s.obj(A(T(eyeshape(.20,.10),m*.19,-.10,m*.25)),['#5a0a04','#d02a10','#ff7a3a','#ffe0a0','#fff','#fff'],w=.03,k=1.4,glow=1.4,gc='#ff5a2a')
    s.lines(A(U(line([(0,.22),(0,.32)],.025,False),line([(0,.32),(.12,.38)],.022),line([(0,.32),(-.12,.38)],.022))),'#3a1204',.9,.1)
def orch_(s,x,y,r,sc):
    A=at((x,y),r,sc);P=ramp('#b04aff','#1a0430');L_=ramp('#ffb8ff','#4a0a5a')
    for a,l,w,m in((0,.95,.44,P),(2.2,.95,.44,P),(-2.2,.95,.44,P),(1.15,1.0,.70,L_),(-1.15,1.0,.70,L_)):s.obj(A(T(leaf(l,w),0,0,a)),m,w=.12*sc,k=1.2,glow=.6,gc='#c86aff')
    s.obj(A(smooth([(-.16,.02),(0,-.14),(.16,.02),(.26,.26),(0,.48),(-.26,.26)])),['#1a4a08','#4ab01a','#a8ff5a','#f4ffd0','#fff','#fff'],w=.10*sc,k=1.3,glow=1.,gc='#8aff5a');s.obj(A(circ(0,.02,.09)),'white',w=.06*sc,k=1.2,glow=1.)
def thor_(s,x,y,r,sc):vinef(s,[(x-.6*sc,y+1.0*sc),(x+.35*sc,y+.4*sc),(x-.30*sc,y-.2*sc),(x+.30*sc,y-.9*sc)],.16*sc,.7,3)
def mask_(s,x,y,r,sc):
    A=at((x,y),r,sc);B=['#241c14','#6a5840','#b8a47c','#ece0bc','#fffcec','#fff'];ob(s,A,smooth([(-.34,-.50),(0,-.66),(.34,-.50),(.42,-.12),(.26,.20),(.12,.44),(-.30,1.0),(-.62,1.10),(-.34,.62),(-.34,.10),(-.44,-.16)]),B,.16*sc,k=1.25,gc='#7aff8a');[ (ob(s,A,circ(m,-.16,.18),BRZ,.05*sc),s.obj(A(circ(m,-.16,.125)),ramp('#5aff6a'),w=.10*sc,k=1.2,glow=1.5,gc='#5aff6a')) for m in(-.20,.20)];ob(s,A,poly([(-.72,-.52),(.72,-.52),(.60,-.66),(-.60,-.66)]),'dark',.05*sc);ob(s,A,poly([(-.36,-.64),(.36,-.64),(.30,-1.14),(-.30,-1.14)]),'dark',.07*sc)
def flas_(s,x,y,r,sc):vialf(s,x,y,sc,r,'#7aff8a',0,1.)
def pris_(c='#ffffff'):
    def f(s,x,y,r,sc):s.cryst(x-sin(r)*.75*sc,y+cos(r)*.75*sc,r,1.5*sc,.56*sc,ramp(c,'#2a1450'),tip=.42,seed=int(abs(x)*7+abs(y)*5)+2,glow=1.,gc=c)
    return f
RBW=('#ff5a6a','#ff9a3a','#ffe04a','#5af07a','#4ac8ff','#6a7aff','#d06aff')
def icic_(s,x,y,r,sc):s.cryst(x-sin(r)*.8*sc,y+cos(r)*.8*sc,r,1.7*sc,.44*sc,ICE,tip=.5,seed=int(abs(x)*9)+4,glow=.9,gc='#4ab0ff')
def wolf_(s,x,y,r,sc):wolfh(s,x,y,sc,r,.8,'#8ac8ff','#a8e8ff')
def spea_(m,gc,sm='gold'):
    def f(s,x,y,r,sc):spear(s,x,y,r,sc,1.9,m,sm,.9,gc,0,.36)
    return f
def brus_(s,x,y,r,sc):
    A=at((x,y),r,sc);ob(s,A,rrect(-.075,-1.05,.15,1.35,.05),['#12060a','#4a1420','#9a3038','#e08a70','#fff0d8','#fff'],.06*sc);[ob(s,A,rrect(-.10,q,.20,.07,.03),'gold',.03*sc) for q in(-1.05,-.40,.24)];s.obj(A(smooth([(-.11,.30),(.11,.30),(.23,.55),(.12,.86),(.04,1.18),(-.06,.92),(-.22,.60)])),['#000','#08080c','#1c1a24','#4a4658','#b0a8c0','#fff'],w=.12*sc,k=1.2,glow=.6,gc='#ffd070')
def wing_(s,x,y,r,sc):[wing(s,x,y,sc,m,'white',8,glow=.6,gc='#ffe0a0') for m in(1,-1)]
def shie_(s,x,y,r,sc):A=at((x,y),r,sc);ob(s,A,circ(0,0,.80),'gold',.13*sc,gc='#ffe0a0');ob(s,A,circ(0,0,.62),'silver',.16*sc);ob(s,A,star(8,.50,.52),'gold',None,prof='chisel');s.obj(A(circ(0,0,.15)),ramp('#4ab8ff'),w=.10*sc,k=1.3,glow=1.4,gc='#4ab8ff')
def skul_(s,x,y,r,sc):s.fire([(x,y+.3*sc),(x-.2*sc,y-.5*sc),(x+.15*sc,y-1.2*sc)],.9*sc,.8,4,('#f0fff8','#5affc0','#0a8a5a','#021a10'),tur=.5);skull(s,x,y,sc*.95,'bone','#3affa0',.8,'#3affa0')
def bone_(s,x,y,r,sc):s.obj(at((x,y),r,sc)(taper([(0,.95),(.16,.3),(.12,-.3),(-.14,-1.0)],.30,.0,40)),'bone',w=.12*sc,k=1.25,glow=.5,gc='#3affa0')
def dvat_(s,x,y,r,sc):dragon(s,x,y,sc,r,ICE,1.,'#3ab0ff','#d0ffff')
def opal_(s,x,y,r,sc):orb(s,x,y,.62*sc,'#3ab0ff','#f0ffff',1.2,3);s.obj(ring(x,y,.70*sc,.07*sc),'gold',w=.04*sc,k=1.3,glow=.6);halo(s,x,y,.95*sc,.30,'#8af0ff',.04,1.2,.3)
# ---- khung cảnh
def L_(c):return('#ffffff',c,tuple(hx(c)*.12))
def proj(s,o,c,sc=.80,n=1,rot=.785):
    s.bg((.25,-.25),rays=.9);[s.ribbon([(-1.15,1.05+q),(-.45,.42+q*.6),(.30,-.30)],w,c0='#ffffff',c1=c,c2=tuple(hx(c)*.10),k=1.,seed=i,tp=(.8,.12)) for i,(q,w) in enumerate(((0,.44),(-.34,.12),(.30,.12)))]
    if n>1:o(s,-.50,.10,rot,sc*.52);o(s,.02,.62,rot,sc*.46)
    o(s,.24,-.24,rot,sc);s.sparks(32,.1,-.1,1.05,c,1.8,dirf=2.35)
def fanq(s,o,c,sc=.62,n=5,sp=.42):
    s.bg((0,.7),rays=1.2);[s.ribbon([(0,1.05),(sin(a)*.5,1.0-cos(a)*.7),(sin(a)*.95,.80-cos(a)*1.25)],.16,c0='#fff',c1=c,c2=tuple(hx(c)*.1),k=.9,seed=i,tp=(.8,.2)) for i,a in enumerate((np.arange(n)-(n-1)/2)*sp)]
    for i in sorted(range(n),key=lambda i:-abs(i-(n-1)/2)):a=(i-(n-1)/2)*sp;o(s,sin(a)*.80,.62-cos(a)*1.02,a,sc)
    s.sparks(30,0,.3,1.05,c,1.7)
def rise(s,o,c,sc=.80,n=5):
    s.bg((0,.6),rays=1.1);s.lines(ring(0,.72,.98,.03,0,TAU,.26),c,1.3,.8)
    for i,(x,k) in enumerate(((-.78,.52),(.80,.55),(-.42,.74),(.44,.76),(0,1.05))[5-n:]):o(s,x,.60-.55*k,x*.32,sc*k)
    s.fire([(-.7,.9),(0,.70),(.7,.9)],.34,.7,3,('#ffffff',c,tuple(hx(c)*.4),tuple(hx(c)*.05)),tur=.5);s.sparks(34,0,.4,1.05,c,1.8,dirf=-PI/2)
def orbi(s,o,c,sc=.40,n=6,mid=None,msc=.7,R=.70):
    s.bg((0,0),rays=1.3);magic(s,0,0,1.02,6,2,c,.55);s.arc(0,0,.78,.3,4.2,.12,c0='#fff',c1=c,c2=tuple(hx(c)*.1),seed=2)
    for i in range(n):a=-PI/2+i*TAU/n;o(s,cos(a)*R,sin(a)*R,a+PI/2,sc)
    if mid:mid(s,0,.0,0,msc)
    else:s.star(0,0,1.,'#ffffff',1.6,.1);s.glow(0,0,.5,c,1.2)
    s.sparks(36,0,0,1.05,c,1.8)
def fall(s,o,c,sc=1.,inv=PI):
    s.bg((0,.55),rays=1.7);[s.ribbon([(x,-1.15),(x*.9,-.3),(x*.5,.6)],w,c0='#fff',c1=c,c2=tuple(hx(c)*.1),k=1.1,seed=i,tp=(.6,.2)) for i,(x,w) in enumerate(((-.62,.16),(.62,.16),(0,.62)))];s.lines(U(ring(0,.80,.98,.04,0,TAU,.24),ring(0,.80,.66,.03,0,TAU,.24)),c,1.7,.9);o(s,0,-.10,inv,sc);s.star(0,.78,1.4,'#ffffff',2.0,.05,4,.06);s.sparks(46,0,.6,1.1,c,2.,dirf=-PI/2)
def dshI(s,o,c,sc=.80,rot=.9):
    s.bg((.2,0),rays=1.);[s.ribbon([(-1.15,y),(-.35,y*.7+.05),(.35,y*.3)],w,c0='#ffffff',c1=c,c2=tuple(hx(c)*.10),k=1.05,seed=i,tp=(.85,.12)) for i,(y,w) in enumerate(((.10,.40),(-.44,.16),(.58,.16),(-.78,.08),(.88,.08)))];o(s,.26,.0,rot,sc);s.sparks(34,.1,0,1.05,c,1.9,dirf=PI)
def swp(s,o,c,sc=.80,rot=.7):
    s.bg((0,0),rays=1.);s.slash(0,.05,.95,-2.7,1.1,.36,c0='#ffffff',c1=c,c2=tuple(hx(c)*.12),k=1.2,seed=2,back=.6);s.slash(0,.05,.66,.4,3.4,.20,c0='#fff',c1=c,c2=tuple(hx(c)*.12),k=.9,seed=5,back=.6);o(s,.04,.0,rot,sc);s.sparks(34,0,0,1.05,c,1.8)
def cag(s,o,c,sc=.62,mid=None):
    s.bg((0,.1),rays=1.3);s.lines(ring(0,.62,.92,.035,0,TAU,.30),c,1.5,.9);[o(s,x,y,r,k*sc) for x,y,r,k in((-.38,-.10,.10,1.0),(.38,-.10,-.10,1.0))]
    if mid:mid(s,0,.05,0,.62)
    else:s.fire([(0,.62),(.04,.1),(0,-.5)],.44,1.,4,('#ffffff',c,tuple(hx(c)*.4),tuple(hx(c)*.05)),tur=.4);s.star(0,.05,.7,'#fff',1.4,.2)
    [o(s,x,y,r,k*sc) for x,y,r,k in((-.78,.12,.22,1.12),(.78,.12,-.22,1.12))];s.sparks(34,0,.2,1.05,c,1.8)
def glo_(s,ch,c,sz=1.5):
    m=mk(glyph(ch,sz,0,0,'Noto Serif CJK TC')) if 0 else None
    s.lines(glyph(ch,sz,0,.0),c,2.2,1.);s.flat(glyph(ch,sz,0,.0),'#1a0a06',1.,.9);s.lines(glyph(ch,sz*.98,0,.0),c,.6,.7)
from ic6 import glyph
HM=hamm_('steel',['#4a0a02','#c03008','#ff7a1a','#ffd060','#fff','#fff'],'#ff6a1a');HI=hamm_(['#0a1628','#2a4668','#6a90b8','#b8d8f0','#f4fcff','#fff'],ICE,'#5ac0ff');TR=tri_(ICE,'#5af0e0');TD=tri_(ICE,'#3ab0ff');FW=feat_(EBN,'#c8c8ff');FF=feat_(WD_,'#a8f070');SO=swor_(OBS,'#ff5a1a');SL=swor_('gold','#ffc040');SS=swor_('silver','#c8b0ff');SP=spea_('gold','#ffe0a0');SI=spea_(ICE,'#a8d8ff','silver');HB=lambda s,x,y,r,sc:bh(s,x,y,sc*1.9);HW=lambda s,x,y,r,sc:bh(s,x,y,sc*1.9,1.)
crow_=lambda s,x,y,r,sc:bat(s,x,y,sc,r*0,EBN,.8,True,.2,'#7aff8a');scyt_=lambda s,x,y,r,sc:scyf(s,x,y,r,sc,1.,True)
torn_=lambda s,x,y,r,sc:tornado(s,x,y-.95*sc,y+.95*sc,.85*sc,.12*sc,'#6ae0ff',9,2,1.2)
snk_=lambda s,x,y,r,sc:serp(s,[(x-.9*sc,y+.7*sc),(x-.2*sc,y+.95*sc),(x+.55*sc,y+.5*sc),(x-.1*sc,y+.05*sc),(x-.5*sc,y-.35*sc),(x+.1*sc,y-.7*sc)],.26*sc,ICE,.8,'#3ab0ff')
Q=dict(bram=('#ffb82a',proj,bee_,rise,comb_,dshI,bee_,orbi,bee_,fall,comb_),nell=('#ffc850',proj,sick_,swp,sick_,dshI,whea_,rise,whea_,orbi,whea_),piers=('#a8f070',proj,FF,dshI,falc_,dshI,FF,fanq,FF,fall,falc_),wren=('#ff8a78',proj,cran_,cag,lambda s,x,y,r,sc:tali(s,x,y,r,sc*.9),dshI,cran_,orbi,cran_,fall,lambda s,x,y,r,sc:lantern(s,x,y,sc*.8)),hugo=('#ff7a2a',proj,ingo_,rise,HM,dshI,HM,fanq,ingo_,fall,HM),ivy=('#5af0e0',proj,prl_,proj,TR,dshI,prl_,swp,prl_,fall,TR),
 dorian=('#9aa8ff',proj,note_,orbi,note_,dshI,rapi_,cag,viol_,orbi,viol_),odile=('#c8c8ff',proj,FW,fanq,FW,dshI,rapi_,rise,FW,swp,rapi_),magnus=('#5ac0ff',swp,axe_,proj,axe_,dshI,run_,cag,run_,fall,axe_),zephyra=('#6ae0ff',swp,fan_,swp,torn_,dshI,fan_,fanq,fan_,cag,torn_),caspian=('#4ac8f0',proj,lanc_,dshI,lanc_,cag,shie_,rise,cora_,fall,lanc_),
 isadora=('#ff6a2a',proj,obsi_,rise,obsi_,dshI,obsi_,cag,obsi_,fall,SO),leopold=('#ffc040',swp,SL,proj,lion_,dshI,lion_,orbi,lion_,fall,SL),vivienne=('#c86aff',proj,orch_,swp,thor_,dshI,orch_,cag,orch_,orbi,orch_),alistair=('#7aff8a',proj,crow_,rise,flas_,dshI,crow_,swp,scyt_,cag,mask_),
 lucinda=('#e8b8ff',proj,pris_('#ffd0ff'),fanq,pris_('#a8f0ff'),dshI,pris_('#ffe0a0'),cag,pris_('#ffb8f0'),orbi,pris_('#ffffff')),ragnar=('#7ac8ff',swp,HI,rise,icic_,dshI,HI,cag,icic_,fall,HI),eleanora=('#a8d8ff',proj,SI,fanq,wolf_,dshI,wolf_,fanq,icic_,fall,wolf_),cornelius=('#ffd070',proj,brus_,swp,brus_,dshI,brus_,cag,brus_,fall,lambda s,x,y,r,sc:brus_(s,x,y,0,sc)),
 brynhild=('#ffe0a0',proj,SP,swp,shie_,dshI,wing_,fanq,SP,fall,SP),malachai=('#5affc0',proj,skul_,rise,bone_,dshI,skul_,cag,bone_,orbi,skul_),ondine=('#3ab0ff',proj,opal_,proj,dvat_,dshI,opal_,swp,snk_,fall,TD))
MID=dict(nell_u=sick_,wren_r=None,dorian_q=viol_,dorian_u=None,vivienne_u=orch_,lucinda_u=pris_('#ffffff'),malachai_u=skul_,leopold_r=None,bram_r=None)
SCL=dict(proj=.82,fanq=.52,rise=.70,orbi=.36,fall=.88,dshI=.72,swp=.78,cag=.56)
UP=dict(fall={'bram','wren','piers','eleanora','hugo','ragnar','magnus','cornelius','nell'})
for h,v in Q.items():
    c=v[0]
    for k,(fr,o) in zip(('b','q','e','r','u'),zip(v[1::2],v[2::2])):
        def go(s,fr=fr,o=o,c=c,key=f'{h}_{k}',h=h,k=k):
            nm=fr.__name__;sc=SCL[nm]*(1.12 if k=='u' and nm!='orbi' else 1);kw={}
            rot0={'bee_','lion_','skul_','wolf_','mask_','orch_','prl_','opal_','shie_','wing_','dvat_','cran_','falc_','comb_','fan_','ingo_','note_','run_','flas_'}
            if nm=='fall' and (h in('wren','piers','eleanora','bram') ):kw['inv']=0
            if nm in('proj','dshI') and getattr(o,'__name__','') in rot0|{'<lambda>'}:kw['rot']=.0 if nm=='dshI' or o.__name__!='bee_' else .7
            if nm=='orbi' and getattr(o,'__name__','') in rot0:
                m=MID.get(key);oo=lambda s,x,y,r,q:o(s,x,y,0,q);fr(s,oo,c,sc*(1.0),mid=m,msc=.62);return
            if nm=='orbi':fr(s,o,c,sc,mid=MID.get(key),msc=.66);return
            if nm=='fanq' and getattr(o,'__name__','') in rot0:fr(s,lambda s,x,y,r,q:o(s,x,y,r*.4,q),c,sc*1.05);return
            fr(s,o,c,sc,**kw)
        ic(f'{h}_{k}',c,'#ffffff')(go)
# ---- hố trắng, song cực
LC='#fff0c8'
def wh_(s,x,y,sz,ti=.26,ro=-.22):
    # hố trắng: lõi sáng nhỏ, vành đĩa vàng kem và tím nhạt rõ nét trên nền tối
    s.dim(np.exp(-(((X-x)**2+(Y-y)**2)/(sz*.42)**2)),.55)
    for i,(r,w,c,k) in enumerate(((.52,.16,'#ffc870',.40),(.40,.12,'#b8a8ff',.42),(.30,.09,'#ffe8b0',.45))):s.arc(x,y,r*sz,i*2.1,i*2.1+5.4,w*sz,ell=max(ti*1.25,.22) if ti<.8 else 1.,rot=ro,c0='#ffffff',c1=c,c2=tuple(hx(c)*.14),k=k,seed=i+2)
    s.glow(x,y,.24*sz,'#ffe8b0',.5);s.obj(circ(x,y,.135*sz),['#e8d8b0','#fff4d8','#ffffff','#ffffff','#ffffff','#ffffff'],w=.1*sz,k=1.2,glow=1.3,gc='#ffe8b0',sh=0,ol=0);s.star(x,y,.62*sz,'#fff8e8',1.3,0,4,.045)
@ic('lumen_b',LC,'#cfc4ff')
def _(s):s.bg((.2,-.2),rays=.9);[s.ribbon([(-1.1,1.0+q),(-.4,.40+q*.6),(.25,-.25)],w,c0='#ffffff',c1='#ffe8b0',c2='#3a2a6a',k=1.,seed=i,tp=(.8,.12)) for i,(q,w) in enumerate(((0,.44),(-.32,.12),(.30,.12)))];wh_(s,.24,-.24,1.25);s.sparks(36,.1,-.1,1.05,'#fff4d8',1.9,dirf=2.35)
@ic('lumen_q',LC,'#cfc4ff')
def _(s):s.bg((0,0),rays=1.2);s.slash(0,.05,.95,-2.7,1.2,.34,c0='#ffffff',c1='#ffe8b0',c2='#4a3a8a',k=1.3,seed=2,back=.7);s.slash(0,.05,.70,.4,3.5,.20,c0='#fff',c1='#cfc4ff',c2='#2a1a6a',k=1.,seed=5,back=.6);wh_(s,0,0,1.15);s.sparks(40,0,0,1.05,'#fff4d8',1.9)
@ic('lumen_e',LC,'#cfc4ff')
def _(s):s.bg((.2,0),rays=1.1);[s.ribbon([(-1.15,y),(-.35,y*.7),(.35,y*.3)],w,c0='#ffffff',c1='#ffe8b0',c2='#3a2a7a',k=1.1,seed=i,tp=(.85,.12)) for i,(y,w) in enumerate(((.05,.40),(-.50,.16),(.55,.16),(-.82,.08),(.86,.08)))];wh_(s,.40,0,1.35,ti=.9);s.star(.40,0,1.2,'#fff',1.4,.1);s.sparks(36,.2,0,1.05,'#fff4d8',1.9,dirf=PI)
@ic('lumen_r',LC,'#cfc4ff')
def _(s):s.bg((0,.6),rays=1.6);[s.ribbon([(x*.4,.9),(x*.8,0),(x,-1.15)],w,c0='#ffffff',c1='#ffe8b0',c2='#3a2a7a',k=1.2,seed=i,tp=(.1,.8)) for i,(x,w) in enumerate(((0,.80),(-.5,.2),(.5,.2)))];wh_(s,0,.62,1.7,ti=.20,ro=0);s.sparks(54,0,.2,1.1,'#fff4d8',2.,dirf=-PI/2)
@ic('lumen_u',LC,'#cfc4ff')
def _(s):s.bg((0,0),rays=2.2);[s.lines(ring(0,0,r,.03),c_,k,.9) for r,c_,k in((1.0,'#ffe8b0',1.3),(.80,'#cfc4ff',1.2))];[s.cryst(cos(a)*.62,sin(a)*.62,a+PI/2,.42,.14,ramp('#fff0d0'),glow=.8,seed=i) for i,a in enumerate(np.arange(8)*PI/4)];wh_(s,0,0,1.6);s.star(0,0,1.9,'#ffffff',2.4,0,4,.05);s.sparks(60,0,0,1.15,'#fff4d8',2.)
PC='#c8a0ff'
@ic('paradox_b',PC,'#fff0d0')
def _(s):s.bg((0,0),rays=.9);s.ribbon([(-1.1,1.0),(-.5,.3),(.30,-.42)],.36,c0='#fff',c1='#a24bff',c2='#1a0440',k=1.,seed=1,tp=(.8,.12));s.ribbon([(-.9,1.15),(.0,.7),(.62,.18)],.36,c0='#fff',c1='#ffe8b0',c2='#3a2a7a',k=1.,seed=4,tp=(.8,.12));bh(s,.22,-.46,.95);wh_(s,.56,.26,.95);s.sparks(36,0,0,1.05,'#e0c8ff',1.8,dirf=2.35)
@ic('paradox_q',PC,'#fff0d0')
def _(s):s.bg((0,0),rays=1.1);s.slash(0,0,.92,-3.1,0.,.32,c0='#fff',c1='#a24bff',c2='#1a0440',k=1.2,seed=2,back=.7);s.slash(0,0,.92,.05,3.1,.32,c0='#fff',c1='#ffe8b0',c2='#3a2a7a',k=1.2,seed=5,back=.7);bh(s,0,0,1.2);s.sparks(40,0,0,1.05,'#e0c8ff',1.8)
@ic('paradox_e',PC,'#fff0d0')
def _(s):s.bg((0,0),rays=1.3);[s.arc(0,0,.74,a,a+2.5,.24,c0='#ffffff',c1=c,c2='#14043a',k=1.2,seed=i,tp=(.8,.1)) for i,(a,c) in enumerate(((.3,'#a24bff'),(.3+PI,'#ffe8b0')))];bh(s,-.46,.12,1.02);wh_(s,.46,-.12,1.02);s.sparks(40,0,0,1.05,'#f0e0ff',1.9)
@ic('paradox_r',PC,'#fff0d0')
def _(s):s.bg((0,.4),rays=1.4);s.ribbon([(-.36,-1.15),(-.36,0),(-.36,.9)],.52,c0='#e8d0ff',c1='#8a2aff',c2='#10022a',k=1.2,seed=1,tp=(.1,.3));s.ribbon([(.36,.95),(.36,0),(.36,-1.15)],.52,c0='#ffffff',c1='#ffe8b0',c2='#3a2a7a',k=1.2,seed=3,tp=(.1,.3));bh(s,-.36,-.66,.92,ti=.2,ro=0);wh_(s,.36,.66,.92,ti=.2,ro=0);s.sparks(44,0,0,1.1,'#f0e0ff',1.9,dirf=PI/2)
@ic('paradox_u',PC,'#fff0d0')
def _(s):s.bg((0,0),rays=2.);[s.lines(ring(0,0,r,.03),c,1.4,.9) for r,c in((1.02,'#c8a0ff'),(.86,'#fff0d0'))];s.slash(0,0,1.,-3.0,.2,.30,c0='#fff',c1='#a24bff',c2='#1a0440',k=1.2,seed=2,back=.7);s.slash(0,0,1.,.1,3.3,.30,c0='#fff',c1='#ffe8b0',c2='#3a2a7a',k=1.2,seed=5,back=.7);bh(s,0,0,2.0);s.star(0,-.0,1.8,'#ffffff',1.8,0,4,.05);s.sparks(60,0,0,1.15,'#f0e0ff',2.)
@ic('paradox_x3',PC,'#fff0d0')
def _(s):
    s.bg((0,0),rays=1.2);bh(s,-.46,.56,1.15,ti=.3);wh_(s,.46,-.56,1.15,ti=.3);P=[(-.46,.56),(-.05,.30),(.05,-.30),(.46,-.56)];s.ribbon(P,.42,c0='#ffffff',c1='#c8a0ff',c2='#1a0440',k=1.1,seed=2,tp=(.2,.2));[s.lines(ring(-.46+.92*t,.56-1.12*t,.24,.022,0,TAU,.5,-.9),'#e8d8ff',1.2,.7) for t in(.25,.42,.58,.75)];s.sparks(40,0,0,1.05,'#f0e0ff',1.8)
@ic('paradox_x4',PC,'#fff0d0')
def _(s):s.bg((0,0),rays=1.5);magic(s,0,0,1.02,8,3,'#c8a0ff',.9);bh(s,0,0,1.5);s.obj(cut(circ(0,0,.98),circ(0,0,.84)),'dark',w=.05,k=1.3,glow=.6,gc='#c8a0ff');[s.obj(T(rrect(-.055,-.98,.11,1.96,.03),0,0,a),'steel',w=.04,k=1.3,glow=.7,gc='#c8a0ff',sh=.6) for a in(.785,-.785)];s.obj(circ(0,0,.24),'gold',w=.09,k=1.3,glow=.8);s.flat(circ(0,-.04,.06),'#0a0414');s.flat(poly([(-.04,-.02),(.04,-.02),(.06,.13),(-.06,.13)]),'#0a0414');s.sparks(36,0,0,1.05,'#f0e0ff',1.8)
