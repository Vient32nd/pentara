# Lucien (vương miện, gươm trắng vàng) và Soren (lưỡi tím): dán món đồ thật
from ic20 import *
def swing(s,c1,c2,k=1.3):
    for q,w in((0,.26),(.5,.14)):s.ribbon([(-.12+(.96-.24*q)*sin(t),.12-(.96-.24*q)*cos(t)) for t in np.linspace(-1.8,1.2,26)],w,c0='#ffffff',c1=c1,c2=c2,k=k,seed=2,tp=(.9,.1))
G,G2,V,V2='#ffc840','#fff0b0','#a44aff','#e0b0ff'
@ic('lucien_b',G,G2)
def _(s):s.bg((.1,.1),rays=1.1);swing(s,G,'#4a2a00');nod_('luw',-.08,.08,2.3,.74,G2,1.,None,.6)
@ic('lucien_q',G,G2)
def _(s):s.bg((0,0),rays=1.6);[s.ribbon([(-1.1,.7+q),(-.4,.45+q*.6),(.1,.1+q*.3)],.09,c0='#fff8e0',c1=G,c2='#4a2a00',k=1.,seed=3,tp=(.9,.1)) for q in(-.2,.15)];nod_('luc',.14,-.04,1.45,-.3,G2,1.,None,.9);s.sparks(30,.1,0,.9,G2,1.7)
@ic('lucien_e',G,G2)
def _(s):
    s.bg((.1,.1),rays=1.3)
    for q,w in((0,.24),(.34,.14),(-.34,.11)):s.ribbon([(-1.1,.82+q),(-.4,.52+q*.7),(.2,.08+q*.4),(.8,-.50)],w,c0='#ffffff',c1=G,c2='#4a2a00',k=1.1,seed=int(q*9)+4,tp=(.95,.1))
    nod_('luw',.18,-.12,1.7,.9,G2,1.,None,.7)
@ic('lucien_r',G,G2)
def _(s):
    s.bg((0,0),rays=2.)
    for r in(.62,.86):s.ribbon([(r*sin(t),r*cos(t)) for t in np.linspace(0,TAU,44)],.05,c0='#ffffff',c1=G,c2='#4a2a00',k=1.3,seed=3,tp=(0,0))
    s.glow(0,0,.5,G2,1.4);s.star(0,0,1.1,'#fff',1.8,0,4,.08);nod_('luc',0,.02,.86,0,G2,1.,None,.7)
@ic('lucien_u',G,G2)
def _(s):s.bg((0,-.2),rays=2.4);s.glow(0,-.2,.8,G,1.3);nod_('luc',0,-.24,1.5,0,G2,1.,None,1.1);[s.ribbon([(x,-.1),(x*1.35,1.1)],.09,c0='#ffffff',c1=G,c2='#4a2a00',k=1.1,tp=(.2,.9)) for x in(-.55,0,.55)];s.sparks(44,0,0,1.,G2,2.)
@ic('soren_b',V,V2)
def _(s):s.bg((.1,.1),rays=1.1);swing(s,V,'#1a0040');nod_('sow',-.06,.06,2.4,.74,V2,1.,None,.8)
@ic('soren_q',V,V2)
def _(s):s.bg((.3,-.3),rays=1.6);[s.ribbon([(-1.1+q,.9+q*.4),(.1,-.1+q*.2),(.7,-.7)],.12 if q==0 else .07,c0='#ffffff',c1=V,c2='#1a0040',k=1.2,seed=5,tp=(.95,.05)) for q in(0,.25,-.25)];nod_('sow',-.02,.02,2.3,.79,V2,1.,None,.9);s.star(.66,-.66,.7,'#fff',1.8,.3,4,.07)
@ic('soren_e',V,V2)
def _(s):
    s.bg((-.2,.1),rays=.9)
    for i,q in enumerate((-.45,0,.45)):s.ribbon([(-1.0,q+.45),(-.3,q-.05),(.3,q+.2),(1.0,q-.4)],.16-.02*i,c0='#f0d8ff',c1=V,c2='#1a0040',k=1.,seed=i+7,tp=(.6,.4))
    nod_('soo',.05,0,1.2,.8,V2,1.,None,1.);s.sparks(36,0,0,1.,V2,1.8)
@ic('soren_r',V,V2)
def _(s):
    s.bg((0,0),rays=1.5)
    for i in range(6):a=i/6*TAU;nod_('sow',.60*sin(a),-.60*cos(a),.92,a,V2,1.,None,.7)
    s.glow(0,0,.4,V,1.4);s.star(0,0,.7,'#fff',1.4,0,4,.07)
@ic('soren_u',V,V2)
def _(s):
    s.bg((0,0),rays=2.2)
    for i,a in enumerate((.5,1.55,2.6,3.65,4.7,5.75)):s.ribbon([(1.15*sin(a),-1.15*cos(a)),(.1*sin(a),-.1*cos(a))],.11,c0='#ffffff',c1=V,c2='#1a0040',k=1.2,seed=i,tp=(.9,.1))
    nod_('sow',0,.02,1.9,.2,V2,1.,None,1.1);s.star(0,0,1.,'#fff',2.,.4,4,.08);s.sparks(40,0,0,1.,V2,2.)
thatmau('lucien','soren')
