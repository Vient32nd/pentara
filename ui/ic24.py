# Lysander, Selene, Rosalind, Zane, Nadia: mỗi tướng năm ô, bố cục khác nhau theo chiêu
from ic23 import *
def bo(id,c,c2,dk,o,w,oh=1.,wh=1.7,wa=.7,wg=1.):
    O=lambda x,y,h,a=0,al=1.:nod_(o,x,y,h*oh,a,c2,al,None,.8)
    Wp=lambda s,x,y,h,a:nod_(w,x,y,h,a,c2,1.,None,.8)
    @ic(id+'_b',c,c2)
    def _(s):s.bg((.1,.1),rays=1.1);rib(s,[(-1.0,.35),(-.15,-.6),(.95,-.35)],.2,c,dk);Wp(s,0,.0,wh,wa)
    @ic(id+'_q',c,c2)
    def _(s):s.bg((.3,-.3),rays=1.8);rib(s,[(-1.1,1.),(-.3,.4),(.15,-.1)],.26,c,dk);O(.18,-.16,1.35,.7);s.star(.5,-.55,.6,'#fff',1.6,.3,4,.07)
    @ic(id+'_e',c,c2)
    def _(s):s.bg((-.4,0),rays=1.2);[rib(s,[(-1.2,y),(.7,y-.25)],w_,c,dk,1.2,int(w_*99),(.95,.05)) for y,w_ in((-.35,.09),(.2,.17),(.62,.08))];O(.42,-.12,1.05,1.2);s.sparks(30,0,0,1.,c2,1.8)
    @ic(id+'_r',c,c2)
    def _(s):
        s.bg((0,0),rays=1.3);ring_(s,.80,c,dk)
        for i in range(7):a=i/7*TAU;O(.62*sin(a),-.62*cos(a),.55,a)
        s.glow(0,0,.5,c,1.5)
    @ic(id+'_u',c,c2)
    def _(s):
        s.bg((0,-.5),rays=2.4)
        for x,y,h in((-.62,-.35,.6),(.60,-.45,.6),(-.36,.30,.7),(.42,.28,.7),(0,-.12,1.15)):rib(s,[(x+.25,y-1.),(x,y)],.09,c,dk);O(x,y,h,3.3)
        rib(s,[(.8*sin(t),.70+.22*cos(t)) for t in np.linspace(0,TAU,40)],.07,c,dk,1.2,3,(0,0));s.sparks(44,0,0,1.,c2,2.)
def bo5(L):
    for a in L:bo(*a)
    thatmau(*[a[0] for a in L])
if __name__!='x':bo5([('lysander','#6ac4ff','#f0faff','#04183a','lyo','lyw'),('selene','#8a96ff','#fff4d0','#0a0a3a','seo','sew'),('rosalind','#ff4a5a','#fff0e8','#3a0410','roo5','row5',.8),('zane','#ffd030','#fffce0','#3a2400','zao','zaw'),('nadia','#ff7a28','#fff0b0','#3a0c00','nao','naw')])
