# vật phẩm, trạng thái, biểu tượng điều hướng
import sys
from motif import *
from ic1 import leafo,ic,I
from ic2 import flake,OB
from ic3 import bat,skull
from ic5 import sun
R={};T_={};N={}
def reg(D,k,c1,c2='#ffe2a0'):
    def d(f):
        def g():
            s=Ic(c1,c2,sum(map(ord,k))%97+1);f(s);return s
        D[k]=g;return g
    return d
# ---- vật phẩm
@reg(R,'core','#4dffa0')
def _(s): s.bg((0,0),rays=.7);s.facets(smooth([(cos(i*TAU/8)*.66*(1+.08*(i%2)),sin(i*TAU/8)*.70*(1-.08*(i%3)/2)) for i in range(8)]),'stone',n=26,seed=3,k=1.3,edge=1.,glow=.6);s.lines(U(line([(-.5,-.2),(-.2,-.1),(0,-.02)],.035,False),line([(.45,-.35),(.2,-.2),(0,-.02)],.035,False),line([(.1,.6),(-.05,.3),(0,-.02)],.035,False),line([(-.35,.45),(-.2,.2),(0,-.02)],.03,False)),s.c1,1.5,1.2);s.obj(circ(0,-.02,.20),ramp(s.c1),w=.18,glow=1.4,spec=1.5);s.star(-.05,-.08,.4,'#fff',1.4,.2);s.sparks(24,0,0,1.)
@reg(R,'claw','#ff9a4a')
def _(s):
    s.bg((0,0),rays=.6)
    for i,(x,l) in enumerate([(-.42,.92),(0,1.12),(.42,.92)]): s.ribbon([(x+.20,-.92),(x+.02,-.2),(x-.26,.72)],.20,'#fff','#ff6a2a','#6a0a1a',.9,tp=(.2,.5),st=.8,seed=i)
    for i,(x,y,k) in enumerate([(-.40,-.18,.86),(.02,-.34,1.05),(.44,-.18,.86)]): s.obj(T(taper([(0,-.30),(-.16,.10),(-.06,.48),(.26,.86)],.30,.0,prof=lambda t:(1-t)**.65),x,y,0,k),'bone',w=.12,k=1.3,glow=.5,bump=None);s.obj(T(rrect(-.18,-.40,.36,.20,.05),x,y,.0,k),'gold',w=.05)
    s.star(.0,-.60,.4,'#fff',1.4,.3);s.sparks(24,0,0,1.)
@reg(R,'glass','#6ff0e0')
def _(s):
    s.bg((0,0),rays=.7);G=lambda c:(c.move_to(-.40,-.62),c.line_to(.40,-.62),c.curve_to(.40,-.20,.08,-.12,.08,0),c.curve_to(.08,.12,.40,.20,.40,.62),c.line_to(-.40,.62),c.curve_to(-.40,.20,-.08,.12,-.08,0),c.curve_to(-.08,-.12,-.40,-.20,-.40,-.62),c.fill())
    s.obj(G,['#062a30','#0f5a60','#2a9a98','#7fe8dc','#e0fffa','#ffffff'],w=.16,glow=.8,a=.75,spec=1.5);s.obj(lambda c:(c.move_to(-.30,-.34),c.line_to(.30,-.34),c.curve_to(.24,-.14,.05,-.08,.0,-.02),c.curve_to(-.05,-.08,-.24,-.14,-.30,-.34),c.fill()),'gold',w=.05,sh=.2,nzk=.4);s.obj(poly([(-.34,.58),(0,.18),(.34,.58)]),'gold',w=.06,sh=.2,nzk=.4);s.lines(line([(0,0),(0,.40)],.03),'#ffd880',1.6,1.)
    for y in(-.72,.62): s.obj(rrect(-.54,y,1.08,.16,.06),'gold',w=.07)
    for x in(-.46,.46): s.obj(rrect(x-.04,-.62,.08,1.26,.03),'gold',w=.035)
    s.star(-.18,-.42,.35,'#fff',1.4,.3);s.sparks(24,0,0,1.)
@reg(R,'boot','#a8f0ff')
def _(s):
    s.bg((0,0),rays=.5,c='#3a9ad0')
    for i,(y,w) in enumerate([(.55,.12),(.25,.16),(-.05,.12)]): s.ribbon([(-1.1,y+.05),(-.4,y),(.2,y-.06)],w,'#fff','#8fe8ff',None,.8,tp=(.5,.2),seed=i)
    M=smooth([(-.26,-.62),(.20,-.62),(.22,-.10),(.36,.10),(.80,.26),(.86,.46),(.30,.50),(-.24,.48),(-.32,.10)]);B=lambda f:T(f,-.06,.06,-.12,1.);s.obj(B(M),'leather',w=.16,k=1.1,glow=.5,bump=s.groove(B(U(line([(-.3,-.30),(.24,-.26)],.03),line([(-.3,.02),(.30,.04)],.03),line([(.18,.12),(.40,.30),(.34,.5)],.03))),2.));s.obj(B(poly([(-.34,.44),(.90,.40),(.92,.56),(-.34,.60)])),'gold',w=.05);s.obj(B(poly([(-.32,-.74),(.26,-.74),(.22,-.56),(-.28,-.56)])),'gold',w=.05)
    for i in range(4): s.obj(B(T(feather(.62-.08*i,.20),-.22,-.30+i*.13,-1.1-.18*i)),['#0c3a48','#2a8a96','#8fd8e8','#e0faff','#ffffff','#ffffff'],w=.07,glow=.3,k=1.1)
    s.star(.62,.22,.35,'#fff',1.4,.3);s.sparks(24,0,0,1.,dirf=PI)
@reg(R,'fang','#ff4a7a')
def _(s):
    s.bg((0,0),rays=.6);s.obj(taper([(-.62,-.62),(0,-.34),(.62,-.62)],.16,.16),'gold',w=.07,glow=.4)
    for x,k in((-.34,1.),(.34,1.),(0,.62)): s.obj(T(smooth([(-.17,-.34),(.17,-.34),(.14,.10),(.02,.62),(-.02,.62),(-.14,.10)]),x,.0 if x else -.06,-x*.35,k),'bone',w=.14,k=1.3,glow=.5);s.obj(T(rrect(-.19,-.46,.38,.16,.05),x,.0 if x else -.06,-x*.35,k),'gold',w=.05)
    for x,y in((-.22,.76),(.24,.74)): s.obj(T(drop(.085),x,y),ramp('#ff1a3a','#200004'),w=.08,glow=.8,spec=1.5)
    s.obj(circ(0,-.42,.12),ramp('#ff2458','#200004'),w=.10,glow=1.,spec=1.5);s.star(-.30,-.10,.3,'#fff',1.2,.3);s.sparks(24,0,0,1.)
@reg(R,'rage','#ff5a3a')
def _(s):
    s.bg((0,.1),rays=.9,c='#d02a10')
    for i,x in enumerate((-.34,.34,0)): s.fire([(x*.7,.75),(x*1.2,.2),(x*.9,-.5-.4*(x==0))],.42,1.,i*3+2,tur=.42,hot=.2)
    s.obj(circ(0,.16,.42),'gold',w=.08,glow=.8,bump=s.groove(ring(0,.16,.32,.02),1.4),dome=.5);s.obj(T(star(3,.30,.36,-PI/2),0,.17),ramp('#ff3a1a','#2a0400'),w=None,prof='chisel',k=1.6,glow=.9);s.star(-.12,0,.35,'#fff',1.3,.2);s.sparks(30,0,0,1.,dirf=-PI/2)
@reg(R,'ward','#b8c8ff')
def _(s): s.bg((0,0),rays=.8,c='#5a78e0');s.obj(T(shield(1.16,1.36),0,.02),'silver',w=.10,glow=.8);s.obj(T(shield(.92,1.10),0,.01),ramp('#3a5ad8','#060a30'),w=.16,sh=.4,dome=.7);s.obj(U(T(star(4,.46,.22),0,-.02),ring(0,-.02,.26,.05)),'silver',w=.05,k=1.4,sh=.4);s.obj(circ(0,-.02,.10),ramp('#bfe0ff'),w=.09,glow=1.,spec=1.5);s.star(-.34,-.44,.4,'#fff',1.5,.2);s.sparks(24,0,0,1.,r0=.6)
@reg(R,'pinion','#ffb03a')
def _(s):
    s.bg((0,0),rays=.7,c='#d8501a');s.fire([(.40,-.55),(.0,.0),(-.45,.70)],.50,.8,3,tur=.4,hot=.0);A=lambda f:T(f,-.42,.74,.58,1.);s.obj(A(feather(1.75,.52)),['#5a1004','#c0480a','#ff8f1e','#ffd45a','#fff4c0','#ffffff'],w=.16,k=1.2,glow=.9,bump=s.groove(A(U(line([(0,.1),(0,-1.65)],.03),*[line([(0,-.18-j*.13),(sd*.32,-.38-j*.13)],.014) for j in range(11) for sd in(-1,1)])),1.6));s.obj(A(circ(.05,-1.28,.10)),ramp('#ff2a4a','#2a0008'),w=.09,glow=.8,spec=1.4,sh=.3);s.star(.40,-.60,.4,'#fff',1.5,.3);s.sparks(30,0,0,1.,'#ffd08a')
@reg(R,'lens','#e88bff')
def _(s): s.bg((0,0),rays=.8,c='#a03ad0');s.obj(T(rrect(-.08,.50,.16,.62,.06),-.12,-.12,.75),'gold',w=.07,glow=.3);s.obj(circ(-.12,-.12,.62),'gold',w=.10,glow=.7);orb(s,-.12,-.12,.48,'#b03aff','#ffd8ff',.8,3);eye(s,-.12,-.12,.38,'#ff5af0',0,.62,1,'dark');s.slash(-.12,-.12,.46,PI*1.05,PI*1.6,.24,c1='#fff',k=.5,back=0);s.star(-.40,-.44,.4,'#fff',1.5,.2);s.sparks(24,0,0,1.)
@reg(R,'cell','#6fb8ff')
def _(s):
    s.bg((0,0),rays=.8,c='#2a6ae0');s.obj(rrect(-.34,-.62,.68,1.24,.12),ramp('#1a5ad0','#020824'),w=.22,glow=1.,spec=1.5);s.lines(U(*[rrect(-.22,.38-i*.24,.44,.13,.04) for i in range(4)]),'#8fe0ff',1.4,1.2)
    for y in(-.78,.62): s.obj(rrect(-.42,y,.84,.17,.05),'steel',w=.06)
    s.obj(rrect(-.14,-.92,.28,.16,.04),'gold',w=.05);s.obj(T(bolt(.40),0,0),'gold',w=None,prof='chisel',k=1.8,glow=1.2,gc='#ffe14a');s.bolt((-.40,-.5),(-.9,.5),'#9fd0ff',.7,.2,.02,3,1);s.bolt((.40,-.4),(.92,.6),'#9fd0ff',.7,.2,.02,3,2);s.sparks(24,0,0,1.)
# ---- trạng thái
def st(k,c,f):
    def g():
        s=Ic(c,'#fff',sum(map(ord,k))%97+1);s.bg((0,0),rays=.2,swirl=.4,e=1.6);f(s);return s
    T_[k]=g
gl=lambda s,f,m=None,**k:s.obj(f,m or ramp(s.c1),**{**dict(w=None,prof='chisel',k=1.5,glow=.8,ol=.9),**k})
st('stun','#ffd23a',lambda s:[gl(s,T(star(5,r,.45),x,y,q)) for x,y,r,q in((-.42,-.18,.40,.2),(.46,-.30,.34,-.2),(.05,.42,.50,.1))])
st('freeze','#8fdcff',lambda s:flake(s,0,0,.86,w=.09))
st('root','#7de04a',lambda s:[s.obj(taper(p,.24,.03),'wood',w=.10,k=1.3,glow=.4) for p in([(-.7,.9),(-.5,.2),(.1,-.1),(.0,-.75)],[(.7,.9),(.5,.3),(-.1,.0),(.35,-.6)])]+[leafo(s,x,y,r,.42,.28) for x,y,r in((-.02,-.62,-.6),(.42,-.5,.8),(-.55,.1,-1.2))])
st('seal','#ff3df2',lambda s:[eye(s,0,0,.88,s.h1,0,.62,1,'dark'),s.obj(T(U(rrect(-1.1,-.09,2.2,.18,.05)),0,0,-.62),'steel',w=.08,glow=.4),s.obj(T(U(rrect(-1.1,-.09,2.2,.18,.05)),0,0,.62),'steel',w=.08)])
st('slow','#8fb8ff',lambda s:[gl(s,T(poly([(-.62,-.34),(0,.14),(.62,-.34),(.62,.0),(0,.50),(-.62,.0)]),0,y,0,.95)) for y in(-.42,.30)])
st('burn','#ff7a2a',lambda s:[s.fire([(x*.7,.8),(x*1.2,.2),(x*.8,-.6-.3*(x==0))],.50,1.1,i+2,tur=.35,hot=.3) for i,x in enumerate((-.36,.36,0))])
st('charm','#ff6aa8',lambda s:gl(s,T(heart(.78),0,.02),w=.4,prof='round',k=1.1,spec=1.4))
st('confuse','#ff5bf0',lambda s:[s.lines(line([(cos(t)*t*.105,sin(t)*t*.105) for t in np.linspace(.4,8.2,60)],.11),'#ffb0f8',1.5,1.1)])
st('blind','#8a5bff',lambda s:[eye(s,0,0,.88,s.h1,0,.62,0,'dark'),s.obj(T(rrect(-1.05,-.10,2.1,.20,.06),0,0,-.75),ramp('#ff3a5a'),w=.08,glow=.6)])
st('shield','#7fd4ff',lambda s:[s.obj(T(shield(1.30,1.50),0,.02),'silver',w=.11,glow=.8),s.obj(T(shield(1.0,1.2),0,.01),ramp(s.c1),w=.2,dome=.7,sh=.3)])
st('haste','#5dfff0',lambda s:[gl(s,T(poly([(.34,0),(-.14,-.62),(-.46,-.62),(.02,0),(-.46,.62),(-.14,.62)]),x,0)) for x in(-.30,.22)])
st('dmgUp','#ffc93c',lambda s:[sword(s,-.40,.44,PI/4,1.05,1.25,.26,glow=.8),gl(s,T(poly([(0,-.42),(.36,.0),(.14,.0),(.14,.42),(-.14,.42),(-.14,.0),(-.36,.0)]),.50,.42,0,.9),ramp('#ff5a3a'))])
st('armor','#4dffa0',lambda s:[s.facets(T(shield(1.36,1.54),0,.02),'stone',n=22,seed=2,k=1.3,glow=.8,edge=1.),s.obj(circ(0,-.05,.22),ramp(s.c1),w=.2,glow=1.)])
st('regen','#7dff8a',lambda s:[gl(s,U(rrect(-.20,-.72,.40,1.44,.06),rrect(-.72,-.20,1.44,.40,.06)),w=.12,prof='round',k=1.2),leafo(s,.30,.72,.75,.70,.40)])
st('invis','#2effd5',lambda s:[s.obj(smooth([(0,-.90),(.40,-.70),(.56,-.24),(.60,.20),(.92,.95),(-.92,.95),(-.60,.20),(-.56,-.24),(-.40,-.70)]),['#030a0c','#0c2226','#1f4a4c','#4a8a86','#a8e8dc','#ffffff'],w=.26,glow=.8,lift=-.1),s.flat(mk(smooth([(0,-.62),(.28,-.42),(.36,-.06),(.22,.28),(0,.42),(-.22,.28),(-.36,-.06),(-.28,-.42)])),'#010606'),[s.lines(mk(T(poly([(-.13,.02),(.10,-.07),(.13,.02),(.0,.055)]),sd*.15,-.08,0,1.2,sd,1)),s.c1,2.6,1.8,1.) for sd in(-1,1)]])
st('mist','#d17bff',lambda s:bat(s,0,.05,.94,0,['#1a0628','#4a1a6a','#9a4ac8','#e0a0ff','#ffe8ff','#ffffff'],1.))
st('reflect','#35c8ff',lambda s:[s.obj(cut(ngon(6,.90,0),ngon(6,.68,0)),ramp(s.c1),w=.08,glow=1.),gl(s,T(poly([(.55,-.30),(.55,.10),(.40,-.02),(-.02,.38),(-.38,.02),(-.12,-.22),(-.02,-.12),(.22,-.32),(.10,-.45)]),-.02,.04,0,1.1))])
st('leech','#ff3d6a',lambda s:[s.obj(T(drop(.56),0,.10),ramp('#ff1a3a','#200004'),w=.5,glow=1.,spec=1.5),s.glow(-.18,.08,.14,'#fff',1.4)])
st('storm','#ffe14a',lambda s:gl(s,T(bolt(.95),0,0,.08),'gold',k=1.9,glow=.7))
st('fly','#ffe2a0',lambda s:[wing(s,sd*.02,.20,.96,sd,['#4a4a78','#8a90bc','#c8d0ee','#f4f6ff','#ffffff','#ffffff'],6,(.3,1.8),.30,.4) for sd in(-1,1)])
st('day','#ffb02a',lambda s:sun(s,0,0,.62,12,1.,True,1.))
st('night','#7f9bff',lambda s:s.obj(crescent(.86,.40,.84,-.05,0,-.5),['#0e1030','#38427e','#7f90d0','#c4d0f8','#ffffff','#ffffff'],w=.2,k=1.2,glow=1.))
st('rage','#ff3524',lambda s:[gl(s,T(taper([(.10,-.0),(.56,-.18),(.74,-.52),(.52,-.92)],.34,.0,prof=lambda t:(1-t)**.75),0,.1,0,1,sd,1),'bone',w=.12,prof='round') for sd in(-1,1)]+[gl(s,smooth([(-.50,-.05),(.50,-.05),(.40,.45),(0,.85),(-.40,.45)]),w=.25,prof='round'),[s.lines(mk(T(poly([(.08,.22),(.36,.06),(.33,.24),(.18,.30)]),0,0,0,1,sd,1)),'#ffe08a',2.4,1.4,1.) for sd in(-1,1)]])
st('copy','#dcff3d',lambda s:__import__('ic5').halfmask(s,0,0,.95))
if __name__=='__main__':
    n=192;ks=list(R);im=np.hstack([R[k]().out(160) for k in ks]);cv2.imwrite('/home/claude/game3/art/ui-relic.webp',im,[cv2.IMWRITE_WEBP_QUALITY,88]);print('relic',ks)
    ks=list(T_);o=[T_[k]().out(72,vig=.55,sharp=.8) for k in ks];while_=(-len(o))%12
    o+=[np.zeros_like(o[0])]*while_;g=np.vstack([np.hstack(o[i:i+12]) for i in range(0,len(o),12)]);cv2.imwrite('/home/claude/game3/art/ui-st.webp',g,[cv2.IMWRITE_WEBP_QUALITY,88]);print('st',ks)
    cv2.imwrite('/tmp/rl.png',np.vstack([im,cv2.resize(g,(1600,int(g.shape[0]*1600/g.shape[1])),interpolation=cv2.INTER_CUBIC)]))
