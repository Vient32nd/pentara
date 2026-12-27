from ic7 import *
from ic7 import _cr
from ic3 import skull,bat
from ic6 import glyph,gate,chainf,IRN,LAQ
# ================================================================ chất liệu chung
K1=('#ffb53a','#ff5a2a');G1=('#8aff5a','#b06aff');M1=('#3affe0','#9a6aff');H1=('#ff4a2a','#ffc84a')
FUR=['#2a1204','#6a340c','#b86a1c','#e8a440','#ffd88a','#fff6dc'];SKN=['#4a1a0c','#9a4a28','#d88a5a','#f6bc8c','#ffe0c0','#fff8ec'];CLD=['#7a3a0a','#c8801e','#f4bc4a','#ffe08e','#fff6d8','#ffffff']
TOXF=('#f6ffd8','#b8ff5a','#3aa82a','#06280a');SOUF=('#ffffff','#a8fff0','#1ab8a8','#04202a');RDF=('#fff0d0','#ff9a4a','#d8261a','#3a0406')
DWD=['#0c0608','#22120e','#4a2a1c','#7e5236','#c09468','#f0d8b0'];POT=['#040806','#0c1a12','#1e3626','#3a5e46','#86b090','#e4ffe8'];STN=['#0c080a','#221a1e','#44383e','#74646a','#b8a6a8','#f4e8e4'];SCB=['#04181c','#0c4a50','#24a498','#7af4e0','#d8fff8','#ffffff']
def staffk(s,x,y,rot,sc=1.,L=1.0,w=.075,glow=.6):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(rrect(-w,-L,2*w,2*L,.03)),['#1a0204','#4a0a0c','#96201a','#d8503a','#ffa888','#fff0e0'],w=.07,k=1.2,glow=glow*.4,gc='#ff6a2a',env=.8)
    for m in(1,-1):
        s.obj(A(rrect(-w*1.35,min(m*L,m*(L-.34)),2.7*w,.34,.04)),'gold',w=.07,k=1.35,glow=glow,gc='#ffb53a',env=.9)
        for d in(.38,.46):s.obj(A(rrect(-w*1.5,m*(L-d)-.018,3*w,.036,.015)),'gold',w=.02,k=1.3,sh=.4)
        s.flat(A(line([(-w*.7,m*(L-.09)),(0,m*(L-.17)),(w*.7,m*(L-.09))],.020,False)),'#7a3a08',1.,.9)
def monk(s,x,y,sc,rot=0,glow=.7,big=False):
    A=lambda f:T(f,x,y,rot,sc);q=np.random.default_rng(4);P=[]
    for i in range(64):
        a=i/64*TAU-PI/2;r=(.92 if i%2 else 1.04+.10*q.random())*(1.+.10*abs(sin(a))**3*(1 if sin(a)<0 else .4));P.append((cos(a)*r*.92,sin(a)*r))
    s.obj(A(poly(P)),FUR,w=.34*sc,k=1.2,glow=glow*.7,gc='#ff9a2a',nzk=.25)
    P=[]
    for i in range(46):a=i/46*TAU-PI/2+.05;r=(.78 if i%2 else .88);P.append((cos(a)*r*.90,sin(a)*r+.04))
    s.obj(A(poly(P)),['#4a2208','#9a5614','#dc9630','#ffcc6a','#ffeab0','#fffaf0'],w=.20*sc,k=1.2,nzk=.2,sh=.5)
    s.obj(A(smooth([(0,-.34),(.22,-.52),(.48,-.46),(.58,-.16),(.46,.14),(.40,.42),(.24,.70),(0,.80),(-.24,.70),(-.40,.42),(-.46,.14),(-.58,-.16),(-.48,-.46),(-.22,-.52)])),SKN,w=.24*sc,k=1.1,glow=.3,gc='#ff8a4a',nzk=.05,env=.4)
    for k in(1,-1):
        s.flat(A(smooth([(k*.05,-.16),(k*.22,-.36),(k*.50,-.34),(k*.52,-.10),(k*.34,.10),(k*.12,.06)])),'#b81a14',1.,.78)
        s.obj(A(taper([(k*.06,-.20),(k*.26,-.38),(k*.56,-.50)],.12,.03,30)),FUR,w=.04,k=1.3,sh=.5)
        e=A(smooth([(k*.12,-.06),(k*.30,-.20),(k*.48,-.16),(k*.36,-.02),(k*.20,.02)]));s.flat(e,'#2a0602',1.,1.);s.flat(A(circ(k*.31,-.10,.075)),'#ffd23a',1.7,1.);s.flat(A(circ(k*.31,-.10,.030)),'#3a0a00',1.,1.);s.glow(x+(cos(rot)*k*.31+sin(rot)*.10)*sc,y+(sin(rot)*k*.31-cos(rot)*.10)*sc,.17*sc,'#ffb52a',1.1)
    s.obj(A(smooth([(0,-.10),(.10,.10),(.17,.24),(.08,.30),(0,.27),(-.08,.30),(-.17,.24),(-.10,.10)])),SKN,w=.08,k=1.3,sh=.5)
    s.flat(A(taper([(-.30,.42),(-.12,.52),(.10,.52),(.34,.36)],.030,.050,40)),'#2a0406',1.,.95);s.flat(A(poly([(.13,.50),(.21,.46),(.18,.57)])),'#fff8e8',1.,1.);s.flat(A(line([(-.14,.66),(0,.69),(.14,.66)],.022)),'#6a2a14',1.,.6)
    s.obj(A(line([(-.80,-.36),(-.44,-.60),(0,-.68),(.44,-.60),(.80,-.36)],.115)),'gold',w=.05,k=1.35,glow=glow,gc='#ffc23a',sh=.7)
    for k in(1,-1):s.obj(A(line([(0,-.68),(k*.10,-.82),(k*.24,-.84),(k*.26,-.72),(k*.17,-.71)],.055)),'gold',w=.03,k=1.3,sh=.5)
    s.obj(A(T(diamond(.13),0,-.72)),ramp('#ff3a2a'),w=None,prof='chisel',k=1.6,glow=1.,gc='#ff5a2a',sh=.3)
def cloudk(s,x,y,sc,mat=CLD,glow=.8,flip=1):
    A=lambda f:T(f,x,y,0,sc,flip,1);C=[(-.62,.12,.24),(-.32,-.06,.34),(.12,-.16,.42),(.54,.04,.30),(.82,.18,.16),(-.86,.24,.13)]
    s.obj(A(U(*[circ(a,b,r) for a,b,r in C],rrect(-.94,.10,1.86,.26,.13))),mat,w=.26*sc,k=1.2,glow=glow,gc='#ffb53a',nzk=.05,env=.4)
    for a,b,r in C[:4]:
        P=[(a+cos(t*.42+2.4)*r*(.80-.078*t),b+sin(t*.42+2.4)*r*(.80-.078*t)) for t in range(10)];s.flat(A(line(P,.045*r/.34)),'#a85a12',1.,.80)
@ic('wukong_b',*K1)
def _(s):
    s.bg((.1,0),rays=.7);s.slash(-.06,.06,1.02,-2.3,.35,.32,c0='#ffffff',c1='#ffb53a',c2='#a01a08',k=1.2,seed=2);s.slash(.05,.0,.80,1.0,3.3,.22,c0='#fff0c0',c1='#ff7a2a',c2='#5a0a04',k=1.,seed=5,back=.7);s.slash(0,.02,.60,-.6,1.4,.14,c0='#fff0c0',c1='#ffd04a',c2='#5a1a04',k=.8,seed=9)
    staffk(s,.0,.02,.78,1.0,1.02,.085,.8);s.star(.64,-.64,.7,'#fff',1.6,.2);s.sparks(30,0,0,1.05,'#ffd08a',1.7)
@ic('wukong_q',*K1)
def _(s):
    s.bg((0,0),rays=.9);cloudk(s,-.40,.74,.62,glow=.4);cloudk(s,.46,.78,.62,glow=.4,flip=-1);monk(s,-.50,.04,.40,-.12,.5);monk(s,.50,.04,.40,.12,.5);monk(s,0,-.10,.60,0,.9);s.sparks(26,0,0,1.05,'#ffd08a',1.6,r0=.6)
@ic('wukong_e',*K1)
def _(s):
    s.bg((.1,.1),rays=.8)
    for i in range(6):s.ribbon([(-1.1,-.62+i*.26),(-.3,-.56+i*.25),(.55,-.40+i*.20)],.05+.03*(i%3),c0='#ffffff',c1='#ffd98a',c2='#a85a12',k=.7,seed=i,tp=(.8,.2))
    cloudk(s,.02,.12,1.02,glow=1.);cloudk(s,-.52,.70,.46,glow=.4);s.star(.18,-.34,.7,'#fff',1.3,.2);s.sparks(26,0,0,1.05,'#ffe6b0',1.7)
@ic('wukong_r',*K1)
def _(s):
    s.bg((0,.5),rays=1.1);magic(s,0,.66,.96,8,3,'#ffcf6a',.9,.30)
    for a in(-1.15,1.15,-.75,.75):shardrock(s,sin(a)*.70,.70-cos(a)*.30,.13,int(a*10)+20,STN)
    s.glow(0,.62,.6,'#ffb53a',1.6,1.6);A=lambda f:T(f,0,-.16);w=.24
    s.obj(A(rrect(-w,-1.05,2*w,1.86,.05)),['#1a0204','#4a0a0c','#96201a','#d8503a','#ffa888','#fff0e0'],w=.20,k=1.2,glow=.6,gc='#ff6a2a',env=.8)
    for yy in(-.70,-.02):s.obj(A(rrect(-w-.03,yy,2*w+.06,.07,.02)),'gold',w=.03,k=1.3,sh=.5)
    s.obj(A(rrect(-w-.06,.42,2*w+.12,.40,.06)),'gold',w=.12,k=1.35,glow=.9,gc='#ffb53a',env=.9);s.flat(A(glyph('定',.34,0,-.32)),'#ffd86a',1.4,1.);s.flat(A(glyph('海',.34,0,.20)),'#ffd86a',1.4,1.)
    s.star(0,.66,.9,'#fff4d0',1.8,.1);s.sparks(40,0,.62,1.05,'#ffd08a',1.8,dirf=-PI/2)
@ic('wukong_u',*K1)
def _(s):
    s.bg((0,-.1),rays=1.5);flames(s,0,.98,1.05,7,('#fff6d0','#ffc23a','#ff6a12','#7a1a04'),1.5,1.1,4)
    for k in(1,-1):staffk(s,0,.10,k*.85,1.12,1.05,.055,.5)
    for k in(1,-1):s.obj(taper([(k*.20,-.62),(k*.34,-.98),(k*.66,-1.00),(k*.90,-.72)],.085,.02,50),['#2a0606','#7a1410','#d8402a','#ff9a5a','#ffe0b0','#fff'],w=.04,k=1.3,glow=.6,gc='#ff6a2a')
    monk(s,0,.10,.76,0,1.1);s.sparks(40,0,0,1.1,'#ffd08a',1.8,r0=.7)
# ================================================================ phù thủy
def bub(s,x,y,r,c='#b8ff5a'):
    s.glow(x,y,r*1.6,c,.5);s.lines(ring(x,y,r,.020),c,1.1,.4);s.flat(circ(x-r*.36,y-r*.36,r*.20),'#ffffff',1.2,.9)
def cauldf(s,x,y,sc,glow=.7,boil=True):
    A=lambda f:T(f,x,y,0,sc)
    for k in(1,-1):s.obj(A(taper([(k*.44,.50),(k*.56,.76),(k*.50,.92)],.17,.09,20)),POT,w=.07,k=1.2)
    for k in(1,-1):s.obj(A(ring(k*.80,-.10,.17,.065)),'gold',w=.03,k=1.3,glow=.3,gc='#8aff5a')
    s.obj(A(smooth([(-.66,-.38),(-.80,.02),(-.66,.46),(-.30,.72),(.30,.72),(.66,.46),(.80,.02),(.66,-.38)])),POT,w=.36*sc,k=1.15,glow=glow*.5,gc='#6aff4a',env=.9,nzk=.12)
    s.obj(A(circ(0,-.42,.74,1.,.25)),'gold',w=.05,k=1.3,glow=glow*.5,gc='#8aff5a');s.obj(A(circ(0,-.42,.64,1.,.18)),['#0a3a08','#2a8a1a','#6ae83a','#c8ff8a','#f4ffd8','#fff'],w=.06,k=1.,glow=1.2,gc='#8aff5a',nzk=.3);skull(s,x,y+.16*sc,.40*sc,['#1a3a10','#4a8a2a','#9ae85a','#dcffa8','#fff','#fff'],'#0a2a08',1.,'#8aff5a')
    if boil:
        for i,(a,b,r) in enumerate(((-.30,-.56,.12),(.06,-.62,.16),(.36,-.54,.10),(-.08,-.86,.08),(.24,-.96,.06))):bub(s,x+a*sc,y+b*sc,r*sc)
def broomf(s,x,y,rot,sc=1.,glow=.5):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(taper([(0,.34),(.03,-.30),(-.02,-.95)],.085,.055,40)),DWD,w=.04,k=1.3,glow=glow*.4,gc='#8aff5a')
    for i in range(15):
        a=(i-7)/7;s.obj(A(taper([(a*.05,.36),(a*.20,.66),(a*.24+.02*sin(i*3),1.02-.05*abs(a)+.05*sin(i*5))],.055,.012,24)),['#2a1606','#6a3c12','#b8782a','#e8b85a','#fff0c0','#fff'],w=.02,k=1.3,sh=.35)
    for yy in(.34,.46):s.obj(A(rrect(-.085-.04*(yy-.34)*8,yy-.03,.17+.08*(yy-.34)*8,.055,.02)),'gold',w=.03,k=1.3,sh=.4)
    s.cryst(x+sin(rot)*1.02*sc,y-cos(rot)*1.02*sc,rot,.36*sc,.15*sc,ramp('#8aff5a','#06280a'),glow=1.)
def thisf(s,x,y,r,rot=0,glow=.7):
    A=lambda f:T(f,x,y,rot,r)
    for lay,(L,w,c) in enumerate(((1.0,.22,['#1a0632','#4a1a8a','#8a4ae0','#c89aff','#f0dcff','#fff']),(.80,.20,['#2a0a4a','#6a2ab8','#b06aff','#e0c0ff','#fff','#fff']))):
        for i in range(11):a=(i-5)*(.24-.03*lay);s.obj(A(T(taper([(0,0),(.03,-L*.5),(0,-L)],w,.02,20),0,-.10,a)),c,w=.03,k=1.3,sh=.35,glow=glow*.5,gc='#b06aff')
    s.obj(A(smooth([(0,-.34),(.34,-.20),(.46,.12),(.32,.44),(0,.56),(-.32,.44),(-.46,.12),(-.34,-.20)])),['#061a08','#164a1c','#3a9a34','#8ae85a','#dcffb0','#fff'],w=.20,k=1.2,glow=glow*.5,gc='#6aff4a')
    for i in range(12):a=i/12*TAU;s.obj(A(T(poly([(-.05,0),(0,-.24),(.05,0)]),cos(a)*.36,.10+sin(a)*.36,a+PI/2)),['#0a2a0a','#2a7a2a','#7ae05a','#e0ffc0','#fff','#fff'],w=None,prof='chisel',k=1.5,sh=.3)
def vinef(s,P,w=.13,glow=.6,seed=1):
    s.obj(taper(P,w,w*.35,90),['#04140a','#0c3a1c','#22783a','#5cc85a','#c0ffa0','#fff'],w=w*.4,k=1.3,glow=glow,gc='#6aff4a',nzk=.2);D=np.array(_cr(P,60));t=np.gradient(D,axis=0)
    for j in range(9):
        i=int((j+.5)/9*59);a=math.atan2(t[i,1],t[i,0])+(PI/2 if j%2 else -PI/2);o=D[i];s.obj(T(poly([(-.040,0),(.01,-.17),(.045,0)]),o[0]+cos(a)*w*.32,o[1]+sin(a)*w*.32,a+PI/2),['#0a2a0a','#2a7a2a','#8ae85a','#e8ffc8','#fff','#fff'],w=None,prof='chisel',k=1.5,sh=.3)
def whatf(s,x,y,sc,rot=0,glow=.6):
    A=lambda f:T(f,x,y,rot,sc);W_=['#08040e','#1c1030','#3e2668','#7650b8','#c0a0f4','#ffffff'];s.obj(A(circ(0,.42,1.0,1.,.26)),W_,w=.12,k=1.2,glow=glow,gc='#8aff5a',nzk=.12)
    s.obj(A(smooth([(-.56,.40),(-.36,-.12),(-.14,-.66),(.14,-.98),(.46,-.98),(.62,-.78),(.40,-.80),(.30,-.62),(.38,-.14),(.56,.40),(0,.52)])),W_,w=.26,k=1.15,glow=glow*.6,gc='#8aff5a',nzk=.12);s.obj(A(line([(-.55,.30),(0,.42),(.55,.30)],.15)),['#06200a','#125a1c','#34b83a','#90ff6a','#e4ffc8','#fff'],w=.06,k=1.2,glow=.6,gc='#6aff4a');s.obj(A(cut(rrect(-.15,.24,.30,.28,.03),rrect(-.08,.30,.16,.16,.02))),'gold',w=.03,k=1.4,glow=.6,gc='#ffd04a')
@ic('isolde_b',*G1)
def _(s):
    s.bg((0,0),rays=.8)
    for i,(a,b) in enumerate(((-.52,.0),(.0,-.1),(.52,.0))):s.fire([(a*.5,.42),(a*.9,-.10),(a*1.25,-.98+abs(a)*.3)],.50,1.1,i+3,TOXF,tur=.45,hot=.4)
    skull(s,0,.16,.92,['#0a2a0a','#2a7a24','#8ae04a','#dcffa8','#ffffff','#ffffff'],'#c86aff',1.1,'#8aff5a');s.sparks(30,0,0,1.05,'#c8ff8a',1.7)
@ic('isolde_q',*G1)
def _(s):
    s.bg((0,-.2),rays=.9)
    for i in range(3):s.fire([(-.40+i*.40,-.18),(-.46+i*.44,-.60),(-.30+i*.30,-1.02)],.34,.9,i+2,TOXF,tur=.5,hot=.3)
    cauldf(s,0,.16,.96,.9);s.sparks(26,0,-.3,1.05,'#c8ff8a',1.6,dirf=-PI/2)
@ic('isolde_e',*G1)
def _(s):
    s.bg((.3,-.3),rays=.5);moon(s,.30,-.30,.52,-.5,'#c8a0ff',.9);s.ribbon([(-1.05,.95),(-.45,.30),(.10,.05),(.75,-.35)],.42,c0='#f4ffd8',c1='#8aff5a',c2='#1a4a10',k=1.,seed=4,tp=(.7,.3))
    broomf(s,-.02,.06,.95,.98,.9)
    for x,y,k,r in((-.62,-.52,.26,.2),(.70,.46,.22,-.2)):bat(s,x,y,k,r)
    s.star(.80,-.56,.6,'#d8ffb0',1.5,.2);s.sparks(28,0,0,1.05,'#c8ff8a',1.6)
@ic('isolde_r',*G1)
def _(s):
    s.bg((0,0),rays=.8);magic(s,0,.04,.98,6,2,'#8aff5a',.8)
    vinef(s,[(-.95,.80),(-.55,.20),(-.78,-.42),(-.20,-.78),(.30,-.62)],.20,.6);vinef(s,[(.95,.80),(.55,.20),(.78,-.40),(.30,-.80),(-.24,-.86)],.20,.6);vinef(s,[(-.60,.95),(0,.62),(.62,.95)],.15,.5)
    thisf(s,0,.10,.58,0,1.1);s.sparks(26,0,0,1.05,'#d8b0ff',1.6)
@ic('isolde_u',*G1)
def _(s):
    s.bg((0,-.1),rays=1.2,c='#3a1a5a');moon(s,0,-.22,.78,-.4,'#c8ff8a',1.,o=0. if 0 else .42);magic(s,0,.60,.95,7,3,'#8aff5a',.9,.28)
    for i in range(6):a=i/6*TAU+.2;s.fire([(cos(a)*.72,.62+sin(a)*.18),(cos(a+.3)*.70,.26+sin(a)*.14),(cos(a+.6)*.56,-.04)],.20,1.,i,TOXF,tur=.45,hot=.3)
    whatf(s,0,.04,.80,-.08,1.);
    for x,y,k,r in((-.70,-.54,.30,.25),(.74,-.46,.30,-.25),(-.36,-.88,.18,.1)):bat(s,x,y,k,r)
    s.sparks(34,0,0,1.05,'#c8ff8a',1.7)
# ================================================================ thần chết
def scyf(s,x,y,rot,sc=1.,glow=.9,sk=True):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(taper([(0,-.62),(.03,.10),(-.03,1.10)],.075,.050,50)),['#04060c','#101626','#283250','#5668a0','#a8bce8','#fff'],w=.035,k=1.3,glow=.3,gc='#3affe0')
    for yy in(-.30,.02,.62):s.obj(A(rrect(-.060,yy,.12,.045,.015)),'silver',w=.02,k=1.3,sh=.4)
    B=[(.06,-.72),(-.30,-.86),(-.72,-.76),(-1.06,-.42),(-1.18,-.02),(-.94,-.34),(-.62,-.54),(-.28,-.58),(.04,-.50)];s.obj(A(smooth(B)),SCB,w=None,prof='chisel',k=1.7,glow=glow,gc='#3affe0',env=.95)
    s.lines(mk(A(line([(-1.16,-.06),(-.94,-.35),(-.62,-.545),(-.28,-.585),(.02,-.50)],.016))),'#d8fff8',2.2,1.2,1.);s.obj(A(taper([(.04,-.66),(.26,-.78),(.42,-.62)],.13,.01,24)),SCB,w=None,prof='chisel',k=1.6,glow=.5,gc='#3affe0')
    if sk:
        c,d=cos(rot),sin(rot);skull(s,x+(c*0-d*-.62)*sc,y+(d*0+c*-.62)*sc,.23*sc,'bone','#3affe0',.5,'#3affe0')
def soulf(s,P,r,seed=1,c='#5affe0'):
    s.fire(P,r*2.0,1.1,seed,SOUF,tur=.4,hot=.3);x,y=P[0];skull(s,x,y,r,['#0a3a3a','#1a8a80','#6af0d8','#d0fff4','#fff','#fff'],'#04202a',1.1,c)
def hourf(s,x,y,sc,glow=.8,k=.45):
    A=lambda f:T(f,x,y,0,sc);GLS=['#062026','#0e4650','#2a8a92','#8ae8e0','#e8fffc','#ffffff'];b=smooth([(-.44,-.74),(.44,-.74),(.42,-.40),(.10,-.05),(.07,0),(.10,.05),(.42,.40),(.44,.74),(-.44,.74),(-.42,.40),(-.10,.05),(-.07,0),(-.10,-.05),(-.42,-.40)]);s.glow(x,y,.8*sc,'#3affe0',1.)
    s.obj(A(b),GLS,w=.16,k=.9,glow=glow*.5,gc='#3affe0',a=.72,env=1.);SND=['#0a5a50','#1ab8a0','#5affe0','#c0fff4','#fff','#fff'];s.obj(A(smooth([(-.30,-.36),(0,-.30),(.30,-.36),(.10,-.09),(0,.0),(-.10,-.09)])),SND,w=.08,k=1.2,glow=1.1,gc='#3affe0');s.obj(A(smooth([(-.38,.70),(-.30,.52),(0,.26),(.30,.52),(.38,.70)])),SND,w=.10,k=1.2,glow=1.1,gc='#3affe0');s.lines(A(line([(0,-.05),(0,.34)],.026,False)),'#c0fff4',1.8,.8)
    for m in(1,-1):
        s.obj(A(rrect(-.62,m*.84-.09,1.24,.18,.06)),'silver',w=.07,k=1.35,glow=glow*.5,gc='#3affe0',env=.9);s.obj(A(rrect(-.52,m*.73-.035,1.04,.07,.03)),'silver',w=.03,k=1.3,sh=.4)
        s.obj(A(taper([(m*.55,-.74),(m*.50,-.30),(m*.56,0),(m*.50,.30),(m*.55,.74)],.075,.075,40)),'silver',w=.035,k=1.3,sh=.5)
@ic('mortimer_b',*M1)
def _(s):
    s.bg((-.1,0),rays=.7);s.slash(.02,.04,1.02,-2.9,-.2,.34,c0='#ffffff',c1='#3affe0',c2='#06303a',k=1.2,seed=3);s.slash(.0,.06,.74,.2,2.4,.22,c0='#f0e4ff',c1='#9a6aff',c2='#1a0a4a',k=1.,seed=6,back=.7);scyf(s,.22,.08,.55,.94,1.);s.star(-.62,-.30,.7,'#fff',1.6,.2);s.sparks(30,0,0,1.05,'#b0fff0',1.7)
@ic('mortimer_q',*M1)
def _(s):
    s.bg((0,0),rays=.8)
    for i in range(3):s.slash(0,0,1.0-.02*i,i*TAU/3,i*TAU/3+1.7,.20,c0='#ffffff',c1='#3affe0' if i%2==0 else '#9a6aff',c2='#06202a',k=1.,seed=i+3,back=.7)
    scyf(s,.0,.0,.35,.80,.9,False);scyf(s,.0,.0,.35+PI,.80,.9,False);skull(s,0,0,.30,'bone','#3affe0',.7,'#3affe0');s.sparks(30,0,0,1.05,'#b0fff0',1.7)
@ic('mortimer_e',*M1)
def _(s):
    s.bg((0,0),rays=.5,c='#1a1440');s.smoke(mk(circ(0,.10,.92)),'#1a1838',1.1,3,1.,'#5a4aa0',.9);s.smoke(mk(smooth([(-.5,1.),(-.6,0),(0,-.9),(.6,0),(.5,1.)])),'#0c2a30',1.2,7,1.2,'#3affe0',.7)
    s.slash(.02,.02,.94,2.2,4.3,.26,c0='#ffffff',c1='#3affe0',c2='#06303a',k=1.1,seed=4);soulf(s,[(.30,-.26),(.62,.06),(.50,.62),(.86,.98)],.26,3);soulf(s,[(-.34,.02),(-.66,.30),(-.52,.74),(-.90,1.)],.32,5);soulf(s,[(.10,.46),(.30,.72),(.16,1.02)],.22,8);s.sparks(26,0,0,1.05,'#b0fff0',1.6)
@ic('mortimer_r',*M1)
def _(s):
    s.bg((0,0),rays=.9);magic(s,0,.0,.99,6,2,'#3affe0',.8);chainf(s,[(-1.05,.56),(-.55,.30),(0,.42),(.55,.22),(1.05,.52)],1.,17,.3);hourf(s,0,0,.86,1.);chainf(s,[(-1.05,-.40),(-.5,-.14),(.0,-.20),(.5,-.02),(1.05,-.30)],.8,19,.3);s.star(-.22,-.46,.4,'#fff',1.5,.2);s.sparks(28,0,0,1.05,'#b0fff0',1.7)
@ic('mortimer_u',*M1)
def _(s):
    s.bg((0,-.1),rays=1.4);s.fire([(-.55,1.),(-.62,.30),(-.40,-.60)],.55,1.,2,SOUF,tur=.45);s.fire([(.55,1.),(.62,.30),(.40,-.60)],.55,1.,5,SOUF,tur=.45);scyf(s,.10,.26,.62,1.06,1.1,False);scyf(s,-.10,.26,-.62,1.06,1.1,False) if 0 else None
    A=lambda f:T(f,.02,.16,.0,.74);s.obj(A(smooth([(0,-.80),(.24,-.72),(.36,-.40),(.42,.10),(.60,.46),(.70,.64),(0,.74),(-.70,.64),(-.60,.46),(-.42,.10),(-.36,-.40),(-.24,-.72)])),['#080a14','#1a2036','#3e4a70','#7a8cc0','#c8d6f8','#fff'],w=.30,k=1.25,glow=.9,gc='#3affe0',env=.95);s.obj(A(line([(-.62,.50),(0,.60),(.62,.50)],.075)),'silver',w=.04,k=1.3,sh=.4);s.obj(A(circ(0,.84,.13)),'silver',w=.10,k=1.2);s.obj(A(ring(0,-.90,.15,.07)),'silver',w=.03,k=1.3);skull(s,.02,.16,.30,['#0a3a3a','#1a8a80','#6af0d8','#d0fff4','#fff','#fff'],'#04141a',1.2,'#3affe0')
    for r in(.80,.94):s.lines(ring(.02,.16,r,.022,-.9,.9),'#8affea',1.2,.6);s.lines(ring(.02,.16,r,.022,PI-.9,PI+.9),'#8affea',1.2,.6)
    s.sparks(36,0,0,1.05,'#b0fff0',1.7)
# ================================================================ Diêm Vương
RDM=['#1a0204','#5a0a08','#c0201a','#ff5a3a','#ffc0a0','#fff']
def glo(s,ch,sz,x,y,c='#ff3a1a',rot=0,k=1.):
    m=mk(T(glyph(ch,sz,0,0),x,y,rot));s.glow(x,y,sz*.62,c,.8);s.obj(m,RDM,w=.05,k=1.3,glow=1.1*k,gc=c,sh=.7,ol=1.)
def bookf(s,x,y,sc,rot=0,glow=.7,ch='死'):
    A=lambda f:T(f,x,y,rot,sc);PG=['#5a3a18','#a87a40','#e0bc80','#fbe8c0','#fffaf0','#fff']
    for k in(1,-1):s.obj(A(smoothish([(0,-.44),(k*.34,-.62),(k*.98,-.56),(k*1.0,.50),(k*.36,.46),(0,.62)])),LAQ,w=.06,k=1.2,glow=glow*.4,gc='#ff5a2a')
    for k in(1,-1):s.obj(A(lambda c,k=k:(c.move_to(0,-.42),c.curve_to(k*.20,-.60,k*.55,-.62,k*.90,-.52),c.line_to(k*.92,.40),c.curve_to(k*.55,.30,k*.20,.34,0,.52),c.close_path(),c.fill())),PG,w=.16,k=1.05,glow=glow*.5,gc='#ffb04a',nzk=.14,sh=.4)
    for k in(1,-1):
        for i in range(4):xx=k*(.20+i*.18);s.flat(A(line([(xx,-.42),(xx,.24-.03*i)],.026,False)),'#5a1410',1.,.60)
    s.flat(A(line([(0,-.42),(0,.50)],.030,False)),'#5a2a10',1.,.7);s.glow(x,y,.5*sc,'#ff5a2a',1.);glo(s,ch,.78*sc,x,y-.06*sc,'#ff2a14',rot)
def boxf(s,x,y,sc,mat,ch=None,trim=True,glow=.5):
    A=lambda f:T(f,x,y,0,sc);s.obj(A(poly([(-.80,-.24),(-.40,-.62),(.92,-.62),(.62,-.24)])),mat,w=.05,k=1.5,glow=glow*.5,gc='#ff6a2a');s.obj(A(poly([(.62,-.24),(.92,-.62),(.92,.22),(.62,.62)])),mat,w=.05,k=.75,glow=glow*.3,gc='#ff6a2a');s.obj(A(poly([(-.80,-.24),(.62,-.24),(.62,.62),(-.80,.62)])),mat,w=.08,k=1.1,glow=glow,gc='#ff6a2a',nzk=.12)
    if trim:
        s.obj(A(cut(poly([(-.80,-.24),(.62,-.24),(.62,.62),(-.80,.62)]),poly([(-.70,-.14),(.52,-.14),(.52,.52),(-.70,.52)]))),'gold',w=.04,k=1.35,glow=.4,gc='#ffb04a',sh=.4);s.obj(A(line([(-.80,-.24),(-.40,-.62),(.92,-.62),(.92,.22),(.62,.62)],.045,False)),'gold',w=.02,k=1.3,sh=.4);s.obj(A(line([(.62,-.24),(.92,-.62)],.045,False)),'gold',w=.02,k=1.3,sh=.4)
    if ch:s.obj(mk(A(glyph(ch,.56,-.09,.19))),'gold',w=.03,k=1.4,glow=.9,gc='#ffb04a',sh=.5)
def stelef(s,x,y,sc,ch,rot=0):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(lambda c:(c.move_to(-.34,.60),c.line_to(-.34,-.34),c.curve_to(-.34,-.80,.34,-.80,.34,-.34),c.line_to(.34,.60),c.close_path(),c.fill())),STN,w=.08,k=1.1,glow=.3,gc='#ff4a2a',nzk=.25);s.obj(A(rrect(-.46,.56,.92,.18,.03)),STN,w=.05,k=1.2);s.flat(A(glyph(ch,.44,0,-.14)),'#ff5a2a',1.6,1.);s.glow(x,y-.14*sc,.36*sc,'#ff3a1a',.8)
@ic('yama_b',*H1)
def _(s):
    s.bg((0,0),rays=.7);s.ribbon([(-1.0,.72),(-.30,.62),(.35,.20),(.98,-.70)],.46,c0='#ffd0a0',c1='#ff3a1a',c2='#2a0204',k=1.,seed=3,tp=(.6,.4));glo(s,'斬',1.36,0,.0);s.star(.62,-.60,.6,'#fff0d0',1.4,.2);s.sparks(34,0,0,1.05,'#ffb08a',1.7)
@ic('yama_q',*H1)
def _(s):
    s.bg((0,-.1),rays=.9)
    for a,b in((-.55,-.9),(-.20,-.35),(.20,.35),(.55,.9)):chainf(s,[(a,.10),(a*1.1+b*.1,.55),(b,1.05)],.72,9,.5)
    bookf(s,0,-.16,.92,0,1.);s.sparks(30,0,-.1,1.05,'#ffb08a',1.7)
@ic('yama_e',*H1)
def _(s):
    s.bg((0,.2),rays=1.1);gate(s,0,.08,.92);s.glow(0,.30,.55,'#ff4a1a',1.6);s.fire([(0,.92),(.05,.40),(-.02,-.14)],.62,1.1,5,RDF,tur=.4,hot=.3)
    for k in(1,-1):s.fire([(k*.82,1.),(k*.86,.62),(k*.74,.26)],.26,1.,3+k,RDF,tur=.4)
    s.sparks(34,0,.2,1.05,'#ffb08a',1.8,dirf=-PI/2)
@ic('yama_r',*H1)
def _(s):
    s.bg((0,.4),rays=1.2)
    for r,w in((.96,.05),(.74,.035)):s.lines(ring(0,.66,r,w,0,TAU,.28),'#ff8a4a',1.5,.6)
    s.glow(0,.64,.7,'#ff5a1a',1.5,1.7);boxf(s,-.04,.0,1.0,['#22040a','#6a0c12','#b8241e','#ee5a48','#ffb4a0','#fff'],'威',True,.9)
    for a in(-1.2,1.2,-.9,.9):shardrock(s,sin(a)*.86,.80-cos(a)*.20,.10,int(a*10)+20,STN)
    s.star(-.62,-.22,.5,'#fff',1.4,.2);s.sparks(34,0,.6,1.05,'#ffb08a',1.8,dirf=-PI/2)
@ic('yama_u',*H1)
def _(s):
    s.bg((0,-.1),rays=1.4)
    for x,y,k,c,r in((-.74,.02,.58,'一',-.10),(.74,.02,.58,'十',.10),(-.40,-.20,.60,'三',-.04),(.40,-.20,.60,'八',.04)):stelef(s,x,y,k,c,r)
    s.glow(0,.70,.8,'#ff3a1a',1.6,1.6);A=lambda f:T(f,0,.12,0,.86);J=['#1a0204','#5a0a10','#b01c20','#f0564a','#ffc0a8','#fff']
    s.obj(A(smooth([(-.10,-.98),(.18,-.98),(.34,-.74),(.22,-.52),(.38,-.34),(.28,-.16),(-.28,-.16),(-.38,-.34),(-.20,-.54),(-.32,-.76)])),J,w=.14,k=1.3,glow=.6,gc='#ff5a2a')
    for k in(1,-1):s.obj(A(taper([(k*.12,-.90),(k*.30,-1.06),(k*.26,-1.22)],.08,.01,20)),'gold',w=.02,k=1.4,sh=.4)
    s.obj(A(rrect(-.60,-.20,1.20,.13,.04)),'gold',w=.05,k=1.35,glow=.5,gc='#ffb04a');s.obj(A(rrect(-.66,-.08,1.32,.62,.05)),J,w=.12,k=1.15,glow=.8,gc='#ff5a2a');s.obj(A(rrect(-.72,.50,1.44,.15,.04)),'gold',w=.05,k=1.35,glow=.6,gc='#ffb04a');s.obj(mk(A(glyph('獄',.56,0,.23))),'gold',w=.03,k=1.4,glow=.9,gc='#ffb04a',sh=.5)
    s.flat(T(glyph('死',.8),0,.90,0,1.,1.2,.35),'#ff4a1a',1.7,.9);s.sparks(40,0,.5,1.1,'#ffb08a',1.8,dirf=-PI/2)
