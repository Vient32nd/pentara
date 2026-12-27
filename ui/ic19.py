# Valen, Kestra, Balgor: mắt đỏ, trời sao, găng plasma (vật thật của tướng)
from ic17 import *
A1,A2='#ff2238','#ffb060'
def eye_(s,x,y,h,r=0,al=1.):s.glow(x,y,h*.62,A1,1.1*al);nod_('vae',x,y,h,r,A1,al,None,.9)
def sw_(s,q0=0,k=1.,c1=A1,c0='#ffd8c8',c2='#30040a',n=3,rr=1.05,w=.13):
    for i in range(n):q=q0+i/n*TAU;s.ribbon([(sin(t+q)*(rr-.30*t),-cos(t+q)*(rr-.30*t)) for t in np.linspace(0,2.9,20)],w,c0=c0,c1=c1,c2=c2,k=k,seed=i+2,tp=(.8,.1))
@ic('valen_b',A1,A2)
def _(s):
    s.bg((.1,.1),rays=1.1)
    for q,w,k in((0,.30,1.5),(.5,.17,1.)):s.ribbon([(-.12+(.96-.24*q)*sin(t),.12-(.96-.24*q)*cos(t)) for t in np.linspace(-1.8,1.2,26)],w,c0='#ffffff',c1=A1,c2='#30040a',k=k,seed=2,tp=(.9,.1))
    eye_(s,.26,-.22,.92)
@ic('valen_q',A1,A2)
def _(s):
    s.bg((0,.2),rays=1.5)
    for x,y,h in((-.52,-.36,.86),(.52,-.36,.86),(0,-.52,1.02)):s.ribbon([(x,y),(x*.45,y*.4+.22),(0,.62)],.13,c0='#ffffff',c1=A1,c2='#40060c',k=1.5,seed=4,tp=(.8,.3));eye_(s,x,y,h)
    s.glow(0,.62,.34,A2,1.6);s.sparks(30,0,.6,.6,'#ffd0b0',2.)
@ic('valen_e',A1,A2)
def _(s):
    s.bg((.2,0),rays=1.2);[s.ribbon([(-1.1,.56-.34*i),(-.4,.42-.30*i),(.24,.22-.20*i)],.08,c0='#ffffff',c1=A1,c2='#30040a',k=1.,seed=i,tp=(.9,.1)) for i in range(4)]
    eye_(s,-.58,.24,.72,-.2,.42);eye_(s,-.16,.12,1.02,-.1,.72);eye_(s,.36,-.06,1.42)
@ic('valen_r',A1,A2)
def _(s):s.bg((0,0),rays=1.2);sw_(s,.3,1.4,n=4,w=.17);eye_(s,0,0,1.02);s.sparks(40,0,0,1.,'#ffc0a0',1.6)
@ic('valen_u',A1,A2)
def _(s):
    s.bg((0,0),rays=2.);sw_(s,0,1.5,n=5,w=.11,rr=1.12);s.glow(0,0,.7,A1,1.8);eye_(s,0,0,1.62);s.star(0,0,1.0,'#fff0e8',1.6,0,4,.04)
K1,K2='#7aa0ff','#ffb0e4'
def orb__(s,x,y,h,r=0,al=1.,t=None,c=K1):s.glow(x,y,h*.5,c,.9*al);nod_('keo',x,y,h,r,c,al,t,.8)
def port_(s,x,y,rx,ry,c,k=1.):
    P=[(x+rx*sin(t),y-ry*cos(t)) for t in np.linspace(0,TAU,40)];s.ribbon(P,.075,c0='#ffffff',c1=c,c2='#141650',k=1.5*k,seed=3,tp=(0,0));s.ribbon([(x+rx*.74*sin(t),y-ry*.74*cos(t)) for t in np.linspace(0,TAU,40)],.03,c0='#ffffff',c1=c,c2='#141650',k=k,seed=5,tp=(0,0))
@ic('kestra_b',K1,K2)
def _(s):
    s.bg((.1,-.1),rays=1.2);s.ribbon([(-1.05,.86),(-.45,.42),(.14,-.08)],.26,c0='#ffffff',c1=K1,c2='#141650',k=1.5,seed=2,tp=(.9,.1));s.ribbon([(-.9,1.0),(-.3,.62),(.2,.06)],.09,c0='#ffffff',c1=K2,c2='#401040',k=1.2,seed=3,tp=(.9,.1));orb__(s,.22,-.18,1.36,.5)
@ic('kestra_q',K1,K2)
def _(s):
    s.bg((0,.2),rays=1.3)
    for i,(y,r) in enumerate(((-.72,.42),(-.34,.54),(.08,.66))):port_(s,0,y,r,r*.26,K2 if i%2 else K1)
    s.ribbon([(0,-1.0),(0,-.2),(0,.40)],.24,c0='#ffffff',c1=K1,c2='#141650',k=1.4,seed=6,tp=(.9,.2));orb__(s,0,.46,1.04,.3)
@ic('kestra_e',K1,K2)
def _(s):
    s.bg((.2,0),rays=1.2);s.ribbon([(-1.05,.50),(-.52,.52),(-.34,-.12)],.10,c0='#ffffff',c1=K1,c2='#141650',k=1.5,seed=1,tp=(.8,.2));s.ribbon([(-.34,-.12),(-.05,.34),(.16,.40)],.12,c0='#ffffff',c1=K2,c2='#401040',k=1.5,seed=2,tp=(.3,.3));s.ribbon([(.16,.40),(.34,-.1),(.52,-.44)],.14,c0='#ffffff',c1=K1,c2='#141650',k=1.6,seed=3,tp=(.3,.2))
    orb__(s,-.36,-.10,.56,0,.6);orb__(s,.14,.42,.66,.2,.8,None,K2);orb__(s,.48,-.34,1.16,.35)
@ic('kestra_r',K1,K2)
def _(s):
    s.bg((0,0),rays=1.4)
    for i in range(3):port_(s,0,.70-.36*i,.80-.18*i,.22-.04*i,K1 if i%2==0 else K2,.9)
    s.ribbon([(0,.86),(0,.2),(0,-.5)],.30,c0='#ffffff',c1=K1,c2='#141650',k=1.2,seed=6,tp=(.5,.1));orb__(s,0,-.36,1.14)
    for x,y in((-.62,-.04),(.62,-.1),(-.46,-.66),(.5,-.70)):orb__(s,x,y,.42,x,.9,None,K2)
@ic('kestra_u',K1,K2)
def _(s):
    s.bg((0,0),rays=1.7);g=np.random.default_rng(4)
    for sg in(1,-1):
        for l,(c,o) in enumerate((('#8a7ae8',.42),('#3a3ab0',.66))):
            X=np.linspace(-1.2,1.2,12);P=[(x,sg*(o-abs(g.normal())*.20)) for x in X];s.fill(poly(P+[(1.2,sg*1.3),(-1.2,sg*1.3)]),c,1.) if hasattr(s,'fill') else s.ribbon(P,.10,c0='#ffffff',c1=c,c2='#141650',k=1.2,seed=l,tp=(0,0))
    port_(s,0,0,.96,.30,K2,1.2);orb__(s,0,0,1.44,0);s.star(0,0,1.,'#ffffff',1.2,0,4,.04)
B1,B2='#ff4a14','#ffc060'
def fis_(s,x,y,h,r=0,al=1.,g=.9):s.glow(x,y,h*.5,B1,1.*al);nod_('baf',x,y,h,r,B1,al,None,g)
def crk(s,P,w=.16,k=1.7,sd=1):s.ribbon(P,w,c0='#fff4c8',c1=B1,c2='#3a0804',k=k,seed=sd,tp=(.3,.8))
def zig(a,b,n,j,sd):
    g=np.random.default_rng(sd);a,b=np.array(a),np.array(b);d=b-a;p=np.array([-d[1],d[0]]);return [tuple(a+d*t+p*(g.uniform(-j,j) if 0<i<n else 0)) for i,t in enumerate(np.linspace(0,1,n+1))]
@ic('balgor_b',B1,B2)
def _(s):
    s.bg((.2,0),rays=1.5)
    for i in range(5):y=-.52+.26*i;s.ribbon([(-1.1,y*1.1),(-.4,y*.9),(.3,y*.5)],.09+.03*(i==2),c0='#fff0c0',c1=B1,c2='#3a0804',k=1.2,seed=i,tp=(.9,.1))
    s.glow(.66,0,.5,B2,1.6);fis_(s,.02,.02,1.62,-.06)
@ic('balgor_q',B1,B2)
def _(s):
    s.bg((0,.5),rays=1.4);crk(s,zig((0,-.95),(0,1.0),7,.10,3),.34,2.);[crk(s,zig((0,y),(x,y+dy),4,.16,k),.09,1.4,k) for k,(y,x,dy) in enumerate(((-.3,.9,-.3),(-.2,-.9,-.2),(.2,.9,.2),(.35,-.95,.2),(.6,.7,.35)))];fis_(s,0,-.30,1.24,PI/2)
@ic('balgor_e',B1,B2)
def _(s):
    s.bg((.1,.3),rays=1.4)
    for i in range(4):x=.30-.26*i;s.ribbon([(x+.42,-1.1),(x+.28,-.5),(x*.6+.02,.1)],.15,c0='#fff0c0',c1=B1,c2='#3a0804',k=1.4,seed=i,tp=(.9,.2))
    s.glow(0,.62,.5,B2,1.8);[crk(s,zig((0,.62),(sin(a)*1.0,.62+cos(a)*.42),4,.14,i),.08,1.4,i) for i,a in enumerate((1.4,-1.4,.8,-.8,2.1,-2.1))];fis_(s,0,.10,1.42,PI/2+.28)
@ic('balgor_r',B1,B2)
def _(s):
    s.bg((0,.4),rays=1.6)
    for i,(x,h,w) in enumerate(((-.70,.7,.15),(.70,.76,.15),(-.38,1.16,.21),(.38,1.10,.21),(0,1.66,.36))):s.ribbon([(x,.86),(x+.03,.86-h*.5),(x-.02,.86-h)],w,c0='#fff4c8',c1=B1,c2='#3a0804',k=1.7,seed=i,tp=(.1,.9))
    s.glow(0,.84,.8,B1,1.5);s.sparks(60,0,-.1,1.,'#ffd080',2.)
@ic('balgor_u',B1,B2)
def _(s):
    s.bg((0,0),rays=2.);crk(s,zig((.10,-1.1),(-.10,1.1),8,.09,9),.44,2.3);[crk(s,zig((.05*(-1)**k,y),(x,y+dy),4,.16,k+4),.10,1.5,k) for k,(y,x,dy) in enumerate(((-.6,.95,-.2),(-.5,-.95,-.3),(0,1.,.1),(.1,-1.,.1),(.6,.9,.3),(.66,-.9,.2)))];s.glow(0,0,.7,B2,1.6);fis_(s,-.04,.04,1.56,PI/2-.5)
thatmau('valen','kestra','balgor')
