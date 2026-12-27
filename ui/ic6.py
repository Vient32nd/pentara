from motif import *
from ic1 import ic,I,GS,fist
from ic4 import vmask
from ic5 import hand,sun,dragon,serp,bow,demon,halfmask
from ic3 import skull,bat
RB=['#2a0010','#7a0428','#c8103c','#ff4a6a','#ffc0c8','#ffffff'];K1=('#ff4a7a','#ffd08a');IV=['#4a2a24','#a88070','#e8ccb8','#fff2e6','#ffffff','#ffffff']
def gheart(s,x,y,r,rot=0,glow=.9,seed=0,rim=True):
    """tim hồng ngọc cắt mặt, viền vàng"""
    if rim:s.obj(T(heart(1.16*r),x,y,rot),'gold',w=.10*r,k=1.3,glow=glow*.5,gc='#ff8a5a')
    s.facets(T(heart(r),x,y,rot),RB,n=max(10,int(26*r)),seed=seed+3,k=1.35,edge=.8,glow=glow,gc='#ff3a68');s.glow(x-r*.42,y-r*.46,r*.30,'#ffe8ee',1.3);s.star(x-r*.42,y-r*.48,r*.7,'#fff',1.2,.2)
def gbow(s,x,y,rot,sc,pull=.36,glow=.5):
    A=lambda f:T(f,x,y,rot,sc);s.lines(A(U(line([(-.70,.40),(0,.40+pull)],.016,False),line([(.70,.40),(0,.40+pull)],.016,False))),'#ffd8e0',1.5,.9)
    for sd in(-1,1):s.obj(A(taper([(sd*.02,-.12),(sd*.34,-.17),(sd*.66,.06),(sd*.72,.34),(sd*.94,.36)],.17,.02,prof=lambda t:1.-.8*t**1.4)),IV,w=.06*sc,k=1.25,glow=glow*.5);s.obj(A(U(*[line([(sd*(.20+i*.16),-.26+i*.04),(sd*(.22+i*.16),-.04+i*.05)],.034,False) for i in range(3)])),'gold',w=.03*sc,k=1.3,sh=.2)
    gheart(s,*(np.array([x,y])+np.array([[cos(rot),-sin(rot)],[sin(rot),cos(rot)]])@np.array([0,-.14])*sc),.13*sc,rot,.6)
def harrow(s,x,y,rot,sc=1.,L=1.5,glow=.8):
    """mũi tên tim: ngọn tại (x,y)"""
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(rrect(-.024,.24,.048,L-.24,.02)),'gold',w=.025,glow=.2)
    F=[poly([(sd*.02,L-.46),(sd*.16,L-.30),(sd*.16,L+.02),(sd*.02,L-.12)]) for sd in(-1,1)];s.obj(A(U(*F)),['#5a1428','#b8405a','#ff8aa0','#ffd0d8','#ffffff','#ffffff'],w=.04)
    p=np.array([x,y])+np.array([[cos(rot),-sin(rot)],[sin(rot),cos(rot)]])@np.array([0,.20])*sc;gheart(s,p[0],p[1],.21*sc,rot+PI,glow)
@ic('cupid_b',*K1)
def _(s):
    s.bg((.25,-.2),rays=.6)
    for o,w in((0,.32),(.24,.08),(-.24,.08)): s.ribbon([(-1.1+o,1.05+o),(-.4+o*.8,.4+o*.8),(.45+o*.3,-.42+o*.3)],w,'#fff',s.c1,'#7a0a3a',.9,tp=(.85,.05),st=1.,seed=int(o*10)+4)
    harrow(s,.60,-.58,PI/4,1.25,1.65);s.sparks(28,0,0,1.05,'#ffd0dc',1.6)
@ic('cupid_q',*K1)
def _(s):
    s.bg((0,0),rays=1.);s.glow(0,0,.9,'#ff4a7a',.7);gheart(s,0,.05,.66,0,1.1);harrow(s,.78,-.62,.90,.92,2.0,.5);s.obj(T(heart(.66),0,.05),RB,w=.01,a=0,sh=0) if 0 else None
    s.lines(line([(-.14,-.14),(-.02,.02),(-.10,.12),(.04,.30)],.03,False),'#fff0d8',1.6,1.);s.star(.72,-.56,.5,'#fff',1.6,.2);s.sparks(30,0,0,1.05,'#ffd0dc',1.6)
@ic('cupid_e',*K1)
def _(s):
    s.bg((0,.1),rays=.8);wing(s,-.10,.30,1.12,-1,IV,9,glow=.4,gc='#ff8aa0');wing(s,.10,.30,1.12,1,IV,9,glow=.4,gc='#ff8aa0');gheart(s,0,.16,.36,0,1.)
    for x,y,r in((-.62,.72,.12),(.60,.76,.10),(-.20,.84,.08),(.26,.70,.09)):gheart(s,x,y,r,x*.4,.6)
    s.sparks(24,0,0,1.05,'#ffd0dc',1.5)
@ic('cupid_r',*K1)
def _(s):
    s.bg((0,.1),rays=.7);magic(s,0,.10,.94,6,2,None,.8,.42)
    L=sorted([(cos(i*TAU/9+.2)*.72,sin(i*TAU/9+.2)*.34+.08) for i in range(9)],key=lambda q:q[1])
    for i,(x,y) in enumerate(L):gheart(s,x,y-.06,.13+.10*(y+.4),x*.15,.7,i)
    s.fire([(0,.62),(.03,.10),(-.02,-.75)],.34,1.,3,('#fff0f4','#ff8ab0','#e0204a','#5a0420'),tur=.4,hot=.3);s.sparks(28,0,0,1.05,'#ffd0dc',1.6,dirf=-PI/2)
@ic('cupid_u',*K1)
def _(s):
    s.bg((0,-.05),rays=1.2)
    t=[i/18*TAU for i in range(18)];P=[(1.0*sin(a)**3*.86,-(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))/16*.80-.05) for a in t]
    for i,(x,y) in enumerate(P):a=math.atan2(y-.05,x)+PI/2;harrow(s,x,y,a if 0 else a+0*PI,.42,1.15,.4) if i%1==0 else None
    gheart(s,0,.0,.44,0,1.4);s.star(0,-.02,1.0,'#fff',1.0,.0);s.sparks(36,0,0,1.1,'#ffe0e8',1.7)
O1=('#ffd76a','#8fc4ff');BL='#4a9cff';SCL=['#2a2438','#7a7488','#c8c4cc','#fbf6ee','#ffffff','#ffffff']
def heye(s,x,y,r,rot=0,glow=.7,gz=(0,0),op=.62):
    eye(s,x,y,r,BL,rot,op,0,'gold',SCL,glow,gz,.46);s.lines(T(ring(x+gz[0]*r,y+gz[1]*r,.20*r,.03*r),0,0),'#ffe9a0',1.2,.5)
def owheel(s,x,y,r,ry=1.,rot=0,n=8,w=.16,glow=.5,ey=True):
    A=lambda f:T(f,x,y,rot,r,1,ry);s.obj(A(ring(0,0,1-w/2,w)),'gold',w=w*r*.5,k=1.2,glow=glow,gc='#ffb84a',bump=s.groove(A(U(ring(0,0,1-w*.25,.014),ring(0,0,1-w*.78,.014))),1.4))
    if ey:
        for i in range(n):
            a=i*TAU/n+.2;p=np.array([cos(a),sin(a)*ry])*(1-w/2)*r;c_,s_=cos(rot),sin(rot);q=(x+p[0]*c_-p[1]*s_,y+p[0]*s_+p[1]*c_);heye(s,q[0],q[1],w*r*.82,rot,.2)
@ic('ophaniel_b',*O1)
def _(s):
    s.bg((-.3,.1),rays=.6)
    for o,w in((0,.36),(.20,.09),(-.20,.09)): s.ribbon([(-.35,.10+o*.6),(.35,-.18+o),(1.15,-.52+o*1.5)],w,'#fff','#ffe2a0','#c87a10',1.1,tp=(.1,.5),st=.9,seed=int(o*10)+4)
    heye(s,-.32,.12,.66,-.35,1.1,(.18,-.05));s.star(.86,-.42,.6,'#fff',1.8,.3);s.sparks(30,.2,-.1,1.05,'#ffe9b0',1.6)
@ic('ophaniel_q',*O1)
def _(s):
    s.bg((0,0),rays=.8)
    for i in range(7):a=i*TAU/7+.3;s.fire([(cos(a)*.70,sin(a)*.70),(cos(a+.45)*.95,sin(a+.45)*.95),(cos(a+.9)*1.05,sin(a+.9)*1.05)],.24,1.,i,('#fff6d8','#ffd76a','#e08a10','#5a2a04'),tur=.4,hot=.3)
    owheel(s,0,0,.86,1.,0,8,.20,.8)
    for i in range(8):a=i*TAU/8+.2+PI/8;s.obj(T(taper([(0,-.30),(0,-.66)],.09,.05),0,0,a),'gold',w=.03,k=1.3,sh=.4)
    heye(s,0,0,.38,0,.9);s.sparks(26,0,0,1.1,'#ffe9b0',1.6)
@ic('ophaniel_e',*O1)
def _(s):
    s.bg((0,0),rays=1.6);rays_o(s,0,0,.48,1.12,18,'#ffe2a0',.07,.9)
    for i in range(10):
        a=i*TAU/10+.1;r=.82;heye(s,cos(a)*r,sin(a)*r,.19,a+PI/2 if 0 else 0,.4,(cos(a)*-.12,sin(a)*-.12))
    heye(s,0,0,.60,0,1.2);s.star(0,0,1.1,'#fff',.8,.0);s.sparks(24,0,0,1.05,'#ffe9b0',1.5)
@ic('ophaniel_r',*O1)
def _(s):
    s.bg((0,.45),rays=.6);magic(s,0,.66,.84,8,3,None,1.,.28)
    for i,(x,y) in enumerate(((-.78,-.30),(-.44,-.66),(0,-.78),(.44,-.66),(.78,-.30))):
        s.ribbon([(x,y),(x*.5,(y+.62)*.5),(0,.62)],.10,'#fff','#ffe2a0','#c87a10',1.2,tp=(.05,.1),st=.6,seed=i)
    for i,(x,y) in enumerate(((-.78,-.30),(-.44,-.66),(0,-.78),(.44,-.66),(.78,-.30))):heye(s,x,y,.25,0,.7,(-x*.25,.2))
    s.glow(0,.62,.36,'#fff2c8',1.6);s.star(0,.60,.7,'#fff',1.8,.3);s.sparks(30,0,.5,1.05,'#ffe9b0',1.6)
@ic('ophaniel_u',*O1)
def _(s):
    s.bg((0,-.2),rays=1.2)
    for sd in(-1,1):wing(s,sd*.10,.10,1.10,sd,IV,8,sp=(.15,2.3),glow=.3)
    s.ribbon([(0,-.1),(0,.5),(0,1.15)],.44,'#fff','#ffe2a0','#c87a10',1.2,tp=(.2,.4),st=.5);owheel(s,0,-.12,.80,1.,0,8,.15,.7);owheel(s,0,-.12,.66,.34,.5,6,.15,.5);owheel(s,0,-.12,.60,.36,-.6,6,.15,.5);heye(s,0,-.12,.36,0,1.3);s.star(0,-.12,.8,'#fff',1.,.0);s.sparks(34,0,0,1.1,'#ffe9b0',1.7)
# ---------------------------------------------------------------- cô dâu ma
G1=('#8fd8ff','#ff3a5a');RS=['#1a0208','#4a0416','#8c0c2c','#c8284a','#ff8aa0','#ffe0e6'];TH=['#080a06','#1a2212','#3a4a28','#6a7c4a','#a8b888','#e0ecc8'];LACE=['#2a3448','#7088a8','#b8cce0','#e8f2fa','#ffffff','#ffffff']
def grose(s,x,y,r,rot=0,mat=RS,glow=.4,seed=0,leafs=True):
    if leafs:
        for a in(-2.3,-.6,1.2):s.obj(T(T(leaf(1.25*r,.62*r),0,0,a+PI/2),x,y,rot),TH,w=.10*r,sh=.4,k=1.1)
    for i,(R_,n) in enumerate(((1.,5),(.80,5),(.60,4),(.42,3),(.24,3))):
        for k in range(n):
            a=rot+k*TAU/n+i*.75;c=(x+cos(a)*R_*r*.42,y+sin(a)*R_*r*.42);s.obj(T(smooth([(-.42*R_*r,.10*r),(-.52*R_*r,-.26*R_*r),(-.20*R_*r,-.58*R_*r),(.20*R_*r,-.58*R_*r),(.52*R_*r,-.26*R_*r),(.42*R_*r,.10*r),(0,.24*r)]),c[0],c[1],a+PI/2),mat,w=.10*r,sh=.5,k=1.15,glow=glow*.4 if i==0 else 0,rim=.7,spec=.5)
    s.lines(T(line([(cos(t)*.013*t*r*1.4,sin(t)*.013*t*r*1.4) for t in np.linspace(0,9,24)],.03*r),x,y),'#ff8aa0',.7,.3)
def petalp(L=1.,w=.55):return smooth([(0,0),(w*.45,-L*.30),(w*.5,-L*.70),(w*.16,-L),(0,-L*.90),(-w*.16,-L),(-w*.5,-L*.70),(-w*.45,-L*.30)])
def weep(s,x,y,sc,c='#8fe0ff',glow=1.):
    """con mắt khóc lệ đen, hàng mi dài"""
    eye(s,x,y,sc,c,0,.62,0,['#0a1624','#3a5a78','#9fc4dc','#e4f4ff','#ffffff','#ffffff'],['#22384a','#6a90a8','#b8d8e8','#f0faff','#ffffff','#ffffff'],glow,(0,.04),.44)
    for i,q in enumerate(np.linspace(-.82,.82,8)):s.obj(T(taper([(q*.96,-.46*(1-abs(q)**1.8)-.10),(q*1.10,-.62*(1-abs(q)**2)-.18),(q*1.34,-.70*(1-abs(q)**2)-.30)],.07,.0),x,y,0,sc),['#04080e','#101c28','#2a4258','#6a94b0','#cfe8f6','#ffffff'],w=.02*sc,sh=.3)
    for q,l,w in((-.42,.80,.07),(-.05,1.10,.09),(.36,.70,.065)):s.obj(T(taper([(q,.36),(q*1.04,.36+l*.55),(q*.98,.36+l)],w,w*.2,prof=lambda t:.55+.45*t),x,y,0,sc),['#010204','#060a12','#16202e','#5a7890','#cfe8f6','#ffffff'],w=.03*sc,sh=.4);s.glow(x+q*sc,y+(.36+l)*sc,.05*sc,'#cfeeff',1.2)
@ic('elowen_b',*G1)
def _(s):
    s.bg((.2,-.2),rays=.6,c='#5a1020')
    for o,w in((0,.26),(.30,.10),(-.30,.10)):s.ribbon([(-1.1+o,1.0+o),(-.4+o*.7,.35+o*.7),(.4+o*.4,-.4+o*.4)],w,'#ffd0da','#ff3a5a','#3a0410',.9,tp=(.8,.05),st=1.,seed=int(o*10)+3)
    for a,x,y,k in((.78,.02,.10,.95),(.40,-.36,-.10,.72),(1.16,.16,.52,.72)):s.obj(T(petalp(.95,.52),x,y,a,k),RS,w=.12,k=1.25,glow=.6,gc='#ff3a5a',bump=s.groove(T(U(line([(0,-.1),(0,-.82)],.02),line([(0,-.2),(.14,-.7)],.014),line([(0,-.2),(-.14,-.7)],.014)),x,y,a,k),1.))
    s.star(.62,-.58,.5,'#fff',1.6,.2);s.sparks(26,0,0,1.05,'#ffb0c0',1.5)
@ic('elowen_q',*G1)
def _(s):
    s.bg((0,-.1),rays=.8,c='#5a1020')
    for i,p in enumerate(([(-1.0,.9),(-.5,.35),(.2,.62),(.9,.15)],[(1.0,.95),(.4,.5),(-.3,.75),(-1.0,.35)],[(-.9,-.6),(-.7,.1),(-.1,.5),(.5,1.0)])):
        s.obj(taper(p,.10,.05),TH,w=.05,k=1.2,sh=.7)
        for t in range(1,5):q=np.array(p[0])*(1-t/5)+np.array(p[-1])*(t/5);s.obj(T(poly([(-.04,0),(0,-.17),(.04,0)]),q[0],q[1]+.05*(-1)**t,(t+i)*1.3),TH,w=None,prof='chisel',k=1.3,sh=.3)
    for i in range(9):a=i*TAU/9;s.obj(T(petalp(.42,.30),cos(a)*.40,-.05+sin(a)*.40,a+PI/2),LACE,w=.06,sh=.4)
    for x,y,r in((-.28,.02,.25),(.28,.02,.25),(0,.22,.24),(-.16,-.28,.25),(.18,-.28,.25),(0,-.04,.30)):grose(s,x,y,r,x*2,leafs=False)
    s.sparks(24,0,0,1.05,'#ffb0c0',1.5)
@ic('elowen_e',*G1)
def _(s):
    s.bg((0,0),rays=.9)
    for i,(x0,x1,w) in enumerate(((-.85,-.25,.50),(.85,.25,.50),(-.55,-.05,.44),(.55,.10,.44))):s.ribbon([(x1*.3,-.92),(x0*.75,-.30),(x0,.35),(x1*1.6,1.1)],w,'#ffffff','#9fd8ff','#1a3a5a',.62,tp=(.15,.5),st=.55,seed=i*3)
    for i in range(7):a=PI+.35+i*(PI-.7)/6;grose(s,cos(a)*.56,-.18+sin(a)*.46,.15+.03*(i==3),i,leafs=i%2==1)
    for sd in(-1,1):s.lines(taper([(sd*.12,.06),(sd*.26,.14),(sd*.42,.04)],.035,.0),'#06101c',.0,.0);s.flat(taper([(sd*.10,.08),(sd*.27,.17),(sd*.44,.06)],.045,.0),'#0a1c30');s.flat(taper([(sd*.27,.18),(sd*.28,.46),(sd*.26,.66)],.03,.0),'#0a1c30',.8)
    s.sparks(26,0,0,1.05,'#dff4ff',1.5)
@ic('elowen_r',*G1)
def _(s):
    s.bg((-.5,.2),rays=.6)
    for i,r in enumerate((.42,.68,.94,1.20)):s.slash(-.55,.20,r,-1.05,.75,.20,c0='#ffffff',c1='#8fd8ff',c2='#12305a',k=1.1-.15*i,seed=i,back=.6)
    weep(s,-.30,-.02,.60)
    for x,y,k in((.50,-.36,.24),(.72,.30,.20),(.28,.62,.17)):skull(s,x,y,k,['#1a3048','#4a7aa0','#9fd0ee','#e8f8ff','#ffffff','#ffffff'],'#8fe0ff',.6,'#8fd8ff')
    s.sparks(28,-.3,.1,1.2,'#dff4ff',1.6)
@ic('elowen_u',*G1)
def _(s):
    s.bg((0,-.1),rays=1.1,c='#5a1828');magic(s,0,.66,.92,7,2,'#8fd8ff',.8,.26)
    B=smooth([(-.12,-.62),(.12,-.62),(.24,-.40),(.30,-.02),(.46,.26),(-.46,.26),(-.30,-.02),(-.24,-.40)]);s.obj(T(circ(0,.32,.12),0,-.12),'gold',w=.05);s.obj(T(B,0,-.12,0,1.15),LACE,w=.20,k=1.2,glow=.8,gc='#8fd8ff',bump=s.groove(T(U(line([(-.30,-.08),(.30,-.08)],.05),line([(-.24,-.38),(.24,-.38)],.04)),0,-.12,0,1.15),1.4));s.obj(T(ring(0,-.72,.09,.05),0,-.14),'gold',w=.03)
    s.obj(ring(0,.46,.86,.10,0,TAU,.34),LACE,w=.05,k=1.3,glow=1.,gc='#8fd8ff');s.facets(poly([(-.16,.12-.16),(-.09,.02-.16),(.09,.02-.16),(.16,.12-.16),(0,.34-.16)]) if 0 else T(poly([(-.17,-.06),(-.10,-.15),(.10,-.15),(.17,-.06),(0,.16)]),0,.74),['#0a3050','#2a80b8','#7fd0ff','#d8f4ff','#ffffff','#ffffff'],n=12,k=1.4,edge=.9,glow=1.1,gc='#8fe0ff')
    grose(s,-.66,.66,.20,0);grose(s,.66,.66,.20,1);s.star(.02,.68,.5,'#fff',1.4,.2);s.sparks(30,0,0,1.1,'#dff4ff',1.6)
# ---------------------------------------------------------------- nữ hoàng nhện
A1=('#ff3a6a','#b06bff');SHL=['#050106','#1c0a18','#3c1430','#6a2a54','#c07aa8','#ffe8f4'];VM_=['#1a0010','#5a0430','#b01050','#ff4a7a','#ffc0d0','#ffffff']
def webf(r=1.,n=12,rings=(.22,.40,.60,.80,.98),w=.018,j=0,sq=1.):
    f=[line([(0,0),(cos(i*TAU/n+.13)*r,sin(i*TAU/n+.13)*r*sq)],w,False) for i in range(n)]
    for k in rings:
        for i in range(n):a,b=i*TAU/n+.13,(i+1)*TAU/n+.13;m=(a+b)/2;f.append(line([(cos(a)*r*k,sin(a)*r*k*sq),(cos(m)*r*k*.90,sin(m)*r*k*.90*sq),(cos(b)*r*k,sin(b)*r*k*sq)],w*.8))
    return U(*f)
def spiderf(s,x,y,sc,rot=0,glow=.8,up=0.):
    A=lambda f:T(f,x,y,rot,sc)
    for sd in(-1,1):
        for (a,b,c) in(((.50,-.62),(.72,-.40),(.62,-1.02)) if 0 else ((.20,-.12),(.62,-.56-up),(.52,-1.05-up*.3)),((.24,-.06),(.86,-.34),(1.10,-.70)),((.24,.02),(.90,.12),(1.16,.62)),((.18,.10),(.62,.44),(.70,1.05))):
            s.obj(A(taper([(sd*a[0],a[1]),(sd*(a[0]+b[0])*.52,(a[1]+b[1])*.5-.10),(sd*b[0],b[1])],.12,.085)),SHL,w=.05*sc,k=1.3,sh=.6,glow=glow*.25);s.obj(A(taper([(sd*b[0],b[1]),(sd*(b[0]+c[0])*.52,(b[1]+c[1])*.5),(sd*c[0],c[1])],.085,.0)),SHL,w=None,prof='chisel',k=1.5,sh=.6,glow=glow*.25);s.obj(A(circ(sd*b[0],b[1],.055)),VM_,w=.04*sc,glow=.6,sh=0)
    s.obj(A(T(circ(0,0,1,.44,.54),0,.50)),SHL,w=.30*sc,k=1.2,glow=glow,dome=.6);s.obj(A(T(circ(0,0,1,.28,.26),0,-.10)),SHL,w=.18*sc,k=1.2,dome=.5)
    s.obj(A(U(poly([(-.15,.24),(.15,.24),(0,.50)]),poly([(-.15,.78),(.15,.78),(0,.50)]))),VM_,w=None,prof='chisel',k=1.6,glow=1.2,gc='#ff2a5a',sh=.2)
    for sd in(-1,1):
        for ex,ey,r in((.07,-.24,.045),(.16,-.20,.036),(.05,-.14,.028)):s.lines(A(circ(sd*ex,ey,r)),'#ff5a7a',2.6,1.4,1.)
        s.obj(A(taper([(sd*.08,-.30),(sd*.16,-.42),(sd*.06,-.52)],.07,.0)),'bone',w=.03*sc,sh=.3)
@ic('arachne_b',*A1)
def _(s):
    s.bg((.3,-.3),rays=.6)
    for i,(o,k) in enumerate(((0,1.),(.34,.72),(-.34,.72))):
        s.ribbon([(-1.05+o,.95+o),(-.35+o*.7,.25+o*.7),(.45+o*.4,-.50+o*.4)],.16*k,'#fff',s.c1,'#4a0418',1.,tp=(.8,.05),st=1.,seed=i);s.obj(T(poly([(0,-1.),(.075,-.62),(.055,.10),(0,.32),(-.055,.10),(-.075,-.62)]),.30+o*.6,-.26+o*.6,PI/4,k*.86),['#2a0a2a','#6a3a6a','#c09ad0','#f4e8ff','#ffffff','#ffffff'],w=None,prof='chisel',k=1.7,glow=.9)
        s.lines(T(circ(0,0,.05),.30+o*.6+.60*k*.86,-.26+o*.6-.60*k*.86),'#ff4a7a',2.4,1.6)
    s.sparks(28,0,0,1.05,'#ffb0c8',1.6)
@ic('arachne_q',*A1)
def _(s):
    s.bg((0,0),rays=.8);s.lines(T(webf(1.12,12),0,0,.1),'#f0e2ff',1.3,.9);s.lines(T(webf(.70,12,(.4,.7,1.),.016),.04,.05,.4),'#ff8ab8',.7,.7);s.glow(0,0,.42,'#ffffff',1.1)
    for i in range(9):a=i*2.4;r=.3+.07*i;s.lines(circ(cos(a)*r,sin(a)*r,.022),'#ffffff',2.4,1.2)
    s.star(0,0,.9,'#fff',1.4,.2);s.sparks(26,0,0,1.05,'#f0e2ff',1.6)
@ic('arachne_e',*A1)
def _(s):
    s.bg((.1,-.6),rays=.8);s.lines(line([(.58,-1.2),(.10,-.30)],.030,False),'#ffffff',1.8,1.4);s.lines(T(webf(.72,10,(.35,.65,.95),.014),.66,-.92,0),'#e8d8ff',.9,.6)
    for y in(.70,.86):s.ribbon([(-1.1,y+.2),(-.4,y-.05),(.1,y-.5)],.10,'#fff',s.c1,None,.7,tp=(.6,.1),seed=int(y*10))
    spiderf(s,.02,.16,.62,.42,1.);s.sparks(24,0,0,1.05,'#ffb0c8',1.5,dirf=-.8)
@ic('arachne_r',*A1)
def _(s):
    s.bg((0,-.3),rays=.7);s.lines(T(webf(1.2,12,(.3,.55,.8),.012),0,.35,0,1,1,.5),'#d8b8ff',.5,.4)
    for x,y,k,r in((-.58,-.46,.30,.3),(.58,-.50,.28,-.3),(0,-.62,.27,0),(-.40,.12,.38,.18),(.46,.10,.37,-.18),(0,.48,.52,0)):spiderf(s,x,y,k,r+PI,.7)
    s.sparks(26,0,.2,1.05,'#ffb0c8',1.5)
@ic('arachne_u',*A1)
def _(s):
    s.bg((0,-.1),rays=1.2);s.lines(T(webf(1.25,14),0,0,.05),'#f0e2ff',.9,.7);s.lines(T(webf(.9,14,(.5,.8,1.),.014),0,0,.3),'#ff6a98',.6,.6);spiderf(s,0,-.02,.86,PI,1.4,.1);s.star(0,.20,.7,'#ffd0e0',1.2,.2);s.sparks(32,0,0,1.1,'#ffb0c8',1.7)
# ---------------------------------------------------------------- Natra
N1=('#ff6a2a','#ffd05a');FR=('#fff6d0','#ffc23a','#ff5a12','#7a0a08');CRM=['#1a0206','#5a0610','#b0142a','#f04a4a','#ffc0a8','#ffffff'];LOT=['#3a0a08','#9a2010','#f0602a','#ffb070','#ffe8c8','#ffffff']
def fspear(s,x,y,rot,sc=1.,L=1.7,glow=.9):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(rrect(-.032,.0,.064,L,.03)),CRM,w=.03,k=1.1)
    for i in range(4):s.obj(A(rrect(-.055,.14+i*.40,.11,.055,.02)),'gold',w=.02,sh=.3)
    for sd in(-1,1):s.fire([tuple(np.array([x,y])+sc*np.array([cos(rot)*sd*a-sin(rot)*b,sin(rot)*sd*a+cos(rot)*b])) for a,b in((.06,.02),(.24,-.16),(.22,-.46))],.17*sc,1.,sd+3,FR,tur=.35,hot=.3)
    s.obj(A(poly([(0,-.95),(.12,-.52),(.085,-.18),(.17,-.04),(.05,.08),(-.05,.08),(-.17,-.04),(-.085,-.18),(-.12,-.52)])),'silver',w=None,prof='chisel',k=1.8,glow=glow,gc='#ff7a2a',env=.9);s.lines(A(line([(0,-.70),(0,-.10)],.022,False)),'#ffd070',1.5,.8);s.obj(A(circ(0,.02,.065)),ramp('#ff6a1a'),w=.05,sh=0,glow=.8)
def lotusf(s,x,y,r,mat=LOT,glow=.6,sq=.62,gc=None,n=(8,7,5)):
    """hoa sen nhìn chếch"""
    for l,(m,k,L) in enumerate(((n[0],1.,.95),(n[1],.80,.88),(n[2],.56,.74))):
        P=sorted([(i*TAU/m+l*.35) for i in range(m)],key=lambda a:sin(a))
        for a in P:
            px,py=x+cos(a)*r*.30*k,y+sin(a)*r*.30*k*sq;le=r*L*k*(1.-.36*max(0,sin(a)))*(1 if sin(a)<0 else .86);ro=math.atan2(cos(a),-sin(a)*sq*.75+.42*(1 if l else .25)) if 0 else (a+PI/2 if sin(a)>-.2 else a+PI/2)
            ro=math.atan2(cos(a)*1.,(.55+.35*l)-sin(a)*.35*(2 if l==0 else 1)) if sin(a)<.35 else PI-math.atan2(cos(a),.9)*1.
            s.obj(T(petalp(le,.52*r*k),px,py,ro),mat,w=.10*r,k=1.2,glow=glow*.35,gc=gc,sh=.5,rim=.8,bump=s.groove(T(U(line([(0,-le*.1),(0,-le*.85)],.012),line([(0,-le*.15),(le*.12,-le*.7)],.009),line([(0,-le*.15),(-le*.12,-le*.7)],.009)),px,py,ro),.8))
    s.glow(x,y-.02,r*.30,'#fff0b0',1.2)
def fwheel(s,x,y,r,rot=0,ry=1.,n=9,seed=0):
    for i in range(n):a=rot+i*TAU/n;s.fire([(x+cos(a)*r*.86,y+sin(a)*r*.86*ry),(x+cos(a+.42)*r*1.12,y+sin(a+.42)*r*1.12*ry),(x+cos(a+.80)*r*1.34,y+sin(a+.80)*r*1.34*ry)],.30*r,1.,i+seed,FR,tur=.4,hot=.3)
    A=lambda f:T(f,x,y,0,r,1,ry);s.obj(A(ring(0,0,.88,.17)),'gold',w=.07*r,k=1.3,glow=.6,gc='#ff8a2a');
    for i in range(8):s.obj(A(taper([(cos(rot+i*PI/4)*.16,sin(rot+i*PI/4)*.16),(cos(rot+i*PI/4+.35)*.50,sin(rot+i*PI/4+.35)*.50),(cos(rot+i*PI/4+.55)*.82,sin(rot+i*PI/4+.55)*.82)],.10,.08)),'gold',w=.04*r,k=1.3,sh=.4)
    s.obj(A(circ(0,0,.20)),CRM,w=.10*r,glow=.9,gc='#ff6a1a')
@ic('nezha_b',*N1)
def _(s):
    s.bg((.3,-.3),rays=.6)
    for o,w in((0,.36),(.24,.10),(-.24,.10)):s.fire([(.45+o*.3,-.42+o*.3),(-.35+o*.7,.35+o*.7),(-1.1+o,1.1+o)],w,1.,int(o*9)+4,FR,tur=.35,hot=.35)
    fspear(s,.22,-.20,PI/4,1.05,1.5);s.star(.80,-.78,.5,'#fff',1.7,.2);s.sparks(30,0,0,1.05,'#ffd08a',1.6)
@ic('nezha_q',*N1)
def _(s):
    s.bg((0,0),rays=.9)
    for i in range(6):a=i*TAU/6;s.slash(0,0,.98,a,a+.95,.22,c0='#fff6d0',c1='#ff8a2a',c2='#7a0a08',k=1.,seed=i,back=.6)
    s.obj(ring(0,0,.62,.20),'gold',w=.09,k=1.35,glow=1.,gc='#ff8a2a',bump=s.groove(U(ring(0,0,.68,.014),ring(0,0,.56,.014)),1.3))
    for i in range(8):a=i*TAU/8+.2;s.obj(T(diamond(.085),cos(a)*.62,sin(a)*.62,a+PI/2),CRM,w=None,prof='chisel',k=1.6,glow=1.,gc='#ff5a1a',sh=.2)
    s.glow(0,0,.30,'#ffd070',.7);s.star(-.42,-.44,.6,'#fff',1.6,.2);s.sparks(28,0,0,1.05,'#ffd08a',1.6)
@ic('nezha_e',*N1)
def _(s):
    s.bg((.2,.2),rays=.7)
    for y,k in((.10,1.),(.52,1.),(.80,.7)):s.fire([(.1,y),(-.5,y+.05),(-1.15,y-.06)],.30*k,1.,int(y*10),FR,tur=.4,hot=.3)
    fwheel(s,-.34,.22,.36,.2,seed=3);fwheel(s,.36,.10,.50,.6,seed=9);s.star(.36,.10,.5,'#fff',1.,.2);s.sparks(30,0,.2,1.05,'#ffd08a',1.6,dirf=PI)
@ic('nezha_r',*N1)
def _(s):
    s.bg((0,0),rays=.8,c='#8a1020')
    P=[(-1.15,.55),(-.70,.10),(-.20,.35),(.35,.62),(.75,.25),(.45,-.25),(-.10,-.20),(-.48,-.42),(-.10,-.80),(.50,-.72),(1.10,-.98)]
    s.obj(taper(P,.36,.26,90,prof=lambda t:.78+.34*abs(sin(t*9.5))),CRM,w=.13,k=1.25,glow=.8,gc='#ff3a2a',nzk=.2,sh=.8);Pn=np.array(P)
    s.lines(line([tuple(q+np.array([0,-.09])) for q in Pn],.012),'#ffd070',.9,.5);s.lines(line([tuple(q+np.array([0,.09])) for q in Pn],.012),'#ffd070',.6,.4);s.star(.62,-.72,.5,'#fff',1.4,.2);s.sparks(28,0,0,1.05,'#ffb08a',1.6)
@ic('nezha_u',*N1)
def _(s):
    s.bg((0,.2),rays=1.3);flames(s,0,.55,1.,7,FR,1.5,1.35,2)
    for a,k in((-1.05,.9),(1.05,.9),(-.62,1.),(.62,1.),(-.22,1.08),(.22,1.08)):fspear(s,sin(a)*.62,.46-cos(a)*.92,a,.44*k,1.05,.6)
    lotusf(s,0,.52,.62,LOT,1.,.6,'#ff7a2a');s.star(0,.34,.8,'#fff0c8',1.3,.0);s.sparks(36,0,0,1.1,'#ffd08a',1.7)
# ---------------------------------------------------------------- chúa rồng lửa
B1=('#ff6a1a','#ffc04a');BD=['#0a0202','#2e0a06','#7a1c0c','#d8481a','#ffb060','#fff0c0'];FB=('#fff0c0','#ffa82a','#f04008','#4a0604')
def glaive(s,x,y,rot,sc=1.,L=1.5,glow=.9):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(rrect(-.035,.0,.07,L,.03)),'dark',w=.03)
    for i in range(3):s.obj(A(rrect(-.06,.10+i*.42,.12,.06,.02)),'gold',w=.02,sh=.3)
    s.obj(A(smooth([(-.05,.05),(.05,.05),(.12,-.25),(.24,-.60),(.52,-.95),(.40,-1.02),(.10,-.92),(-.12,-.60),(-.16,-.25)])),['#0c0404','#2c1210','#6a3a30','#c89080','#ffe8d8','#ffffff'],w=None,prof='chisel',k=1.8,glow=glow,gc='#ff5a10',env=.8);s.lines(A(line([(.0,-.10),(.02,-.45),(.14,-.72),(.32,-.90)],.030)),'#ff8a2a',1.9,1.3)
    for t,l in((-.22,.20),(-.44,.24),(-.64,.18)):s.obj(A(poly([(-.10+t*.02,t+.08),(-.12-l,t-.12),(-.08+t*.02,t-.06)])),BD,w=None,prof='chisel',k=1.4,sh=.3)
@ic('blaise_b',*B1)
def _(s):
    s.bg((.1,0),rays=.6)
    for i,(r,w) in enumerate(((.98,.44),(.74,.24))):s.slash(-.10,.30,r,PI*1.02,PI*1.95,w,ell=.95,rot=.12,c0='#fff0c0',c1='#ff7a1a',c2='#5a0a04',k=1.1-.2*i,seed=i)
    for i in range(6):a=PI*1.1+i*.42;s.fire([(cos(a)*.86-.1,sin(a)*.82+.3),(cos(a+.2)*1.05-.1,sin(a+.2)*1.0+.3),(cos(a+.36)*1.2-.1,sin(a+.36)*1.14+.3)],.22,1.,i,FB,tur=.4,hot=.3)
    glaive(s,-.28,.42,.72,.92,1.2);s.star(.62,-.52,.5,'#fff',1.6,.3);s.sparks(30,0,0,1.05,'#ffc07a',1.6)
@ic('blaise_q',*B1)
def _(s):
    s.bg((0,.4),rays=.7)
    for i in range(9):a=PI+i*PI/8;s.obj(T(poly([(-.10,0),(.02,-.34-.10*(i%3)),(.11,0)]),cos(a)*.72,.74+sin(a)*.14,cos(a)*.7),BD,w=None,prof='chisel',k=1.3,sh=.4)
    s.fire([(0,.9),(.05,.3),(-.05,-.5)],.9,1.,3,FB,tur=.45,hot=.2);serp(s,[(-.30,1.05),(-.55,.55),(-.20,.20),(.30,.25),(.42,-.10),(.10,-.22)],.36,BD,.8,'#ff5a1a');dragon(s,.10,-.38,.66,-.75,BD,1.,'#ff6a1a','#ffe27a',True,1,'gold',.40);s.lines(ring(0,.80,.80,.03,0,TAU,.24),'#ffb04a',1.2,1.);s.sparks(34,0,.2,1.05,'#ffc07a',1.7,dirf=-PI/2)
@ic('blaise_e',*B1)
def _(s):
    s.bg((0,0),rays=.9);flames(s,0,.70,.9,6,FB,1.5,1.2,5);A=T(shield(1.12,1.32),0,.04);s.obj(cut(T(shield(1.28,1.48),0,.04),T(shield(1.06,1.26),0,.03)),'gold',w=.06,glow=.7,gc='#ff7a1a');s.obj(T(shield(1.08,1.28),0,.03),BD,w=.2,dome=.8,sh=.2,glow=.5,gc='#ff5a10')
    dragon(s,.02,.06,.50,-.05,BD,1.2,'#ff6a1a','#ffe27a',False,1,'gold',.1);s.star(-.38,-.44,.4,'#fff',1.4,.2);s.sparks(26,0,0,1.05,'#ffc07a',1.5,r0=.6)
@ic('blaise_r',*B1)
def _(s):
    s.bg((0,.2),rays=.7);magic(s,0,.52,.96,9,2,'#ff8a2a',1.,.30)
    for i in sorted(range(9),key=lambda i:sin(i*TAU/9+.17)):a=i*TAU/9+.17;x,y=cos(a)*.78,.50+sin(a)*.24;k=.72+.30*sin(a);s.fire([(x,y+.05),(x+.03,y-.36*k),(x-.02,y-.86*k)],.30*k,1.,i,FB,tur=.4,hot=.35)
    s.fire([(0,.52),(.03,-.2),(-.02,-.98)],.42,1.1,12,FB,tur=.4,hot=.4);s.star(0,.36,.6,'#fff0c0',1.3,.1);s.sparks(32,0,.2,1.05,'#ffc07a',1.7,dirf=-PI/2)
@ic('blaise_u',*B1)
def _(s):
    s.bg((.1,-.1),rays=1.1)
    for i,(o,w) in enumerate([(0,.64),(.36,.20),(-.36,.20)]):s.fire([(.18,.0+o*.6),(-.35,.25+o),(-1.1,.65+o)],w,1.1,i*3+4,FB,tur=.45,hot=.25)
    dragon(s,.10,-.12,1.02,-.24,BD,1.2,'#ff6a1a','#fff0a0',True,1,'gold',.50);s.glow(.60,.02,.34,'#ffd070',1.8)
    for i in range(3):s.fire([(.62,.04),(.92,.30+i*.10),(1.10,.62+i*.16)],.26,1.2,i+20,FB,tur=.35,hot=.5)
    s.star(.70,.02,.6,'#fff',1.6,.2);s.sparks(38,0,0,1.1,'#ffc07a',1.8)

# ---------------------------------------------------------------- Hắc Bạch Vô Thường
W1=('#cfe8ff','#ffd86a');W2=('#ff3a2a','#c8a060');PAP=['#6a4a10','#a87a20','#dcb04a','#f6dc8a','#fff6cc','#ffffff'];LAQ=['#0a0204','#2a0608','#5a1012','#a02a22','#e07a5a','#ffe0c8'];IRN=['#0a0a10','#24242e','#4a4a58','#8a8a9a','#d0d2dc','#ffffff'];SOU=('#ffffff','#bfe8ff','#4a9ae0','#0a1a4a')
def glyph(ch,sz,x=0,y=0,face='Noto Serif CJK TC'):
    def f(c):
        c.select_font_face(face,0,1);c.set_font_size(sz);e=c.text_extents(ch);c.move_to(x-e[2]/2-e[0],y-e[3]/2-e[1]);c.text_path(ch);c.fill()
    return f
def tali(s,x,y,rot,sc=1.,ch='敕',glow=.6):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(rrect(-.20,-.52,.40,1.04,.02)),PAP,w=.03,k=1.15,glow=glow,gc='#ffb03a',nzk=.12,sh=.6);s.flat(A(U(rrect(-.17,-.49,.34,.022,.0),rrect(-.17,.468,.34,.022,.0),rrect(-.17,-.49,.018,.98,.0),rrect(.152,-.49,.018,.98,.0))),'#a81018',1.,.95);s.flat(A(glyph(ch,.27,0,-.27)),'#b00c18',1.,1.);s.flat(A(line([(.0,-.06),(-.09,.02),(.09,.10),(-.09,.18),(.09,.26),(0,.34),(0,.42)],.030,False)),'#b00c18',1.,1.)
def lantern(s,x,y,sc=1.,glow=1.,rot=0.):
    A=lambda f:T(f,x,y,rot,sc);s.glow(x,y,.62*sc,'#bfe4ff',1.2);s.obj(A(smooth([(-.16,-.34),(.16,-.34),(.34,-.12),(.35,.08),(.17,.34),(-.17,.34),(-.35,.08),(-.34,-.12)])),['#5a7a9a','#9ac4e8','#d8f0ff','#ffffff','#ffffff','#ffffff'],w=.16,k=1.2,glow=glow,gc='#8fd0ff')
    for q in(-.22,-.08,.08,.22):s.obj(A(line([(q*.55,-.33),(q*1.45,0),(q*.55,.33)],.018)),LAQ,w=.01,sh=.2)
    for yy in(-.39,.35):s.obj(A(rrect(-.21,yy-.015,.42,.075,.02)),'gold',w=.03,sh=.3)
    for i in(-1,0,1):s.obj(A(taper([(i*.07,.40),(i*.10,.56),(i*.09,.78-.06*abs(i))],.045,.02)),LAQ,w=.02,glow=.3,gc='#ff3a2a')
def hookf(s,x,y,rot,sc=1.,glow=.8,gc='#ff3a2a'):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(taper([(0,-.62),(0,-.20),(.02,.16),(.16,.46),(.44,.52),(.62,.30),(.58,.04),(.44,-.12)],.20,.02,70,prof=lambda t:1.25-.7*abs(t-.55)-.95*max(0,t-.72)*3.2)),IRN,w=None,prof='chisel',k=1.8,glow=glow,gc=gc,env=.9);s.obj(A(ring(0,-.74,.13,.055)),IRN,w=.03,k=1.3)
def chainf(s,pts,sc=1.,n=12,glow=.3):
    P=np.array(_cr(pts,120));d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i in range(n):
        t=(i+.5)/n*d[-1];x=np.interp(t,d,P[:,0]);y=np.interp(t,d,P[:,1]);x2=np.interp(t+.02,d,P[:,0]);y2=np.interp(t+.02,d,P[:,1]);r=math.atan2(y2-y,x2-x)
        if i%2:s.obj(T(rrect(-.085*sc,-.018*sc,.17*sc,.036*sc,.016*sc),x,y,r),IRN,w=.014,k=1.2,glow=glow,gc='#ff3a2a',sh=.5)
        else:s.obj(T(cut(rrect(-.115*sc,-.070*sc,.23*sc,.14*sc,.068*sc),rrect(-.075*sc,-.030*sc,.15*sc,.06*sc,.028*sc)),x,y,r),IRN,w=.022*sc,k=1.3,glow=glow,gc='#ff3a2a',sh=.6)
def _cr(p,n):
    p=[(float(a),float(b)) for a,b in p];p=[p[0]]+p+[p[-1]];o=[];m=len(p)-3
    for k in range(n):
        q=k/(n-1)*m;i=min(int(q),m-1);t=q-i;a,b,c,d=p[i:i+4];o.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return o
@ic('wuchang_b',*W1)
def _(s):
    s.bg((-.2,-.1),rays=.6)
    for x,y,k,sd in((-.52,.62,.8,3),(.40,.72,.7,7)):s.fire([(x,y),(x+.05,y-.4*k),(x-.08,y-.95*k)],.42*k,1.1,sd,SOU,tur=.4,hot=.4)
    hookf(s,.34,.02,.55,.88,.7);lantern(s,-.26,-.10,1.05,1.,-.12);s.star(-.26,-.18,.6,'#fff',1.2,.1);s.sparks(26,0,0,1.05,'#cfe8ff',1.6)
@ic('wuchang_q',*W1)
def _(s):
    s.bg((0,.1),rays=.8,c='#4a3a10');magic(s,0,.05,.96,8,3,'#ffcf6a',.9)
    for x,y,r,k in((-.62,.16,-.62,.86),(.62,.16,.62,.86),(-.32,-.02,-.30,1.02),(.32,-.02,.30,1.02),(0,-.06,0,1.22)):tali(s,x,y,r,k,glow=.6)
    s.star(.02,-.56,.5,'#fff',1.4,.2);s.sparks(26,0,0,1.05,'#ffe08a',1.6)
@ic('wuchang_e',*W1)
def _(s):
    s.bg((0,0),rays=.7)
    for i in range(3):s.slash(0,0,.98,i*TAU/3,i*TAU/3+1.5,.16,c0='#ffffff',c1='#8fd0ff' if i%2 else '#ff5a4a',c2='#101a3a',k=.9,seed=i,back=.6)
    R=.66;s.obj(circ(0,0,R*1.13),'gold',w=.07,k=1.3,glow=.5);wh=lambda c:(c.arc(0,0,R,-PI/2,PI/2),c.arc(0,R/2,R/2,PI/2,PI*1.5),c.arc_negative(0,-R/2,R/2,PI/2,-PI/2),c.close_path(),c.fill());s.obj(circ(0,0,R),['#020103','#060509','#0e0c14','#1c1824','#3a3444','#b0a8c0'],w=.25,dome=.5,k=.8,env=.15,spec=.5,sh=0,glow=.15,gc='#ff3a2a');s.obj(wh,['#7a8aa8','#b8c8e0','#e4eefa','#ffffff','#ffffff','#ffffff'],w=.2,k=1.1,sh=.3,glow=.4,gc='#8fd0ff');s.obj(circ(0,-R/2,.12),'white',w=.05,sh=0,glow=1.,gc='#8fd0ff');s.obj(circ(0,R/2,.12),['#200','#600','#a01010','#ff3a2a','#ff9a7a','#fff'],w=.05,sh=0,glow=1.,gc='#ff3a2a');s.star(-.40,-.46,.45,'#fff',1.4,.2);s.sparks(24,0,0,1.05,'#ffffff',1.5,r0=.7)
@ic('wuchang_r',*W1)
def _(s):
    s.bg((0,.3),rays=.7);magic(s,0,.58,.94,7,2,'#8fd0ff',.9,.28)
    for i in range(7):a=i/7*TAU+.3;s.fire([(cos(a)*.70,.60+sin(a)*.20),(cos(a+.5)*.62,.20+sin(a)*.16),(cos(a+1.)*.46,-.20)],.26,1.,i,SOU,tur=.45,hot=.3)
    s.fire([(0,.62),(.05,.0),(-.03,-.92)],.66,1.1,12,SOU,tur=.4,hot=.3)
    for x,y,k in((-.60,-.24,.52),(.60,-.30,.52),(0,-.46,.70)):lantern(s,x,y,k,.9)
    s.sparks(34,0,.2,1.05,'#cfe8ff',1.7,dirf=-PI/2)
def gate(s,x,y,sc,op=1.):
    A=lambda f:T(f,x,y,0,sc);s.flat(A(rrect(-.52,-.34,1.04,1.10,.02)),'#04020a',1.,1.);s.glow(x,y+.22*sc,.72*sc,'#ff4a2a',1.2);s.glow(x,y+.22*sc,.40*sc,'#bfe4ff',1.5)
    for sd in(-1,1):
        s.obj(A(poly([(sd*.52,-.34),(sd*.30,-.24),(sd*.30,.86),(sd*.52,.76)])),LAQ,w=.02,k=1.1,glow=.3,gc='#ff3a2a')
        for i in range(4):
            for j in(0,1):s.obj(A(circ(sd*(.46-.09*j),-.14+i*.24+.02*j,.026)),'gold',w=.02,sh=.2)
        s.obj(A(rrect(sd*.62-.07,-.42,.14,1.24,.02)),LAQ,w=.05,k=1.2,glow=.2);s.obj(A(rrect(sd*.62-.10,.72,.20,.12,.02)),'stone' if 0 else 'gold',w=.03);s.obj(A(rrect(sd*.62-.085,-.30,.17,.05,.01)),'gold',w=.02,sh=.3)
    s.obj(A(rrect(-.84,-.50,1.68,.13,.02)),LAQ,w=.04,k=1.2);R=[(-1.10,-.70),(-.70,-.60),(0,-.56),(.70,-.60),(1.10,-.70),(.88,-.92),(.55,-.86),(0,-.84),(-.55,-.86),(-.88,-.92)];s.obj(A(smoothish(R) if 0 else poly(R)),['#06070c','#14161f','#2a2f3e','#4a5268','#9aa4bc','#ffffff'],w=.08,k=1.4,glow=.2);s.obj(A(line([(-1.12,-.70),(-.70,-.60),(0,-.56),(.70,-.60),(1.12,-.70)],.045)),'gold',w=.02,k=1.3,glow=.4)
    s.obj(A(rrect(-.15,-.80,.30,.44,.02)),'gold',w=.03,k=1.2);s.flat(A(rrect(-.115,-.765,.23,.37,.01)),'#160608',1.,1.);s.flat(A(glyph('鬼',.25,0,-.58)),'#ffd86a',1.2,1.)
@ic('wuchang_u',*W1)
def _(s):
    s.bg((0,.2),rays=1.2,c='#5a1410');gate(s,0,.06,.92)
    for i in range(6):a=-1.1+i*.44;s.fire([(sin(a)*.95,.95),(sin(a)*.55,.55),(sin(a)*.12,.22)],.13,1.,i,SOU if i%2 else ('#ffe0c0','#ff7a4a','#c01a10','#3a0404'),tur=.4)
    s.star(0,.28,.7,'#ffffff',1.4,.0);s.sparks(34,0,.2,1.05,'#ffd0a0',1.7)
@ic('wuchang_q2',*W2)
def _(s):
    s.bg((-.2,-.2),rays=.7,c='#6a0c0c');chainf(s,[(1.15,1.05),(.80,.62),(.62,.10),(.20,-.10),(-.10,-.34)],1.15,11,.35);hookf(s,-.26,-.02,1.05+PI/2*0+.55,1.12,1.);s.star(-.62,.30,.6,'#fff',1.6,.3);s.sparks(30,-.2,0,1.05,'#ff9a7a',1.7)
@ic('wuchang_r2',*W2)
def _(s):
    s.bg((0,.1),rays=.9,c='#6a0c0c');magic(s,0,.08,.98,8,3,'#ff4a3a',.9)
    for i in range(4):a=i*PI/4+.2;p=(cos(a)*1.25,sin(a)*1.25+.06);chainf(s,[p,(p[0]*.4,p[1]*.4+.05),(-p[0]*.4,-p[1]*.4+.05),(-p[0],-p[1])],.86,17,.35)
    s.glow(0,.04,.42,'#ff5a3a',1.8);s.obj(T(star(8,.36,.45),0,.04),IRN,w=None,prof='chisel',k=1.7,glow=1.,gc='#ff3a2a');s.star(0,.04,.7,'#fff',1.6,.2);s.sparks(30,0,0,1.05,'#ff9a7a',1.7)
