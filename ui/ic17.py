# biểu tượng đợt 16: Evander, Caelan, Orion, Bodhi
from ic16 import *
def dg_(c):
    def f(s,x,y,r,sc):sword(s,x,y,r,sc,1.55,.26,'steel','gold','dark',.9,c)
    return f
def shd_(s,x,y,r,sc):
    A=at((x,y),r,sc);ob(s,A,[(-.05,-1.0),(.34,-.28),(.20,.62),(-.06,.95),(-.36,.18)],['#04161a','#1a6a74','#5ae0dc','#c8fffb','#fff','#fff'],.16*sc,gc='#4ae0d8',glow=.8);s.lines(A(line([(-.10,-.55),(.12,.35)],.05)),'#ffffff',1.6,.7)
import spr
P_=[]
def fig_(s,x,y,sc,c,k=1.):P_.append(('h',x,y,sc,c,k))
def rif_(s,x,y,r,sc,c='#8a5aff'):
    A=at((x,y),r,sc);P=[(0,-1.25),(.10,-.72),(-.04,-.44),(.26,-.10),(.10,.22),(.20,.55),(0,1.25),(-.12,.70),(.02,.42),(-.24,.10),(-.08,-.22),(-.18,-.60)]
    s.glow(x,y,.8*sc,c,.45);P=poly(P);s.obj(A(P),['#fff','#e8dcff',c,'#2a1470','#0c0630','#05021a'],w=.10*sc,k=.95,glow=.55,gc=c);s.lines(A(P),c,1.3,.4)
def gs_(s,x,y,r,sc):sword(s,x,y,r,sc,2.1,.46,ramp('#7a5aff'),'gold','dark',1.2,'#8a5aff')
def gat_(c):
    def f(s,x,y,r,sc):
        A=at((x,y),0,sc);s.glow(x,y,.9*sc,c,.8);s.obj(A(circ(0,0,.70)),['#05040e','#0c1030',c,'#fff'],w=.55*sc,k=1.2,glow=1.2,gc=c);ob(s,A,ring(0,0,.86,.20),'gold',.10*sc,gc=c,glow=.9);s.lines(A(ring(0,0,.66,.05)),c,2.4,1.)
    return f
def plm_(s,x,y,r,sc):P_.append(('p',x,y,sc,r,1))
def ey_(s,x,y,sc):
    A=at((x,y),0,sc);s.glow(x,y,.8*sc,'#ffc850',.8);ob(s,A,eyeshape(1.7,.95),'gold',.10*sc,gc='#ffc850');s.obj(A(eyeshape(1.45,.74)),['#fff']*3,w=.08*sc,k=1.2,glow=1.2,gc='#ffe8a0');s.obj(A(circ(0,0,.30)),ramp('#ff8a1a'),w=.14*sc,k=1.4,glow=1.6,gc='#ff8a1a');s.obj(A(circ(0,0,.12)),['#1a0600']*3,w=.02*sc,k=1.)
EC='#4ae0d8';CC='#9a6aff';OC='#ff9a3a';BC='#ffc850'
ic('evander_b',EC,'#8aa8ff')(lambda s:swp(s,dg_(EC),EC,.74))
@ic('evander_q',EC,'#8aa8ff')
def _(s):s.bg((.3,-.2),rays=1.2);[fig_(s,x,y,k,c,.6+.2*i) for i,(x,y,k,c) in enumerate(((-.62,.18,.52,'#3a6ac8'),(-.18,.10,.62,'#3aa0d0'),(.36,.02,.78,EC)))];s.ribbon([(-1.05,.5),(-.2,.35),(1.0,-.45)],.18,c0='#fff',c1=EC,c2='#0a3a5a',k=1.2,seed=3,tp=(.8,.2))
ic('evander_e',EC,'#8aa8ff')(lambda s:dshI(s,lambda s,x,y,r,sc:fig_(s,x,y,sc,EC),EC,.86,rot=0))
@ic('evander_r',EC,'#8aa8ff')
def _(s):s.bg((0,0),rays=1.2);magic(s,0,.1,.95,6,4,EC,.6);[fig_(s,sin(a)*.70,-cos(a)*.52+.10,.34+.10*(1-cos(a))*.5,EC if i%2 else '#8aa8ff',.9) for i,a in sorted(((i,i/6*TAU) for i in range(6)),key=lambda q:-cos(q[1])*1)];s.star(0,.1,.9,'#fff',2.,0,4,.08)
@ic('evander_u',EC,'#8aa8ff')
def _(s):s.bg((0,0),rays=2.);[fig_(s,sin(i/12*TAU)*.86,-cos(i/12*TAU)*.66+.05,.25,'#8aa8ff' if i%2 else EC,.7) for i in range(12)];s.ribbon([(sin(t)*.62,-cos(t)*.46+.06) for t in np.linspace(.4,5.6,20)],.16,c0='#fff',c1=EC,c2='#0a3a5a',k=1.1,seed=1,tp=(.1,.9));fig_(s,0,.06,.80,'#e8ffff',1.3);s.sparks(40,0,0,1.05,EC,1.8)
ic('caelan_b',CC,'#ff8ae0')(lambda s:swp(s,gs_,CC,.80))
@ic('caelan_q',CC,'#ff8ae0')
def _(s):s.bg((0,0),rays=1.5);rif_(s,0,0,1.15,.95);s.sparks(40,0,0,1.0,'#e8dcff',1.7)
@ic('caelan_e',CC,'#ff8ae0')
def _(s):s.bg((-.3,0),rays=1.);rif_(s,-.42,0,.12,.80);fig_(s,.36,.05,.80,'#e8dcff',1.);s.ribbon([(-.5,.3),(.0,.35),(.5,.15)],.2,c0='#fff',c1=CC,c2='#1a0a4a',k=1.,seed=2)
@ic('caelan_r',CC,'#ff8ae0')
def _(s):s.bg((0,0),rays=1.6);[rif_(s,sin(a)*.62,-cos(a)*.62,a,.40,'#ff7ae0' if i%2 else CC) for i,a in enumerate(np.arange(6)/6*TAU)];s.star(0,0,.8,'#fff',1.4,.3,4,.06);s.sparks(30,0,0,.9,CC,1.6)
@ic('caelan_u',CC,'#ff8ae0')
def _(s):
    s.bg((0,.3),rays=2.2)
    for x,y,c,r in((-.66,-.36,'#ffc040',-.2),(.66,-.36,'#3ad0ff',.2),(-.30,-.62,'#5affb0',-.08),(.30,-.62,'#5ab8ff',.08)):rif_(s,x,y,r,.38,c);s.ribbon([(x,y+.1),(x*.5,.25),(0,.55)],.16,c0='#fff',c1=c,c2='#120a3a',k=1.1,seed=int(x*9)+9,tp=(.6,.2))
    gs_(s,0,.08,0,.86);s.star(0,.62,1.1,'#fff',2.,0,4,.07)
ic('orion_b',OC,'#5ab8ff')(lambda s:proj(s,dg_(OC),OC,.74))
@ic('orion_q',OC,'#5ab8ff')
def _(s):s.bg((0,0),rays=1.2);[gat_(OC if i%2 else '#5ab8ff')(s,sin(a)*.70,-cos(a)*.70,0,.30) for i,a in enumerate(np.arange(5)/5*TAU)];[dg_(OC)(s,sin(a)*.32,-cos(a)*.32,a+PI,.26) for a in np.arange(5)/5*TAU]
@ic('orion_e',OC,'#5ab8ff')
def _(s):s.bg((0,0),rays=1.);gat_(OC)(s,-.42,-.05,0,.60);gat_('#5ab8ff')(s,.50,.10,0,.52);s.ribbon([(-.42,0),(.05,.30),(.5,.12)],.20,c0='#fff',c1=OC,c2='#1a3a8a',k=1.2,seed=4)
@ic('orion_r',OC,'#5ab8ff')
def _(s):s.bg((0,0),rays=1.2);gat_('#5ab8ff')(s,0,-.62,0,.42);gat_(OC)(s,0,.62,0,.46);fig_(s,0,.0,.42,'#fff0d8',1.);s.lines(line([(0,-.4),(0,.45)],.04),'#ffd8a0',2.,.6)
@ic('orion_u',OC,'#5ab8ff')
def _(s):s.bg((0,0),rays=2.);[gat_(OC if i%2 else '#5ab8ff')(s,sin(a)*.76,-cos(a)*.76,0,.27) for i,a in enumerate(np.arange(6)/6*TAU)];s.ribbon([(sin(a)*.70,-cos(a)*.70) for a in (0,2.1,4.2,1.05,3.15,5.2)],.10,c0='#fff',c1=OC,c2='#1a3a8a',k=1.2,seed=2);dg_(OC)(s,0,.05,.6,.74);s.sparks(36,0,0,1.,'#ffd8a0',1.8)
ic('bodhi_b',BC,'#ff8a4a')(lambda s:proj(s,plm_,BC,.80,rot=0))
@ic('bodhi_q',BC,'#ff8a4a')
def _(s):s.bg((0,.4),rays=1.6);[plm_(s,sin(a)*.72,.42-cos(a)*.78,a,.36) for a in np.linspace(-1.5,1.5,7)];plm_(s,0,.20,0,.58)
@ic('bodhi_e',BC,'#ff8a4a')
def _(s):s.bg((0,0),rays=1.2);s.glow(0,0,.8,BC,.8);plm_(s,-.40,.05,-.28,.70);plm_(s,.40,.05,.28,.70);s.star(0,-.1,1.,'#fff',2.,0,4,.08)
@ic('bodhi_r',BC,'#ff8a4a')
def _(s):s.bg((0,0),rays=1.8);[ey_(s,sin(a)*.70,-cos(a)*.70,.24) for a in np.arange(7)/7*TAU];ey_(s,0,0,.58)
@ic('bodhi_u',BC,'#ff8a4a')
def _(s):s.bg((0,0),rays=2.4);[plm_(s,sin(a)*.86,.10-cos(a)*.86,a,.24) for a in np.linspace(-2.4,2.4,15)];[plm_(s,sin(a)*.58,.10-cos(a)*.58,a,.24) for a in np.linspace(-2.1,2.1,10)];plm_(s,0,.10,0,.66);s.sparks(40,0,0,1.05,'#ffe8a0',1.8)

def nod_(n,x,y,h,r=0,gc='#ffffff',al=1.,tint=None,g=.7):
    """dán món đồ thật: tâm x,y; h chiều cao; r xoay (radian, dương là theo chiều kim đồng hồ)"""
    P_.append(('n',n,x,y,h,r,gc,al,tint,g))
class _O:
    def __init__(s,o):s.o=o
    def out(s,*a):return s.o
def wrap(k,f):
    h=k.split('_')[0]
    def g():
        P_.clear();s=f();L=list(P_);o=s.out()
        if not L:return s
        o=cv2.resize(o.astype(np.float32)/255,(384,384),interpolation=cv2.INTER_CUBIC)[...,:3]
        many=len(L)>1
        for q in L:
            if q[0]=='h':
                _,x,y,sc,c,kk=q;last=q is L[-1];big=last and sc>.7
                o=spr.put(o,spr.hero(h),x*.9,(.16 if big else y),2.35*sc if big else 2.0*sc,0,c,.7,(.5,.52 if big else .5),None if big or not many else c,1 if big or kk>.8 else .85)
            elif q[0]=='n':
                _,n,x,y,hh,r,gc,al,tint,gg=q;o=spr.put(o,spr.mirror(*n) if isinstance(n,tuple) else spr.node(n),x,y,hh,r,gc,gg,(.5,.5),tint,al)
            else:
                _,x,y,sc,r,_k=q;o=spr.put(o,spr.hand(),x,y,2.1*sc,r,'#ffb030',.55)
        o=np.clip(o,0,1);yy,xx=np.mgrid[-1:1:384j,-1:1:384j];o*=(1-.35*np.clip((np.hypot(xx,yy)-.8)/.6,0,1))[...,None]
        return _O((cv2.resize(o.astype(np.float32),(192,192),interpolation=cv2.INTER_AREA)*255).astype(np.uint8))
    return g
import cv2,ic6
def thatmau(*ids):
    """dán dáng thật chụp từ mô hình vào mọi biểu tượng của các tướng này"""
    for k in list(ic6.I):
        if k.split('_')[0] in ids:ic6.I[k]=wrap(k,ic6.I[k])
thatmau('evander','caelan','orion','bodhi')
