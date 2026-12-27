from motif import *
from ic1 import ic,I
from ic3 import skull

K1=('#4dffe8','#ffcf6a')
def handp(l,w): return U(poly([(-w*.30,.12),(-w*.42,-l*.42),(0,-l*.34),(w*.42,-l*.42),(w*.30,.12)]),poly([(-w*.10,-l*.3),(-w*.5,-l*.60),(0,-l),(w*.5,-l*.60),(w*.10,-l*.3)]),circ(0,.10,w*.30))
@ic('kairon_b',*K1)
def _(s):
    s.bg((.2,-.1),rays=.5,c='#17b8a8')
    for i,(x,y,r,k) in enumerate([(-.48,.05,.75,.55),(.30,.62,.85,.55),(-.12,.44,.78,1.12)]):
        d=V2(r-PI/2);s.ribbon([(x-d[0]*.9*k,y-d[1]*.9*k),(x,y),(x+d[0]*.9*k,y+d[1]*.9*k)],.30*k,'#fff',s.c1,'#0a4a5a',.8,tp=(.8,.05),st=1.,seed=i);s.obj(T(cut(handp(1.35,.44),circ(0,.10,.06)),x,y,r,k),'gold',w=None,prof='chisel',k=1.8,glow=.8,env=.9)
    s.star(.62,-.44,.5,'#fff',1.8,.3);s.sparks(26,0,0,1.05,'#ffe0a0',1.6)
@ic('kairon_q',*K1)
def _(s):
    s.bg((0,0),rays=.6,c='#17b8a8');clockf(s,0,.02,.52,'gold','dark',-.9,.9,.4);q=np.hypot(X,Y);s.im+=s.c1*(((np.clip(q/.90,0,1)**5)*(q<.90)*.75+np.exp(-np.abs(q-.90)*60)*1.4)[...,None])
    s.slash(0,0,.86,PI*1.02,PI*1.55,.16,c1='#c8fff8',k=.9,back=0);s.slash(0,0,.86,PI*.08,PI*.40,.10,c1='#c8fff8',k=.6,back=0);s.glow(-.42,-.50,.14,'#ffffff',1.8)
    for x,y,r in[(.74,-.72,.12),(.86,-.44,.06),(-.80,.70,.10),(-.92,.44,.05)]: s.lines(ring(x,y,r,.018),s.c1,1.2,1.);s.glow(x-r*.4,y-r*.4,r*.3,'#fff',1.4)
    s.sparks(24,0,0,1.05,'#ffe0a0',1.4)
@ic('kairon_e',*K1)
def _(s):
    s.bg((0,0),rays=.6,c='#17b8a8')
    for sg in(0,1):
        t=np.linspace(PI*.30+sg*PI,-PI*.55+sg*PI,40);P=np.stack([.80*np.cos(t),.80*np.sin(t)],-1);s.ribbon(P,.24,'#fff',s.c1,'#0a4a5a',1.1,tp=(.5,.02),st=.9,seed=sg+3);e=P[-1];d=P[-1]-P[-3];a=math.atan2(d[1],d[0])+PI/2;s.obj(T(poly([(0,-.28),(.24,.12),(0,.02),(-.24,.12)]),e[0],e[1],a),ramp(s.c1),w=None,prof='chisel',k=1.6,glow=1.)
    clockf(s,0,0,.46,'gold','dark',.9,-1.1,.6);s.star(-.2,-.28,.35,'#fff',1.4,.3);s.sparks(26,0,0,1.05,'#ffe0a0',1.5,dirf=lambda x,y:math.atan2(y,x)-PI/2)
@ic('kairon_r',*K1)
def _(s):
    s.bg((0,0),rays=.9,c='#17b8a8');q=np.hypot(X/.62,Y/.86);a=np.arctan2(Y/.86,X/.62);n=nz(a/TAU+q*.55,q*.35-a/TAU,1.5,45);M=ss(1.0,.97,q);s.im=s.im*(1-M[...,None])+hx('#02121a')*M[...,None];s.im+=s.c1*(M*ss(.42,.8,n)*(.25+q**2)*1.3)[...,None]+(M*np.exp(-(q/.30)**2)*2.0)[...,None]*hx('#d8fff8')
    R=cut(T(circ(0,0,1),0,0,0,1,.76,.98),T(circ(0,0,1),0,0,0,1,.60,.83));s.obj(R,'gold',w=.07,glow=.9,bump=s.groove(U(*[T(line([(0,-.70),(0,-1.)],.03,False),0,0,i*TAU/20,1,1,1) for i in range(20)]),1.5))
    for i in range(8): b=i*TAU/8;s.obj(T(T(poly([(0,-.11),(.06,0),(0,.05),(-.06,0)]),cos(b)*.68,sin(b)*.905,b+PI/2,1.),0,0),ramp(s.c1),w=None,prof='chisel',k=1.5,glow=.4)
    s.lines(T(ring(0,0,.40,.02),0,0,0,1,.7,.95),'#bffff4',.9,1.);s.star(0,0,.6,'#fff',1.6,0);s.sparks(30,0,0,1.05,'#ffe0a0',1.5,r0=.7)
@ic('kairon_u',*K1)
def _(s):
    s.bg((0,0),rays=1.4,c='#17b8a8');s.lines(U(ring(0,0,.97,.02),*[line([tuple(V2(i*TAU/60,.92)),tuple(V2(i*TAU/60,.97))],.014,False) for i in range(60)]),s.c1,1.1,.9);clockf(s,0,0,.80,'gold','dark',0.,0.02,.9)
    q=np.random.default_rng(5)
    for i in range(7): a=q.uniform(0,TAU);P=[(0,0)];p=np.zeros(2);[P.append(tuple(p:=p+V2(a+q.uniform(-.5,.5),.17))) for _ in range(5)];s.lines(line(P,.014,False),'#eafffb',1.6,1.2)
    s.star(0,0,.9,'#fff',2.,0,8);s.sparks(34,0,0,1.05,'#ffe0a0',1.6,r0=.6)
O1=('#ff3df2','#8a5bff')
@ic('ozrath_b',*O1)
def _(s):
    s.bg((.2,-.15),rays=.7)
    for o,w in((0,.40),(.20,.10),(-.20,.10)): s.ribbon([(-1.1+o,1.05+o),(-.4+o*.8,.4+o*.8),(.25+o*.3,-.2+o*.3)],w,'#fff',s.c1,'#4a10b0',.9,tp=(.85,.05),st=1.,seed=int(o*10)+4)
    orb(s,.22,-.18,.50,'#ff3df2','#ffd0ff',.8,3);eye(s,.22,-.18,.42,'#ff3df2',-.3,.62,1,'dark');s.star(.50,-.52,.45,'#fff',1.6,.3);s.sparks(28,0,0,1.05,None,1.5)
@ic('ozrath_q',*O1)
def _(s):
    s.bg((0,0),rays=1.);magic(s,0,0,.94,7,2,'#c88bff',.9)
    for i in range(12): a=i*TAU/12;s.ribbon([(cos(a)*.60,sin(a)*.42),(cos(a+.12)*.80,sin(a+.12)*.66),(cos(a+.05)*1.05,sin(a+.05)*.98)],.10,'#fff',s.c1,'#5a10c0',.7,tp=(.1,.8),seed=i)
    eye(s,0,0,.84,s.h1,0,.60,1,'dark',None,.9)
    for r in(-PI/4,PI/4): chain(s,(-cos(r)*1.02,-sin(r)*1.02),(cos(r)*1.02,sin(r)*1.02),12,.92,'steel',rim=1.6,start=0 if r>0 else 1)
    s.obj(T(poly([(0,-.22),(.17,0),(0,.22),(-.17,0)]),0,0),ramp('#8a5bff'),w=None,prof='chisel',k=1.5,glow=1.,gc='#ff9af8');s.star(0,0,.5,'#fff',1.6,0);s.sparks(22,0,0,1.05,None,1.3,r0=.7)
def vmask(s,x,y,sc,mat,rot=0,glow=.6,gc=None,mood=1,eyec=None,cr=False):
    """mặt nạ sân khấu"""
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(smooth([(0,-.70),(.34,-.66),(.54,-.36),(.52,.06),(.36,.44),(.12,.72),(0,.76),(-.12,.72),(-.36,.44),(-.52,.06),(-.54,-.36),(-.34,-.66)])),mat,w=.30*sc,k=1.15,glow=glow,gc=gc,nzk=.10,bump=-s.groove(A(U(line([(0,-.10),(-.03,.12),(0,.20)],.07),line([(-.40,-.30),(-.24,-.38),(-.08,-.28)],.05),line([(.40,-.30),(.24,-.38),(.08,-.28)],.05))),2.2))
    H=[T(smooth([(-.17,.0),(-.05,-.09),(.12,-.05),(.18,.03),(.04,.08),(-.10,.07)]),sd*.24,-.12,0,1,sd,1) for sd in(-1,1)]+[lambda c:(c.move_to(-.27,.34+(-.02 if mood>0 else .16)),c.curve_to(-.12,.36+.12*mood,.12,.36+.12*mood,.27,.34+(-.02 if mood>0 else .16)),c.curve_to(.14,.42+.30*mood,-.14,.42+.30*mood,-.27,.34+(-.02 if mood>0 else .16)),c.close_path(),c.fill())]
    m=mk(A(U(*H)));s.flat(m,'#06000c');
    if eyec:
        for sd in(-1,1): s.glow(x+cos(rot)*sd*.24*sc+sin(rot)*.11*sc,y+sin(rot)*sd*.24*sc-cos(rot)*.11*sc,.09*sc,eyec,2.6)
@ic('ozrath_e',*O1)
def _(s):
    s.bg((0,0),rays=.6);M=['#140424','#4a1a6a','#9a58c8','#d8a8f0','#fbeaff','#ffffff']
    for x,k,a in[(-.58,.62,.55),(.58,.62,.55)]:
        im=s.im.copy();vmask(s,x,-.02,k,M,x*.25,.4,s.h2,1,'#ff3df2');s.im=im*(1-a)+s.im*a;s.lines(T(ring(0,0,.60,.012,0,TAU,1.2),x,-.02),s.c1,.35,.8)
    vmask(s,0,.02,.92,M,0,1.,s.h1,1,'#ff3df2')
    for i in range(9): y=-.9+i*.225;s.im[int((y*.5+.5)*S):int((y*.5+.5)*S)+3]*=1.35
    s.obj(T(eyeshape(.15,.09),0,-.42),'dark',w=.03);s.glow(0,-.40,.07,'#ff3df2',3.);s.star(.40,-.50,.4,'#fff',1.6,.3);s.sparks(26,0,0,1.05,None,1.5)
@ic('ozrath_r',*O1)
def _(s):
    s.bg((-.4,-.3),rays=1.);G=['#0a0810','#2e2a38','#625c6c','#9c96a0','#d8d2d0','#ffffff']
    s.ribbon([(-.55,-.40),(.1,.12),(1.2,1.05)],.62,'#fff',s.c1,'#4a10b0',1.1,tp=(.12,.02),st=.9,fu=.7,fv=.7);s.ribbon([(-.55,-.40),(1.2,1.05)],.16,'#fff','#ffb0fb',None,1.2,tp=(.05,.02),st=.3)
    eye(s,-.42,-.36,.52,s.h1,-.35,.64,1,'dark',None,1.2,(.12,.12));q=np.random.default_rng(2)
    for x,y,r in[(.44,.18,.17),(.70,.52,.20),(.24,.58,.17),(.80,.10,.12),(.48,.84,.15),(.02,.80,.11),(.90,.82,.13)]: shardrock(s,x,y,r,int(x*30+y*50)+50,G,9,glow=.5)
    s.sparks(26,.4,.4,.9,None,1.4);s.star(-.42,-.36,.6,'#ffd0ff',1.0,.3)
@ic('ozrath_u',*O1)
def _(s):
    s.bg((0,-.2),rays=1.1);
    for x,y in[(-.62,-.50),(.64,-.46),(-.70,.10),(.72,.14)]: s.ribbon([(x,y),(x*.5,.5),(x*.3,1.15)],.16,'#fff',s.c1,'#4a10b0',.55,tp=(.08,.1),st=.8,seed=int(x*20))
    s.ribbon([(0,-.12),(0,1.2)],.42,'#fff',s.c1,'#4a10b0',.9,tp=(.05,.02),st=.9,fu=.7)
    for x,y,r,g in[(-.66,-.56,.30,(.2,.3)),(.66,-.52,.32,(-.2,.3)),(-.76,.06,.22,(.3,.2)),(.78,.10,.22,(-.3,.2)),(0,-.80,.22,(0,.4)),(-.40,.40,.16,(.2,.1)),(.42,.42,.16,(-.2,.1)),(-.32,-.86,.14,(.1,.4)),(.34,-.86,.14,(-.1,.4))]: eye(s,x,y,r,s.h1 if (x*7)%2>.6 else '#b06bff',x*.3,.62,1,'dark',None,.4,g)
    eye(s,0,-.18,.56,s.h1,0,.66,1,'dark',None,1.3,(0,.10));s.sparks(30,0,.2,1.05,None,1.5)
Z1=('#ffd76a','#8fa0ff');NB='#3a4ad8'
@ic('astraea_b',*Z1)
def _(s):
    s.bg((.2,-.15),rays=.6,c=NB)
    for o,w,c in((0,.40,'#ffc84a'),(.22,.12,'#8fa0ff'),(-.22,.12,'#8fa0ff')): s.ribbon([(-1.1+o,1.05+o),(-.4+o*.8,.4+o*.8),(.2+o*.3,-.16+o*.3)],w,'#fff',c,'#2a2a90',.8,tp=(.85,.05),st=1.,seed=int(o*10)+4)
    s.obj(T(star(4,.62,.30),.22,-.18,.18),'gold',w=None,prof='chisel',k=1.8,glow=1.,gc='#ffd76a',env=.9);s.obj(T(star(4,.34,.34),.22,-.18,.18+PI/4),'gold',w=None,prof='chisel',k=1.6,sh=.4);s.star(.22,-.18,.8,'#fff',1.4,.18);s.sparks(34,0,0,1.05,'#ffe8b0',1.6)
@ic('astraea_q',*Z1)
def _(s):
    s.bg((0,0),rays=.6,c=NB)
    for i in range(3): t=np.linspace(i*TAU/3,i*TAU/3+3.4,44);r=np.linspace(1.12,.40,44);s.ribbon(np.stack([r*np.cos(t),r*np.sin(t)*.80],-1),.26,'#fff','#8f7bff' if i%2 else '#ffb84a','#2a1a90',.8,tp=(.4,.05),st=1.,fu=1.2,fv=.7,seed=i)
    q=np.hypot(X,Y)/.36;D=ring(0,.0,.66,.11,0,TAU,.22,-.25);m=mk(D);n=ss(.25,.75,nz(An/TAU,Rr*.6,1.3,55));s.im+=hx('#ffc05a')*((m*(.5+1.1*n)+blur(m,.05)*.8)[...,None]);s.im*=(ss(.98,1.06,q)*.985+.015)[...,None];s.im+=hx('#ffe0a0')*(np.exp(-np.abs(q-1.04)*22)*(q>.98)*2.4)[...,None]
    fr=m*((Y+X*.25)>.02)*(q<1.05);s.im+=hx('#ffc05a')*((fr*(.7+1.2*n))[...,None])+(fr*.25)[...,None]
    for x,y,r in[(-.72,-.52,.09),(.76,.50,.11),(.60,-.66,.07),(-.66,.66,.08)]: shardrock(s,x,y,r,int(x*30)+60,'stone',6)
    s.sparks(36,0,0,1.05,'#ffe8b0',1.5,dirf=lambda x,y:math.atan2(y,x)+2.2)
@ic('astraea_e',*Z1)
def _(s):
    s.bg((0,0),rays=.6,c='#7a4ae0');s.smoke(np.exp(-(np.hypot(X*.8,(Y-X*.4)*1.2)/.8)**4),'#3a2aa0',1.,7,.6,hi='#ff9ae0',a=.85)
    s.ribbon([(-1.0,.70),(-.5,.45),(0,.05),(.45,-.38)],.26,'#fff','#ffd76a','#5a3ad0',1.,tp=(.8,.05),st=.9)
    for x,y,r,k in[(-.62,.52,.30,.35),(-.20,.22,.38,.6)]: s.obj(T(star(4,r,.28),x,y,.1),'gold',w=None,prof='chisel',k=1.6,glow=.5,a=k)
    s.obj(T(star(4,.56,.26),.40,-.36,.1),'gold',w=None,prof='chisel',k=1.8,glow=1.2,gc='#ffd76a');s.lines(U(ring(.40,-.36,.52,.018),ring(.40,-.36,.42,.010)),'#ffe9b0',1.2,1.);s.star(.40,-.36,.9,'#fff',2.0,.1);s.sparks(40,0,0,1.05,'#ffe8b0',1.6,ln=(.003,.03),sz=(.008,.02))
@ic('astraea_r',*Z1)
def _(s):
    s.bg((0,0),rays=.5,c=NB);P=[(-.78,-.52),(-.36,-.70),(.02,-.36),(.44,-.56),(.72,-.10),(.40,.34),(.62,.76),(-.10,.26),(-.52,.62)];L=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(5,7),(7,2),(7,8)]
    for a,b in L: s.ribbon([P[a],((P[a][0]+P[b][0])/2,(P[a][1]+P[b][1])/2),P[b]],.045,'#fff','#ffc84a','#5a3ad0',1.2,tp=(.02,.02),st=.4)
    for i,(x,y) in enumerate(P): r=[.17,.12,.20,.13,.17,.22,.15,.18,.16][i];s.obj(T(star(4,r,.30),x,y,.1),'gold',w=None,prof='chisel',k=1.6,glow=.9,gc='#ffd76a');s.star(x,y,r*2.4,'#fff',1.2,.1)
    s.lines(U(ring(0,0,.95,.012),ring(0,0,.88,.007)),'#8fa0ff',.8,.8);s.sparks(60,0,0,1.05,'#dfe4ff',1.3,ln=(.002,.012),sz=(.006,.014),r0=.05)
@ic('astraea_u',*Z1)
def _(s):
    s.bg((0,0),rays=2.,c='#ffb84a')
    for r,k,w in((.92,.8,.10),(.70,1.,.08)): s.slash(0,0,r,0,TAU*.999,w,c1='#ffb84a',c2='#a03aa0',k=k,back=0,head=1.)
    for i in range(18): a=i*TAU/18+.08;l=1.2 if i%3==0 else .85+.1*(i%2);s.ribbon([tuple(V2(a,.18)),tuple(V2(a+.03,.6)),tuple(V2(a+.05,l))],.13 if i%3==0 else .07,'#fff','#ffc84a' if i%2 else '#ff8a5a','#7a2ad0',1.,tp=(.05,.9),st=.8,seed=i)
    s.obj(star(8,.44,.52),'gold',w=None,prof='chisel',k=1.5,glow=1.6,gc='#ffe09a');s.glow(0,0,.34,'#fff6e0',2.4);s.star(0,0,1.1,'#fff',2.2,0,8);s.sparks(50,0,0,1.1,'#ffe8c0',1.7)
