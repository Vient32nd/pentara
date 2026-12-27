# Evander vẽ lại: dao cong và mảnh gương thật của tướng, không dùng hình người
from ic17 import *
E1,E2='#4ae0d8','#8aa8ff'
def ngoi_(s,x,y,r,k=1.):s.star(x,y,r,'#ffffff',2.*k,0,4,.07);s.glow(x,y,r*.55,E1,.8*k)
@ic('evander_b',E1,E2)
def _(s):
    s.bg((.1,.1),rays=1.1);s.ribbon([(-.10+.95*sin(t),.10-.95*cos(t)) for t in np.linspace(-1.75,1.15,26)],.26,c0='#ffffff',c1=E1,c2='#06303a',k=1.4,seed=2,tp=(.1,.9))
    for i in range(4):nod_('evd',-.34+.13*i,.08-.02*i,1.72,.30+.20*i,E1 if i%2 else E2,.24+.14*i if i<3 else 1.,None if i==3 else('#3a9ad0','#4ac0d8','#7af0ea')[i],.25+.2*i)
@ic('evander_q',E1,E2)
def _(s):
    s.bg((.5,-.4),rays=1.3)
    for i,(x,y) in enumerate(((-.42,-.30),(.02,.06),(.44,.42))):s.ribbon([(x-1.1,y+.86),(x-.45,y+.36),(x+.12,y-.10)],.17,c0='#ffffff',c1=E1 if i!=1 else E2,c2='#06303a',k=1.2,seed=i+3,tp=(.9,.1));nod_('evd',x+.12,y-.08,1.12,.86,E1 if i!=1 else E2,1.,None,.7)
@ic('evander_e',E1,E2)
def _(s):
    s.bg((0,0),rays=1.2);[s.ribbon([(-1.1,.62-.38*i),(-.4,.52-.36*i),(.2,.30-.26*i)],.07,c0='#ffffff',c1=E1,c2='#06303a',k=1.,seed=i,tp=(.9,.1)) for i in range(4)]
    nod_(('evm','evander',E2),-.60,.14,1.10,-.30,E2,.6,None,.3);nod_(('evm','evander'),-.16,.06,1.44,-.10,E1,.86,None,.4);nod_(('evm','evander'),.38,-.02,1.84,.12,E1,1.,None,.8);s.sparks(26,.36,0,.9,'#dffcff',1.6)
@ic('evander_r',E1,E2)
def _(s):
    s.bg((0,0),rays=1.6);magic(s,0,0,.98,6,4,E1,.5);ngoi_(s,0,0,1.0,1.1)
    for i in range(6):a=i/6*TAU+.26;nod_(('evm','',E1 if i%2 else E2),sin(a)*.62,-cos(a)*.62,.78,a,E1 if i%2 else E2,1.,None,.7)
@ic('evander_u',E1,E2)
def _(s):
    s.bg((0,0),rays=2.);[s.ribbon([(sin(t+q)*(.98-.10*t),-cos(t+q)*(.98-.10*t)) for t in np.linspace(0,2.4,16)],.12,c0='#ffffff',c1=E1 if q else E2,c2='#06303a',k=1.,seed=int(q),tp=(.9,.1)) for q in(0,PI)];ngoi_(s,0,0,.7,1.3)
    for i in range(10):a=i/10*TAU;nod_('evd',sin(a)*.62,-cos(a)*.62,.80,a+.62,E1 if i%2 else E2,1. if i%2 else .82,None if i%2 else '#8ac8f0',.6)
thatmau('evander')
