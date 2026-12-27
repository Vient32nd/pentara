from ic10 import *
from ic10 import _cr
from ic9 import *
from ic6 import glyph,IRN
from motif import *
V1=('#ff2a4a','#ffc0c0');A2=('#ffd070','#8ad0ff');P1=('#ff7a1a','#ffe08a');M1=('#bfe6ff','#ffc0f0');C1=('#ffa84a','#5ae0d0');L1=('#6aa8ff','#ffcf6a')
BLD=['#140003','#4a020e','#a8061e','#f02a44','#ff9aa4','#ffffff'];MRR=['#1a2a44','#4a78a8','#a0c8e8','#e4f4ff','#ffffff','#ffffff'];MRP=['#3a1a44','#8a4a98','#e09ae0','#ffdcf8','#ffffff','#ffffff'];BRS=['#2a1404','#6a3a0c','#c07a20','#f0b04a','#ffe6a8','#ffffff'];COP=['#2a0c04','#7a2c10','#c8602a','#f0965a','#ffd8b0','#ffffff'];FLM=['#3a0602','#a81c08','#ff5a1a','#ffb04a','#fff0b0','#ffffff']
def dropf(s,x,y,r,rot=0,glow=.8,mat=BLD):s.obj(T(smooth([(0,-1.25),(.28,-.62),(.60,-.02),(.56,.42),(.30,.74),(0,.84),(-.30,.74),(-.56,.42),(-.60,-.02),(-.28,-.62)]),x,y,rot,r),mat,w=.30*r,k=1.25,glow=glow,gc='#ff1a3a',env=.5,spec=1.);s.flat(T(smooth([(-.30,-.10),(-.18,-.28),(-.20,.12),(-.32,.22)]),x,y,rot,r),'#ffd8dc',1.2,.8)
def goblf(s,x,y,sc,rot=0,glow=.8):
    A=at((x,y),rot,sc);s.obj(A(smooth([(-.30,.92),(.30,.92),(.26,.82),(.08,.72),(.06,.40),(.12,.30),(.06,.20),(-.06,.20),(-.12,.30),(-.06,.40),(-.08,.72),(-.26,.82)])),'gold',w=.10*sc,k=1.4,glow=glow*.4,gc='#ffc04a',env=.9);s.obj(A(smooth([(-.56,-.62),(.56,-.62),(.54,-.20),(.36,.12),(.10,.24),(-.10,.24),(-.36,.12),(-.54,-.20)])),'gold',w=.22*sc,k=1.35,glow=glow,gc='#ffc04a',env=.95)
    s.obj(A(circ(0,-.62,.56,1.,.24)),'gold',w=.06*sc,k=1.4);s.obj(A(circ(0,-.62,.48,1.,.18)),BLD,w=.08*sc,k=1.1,glow=1.1,gc='#ff1a3a')
    for i in(-1,0,1):s.obj(A(T(diamond(.13),i*.27,-.22+.05*abs(i))),BLD,w=None,prof='chisel',k=1.5,glow=.9,gc='#ff1a3a',sh=.4)
@ic('vermilia_b',*V1)
def _(s):
    s.bg((0,0),rays=.8);s.slash(-.05,.05,.92,-2.8,.4,.28,c0='#ffd8dc',c1='#ff2a4a',c2='#2a0208',k=1.,seed=3)
    for x,y,r in((-.42,.30,.9),(.02,-.04,1.15),(.46,-.38,.9)):s.obj(T(poly([(0,-.62),(.095,-.05),(0,.42),(-.095,-.05)]),x+.10,y,PI/4,r),BLD,w=None,prof='chisel',k=1.6,glow=1.,gc='#ff1a3a',sh=.6)
    dropf(s,-.62,.66,.16,.4);dropf(s,.70,.30,.12,-.3);s.star(.44,-.50,.5,'#ffe0e0',1.4,.2);s.sparks(30,0,0,1.05,'#ff8a98',1.7)
@ic('vermilia_q',*V1)
def _(s):
    s.bg((0,.4),rays=.9);s.obj(circ(0,.62,.92,1.,.28),BLD,w=.10,k=1.1,glow=.9,gc='#ff1a3a')
    for a,L,w in((-1.05,.95,.20),(1.05,.95,.20),(-.66,1.18,.22),(.66,1.18,.22),(-.30,1.36,.23),(.30,1.36,.23),(0,1.50,.25)):s.obj(taper([(sin(a)*.10,.66),(sin(a)*.42*L,.66-cos(a)*.42*L),(sin(a)*.62*L,.66-cos(a)*L)],w,.01,50),BLD,w=.09,k=1.4,glow=.7,gc='#ff1a3a',sh=.8)
    s.star(0,-.62,.5,'#ffe0e0',1.4,.2);s.sparks(34,0,.3,1.05,'#ff8a98',1.8,dirf=-PI/2)
@ic('vermilia_e',*V1)
def _(s):
    s.bg((0,0),rays=.8);s.smoke(mk(smooth([(-.9,.7),(-.6,.1),(-.7,-.4),(-.1,-.7),(.5,-.5),(.9,0),(.6,.5),(.2,.9),(-.4,.9)])),'#c01a34',1.3,5,1.2,'#ff9aa8',.9);wing(s,-.10,.02,.95,1,BLK,6,(.2,1.7),.22,.4,'#ff2a4a');wing(s,.10,.02,.95,-1,BLK,6,(.2,1.7),.22,.4,'#ff2a4a');dropf(s,0,.10,.44,0,1.3);[dropf(s,x,y,r,x) for x,y,r in((-.66,.50,.13),(.64,.54,.12),(-.40,.80,.10),(.36,-.74,.10))];s.sparks(32,0,0,1.05,'#ff8a98',1.7)
@ic('vermilia_r',*V1)
def _(s):
    s.bg((0,.1),rays=.9)
    for i,x in enumerate((-.22,-.02,.16)):s.ribbon([(-.02+x*.3,-.34),(-.34+x,.10),(-.40+x*1.2,.60),(-.36+x*1.6,1.1)],.26,c0='#ffd0d8',c1='#f0182e',c2='#3a0208',k=1.1,seed=i+2,tp=(.2,.5))
    goblf(s,.22,-.34,.74,-1.15,1.1);s.obj(circ(-.26,.94,.62,1.,.20),BLD,w=.08,k=1.1,glow=.9,gc='#ff1a3a');[dropf(s,x,y,r) for x,y,r in((-.72,.30,.11),(.14,.52,.12),(-.70,.72,.08))];s.sparks(30,-.2,.4,1.05,'#ff8a98',1.7)
@ic('vermilia_u',*V1)
def _(s):
    s.bg((0,0),rays=1.3);magic(s,0,0,.96,6,2,'#ff2a4a',.7)
    for k in(1,-1):s.ribbon([(-.62,.36*k),(-.2,.62*k),(.2,.20*k),(.62,.36*k)],.16,c0='#ffd0d8',c1='#ff2a4a',c2='#2a0208',k=1.,seed=k+4,tp=(.2,.2))
    from ic6 import gheart
    gheart(s,-.46,0,.40,-.16,1.1,3);gheart(s,.46,0,.40,.16,1.1,5);[dropf(s,x,y,.10,PI/2,.8) for x,y in((-.10,-.02),(.10,.03))];s.star(-.46,-.10,.4,'#ffe0e0',1.3,.2);s.sparks(40,0,0,1.1,'#ff8a98',1.8)
# ================================================================ Astoria
def swd(s,x,y,rot,sc=1.,glow=.8):sword(s,x,y,rot,sc,1.55,.18,'silver','gold',ramp('#1a3a8a'),glow,'#ffd070')
def scalef(s,x,y,sc,tilt=0.,glow=.8):
    A=at((x,y),0,sc);s.obj(A(taper([(0,-.62),(0,.70)],.13,.10,30,prof=lambda t:np.ones_like(t))),'gold',w=.05*sc,k=1.45,glow=glow*.5,gc='#ffc04a',env=.9);s.obj(A(smooth([(-.32,.78),(.32,.78),(.22,.66),(-.22,.66)])),'gold',w=.05*sc,k=1.4);L=.74;p=[(-L*cos(tilt),-.52-L*sin(tilt)),(L*cos(tilt),-.52+L*sin(tilt))]
    s.obj(A(taper([p[0],(-.35*cos(tilt),-.60-.35*sin(tilt)),(0,-.56),(.35*cos(tilt),-.60+.35*sin(tilt)),p[1]],.075,.075,60,prof=lambda t:.7+.6*np.sin(np.clip(t,0,1)*PI))),'gold',w=.03*sc,k=1.45,glow=glow*.5,gc='#ffc04a',env=.95)
    for q in p:
        for d in(-.24,0,.24):s.lines(A(line([q,(q[0]+d,q[1]+.52)],.013)),'#ffd98a',1.3,.4)
        s.obj(A(smooth([(q[0]-.32,q[1]+.52),(q[0]+.32,q[1]+.52),(q[0]+.20,q[1]+.70),(q[0],q[1]+.75),(q[0]-.20,q[1]+.70)])),'gold',w=.08*sc,k=1.4,glow=glow*.6,gc='#ffc04a',env=.95)
    s.obj(A(circ(0,-.62,.12)),'gold',w=.05*sc,k=1.45,glow=glow);s.obj(A(T(diamond(.10),0,-.62)),ramp('#4ab0ff'),w=None,prof='chisel',k=1.5,glow=1.);return [(x+q[0]*sc,y+(q[1]+.44)*sc) for q in p]
@ic('astoria_b',*A2)
def _(s):
    s.bg((0,0),rays=.9);s.slash(-.05,.05,.94,-2.7,.5,.28,c0='#fffae8',c1='#ffd070',c2='#4a2a04',k=.9,seed=3);s.slash(.0,.05,.70,-2.5,.3,.14,c0='#e8f8ff',c1='#6ab8ff',c2='#0a2a5a',k=.8,seed=7);swd(s,.10,-.02,PI/4,1.08,1.);s.star(.62,-.62,.6,'#fff',1.5,.2);s.sparks(32,0,0,1.05,'#ffe9b0',1.7)
@ic('astoria_q',*A2)
def _(s):
    s.bg((0,.1),rays=1.);scalef(s,0,.02,1.02,.42,1.);s.star(.66,.68,.8,'#fff4d0',1.8,.2);[s.lines(ring(.66,.80,r,.03,0,TAU,.3),'#ffd070',k,.7) for r,k in((.30,1.5),(.46,1.))];s.sparks(34,.4,.5,1.05,'#ffe9b0',1.8)
@ic('astoria_e',*A2)
def _(s):
    s.bg((.2,0),rays=.9);[s.ribbon([(-1.1,y+.5),(-.4,y+.25),(.4,y)],.20,c0='#ffffff',c1=c,c2='#3a2004',k=.9,seed=i,tp=(.8,.2)) for i,(y,c) in enumerate(((-.30,'#ffd070'),(.05,'#8ad0ff'),(.38,'#ffd070')))];s.obj(T(shield(1.10,1.34),.12,.02,.12),['#4a3a1a','#a89060','#ead8b0','#fffaf0','#fff','#fff'],w=.14,dome=.5,k=1.1,glow=.9,gc='#ffd070',sh=.6);s.obj(T(ring(0,0,.34,.07),.12,.0),'gold',w=.03,k=1.4,glow=.6);swd(s,.12,.02,.12,.62,.8);s.sparks(34,.1,0,1.05,'#ffe9b0',1.7,dirf=PI)
@ic('astoria_r',*A2)
def _(s):
    s.bg((0,.5),rays=1.1);magic(s,0,.64,.92,6,2,'#ffd070',.8,.34)
    for x,r,sc in((-.56,-.30,.84),(.56,.30,.84),(0,0,1.02)):sword(s,x,-.10 if x else -.02,PI+r,sc,1.55,.20,'silver','gold',ramp('#1a3a8a'),.9,'#ffd070');s.star(x*.72,.62 if x else .74,.5,'#fff4d0',1.5,.2)
    s.sparks(36,0,.5,1.05,'#ffe9b0',1.8,dirf=-PI/2)
@ic('astoria_u',*A2)
def _(s):
    s.bg((0,-.1),rays=1.6);s.lines(ring(0,-.06,.94,.030),'#ffd070',1.3,.7);s.lines(ring(0,-.06,.86,.012),'#fff4d0',1.2,.5);P=scalef(s,0,.02,1.04,-.16,1.1)
    from ic6 import gheart
    for (x,y),c in zip(P,('#3ad07a','#ff3a4a')):s.obj(T(lambda f:heart_(f),x,y-.02,0,.26),ramp(c),w=.10,dome=.7,k=1.3,glow=1.3,gc=c,sh=.4)
    s.star(0,-.62,.6,'#fff',1.6,.2);s.sparks(40,0,0,1.1,'#ffe9b0',1.8)
def heart_(c):
    c.move_to(0,1.0);c.curve_to(-.35,.62,-1.05,.22,-1.05,-.36);c.curve_to(-1.05,-.86,-.40,-1.04,0,-.52);c.curve_to(.40,-1.04,1.05,-.86,1.05,-.36);c.curve_to(1.05,.22,.35,.62,0,1.0);c.close_path();c.fill()
# ================================================================ Phaedra
def plumf(s,x,y,rot,sc=1.,glow=.9,mat=FLM):
    A=at((x,y),rot,sc);s.obj(A(smooth([(0,-.95),(.16,-.62),(.24,-.18),(.20,.24),(.09,.58),(0,.72),(-.09,.58),(-.20,.24),(-.24,-.18),(-.16,-.62)])),mat,w=.14*sc,k=1.35,glow=glow,gc='#ff6a1a',sh=.6);s.lines(A(line([(0,.92),(0,-.80)],.026)),'#fff0b0',1.6,.7)
    for i in range(7):
        t=-.62+i*.18;[s.lines(A(line([(0,t+.14),(k*.17*(1-abs(t)*.5),t)],.011)),'#ffd070',1.,.3) for k in(1,-1)]
def birdf(s,x,y,sc,rot=0,glow=1.):
    for k in(1,-1):
        for i in range(6):a=.15+i*.24;plumf(s,x+k*sc*(.20+.40*sin(a)*.9),y+sc*(-.06-.26*cos(a)),k*(1.45-a*.72),sc*(.62-.03*i),.5)
    for a in(-.34,0,.34):plumf(s,x+sin(a)*.42*sc,y+.60*sc,PI-a,sc*.50,.6)
    s.obj(at((x,y),rot,sc)(smooth([(0,-.62),(.12,-.56),(.17,-.40),(.13,-.22),(.22,.06),(.15,.36),(0,.50),(-.15,.36),(-.22,.06),(-.13,-.22),(-.17,-.40),(-.12,-.56)])),['#6a1a04','#d85a0c','#ffa02a','#ffd86a','#fff6c8','#fff'],w=.16*sc,k=1.3,glow=glow,gc='#ff7a1a');s.obj(at((x,y),rot,sc)(poly([(-.065,-.44),(.065,-.44),(0,-.24)])),'gold',w=None,prof='chisel',k=1.5)
    for k in(1,-1):s.flat(circ(x+k*.068*sc,y-.47*sc,.026*sc),'#2a0804',1.,1.);plumf(s,x+k*.07*sc,y-.80*sc,k*.30,sc*.24,.5)
@ic('phaedra_b',*P1)
def _(s):
    s.bg((.2,-.2),rays=.8);[s.fire([(-1.0+d,.98+d*.4),(-.4+d,.44+d*.4),(.1+d,-.05+d*.4)],.34,1.,i+2,WFR,tur=.5,hot=.4) for i,d in enumerate((-.10,.30))];plumf(s,-.18,-.02,PI/4,.96);plumf(s,.32,.36,PI/4,.80);s.star(.44,-.62,.5,'#fff0c0',1.4,.2);s.sparks(34,0,0,1.05,'#ffc07a',1.8,dirf=2.3)
@ic('phaedra_q',*P1)
def _(s):
    s.bg((0,.4),rays=1.);flames(s,0,1.06,1.05,7,WFR,1.4,.8,4)
    for x,y,r,sc in((-.68,-.16,.16,.66),(.68,-.16,-.16,.66),(-.36,-.34,.08,.74),(.36,-.34,-.08,.74),(0,-.10,0,.98)):plumf(s,x,y,PI+r,sc,.8)
    s.sparks(38,0,.3,1.05,'#ffc07a',1.9,dirf=-PI/2)
@ic('phaedra_e',*P1)
def _(s):
    s.bg((0,-.1),rays=1.);s.fire([(-.05,1.1),(.05,.5),(0,-.1)],.72,1.3,4,WFR,tur=.5,hot=.4);birdf(s,0,-.16,.84,0,1.1);s.sparks(36,0,.3,1.05,'#ffc07a',1.9,dirf=PI/2)
@ic('phaedra_r',*P1)
def _(s):
    s.bg((0,.1),rays=.9);tornado(s,0,-.92,.92,.88,.20,'#ff7a1a',9,3,1.1,.10,'#3a0a02')
    for x,y,r,sc in((-.62,-.44,.9,.42),(.58,-.10,-1.1,.40),(-.36,.36,1.3,.34),(.44,-.66,-.6,.36)):plumf(s,x,y,r,sc,.7)
    s.sparks(40,0,0,1.05,'#ffc07a',1.9)
@ic('phaedra_u',*P1)
def _(s):
    s.bg((0,.1),rays=1.6);flames(s,0,1.06,1.2,8,WFR,1.5,1.1,4);birdf(s,0,-.24,.88,0,1.1);s.obj(smooth([(0,.18),(.24,.30),(.36,.58),(.28,.86),(0,.98),(-.28,.86),(-.36,.58),(-.24,.30)]),['#120604','#3a1a12','#6a3424','#a8604a','#ffc0a0','#fff'],w=.20,k=1.2,glow=1.,gc='#ff7a1a');[s.lines(line(p,.020),'#ffd86a',2.,.9) for p in([(-.02,.26),(.08,.44),(-.04,.60),(.06,.78)],[(.08,.44),(.24,.54)],[(-.04,.60),(-.24,.68)],[(-.10,.38),(-.26,.46)])];s.sparks(44,0,0,1.1,'#ffc07a',2.,dirf=-PI/2)
# ================================================================ Mirelle
def shf(s,x,y,rot,L,w,mat=MRR,seed=1,glow=.6,gc='#a8e0ff'):
    P=[(-.35*w,.46*L),(-.50*w,.08*L),(-.20*w,-.36*L),(.02*w,-.52*L),(.36*w,-.20*L),(.50*w,.18*L),(.26*w,.50*L)];s.facets(mk(T(poly(P),x,y,rot)),mat,7,1.,seed,.7,glow=glow,gc=gc) if 0 else s.obj(T(poly(P),x,y,rot),mat,w=.05,prof='chisel',k=1.3,glow=glow,gc=gc,sh=.7,env=1.,spec=1.)
    s.flat(T(poly([(-.30*w,.20*L),(.16*w,-.30*L),(.26*w,-.22*L),(-.20*w,.32*L)]),x,y,rot),'#ffffff',1.1,.65);s.flat(T(poly([(-.02*w,.34*L),(.34*w,-.04*L),(.38*w,.02*L),(.04*w,.38*L)]),x,y,rot),'#ffffff',1.,.45)
def ovalf(s,x,y,sc,rot=0,glow=.8,mat=MRR):
    A=at((x,y),rot,sc)
    for i in range(12):a=i/12*TAU;p=(cos(a)*.62,sin(a)*.84);s.obj(A(circ(p[0],p[1],.095 if i%3 else .14)),'silver',w=.05*sc,k=1.4,glow=glow*.3,gc='#c8e8ff',sh=.5)
    s.obj(A(circ(0,0,.62,1.,1.35)),'silver',w=.10*sc,k=1.4,glow=glow,gc='#a8e0ff',env=1.);s.obj(A(circ(0,0,.49,1.,1.42)),mat,w=.16*sc,k=1.,sh=.3,env=1.);s.flat(A(poly([(-.40,.30),(.18,-.62),(.34,-.50),(-.30,.50)])),'#ffffff',1.1,.55);s.flat(A(poly([(-.10,.58),(.40,-.18),(.45,-.06),(.0,.64)])),'#ffffff',1.,.35);[s.obj(A(T(diamond(.13),0,k*.90)),ramp('#ff9aea'),w=None,prof='chisel',k=1.5,glow=1.) for k in(1,-1)]
@ic('mirelle_b',*M1)
def _(s):
    s.bg((.2,-.2),rays=.8);[s.ribbon([(-1.05,.95+d),(-.4,.40+d),(.2+d*.2,-.10+d*.6)],.14,c0='#ffffff',c1=c,c2='#1a2a5a',k=.9,seed=i,tp=(.8,.2)) for i,(d,c) in enumerate(((-.3,'#bfe6ff'),(.1,'#ffc0f0'),(.4,'#bfe6ff')))];shf(s,-.26,-.36,PI/4,.92,.44,MRR,1);shf(s,.40,.34,PI/4,.84,.40,MRP,2,.6,'#ffb0f0');shf(s,.20,-.14,PI/4,1.20,.52,MRR,3,1.);s.star(.58,-.56,.5,'#fff',1.5,.2);s.sparks(32,0,0,1.05,'#e0f4ff',1.7)
@ic('mirelle_q',*M1)
def _(s):
    s.bg((0,0),rays=1.);Q=[(cos(a)*.66,sin(a)*.62) for a in(np.arange(6)/6*TAU+PI/6)];
    for i in range(6):a,b=Q[i],Q[(i+2)%6];s.lines(line([a,b],.024),('#bfe6ff','#ffc0f0')[i%2],2.,.9)
    for i,(x,y) in enumerate(Q):ovalf(s,x,y,.34,atan2_(x,y),.6,(MRR,MRP)[i%2])
    s.star(0,0,.6,'#fff',1.7,.2,6);s.sparks(30,0,0,1.05,'#e0f4ff',1.7)
def atan2_(x,y):return math.atan2(x,-y)*.35
@ic('mirelle_e',*M1)
def _(s):
    s.bg((0,0),rays=.9);ovalf(s,-.40,.06,.86,-.10,.9);ovalf(s,.52,-.10,.58,.12,.7,MRP);s.ribbon([(-.36,.10),(-.05,-.22),(.24,.04),(.52,-.10)],.20,c0='#ffffff',c1='#bfe6ff',c2='#3a2a6a',k=1.1,seed=4,tp=(.2,.2));s.star(-.40,.06,.7,'#fff',1.6,.2);s.star(.52,-.10,.5,'#ffe0fa',1.5,.2);s.sparks(32,0,0,1.05,'#e0f4ff',1.7)
@ic('mirelle_r',*M1)
def _(s):
    s.bg((0,0),rays=1.)
    for lay,(n,R,L,w) in enumerate(((10,.74,.50,.26),(8,.46,.44,.24),(6,.20,.40,.22))):
        for i in range(n):a=i/n*TAU+lay*.3;shf(s,cos(a)*R,sin(a)*R,a+PI/2,L,w,(MRR,MRP)[(i+lay)%2],i,.4,('#a8e0ff','#ffb0f0')[(i+lay)%2])
    s.star(0,0,.7,'#fff',1.9,.2,6);s.sparks(30,0,0,1.05,'#e0f4ff',1.7,r0=.7)
@ic('mirelle_u',*M1)
def _(s):
    s.bg((0,0),rays=1.5)
    for i in range(8):a=i/8*TAU+.2;shf(s,cos(a)*.86,sin(a)*.86,a+PI/2,.50,.24,(MRR,MRP)[i%2],i,.5)
    ovalf(s,0,.0,1.0,0,1.2);s.obj(T(poly([(-.92,-.34),(-.30,-.10),(-.36,-.22),(-.02,.02),(-.40,.16),(-.32,.06),(-.94,-.12)]),0,0),ramp('#ff4a6a'),w=None,prof='chisel',k=1.5,glow=1.,gc='#ff4a6a') if 0 else None;s.bolt((-1.02,-.56),(-.04,.02),'#ff8aa0',1.1,.10,.028,2,3);s.bolt((-.04,.02),(-1.02,.58),'#bfe6ff',1.4,.10,.034,2,6);s.star(-.04,.02,.7,'#fff',1.8,.2);s.sparks(36,0,0,1.1,'#e0f4ff',1.8)
# ================================================================ Cordelia
def wrf(s,x,y,rot,sc=1.,glow=.7):
    A=at((x,y),rot,sc);s.obj(A(rrect(-.075,-.42,.15,1.30,.05)),IRN,w=.04*sc,k=1.4,glow=glow*.3,gc='#ffa84a',env=.9);[s.obj(A(rrect(-.10,q,.20,.07,.02)),BRS,w=.02,k=1.4) for q in(-.36,.10,.46,.80)];s.obj(A(poly([(-.13,-.40),(-.36,-.62),(-.42,-.92),(-.28,-1.18),(-.16,-1.14),(-.20,-.88),(-.06,-.74),(.10,-.76),(.20,-.90),(.14,-1.18),(.30,-1.20),(.42,-.92),(.36,-.62),(.13,-.40)])),'silver',w=.09*sc,k=1.35,glow=glow,gc='#ffa84a',env=1.);cg(s,*tr_(x,y,rot,sc,0,-.50),.15*sc,10,.42,BRS,.6)
def tr_(x,y,r,sc,a,b):return x+(cos(r)*a-sin(r)*b)*sc,y+(sin(r)*a+cos(r)*b)*sc
def cg(s,x,y,r,n=12,h=.5,mat=BRS,glow=.7,rot=0.):cog(s,x,y,r,n,h,mat,rot,glow,'#ffa84a')
def stm(s,P,k=1.,sd=3):s.smoke(mk(smooth(P)),'#c8d0da',k,sd,1.1,'#ffffff',.8)
@ic('cordelia_b',*C1)
def _(s):
    s.bg((0,0),rays=.8);s.slash(-.05,.05,.92,-2.7,.4,.24,c0='#fff2d8',c1='#ffa84a',c2='#3a1604',k=.9,seed=3);wrf(s,-.02,.12,.70,.92,1.);cg(s,.62,.34,.26,12,.45,COP,.7,.2);cg(s,-.66,-.40,.20,10,.45,BRS,.6);s.star(.52,-.58,.6,'#fff0d0',1.4,.2);s.sparks(34,0,0,1.05,'#ffd090',1.8)
@ic('cordelia_q',*C1)
def _(s):
    s.bg((0,.1),rays=.9);[s.obj(taper([(0,.30),(k*.34,.66),(k*.62,1.02)],.15,.11,30),IRN,w=.05,k=1.4,glow=.3) for k in(1,-1)];s.obj(taper([(0,.30),(0,1.0)],.15,.12,20),IRN,w=.05,k=1.4);stm(s,[(-.36,-.62),(-.52,-.96),(-.16,-1.06),(.0,-.70)],.9,4)
    for y in(-.16,.12):s.obj(rrect(.10,y-.075,.84,.15,.04),IRN,w=.05,k=1.45,glow=.4,gc='#ffa84a');s.obj(rrect(.84,y-.105,.13,.21,.03),BRS,w=.03,k=1.4);s.star(1.0,y,.4,'#ffe0a0',1.5,.2);s.glow(1.0,y,.24,'#ffa84a',1.2)
    s.obj(circ(-.10,0,.44),BRS,w=.20,k=1.3,glow=.9,gc='#ffa84a',env=.95);cg(s,-.14,.02,.27,12,.46,COP,.6);s.obj(circ(-.14,.02,.09),ramp('#4ae0d0'),w=.05,k=1.2,glow=1.4,gc='#4ae0d0');s.sparks(30,.4,0,1.05,'#ffd090',1.8)
@ic('cordelia_e',*C1)
def _(s):
    s.bg((-.3,.2),rays=.9);[stm(s,[(-1.1,.9-d),(-.7,.4-d),(-.2,.1-d*.4),(.1,.2-d*.3),(-.3,.7-d*.6),(-.8,1.1-d*.7)],1.,i+3) for i,d in enumerate((0,.36))];s.fire([(-.72,.66),(-.40,.36),(-.02,.02)],.42,1.1,5,WFR,tur=.5,hot=.4);A=at((.26,-.22),PI/4,.92);s.obj(A(smooth([(-.30,.44),(.30,.44),(.34,-.10),(.22,-.50),(0,-.66),(-.22,-.50),(-.34,-.10)])),BRS,w=.20,k=1.3,glow=.9,gc='#ffa84a',env=.95);[s.obj(A(rrect(-.35,q,.70,.08,.02)),IRN,w=.03,k=1.4) for q in(.24,-.16)];s.obj(A(smooth([(-.24,.46),(.24,.46),(.34,.70),(-.34,.70)])),IRN,w=.06,k=1.4);s.obj(A(circ(0,.04,.13)),'white',w=.05,k=1.1,sh=.3);s.lines(A(line([(0,.04),(.07,-.03)],.022)),'#e02a1a',1.4,.3);s.sparks(34,0,0,1.05,'#ffd090',1.9,dirf=2.3)
@ic('cordelia_r',*C1)
def _(s):
    s.bg((0,.1),rays=.9);[s.ribbon([(-1.1,y),(-.5,y-.02),(.0,y-.05)],.12,c0='#fff2d8',c1='#ffa84a',c2='#3a1604',k=.8,seed=i,tp=(.8,.2)) for i,y in enumerate((-.42,.02,.46))];cg(s,.10,-.02,.84,18,.62,BRS,1.1,.1);cg(s,.10,-.02,.44,12,.44,COP,.7,.3);s.obj(circ(.10,-.02,.13),ramp('#4ae0d0'),w=.06,k=1.2,glow=1.3,gc='#4ae0d0');s.obj(line([(-1.05,.92),(1.05,.92)],.06),IRN,w=.03,k=1.3);s.sparks(40,.1,.84,1.05,'#ffd090',2.,dirf=PI)
@ic('cordelia_u',*C1)
def _(s):
    s.bg((0,-.1),rays=1.4);stm(s,[(-.30,-.58),(-.74,-.86),(-.42,-1.12),(.24,-1.08),(.70,-.90),(.26,-.60)],1.1,4);[s.obj(poly([(k*.30,.56),(k*.40,.56),(k*1.06,1.06),(k*.84,1.06)]),IRN,w=.04,k=1.3) for k in(1,-1)];[s.obj(poly([(-.36-.16*i,.66+.14*i),(.36+.16*i,.66+.14*i),(.40+.17*i,.72+.15*i),(-.40-.17*i,.72+.15*i)]),WD,w=.03,k=1.2) for i in range(3)]
    s.obj(smooth([(-.17,-.42),(.17,-.42),(.24,-.86),(.30,-.94),(-.30,-.94),(-.24,-.86)]),IRN,w=.10,k=1.4,glow=.4,gc='#ffa84a');s.obj(circ(0,.06,.60),IRN,w=.12,k=1.35,glow=.8,gc='#ffa84a',env=.9);s.obj(ring(0,.06,.53,.045),BRS,w=.03,k=1.5);[s.obj(circ(cos(i/14*TAU)*.53,.06+sin(i/14*TAU)*.53,.026),BRS,w=.02,k=1.5,sh=.3) for i in range(14)];s.obj(circ(0,.06,.44),['#04140f','#0c3230','#1a5a58','#4a9a94','#a8e0d8','#fff'],w=.20,k=1.2,dome=.6,sh=.4)
    s.obj(circ(0,-.30,.21),BRS,w=.05,k=1.45,glow=1.4,gc='#ffd070');s.flat(circ(0,-.30,.155),'#fff0b8',2.4,1.);s.star(0,-.30,1.0,'#fff0c0',1.8,.0);s.obj(rrect(-.62,.50,1.24,.16,.03),LAQ,w=.04,k=1.4);[s.obj(poly([(i*.13-.035,.66),(i*.13+.035,.66),(i*.19+.03,1.0),(i*.19-.03,1.0)]),BRS if i%2 else LAQ,w=.02,k=1.4) for i in range(-4,5)];s.sparks(36,0,.4,1.1,'#ffd090',1.9)
# ================================================================ Lucan
def spf(s,x,y,rot,sc=1.,k=0,glow=.8):
    A=at((x,y),rot,sc);G='gold' if k==0 else 'silver';gc='#ffb84a' if k==0 else '#6ab0ff';s.obj(A(rrect(-.032,-.50,.064,1.62,.02)),['#04060e','#141c34','#2c3c64','#5a74a8','#b8ccf0','#fff'],w=.02,k=1.4,glow=glow*.3,gc=gc);[s.obj(A(rrect(-.055,q,.11,.045,.015)),G,w=.02,k=1.4) for q in(-.42,-.10,.30,.70,1.04)];s.obj(A(smooth([(0,-1.18),(.09,-.90),(.13,-.70),(.06,-.50),(-.06,-.50),(-.13,-.70),(-.09,-.90)])),'silver' if k else AUR,w=None,prof='chisel',k=1.6,glow=glow,gc=gc,sh=.6)
    if k==0:[s.obj(A(taper([(j*.05,-.52),(j*.20,-.62),(j*.30,-.84)],.08,.01,24)),'gold',w=.03,k=1.45,glow=.4,gc=gc) for j in(1,-1)]
    else:s.obj(A(taper([(-.12,-.86),(.16,-.80),(.30,-.58),(.18,-.36),(-.06,-.34)],.02,.02,50,prof=lambda t:.4+3.4*np.sin(np.clip(t,0,1)*PI))),'silver',w=.03,k=1.45,glow=.6,gc=gc)
    s.obj(A(T(diamond(.075),0,-.50)),ramp('#ff8a1a' if k==0 else '#4aa0ff'),w=None,prof='chisel',k=1.5,glow=1.2,gc=gc,sh=.3)
@ic('lucan_b',*L1)
def _(s):
    s.bg((0,0),rays=.9);s.slash(0,.05,.90,-2.6,.2,.20,c0='#fff6dc',c1='#ffb84a',c2='#3a1c04',k=.8,seed=3);s.slash(0,.05,.90,-3.4,-.6,.20,c0='#e8f4ff',c1='#6ab0ff',c2='#04163a',k=.8,seed=6);spf(s,.10,.10,.72,.92,0,1.);spf(s,-.10,.10,-.72,.92,1,1.);s.star(0,-.02,.6,'#fff',1.6,.2);s.sparks(32,0,0,1.05,'#d8e8ff',1.7)
@ic('lucan_q',*L1)
def _(s):
    s.bg((0,.5),rays=1.);magic(s,0,.66,.90,5,2,'#6aa8ff',.7,.34);spf(s,-.22,-.02,PI-.42,1.0,0,1.);spf(s,.22,-.02,PI+.42,1.0,1,1.);s.star(0,.70,.8,'#fff',1.9,.2,6);s.glow(0,.70,.4,'#8ab8ff',1.3);s.sparks(36,0,.6,1.05,'#d8e8ff',1.8,dirf=-PI/2)
@ic('lucan_e',*L1)
def _(s):
    s.bg((.2,-.2),rays=.9);s.ribbon([(-.70,1.0),(-.66,.2),(-.20,-.50),(.50,-.66),(.98,-.30)],.36,c0='#ffffff',c1='#6aa8ff',c2='#0a1a4a',k=1.,seed=4,tp=(.5,.5));spf(s,-.44,.10,.18,.98,1,.9);s.obj(T(poly([(.98,-.24),(.52,-.44),(.60,-.24),(.40,-.02),(.62,-.06)]),0,0),AUR,w=None,prof='chisel',k=1.5,glow=1.2,gc='#ffb84a');s.star(.70,-.34,.6,'#fff',1.7,.2);s.sparks(36,0,0,1.05,'#d8e8ff',1.8)
@ic('lucan_r',*L1)
def _(s):
    s.bg((0,0),rays=1.2);r_=np.random.default_rng(4)
    for i in range(12):a=i/12*TAU+.1;c=('#ffb84a','#6ab0ff')[i%2];s.ribbon([(cos(a)*.10,sin(a)*.10),(cos(a)*.5,sin(a)*.5),(cos(a)*1.08,sin(a)*1.08)],.10,c0='#ffffff',c1=c,c2='#04102a',k=1.,seed=i,tp=(.5,.1))
    for i in range(6):a=i/6*TAU+.1;A=at((cos(a)*.60,sin(a)*.60),a+PI/2,.62);s.obj(A(smooth([(0,-.60),(.12,-.20),(.07,.20),(-.07,.20),(-.12,-.20)])),AUR if i%2 else 'silver',w=None,prof='chisel',k=1.6,glow=.9,gc=('#6ab0ff','#ffb84a')[i%2])
    s.star(0,0,.9,'#fff',2.1,.2,6);s.sparks(40,0,0,1.1,'#d8e8ff',1.9)
@ic('lucan_u',*L1)
def _(s):
    s.bg((0,-.2),rays=1.5);s.fire([(-1.0,-1.0),(-.5,-.40),(-.05,.22)],.40,1.1,4,WFR,tur=.4,hot=.5);s.ribbon([(1.0,-1.0),(.5,-.40),(.05,.22)],.44,c0='#ffffff',c1='#6ab0ff',c2='#04163a',k=1.1,seed=5,tp=(.6,.2));s.obj(circ(0,-.34,.36),['#000104','#040814','#0c1428','#1c2c50','#5a7ab0','#fff'],w=.20,k=1.,glow=1.6,gc='#ffd88a');s.lines(ring(0,-.34,.385,.030),'#ffe0a0',2.4,1.2);spf(s,-.30,.24,PI-.60,.82,0,1.);spf(s,.30,.24,PI+.60,.82,1,1.);s.star(0,.74,.8,'#fff',1.9,.2,6);s.sparks(40,0,0,1.1,'#d8e8ff',1.9)
