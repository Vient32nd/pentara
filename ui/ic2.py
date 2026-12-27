from motif import *
from ic1 import ic,I,GS

A1=('#2fa8ff','#ff2638');RB=ramp('#ff2638','#200004');BB=ramp('#2fa8ff','#041028')
def rocket(s,x,y,rot,sc,fl=1.):
    d=V2(rot-PI/2);s.fire([(x-d[0]*.34*sc,y-d[1]*.34*sc),(x-d[0]*.75*sc,y-d[1]*.75*sc),(x-d[0]*1.35*sc,y-d[1]*1.35*sc)],.20*sc*fl,1.1,int(abs(x*50)+abs(y*30)),('#ffffff','#9fe0ff','#2f8cff','#0a1a6a'),tur=.25,hot=.6)
    A=lambda f:T(f,x,y,rot,sc)
    for sd in(-1,0,1): s.obj(A(poly([(sd*.10-.03,.05),(sd*.26-.02*(sd==0),.30),(sd*.24+.02*(sd==0),.42),(sd*.08+.03*(sd==0),.34)])),'dark',w=.03)
    s.obj(A(smooth([(-.13,.34),(-.14,0),(-.11,-.26),(.11,-.26),(.14,0),(.13,.34)])),'steel',w=.12,bump=s.groove(A(U(line([(-.2,-.10),(.2,-.10)],.018),line([(-.2,.20),(.2,.20)],.018))),1.4));s.obj(A(smooth([(-.115,-.24),(-.07,-.46),(0,-.60),(.07,-.46),(.115,-.24)])),RB,w=.10,glow=.5,gc=s.h2)
@ic('axiom_b',*A1)
def _(s):
    s.bg((.35,-.25),rays=.7);A=lambda f:T(f,-.10,.22,.90,1.)
    s.obj(A(rrect(-.30,-.10,.60,1.4,.08)),'dark',w=.10,bump=s.groove(A(U(line([(-.3,.2),(.3,.2)],.03),line([(-.3,.5),(.3,.5)],.03))),2.));s.obj(A(rrect(-.36,-.36,.72,.34,.08)),'steel',w=.08,glow=.3);s.obj(A(rrect(-.24,-.62,.48,.30,.06)),'steel',w=.07)
    for sd in(-1,1): s.lines(A(line([(sd*.20,.05),(sd*.20,.9)],.03,False)),s.c1,1.4,1.)
    s.lines(A(line([(-.24,-.20),(.24,-.20)],.04,False)),s.c1,1.6,1.);s.obj(A(circ(0,.34,.11)),RB,w=.10,glow=.7,gc=s.h2)
    s.glow(.50,-.28,.55,'#6fd0ff',1.7);orb(s,.50,-.27,.33,'#2fa8ff',k=1.3);s.star(.50,-.27,.75,'#fff',2.,.1);s.bolt((.3,-.1),(.95,-.75),'#8fd8ff',.8,.2,.02,3);s.sparks(26,.45,-.25,.8)
@ic('axiom_q',*A1)
def _(s):
    s.bg((0,-.1),c='#c01028',rays=.7);H=poly([(-.72,-.62),(-.30,-.86),(.30,-.86),(.72,-.62),(.80,-.05),(.52,.42),(.22,.80),(-.22,.80),(-.52,.42),(-.80,-.05)]);s.facets(H,'dark',n=16,seed=4,k=.9,glow=.4,gc=s.h1,edge=.9)
    s.obj(poly([(.0,-.86),(.30,-.86),(.72,-.62),(.80,-.05),(.52,.42),(.22,.80),(0,.80)]),'steel',w=.12,bump=s.groove(U(line([(.1,-.8),(.2,-.35),(.75,-.25)],.025,False),line([(.2,.35),(.6,.25)],.025,False),line([(.12,.5),(.12,.78)],.025,False)),1.8))
    s.dim(mk(rrect(-.66,-.26,1.32,.34,.12)),.9)
    for sd in(-1,1):
        x=sd*.34;s.glow(x,-.09,.30,'#ff3040',1.6);s.ribbon([(x,-.09),(x+sd*.35,.25),(x+sd*.9,.85)],.17,'#fff','#ff2638','#7a0010',1.3,tp=(.03,.02),st=.5);s.obj(circ(x,-.09,.12),RB,w=.10,glow=1.3,gc='#ff2638',sh=0);s.star(x,-.09,.55,'#ffd0d0',1.8,0)
    s.lines(U(line([(.12,-.55),(.45,-.50),(.6,-.36)],.022,False),line([(.2,.5),(.36,.36)],.02,False)),s.c1,1.3,1.);s.sparks(20,0,.2,1.05,'#ff9aa0',1.5)
@ic('axiom_e',*A1)
def _(s):
    s.bg((0,0),rays=.8);HX=[(cos(i*PI/3+PI/6)*.27*1.735*(j+.5*(k%2))+0,0) for i,j,k in[(0,0,0)]];q=.25
    for r in range(-3,4):
        for c in range(-4,5):
            x=(c+.5*(r%2))*q*1.74;y=r*q*1.5;d=math.hypot(x,y)
            if d>.93: continue
            M=mk(ngon(6,q*.93,-PI/2,x,y));a=.55 if (r+c)%3 else .8;s.im+=s.c1*(M*(.10+.42*d**2)*a)[...,None];s.lines(mk(ngon(6,q*.95,-PI/2,x,y))-mk(ngon(6,q*.85,-PI/2,x,y)),s.c1,.45+.8*d**2,.6)
    s.lines(ring(0,0,.95,.05),'#bfe8ff',1.4,1.3);s.slash(0,0,1.0,PI*1.05,PI*1.65,.22,c1=s.h1,k=.9)
    A=lambda f:T(f,0,.06);s.obj(A(lambda c:(c.set_line_width(.24),c.new_sub_path(),c.arc(0,0,.34,0,PI),c.line_to(-.34,-.40),c.move_to(.34,0),c.line_to(.34,-.40),c.set_line_cap(cairo.LINE_CAP_BUTT),c.stroke())),RB,w=.09,glow=.9,gc=s.h1);s.obj(A(U(rrect(-.46,-.52,.24,.17,.02),rrect(.22,-.52,.24,.17,.02))),'silver',w=.06)
    for sd in(-1,1): s.bolt((sd*.34,-.48),(sd*.75,-.95),'#9fe0ff',.8,.25,.02,2,sd+3)
    s.bolt((-.30,-.50),(.30,-.50),'#dff4ff',1.,.35,.024,3,8);s.sparks(26,0,0,1.05,None,1.5,r0=.7)
@ic('axiom_r',*A1)
def _(s):
    s.bg((.3,-.3),rays=.5)
    for x,y,r,k in[(-.55,-.42,.62,.62),(.55,.52,.55,.62),(-.05,.02,.70,1.),(.34,-.55,.50,.60),(-.50,.40,.85,.58)]: rocket(s,x,y,r,k)
    s.star(.42,-.42,.35,'#fff',1.4,.3);s.sparks(24,0,0,1.05,None,1.4,dirf=2.3)
@ic('axiom_u',*A1)
def _(s):
    s.bg((0,.2),rays=1.);
    for r,k in((.95,.8),(.66,1.2),(.36,1.5)): s.lines(ring(0,.70,r,.04*k,0,TAU,.30),s.c1,k,1.1)
    s.ribbon([(0,-1.3),(0,-.2),(0,.72)],.55,'#fff',s.c1,'#0a30a0',1.5,tp=(.02,.05),st=.8,fu=.7);s.ribbon([(0,-1.3),(0,.72)],.20,'#fff','#bfe8ff',None,1.3,tp=(.02,.04),st=.2)
    for i in range(12): a=PI+i*PI/11;s.ribbon([(cos(a)*.2,.70),(cos(a)*.9,.70+sin(a)*.62)],.09,'#fff',s.c1,None,.9,tp=(.1,.8),seed=i)
    A=lambda f:T(f,0,-.62,.0,1.);s.obj(A(U(rrect(-.92,-.13,.52,.26,.03),rrect(.40,-.13,.52,.26,.03))),BB,w=.03,bump=s.groove(A(U(*[line([(sd*(.45+i*.115),-.13),(sd*(.45+i*.115),.13)],.018,False) for sd in(-1,1) for i in range(5)],line([(-.92,0),(.92,0)],.014,False))),1.2),glow=.4)
    s.obj(A(rrect(-.46,-.04,.92,.08,.03)),'steel',w=.03);s.obj(A(poly([(-.22,-.24),(.22,-.24),(.30,.0),(.20,.24),(-.20,.24),(-.30,.0)])),'steel',w=.08);s.obj(A(circ(0,.02,.14)),RB,w=.12,glow=1.2,gc=s.h2);s.star(0,-.60,.4,'#ffd0d0',1.3)
    s.glow(0,.66,.7,'#dff4ff',1.2,2.4);s.sparks(40,0,.6,1.1,None,1.7,dirf=lambda x,y:math.atan2(y-.75,x))
F1=('#ff7a2a','#ffd05a');OB=['#080308','#24101a','#5a2a2a','#9a5a40','#ffb060','#fff0c0']
@ic('ignara_b',*F1)
def _(s):
    s.bg((.2,-.1),rays=.6,c='#c8380e');s.fire([(.30,-.22),(.05,.08),(-.35,.45),(-1.0,1.0)],.60,.95,1,tur=.5,hot=.15);s.fire([(.34,-.26),(.15,.0),(-.1,.25),(-.6,.70)],.40,.9,4,tur=.4,hot=.5)
    s.fire([(.62,-.52),(.30,-.62),(-.02,-.42),(-.08,-.10),(.16,.10)],.20,.9,9,tur=.3,hot=.2);s.glow(.30,-.24,.22,'#fff0b0',1.2);s.sparks(46,.0,.1,1.05,'#ffb04a',1.8,ln=(.005,.05))
@ic('ignara_q',*F1)
def _(s):
    s.bg((0,.4),rays=.6,c='#c8380e')
    for i,(x,h,w,k) in enumerate([(-.60,1.05,.34,.85),(.60,1.15,.34,.85),(0,1.75,.58,1.)]):
        y=.78 if x else .90;s.fire([(x,y),(x+.03,y-h*.35),(x-.03,y-h*.7),(x+.05,y-h)],w,k,i*3+1,tur=.42,hot=.45,tp=(.02,.5))
        for j in range(5): shardrock(s,x+(j-2)*w*.42,y+.07-(j%2)*.05,.11+.02*(j%3),i*7+j,OB,6,glow=.3,gc='#ff5a12')
    s.lines(U(line([(-1,.95),(-.7,.88),(-.35,.97),(0,.93),(.4,.98),(.7,.89),(1,.96)],.03)),'#ffb02a',1.6,1.2);s.sparks(44,0,.1,1.1,'#ffc05a',1.8,dirf=-PI/2,ln=(.005,.06))
@ic('ignara_e',*F1)
def _(s):
    s.bg((.3,.1),rays=.4,c='#c8380e')
    for i,(y,w,k) in enumerate([(.55,.34,1.),(.18,.26,.9),(-.18,.20,.8),(-.50,.14,.7)]): s.fire([(.42-i*.05,y*.8+.05),(.0,y+.03),(-.5,y+.10),(-1.1,y+.06)],w,k,i+2,tur=.40,hot=.2)
    B=lambda f:T(f,.36,.12,-.30,.92);M=smooth([(-.26,-.62),(.20,-.62),(.22,-.10),(.36,.10),(.80,.26),(.86,.46),(.30,.50),(-.24,.48),(-.32,.10)]);s.obj(B(M),['#0a0408','#3a1016','#8a2a1a','#d86a2a','#ffc070','#fff2d0'],w=.16,k=1.1,glow=.8,gc='#ff6a1a',bump=s.groove(B(U(line([(-.3,-.30),(.24,-.26)],.03),line([(-.3,.02),(.30,.04)],.03),line([(.18,.12),(.40,.30),(.34,.5)],.03))),2.))
    s.obj(B(poly([(-.34,.44),(.90,.40),(.92,.56),(-.34,.60)])),'gold',w=.05);s.obj(B(poly([(-.32,-.74),(.26,-.74),(.22,-.56),(-.28,-.56)])),'gold',w=.05);s.obj(B(poly([(-.04,-.50),(.14,-.24),(-.02,.06),(-.18,-.24)])),'gold',w=None,prof='chisel',k=1.6)
    for i in range(3): s.obj(B(taper([(-.26,-.40+i*.24),(-.52,-.46+i*.24),(-.78,-.62+i*.22)],.16-.02*i,.0)),'gold',w=None,prof='chisel',k=1.4,glow=.3,gc='#ffb02a')
    s.sparks(36,-.2,.1,1.1,'#ffc05a',1.8,dirf=PI)
@ic('ignara_r',*F1)
def _(s):
    s.bg((0,-.05),rays=.9,c='#c8380e')
    for sd in(-1,1):
        for i in range(8):
            t=i/7;a=(-1.35+t*1.75);l=1.02*(1-.42*t);x0,y0=sd*.10,-.02+t*.10;e=(x0+sd*cos(a)*l,y0+sin(a)*l);m_=(x0+sd*cos(a+.35)*l*.55,y0+sin(a-.05)*l*.62);s.fire([(x0,y0),m_,e],.19,.85,i+3+sd*9,tur=.22,hot=.25,tp=(.1,.7))
    for i in range(5): a=(i-2)*.28;s.fire([(0,.25),(sin(a)*.42,.62),(sin(a*1.4)*.85,1.02)],.15,.9,i+30,tur=.25,hot=.2)
    s.obj(smooth([(0,-.60),(.10,-.48),(.09,-.30),(.19,-.05),(.15,.22),(0,.42),(-.15,.22),(-.19,-.05),(-.09,-.30),(-.10,-.48)]),['#5a1004','#c04008','#ff8a1a','#ffd04a','#fff2b0','#ffffff'],w=.14,glow=1.2,gc='#ff8a1a',bump=s.groove(U(*[line([(-.14+j*.02,-.12+j*.12),(0,-.02+j*.12),(.14-j*.02,-.12+j*.12)],.02) for j in range(4)]),1.2))
    s.obj(T(smooth([(-.02,-.10),(.10,-.06),(.12,.06),(0,.12),(-.12,.06),(-.10,-.06)]),0,-.62),['#7a1a04','#d85a0a','#ffa02a','#ffe06a','#fff6c8','#ffffff'],w=.10,sh=0);s.obj(poly([(-.05,-.56),(.05,-.56),(0,-.42)]),'gold',w=None,prof='chisel',k=1.6)
    for a in(-.4,0,.4): s.fire([(sin(a)*.05,-.70),(sin(a)*.22,-.92),(sin(a*1.3)*.40,-1.08)],.08,1.,int(a*10)+50,tur=.2,hot=.4)
    for sd in(-1,1): s.glow(sd*.05,-.62,.035,'#ffffff',3.)
    s.sparks(40,0,0,1.1,'#ffc05a',1.8,ln=(.005,.05))
@ic('ignara_u',*F1)
def _(s):
    s.bg((0,-.2),rays=1.5,c='#ff5a12')
    for i in range(16): a=i*TAU/16+.1;s.fire([(cos(a)*.42,-.22+sin(a)*.42),(cos(a+.16)*.66,-.22+sin(a+.16)*.66),(cos(a+.26)*(.92+.12*(i%2)),-.22+sin(a+.26)*(.92+.12*(i%2)))],.20,.85,i+2,tur=.3,hot=.2)
    s.glow(0,-.22,.66,'#ffd05a',1.2);D=mk(circ(0,-.22,.46));q=np.hypot(X,Y+.22)/.46;s.obj(D,['#050005','#1c0406','#5a0c06','#b0300a','#ff8a2a','#ffe0a0'],w=.10,sh=0,nzk=.5,dome=.8,ol=0,env=.2);s.im+=hx('#ffb02a')*(np.exp(-np.abs(q-1)*26)*3.2)[...,None]+hx('#fff0c0')*(np.exp(-np.abs(q-1)*70)*3)[...,None]
    s.lines(U(line([(-.3,-.35),(-.1,-.2),(-.18,.0),(.02,.12)],.02,False),line([(.1,-.55),(.05,-.35),(.25,-.25),(.2,-.02)],.018,False)),'#ff7a1a',1.4,1.)
    for i in range(7): x=-.9+i*.3;s.fire([(x,1.05),(x+.04,.80),(x-.04,.52+.1*(i%2))],.17,.9,i+40,tur=.35,hot=.2)
    s.sparks(40,0,0,1.1,'#ffd08a',1.8,ln=(.005,.05))
S1=('#8fdcff','#ffffff');IC=ramp('#58b4f0','#081a50');SMK=lambda s:s.smoke(ss(.35,1.0,Y)*.8,'#8fc8f8',.5,2,.6,a=.75)
def flake(s,x,y,r,c='#e8f8ff',k=1.2,rot=0,w=.05,solid=True):
    L=[]
    for i in range(6):
        a=i*PI/3
        L.append(T(U(line([(0,0),(0,-1)],w*1.2,False),*[line([(sd*l,-h-l*.75),(0,-h),(0,-h)],w,False) for sd in(-1,1) for h,l in((.34,.20),(.58,.24),(.80,.13))]),0,0,a))
    A=T(U(*L,ngon(6,.20,0)),x,y,rot,r)
    if solid: s.obj(A,IC,w=.03*r+.012,k=1.4,glow=.6,rim=1.4)
    s.lines(T(U(*[T(line([(0,0),(0,-1)],w*.35,False),0,0,i*PI/3) for i in range(6)]),x,y,rot,r),c,k*.6,.9)
@ic('tuyet_b',*S1)
def _(s):
    s.bg((.25,-.2),rays=.5,c='#3a86e0');s.ribbon([(-1.1,1.05),(-.5,.5),(.1,-.05),(.4,-.32)],.42,'#fff','#6fc4ff','#1a4ac0',.9,tp=(.85,.05),st=1.,fu=.7,fv=.6)
    s.cryst(-.50,.62,.72,.78,.17,IC,tip=1.5,seed=2);s.cryst(-.02,.72,.80,.62,.14,IC,tip=1.5,seed=3);s.cryst(-.34,.40,.78,1.50,.34,IC,tip=1.4,seed=1,glow=.6);s.star(.70,-.60,.55,'#fff',2.,.4);s.smoke(np.clip(ss(.3,1.1,Y-X*.6),0,1)*.6,'#8fc8f8',.6,3,.6,a=.6);s.sparks(30,0,0,1.05,'#e8f8ff',1.5)
@ic('tuyet_q',*S1)
def _(s):
    s.bg((.2,-.2),rays=.5,c='#3a86e0')
    for o,w in((.0,.30),(.28,.10),(-.28,.10)): s.ribbon([(-1.1+o*.7,1.1+o*.7),(-.3+o*.8,.3+o*.8),(.6+o*.3,-.6+o*.3)],w,'#fff','#6fc4ff','#1a4ac0',.8,tp=(.8,.1),st=1.,seed=int(o*10)+4)
    s.obj(T(rrect(-.04,-.1,.08,1.5,.03),.02,.0,PI/4),IC,w=.04,glow=.3)
    for a,l,w in((-.75,.46,.16),(.75,.46,.16)): s.cryst(.06,-.04,PI/4+a,l,w,IC,tip=1.3,seed=int(a*9)+9)
    s.cryst(.0,.02,PI/4,1.12,.34,IC,tip=1.3,seed=5,glow=.8);s.obj(circ(.02,.0,.10),ramp('#ffffff','#2a6ad0'),w=.09,sh=0,glow=.8);s.star(.74,-.74,.6,'#fff',2.2,.2);flake(s,-.52,-.50,.26);s.sparks(30,0,0,1.05,'#e8f8ff',1.5)
@ic('tuyet_e',*S1)
def _(s):
    s.bg((0,0),rays=.9,c='#3a86e0')
    for i in range(12): a=i*TAU/12+.13;s.cryst(cos(a)*.50,sin(a)*.50,a+PI/2,.44+.14*(i%2),.17,IC,tip=1.2,seed=i,glow=.15)
    s.obj(circ(0,0,.60),IC,w=.12,glow=.7,k=1.1,dome=.8,a=1.);s.obj(ring(0,0,.60,.07),'silver',w=.035,sh=.3);s.dim(mk(circ(0,0,.50)),.35);flake(s,0,0,.44);s.slash(0,0,.56,PI*1.05,PI*1.75,.2,c1='#bfe8ff',k=.8,back=0);s.star(-.36,-.40,.4,'#fff',1.8,.3);s.sparks(26,0,0,1.05,'#e8f8ff',1.5,r0=.8)
@ic('tuyet_r',*S1)
def _(s):
    s.bg((0,0),rays=.3,c='#3a86e0')
    for i,(r,a0,w) in enumerate([(1.0,.3,.26),(.80,2.4,.24),(.62,4.4,.20)]):
        t=np.linspace(a0,a0+3.6,40);rr=r*(1-.22*np.linspace(0,1,40));s.ribbon(np.stack([rr*np.cos(t),rr*np.sin(t)*.9],-1),w,'#fff','#8fd4ff','#1a4ac0',.8,tp=(.5,.2),st=1.,fu=1.4,fv=.7,seed=i,side=1)
    flake(s,0,0,.60,rot=.15);q=np.random.default_rng(3)
    for i in range(9): a=q.uniform(0,TAU);d=q.uniform(.68,.98);s.cryst(cos(a)*d,sin(a)*d,a+2.2,.30,.09,IC,tip=1.5,seed=i,glow=.2)
    s.star(0,0,.5,'#fff',1.6);s.sparks(60,0,0,1.1,'#f0fbff',1.5,ln=(.003,.03),sz=(.008,.022),r0=.1)
@ic('tuyet_u',*S1)
def _(s):
    s.bg((0,.1),rays=.8,c='#3a86e0')
    for x,y,r,L,w,sd in[(-.55,.80,-.62,.95,.28,1),(.58,.82,.60,1.0,.28,2),(-.30,.84,-.30,1.30,.32,3),(.34,.86,.27,1.42,.32,4),(-.72,.95,-.95,.62,.22,7),(.8,.95,.95,.62,.22,8),(.02,.92,-.02,1.68,.44,5)]: s.cryst(x,y,r,L,w,IC,seed=sd,glow=.4)
    s.dim(mk(smooth([(0,-.24),(.09,-.12),(.07,.02),(.17,.12),(.14,.50),(.08,.80),(-.08,.80),(-.14,.50),(-.17,.12),(-.07,.02),(-.09,-.12)])),.62);SMK(s);s.star(0,-.72,.6,'#fff',2.2,0);s.star(-.45,-.20,.3,'#dff4ff',1.4,.4);s.sparks(30,0,0,1.05,'#e8f8ff',1.4)
U1=('#2effd5','#1c2a3a');SK=['#030a0c','#0c2226','#1f4a4c','#4a8a86','#a8e8dc','#ffffff']
@ic('umbra_b',*U1)
def _(s):
    s.bg((.2,-.1),rays=.4,c='#12a890')
    for i,(x,y,r,k) in enumerate([(-.42,-.22,.95,.62),(.42,.42,1.05,.62),(.12,-.10,1.0,1.)]):
        d=V2(r-PI/2);s.ribbon([(x-d[0]*1.3,y-d[1]*1.3),(x-d[0]*.5,y-d[1]*.5),(x+d[0]*.4*k,y+d[1]*.4*k)],.26*k,'#dffff6',s.c1,'#04302c',.9,tp=(.85,.05),st=1.,seed=i);A=lambda f:T(f,x,y,r,k)
        s.obj(A(rrect(-.045,.10,.09,.42,.03)),'dark',w=.03,bump=s.groove(A(U(*[line([(-.05,.16+j*.08),(.05,.13+j*.08)],.02) for j in range(5)])),1.));s.obj(A(ring(0,.60,.075,.05)),'steel',w=.025);s.obj(A(poly([(0,-.78),(.17,-.10),(.07,.12),(-.07,.12),(-.17,-.10)])),SK,w=None,prof='chisel',k=1.9,glow=.7,env=.9,rim=1.5)
    s.star(.62,-.42,.45,'#d8fff6',1.7,.3);s.sparks(24,0,0,1.05,None,1.3)
@ic('umbra_q',*U1)
def _(s):
    s.bg((0,0),rays=.5,c='#12a890');s.smoke(np.exp(-(Rr/.75)**4)*.95,'#063a38',.9,4,.7,hi='#2ad8bc',a=.8)
    for r in(-.72,.72): sword(s,-sin(r)*.20,cos(r)*.30+.10,r,1.05,1.05,.24,kind=2,mat=SK,gmat='steel',glow=.8)
    s.slash(0,.1,.92,PI*1.08,PI*1.92,.26,c1=s.h1,c2='#04302c',k=.9,back=.2);s.slash(0,-.1,.92,PI*.08,PI*.92,.26,c1=s.h1,c2='#04302c',k=.9,seed=3,back=.2);s.star(0,-.16,.6,'#d8fff6',2.,0);s.sparks(28,0,0,1.05,None,1.4)
@ic('umbra_e',*U1)
def _(s):
    s.bg((0,-.1),rays=.4,c='#12a890');s.obj(smooth([(0,-.88),(.34,-.72),(.52,-.34),(.56,.10),(.86,.60),(1.0,1.15),(-1.0,1.15),(-.86,.60),(-.56,.10),(-.52,-.34),(-.34,-.72)]),SK,w=.26,k=1.15,glow=.7,nzk=.2,rim=1.8,lift=-.22,edge=.1,spec=.3,bump=s.groove(U(line([(.30,.3),(.42,.7),(.45,1.1)],.05),line([(-.30,.3),(-.42,.7),(-.45,1.1)],.05),line([(.1,.5),(.14,1.1)],.04),line([(-.1,.5),(-.14,1.1)],.04)),4.))
    s.flat(mk(smooth([(0,-.62),(.26,-.44),(.34,-.10),(.22,.22),(0,.38),(-.22,.22),(-.34,-.10),(-.26,-.44)])),'#010606');
    for sd in(-1,1): E=mk(T(poly([(-.13,.02),(.10,-.07),(.13,.02),(.0,.055)]),sd*.14,-.10,0,1,sd,1));s.lines(E,s.c1,2.6,1.8,1.)
    e=ss(.05,.85,X*.55+Y*.65+.2+(nz(X*.4,Y*.4,1.5,33)-.5)*1.4);s.im=s.im*(1-e[...,None]*.9)+hx('#02100f')*e[...,None];s.smoke(e*.9,'#0a4a46',.9,6,.7,hi='#2ae0c4',a=.75);s.sparks(40,.25,.3,.9,None,1.6,ln=(.004,.03))
@ic('umbra_r',*U1)
def _(s):
    s.bg((.2,.2),rays=.4,c='#12a890');s.ribbon([(-1.0,-.9),(-.4,-.45),(.1,-.05),(.6,.45)],.42,'#aefff0','#17b89c','#04302c',.6,st=1.,tp=(.5,.1));chain(s,(-1.0,-.94),(.16,.14),7,1.,'steel',rim=1.5)
    K=T(U(taper([(0,-.12),(.02,.18),(.24,.50),(.52,.42),(.62,.10)],.17,.02,prof=lambda t:1.-.86*t**1.6),taper([(0,.2),(-.16,.42),(-.34,.40)],.13,.0),circ(0,-.10,.12)),.30,.28,-.42,1.12);s.obj(K,'steel',w=None,prof='chisel',k=1.6,glow=.9,env=.9,rim=1.8)
    s.smoke(np.clip(ss(.3,1.,Y)*ss(1.,.1,X),0,1)*.7,'#0a4a44',.8,3,.6,hi='#3affe0');s.star(.90,.12,.4,'#d8fff6',1.8,.2);s.sparks(24,.3,.3,1.0,None,1.3)
@ic('umbra_u',*U1)
def _(s):
    s.bg((0,-.15),rays=.9,c='#12a890');D=mk(circ(0,-.12,.60));s.im+=s.c1*((np.exp(-np.abs(np.hypot(X,Y+.12)/.60-1)*9)*1.5)[...,None]);s.im*=(1-D*.97)[...,None];moon(s,0,-.12,.62,-.75,mat=SK,gl=.8,o=.24,q=.90)
    q=np.random.default_rng(2)
    for i in range(6):
        a=-PI/2+(i-2.5)*.62;p=V2(a+PI,1.02);x,y=p[0],p[1]*.86-.0;r=math.atan2(-.12-y,0-x)+PI/2;sword(s,x*.72,y*.72,r,.62,1.0,.24,kind=2,mat=SK,gmat='steel',glow=.6)
    for i in range(5): x=-.64+i*.32;y=.02+.12*abs(i-2)-.30;[s.lines(mk(T(poly([(-.07,.01),(.05,-.04),(.07,.01),(0,.03)]),x+sd*.055,y+.02,0,.9,sd,1)),s.c1,2.,1.4,1.) for sd in(-1,1)]
    s.smoke(ss(.45,1.05,Y)*.8,'#063a38',.8,4,.6,hi='#2ad8bc');s.sparks(30,0,0,1.05,None,1.4)
