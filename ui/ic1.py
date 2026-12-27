from motif import *
I={}
def ic(k,c1,c2,**kw):
    def d(f):
        def g():
            s=Ic(c1,c2,sum(map(ord,k))%97+1);f(s);return s
        g.__module__=f.__module__;I[k]=g;return g
    return d
R1=('#4db8ff','#ffe2a0')
@ic('rhen_b',*R1)
def _(s):
    s.bg((.25,-.2),rays=.7);s.ribbon([(-1.1,1.0),(-.6,.62),(-.1,.25),(.3,-.15)],.36,'#fff',s.c1,'#1540a0',1.,tp=(.8,.05),st=1.,fu=.7,fv=.5)
    s.ribbon([(-1.1,.55),(-.6,.35),(-.15,.12),(.2,-.1)],.12,'#fff',s.c1,None,.9,tp=(.8,.1));s.ribbon([(-.75,1.1),(-.3,.65),(.05,.3),(.25,.05)],.10,'#fff','#ffe2a0',None,.8,tp=(.8,.1))
    seal(s,.18,-.14,.62,rot=.2,sq=.96);s.star(-.02,-.50,.42,'#fff',1.4,.3);s.sparks(24,.2,-.1,1.05)
@ic('rhen_q',*R1)
def _(s):
    s.bg((0,0),rays=.8)
    for i in range(5):
        a=-PI/2+i*TAU/5+.12;p=V2(a,.60);o=V2(a+.9,.15);s.ribbon([tuple(o),tuple(V2(a+.45,.36)),tuple(p)],.16,'#fff',s.c1,'#1540a0',.9,tp=(.7,.05),st=1.,seed=i)
    s.glow(0,0,.45,'#4db8ff',.8);s.star(0,0,.7,'#dff4ff',1.8,.2)
    for i in range(5): a=-PI/2+i*TAU/5+.12;p=V2(a,.60);seal(s,p[0],p[1],.27,rot=a+.4,gl=.7)
    s.sparks(30,0,0,1.05)
@ic('rhen_e',*R1)
def _(s):
    s.bg((0,0),rays=1.);magic(s,0,0,.92,5,2,None,.7,rot=.2);A=T(shield(1.02,1.22),0,.04)
    s.obj(A,'gold',w=.10,glow=.8,k=1.2);s.obj(T(shield(.80,.98),0,.03),ramp('#2f7fe0','#04103a'),w=.16,sh=.4,dome=.8);seal(s,0,-.02,.30,gl=.4)
    for sd in(-1,1): s.obj(T(taper([(.10,.36),(.26,.18),(.33,-.18)],.05,.0),0,.04,0,1,sd,1),'gold',w=None,prof='chisel',k=1.4)
    s.star(-.33,-.42,.4,'#fff',1.6,.2);s.sparks(24,0,0,1.05,r0=.6)
@ic('rhen_r',*R1)
def _(s):
    s.bg((0,.55),rays=.9,c='#ffb24a');
    for x in(-.5,-.2,.15,.45): s.ribbon([(x*1.05,-1.1),(x,-.6),(x*.9,-.1)],.14,'#fff','#ffe2a0',None,.7,tp=(.9,.05),st=1.,seed=x)
    L=poly([(-.62,-.18),(.02,.06),(.02,.62),(-.56,.34)]);Rf=poly([(.02,.06),(.62,-.18),(.56,.34),(.02,.62)]);Tp=poly([(-.62,-.18),(0,-.40),(.62,-.18),(.02,.06)])
    s.outl(mk(U(L,Rf,Tp)),.8,.03);s.obj(Tp,'gold',w=.05,lift=.12,glow=.6,gc='#ffd27a');s.obj(L,'gold',w=.05,lift=.0,sh=0);s.obj(Rf,'gold',w=.05,lift=-.26,sh=0)
    M=lambda f:(lambda c:(c.save(),c.transform(cairo.Matrix(.60,.27,0,.60,-.29,.215)),f(c),c.restore()));N=lambda f:(lambda c:(c.save(),c.transform(cairo.Matrix(.58,-.27,0,.60,.31,.215)),f(c),c.restore()))
    s.lines(M(U(ring(0,0,.34,.03),gram(5,2,.31,.035))),'#fff0b8',1.5,1.1);s.lines(N(U(ring(0,0,.34,.03),gram(5,2,.31,.035))),'#ffd070',1.0,.9)
    s.obj(U(T(circ(0,0,.24,1,.62),0,-.24),taper([(0,-.22),(-.02,-.42),(.02,-.56)],.24,.20)),'gold',w=.10,k=1.2);s.obj(smooth([(-.30,-.62),(-.16,-.84),(.10,-.90),(.32,-.74),(.26,-.54),(0,-.48),(-.22,-.50)]),'gold',w=None,k=1.1,dome=.6);s.obj(circ(.04,-.70,.10),ramp(s.c1),w=.09,sh=0,glow=.8,gc=s.h1)
    for i in range(9): a=PI+i*PI/8;s.ribbon([(cos(a)*.35,.62+sin(a)*.05),(cos(a)*.95,.72+sin(a)*.42)],.10,'#fff','#ffc25a','#8a3008',.9,tp=(.1,.8),seed=i)
    s.glow(0,.58,.9,'#ffd27a',.9,2.6);s.sparks(34,0,.5,1.0,'#ffe2a0',1.6,dirf=-PI/2)
@ic('rhen_u',*R1)
def _(s):
    s.bg((0,.05),rays=1.2);magic(s,0,.58,.90,5,2,'#ffe2a0',1.2,.34)
    for i,x in enumerate((-.72,-.40,0,.40,.72)): k=1.25 if x==0 else .8;s.ribbon([(x*.95,-1.2),(x,-.2),(x,.62-abs(x)*.12)],.17*k,'#fff',s.c1 if x else '#ffe2a0','#1540a0',1.0*k,tp=(.05,.12),st=.9,fu=.5,seed=i)
    s.glow(0,.1,.75,'#ffe9b0',.9);seal(s,0,.02,.52,rot=0,gl=1.);s.star(0,.02,.9,'#fff',1.5,0,4);s.sparks(40,0,.3,1.1,'#ffe9b8',1.6,dirf=-PI/2)
R2=('#4dffa0','#c8b48a');GS=['#070b0c','#232c2a','#4d5a52','#87917f','#c9c7a8','#fffbe2']
def fist(s,x,y,sc,rot=0,mat=GS,glow=.4,crack=True):
    A=lambda f:T(f,x,y,rot,sc);q=np.random.default_rng(3);s.facets(A(smooth([(-.34,.18),(.34,.18),(.44,.62),(.40,1.1),(-.40,1.1),(-.44,.62)])),mat,n=10,seed=1,k=1.,glow=glow)
    for i in range(4): xx=-.48+i*.245;s.facets(A(rrect(xx,-.34+abs(i-1.5)*.035,.24,.52,.10)),mat,n=6,seed=10+i,k=1.25,edge=.9)
    for i in range(4): xx=-.47+i*.24;s.facets(A(rrect(xx,-.50+abs(i-1.4)*.045,.235,.30,.10)),mat,n=6,seed=20+i,k=1.3,edge=1.,lift=.10)
    s.facets(A(smooth([(-.52,.02),(-.10,.06),(.14,.16),(.10,.33),(-.20,.36),(-.50,.30)])),mat,n=7,seed=31,k=1.2,edge=1.,lift=.05)
    if crack: s.lines(A(U(line([(-.36,-.46),(-.30,-.30),(-.38,-.12),(-.26,.04)],.022,False),line([(.12,-.5),(.18,-.3),(.08,-.16),(.16,0)],.02,False),line([(.30,.25),(.12,.5),(.24,.75)],.024,False),line([(-.1,.42),(-.22,.62),(-.08,.8)],.02,False))),s.c1,1.3,1.)
@ic('grumak_b',*R2)
def _(s):
    s.bg((0,-.1),rays=.8);rays_o(s,0,-.12,.55,1.25,14,'#b8ffd8',.055,.5,.1);fist(s,0,.02,1.05,-.08)
    for i in range(9): a=PI*1.02+i*PI/8.2;p=V2(a,.86);shardrock(s,p[0],p[1]-.02,.09+.03*(i%3),i+3,GS,6)
    s.star(-.36,-.50,.42,'#e8fff2',1.4,.3);s.sparks(26,0,-.2,1.05)
@ic('grumak_q',*R2)
def _(s):
    s.bg((0,.6),rays=.6);s.glow(0,.8,1.0,'#2fe88a',.7,1.8)
    for x,y,r,L,w,k in[(-.70,.96,-.42,.80,.30,1),(.74,.96,.45,.85,.30,2),(-.42,1.0,-.22,1.25,.36,3),(.46,1.0,.24,1.30,.36,4),(.02,1.05,.02,1.85,.50,5)]: s.cryst(x,y,r,L,w,GS,tip=1.2,seed=k,glow=.35,inner=1.3,skew=.5)
    s.lines(U(line([(-.05,.9),(.04,.55),(-.06,.25),(.03,-.1)],.026,False),line([(-.46,.95),(-.50,.6),(-.44,.35)],.02,False),line([(.5,.95),(.56,.62),(.50,.36)],.02,False)),s.c1,1.4,1.)
    for i in range(7): shardrock(s,-.95+i*.32,.90-(i%2)*.10,.13+.03*(i%3),i+9,GS,7)
    s.sparks(30,0,.7,1.2,None,1.6,dirf=-PI/2)
@ic('grumak_e',*R2)
def _(s):
    s.bg((0,0),rays=.8);q=np.random.default_rng(5)
    B=T(shield(1.30,1.46),0,.02);s.facets(B,GS,n=30,seed=2,k=1.25,glow=.9,edge=1.);s.obj(cut(T(shield(1.36,1.52),0,.02),T(shield(1.12,1.28),0,.01)),['#0a0d0a','#2a2c1c','#6a6440','#b0a468','#ece2b0','#fffbe6'],w=.07,sh=.3)
    for a,b,c,d in[(-.50,-.52,.5,1),(.46,-.54,-.4,2),(-.40,.34,.8,3),(.50,.10,.2,4),(-.60,-.10,-.5,5),(.14,.58,-.9,6)]:
        for j in range(3): s.obj(T(leaf(.30,.20),a,b,c+j*.8-.8,.9),'leaf',w=None,prof='chisel',k=1.2)
    s.obj(circ(0,-.08,.20),ramp(s.c1,'#022a16'),w=.18,glow=1.4,spec=1.4);s.lines(U(line([(-.2,-.08),(-.42,-.2),(-.52,-.40)],.022),line([(.2,-.08),(.42,-.2),(.52,-.40)],.022),line([(0,.12),(.04,.35),(0,.6)],.022)),s.c1,1.4,1.);s.star(-.06,-.16,.4,'#eafff4',1.6,.3);s.sparks(24,0,0,1.,r0=.7)
@ic('grumak_r',*R2)
def _(s):
    s.bg((0,.4),rays=.5)
    for r,k in((.95,.7),(.66,1.),(.38,1.2)): s.lines(ring(0,.52,r,.05*k,0,TAU,.36),s.c1,.9*k,1.1)
    fist(s,0,-.42,.92,PI,GS,.7);s.glow(0,.42,.7,'#c8ffe0',1.0,2.2)
    for i in range(11): a=PI*1.03+i*PI/10.7;p=V2(a,.80);shardrock(s,p[0],.50+p[1]*.42,.10+.05*(i%3)*.6,i+3,GS,7)
    s.sparks(36,0,.45,1.1,None,1.7,dirf=lambda x,y:math.atan2(y-.7,x))
@ic('grumak_u',*R2)
def _(s):
    s.bg((0,.1),rays=.9);s.ribbon([(-.2,-1.2),(-.1,-.7),(0,-.2)],.9,'#eafff4',s.c1,'#0a4a30',.6,tp=(.9,.05),st=1.)
    M=poly([(-.88,.02),(-.70,-.16),(-.58,-.40),(-.44,-.30),(-.30,-.52),(-.08,-.92),(.08,-.70),(.20,-.50),(.36,-.72),(.56,-.36),(.70,-.18),(.90,.0),(.62,.20),(.40,.52),(.16,.44),(-.04,.80),(-.30,.40),(-.62,.24)]);s.facets(M,GS,n=46,seed=7,k=1.4,edge=1.1,glow=1.,nzk=.3)
    for P in([(-.08,-.92),(.08,-.70),(.14,-.60),(.05,-.62),(-.03,-.52),(-.12,-.62),(-.22,-.56),(-.25,-.60)],[(.36,-.72),(.50,-.47),(.42,-.52),(.35,-.44),(.29,-.60)]): s.facets(poly(P),'white',n=8,seed=3,k=1.,sh=0,edge=.5)
    s.lines(U(line([(-.05,.70),(-.02,.35),(-.18,.10),(-.05,-.2)],.026,False),line([(.35,.45),(.28,.12),(.42,-.1)],.022,False),line([(-.55,.08),(-.40,-.1),(-.48,-.3)],.02,False)),s.c1,1.5,1.1)
    for i in range(8): x=-.9+i*.26;shardrock(s,x,.72+.16*((i*3)%4)/3,.09+.03*(i%3),i+13,GS,6)
    s.glow(0,1.05,.9,'#4dffa0',1.0,2.);s.sparks(30,0,.2,1.1)
R3=('#8dff5a','#ffd1f0')
def leafo(s,x,y,rot,L,w,mat='leaf',glow=.3,k=1.1):
    A=lambda f:T(f,x,y,rot);v=[line([(0,-.02),(0,-L*.94)],.022)]+[line([(0,-L*(.14+i*.13)),(sd*w*.62*(1-abs(i-2.2)*.18),-L*(.28+i*.13))],.013) for i in range(6) for sd in(-1,1)]
    s.obj(A(leaf(L,w)),mat,w=None,prof='round',k=k,glow=glow,bump=s.groove(A(U(*v)),1.5),nzk=.12)
@ic('thorne_b',*R3)
def _(s):
    s.bg((.2,-.1),rays=.5)
    for i,(x,y,r,l) in enumerate([(-.18,.58,.62,.72),(-.50,.12,.86,.66),(-.02,.42,.72,1.12)]):
        d=V2(r-PI/2);s.ribbon([(x-d[0]*.7-.1,y-d[1]*.7),(x-d[0]*.2,y-d[1]*.25),(x+d[0]*l*.6,y+d[1]*l*.6)],.20*l,'#fff',s.c1,'#1f6a10',.9,tp=(.8,.1),st=1.,seed=i);leafo(s,x,y,r,l,l*.46,glow=.5)
    s.star(.68,-.42,.45,'#f4ffd8',1.5,.4);s.sparks(26,.1,0,1.05)
@ic('thorne_q',*R3)
def _(s):
    s.bg((0,.5),rays=.5);magic(s,0,.62,.88,6,1,None,1.,.30)
    P=[[(-.95,1.0),(-.72,.35),(-.30,.10),(-.05,-.35),(-.38,-.68)],[(.95,1.0),(.75,.30),(.28,.16),(.10,-.42),(.46,-.74)],[(-.45,1.1),(-.40,.60),(.10,.35),(.32,-.02),(.10,-.40),(-.10,-.80)],[(.42,1.1),(.42,.66),(-.05,.42),(-.40,.10),(-.60,-.30)],[(0,1.1),(.10,.7),(-.10,.3),(.12,-.1),(.02,-.55)]]
    for i,p in enumerate(P): s.obj(taper(p,.22-.02*i,.02),'wood',w=.09,k=1.2,glow=.35,nzk=.35,rim=1.3)
    for i,(x,y,r) in enumerate([(-.42,-.66,-.6),(.5,-.72,.7),(-.62,-.30,-1.2),(.34,.12,1.1),(-.30,.22,-1.3),(-.12,-.80,-.2)]): leafo(s,x,y,r,.26,.17,glow=.2)
    for x,y in[(-.72,.36),(.72,.32),(.12,.34),(-.38,.12)]: s.obj(T(poly([(-.03,0),(0,-.15),(.03,0)]),x,y,x),'bone',w=None,prof='chisel',k=1.5)
    s.sparks(24,0,.3,1.1,None,1.4,dirf=-PI/2)
@ic('thorne_e',*R3)
def _(s):
    s.bg((0,0),rays=1.,c='#58d24a');PK=['#2a0820','#7a2a5c','#d868a8','#ffb4dc','#ffe6f6','#ffffff'];s.glow(0,0,.8,'#ffd1f0',.5)
    for i in range(6): a=i*TAU/6+.5;leafo(s,cos(a)*.42,sin(a)*.42,a+PI/2,.50,.26,glow=.1)
    for L,n,w,o in((.80,8,.42,0),(.56,8,.34,.39),(.34,6,.26,.1)):
        for i in range(n): a=i*TAU/n+o;s.obj(T(smooth([(0,.02),(w*.5,-L*.45),(w*.36,-L*.86),(0,-L*.94),(-w*.36,-L*.86),(-w*.5,-L*.45)]),0,0,a),PK,w=.13,k=1.1,nzk=.10,sh=.5,rim=.5,rc='#ff8ac8')
    s.obj(circ(0,0,.14),'gold',w=.12,glow=.9,gc='#ffe9a0');s.star(0,-.02,.6,'#fff',1.6,.0);s.sparks(30,0,0,1.05,'#ffe0f4',1.5)
@ic('thorne_r',*R3)
def _(s):
    s.bg((0,.2),rays=.4);tornado(s,0,-.95,.95,.86,.16,None,seed=2,k=1.15);q=np.random.default_rng(4)
    for i in range(15): t=q.uniform();y=-.85+1.7*t;w=(.92-.72*t);x=q.uniform(-1,1)*w;leafo(s,x,y,q.uniform(0,TAU),.20+.10*(1-t),.13,glow=.2)
    s.sparks(26,0,0,1.05,None,1.4,dirf=0.)
@ic('thorne_u',*R3)
def _(s):
    s.bg((0,-.2),rays=1.);s.glow(0,-.25,.8,'#d8ff8a',.7)
    for p,w in[([(0,.95),(-.05,.4),(.04,-.1),(-.02,-.4)],.36),([(-.05,.75),(-.35,.92),(-.75,1.02)],.20),([(.05,.75),(.38,.90),(.80,1.0)],.20),([(0,.10),(-.28,-.15),(-.55,-.30)],.15),([(0,.05),(.30,-.18),(.58,-.28)],.15)]: s.obj(taper(p,w,w*.25),'wood',w=.10,nzk=.4,glow=.2)
    q=np.random.default_rng(8)
    for x,y,r in[(-.58,-.34,.32),(.60,-.32,.32),(-.30,-.58,.36),(.32,-.60,.36),(0,-.72,.36),(0,-.36,.34)]:
        a=[i*TAU/11 for i in range(11)];s.obj(smooth([(x+cos(t)*r*q.uniform(.86,1.1),y+sin(t)*r*q.uniform(.80,1.05)) for t in a]),'leaf',w=.20,k=1.2,nzk=.6,glow=.15,bump=(nz(X*1.6,Y*1.6,1.1,14)-.5)*26)
    s.lines(U(line([(0,.75),(.05,.5),(-.05,.25),(.02,.02)],.03),line([(-.1,.8),(-.4,.94)],.018),line([(.1,.8),(.42,.93)],.018)),'#d8ff8a',1.3,1.1);eye(s,0,.33,.13,'#d8ff5a',glow=.8,lid='wood')
    s.sparks(34,0,-.1,1.1,'#ffd1f0',1.5,dirf=PI/2)
R4=('#5dfff0','#eafffb')
@ic('seiran_b',*R4)
def _(s):
    s.bg((0,.1),rays=.4);s.slash(-.05,.42,1.12,PI*1.05,PI*2.02,.46,ell=.92,rot=.06,c1='#38e8dc',c2='#0b6a90',k=1.15);s.slash(-.05,.60,.86,PI*1.12,PI*1.95,.30,ell=.9,rot=.10,c1='#7dfff4',c2='#0b6a90',k=.6,seed=3)
    sword(s,-.60,.80,.80,1.,1.62,.15,kind=1,glow=.6);s.star(.52,-.32,.5,'#fff',1.8,.5);s.sparks(26,.1,0,1.0,'#a8fff6',1.5,dirf=-.5)
@ic('seiran_q',*R4)
def _(s):
    s.bg((.3,0),rays=.3)
    for i,(y,w,k) in enumerate([(-.5,.05,.6),(-.28,.09,.8),(.30,.09,.8),(.55,.05,.6),(-.7,.03,.4),(.72,.03,.4)]): s.ribbon([(-1.1,y*.7+.25),(0,y*.9+.02),(1.1,y*.7-.28)],w,'#fff',s.c1,None,k,tp=(.5,.3),seed=i)
    s.ribbon([(-1.2,.34),(-.4,.12),(.4,-.10),(1.2,-.36)],.40,'#fff','#38e8dc','#0b6a90',1.2,tp=(.75,.2),st=1.,fu=.6,fv=.6);sword(s,-.52,.16,1.30,1.05,1.40,.17,kind=1,glow=.9)
    s.star(.82,-.25,.7,'#fff',2.4,.25);s.sparks(26,0,0,1.1,'#c8fffa',1.6,dirf=-.28,ln=(.06,.24))
@ic('seiran_e',*R4)
def _(s):
    s.bg((0,0),rays=.3)
    for i,(r,a0,w,x,y,k) in enumerate([(.86,.2,.24,0,.0,1.),(.62,1.9,.20,.02,.02,1.),(.40,3.6,.16,0,0,1.1)]):
        t=np.linspace(a0,a0+4.2,40);rr=r*(1-.28*np.linspace(0,1,40));s.ribbon(np.stack([x+rr*np.cos(t),y+rr*np.sin(t)*.86],-1),w,'#fff',s.c1,'#0b6a90',k,tp=(.5,.12),st=.9,fu=1.4,fv=.6,seed=i,side=1)
    s.glow(0,0,.30,'#eafffb',1.2)
    for sd in(-1,1): wing(s,sd*.04,.16,.62,sd,['#0c3a48','#2a8a96','#6fd8dc','#c8fff8','#ffffff','#ffffff'],7,(.35,1.9),.26,.35)
    s.star(0,-.02,.45,'#fff',1.8);s.sparks(30,0,0,1.05,None,1.4,dirf=lambda x,y:math.atan2(y,x)+PI/2,ln=(.05,.16))
@ic('seiran_r',*R4)
def _(s):
    s.bg((0,.2),rays=.4);tornado(s,-.40,-.95,.90,.52,.10,None,seed=1,k=1.);tornado(s,.42,-.80,.98,.50,.10,None,seed=5,k=1.1,lean=-.15)
    for i,(x,y,r,l) in enumerate([(-.40,-.05,-.5,.55),(.40,.10,.55,.55)]): sword(s,x-sin(r)*.3,y+cos(r)*.3,r,.8,1.0,.17,kind=1,glow=.6)
    s.star(.02,-.35,.45,'#fff',1.4,.4);s.sparks(30,0,0,1.1,None,1.4,dirf=0.)
@ic('seiran_u',*R4)
def _(s):
    s.bg((0,0),rays=1.4);q=np.random.default_rng(6)
    for i in range(9): a=i*PI/9+.15;d=V2(a);n=np.array([-d[1],d[0]])*q.uniform(-.22,.22);s.ribbon([tuple(-d*1.25+n),tuple(n*.6),tuple(d*1.25+n)],.055+.05*(i%3==0),'#fff',s.c1,'#0b6a90',1.1,tp=(.45,.45),st=.5,seed=i)
    s.glow(0,0,.6,'#a8fff6',.9)
    for r in(-.78,.78): sword(s,-sin(r)*.62,.62,r,1.,1.42,.17,kind=1,glow=.8)
    s.star(0,-.02,1.0,'#fff',2.4,0,8);s.sparks(40,0,0,1.1,'#c8fffa',1.6)
