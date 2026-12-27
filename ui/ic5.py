from motif import *
from ic1 import ic,I,GS
from ic4 import vmask

W1=('#9fc0ff','#ffffff');WD=['#141a38','#46558a','#94a8d8','#d8e4fa','#ffffff','#ffffff'];WF=('#ffffff','#d8ecff','#5f9bff','#12206a')
def dragon(s,x,y,sc,rot=0,mat=WD,glow=.8,gc=None,eyec='#4fb8ff',mane=True,flip=1,horn='gold',open_=.0):
    A=lambda f:T(f,x,y,rot,sc,flip,1);gc=s.c1 if gc is None else gc
    if mane:
        for i,(p,w) in enumerate([([(-.30,-.10),(-.78,-.34),(-1.25,-.30)],.24),([(-.32,.06),(-.85,-.02),(-1.35,.10)],.26),([(-.30,.24),(-.80,.30),(-1.20,.52)],.24),([(-.22,.38),(-.60,.58),(-.90,.92)],.20)]): s.obj(A(taper(p,w,.0,prof=lambda t:(1-t)**.7*(.75+.5*sin(PI*min(1,t*1.6))))),mat,w=.10*sc,k=1.1,glow=glow*.4,gc=gc,nzk=.2)
    for p,w in(([(-.06,-.26),(-.42,-.56),(-.78,-.62),(-1.08,-.90)],.15),([(-.18,-.16),(-.52,-.30),(-.82,-.28),(-1.02,-.42)],.10)): s.obj(A(taper(p,w,.0)),horn,w=.07*sc,k=1.2,bump=s.groove(A(U(*[line([(-.2-i*.11,-.70),(-.12-i*.11,-.16)],.018,False) for i in range(8)])),1.),glow=glow*.3,gc=gc)
    J=open_;s.obj(A(T(poly([(-.30,.10),(.06,.14),(.40,.12),(.60,.06),(.66,.14),(.58,.26),(.34,.36),(.02,.40),(-.34,.46)]),-.2,.1,J)),mat,w=.12*sc,k=1.1,glow=glow*.5,gc=gc)
    for i in range(6): s.obj(A(T(poly([(-.030,0),(0,-.11+.008*i),(.030,0)]),.08+i*.095,.155-.012*i+J*(.3+.1*i))),'bone',w=None,prof='chisel',k=1.5,sh=.2)
    s.obj(A(smooth([(-.42,-.12),(-.22,-.30),(.04,-.36),(.20,-.25),(.46,-.24),(.66,-.27),(.78,-.16),(.76,-.02),(.60,.05),(.30,.05),(.04,.10),(-.18,.20),(-.40,.22)])),mat,w=.16*sc,k=1.15,glow=glow,gc=gc,nzk=.14,bump=s.groove(A(U(line([(.12,-.14),(.36,-.11),(.60,-.13)],.028),line([(-.10,.04),(.10,-.02),(.24,.03)],.024),*[ring(-.24+i*.10,-.02+((i*7)%3)*.05-.03,.055,.012,-1.2,1.2) for i in range(4)])),1.6))
    for i in range(6): s.obj(A(T(poly([(-.032,-.01),(0,.12-.010*i),(.032,-.01)]),.14+i*.095,.045)),'bone',w=None,prof='chisel',k=1.5,sh=.2)
    for i in range(3): s.obj(A(poly([(-.12+i*.07,-.33+i*.02),(-.26+i*.05,-.52+i*.03),(-.02+i*.07,-.36+i*.03)])),mat,w=None,prof='chisel',k=1.3)
    s.flat(A(smooth([(-.02,-.17),(.10,-.24),(.24,-.13),(.10,-.10)])),'#02040c');s.lines(A(poly([(.0,-.16),(.10,-.21),(.22,-.13),(.10,-.12)])),eyec,2.8,1.8,1.);s.flat(A(T(circ(0,0,.032,1.4,.8),.66,-.17)),'#050814')
    s.obj(A(taper([(.68,-.10),(.92,-.24),(1.02,-.02),(1.24,-.10)],.035,.0)),mat,w=.02*sc,glow=.4,gc=gc);s.obj(A(taper([(.62,.02),(.84,.16),(.92,.40),(1.14,.44)],.030,.0)),mat,w=.02*sc,glow=.4,gc=gc)
def serp(s,pts,w,mat=WD,glow=.6,gc=None,n=26,fin=True):
    """thân rồng uốn theo đường cong, có vảy và gai lưng"""
    s.obj(taper(pts,w,w*.25,60),mat,w=w*.5,k=1.15,glow=glow,gc=gc,nzk=.10);P=np.array(pts,float);U_=s.uv(_dense(pts))
    u,v=U_;m=mk(taper(pts,w,w*.25,60));sc=np.abs(((u*n+np.abs(v)/w*1.2)%1)-.5)*2;s.im*=(1-m*.38*ss(.75,1.,sc)*(1-ss(.35,.5,np.abs(v)/w)*.0))[...,None]
def _dense(p,n=70):
    P=np.array(p,float);m=len(P);o=[]
    for i in range(n):
        u=i/(n-1)*(m-1);j=min(int(u),m-2);f=u-j;a,b,c,d=P[max(j-1,0)],P[j],P[j+1],P[min(j+2,m-1)];o.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    return o
@ic('drake_b',*W1)
def _(s):
    s.bg((0,.1),rays=.5,c='#3a5ad0');s.slash(-.05,.42,1.12,PI*1.05,PI*2.02,.50,ell=.92,rot=.06,c1='#8fb8ff',c2='#2a3ab0',k=1.1);s.slash(.0,.62,.86,PI*1.12,PI*1.95,.28,ell=.9,rot=.10,c1='#cfe0ff',c2='#2a3ab0',k=.6,seed=3)
    sword(s,-.52,.72,.78,1.06,1.55,.22,WD,'gold','dark',.8,'#9fc0ff');dragon(s,-.38,.58,.20,-.80,glow=.5,mane=False);s.star(.55,-.36,.5,'#fff',1.8,.5);s.sparks(26,.1,0,1.0,'#dfeaff',1.5,dirf=-.5)
@ic('drake_q',*W1)
def _(s):
    s.bg((.3,-.1),rays=.6,c='#3a5ad0')
    for i,(o,w) in enumerate([(0,.60),(.34,.16),(-.34,.16)]): s.fire([(.15,-.05+o*.6),(-.35,.18+o),(-1.1,.55+o)],w,1.,i*3+4,WF,tur=.4,hot=.3)
    dragon(s,.12,-.06,.92,-.30,open_=.42,glow=1.);s.glow(.66,-.02,.28,'#bfe0ff',1.6);s.star(.70,-.04,.5,'#fff',1.4,.2);s.sparks(34,0,0,1.05,'#dfeaff',1.6,dirf=-.35)
@ic('drake_e',*W1)
def _(s):
    s.bg((0,0),rays=.9,c='#3a5ad0');magic(s,0,0,.96,8,3,'#bfd4ff',.8);A=T(shield(1.22,1.44),0,.04);m=mk(A);s.obj(cut(T(shield(1.36,1.58),0,.04),T(shield(1.14,1.36),0,.03)),'gold',w=.06,glow=.7);s.obj(m*mk(T(shield(1.18,1.40),0,.03)),['#0a1030','#22306a','#5a72b8','#a8c0f0','#ffffff','#ffffff'],w=.2,dome=.8,sh=.2)
    M=mk(T(shield(1.10,1.32),0,.03))
    for r in range(8):
        for c in range(-3,4):
            x=(c+.5*(r%2))*.205;y=-.62+r*.175;f=mk(T(smooth([(-.115,-.02),(0,-.06),(.115,-.02),(.10,.13),(0,.24),(-.10,.13)]),x,y))*M
            if f.max()>.5: s.obj(f,WD,w=.10,k=1.2,sh=.55,so=(.01,.03),ol=.35,nzk=.06)
    s.obj(circ(0,-.02,.15),ramp('#4fa8ff'),w=.14,glow=1.2,spec=1.5);s.obj(ring(0,-.02,.17,.04),'gold',w=.02,sh=.3);s.star(-.36,-.46,.4,'#fff',1.6,.3);s.sparks(24,0,0,1.05,None,1.4,r0=.7)
@ic('drake_r',*W1)
def _(s):
    s.bg((0,-.3),rays=.7,c='#3a5ad0');s.ribbon([(0,1.2),(0,.4),(0,-1.1)],.40,'#fff','#8fb8ff','#2a3ab0',.7,tp=(.1,.3),st=1.)
    t=np.linspace(0,1,30);L=[(cos(2.2+q*9.5)*(.72-.30*q),.95-1.45*q+.13*sin(2.2+q*9.5)) for q in t];zf=[sin(2.2+q*9.5) for q in t]
    seg=[(i,z) for i,z in enumerate(zf)]
    for a,b in((0,7),(6,13),(12,19),(18,25),(24,30)):
        P=L[a:b]
        if len(P)>2: s.obj(taper(P,.24-.10*(a/30),.22-.10*(b/30)),WD,w=.11,k=1.15,glow=.3,nzk=.10)
    sword(s,0,.62,0,.95,1.42,.20,WD,'gold','dark',1.,'#9fc0ff');dragon(s,.16,-.58,.50,-.75,glow=.8,open_=.3);s.star(-.0,-.76,.5,'#fff',1.4,0);s.sparks(34,0,.2,1.05,'#dfeaff',1.6,dirf=-PI/2)
@ic('drake_u',*W1)
def _(s):
    s.bg((-.1,-.2),rays=1.1,c='#3a5ad0');D=mk(circ(.05,-.18,.66));s.im+=hx('#cfe0ff')*(D*.16+np.exp(-np.abs(np.hypot(X-.05,Y+.18)/.66-1)*10)*.6)[...,None]
    serp(s,[(1.15,.55),(.70,.90),(.10,.78),(-.45,.86),(-.86,.45),(-.72,-.10),(-.30,-.28)],.40);serp(s,[(1.1,-.75),(.92,-.35),(.98,.10),(1.15,.45)],.24)
    dragon(s,.06,-.22,1.0,.06,glow=1.1,open_=.46);s.fire([(.52,.06),(.72,.34),(.86,.70),(.92,1.15)],.42,1.05,5,WF,tur=.4,hot=.5,tp=(.05,.4));s.smoke(ss(.55,1.05,Y)*.75,'#7f98d8',.6,4,.6,a=.7);s.sparks(40,0,0,1.05,'#eaf2ff',1.6)
C1=('#8f5bff','#e6b0ff');AM=ramp('#9a5cff','#14042e');AF=('#fff0ff','#d8a0ff','#8a3dff','#2a0a6a')
def bow(s,x,y,rot,sc,arrow_=True,glow=.6,pull=.36,mat=None):
    A=lambda f:T(f,x,y,rot,sc);s.lines(A(U(line([(-.62,.42),(0,.42+pull)],.016,False),line([(.62,.42),(0,.42+pull)],.016,False))),'#f0d8ff',1.4,.9)
    for sd in(-1,1): s.obj(A(taper([(sd*.02,-.12),(sd*.34,-.16),(sd*.62,.08),(sd*.66,.34),(sd*.86,.40)],.17,.02,prof=lambda t:1.-.8*t**1.4)),mat or 'gold',w=.06*sc,k=1.3,glow=glow*.5);s.cryst(*(np.array([x,y])+np.array([[cos(rot),-sin(rot)],[sin(rot),cos(rot)]])@np.array([sd*.46,-.02])*sc),rot+sd*.62,.40*sc,.13*sc,AM,tip=1.2,seed=5+sd,glow=glow)
    s.obj(A(rrect(-.13,-.20,.26,.17,.06)),'dark',w=.05*sc);s.obj(A(circ(0,-.12,.075)),AM,w=.07*sc,glow=1.,sh=0,spec=1.5)
@ic('arden_b',*C1)
def _(s):
    s.bg((.25,-.2),rays=.6);
    for o,w in((0,.34),(.24,.09),(-.24,.09)): s.ribbon([(-1.1+o,1.05+o),(-.4+o*.8,.4+o*.8),(.45+o*.3,-.42+o*.3)],w,'#fff',s.c1,'#2a0a8a',.9,tp=(.85,.05),st=1.,seed=int(o*10)+4)
    arrow(s,.66,-.64,PI/4,1.12,1.75,AM,1.,None,AM,.24);s.star(.66,-.64,.6,'#fff',2.,.2);s.sparks(30,0,0,1.05,'#e0b8ff',1.6)
@ic('arden_q',*C1)
def _(s):
    s.bg((0,-.3),rays=.8);bow(s,0,.30,0,1.05,pull=.40)
    for a in(-.42,0,.42): s.ribbon([(sin(a)*.1,.55),(sin(a)*.6,-.20),(sin(a)*1.0,-.62)],.13,'#fff',s.c1,'#2a0a8a',.7,tp=(.5,.1),st=.8)
    for a in(-.42,.42,0): arrow(s,sin(a)*.98,.62-cos(a)*1.40+.10*(a!=0),a,.82,1.35,AM,.9,None,AM,.20)
    s.star(0,-.70,.5,'#fff',1.8,0);s.sparks(28,0,-.1,1.05,'#e0b8ff',1.6)
def horsehead(s,x,y,sc,mat,rot=0,flip=1,cols=AF,glow=.7):
    for i,(a,b,c) in enumerate([((-.02,-.62),(-.46,-.78),(-.90,-.66)),((-.16,-.40),(-.62,-.48),(-1.10,-.30)),((-.26,-.14),(-.72,-.14),(-1.18,.08)),((-.34,.14),(-.78,.24),(-1.15,.50)),((-.38,.42),(-.76,.62),(-1.0,.92))]):
        r=[(x+(px*flip*cos(rot)-py*sin(rot))*sc,y+(px*flip*sin(rot)+py*cos(rot))*sc) for px,py in(a,b,c)];s.fire(r,.27*sc,1.,i*2+3,cols,tur=.35,hot=.25,tp=(.1,.7))
    A=lambda f:T(f,x,y,rot,sc,flip,1)
    s.obj(A(smooth([(-.02,-.74),(.10,-.66),(.24,-.54),(.44,-.26),(.66,.02),(.72,.18),(.64,.32),(.48,.34),(.34,.24),(.20,.16),(.10,.20),(.08,.44),(.16,.78),(.24,1.10),(-.48,1.10),(-.44,.60),(-.40,.10),(-.30,-.30),(-.14,-.58)])),mat,w=.24*sc,k=1.1,glow=glow,nzk=.12,bump=s.groove(A(U(line([(.12,-.10),(.18,.08),(.06,.22)],.03),line([(-.18,.0),(-.14,.4),(-.2,.9)],.03),line([(.50,.26),(.60,.20)],.02))),2.))
    s.obj(A(poly([(-.10,-.62),(-.06,-.98),(.09,-.66)])),mat,w=None,prof='chisel',k=1.3);s.flat(A(T(eyeshape(.075,.05),.20,-.34,.6)),'#080010');s.lines(A(T(eyeshape(.055,.035),.20,-.34,.6)),'#f0c0ff',2.6,1.8,1.);s.flat(A(T(circ(0,0,.035,1.2,.8),.62,.14)),'#0a0210')
    s.obj(A(U(line([(.30,-.44),(.10,.02),(.02,.30)],.05),line([(.60,-.10),(.40,.24)],.05),line([(.10,.0),(.50,.02)],.045))),'gold',w=.025*sc,sh=.4)
    s.cryst(*[(x+(px*flip*cos(rot)-py*sin(rot))*sc,y+(px*flip*sin(rot)+py*cos(rot))*sc) for px,py in[(.13,-.56)]][0],rot+.35*flip,.46*sc,.13*sc,AM,tip=1.6,seed=4,glow=.9)
@ic('arden_e',*C1)
def _(s):
    s.bg((.1,0),rays=.6);horsehead(s,.12,-.02,.92,['#0e0620','#34206a','#6a4ab8','#a88ae8','#e8d8ff','#ffffff'],-.05)
    for y in(.62,.82): s.ribbon([(-1.2,y),(0,y+.06),(1.1,y-.05)],.07,'#fff',s.c1,None,.7,tp=(.5,.3),seed=int(y*10))
    s.star(.36,-.90,.4,'#fff',1.6,.2);s.sparks(30,-.2,0,1.05,'#e0b8ff',1.6,dirf=PI)
@ic('arden_r',*C1)
def _(s):
    s.bg((0,.4),rays=.6);magic(s,0,.70,.92,6,2,None,1.2,.28);s.glow(0,.72,.7,'#c89aff',.8,2.4)
    for i,(x,y,k) in enumerate([(-.62,.20,.62),(.60,.30,.62),(-.30,-.05,.74),(.36,-.12,.70),(.02,.62,1.0),(-.80,-.40,.5),(.84,-.36,.5)]):
        r=PI-.10;s.ribbon([(x+.18,y-1.6*k),(x+.09,y-.8*k),(x,y)],.13*k,'#fff',s.c1,'#2a0a8a',.8,tp=(.8,.05),st=1.,seed=i);arrow(s,x,y,r,k,1.15,AM,.6,None,AM,.19)
    for i in range(9): a=PI+i*PI/8;s.cryst(cos(a)*.50+.02,.74+sin(a)*.10,cos(a)*.7,.22+.08*(i%2),.09,AM,tip=1.4,seed=i,glow=.2)
    s.sparks(34,0,.4,1.05,'#e0b8ff',1.6,dirf=PI/2)
@ic('arden_u',*C1)
def _(s):
    s.bg((.1,-.1),rays=1.4);moon(s,.10,-.12,.74,-2.4,None,mat=['#1a0a3a','#4a2a8a','#9a78e0','#dcc4ff','#ffffff','#ffffff'],gl=1.,o=.30,q=.88)
    s.ribbon([(-1.1,1.1),(-.3,.3),(.8,-.8)],.62,'#fff',s.c1,'#2a0a8a',1.,tp=(.7,.1),st=1.,fu=.7,fv=.7);bow(s,-.18,.20,PI/4,1.0,pull=.50);s.cryst(-.10,.10,PI/4,1.18,.34,AM,tip=1.5,seed=3,glow=1.3)
    for a,l in((-.6,.52),(.6,.52)): s.cryst(-.02,.02,PI/4+a,l,.15,AM,tip=1.4,seed=int(a*10)+9,glow=.6)
    s.star(.72,-.72,.8,'#fff',2.6,PI/4);s.sparks(40,0,0,1.05,'#e8c8ff',1.7)
M1=('#ff3524','#ffb06a');DM=['#0c0206','#3a0610','#8a1418','#d83a28','#ff9a6a','#ffeed8'];IR=['#060408','#1c1418','#4a3a3e','#8a7270','#d0b8a8','#fff4e4']
def demon(s,x,y,sc,mat=DM,glow=.8,eyec='#ffe08a',hair=True):
    A=lambda f:T(f,x,y,0,sc)
    if hair: s.obj(A(smooth([(0,-.78),(.30,-.86),(.40,-.60),(.66,-.52),(.58,-.22),(.70,.0),(.50,.10),(-.50,.10),(-.70,.0),(-.58,-.22),(-.66,-.52),(-.40,-.60),(-.30,-.86)])),'white',w=.14*sc,k=1.2,nzk=.3)
    for sd in(-1,1): s.obj(A(T(taper([(.26,-.40),(.56,-.62),(.74,-.96),(.52,-1.26)],.24,.0,prof=lambda t:(1-t)**.75),0,0,0,1,sd,1)),['#080408','#2a1216','#5a2a28','#a05a44','#f0b080','#fff0d8'],w=.11*sc,k=1.2,glow=glow*.5,bump=s.groove(A(T(U(*[line([(.2+i*.07,-.50-i*.09),(.52+i*.05,-.34-i*.13)],.022,False) for i in range(6)]),0,0,0,1,sd,1)),1.4))
    s.obj(A(poly([(0,-.44),(.22,-.50),(.46,-.34),(.50,-.02),(.40,.26),(.26,.50),(.14,.68),(-.14,.68),(-.26,.50),(-.40,.26),(-.50,-.02),(-.46,-.34),(-.22,-.50)])),mat,w=.24*sc,k=1.15,glow=glow,nzk=.16,bump=-s.groove(A(U(line([(0,-.12),(-.04,.14),(0,.20)],.08),line([(.44,-.24),(.24,-.20),(.07,-.05)],.07),line([(-.44,-.24),(-.24,-.20),(-.07,-.05)],.07))),2.4))
    for sd in(-1,1): s.flat(A(T(poly([(.07,.02),(.36,-.14),(.33,.04),(.17,.09)]),0,0,0,1,sd,1)),'#0a0002');s.lines(A(T(poly([(.12,.02),(.33,-.09),(.30,.02),(.18,.06)]),0,0,0,1,sd,1)),eyec,2.8,1.8,1.)
    s.flat(A(smooth([(-.26,.30),(0,.34),(.26,.30),(.18,.52),(0,.56),(-.18,.52)])),'#0a0002')
    for x0,l in((-.20,.17),(-.09,.09),(.09,.09),(.20,.17)): s.obj(A(poly([(x0-.045,.305),(x0,.305+l),(x0+.045,.305)])),'bone',w=None,prof='chisel',k=1.5,sh=.2)
    for x0 in(-.13,.13): s.obj(A(poly([(x0-.04,.53),(x0,.42),(x0+.04,.53)])),'bone',w=None,prof='chisel',k=1.5,sh=.2)
@ic('damien_b',*M1)
def _(s):
    s.bg((.2,-.1),rays=.6,c='#c01810');P=[(-1.05,.92),(-.62,.30),(-.30,-.34),(.16,-.56),(.52,-.22),(.42,.24)];s.ribbon(P,.40,'#fff0d0','#ff3524','#5a0408',.8,tp=(.4,.05),st=1.);D=_dense(P,15)
    for w in(1,0):
        for i in range(0,14):
            if i%2!=w: continue
            d=np.array(D[i+1])-np.array(D[max(i-1,0)]);a=math.atan2(d[1],d[0])+PI/2;l=np.hypot(*d)/(2 if i else 1)
            s.obj(T(linkside(l*1.2,.085) if w else link(l*1.75,.20,.072),*D[i],a),IR,w=.036,rim=1.6,env=.8,rc='#ff5a2a')
    B=(.44,.42);
    for i in range(10): a=i*TAU/10+.2;s.obj(T(poly([(-.08,-.22),(0,-.50),(.08,-.22)]),B[0],B[1],a),IR,w=None,prof='chisel',k=1.6,rim=1.4)
    s.facets(circ(B[0],B[1],.29),IR,n=16,seed=3,k=1.3,edge=1.,glow=.8);s.star(B[0]-.12,B[1]-.14,.4,'#ffe0b0',1.5,.3);s.sparks(34,.4,.4,.9,'#ffb06a',1.7)
@ic('damien_q',*M1)
def _(s):
    s.bg((0,.6),rays=.7,c='#c01810');s.fire([(0,1.1),(0,.7),(0,.25)],.95,.8,3,tur=.45,hot=.1);
    for i,(x0,x1,y1) in enumerate([(-.85,-.50,-.50),(.85,.50,-.44),(0,.02,-.62)]):
        chain(s,(x0,1.05),(x1,y1+.34),6 if i<2 else 7,1. if i==2 else .85,IR,rim=1.8);K=U(poly([(0,-.50),(.12,-.16),(.06,.04),(-.06,.04),(-.12,-.16)]),T(taper([(.04,-.04),(.24,.06),(.34,-.18)],.10,.0),0,0),T(taper([(.04,-.04),(.24,.06),(.34,-.18)],.10,.0),0,0,0,1,-1,1));s.obj(T(K,x1,y1+.24,(x1-x0)*.35,1.05 if i==2 else .85),IR,w=None,prof='chisel',k=1.7,glow=.9,rim=1.6,env=.9)
    s.star(.02,-.84,.4,'#ffe0b0',1.5,0);s.sparks(40,0,.4,1.05,'#ffb06a',1.7,dirf=-PI/2)
@ic('damien_e',*M1)
def _(s):
    s.bg((0,-.1),rays=1.2,c='#c01810')
    for i,a in enumerate((-1.0,-.5,0,.5,1.0)): s.fire([(sin(a)*.2,.55),(sin(a)*.75,.0),(sin(a)*.95,-.55-.35*cos(a))],.40,.9,i*2+3,tur=.42,hot=.15)
    demon(s,0,.20,.86);s.sparks(40,0,0,1.05,'#ffc07a',1.7,dirf=-PI/2)
@ic('damien_r',*M1)
def _(s):
    s.bg((0,0),rays=.6,c='#c01810');s.lines(ring(0,.0,.90,.05),'#ff5a2a',1.,1.2);s.fire([(0,.8),(0,.4),(0,-.1)],.55,.6,3,tur=.4)
    P=[tuple(V2(-PI/2+i*TAU/5,.86)) for i in range(5)]
    for i in range(5): chain(s,P[i],P[(i+2)%5],9,.62,IR,rim=1.7,rc=None) if False else chain(s,P[i],P[(i+2)%5],9,.62,IR,rim=1.7)
    for i,p in enumerate(P): a=-PI/2+i*TAU/5+PI/2;s.obj(T(poly([(0,-.24),(.09,-.04),(.05,.18),(-.05,.18),(-.09,-.04)]),p[0],p[1],a),IR,w=None,prof='chisel',k=1.6,glow=.7,rim=1.6)
    s.obj(circ(0,0,.20),ramp('#ff3524','#200004'),w=.18,glow=1.4,spec=1.4);s.star(0,0,.5,'#ffe8c0',1.6,.2);s.sparks(30,0,0,1.05,'#ffb06a',1.6)
@ic('damien_u',*M1)
def _(s):
    s.bg((0,-.1),rays=1.8,c='#d82010')
    for i in range(10): a=PI*1.05+i*PI*.9/9;s.fire([(cos(a)*.2,.1+sin(a)*.1),(cos(a)*.62,.05+sin(a)*.62),(cos(a)*1.12,.0+sin(a)*1.05)],.30,.9,i+3,tur=.35,hot=.2)
    demon(s,0,.0,.74,eyec='#ffffff');
    for sd in(-1,1):
        chain(s,(sd*1.08,.92),(sd*.52,.62),4,1.,IR,rim=1.8);s.obj(T(cut(circ(0,0,.24),circ(0,0,.13)),sd*.40,.66,0,1,1,.86),IR,w=.05,rim=1.8,glow=.8)
        for j in range(3): s.obj(T(taper([(-.07,-.10),(.0,-.10),(.09,-.02),(.08,.09)],.06,.05),sd*(.70+j*.17),.10-j*.26+.08*sd,j*1.7+sd,1.1),IR,w=.03,rim=1.6)
    s.star(0,.62,.7,'#ffe8c0',2.,0);s.sparks(50,0,.3,1.05,'#ffc07a',1.8)
E1=('#ffe2a0','#9fd8ff');FW=['#4a4a78','#8a90bc','#c8d0ee','#f4f6ff','#ffffff','#ffffff']
@ic('grace_b',*E1)
def _(s):
    s.bg((.2,-.1),rays=.6,c='#5a8ae0')
    for i,(x,y,r,k) in enumerate([(-.52,.18,.62,.62),(.10,.72,.95,.62),(-.20,.52,.78,1.10)]):
        d=V2(r-PI/2);s.ribbon([(x-d[0]*.4*k,y-d[1]*.4*k),(x+d[0]*.4*k,y+d[1]*.4*k),(x+d[0]*1.15*k,y+d[1]*1.15*k)],.34*k,'#fff','#ffd880','#4a5ad0',.7,tp=(.5,.1),st=1.,seed=i);A=lambda f:T(f,x,y,r,k)
        s.obj(A(feather(1.15,.36)),FW,w=.10*k,k=1.1,glow=.9,gc='#ffe2a0',bump=s.groove(A(U(line([(0,.1),(0,-1.08)],.022),*[line([(0,-.12-j*.10),(sd*.20,-.26-j*.10)],.010) for j in range(9) for sd in(-1,1)])),1.4));s.obj(A(rrect(-.018,-.05,.036,.26,.015)),'gold',w=.015)
    s.star(.52,-.36,.5,'#fff',1.8,.3);s.sparks(28,0,0,1.05,'#fff0c8',1.6)
@ic('grace_q',*E1)
def _(s):
    s.bg((0,.4),rays=.7,c='#5a8ae0');s.glow(0,.74,.7,'#ffe2a0',1.,2.4)
    for i,(x,y,k) in enumerate([(-.62,.50,.66),(.62,.54,.66),(0,.72,1.05)]): s.ribbon([(x,y-1.9*k),(x,y-.9*k),(x,y+.02)],.26*k,'#fff','#ffd880','#4a5ad0',.7,tp=(.7,.05),st=1.,seed=i);spear(s,x,y-.92*k,PI,k*.94,1.4,'gold','white',.9,'#ffe2a0',1 if x else 0,.36)
    halo(s,0,-.30,.36,.30,k=1.4);magic(s,0,.78,.80,6,2,'#ffe2a0',1.,.22);s.star(0,.72,.6,'#fff',1.8,0);s.sparks(34,0,.4,1.05,'#fff0c8',1.6,dirf=-PI/2)
@ic('grace_e',*E1)
def _(s):
    s.bg((0,0),rays=1.4,c='#5a8ae0');s.glow(0,-.05,.7,'#ffe2a0',.6)
    for sd in(-1,1): wing(s,sd*.16,.10,.92,sd,FW,8,(.30,2.05),.26,.35,'#ffe2a0')
    s.obj(T(shield(.74,.92),0,.10),'gold',w=.08,glow=.9,gc='#ffe2a0');s.obj(T(shield(.56,.72),0,.09),ramp('#4aa8ff','#04164a'),w=.14,sh=.3,dome=.7);s.obj(U(rrect(-.045,-.16,.09,.50,.02),rrect(-.17,-.03,.34,.09,.02)),'white',w=.03,sh=.3,glow=.5,gc='#fff');halo(s,0,-.62,.32,.28,k=1.7);s.star(0,.02,.6,'#fff',1.4,0);s.sparks(30,0,0,1.05,'#fff0c8',1.5)
@ic('grace_r',*E1)
def _(s):
    s.bg((0,-.5),rays=1.3,c='#5a8ae0')
    for sd in(-1,1): wing(s,sd*.06,-.10,1.02,sd,FW,9,(.15,1.85),.25,.4,'#ffe2a0')
    q=np.random.default_rng(5)
    for i in range(7): x=-.78+i*.26;y=.42+.30*((i*3)%4)/3;s.ribbon([(x,y-.5),(x,y-.2),(x,y+.05)],.07,'#fff','#ffd880',None,.7,tp=(.8,.1));s.obj(T(feather(.36,.12),x,y-.12,PI+q.uniform(-.25,.25)),FW,w=.04,glow=.5,gc='#ffe2a0',k=1.1)
    halo(s,0,-.62,.30,.28,k=1.8);s.star(0,-.18,.7,'#fff',1.8,0);s.sparks(34,0,.2,1.05,'#fff0c8',1.5,dirf=PI/2)
@ic('grace_u',*E1)
def _(s):
    s.bg((0,-.4),rays=1.6,c='#7a9ae8')
    for i,(x,w,k) in enumerate([(-.62,.14,.6),(.62,.14,.6),(-.34,.20,.7),(.34,.20,.7),(0,.52,1.2)]): s.ribbon([(x*.35,-1.3),(x*.8,-.2),(x*1.2,.86)],w,'#fff','#ffe2a0','#5a7ae0',k*.8,tp=(.02,.05),st=.8,fu=.5,seed=i)
    for r,k in((.92,.9),(.62,1.2),(.32,1.5)): s.lines(ring(0,.80,r,.034,0,TAU,.24),'#ffe2a0',k,1.1)
    for r,y in((.60,-.60),(.40,-.76)): halo(s,0,y,r,.26,k=1.5)
    sword(s,0,-.78,PI,.98,1.46,.24,FW,'gold','white',1.2,'#ffe2a0');
    for sd in(-1,1): wing(s,sd*.05,-.62,.50,sd,FW,6,(.35,1.75),.28,.4,'#ffe2a0',0,1)
    s.star(0,.72,.7,'#fff',2.,0);s.sparks(44,0,.2,1.05,'#fff4d8',1.6,dirf=-PI/2)
L1=('#dcff3d','#8a3dff');MW=['#1c1630','#5a5278','#a8a0c0','#ece6f2','#ffffff','#ffffff'];MB=['#04020a','#140c24','#30204c','#5a408a','#a88ad8','#f0e4ff']
def halfmask(s,x,y,sc,rot=0,ma=MW,mb=MB,glow=.6,gc=None,mood=1,ea='#dcff3d',eb='#dcff3d'):
    im=s.im.copy();vmask(s,x,y,sc,mb,rot,glow,gc,-mood,eb);B=s.im;s.im=im;vmask(s,x,y,sc,ma,rot,glow,gc,mood,ea);u=(X-x)*cos(rot)+(Y-y)*sin(rot);h=ss(-.004,.004,u)[...,None];s.im=s.im*(1-h)+B*h
    s.lines(T(line([(0,-.70),(0,.74)],.012,False),x,y,rot,sc),'#ffd76a',.8,.6)
@ic('felix_b',*L1)
def _(s):
    s.bg((.2,-.1),rays=.7,c='#7a2ae0')
    for i,(x,y,r,k) in enumerate([(-.56,.46,.6,.36),(.56,.50,-.4,.36),(.10,-.12,.35,.80)]):
        s.slash(x,y,k*1.05,PI*.55,PI*1.45,.30,c1='#dcff3d',c2='#4a10b0',k=.8,seed=i,rot=r);s.slash(x,y,k*1.05,-PI*.40,PI*.40,.24,c1='#a45cff',c2='#4a10b0',k=.8,seed=i+5,rot=r);halfmask(s,x,y,k,r,mood=1 if i!=1 else -1)
    s.star(.42,-.56,.45,'#fff',1.6,.3);s.sparks(28,0,0,1.05,'#ecff9a',1.6)
def hand(s,x,y,sc,rot,mat,glow=.5,flip=1):
    A=lambda f:T(f,x,y,rot,sc,flip,1);s.obj(A(smooth([(-.26,.30),(-.30,-.02),(-.24,-.18),(.22,-.20),(.30,.02),(.24,.34),(.20,.80),(-.20,.80)])),mat,w=.16*sc,k=1.1,glow=glow)
    for p,w in(([(-.21,-.10),(-.30,-.40),(-.24,-.66),(-.10,-.80)],.13),([(-.07,-.14),(-.10,-.50),(-.02,-.80),(.10,-.92)],.14),([(.08,-.14),(.12,-.48),(.20,-.74),(.32,-.84)],.13),([(.21,-.08),(.30,-.36),(.40,-.54),(.52,-.60)],.115),([(-.22,.18),(-.46,.04),(-.58,-.18),(-.52,-.38)],.14)): s.obj(A(taper(p,w,w*.45)),mat,w=.06*sc,k=1.2,glow=glow*.3,sh=.4)
@ic('felix_q',*L1)
def _(s):
    s.bg((0,-.35),rays=1.1,c='#7a2ae0');
    for i in range(3): t=np.linspace(i*TAU/3,i*TAU/3+2.6,36);r=np.linspace(1.05,.34,36);s.ribbon(np.stack([r*np.cos(t),-.32+r*np.sin(t)*.8],-1),.16,'#fff',['#dcff3d','#5dfff0','#ff5ad0'][i],'#4a10b0',.8,tp=(.4,.05),st=1.,seed=i)
    orb(s,0,-.34,.34,'#dcff3d','#ffffff',.9,2);s.obj(T(star(4,.24,.32),0,-.34,.2),'white',w=None,prof='chisel',k=1.6,glow=1.);hand(s,.02,.42,.86,0,MB,.6);s.star(0,-.34,.6,'#fff',1.6,.2);s.sparks(34,0,-.2,1.05,'#ecff9a',1.6,dirf=lambda x,y:math.atan2(-.34-y,-x))
@ic('felix_e',*L1)
def _(s):
    s.bg((0,0),rays=.6,c='#7a2ae0');im=s.im.copy();vmask(s,.46,.0,.72,MB,.16,.4,'#8a3dff',-1,'#c890ff');e=ss(-.1,.75,X*.7-Y*.35+(nz(X*.4,Y*.4,1.6,37)-.5)*1.6);s.im=s.im*(1-e[...,None]*.85)+im*e[...,None]*.85;s.smoke(e*.9,'#2a1060',.9,5,.6,hi='#b070ff',a=.7)
    s.ribbon([(-.9,.80),(-.2,.92),(.5,.76),(.9,.36)],.16,'#fff','#dcff3d','#4a10b0',.9,tp=(.4,.2),st=1.);halfmask(s,-.24,.0,.88,-.10,glow=.9);s.star(-.52,-.54,.4,'#fff',1.6,.3);s.sparks(26,0,0,1.05,'#ecff9a',1.5)
@ic('felix_r',*L1)
def _(s):
    s.bg((0,0),rays=.6,c='#7a2ae0')
    for i in range(2): t=np.linspace(i*PI,i*PI+5.4,60);r=np.linspace(1.15,.16,60);s.ribbon(np.stack([r*np.cos(t),r*np.sin(t)],-1),.18,'#fff','#dcff3d' if i else '#a45cff','#2a0a6a',.9,tp=(.3,.3),st=.8,seed=i)
    C=[('#ff5a4a',1),('#5dc8ff',-1),('#ffc84a',1),('#c86bff',-1),('#5dff9a',1),('#ff6ac0',-1)]
    for i,(c,m) in enumerate(C): a=-PI/2+i*TAU/6;vmask(s,cos(a)*.66,sin(a)*.66,.32,ramp(c),a*.0+.2*m,.5,c,m,'#ffffff')
    halfmask(s,0,0,.50,0,glow=1.);s.sparks(30,0,0,1.05,'#ecff9a',1.5)
@ic('felix_u',*L1)
def _(s):
    s.bg((0,0),rays=1.8,c='#7a2ae0');cs=['#ff4a3a','#ffb02a','#dcff3d','#4dffc0','#4db8ff','#a45cff','#ff5ad0']
    for i in range(14): a=i*TAU/14+.1;s.ribbon([tuple(V2(a,.45)),tuple(V2(a+.14,.8)),tuple(V2(a+.22,1.2))],.17,'#fff',cs[i%7],None,.8,tp=(.1,.8),st=.9,seed=i)
    P=[(ramp('#ff4a3a'),-.62,.10),(ramp('#4db8ff'),.62,-.10)]
    for m,x,r in P: vmask(s,x,.02,.58,m,r*2,.5,None,1 if x<0 else -1,'#ffffff')
    halfmask(s,0,.0,.94,0,ma=MW,mb=['#0a0214','#3a0f6a','#7a2ad0','#b880ff','#ecd8ff','#ffffff'],glow=1.2,ea='#dcff3d',eb='#ff5ad0');s.star(0,-.40,.6,'#fff',1.8,0);s.sparks(44,0,0,1.05,'#fff',1.6)
Q1=('#ffc24a','#7f9bff');MS=['#0e1030','#38427e','#7f90d0','#c4d0f8','#ffffff','#ffffff'];SF=('#fff8d8','#ffd86a','#ff8a1a','#8a2a08')
def sun(s,x,y,r,n=12,k=1.,face=True,glow=1.):
    for i in range(n): a=i*TAU/n;L=.52 if i%2==0 else .34;s.obj(T(poly([(-.17,-.86),(.0,-1-L),(.17,-.86)]) if i%2==0 else smooth([(-.12,-.86),(-.04,-1.12),(.05,-1-L),(.02,-1.10),(.12,-.86)]),x,y,a,r),'gold',w=None,prof='chisel',k=1.6,glow=glow*.3,gc='#ffb02a')
    s.obj(circ(x,y,r*.84),'gold',w=r*.12,k=1.15,glow=glow,gc='#ffb02a',dome=.7,bump=s.groove(ring(x,y,r*.66,.02),1.2))
    if face: s.obj(circ(x,y,r*.40),ramp('#ff9a1a','#3a0c00','#fff8d0'),w=r*.36,glow=.8,gc='#ffd86a',spec=1.4)
def moonc(s,x,y,r,rot=-.6,glow=1.): s.obj(crescent(r,.40,.84,x,y,rot),MS,w=r*.24,k=1.2,glow=glow,gc='#7f9bff',nzk=.18,env=.8)
@ic('equinox_b',*Q1)
def _(s):
    s.bg((.1,0),rays=.6,c='#8a6ae0')
    s.ribbon([(-1.1,.65),(-.4,.20),(.30,-.28)],.36,'#fff','#ffb02a','#8a2a08',.9,tp=(.85,.05),st=1.,seed=2);s.ribbon([(-.75,1.1),(-.05,.72),(.55,.36)],.34,'#fff','#7f9bff','#1a1a8a',.9,tp=(.85,.05),st=1.,seed=4)
    sun(s,.24,-.30,.40,12,1.,True,1.);moonc(s,.56,.42,.36,-.5);s.star(.12,-.44,.4,'#fff',1.4,.2);s.star(.44,.28,.35,'#dfe8ff',1.4,.3);s.sparks(30,0,0,1.05,'#ffe8b0',1.6)
@ic('equinox_q',*Q1)
def _(s):
    s.bg((-.3,-.3),rays=1.4,c='#e07a1a')
    for i,o in enumerate((-.42,0,.42)): s.fire([(-.38,-.36),(.10+o*.45,.12-o*.45),(.95+o*.5,.95-o*.5)],.40 if o==0 else .24,1.,i*3+2,SF,tur=.32,hot=.4,tp=(.05,.4))
    sun(s,-.36,-.36,.52,14,1.,True,1.2);s.star(-.40,-.40,.7,'#fff',1.6,.2);s.sparks(40,0,0,1.05,'#ffe0a0',1.8)
@ic('equinox_q2',*Q1)
def _(s):
    s.bg((0,0),rays=.6,c='#4a5ae0')
    for i,(x,y,r,k) in enumerate([(-.46,-.30,-2.5,.58),(.46,.42,.62,.60),(.02,.02,-.95,.88)]): s.slash(x,y,k*1.06,r+PI*.5,r+PI*1.5,.36,c1='#7f9bff',c2='#1a1a8a',k=.9,seed=i);moonc(s,x,y,k*.86,r,1.)
    s.star(-.44,-.44,.5,'#fff',1.8,.3);s.sparks(30,0,0,1.05,'#dfe8ff',1.6)
@ic('equinox_e',*Q1)
def _(s):
    s.bg((0,0),rays=.8,c='#8a6ae0');L=ss(.02,-.02,X)[...,None];a=np.zeros_like(s.im)
    for sg,c,d in((1,'#ffb02a','#8a2a08'),(-1,'#7f9bff','#1a1a8a')):
        t=np.linspace(-PI*.46,PI*.42,40)*1.0+(PI if sg>0 else 0);P=np.stack([.84*np.cos(t),.84*np.sin(t)],-1);s.ribbon(P,.24,'#fff',c,d,1.1,tp=(.5,.02),st=.9,seed=sg+3);e=P[-1];dd=P[-1]-P[-3];an=math.atan2(dd[1],dd[0])+PI/2;s.obj(T(poly([(0,-.26),(.22,.12),(0,.02),(-.22,.12)]),e[0],e[1],an),'gold' if sg>0 else MS,w=None,prof='chisel',k=1.6,glow=.9,gc=c)
    im=s.im.copy();sun(s,0,0,.50,16,1.,False,1.);A=s.im;s.im=im;s.obj(circ(0,0,.46),MS,w=.10,glow=1.,gc='#7f9bff',nzk=.4,dome=.8);
    for x,y,r in[(.18,-.16,.09),(.28,.10,.06),(.10,.22,.10),(.12,.02,.04)]: s.obj(cut(circ(x,y,r),circ(x+.015,y+.015,r*.78)),MS,w=.02,sh=.1,ol=.2,lift=-.15)
    s.im=A*L+s.im*(1-L);s.lines(line([(0,-.60),(0,.60)],.016,False),'#fff',1.2,1.1);s.star(0,-.02,.6,'#fff',1.4,0);s.sparks(30,0,0,1.05,'#fff0d0',1.5)
@ic('equinox_r',*Q1)
def _(s):
    s.bg((0,-.4),rays=1.2,c='#e07a1a');
    for i,(x,w,k) in enumerate([(-.56,.26,.8),(.56,.26,.8),(0,.50,1.1)]): s.ribbon([(x,-1.3),(x,-.2),(x,.78)],w,'#fff','#ffb84a','#a03a08',k,tp=(.02,.04),st=.9,fu=.6,seed=i)
    for x,r in((-.56,.28),(.56,.28),(0,.46)): s.lines(U(ring(x,.80,r,.04,0,TAU,.28),ring(x,.80,r*.6,.03,0,TAU,.28)),'#ffd86a',1.4,1.2)
    sun(s,0,-.42,.42,12,1.,True,1.2);s.star(0,.74,.6,'#fff',1.8,0);s.sparks(44,0,.5,1.05,'#ffe0a0',1.7,dirf=-PI/2)
@ic('equinox_r2',*Q1)
def _(s):
    s.bg((0,-.3),rays=.7,c='#4a5ae0');s.obj(circ(.0,-.34,.46),MS,w=.14,glow=1.,gc='#7f9bff',nzk=.5,dome=.8)
    for x,y,r in[(-.14,-.46,.09),(.16,-.28,.07),(.02,-.18,.05),(.20,-.52,.05)]: s.obj(cut(circ(x,y,r),circ(x+.015,y+.015,r*.78)),MS,w=.02,sh=.1,ol=.2,lift=-.15)
    for i,(y,a,w,k) in enumerate([(.22,.16,.30,.8),(.48,.18,.34,1.),(.78,.16,.36,1.1)]): t=np.linspace(-1.2,1.2,40);s.ribbon(np.stack([t,y+a*np.sin(t*4.2+i*1.7)],-1),w,'#fff','#7f9bff','#14147a',k,tp=(.05,.05),st=1.,fu=1.2,fv=.7,side=1 if i%2 else 1,seed=i,back=.4)
    s.smoke(ss(.55,1.1,Y)*.6,'#3a4ac0',.8,4,.6,hi='#c8d8ff',a=.6);s.star(-.20,-.56,.4,'#fff',1.4,.3);s.sparks(30,0,.3,1.05,'#dfe8ff',1.5)
@ic('equinox_u',*Q1)
def _(s):
    s.bg((0,0),rays=2.,c='#a06ad8')
    for i in range(20): a=i*TAU/20+.05;L=cos(a)<0;s.ribbon([tuple(V2(a,.50)),tuple(V2(a+.05,.8)),tuple(V2(a+.08,1.2 if i%2 else .98))],.14,'#fff','#ffb84a' if L else '#7f9bff','#a03a08' if L else '#1a1a8a',1.1,tp=(.05,.9),st=.9,seed=i)
    L=ss(.03,-.03,X)[...,None];im=s.im.copy();sun(s,0,0,.62,18,1.,False,1.);A=s.im;s.im=im;moonc(s,.02,0,.62,PI,1.);s.im=A*L+s.im*(1-L);q=np.hypot(X,Y)/.46;D=ss(1.02,.97,q);s.im=s.im*(1-D[...,None])+hx('#04030c')*D[...,None];s.im+=(hx('#ffc24a')*L+hx('#7f9bff')*(1-L))*(np.exp(-np.abs(q-1)*20)*3.0)[...,None]+(np.exp(-np.abs(q-1)*60)*2)[...,None]
    s.star(-.30,-.34,.7,'#fff',2.2,.3);s.sparks(44,0,0,1.05,'#fff0d8',1.7,r0=.6)
