from ic11 import *
from ic11 import heart_
AM=('#7ac0ff','#ffcf7a');KN=('#ff3a20','#ffb84a');CS=('#12a86a','#d8fff0');OC=('#b0186e','#7affe8')
BFR=('#f0faff','#8ad0ff','#2a86ff','#04163a');SOUL=['#04142a','#0e4488','#3a94f0','#9ad4ff','#eaf8ff','#ffffff'];LAQ2=['#1a0203','#5a060a','#b8141c','#f04a3a','#ffb0a0','#ffffff'];JAD=['#021a10','#06563a','#12b478','#5affb8','#d0ffec','#ffffff'];CHI=['#16041c','#5a0e58','#c02a90','#4ad0c8','#c8fff4','#ffffff'];WINGC=['#14021a','#4a0c4a','#b0247e','#e87ac0','#ffd8f0','#ffffff']
def bars_(s,x0,x1,y0,y1,n,w=.05,mat=None,glow=.3,gc='#7ac0ff'):
    for i in range(n):x=x0+(x1-x0)*i/(n-1);s.obj(rrect(x-w/2,y0,w,y1-y0,w*.4),mat or IRN,w=w*.5,k=1.45,glow=glow,gc=gc,sh=.5)
def lockf(s,x,y,sc=1.,rot=0,glow=.9,op=0.):
    A=at((x,y),rot,sc);t=np.linspace(0,1,30);s.obj(A([*zip(-.30*np.cos(t*PI),-.18-op-.50*np.sin(t*PI)**.62)]) if 0 else A(taper([(-.29,.02-op*.2),(-.29,-.30-op),(-.20,-.56-op),(0,-.66-op),(.20,-.56-op),(.29,-.30-op),(.29,.02)],.105,.105,60,prof=lambda t:np.ones_like(t))),IRN,w=.05*sc,k=1.5,glow=glow*.3,gc='#7ac0ff');s.obj(A(smooth([(-.50,-.08),(-.44,-.16),(0,-.20),(.44,-.16),(.50,-.08),(.50,.44),(.40,.62),(0,.70),(-.40,.62),(-.50,.44)])),BRS,w=.14*sc,k=1.35,glow=glow*.8,gc='#ffb04a',env=.95);s.obj(A(smooth([(-.36,-.02),(0,-.06),(.36,-.02),(.37,.38),(.28,.50),(0,.55),(-.28,.50),(-.37,.38)])),IRN,w=.08*sc,k=1.35)
    s.obj(A(circ(0,.14,.115)),SOUL,w=.05*sc,k=1.2,glow=1.5,gc='#7ac0ff');s.obj(A(poly([(-.045,.18),(.045,.18),(.085,.42),(-.085,.42)])),SOUL,w=.04*sc,k=1.2,glow=1.2,gc='#7ac0ff')
def keyf(s,x,y,rot=0,sc=1.,glow=.8):
    A=at((x,y),rot,sc);s.obj(A(rrect(-.042,-.62,.084,1.20,.03)),IRN,w=.04*sc,k=1.45,glow=glow*.3,gc='#7ac0ff')
    for a in(PI/2,PI/2+2.094,PI/2-2.094):s.obj(A(ring(cos(a)*.135,.78+sin(a)*.135,.115,.035)),'gold',w=.035*sc,k=1.45,glow=glow*.5,gc='#ffb84a')
    s.obj(A(poly([(.03,-1.02),(.46,-1.08),(.50,-.90),(.28,-.90),(.28,-.82),(.52,-.82),(.52,-.66),(.28,-.66),(.28,-.58),(.50,-.58),(.46,-.40),(.03,-.46)])),'silver',w=.06*sc,prof='chisel',k=1.45,glow=glow,gc='#7ac0ff');s.obj(A(taper([(-.02,-.74),(-.22,-.82),(-.36,-.62)],.14,.01,24)),'silver',w=.03*sc,k=1.45,glow=glow*.6,gc='#7ac0ff');s.obj(A(smooth([(0,-1.52),(.075,-1.20),(.05,-1.02),(-.05,-1.02),(-.075,-1.20)])),'silver',w=None,prof='chisel',k=1.6,glow=glow,gc='#7ac0ff');[s.obj(A(rrect(-.075,q,.15,.055,.02)),'gold',w=.02,k=1.4) for q in(-1.02,-.40,.10,.52)];s.obj(A(T(diamond(.07),0,.78)),SOUL,w=None,prof='chisel',k=1.5,glow=1.2)
def soulf(s,P,w=.4,sd=3,k=1.):s.fire(P,w,1.,sd,BFR,tur=.5,hot=.4*k)
@ic('ambrose_b',*AM)
def _(s):
    s.bg((0,0),rays=.8);s.slash(-.05,.05,.94,-2.75,.45,.30,c0='#eaf8ff',c1='#5ab0ff',c2='#04142a',k=1.,seed=3);keyf(s,-.10,.16,.78,.86,1.);s.star(.56,-.56,.6,'#e8f6ff',1.5,.2);s.sparks(32,0,0,1.05,'#a8d8ff',1.8)
def chl(s,P,n=9,sc=.17,mat=None):
    c=Curve_(P)
    for i in range(n):
        t=(i+.5)/n;x,y=c(t);x2,y2=c(min(1,t+.02));a=math.atan2(y2-y,x2-x);s.obj(at((x,y),a,sc)(lambda f:(ring(0,0,.52,.17,0,TAU,.62 if i%2==0 else .22))(f)),IRN,w=.05,k=1.5,glow=.35,gc='#7ac0ff')
def Curve_(P):
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];d/=d[-1]
    return lambda t:(float(np.interp(t,d,P[:,0])),float(np.interp(t,d,P[:,1])))
@ic('ambrose_q',*AM)
def _(s):
    s.bg((.2,-.2),rays=.8);t=np.linspace(0,1,40);P=np.stack([-1.05+1.35*t,.95-1.05*t-.18*np.sin(t*PI)],1);soulf(s,[(-1.0,1.0),(-.4,.42),(.2,-.06)],.42,4);chl(s,P,9,.20);lockf(s,.38,-.24,.74,.72,1.1);s.star(.62,-.62,.6,'#e8f6ff',1.5,.2);s.sparks(34,0,0,1.05,'#a8d8ff',1.9,dirf=2.3)
def doorf(s,x,y,sc,rot=0,glow=1.):
    A=at((x,y),rot,sc);arch=lambda w,h:[(-w,.95),(-w,-.25)]+[(-w*cos(a),-.25-h*sin(a)) for a in np.linspace(.1,PI-.1,14)]+[(w,-.25),(w,.95)];s.obj(A(poly(arch(.62,.62))),SOUL,w=.10*sc,k=1.1,glow=glow,gc='#5ab0ff')
    for i in range(5):q=-.42+.21*i;s.obj(A(rrect(q-.026,-.72+.4*abs(q)**1.5,.052,1.66-.4*abs(q)**1.5,.02)),IRN,w=.03*sc,k=1.45)
    for q in(-.18,.52):s.obj(A(rrect(-.58,q,1.16,.07,.02)),IRN,w=.03*sc,k=1.45)
    o=arch(.70,.70);i=arch(.55,.55);s.obj(A(lambda f:(poly(o+i[::-1])(f))),'silver' if 0 else BRS,w=.05*sc,k=1.4,glow=.5,gc='#ffb84a')
@ic('ambrose_e',*AM)
def _(s):
    s.bg((0,0),rays=.9);[s.ribbon([(-1.1,y+.3),(-.5,y+.1),(.1,y)],.14,c0='#fff',c1='#5ab0ff',c2='#04142a',k=.9,seed=i,tp=(.8,.2)) for i,y in enumerate((-.25,.15,.55))];doorf(s,.22,0,.98,0,1.2);lockf(s,.22,.26,.34,0,1.);s.sparks(34,.2,0,1.05,'#a8d8ff',1.8,dirf=PI)
@ic('ambrose_r',*AM)
def _(s):
    s.bg((0,.3),rays=1.);s.obj(ring(0,.70,.80,.05,0,TAU,.26),SOUL,w=.03,k=1.2,glow=1.3,gc='#5ab0ff');[soulf(s,[(x,.72),(x*.8,.25),(x*.5,-.25)],.34,i+2) for i,x in enumerate((-.34,.0,.34))]
    for a in np.linspace(-1.25,1.25,7):x=sin(a)*.72;s.obj(taper([(0,-.92),(x*.66,-.80),(x,-.42),(x,.70)],.055,.055,50,prof=lambda t:np.ones_like(t)),IRN,w=.03,k=1.45,glow=.3,gc='#7ac0ff');s.obj(T(taper([(0,0),(0,.24)],.09,.01,14),x,.70),'silver',w=.02,k=1.4)
    for y,r in((-.40,.74),(.16,.73),(.66,.75)):s.obj(ring(0,y,r,.034,0,TAU,.22),BRS,w=.03,k=1.45,glow=.4,gc='#ffb84a')
    s.obj(circ(0,-.94,.10),BRS,w=.05,k=1.4);s.obj(ring(0,-1.10,.09,.03),IRN,w=.03,k=1.4);s.sparks(36,0,.3,1.05,'#a8d8ff',1.8,dirf=-PI/2)
@ic('ambrose_u',*AM)
def _(s):
    s.bg((0,0),rays=1.5);magic(s,0,0,.98,8,3,'#5ab0ff',.8);bars_(s,-1.0,-.62,-1.05,1.05,3,.075);bars_(s,.62,1.0,-1.05,1.05,3,.075);[s.obj(rrect(-1.1,y,2.2,.075,.02),IRN,w=.03,k=1.4) for y in(-.86,.78)];lockf(s,0,.10,1.02,0,1.4);keyf(s,.0,.24,PI/2*0+2.55,.44,1.) if 0 else None;s.star(0,.24,.9,'#e8f6ff',1.7,.2);s.sparks(40,0,0,1.1,'#a8d8ff',1.9)
# ================================================================ Kane
def katf(s,x,y,rot,sc=1.,glow=1.):
    A=at((x,y),rot,sc);s.obj(A(taper([(0,.42),(-.02,-.10),(-.10,-.62),(-.26,-1.12)],.15,.03,60,prof=lambda t:np.where(t<.94,1.-.18*t,(1-t)/.06*.83)) if 0 else taper([(0,.40),(-.02,-.10),(-.09,-.60),(-.24,-1.12)],.15,.02,60)),'silver',w=None,prof='chisel',k=1.6,glow=glow,gc='#ff4a2a');s.lines(A(line([(.02,.36),(.0,-.10),(-.07,-.58),(-.20,-1.0)],.020)),'#ff7a3a',2.2,1.);s.obj(A(circ(0,.44,.14,1.,.42)),'gold',w=.04*sc,k=1.45);s.obj(A(rrect(-.055,.48,.11,.60,.04)),LAQ2,w=.04*sc,k=1.3);[s.obj(A(T(diamond(.045),0,.56+.12*i)),'gold',w=None,prof='chisel',k=1.4) for i in range(4)]
@ic('kane_b',*KN)
def _(s):
    s.bg((0,0),rays=.8);s.slash(-.05,.05,.94,-2.8,.45,.30,c0='#fff0e0',c1='#ff3a20',c2='#2a0402',k=1.,seed=3);s.slash(.0,.05,.72,-2.5,.2,.16,c0='#fff0d0',c1='#ffb04a',c2='#3a0a02',k=.8,seed=6);katf(s,.02,.0,.80,.96,1.);s.star(.62,-.60,.6,'#fff0e0',1.5,.2);s.sparks(32,0,0,1.05,'#ffb08a',1.8)
@ic('kane_q',*KN)
def _(s):
    s.bg((0,0),rays=1.)
    for i,(a,y,c,k) in enumerate(((-.52,-.05,'#ff3a20',.62),(.44,.05,'#ff3a20',.56),(-1.30,0,'#ffb04a',.46),(-.10,.12,'#ff7a4a',.42),(1.12,-.10,'#ff3a20',.50))):d=(cos(a),sin(a));s.ribbon([(-d[0]*1.15,-d[1]*1.15+y),(0,y),(d[0]*1.15,d[1]*1.15+y)],.13,c0='#ffe0c8',c1=c,c2='#2a0402',k=k,seed=i,tp=(.5,.5));s.lines(line([(-d[0]*1.1,-d[1]*1.1+y),(d[0]*1.1,d[1]*1.1+y)],.013),'#fff0e0',1.5,.5)
    s.star(0,0,.7,'#ffe8d8',1.3,.2,6);s.sparks(40,0,0,1.1,'#ffb08a',2.)
def onif(s,x,y,sc,glow=1.):
    A=at((x,y),0,sc)
    for k in(1,-1):s.obj(A(taper([(k*.30,-.42),(k*.60,-.56),(k*.80,-.86),(k*.74,-1.20)],.22,.01,40)),'gold',w=.05*sc,k=1.45,glow=.6,gc='#ffb04a')
    s.obj(A(smooth([(0,-.62),(.34,-.58),(.60,-.38),(.66,-.02),(.56,.36),(.34,.66),(0,.80),(-.34,.66),(-.56,.36),(-.66,-.02),(-.60,-.38),(-.34,-.58)])),LAQ2,w=.26*sc,k=1.05,glow=glow*.8,gc='#ff3a20',dome=.3,env=.12,spec=.35)
    for k in(1,-1):s.obj(A(smooth([(k*.10,-.12),(k*.30,-.30),(k*.54,-.34),(k*.50,-.18),(k*.30,-.10)])),['#120203','#2a0506','#5a0c0c','#a02018','#ff8060','#fff'],w=.05*sc,k=1.3);s.flat(A(smooth([(k*.14,-.04),(k*.32,-.16),(k*.48,-.14),(k*.36,.02),(k*.20,.04)])),'#1a0302',1.,1.);s.flat(A(smooth([(k*.20,-.02),(k*.33,-.11),(k*.44,-.10),(k*.34,.0)])),'#ffd86a',2.4,1.)
    s.obj(A(smooth([(0,-.10),(.10,.10),(.17,.20),(.0,.26),(-.17,.20),(-.10,.10)])),LAQ2,w=.08*sc,k=1.4);s.flat(A(smooth([(-.40,.34),(0,.28),(.40,.34),(.32,.58),(0,.64),(-.32,.58)])),'#120202',1.,1.);s.obj(A(lambda f:ring(0,.46,.40,.035,0,TAU,.44)(f)),'gold',w=.02*sc,k=1.4)
    for i in range(7):q=-.30+.10*i;L=.17 if i in(0,6) else .10;s.obj(A(poly([(q-.042,.345),(q+.042,.345),(q,.345+L)])),'gold',w=None,prof='chisel',k=1.4);s.obj(A(poly([(q-.042,.585),(q+.042,.585),(q,.585-L*1.1)])),'gold',w=None,prof='chisel',k=1.4)
@ic('kane_e',*KN)
def _(s):
    s.bg((0,0),rays=1.1);flames(s,0,1.08,1.2,8,WFR,1.7,1.0,4);onif(s,0,.10,1.0,1.2);s.sparks(38,0,0,1.05,'#ffb08a',1.9,dirf=-PI/2)
def bannf(s,x,y,sc,rot=0):
    A=at((x,y),rot,sc);s.obj(A(rrect(-.035,-1.05,.07,2.05,.03)),IRN,w=.03*sc,k=1.45);s.obj(A(circ(0,-1.10,.075)),'gold',w=.04*sc,k=1.4);s.obj(A(rrect(-.04,-.98,.62,.05,.02)),'gold',w=.02*sc,k=1.4);s.obj(A(poly([(.03,-.93),(.56,-.93),(.60,-.3),(.54,.36),(.30,.24),(.04,.40),(.06,-.3)])),['#0a0506','#1c0e0e','#3a1a1a','#6a3430','#c08a80','#fff'],w=.05*sc,k=1.2,glow=.5,gc='#ff3a20');s.obj(A(circ(.30,-.52,.19)),LAQ2,w=.06*sc,k=1.2,glow=1.,gc='#ff3a20');[s.lines(A(line([(.20+.07*i,-.40),(.30+.07*i,-.64)],.022)),'#140404',1.,.0) for i in range(3)];[s.obj(A(T(diamond(.065),.30,-.12+.17*i)),'gold',w=None,prof='chisel',k=1.4) for i in range(2)]
@ic('kane_r',*KN)
def _(s):
    s.bg((0,.4),rays=1.);magic(s,0,.70,.92,6,2,'#ff3a20',.8,.32);flames(s,0,1.10,1.05,7,WFR,1.0,.8,3);bannf(s,-.62,-.02,.74,-.10);bannf(s,.42,-.02,.74,.10);bannf(s,-.14,.10,.92,0);s.sparks(38,0,.4,1.05,'#ffb08a',1.9,dirf=-PI/2)
@ic('kane_u',*KN)
def _(s):
    s.bg((0,0),rays=1.5);n=np.array([-sin(-.5),cos(-.5)])
    for k in(1,-1):
        a=np.linspace(-.5 if k>0 else -.5+PI,-.5+PI if k>0 else -.5+TAU,40);P=[(cos(q)*.80+n[0]*.075*k,sin(q)*.80+n[1]*.075*k) for q in a];s.obj(poly(P),['#2a0203','#7a0a0c','#d8201a','#ff6a4a','#ffd0b8','#fff'],w=.30,k=1.1,glow=1.2,gc='#ff2a1a',sh=.5)
    for x,y,r in((-.30,-.34,.14),(.20,-.46,.09),(.34,.30,.12),(-.16,.42,.10)):s.flat(circ(x,y,r),'#5a0608',.8,.5)
    s.ribbon([(-1.15*cos(-.5),-1.15*sin(-.5)),(0,0),(1.15*cos(-.5),1.15*sin(-.5))],.16,c0='#ffffff',c1='#ffd0a0',c2='#ff3a20',k=1.6,seed=2,tp=(.3,.3));katf(s,-.36,.44,2.05,.46,1.);s.star(.70,-.40,.8,'#fff',1.8,.2);s.sparks(42,0,0,1.1,'#ffb08a',2.)
# ================================================================ Cassian
def shuf(s,x,y,r,rot=0,glow=1.,big=0):
    A=at((x,y),rot,r)
    for i in range(4):
        B=lambda P,i=i:A(T(P,0,0,i*PI/2));s.obj(B(taper([(.16,.02),(.46,-.10),(.80,.0),(1.0,.30)],.34,.01,50,prof=lambda t:np.interp(t,[0,.08,.35,.7,1],[.5,.8,1.,.62,0])/np.maximum(1-t*.97,.06)*np.maximum(1-t*.97,.06))),'silver',w=None,prof='chisel',k=1.6,glow=glow,gc='#2affa0')
        if big:s.obj(B(taper([(.22,.0),(.48,-.07),(.72,-.02)],.09,.01,30)),JAD,w=.02,k=1.2,glow=1.2,gc='#2affa0')
    s.obj(A(ring(0,0,.21,.075)),IRN,w=.05*r,k=1.5,glow=glow*.5,gc='#2affa0');s.lines(A(ring(0,0,.285,.018)),'#5affb8',1.8,.8)
@ic('cassian_b',*CS)
def _(s):
    s.bg((.2,-.2),rays=.8);[s.ribbon([(-1.05,.95+d),(-.4,.42+d),(.2,-.06+d*.7)],.13,c0='#ffffff',c1='#2affa0',c2='#022a1a',k=.9,seed=i,tp=(.8,.2)) for i,d in enumerate((-.40,.04,.46))];shuf(s,-.30,-.46,.40,.3);shuf(s,.36,.44,.40,.9);shuf(s,.22,-.12,.60,.1,1.2,1);s.star(.62,-.62,.5,'#e8fff6',1.5,.2);s.sparks(32,0,0,1.05,'#a8ffd8',1.8,dirf=2.3)
@ic('cassian_q',*CS)
def _(s):
    s.bg((0,0),rays=1.);[s.slash(0,0,.96-.12*i,-2.6+i*1.57,-.9+i*1.57,.14,c0='#fff',c1='#2affa0',c2='#022a1a',k=.8,seed=i) for i in range(4)];shuf(s,0,0,.92,.35,1.3,1);s.star(0,0,.6,'#e8fff6',1.6,.2);s.sparks(38,0,0,1.05,'#a8ffd8',1.9)
def helmf(s,x,y,sc,mat,glow=1.,al=1.):
    A=at((x,y),0,sc)
    for k in(1,-1):[s.obj(A(taper([(k*.40,-.34+.18*j),(k*.72,-.56+.20*j),(k*.98,-.86+.30*j)],.20-.03*j,.01,30)),mat,w=.03*sc,prof='chisel',k=1.5,glow=glow*.4,gc='#2affa0') for j in range(3)]
    s.obj(A(smooth([(0,-.88),(.34,-.76),(.52,-.44),(.52,-.04),(.40,.38),(.16,.72),(0,.86),(-.16,.72),(-.40,.38),(-.52,-.04),(-.52,-.44),(-.34,-.76)])),mat,w=.24*sc,k=1.35,glow=glow,gc='#2affa0',env=.8);s.flat(A(poly([(-.47,-.16),(0,.12),(.47,-.16),(.46,-.02),(0,.28),(-.46,-.02)])),'#010806',1.,.95);s.flat(A(poly([(-.42,-.09),(-.04,.13),(-.04,.21),(-.40,.0)])),'#8affd0',2.6,1.);s.flat(A(poly([(.42,-.09),(.04,.13),(.04,.21),(.40,.0)])),'#8affd0',2.6,1.);s.lines(A(line([(0,-.86),(0,.10)],.016)),'#a8ffe0',.8,.2)
@ic('cassian_e',*CS)
def _(s):
    s.bg((0,0),rays=.9);s.smoke(mk(smooth([(-.95,.8),(-.8,.1),(-.95,-.5),(-.3,-.8),(.1,-.3),(-.1,.4),(-.3,.95)])),'#1a7a5a',1.2,5,1.2,'#8affd0',.9);helmf(s,-.42,.0,.70,JAD,.5);s.ribbon([(-.5,.1),(0,-.3),(.5,-.1)],.22,c0='#fff',c1='#2affa0',c2='#022a1a',k=1.,seed=4,tp=(.3,.3));helmf(s,.34,.04,.88,['#05090c','#121c22','#2a3a44','#5a7280','#c0d8e0','#fff'],1.2);s.sparks(32,0,0,1.05,'#a8ffd8',1.8)
@ic('cassian_r',*CS)
def _(s):
    s.bg((0,.1),rays=.9);tornado(s,0,-.94,.94,.90,.20,'#2affa0',9,3,1.1,.10,'#02180f');[shuf(s,x,y,r,a,1.) for x,y,r,a in((-.62,-.48,.30,.2),(.60,-.20,.28,.7),(-.46,.30,.25,1.1),(.40,.62,.24,.4))];s.sparks(38,0,0,1.05,'#a8ffd8',1.9)
@ic('cassian_u',*CS)
def _(s):
    s.bg((0,0),rays=1.5)
    for i in range(5):a=i/5*TAU-PI/2;s.ribbon([(cos(a)*1.02,sin(a)*1.02),(cos(a+.18)*.6,sin(a+.18)*.6),(0,0)],.14,c0='#fff',c1='#2affa0',c2='#022a1a',k=1.,seed=i,tp=(.6,.1));helmf(s,cos(a)*.78,sin(a)*.76,.26,JAD,.8)
    shuf(s,0,0,.66,.4,1.4,1);s.star(0,0,.8,'#e8fff6',1.8,.2,6);s.sparks(42,0,0,1.1,'#a8ffd8',2.)
# ================================================================ Octavia
def whf(s,P,n=11,w=.17,glow=.9):
    c=Curve_(P);s.lines(line([c(t) for t in np.linspace(0,1,50)],.022),'#ff7ad0',2.2,1.)
    for i in range(n):
        t=(i+.45)/n;x,y=c(t);x2,y2=c(min(1,t+.02));a=math.atan2(y2-y,x2-x)+PI/2;k=w*(1.1-.45*t);s.obj(at((x,y),a,k)(poly([(0,-1.0),(.34,-.20),(.24,.02),(.62,.50),(.20,.40),(0,.80),(-.20,.40),(-.62,.50),(-.24,.02),(-.34,-.20)])),'silver',w=None,prof='chisel',k=1.5,glow=glow,gc='#ff3aa8',sh=.6)
@ic('octavia_b',*OC)
def _(s):
    s.bg((0,0),rays=.8);s.slash(-.05,.05,.92,-2.7,.5,.24,c0='#ffe8f8',c1='#ff3aa8',c2='#2a0420',k=.9,seed=3);t=np.linspace(0,1,60);whf(s,np.stack([-.86+1.62*t,.86-1.60*t+.26*np.sin(t*9)*(1-.3*t)],1),12,.19);s.star(.72,-.72,.6,'#ffe8f8',1.5,.2);s.sparks(32,0,0,1.05,'#ffa8dc',1.8)
@ic('octavia_q',*OC)
def _(s):
    s.bg((0,0),rays=1.);s.obj(circ(0,0,.40),CHI,w=.2,k=1.2,glow=1.1,gc='#ff3aa8',dome=.5);t=np.linspace(0,1,120);a=t*TAU*2.4;R=.98-.42*t;whf(s,np.stack([np.cos(a)*R,np.sin(a)*R*.92],1),24,.155);s.star(0,0,.7,'#ffe8f8',1.6,.2);s.sparks(36,0,0,1.05,'#ffa8dc',1.8)
def wingf(s,x,y,sc,k,a,mat=WINGC,glow=.7):
    A=at((x,y),k*a,sc);S_=smooth([(0,0),(k*.16,-.34),(k*.34,-.78),(k*.30,-1.18),(k*.08,-1.40),(-k*.14,-1.10),(-k*.14,-.60)]);s.obj(A(S_),mat,w=.05*sc,k=1.1,glow=glow,gc='#ff5ab8',sh=.4);[s.lines(A(line([(0,-.02),(k*(-.10+.10*i),-.6),(k*(-.10+.12*i),-1.12+.05*abs(i-1))],.012)),'#ffe8f8',1.4,.5) for i in range(4)]
@ic('octavia_e',*OC)
def _(s):
    s.bg((0,.1),rays=1.);[wingf(s,k*.04,.46,1.06,k,a,WINGC,.35) for k in(1,-1) for a in(1.95,1.36)];[s.obj(T(smooth([(0,0),(k*.22,-.26),(k*.30,-.72),(k*.12,-1.12),(-k*.05,-.60)]),k*.05,.30,k*.52),CHI,w=.14,k=1.25,glow=.7,gc='#ff3aa8',env=.4) for k in(1,-1)];s.obj(smooth([(0,-.10),(.13,.10),(.12,.52),(0,.86),(-.12,.52),(-.13,.10)]),CHI,w=.10,k=1.4,glow=1.,gc='#ff3aa8');s.obj(T(diamond(.10),0,.18),ramp('#ff3aa8'),w=None,prof='chisel',k=1.5,glow=1.3);s.sparks(40,0,0,1.05,'#ffa8dc',1.9)
def scarf(s,x,y,sc,rot=0,glow=1.):
    A=at((x,y),rot,sc)
    for k in(1,-1):
        for j,(y0,y1) in enumerate(((-.12,-.40),(.12,.14),(.36,.68))):s.obj(A(taper([(k*.36,y0),(k*.68,y0-.02+.03*j),(k*.86,y1)],.085,.02,24)),['#0a0410','#2a0e30','#6a2a68','#c070b0','#ffd0f0','#fff'],w=.02*sc,k=1.4)
        s.obj(A(taper([(k*.09,-.66),(k*.24,-.90),(k*.16,-1.14),(k*.02,-1.18)],.11,.01,30)),'gold',w=.03*sc,k=1.45,glow=glow*.4,gc='#ffb84a')
    s.obj(A(circ(0,-.60,.22,1.,.82)),CHI,w=.09*sc,k=1.3);s.obj(A(smooth([(-.40,-.18),(-.34,-.44),(0,-.52),(.34,-.44),(.40,-.18),(0,-.10)])),CHI,w=.10*sc,k=1.35,glow=glow*.5,gc='#ff3aa8')
    for k in(1,-1):s.obj(A(smooth([(k*.02,-.12),(k*.36,-.16),(k*.52,.12),(k*.46,.52),(k*.24,.82),(k*.02,.92)])),CHI,w=.16*sc,k=1.3,glow=glow,gc='#ff3aa8',env=.9);[s.lines(A(line([(k*(.10+.11*i),-.10),(k*(.13+.12*i),.40),(k*(.08+.07*i),.80-.08*i)],.010)),'#ffc8ec',.9,.2) for i in range(3)];s.flat(A(circ(k*.13,-.66,.045)),'#ffd0f0',2.4,1.)
@ic('octavia_r',*OC)
def _(s):
    s.bg((0,0),rays=.9);[scarf(s,x,y,r,a,.5) for x,y,r,a in((-.64,-.54,.30,-.5),(.62,-.58,.28,.6),(-.66,.56,.27,-1.1),(.66,.52,.30,1.0))];scarf(s,0,.10,.82,0,1.2);s.sparks(34,0,0,1.05,'#ffa8dc',1.8)
@ic('octavia_u',*OC)
def _(s):
    s.bg((0,0),rays=1.5);[s.lines(line([(cos(a)*1.3,sin(a)*1.3),(cos(a+.5)*.42,sin(a+.5)*.60)],.016),('#ff9ad8','#bffff4')[i%2],2.,.9) for i,a in enumerate(np.arange(14)/14*TAU)];P=[(0,-.98),(.30,-.72),(.48,-.24),(.50,.26),(.32,.74),(0,.98),(-.32,.74),(-.50,.26),(-.48,-.24),(-.30,-.72)];s.obj(poly(P),WINGC,w=.16,prof='chisel',k=1.3,glow=1.4,gc='#ff3aa8')
    for a,b_ in(((0,-.98),(.16,-.24)),((.16,-.24),(.50,.26)),((.16,-.24),(-.10,.30)),((-.10,.30),(-.50,.26)),((-.10,.30),(0,.98)),((-.48,-.24),(.16,-.24))):s.lines(line([a,b_],.016),'#ffe8f8',2.,.8)
    s.flat(poly([(-.30,-.62),(-.06,-.80),(.02,-.30),(-.30,-.12)]),'#ffffff',1.,.25);s.star(.10,-.10,.8,'#fff0fa',1.7,.2,6);s.sparks(42,0,0,1.1,'#ffa8dc',2.)
