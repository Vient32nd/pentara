# Lạc Việt: chim Lạc, trống đồng, cánh đen đỏ (vật thật của tướng)
from ic17 import *
V1,V2='#ff2a30','#ffb850'
def b_(s,x,y,h,r=0,al=1.,n='lvb'):nod_(n,x,y,h,r,V2,al,None,.7)
@ic('lacviet_b',V1,V2)
def _(s):
    s.bg((.1,.1),rays=1.1)
    for q,w,k in((0,.28,1.4),(.5,.15,.9)):s.ribbon([(-.12+(.96-.24*q)*sin(t),.12-(.96-.24*q)*cos(t)) for t in np.linspace(-1.8,1.2,26)],w,c0='#fff0d8',c1=V1,c2='#30040a',k=k,seed=2,tp=(.9,.1))
    nod_('lvw',-.52,.52,3.3,.74,V2,1.,None,.8)
@ic('lacviet_q',V1,V2)
def _(s):
    s.bg((0,0),rays=1.5)
    for i,(x,y,h,r) in enumerate(((-.50,.46,.62,-.25),(.50,.50,.56,.10),(.46,-.52,.70,-.35),(-.30,-.20,1.18,-.12))):s.ribbon([(x-1.0,y+.34),(x-.5,y+.16),(x,y)],.08,c0='#fff0d8',c1=V1,c2='#30040a',k=1.,seed=i,tp=(.9,.2));b_(s,x,y,h,r)
    s.sparks(30,0,0,1.,'#ffd090',1.8)
@ic('lacviet_e',V1,V2)
def _(s):
    s.bg((0,.1),rays=1.4);s.glow(0,.05,.52,V2,1.9);s.star(0,.05,.62,'#fff0d0',1.4,0,4,.05);nod_('lvl',-.44,.06,1.86,.62,V1,1.,None,.6);nod_('lvr',.44,.06,1.86,-.62,V1,1.,None,.6);s.sparks(26,0,0,.9,'#ffb080',1.6)
@ic('lacviet_r',V1,V2)
def _(s):
    s.bg((0,.4),rays=1.6)
    for r in(.62,.86,1.08):s.ribbon([(r*sin(t),.56+r*.34*cos(t)) for t in np.linspace(0,TAU,40)],.05,c0='#fff0d0',c1=V2,c2='#40100a',k=1.2,seed=3,tp=(0,0))
    nod_('lvd',0,-.10,1.42,0,V2,1.,None,.9);s.sparks(40,0,.5,.9,'#ffc070',2.)
@ic('lacviet_u',V1,V2)
def _(s):
    s.bg((0,0),rays=2.);nod_('lvh',0,-.06,1.96,0,V2,.95,'#ffb860',1.1);s.glow(0,0,.6,V1,1.2);b_(s,0,.14,1.62,-.18,1.,'lvb2');s.sparks(40,0,0,1.,'#ffd090',2.)
thatmau('lacviet')
