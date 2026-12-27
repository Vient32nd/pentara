from ic9 import *
from ic9 import _cr
from ic8 import *
from ic6 import glyph,IRN
from motif import *
S1=('#c84aff','#ffe08a');T1=('#ffb02a','#3a8aff');R1=('#ff2a3a','#ffd08a');D1=('#ff8a1a','#ffd86a')
HYP=['#12041c','#3a0c5c','#8a2ad0','#cf7aff','#f4d0ff','#ffffff'];LAQ=['#1c0206','#5a0a10','#a81a1c','#e0504a','#ffb8a0','#ffffff'];SKN=['#241608','#5c3e20','#9a7444','#cba671','#ecd3a4','#fff2d8'];WLF=['#1a0206','#5a0810','#c01426','#ff4a4a','#ffb0a0','#ffffff'];PMP=['#180401','#4a1402','#a83a04','#e86a10','#ff9c3c','#ffe0b0'];BLK=['#040506','#12161c','#2c343e','#5a6674','#b0bcc8','#ffffff'];WD=['#160804','#4a2210','#8a4a22','#c07a40','#f0c08a','#ffffff']
def spirl(s,x,y,r,arms=2,rot=0,mat=HYP,glow=1.,gc='#d86aff',turn=1.45,w=.30,back=True):
    if back:s.flat(circ(x,y,r*1.0),'#0c0214',1.,.85)
    for k in range(arms):
        P=[(x+cos(rot+k*TAU/arms+t*turn*TAU)*r*(.04+.92*t**1.05),y+sin(rot+k*TAU/arms+t*turn*TAU)*r*(.04+.92*t**1.05)) for t in np.linspace(0,1,46)];s.obj(taper(P,r*w*.18,r*w,140,prof=lambda t:np.clip(.25+.85*t,0,1)*np.sqrt(np.clip((1-t)*9,0,1))),mat,w=r*.09,k=1.35,glow=glow,gc=gc,sh=.4,nzk=.05)
def ringg(s,x,y,r,w=.05,glow=.6,mat='gold'):s.obj(ring(x,y,r,w),mat,w=w*.45,k=1.4,glow=glow,gc='#ffc04a',env=.9)
def watchf(s,x,y,sc,rot=0,ch=True,glow=.8):
    a=lambda u,v:(x+(cos(rot)*u-sin(rot)*v)*sc,y+(sin(rot)*u+cos(rot)*v)*sc)
    if ch:
        for i in range(9):p=a(0,-1.02-i*.21);s.obj(ring(p[0],p[1],.085*sc,.040*sc,0,TAU,.5 if i%2 else 1.),'gold',w=.02*sc,k=1.4,sh=.4)
    p=a(0,-.86);s.obj(circ(p[0],p[1],.14*sc),'gold',w=.06*sc,k=1.4);s.obj(circ(x,y,.76*sc),'gold',w=.14*sc,k=1.35,glow=glow,gc='#ffc04a',env=.95);s.obj(circ(x,y,.60*sc),['#6a5a78','#b0a0c0','#e8dcf0','#fffaff','#ffffff','#ffffff'],w=.10*sc,k=1.1,sh=.3);spirl(s,x,y,.50*sc,2,rot+.6,HYP,.5,'#d86aff',1.5,.24,False)
    for i in range(12):q=i/12*TAU;s.flat(circ(x+cos(q)*.545*sc,y+sin(q)*.545*sc,.022*sc),'#3a0c5c',1.,.9)
@ic('silas_b',*S1)
def _(s):
    s.bg((0,0),rays=.9);s.ribbon([(-1.05,.9),(-.5,.55),(.1,.1)],.44,c0='#ffffff',c1='#d86aff',c2='#2a0648',k=1.,seed=4,tp=(.7,.3));spirl(s,-.62,.58,.26,3,1.);spirl(s,.12,-.10,.74,3,.3,glow=1.3);ringg(s,.12,-.10,.80,.045);s.star(.12,-.10,.6,'#fff',1.7,.2);s.sparks(34,0,0,1.05,'#ffb0ff',1.7)
@ic('silas_q',*S1)
def _(s):
    s.bg((0,.1),rays=1.);spirl(s,0,.12,1.0,2,.2,HYP,.7,turn=1.2,w=.34)
    for a,k in((-.62,.35),(.62,.35)):s.glow(sin(-a)*1.5,-1.1+cos(a)*1.6,.34,'#ffc04a',k)
    watchf(s,.05,.24,.74,.10,True,1.2);s.star(-.22,-.02,.5,'#fff',1.6,.2);s.sparks(34,0,0,1.1,'#ffd8a0',1.7,r0=.7)
@ic('silas_e',*S1)
def _(s):
    s.bg((0,0),rays=.8);V_=['#1c0206','#5a0418','#a80e34','#e0486a','#ffb0c0','#fff']
    s.glow(0,.02,.9,'#a03af0',.8)
    for k in(1,-1):
        for i in range(4):x0=k*(1.02-i*.15);s.obj(smooth([(x0+.10,-1.1),(x0-.10,-1.1),(x0-.10-k*.05*i,-.2),(x0-.07+k*.04*i,.55),(x0-.12+k*.10*i,1.1),(x0+.12+k*.10*i,1.1),(x0+.10+k*.02*i,.4)]),V_,w=.10,k=1.35,glow=.3,gc='#ff4a7a',sh=.7)
        s.obj(taper([(k*1.02,.36),(k*.72,.48),(k*.44,.34)],.08,.05,30),'gold',w=.03,k=1.4,glow=.4)
    spirl(s,0,.02,.52,2,.4,glow=1.2,back=False);ringg(s,0,.02,.56,.035);[card(s,x,y,r,.34,2,'#c84aff',.5) for x,y,r in((-.30,.62,-.5),(.34,-.60,.6))] if 0 else None;s.star(0,.02,.6,'#fff',1.6,.2);s.sparks(36,0,0,1.05,'#ffb0ff',1.8,r0=.5)
@ic('silas_r',*S1)
def _(s):
    s.bg((0,.2),rays=.8)
    for i,(y,r) in enumerate(((-.40,.98),(.10,.78),(.52,.56))):
        for k in range(2):
            P=[(cos(k*PI+t*1.3*TAU)*r*(.06+.9*t),y+sin(k*PI+t*1.3*TAU)*r*.30*(.06+.9*t)) for t in np.linspace(0,1,40)];s.obj(taper(P,.02,.13*r,120,prof=lambda t:.25+.85*t),HYP,w=.03,k=1.3,glow=.9,gc='#d86aff',sh=.4)
    for x,y,z,rt in((-.10,.02,.95,-.12),(.40,-.46,.62,.12),(.70,-.80,.42,.24)):s.glow(x,y,z*.5,'#ffd27a',.7);s.obj(mk(T(glyph('Z',z,0,0,'DejaVu Serif'),x,y,rt)),'gold',w=.05,k=1.4,glow=1.,gc='#ffc04a',sh=.7,ol=1.)
    s.star(-.44,-.30,.5,'#fff',1.6,.2);s.sparks(30,0,0,1.05,'#ffd8a0',1.6)
@ic('silas_u',*S1)
def _(s):
    s.bg((0,.1),rays=1.1);V_=['#1c0206','#5a0418','#a80e34','#e0486a','#ffb0c0','#fff'];spirl(s,0,.20,.80,3,.3,HYP,.5,turn=1.1,w=.30)
    for k in(1,-1):
        for i in range(3):x0=k*(1.0-i*.15);s.obj(smooth([(x0+.10,-1.1),(x0-.10,-1.1),(x0-.09,0),(x0-.10+k*.05*i,1.1),(x0+.12+k*.05*i,1.1),(x0+.09,0)]),V_,w=.10,k=1.35,glow=.3,gc='#ff4a7a',sh=.7)
    J=[(0,-.12),(-.44,.26),(.44,.26),(-.20,.86),(.20,.86)];H=[(0,-.80),(-.52,-.84),(.52,-.84),(-.24,-.70),(.24,-.70)]
    for a,b in zip(H,J):s.lines(line([a,b],.014),'#ffe0a0',2.,.8)
    s.obj(taper([(-.66,-.90),(0,-.80),(.66,-.90)],.12,.12,40,prof=lambda t:np.ones_like(t)),WD,w=.04,k=1.4,glow=.5,gc='#ffc04a');s.obj(taper([(0,-1.02),(0,-.60)],.12,.12,20,prof=lambda t:np.ones_like(t)),WD,w=.04,k=1.4,glow=.4,gc='#ffc04a');[s.obj(circ(x,y,.075),'gold',w=.03,k=1.4,glow=.6) for x,y in((-.68,-.90),(.68,-.90),(0,-.58))]
    M=['#1a0a26','#4a2a6a','#8a5ab8','#c8a0ea','#f4e0ff','#fff'];s.obj(circ(0,.02,.17),M,w=.07,k=1.3,glow=.9,gc='#d86aff');s.obj(smooth([(-.17,.20),(.17,.20),(.13,.46),(.19,.62),(-.19,.62),(-.13,.46)]),M,w=.08,k=1.3,glow=.6,gc='#d86aff')
    for k in(1,-1):s.obj(taper([(k*.15,.25),(k*.34,.40),(k*.44,.24)],.085,.06,30),M,w=.03,k=1.3);s.obj(taper([(k*.10,.60),(k*.22,.74),(k*.18,.92)],.095,.07,30),M,w=.03,k=1.3);s.flat(circ(k*.065,.01,.028),'#ffe08a',2.,1.);s.glow(k*.065,.01,.09,'#ffe08a',1.)
    s.sparks(36,0,0,1.05,'#ffd8a0',1.7,r0=.6)
# ================================================================ Torrin
def drumf(s,x,y,r,rot=0,glow=.8,sq=1.,mk_=True):
    s.obj(circ(x,y,r*1.10),LAQ,w=.10*r,k=1.3,glow=glow,gc='#ffb02a');s.obj(ring(x,y,r*1.0,.10*r),'gold',w=.045*r,k=1.45,env=.9)
    for i in range(18):a=i/18*TAU+rot;s.obj(circ(x+cos(a)*r*1.0,y+sin(a)*r*1.0*sq,.034*r),'gold',w=.02*r,k=1.5,sh=.3)
    s.obj(circ(x,y,r*.92),SKN,w=.30*r,k=.95,sh=.3,env=.15,spec=.35);s.lines(ring(x,y,r*.80,.022*r),'#8a1c1c',.9,.1)
    if mk_:
        for k in range(3):s.obj(T(poly([(.06,-.04),(.30,-.25),(.26,-.08),(.60,-.24),(.38,.05),(.58,.05),(.16,.32),(.24,.13),(.05,.14)]),x,y,rot+k*TAU/3,r),['#2a0406','#6a0e10','#a01c1c','#d8504a','#ffb0a0','#fff'],w=.04*r,k=1.2,sh=.3)
        s.obj(circ(x,y,.10*r),'gold',w=.05*r,k=1.4)
def malf(s,x,y,rot,sc=1.,glow=.6):
    A=at((x,y),rot,sc);s.obj(A(rrect(-.048,-.30,.096,1.25,.03)),WD,w=.03,k=1.35,glow=glow*.4,gc='#ffb02a');s.obj(A(smooth([(-.10,-.95),(.10,-.95),(.19,-.72),(.17,-.44),(.09,-.28),(-.09,-.28),(-.17,-.44),(-.19,-.72)])),'gold',w=.10*sc,k=1.45,glow=glow,gc='#ffc04a',env=.95);s.obj(A(rrect(-.075,-.24,.15,.07,.02)),'gold',w=.02,k=1.4);s.obj(A(rrect(-.075,.60,.15,.07,.02)),'gold',w=.02,k=1.4)
    for i in(-1,0,1):s.obj(A(taper([(0,.93),(i*.10,1.10),(i*.14,1.32)],.05,.02,20)),LAQ,w=.02,k=1.3)
@ic('torrin_b',*T1)
def _(s):
    s.bg((0,0),rays=1.);[s.lines(ring(0,.0,r,.03),c,1.6,.9) for r,c in((.98,'#ffc04a'),(.86,'#5aa0ff'))];drumf(s,0,.06,.60,.2,1.);malf(s,-.52,-.36,2.55,.72);malf(s,.52,-.36,-2.55,.72);s.bolt((-.98,.40),(-.62,.10),'#ffd05a',.8,.12,.022,2,2);s.bolt((.98,.46),(.62,.12),'#6ab0ff',.8,.12,.022,2,7);s.star(0,.06,.45,'#fff4d0',1.0,.2);s.sparks(34,0,0,1.05,'#ffe0a0',1.8)
@ic('torrin_q',*T1)
def _(s):
    s.bg((0,.1),rays=1.);magic(s,0,.30,.94,6,2,'#ffb02a',.7,.42)
    for x,y,r in((-.62,-.38,.30),(.62,-.38,.30),(-.66,.46,.38),(.66,.46,.38)):drumf(s,x,y,r,x,.7)
    s.bolt((.05,-1.05),(0,.36),'#ffe08a',1.1,.14,.034,3,3);s.bolt((-.40,-.20),(-.02,.32),'#ffc04a',.7,.10,.018,1,5);s.bolt((.40,-.20),(.04,.32),'#6ab0ff',.7,.10,.018,1,8);s.star(0,.36,.6,'#fffbe8',1.2,.2);s.sparks(36,0,.3,1.05,'#ffe0a0',1.8)
@ic('torrin_e',*T1)
def _(s):
    s.bg((.3,-.2),rays=.9);s.ribbon([(-1.05,.86),(-.4,.46),(.2,.0),(.62,-.40)],.50,c0='#ffd88a',c1='#d8780a',c2='#0a2a6a',k=.6,seed=6,tp=(.75,.1));B=poly([(.92,-.92),(.16,-.30),(.42,-.18),(-.22,.30),(.06,.40),(-.86,1.0),(-.30,.44),(-.56,.30),(.02,-.12),(-.22,-.22)]);s.obj(B,['#3a1a02','#8a4e08','#e09a1a','#ffcf52','#fff0b0','#ffffff'],w=None,prof='chisel',k=1.5,glow=.8,gc='#ff9a1a',sh=.8);s.bolt((-1.0,.20),(-.10,-.40),'#5aa0ff',.8,.12,.020,2,4);s.bolt((-.20,1.0),(.70,.20),'#5aa0ff',.8,.12,.020,2,9);s.star(.80,-.80,.5,'#fff',1.3,.2);s.sparks(40,.2,-.1,1.05,'#ffe0a0',1.9)
@ic('torrin_r',*T1)
def _(s):
    s.bg((0,.5),rays=1.1)
    for r,k in((1.0,.8),(.74,1.),(.48,1.2)):s.lines(ring(0,.62,r,.045,0,TAU,.30),'#ffc04a',k,1.);s.lines(ring(0,.62,r,.014,0,TAU,.30),'#fff',k,.4)
    for i,(x,L,rt) in enumerate(((-.74,.62,-.50),(-.46,.80,-.26),(.46,.80,.26),(.74,.62,.50))):s.cryst(x,.78,rt,L,.24,['#1a1410','#4a3c30','#8a7258','#c8ac84','#f4e0bc','#fff'],tip=.5,seed=i+2,glow=.4,gc='#ffb02a')
    malf(s,-.24,-.10,2.80,.92,.6);malf(s,.24,-.10,-2.80,.92,.6);s.star(0,.66,.6,'#fffbe8',1.3,.2,6);s.bolt((-.30,.60),(-1.0,.24),'#ffd05a',.8,.12,.020,2,2);s.bolt((.30,.60),(1.0,.20),'#6ab0ff',.8,.12,.020,2,6);s.sparks(40,0,.5,1.1,'#ffe0a0',1.9,dirf=-PI/2)
@ic('torrin_u',*T1)
def _(s):
    s.bg((0,-.1),rays=1.5);s.obj(ring(0,0,.76,.09),LAQ,w=.04,k=1.4,glow=.7,gc='#ffb02a');s.lines(ring(0,0,.815,.014),'#ffd05a',1.4,.6);s.lines(ring(0,0,.705,.014),'#ffd05a',1.4,.6)
    for i in range(8):a=i/8*TAU+PI/8;drumf(s,cos(a)*.76,sin(a)*.76,.185,a,.6)
    drumf(s,0,0,.44,.3,1.2)
    for i,(a,c) in enumerate(((-2.4,'#ffe08a'),(-.7,'#8ac0ff'),(.6,'#ffe08a'),(2.5,'#8ac0ff'))):s.bolt((cos(a)*.42,sin(a)*.42),(cos(a)*1.10,sin(a)*1.10),c,.9,.12,.022,2,i+3)
    s.star(0,0,.4,'#fffbe8',.9,.2,6);s.sparks(40,0,0,1.1,'#ffe0a0',1.9,r0=.7)
# ================================================================ Scarlett
def rboltf(s,x,y,rot,sc=1.,glow=.9):arrow(s,x,y,rot,sc,1.7,'silver',glow,'#ff5a4a',ramp('#c01828'),.20)
def trapf(s,x,y,sc,op=0.,glow=.8):
    for k in(1,-1):
        yy=y+k*op*.5*sc;P=[(x+cos(a)*.86*sc,y+k*(.10+op*.45)*sc+k*sin(a)*.52*sc) for a in np.linspace(PI,0,30)]
        s.obj(taper(P,.15*sc,.15*sc,60,prof=lambda t:np.ones_like(t)),IRN,w=.06*sc,k=1.45,glow=glow*.5,gc='#ff3a3a',env=.9)
        for i in range(9):
            a=PI*(i+.5)/9;px,py=x+cos(a)*.80*sc,y+k*(.10+op*.45)*sc+k*sin(a)*.46*sc;h=(.34 if i%2 else .24)*sc;s.obj(poly([(px-.075*sc,py),(px+.075*sc,py),(px-cos(a)*.10*sc,py-k*h)]),'silver',w=None,prof='chisel',k=1.6,glow=glow*.5,gc='#ff6a5a',sh=.5)
    for k in(1,-1):s.obj(circ(x+k*.90*sc,y,.13*sc),IRN,w=.05*sc,k=1.4,glow=.3);s.obj(circ(x+k*.90*sc,y,.055*sc),'gold',w=.02*sc,k=1.4)
@ic('scarlett_b',*R1)
def _(s):
    s.bg((.3,-.3),rays=.8)
    for d,sc in((-.42,.74),(.42,.74),(0,1.04)):s.ribbon([(-.9+d*.6,.9+d*.6),(.0+d*.5,.0+d*.5)],.16,c0='#fff',c1='#ff3a4a',c2='#3a0408',k=1.,seed=int(d*9)+7,tp=(.8,.2));rboltf(s,.40+d*.72,-.40+d*.72,PI/4,sc)
    s.star(.74,-.74,.5,'#ffe0d0',1.3,.2);s.sparks(32,.2,-.2,1.05,'#ff9a8a',1.7)
@ic('scarlett_q',*R1)
def _(s):
    s.bg((0,0),rays=1.);s.glow(0,0,.6,'#ff2a2a',1.3);trapf(s,0,0,1.0,.10,1.1);s.star(0,0,.7,'#ffd0c0',1.8,.2);s.bolt((-.2,-.05),(.3,.05),'#ffb0a0',1.,.08,.02,1,2);s.sparks(34,0,0,1.05,'#ffb09a',1.8)
@ic('scarlett_e',*R1)
def _(s):
    s.bg((0,0),rays=.9);s.slash(.0,.05,.82,2.2,5.9,.26,c0='#ffffff',c1='#ff3a4a',c2='#3a0408',k=1.1,seed=4);s.slash(.0,.05,.58,2.5,5.6,.14,c0='#fff0e0',c1='#ffb08a',c2='#5a0a10',k=.9,seed=8)
    for a,x,y in((-.52,-.10,-.02),(0,.10,.10),(.52,.02,.34)):rboltf(s,x+.22,y-.05,PI/2+a*.5,.62)
    s.obj(poly([(-.62,.56),(-.92,.24),(-.44,.20)]),ramp('#ff3a4a'),w=None,prof='chisel',k=1.5,glow=1.,gc='#ff3a4a');s.star(.84,.06,.4,'#ffe0d0',1.2,.2);s.sparks(34,0,0,1.05,'#ff9a8a',1.8,dirf=PI)
import ic9 as _i9
def rwolf(s,x,y,sc,rot=0,glow=1.):
    k=_i9.FWF;_i9.FWF=['#0e0103','#38060c','#86101c','#d42a34','#ff8a7a','#ffe0d0']
    try:wolfh(s,x,y,sc,rot,glow*.6,'#ff1a2a','#ff9a2a')
    finally:_i9.FWF=k
@ic('scarlett_r',*R1)
def _(s):
    s.bg((0,.1),rays=1.)
    for x,y,sd in((-.62,-.10,3),(.62,-.10,5),(0,.0,8)):s.fire([(x*1.1,-1.0),(x*1.0,-.50),(x*.9,.3)],.55,1.,sd,WFC,tur=.5,hot=.3)
    rwolf(s,-.58,-.10,.46,.16,.7);rwolf(s,.58,-.10,.46,-.16,.7);rwolf(s,0,.22,.62,0,1.2);s.sparks(36,0,0,1.05,'#ff9a8a',1.8)
@ic('scarlett_u',*R1)
def _(s):
    s.bg((0,-.2),rays=1.5);s.obj(circ(0,-.20,.80),['#2a0206','#7a0a14','#d8242e','#ff6a5a','#ffc0a8','#fff'],w=.30,k=1.05,glow=1.5,gc='#ff2a3a',nzk=.35,sh=.3)
    for x,y,r in((-.36,-.52,.13),(.30,-.62,.09),(.46,-.20,.12),(-.52,-.06,.08)):s.lines(ring(x,y,r,.016),'#5a0610',1.,.1);s.dim(mk(circ(x,y,r)),.22)
    rwolf(s,0,.20,.80,0,1.3);s.sparks(40,0,0,1.1,'#ff9a8a',1.9,r0=.6)
# ================================================================ Dunmore
def pumpf(s,x,y,sc,rot=0,glow=.9,fl=True,op=1.):
    A=at((x,y),rot,sc)
    if fl:flames(s,x,y-.45*sc,.62*sc,6,WFR,1.3,1.,int(abs(x*10)+3),.9)
    for d,w in((.62,.40),(-.62,.40),(.36,.46),(-.36,.46),(0,.50)):s.obj(A(smooth([(d,-.60),(d+w*.72,-.42),(d+w,.05),(d+w*.72,.50),(d,.66),(d-w*.72,.50),(d-w,.05),(d-w*.72,-.42)])),PMP,w=.26*sc,k=1.05,glow=glow*.22,gc='#ff7a1a',sh=.6,env=.25,spec=.5)
    s.obj(A(taper([(0,-.50),(.02,-.76),(.16,-.94)],.20,.13,30)),['#0c1404','#2a4010','#5a7a24','#98b850','#e0f0a8','#fff'],w=.06*sc,k=1.35)
    G=[(A(poly([(k*.14,-.02),(k*.60,-.32),(k*.56,.08),(k*.34,.14)]))) for k in(1,-1)]+[A(poly([(0,.10),(.08,.24),(-.08,.24)]))]
    m=[(-.72,.22)]+[(-.72+.144*i,(.30 if i%2 else .20)+.10*(1-abs(i-5)/5)) for i in range(1,10)]+[(.72,.22),(.52,.46*op+.02)]+[(.52-.13*i,(.42 if i%2 else .54)*op+.04*(1-abs(i-4)/4)) for i in range(1,8)]+[(-.52,.46*op+.02)];G.append(A(poly(m)))
    for g in G:s.flat(g,'#ff9a1a',1.5,1.);s.obj(g,['#ff6a08','#ff8a14','#ffb02a','#ffd45a','#fff0a0','#ffffff'],w=.07*sc,k=.8,glow=.8*glow,gc='#ff8a1a',sh=0,spec=.05,env=0)
def clvf(s,x,y,rot,sc=1.,glow=.9):
    A=at((x,y),rot,sc);s.obj(A(rrect(-.055,.30,.11,.80,.03)),['#0a0604','#2a1a12','#4a3022','#7a5a44','#c8a88a','#fff'],w=.03,k=1.3);[s.obj(A(rrect(-.07,.38+i*.17,.14,.035,.01)),'gold',w=.01,k=1.4) for i in range(4)];s.obj(A(poly([(-.12,.26),(-.13,-.82),(.02,-1.10),(.34,-.98),(.42,-.72),(.32,-.20),(.22,.10),(.20,.26)])),BLK,w=.10*sc,k=1.15,glow=glow*.35,gc='#ff8a1a',env=.35,spec=.5)
    [s.obj(A(poly([(-.12,.10-i*.20),(-.12,-.06-i*.20),(-.32,-.12-i*.20)])),BLK,w=None,prof='chisel',k=1.5) for i in range(5)];s.lines(A(line([(.20,.24),(.225,.08),(.325,-.20),(.415,-.72),(.33,-.97)],.034)),'#ffb04a',2.4,1.2);s.lines(A(line([(.02,.08),(.10,-.12),(.0,-.32),(.14,-.52),(.06,-.76)],.022)),'#ff9a3a',1.9,.9);s.obj(A(rrect(-.24,.24,.52,.09,.03)),'gold',w=.03,k=1.45,glow=.4)
@ic('dunmore_b',*D1)
def _(s):
    s.bg((0,0),rays=.9);s.slash(-.05,.05,.94,-2.7,.5,.30,c0='#fff6d8',c1='#ff8a1a',c2='#4a0c02',k=1.2,seed=3);s.slash(.0,.05,.70,-2.5,.3,.15,c0='#fff0c0',c1='#ffc04a',c2='#7a1a04',k=.9,seed=7);clvf(s,.06,.10,.62,.96,1.1);s.star(.56,-.56,.8,'#fff0c0',1.8,.2);s.sparks(38,0,0,1.05,'#ffc07a',1.9,dirf=-1.)
@ic('dunmore_q',*D1)
def _(s):
    s.bg((.1,.0),rays=1.);s.fire([(-1.05,-.95),(-.55,-.50),(.05,-.02)],.72,1.5,4,WFR,tur=.5,hot=.4);pumpf(s,.14,.12,.80,.30,1.2,False);s.sparks(38,-.2,-.2,1.05,'#ffc07a',1.9,dirf=-2.4)
def maref(s,x,y,sc,rot=0,glow=.9):
    A=at((x,y),rot,sc);s.fire([(x-.02*sc,y-.72*sc),(x-.40*sc,y-.34*sc),(x-.56*sc,y+.30*sc),(x-.72*sc,y+.95*sc)],.56*sc,1.4,6,WFR,tur=.5,hot=.4)
    s.obj(A(smooth([(.02,-.70),(.12,-.94),(.20,-.68),(.40,-.42),(.64,.02),(.80,.24),(.76,.44),(.56,.50),(.38,.34),(.18,.24),(.12,.44),(.26,.80),(.36,1.15),(-.60,1.15),(-.50,.60),(-.40,.0),(-.22,-.44)])),BLK,w=.26*sc,k=1.1,glow=glow*.4,gc='#ff8a1a',nzk=.1,env=.3,spec=.45);s.obj(A(poly([(.08,-.56),(.26,-.60),(.50,-.20),(.62,.10),(.42,-.02),(.22,-.28)])),'gold',w=.06*sc,k=1.45,glow=.6,env=.95);e=A(smooth([(.20,-.26),(.30,-.36),(.42,-.24),(.32,-.18)]));s.flat(e,'#ffd86a',2.,1.);p=(x+(cos(rot)*.31-sin(rot)*-.26)*sc,y+(sin(rot)*.31+cos(rot)*-.26)*sc);s.glow(p[0],p[1],.20*sc,'#ffb03a',.9);s.flat(A(circ(.68,.28,.035)),'#020102',1.,1.);s.lines(A(line([(.52,.40),(.30,.18),(.02,.16),(-.40,.30)],.026)),'#ffc04a',1.4,.5);s.lines(A(line([(-.20,.30),(-.10,.55),(-.24,.75),(-.10,1.0)],.022)),'#ff8a1a',1.7,.8)
@ic('dunmore_e',*D1)
def _(s):
    s.bg((.2,0),rays=1.);maref(s,.02,.02,.94,0,1.2);flames(s,-.1,1.05,.55,6,WFR,1.6,.7,9,.9);s.sparks(40,0,0,1.05,'#ffc07a',1.9,dirf=PI)
@ic('dunmore_r',*D1)
def _(s):
    s.bg((0,.05),rays=1.);magic(s,0,.05,.94,6,2,'#ff9a2a',.7)
    for i in range(6):a=i/6*TAU-PI/2;pumpf(s,cos(a)*.70,.04+sin(a)*.70,.255,cos(a)*.2,.9,True)
    s.glow(0,.05,.36,'#ffb03a',1.4);seal(s,0,.05,.26,'gold');s.star(0,.05,.6,'#fff0c0',1.8,.2,6);s.sparks(34,0,0,1.05,'#ffc07a',1.8)
@ic('dunmore_u',*D1)
def _(s):
    s.bg((0,.2),rays=1.6);flames(s,0,1.02,1.2,8,WFR,1.5,1.1,4);pumpf(s,0,.10,1.10,0,1.5,False,1.35);flames(s,0,1.08,.55,7,WFR,1.7,.7,11,.9);s.sparks(46,0,.2,1.1,'#ffc07a',2.,dirf=-PI/2)
