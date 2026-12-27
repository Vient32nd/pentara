import sys,cv2,numpy as np,time
from paint import *
from shapes import *
import shapes as sh
from numpy import linspace as ls
def seal(s,x,y,r,mat='gold',n=5,k=2,mc=None,sq=1.,rot=0,gl=.7):
    c=s.c1 if mc is None else mc;D=T(circ(0,0,1),x,y,rot,r,1,sq)
    ln=T(U(ring(0,0,.80,.05),ring(0,0,.62,.035),gram(n,k,.60,.055)),x,y,rot,r,1,sq)
    s.obj(D,mat,w=r*.16,prof='round',bump=s.groove(ln,2.4),glow=gl,k=1.1)
    s.lines(T(U(ring(0,0,.62,.022),gram(n,k,.60,.03)),x,y,rot,r,1,sq),c,1.3,.8)
def P1():
    s=Ic('#4db8ff','#ffe2a0',1).bg((.25,-.2),rays=.6)
    s.ribbon([(-1.1,1.0),(-.6,.62),(-.1,.25),(.3,-.15)],.34,'#ffffff',s.c1,'#1540a0',1.1,tp=(.8,.05),st=1.,fu=.7,fv=.5)
    s.ribbon([(-1.1,.55),(-.6,.35),(-.15,.12),(.2,-.1)],.12,'#ffffff',s.c1,None,.9,tp=(.8,.1));s.ribbon([(-.75,1.1),(-.3,.65),(.05,.3),(.25,.05)],.10,'#ffffff','#ffe2a0',None,.7,tp=(.8,.1))
    s.glow(.22,-.12,.75,'#4db8ff',.45);seal(s,.20,-.14,.60,rot=.2,sq=.96,gl=.5);s.star(.02,-.48,.42,'#ffffff',1.6,.3);s.sparks(22,.2,-.1,1.05,None,1.4);return s
def P2():
    s=Ic('#5dfff0','#eafffb',2).bg((0,.1),rays=.25)
    s.slash(-.10,.30,1.02,PI*1.02,PI*2.05,.46,ell=.88,rot=.10,c1='#38e8dc',c2='#0b6a90',k=1.1);s.slash(-.06,.42,.74,PI*1.1,PI*2.0,.26,ell=.86,rot=.12,c1='#7dfff4',c2='#0b6a90',k=.7,seed=3)
    B=T(U(poly([(-.035,0),(-.055,-.9),(-.02,-1.35),(.075,-1.52),(.06,-.9),(.05,0)])),-.62,.86,.86);s.obj(B,'silver',w=None,prof='chisel',k=1.5,glow=.5,env=.8)
    s.obj(T(U(rrect(-.13,-.035,.26,.07,.03)),-.62,.86,.86),'gold',w=.03);s.obj(T(rrect(-.04,.02,.09,.42,.03),-.62,.86,.86),'dark',w=.04,bump=None)
    s.star(.52,-.10,.5,'#ffffff',1.8,.5);s.sparks(26,.1,0,1.0,'#a8fff6',1.5,dirf=-.5);return s
def P3():
    s=Ic('#ff7a2a','#ffd05a',3).bg((.2,-.1),rays=.5,c='#c8380e')
    s.fire([(.30,-.22),(.05,.08),(-.35,.45),(-1.0,1.0)],.62,1.0,1,tur=.45,hot=.5);s.fire([(.32,-.24),(.15,.0),(-.1,.25),(-.5,.62)],.40,1.0,4,tur=.35,hot=1.0)
    s.glow(.30,-.24,.34,'#fff0b0',2.2);s.glow(.30,-.24,.8,'#ff8a2a',.7);s.sparks(40,.0,.1,1.05,'#ffb04a',1.8,ln=(.01,.05));return s
def P4():
    s=Ic('#ffe14a','#6fa8ff',4).bg((.1,0),rays=.4,c='#5a6cff');R=.78
    s.bolt((-1.0,.95),(.95,-1.0),'#8fb0ff',.9,.20,.03,6,1);s.bolt((-.9,.2),(.9,-.5),'#ffe14a',.55,.2,.018,4,2)
    s.obj(T(rrect(-.035,-.2,.07,1.7,.03),-.10,.10,R),'dark',w=.03,glow=.4,gc='#ffe14a')
    H=T(U(poly([(0,-1.05),(.10,-.72),(.20,-.42),(.10,-.22),(.05,-.10),(-.05,-.10),(-.10,-.22),(-.20,-.42),(-.10,-.72)])),-.02,.02,R);W=T(U(poly([(.06,-.2),(.36,-.46),(.30,-.16),(.12,-.04)]),poly([(-.06,-.2),(-.36,-.46),(-.30,-.16),(-.12,-.04)])),-.02,.02,R)
    s.obj(W,'gold',w=None,prof='chisel',k=1.6);s.obj(H,'gold',w=None,prof='chisel',k=1.9,glow=1.2,gc='#ffe88a',env=.8);s.obj(T(circ(0,-.10,.075),-.02,.02,R),['#0a1040','#2a48c0','#6fa8ff','#cfe4ff','#ffffff','#ffffff'],w=.07)
    s.star(.70,-.70,.55,'#fff6c0',2.4,R);s.sparks(30,.3,-.3,1.0,'#ffe88a',1.6);return s
def P5():
    s=Ic('#8fdcff','#ffffff',5).bg((0,.1),rays=.7,c='#3a86e0');M=ramp('#58b4f0','#081a50','#ffffff')
    for x,y,r,L,w,sd in[(-.55,.80,-.62,.95,.28,1),(.58,.82,.60,1.0,.28,2),(-.30,.84,-.30,1.30,.32,3),(.34,.86,.27,1.42,.32,4),(-.72,.95,-.95,.62,.22,7),(.8,.95,.95,.62,.22,8),(.02,.92,-.02,1.68,.44,5)]: s.cryst(x,y,r,L,w,M,seed=sd,glow=.4)
    s.smoke(ss(.35,1.0,Y)*.8,'#8fc8f8',.55,2,.6,a=.8);s.star(.02,-.62,.55,'#ffffff',2.,0,4);s.star(-.42,-.28,.3,'#dff4ff',1.4,.4);s.sparks(26,0,0,1.0,'#dff4ff',1.4);return s
def card(s,x,y,rot,sc,suit,ink,glow=.0,face=['#2a1a4a','#6a5a90','#b8a8cc','#f2e6da','#fffaf0','#ffffff']):
    B=T(rrect(-.36,-.52,.72,1.04,.07),x,y,rot,sc);I=T(cut(rrect(-.31,-.47,.62,.94,.05),rrect(-.285,-.445,.57,.89,.04)),x,y,rot,sc)
    s.obj(B,face,w=.03,prof='round',glow=glow,nzk=.05,spec=.3,env=.35,edge=.2);s.flat(I,'#b98a3a',.9);s.flat(T(suit(.27),x,y,rot,sc),ink,1.);
    for q in(0,PI): s.flat(T(T(suit(.075),-.225,-.36),x,y,rot+q,sc),ink,1.)
def P6():
    s=Ic('#b14bff','#ffd76a',6).bg((0,-.1),rays=.7)
    s.arc(0,.1,.92,PI*.95,PI*2.05,.40,1,c0='#ffffff',c1='#b14bff',c2='#4a10b0',k=.8,st=1.)
    for i,(su,ink) in enumerate([(spade,'#1a0a30'),(heart,'#b00830'),(club,'#1a0a30'),(diamond,'#b00830'),(spade,'#5a10b0')]):
        t=(i-2)/2;card(s,t*.52,.12+abs(t)*.16+.02,t*.52,.88 if i!=2 else .92,su,ink,glow=.45)
    s.star(.30,-.58,.42,'#ffffff',1.6,.3);s.sparks(30,0,0,1.05,'#e0a0ff',1.6);s.ribbon([(-.9,.75),(-.3,.95),(.35,.9),(.95,.6)],.16,'#ffffff','#c86bff','#4a10b0',1.0,st=1.);return s
def P7():
    s=Ic('#2effd5','#1c2a3a',7).bg((.2,.2),rays=.35,c='#0f9a8a')
    s.ribbon([(-1.0,-.9),(-.4,-.45),(.1,-.05),(.6,.45)],.42,'#aefff0','#17b89c','#04302c',.8,st=1.,tp=(.5,.1))
    p0=np.array([-.98,-.92]);d=np.array([.70,.66]);d/=np.linalg.norm(d);a=math.atan2(d[1],d[0])+PI/2
    for i in range(7):
        q=p0+d*i*.215
        if i%2: s.obj(T(linkside(.26,.085),*q,a),'steel',w=.04)
    for i in range(7):
        q=p0+d*i*.215
        if i%2==0: s.obj(T(link(.33,.20,.072),*q,a),'steel',w=.036,rim=1.4,env=.8)
    K=T(U(taper([(0,-.12),(.02,.18),(.24,.50),(.52,.42),(.62,.10)],.17,.02,prof=lambda t:1.-.86*t**1.6),taper([(0,.2),(-.16,.42),(-.34,.40)],.13,.0),circ(0,-.10,.12)),.38,.36,-.42,1.05)
    s.obj(K,'steel',w=None,prof='chisel',k=1.5,glow=.6,env=.85,rim=1.6);s.star(.92,.18,.4,'#d8fff6',1.6,.2);s.smoke(np.clip(ss(.2,1.,Y)*ss(1.,.1,X),0,1)*.7,'#0a4a44',.8,3,.6,hi='#3affe0');s.sparks(24,.3,.3,1.0,None,1.3);return s
def P8():
    s=Ic('#ff3df2','#8a5bff',8).bg((0,0),rays=1.)
    for i in range(12):
        a=i*TAU/12;s.ribbon([(cos(a)*.60,sin(a)*.42),(cos(a+.12)*.80,sin(a+.12)*.66),(cos(a+.05)*1.05,sin(a+.05)*.98)],.10,'#ffffff','#ff3df2','#5a10c0',.8,tp=(.1,.8))
    E=mk(eyeshape(.88,.60));s.obj(E,'dark',w=.12,glow=1.,k=1.);In=mk(eyeshape(.74,.47));s.obj(In,['#2a0838','#6a2a80','#c890d8','#f6e0fa','#ffffff','#ffffff'],w=.30,sh=0,rim=0,edge=0,spec=0,ao=0,env=.1)
    I=mk(circ(0,.0,.37))*In;q=np.hypot(X,Y)/.37;st=nz(An/TAU*2.0,q*.10,1.0,9);s.flat(I,'#1a0030');col=(np.clip(1.25-q,0,1)*(.4+1.7*ss(.35,.8,st)))*I;s.im+=hx('#ff3df2')*(col*1.7)[...,None]+hx('#8a5bff')*(I*ss(.5,1.,q)*.9)[...,None]+(I*np.exp(-((q-.42)/.10)**2)*.9)[...,None]*hx('#ffd0ff')
    s.flat(mk(T(eyeshape(.32,.10),0,0,PI/2)),'#05000a');s.lines(ring(0,0,.37,.016),'#ff9af8',.9,.6);s.glow(-.13,-.15,.09,'#ffffff',3.);s.glow(.12,.12,.05,'#ffffff',1.2);s.sparks(24,0,0,1.05,None,1.3,r0=.7);return s
if __name__=='__main__':
    t=time.time();a=[f().out() for f in(P1,P2,P3,P4,P5,P6,P7,P8)];print(time.time()-t)
    g=np.full((2*204+100,4*204,3),14,np.uint8)
    for i,o in enumerate(a): y,x=divmod(i,4);g[y*204+6:y*204+198,x*204+6:x*204+198]=o;m=cv2.resize(o,(72,72),interpolation=cv2.INTER_AREA);g[420:492,i*100+10:i*100+82]=m
    cv2.imwrite('/tmp/proto.png',cv2.resize(g,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC))
