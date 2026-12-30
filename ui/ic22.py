# Ilaria (gương bạc) và Kai (đoản đao, thư gió)
from ic21 import *
T_,T2,K,K2='#40e0d0','#d8fff8','#2ad8c0','#ffd8a0'
def rib(s,p,w,c,d,k=1.1,sd=3,tp=(.9,.1)):s.ribbon(p,w,c0='#ffffff',c1=c,c2=d,k=k,seed=sd,tp=tp)
def ring_(s,r,c,d,y=0,w=.05):rib(s,[(r*sin(t),y+r*cos(t)) for t in np.linspace(0,TAU,44)],w,c,d,1.3,3,(0,0))
@ic('ilaria_b',T_,T2)
def _(s):s.bg((.1,.1),rays=1.1);[(rib(s,[(-1.1,.9+q),(x,y)],.07,T_,'#10204a'),nod_('ilo',x,y,.95,.8,T2,1.,None,.9)) for q,x,y in((0,.2,-.2),(-.5,-.1,-.6),(.4,.6,.2))]
@ic('ilaria_q',T_,T2)
def _(s):s.bg((0,0),rays=1.3);[(s.glow(x,y,.4,T_,1.1),nod_('ilw',x,y,h,r,T2,al,None,.8)) for x,y,h,r,al in((-.55,.2,1.2,-.3,.55),(.55,.2,1.2,.3,.55),(0,-.05,1.8,0,1.))]
@ic('ilaria_e',T_,T2)
def _(s):
    s.bg((-.2,.1),rays=1.)
    for q in(-.3,0,.3):rib(s,[(-1.0,q+.3),(-.2,q),(.9,q-.3)],.12,T_,'#10204a',1.,7,(.6,.3))
    for i in range(6):a=i/6*TAU+.3;nod_('ilo',.55*sin(a),-.55*cos(a),.7,a,T2,1.,None,.7)
    s.sparks(36,0,0,1.,T2,1.8)
@ic('ilaria_r',T_,T2)
def _(s):
    s.bg((0,0),rays=1.6);ring_(s,.80,T_,'#10204a')
    for i in range(6):a=i/6*TAU;rib(s,[(.66*sin(a),-.66*cos(a)),(0,0)],.06,T_,'#10204a',1.2,i);nod_('ilo',.68*sin(a),-.68*cos(a),.6,a,T2,1.,None,.7)
    s.star(0,0,.9,'#fff',1.8,0,4,.08)
@ic('ilaria_u',T_,T2)
def _(s):s.bg((0,0),rays=2.4);ring_(s,.9,T_,'#10204a');ring_(s,.62,T_,'#10204a');nod_('ilw',0,0,1.6,0,T2,1.,None,1.2);s.sparks(46,0,0,1.,T2,2.)
@ic('kai_b',K,K2)
def _(s):s.bg((.1,.1),rays=1.1);swing(s,K,'#04302c');nod_('kaw',-.30,.02,1.7,-.7,K2,1.,None,.7);nod_('kaw',.20,.10,1.7,.8,K2,1.,None,.7)
@ic('kai_q',K,K2)
def _(s):s.bg((.4,-.3),rays=1.5);[rib(s,[(-1.1,.8+q),(-.1,.1+q*.5),(.8,-.55+q*.2)],.09,K,'#04302c',1.2,5,(.95,.05)) for q in(-.3,0,.3)];nod_('kaw',.34,-.24,1.8,.9,K2,1.,None,.9)
@ic('kai_e',K,K2)
def _(s):s.bg((-.4,0),rays=1.2);[rib(s,[(-1.2,y),(-.2,y-.04),(x,y-.1)],w,K,'#04302c',1.2,int(w*99),(.95,.05)) for y,x,w in((-.45,.5,.10),(0,.9,.15),(.45,.4,.09),(.72,.7,.06))];nod_('kao',.42,-.08,.46,-.3,K2,1.,None,1.)
@ic('kai_r',K,K2)
def _(s):
    s.bg((0,0),rays=1.2)
    for i,r in enumerate((.3,.55,.8)):rib(s,[(r*sin(t),.62-.55*i+r*.34*cos(t)) for t in np.linspace(.3+i,5.6+i,30)],.11,K,'#04302c',1.2,i,(.2,.9))
    for x,y,a in((-.6,.3,.5),(.62,-.2,-.4),(-.2,-.68,1.2)):nod_('kao',x,y,.24,a,K2,1.,None,.8)
@ic('kai_u',K,K2)
def _(s):
    s.bg((0,0),rays=2.2)
    for i in range(8):a=i/8*TAU+.2;rib(s,[(1.15*sin(a),-1.15*cos(a)),(-.3*sin(a+.5),.3*cos(a+.5))],.08,K,'#04302c',1.2,i)
    nod_('kaw',-.1,0,1.6,.75,K2,1.,None,1.);nod_('kaw',.1,0,1.6,-.75,K2,1.,None,1.);s.star(0,0,1.,'#fff',2.,.4,4,.08)
thatmau('ilaria','kai')
