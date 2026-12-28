# Lạc Việt: chim Lạc, trống đồng, cánh đen đỏ (vật thật của tướng)
from ic17 import *
V1,V2='#ff2a30','#ffb850'
def b_(s,x,y,h,r=0,al=1.,n='lvb'):nod_(n,x,y,h,r,V2,al,None,.7)
@ic('lacviet_b',V1,V2)
def _(s):
    s.bg((.1,.1),rays=1.1)
    for q,w,k in((0,.28,1.4),(.5,.15,.9)):s.ribbon([(-.12+(.96-.24*q)*sin(t),.12-(.96-.24*q)*cos(t)) for t in np.linspace(-1.8,1.2,26)],w,c0='#fff0d8',c1=V1,c2='#30040a',k=k,seed=2,tp=(.9,.1))
    nod_('lvw',-.10,.10,2.5,.74,V2,1.,None,.8)
@ic('lacviet_q',V1,V2)
def _(s):
    s.bg((0,0),rays=1.5)
    for i,(x,y,h,r) in enumerate(((-.50,.46,.62,-.25),(.50,.50,.56,.10),(.46,-.52,.70,-.35),(-.30,-.20,1.18,-.12))):s.ribbon([(x-1.0,y+.34),(x-.5,y+.16),(x,y)],.08,c0='#fff0d8',c1=V1,c2='#30040a',k=1.,seed=i,tp=(.9,.2));b_(s,x,y,h,r)
    s.sparks(30,0,0,1.,'#ffd090',1.8)
@ic('lacviet_e',V1,V2)
def _(s):
    s.bg((.1,.1),rays=1.4)
    for q,w in((0,.26),(.34,.16),(-.34,.13)):s.ribbon([(-1.1,.82+q),(-.4,.52+q*.7),(.2,.08+q*.4),(.7,-.40)],w,c0='#fff0d8',c1=V2,c2='#40100a',k=1.1,seed=int(q*9)+4,tp=(.95,.1))
    b_(s,.06,-.04,2.05,-.42,1.,'lvb2');s.sparks(26,0,0,.9,'#ffb080',1.6)
@ic('lacviet_r',V1,V2)
def _(s):
    s.bg((0,.4),rays=1.6)
    for r in(.62,.86,1.08):s.ribbon([(r*sin(t),.56+r*.34*cos(t)) for t in np.linspace(0,TAU,40)],.05,c0='#fff0d0',c1=V2,c2='#40100a',k=1.2,seed=3,tp=(0,0))
    nod_('lvd',0,-.10,1.42,0,V2,1.,None,.9);s.sparks(40,0,.5,.9,'#ffc070',2.)
@ic('lacviet_u',V1,V2)
def _(s):
    s.bg((0,0),rays=2.);nod_('lvh',0,-.06,1.96,0,V2,.95,'#ffb860',1.1);s.glow(0,0,.6,V1,1.2);b_(s,0,.14,1.62,-.18,1.,'lvb2');s.sparks(40,0,0,1.,'#ffd090',2.)
thatmau('lacviet')

# ---- Âu Cơ
A1,A2='#2ad8ac','#ffd890'
def e_(s,x,y,h,r=0,al=1.):nod_('aue',x,y,h,r,A2,al,None,.8)
@ic('auco_b',A1,A2)
def _(s):
    s.bg((.1,.1),rays=1.1)
    for q,w,k in((0,.28,1.4),(.5,.15,.9)):s.ribbon([(-.12+(.96-.24*q)*sin(t),.12-(.96-.24*q)*cos(t)) for t in np.linspace(-1.8,1.2,26)],w,c0='#f0fff8',c1=A1,c2='#04302a',k=k,seed=2,tp=(.9,.1))
    nod_('auw',-.52,.52,3.3,.74,A1,1.,None,.8)
@ic('auco_q',A1,A2)
def _(s):
    s.bg((0,0),rays=1.5)
    for i,(x,y,h,r) in enumerate(((-.62,-.10,.66,-.3),(.62,-.10,.66,.3),(-.36,-.60,.50,-.15),(.36,-.60,.50,.15))):e_(s,x,y,h,r,.95)
    s.glow(0,.42,.6,A2,1.4);s.star(0,.40,.7,'#fff6d8',1.6,0,6,.05);e_(s,0,.30,1.10);s.sparks(30,0,0,1.,'#ffe8b0',1.8)
@ic('auco_e',A1,A2)
def _(s):
    s.bg((.1,.1),rays=1.4)
    for q,w in((0,.26),(.34,.16),(-.34,.13)):s.ribbon([(-1.1,.82+q),(-.4,.52+q*.7),(.2,.08+q*.4),(.7,-.40)],w,c0='#f0fff8',c1=A1,c2='#04302a',k=1.1,seed=int(q*9)+4,tp=(.95,.1))
    nod_('aub2',.10,-.12,1.90,-.42,A1,1.,None,.8);e_(s,-.62,.58,.62,-.2)
@ic('auco_r',A1,A2)
def _(s):
    s.bg((0,.5),rays=1.6)
    for x,h,w,c in((-.72,.80,.42,.55),(.72,.92,.44,.55),(-.40,1.20,.46,.75),(.42,1.34,.46,.75),(0,1.78,.58,1.)):
        P=[(x-w*.62,1.0),(x-w*.50,1.0-h*.50),(x-w*.30,1.0-h*.82),(x-w*.04,1.0-h),(x+w*.22,1.0-h*.88),(x+w*.44,1.0-h*.52),(x+w*.62,1.0)];s.obj(poly(P),['#061a16','#1c4a3e','#4a8a74','#a8e8cc'],w=.20,k=c,glow=.5,gc=A1);s.lines(line([(x-w*.04,1.0-h),(x+w*.02,1.0-h*.6),(x-w*.10,1.0-h*.3),(x-w*.02,1.0)],.02),'#c8ffe8',1.6,.5)
    s.ribbon([(-1.05,.92),(-.4,.72),(.4,.74),(1.05,.92)],.16,c0='#f0fff8',c1=A1,c2='#04302a',k=1.2,seed=3,tp=(.2,.2));s.sparks(30,0,.5,.9,'#b0ffe0',2.)
@ic('auco_u',A1,A2)
def _(s):
    s.bg((0,0),rays=2.);nod_('auh',0,-.04,2.02,0,A1,.85,None,.8);s.glow(0,0,.8,A2,1.6);e_(s,0,.06,1.30)
    for x,y,r in((-.70,-.42,-.3),(.70,-.42,.3),(-.66,.60,.2),(.66,.60,-.2)):nod_('aub',x,y,.62,r,A2,1.,None,.8)
    s.sparks(40,0,0,1.,'#ffe8b0',2.)
thatmau('auco')
# ---- Thessaly
T1,T2='#ff2030','#ff9a7a'
f_=lambda s,x,y,h,r=0,n='thf',al=1.:nod_(n,x,y,h,r,T1,al,None,.8)
@ic('thessaly_b',T1,T2)
def _(s):
    s.bg((.1,.1),rays=1.1)
    for q,w,k in((0,.28,1.4),(.5,.15,.9)):s.ribbon([(-.12+(.96-.24*q)*sin(t),.12-(.96-.24*q)*cos(t)) for t in np.linspace(-1.8,1.2,26)],w,c0='#fff0ec',c1=T1,c2='#30040a',k=k,seed=2,tp=(.9,.1))
    nod_('thw',-.10,.10,2.5,.74,T1,1.,None,.9)
@ic('thessaly_q',T1,T2)
def _(s):
    s.bg((0,.6),rays=1.5)
    for i in range(7):a=(i-3)*.40;f_(s,sin(a)*.72,.72-cos(a)*1.02,1.18,a,'thf2' if i%2 else 'thf')
    s.glow(0,.74,.4,T2,1.6);s.sparks(28,0,0,1.,'#ff9080',1.8)
@ic('thessaly_e',T1,T2)
def _(s):
    s.bg((0,0),rays=1.6);s.glow(0,.05,.56,T1,2.2);s.star(0,.05,.70,'#fff0ea',1.8,0,4,.06);nod_('thl',-.40,.10,1.75,1.25,T1,1.,None,.7);nod_('thr',.40,.10,1.75,-1.25,T1,1.,None,.7);s.sparks(26,0,0,.9,'#ff9080',1.6)
@ic('thessaly_r',T1,T2)
def _(s):
    s.bg((0,.4),rays=1.6)
    for r in(.62,.86,1.08):s.ribbon([(r*sin(t),.60+r*.30*cos(t)) for t in np.linspace(0,TAU,40)],.05,c0='#fff0ea',c1=T1,c2='#40080a',k=1.2,seed=3,tp=(0,0))
    for i in range(7):x=(i-3)*.29;f_(s,x,-.02+.12*abs(i-3)/3*-1+.10,1.10+.16*(1-abs(i-3)/3),3.14+(i-3)*.05,'thf2' if i%2 else 'thf')
    s.sparks(30,0,.6,.8,'#ff9080',2.)
@ic('thessaly_u',T1,T2)
def _(s):
    s.bg((0,0),rays=2.);nod_('thh',0,-.08,1.95,0,T1,1.,None,1.);nod_('thl',.46,-.06,1.40,0,T1,1.,None,.6);nod_('thr',-.46,-.06,1.40,0,T1,1.,None,.6);s.glow(0,.05,.45,T1,1.8);nod_('thw',0,.12,1.9,3.14,T2,1.,None,1.);s.sparks(40,0,0,1.,'#ff9080',2.)
thatmau('thessaly')
