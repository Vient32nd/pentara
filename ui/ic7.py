from ic6 import *
from ic6 import _cr,CRM,LOT,IRN,FR
from ic1 import fist
# ================================================================ A Tu La ba mặt
V1=('#ff5a1a','#ffc04a');V2=('#4a9aff','#cfe8ff');V3=('#ffc23a','#fff2b0')
MR=['#1a0204','#5a0610','#b0141c','#f0483a','#ffb08a','#fff0e0'];MBL=['#040c24','#0e2c6a','#2a62b8','#6aa8f0','#c8e6ff','#ffffff'];MG=['#3a1a04','#8a5210','#d89a2a','#ffd468','#fff2c0','#ffffff'];WAT=['#06182e','#1a4a8a','#4a9ae8','#a8dcff','#ffffff','#ffffff']
def face3(s,x,y,sc,mat,mood,ec,rot=0,glow=.7,gc=None):
    """mặt nạ A Tu La: mood 0 giận, 1 buồn, 2 cười"""
    A=lambda f:T(f,x,y,rot,sc)
    if mood==0:
        for k in(1,-1):s.obj(A(taper([(k*.34,-.46),(k*.66,-.80),(k*.70,-1.18),(k*.44,-1.46)],.26,.02,40)),['#0a0204','#24080a','#4a1812','#8a4a30','#e0b080','#fff4e0'],w=.08,k=1.3,glow=.3,sh=.5)
    s.obj(A(smooth([(0,-.92),(.44,-.80),(.66,-.36),(.62,.14),(.44,.62),(.18,.94),(0,1.02),(-.18,.94),(-.44,.62),(-.62,.14),(-.66,-.36),(-.44,-.80)])),mat,w=.34,k=1.2,glow=glow,gc=gc or ec,env=.7,nzk=.08)
    for k in(1,-1):
        if mood==0:b=[(k*.10,-.24),(k*.30,-.46),(k*.60,-.60)];e=[(k*.12,-.10),(k*.32,-.26),(k*.54,-.30),(k*.42,-.08),(k*.24,-.02)]
        elif mood==1:b=[(k*.10,-.52),(k*.32,-.50),(k*.56,-.30)];e=[(k*.14,-.22),(k*.32,-.26),(k*.52,-.12),(k*.34,-.06),(k*.18,-.10)]
        else:b=[(k*.10,-.38),(k*.32,-.58),(k*.56,-.42)];e=[(k*.13,-.12),(k*.32,-.30),(k*.53,-.12),(k*.32,-.20)]
        s.obj(A(taper(b,.15,.05,30)),'gold',w=.05,k=1.3,sh=.5);s.obj(A(smooth(e)),['#100','#300','#600','#a40','#fb6','#fff'] if mood!=1 else ['#001','#013','#037','#28d','#aef','#fff'],w=.02,sh=.2);s.flat(A(smooth(e)),ec,1.5,.95);s.glow(x+k*.32*sc,y-.16*sc,.20*sc,ec,.9)
    s.obj(A(smooth([(0,-.30),(.10,.10),(.16,.22),(0,.30),(-.16,.22),(-.10,.10)])),mat,w=.10,k=1.35,sh=.35,rim=.6)
    if mood==0:
        s.flat(A(smooth([(-.36,.44),(0,.38),(.36,.44),(.26,.70),(0,.78),(-.26,.70)])),'#1a0204',1.,.95)
        for k in(1,-1):
            s.obj(A(poly([(k*.30,.42),(k*.17,.43),(k*.21,.76)])),'white',w=.03,sh=.2);s.obj(A(poly([(k*.22,.74),(k*.11,.76),(k*.15,.54)])),'white',w=.03,sh=.2)
    elif mood==1:
        s.flat(A(line([(-.24,.58),(0,.46),(.24,.58)],.060)),'#04102a',1.,.95)
        for k in(1,-1):s.obj(A(drop_(k*.36,.02,.14,.52)),WAT,w=.05,k=1.3,glow=.9,gc='#8fd0ff',sh=.2)
    else:
        s.flat(A(smooth([(-.36,.40),(0,.52),(.36,.40),(.24,.68),(0,.78),(-.24,.68)])),'#3a1204',1.,.95);s.flat(A(smooth([(-.28,.45),(0,.55),(.28,.45),(.0,.62)])),'#fff8e4',1.,.95)
    s.obj(A(diamond(.13)) if 0 else T(diamond(.13*sc),x,y-.66*sc,rot),ramp(ec),w=None,prof='chisel',k=1.6,glow=1.,gc=ec,sh=.2)
def drop_(x,y,w,h):return smooth([(x,y),(x+w*.30,y+h*.50),(x+w*.50,y+h*.76),(x+w*.28,y+h*.97),(x,y+h),(x-w*.28,y+h*.97),(x-w*.50,y+h*.76),(x-w*.30,y+h*.50)])
def tearf(s,x,y,sc,rot=0,glow=.8):
    s.obj(T(drop_(0,-.5,.62,1.),x,y,rot,sc),WAT,w=.22*sc,k=1.3,glow=glow,gc='#5ab0ff',env=.8);s.glow(x-.08*sc,y+.10*sc,.12*sc,'#ffffff',.9)
def vajf(s,x,y,rot,sc=1.,glow=.8):
    A=lambda f:T(f,x,y,rot,sc)
    for m in(1,-1):
        for k in(1,-1):s.obj(A(taper([(k*.04,m*.24),(k*.24,m*.40),(k*.23,m*.64),(k*.03,m*.92)],.085,.04,40)),'gold',w=.04,k=1.35,glow=glow*.6,gc='#ffc23a',sh=.5)
        s.obj(A(taper([(0,m*.22),(0,m*.60),(0,m*1.02)],.085,.02)),'gold',w=.04,k=1.35,sh=.4);s.obj(A(rrect(-.17,m*.24-.045,.34,.09,.04)),'gold',w=.04,k=1.3,sh=.5)
    s.obj(A(circ(0,0,.15)),'gold',w=.10,k=1.3,glow=glow,gc='#ffc23a');s.obj(A(rrect(-.075,-.24,.15,.48,.05)),'gold',w=.05,sh=.3);s.obj(A(circ(0,0,.10)),ramp('#ffb020'),w=.07,glow=1.,sh=.2)
def bellf(s,x,y,sc,rot=0,glow=.7):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(ring(0,-.88,.14,.07)),'gold',w=.03,k=1.3);s.obj(A(circ(0,.72,.14)),'gold',w=.10,k=1.2);s.obj(A(smooth([(0,-.80),(.24,-.72),(.36,-.40),(.42,.10),(.60,.46),(.68,.62),(0,.70),(-.68,.62),(-.60,.46),(-.42,.10),(-.36,-.40),(-.24,-.72)])),'gold',w=.30,k=1.3,glow=glow,gc='#ffb83a',env=.9,bump=s.groove(A(U(line([(-.40,.02),(0,.10),(.40,.02)],.030),line([(-.36,-.30),(0,-.23),(.36,-.30)],.024),line([(-.56,.42),(0,.52),(.56,.42)],.030))),1.4))
def bladef(s,x,y,rot,sc,glow=.7,gc='#ff6a1a'):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(smooth([(-.05,.20),(-.10,-.40),(.02,-1.02),(.16,-1.24),(.17,-.70),(.12,-.20),(.07,.20)])),'silver',w=None,prof='chisel',k=1.7,glow=glow,gc=gc,env=.9);s.obj(A(rrect(-.18,.18,.36,.09,.04)),'gold',w=.04,k=1.3);s.obj(A(rrect(-.045,.26,.09,.42,.04)),CRM,w=.03);s.obj(A(circ(0,.73,.07)),'gold',w=.05)
@ic('varek_b',*V1)
def _(s):
    s.bg((0,0),rays=.7)
    for i,(c1,c2) in enumerate((('#ff5a1a','#5a0a08'),('#4a9aff','#0a1a4a'),('#ffc23a','#5a3408'))):s.slash(0,.02,.98,-PI/2+i*TAU/3-.2,-PI/2+i*TAU/3+1.6,.26,c0='#ffffff',c1=c1,c2=c2,k=1.1,seed=i+2,back=.7)
    fist(s,.0,.06,.92,-.35,['#1a0806','#4a1c10','#94462a','#d88a5a','#ffd0a0','#fff4e4'],.6,False);s.star(.40,-.50,.6,'#fff',1.6,.2);s.sparks(30,0,0,1.05,'#ffd08a',1.6)
@ic('varek_q',*V1)
def _(s):
    s.bg((0,.2),rays=1.);flames(s,0,.70,.95,6,FR,1.4,1.2,3)
    for a in(-1.30,1.30,-.80,.80,-.28,.28):bladef(s,sin(a)*.46,.50-cos(a)*.62,a,.70)
    s.star(0,-.10,.8,'#fff0c8',1.2,.2);s.sparks(30,0,0,1.1,'#ffd08a',1.7)
@ic('varek_e',*V3)
def _(s):
    s.bg((0,0),rays=.7)
    for i,(c1,c2) in enumerate((('#ff5a1a','#5a0a08'),('#4a9aff','#0a1a4a'),('#ffc23a','#5a3408'))):s.slash(0,0,1.0,-PI/2+i*TAU/3+.55,-PI/2+i*TAU/3+2.0,.20,c0='#ffffff',c1=c1,c2=c2,k=1.,seed=i,back=.6)
    face3(s,-.46,.26,.42,MBL,1,'#8fe0ff',-.10,.6);face3(s,.46,.26,.42,MG,2,'#fff0a0',.10,.6);face3(s,0,-.10,.52,MR,0,'#ffd040',0,.8);s.sparks(24,0,0,1.05,'#ffffff',1.5,r0=.7)
@ic('varek_r',*V1)
def _(s):
    s.bg((0,.1),rays=.9);fwheel(s,0,.06,.70,.2,.74,12,5);s.glow(0,.05,.5,'#ff7a2a',.8)
    for x,y,k,sd in((-.40,.62,.7,3),(.42,.66,.7,7),(0,.80,.8,5)):s.fire([(x,y),(x+.05,y-.35*k),(x-.08,y-.8*k)],.36*k,1.,sd,FR,tur=.4,hot=.3)
    s.star(0,.04,.7,'#fff0c8',1.5,.3);s.sparks(30,0,0,1.05,'#ffd08a',1.7)
@ic('varek_u',*V3)
def _(s):
    s.bg((0,.1),rays=1.4,c='#8a3a1a');magic(s,0,.05,.98,9,4,'#ffcf6a',.8)
    for a,c in((-1.9,'#4a9aff'),(1.9,'#ffc23a'),(0,'#ff5a1a')):s.fire([(sin(a)*.5,-cos(a)*.5),(sin(a+.2)*.85,-cos(a+.2)*.85),(sin(a+.3)*1.2,-cos(a+.3)*1.2)],.5,.8,int(a*9)+30,('#ffffff',c,c,'#0a0408'),tur=.4,hot=.2)
    face3(s,-.52,.36,.44,MBL,1,'#8fe0ff',-.22,.9);face3(s,.52,.36,.44,MG,2,'#fff0a0',.22,.9);face3(s,0,-.20,.60,MR,0,'#ffd040',0,1.);s.star(0,.52,.7,'#fff',1.5,.0);s.sparks(36,0,0,1.1,'#ffe08a',1.7)
@ic('varek_q2',*V2)
def _(s):
    s.bg((0,-.3),rays=.8);s.smoke(mk(U(circ(-.42,-.52,.36),circ(.42,-.52,.36),circ(0,-.62,.44))),'#24406a',.9,3,.5,hi='#8fc0f0')
    face3(s,0,-.34,.46,MBL,1,'#8fe0ff',0,1.)
    for x,y,k in((-.60,.28,.44),(.60,.30,.44),(-.30,.56,.52),(.30,.58,.52),(0,.74,.40)):tearf(s,x,y,k)
    s.sparks(26,0,.2,1.05,'#cfe8ff',1.6)
@ic('varek_r2',*V2)
def _(s):
    s.bg((0,.3),rays=.7)
    for i,(R,k) in enumerate(((.98,.7),(.74,.9),(.48,1.1),(.24,1.2))):s.slash(0,.34,R,i*1.1,i*1.1+4.8,.17,ell=.44,c0='#ffffff',c1='#6ab4ff',c2='#0a1a4a',k=k,seed=i,back=.7)
    face3(s,0,-.18,.58,MBL,1,'#8fe0ff',0,1.)
    for x,k in((-.70,.8),(.70,.8)):s.cryst(x,.62,x*.30,.86*k,.26*k)
    s.sparks(26,0,0,1.05,'#cfe8ff',1.6)
@ic('varek_q3',*V3)
def _(s):
    s.bg((0,.1),rays=1.)
    for i,R in enumerate((.98,.78)):s.slash(0,.42,R,.15+i*.3,PI-.15+i*.2,.13,ell=.42,c0='#ffffff',c1='#ffc23a',c2='#5a3408',k=.9,seed=i,back=.4)
    bellf(s,0,-.02,.86,.10,1.)
    for k in(-1,1):s.arc(k*.80,-.05,.30,-.8 if k>0 else PI-.8,.8 if k>0 else PI+.8,.10,c0='#ffffff',c1='#ffd45a')
    s.star(-.24,-.34,.6,'#fff',1.5,.2);s.sparks(26,0,0,1.05,'#ffe9a0',1.6)
@ic('varek_r3',*V3)
def _(s):
    s.bg((0,.2),rays=1.)
    for p0,p1,sd in(((-.62,-1.),(-.40,.62),2),((.62,-1.),(.44,.62),5),((.05,-1.05),(.0,.78),9)):s.bolt(p0,p1,'#ffd45a',1.4,.14,.026,4,sd)
    vajf(s,-.46,.0,.30,.62);vajf(s,.46,.0,-.30,.62);vajf(s,0,.02,0,.90,1.);s.star(0,.78,.7,'#fff6c0',1.6,.1);s.sparks(30,0,.3,1.05,'#ffe9a0',1.7)
# ================================================================ thầy tu hoa sen
Z1=('#ffa25a','#ffb8d0');PK=['#4a0a28','#a82a62','#f0709c','#ffb8d0','#fff0f4','#ffffff'];GP=['#4a2206','#a8641a','#eaa83c','#ffd880','#fff4d0','#ffffff'];BDS=['#140402','#3c120a','#7a2a16','#b85a34','#ffc09a','#fff4e8'];SUT=['#7a5420','#b88a3c','#e6c47e','#fbe6b4','#fff8e0','#ffffff']
def palmf(s,x,y,sc,rot=0,glow=.8):
    A=lambda f:T(f,x,y,rot,sc)
    for px,l,r,w in((-.36,.50,-.16,.155),(-.125,.66,-.05,.17),(.115,.67,.05,.17),(.34,.54,.15,.155)):s.obj(A(T(rrect(-w/2,-l,w,l+.20,w/2),px,-.12,r)),GP,w=.10,k=1.3,glow=glow*.6,gc='#ffb03a',sh=.5)
    s.obj(A(smooth([(-.46,-.16),(0,-.22),(.44,-.14),(.46,.30),(.28,.66),(0,.72),(-.28,.66),(-.46,.30)])),GP,w=.26,k=1.25,glow=glow,gc='#ffb03a',env=.8);s.obj(A(taper([(.34,.44),(.58,.20),(.74,-.10)],.27,.15,30)),GP,w=.12,k=1.3,glow=glow*.5,gc='#ffb03a',sh=.6);s.obj(A(smooth([(.10,.60),(.34,.44),(.42,.18),(.20,.16),(.04,.36)])),GP,w=.12,k=1.2,sh=.25)
@ic('ezra_b',*Z1)
def _(s):
    s.bg((0,0),rays=1.2)
    for i in range(3):s.slash(0,0,.98,i*TAU/3,i*TAU/3+1.5,.18,c0='#fff6d0',c1='#ffa03a',c2='#5a2008',k=.9,seed=i,back=.6)
    palmf(s,0,.10,.92);lotusf(s,0,.24,.24,PK,.9,.62,'#ff8ab0',(8,6,0) if 0 else (8,7,5));s.star(-.24,-.66,.5,'#fff',1.5,.2);s.sparks(28,0,0,1.05,'#ffd0a0',1.6)
@ic('ezra_q',*Z1)
def _(s):
    s.bg((0,.1),rays=.9)
    for i,R in enumerate((.98,.78)):s.slash(0,.46,R,i*1.4,i*1.4+3.8,.13,ell=.40,c0='#ffffff',c1='#ff8ab0',c2='#4a0a28',k=.9,seed=i,back=.6)
    # búp sen khép
    for a,k in((-.62,.86),(.62,.86),(-.32,.98),(.32,.98),(0,1.06)):s.obj(T(petalp(1.18*k,.60*k),sin(a)*.10,.64,a*.72),PK,w=.16,k=1.25,glow=.5,gc='#ff8ab0',sh=.7,bump=s.groove(T(U(line([(0,-.1),(0,-1.0*k)],.014),line([(0,-.15),(.15,-.8*k)],.010),line([(0,-.15),(-.15,-.8*k)],.010)),sin(a)*.10,.64,a*.72),.8))
    chainless=[(-.72,.30),(-.30,.46),(.30,.46),(.72,.30)];P=_cr(chainless,15)
    for i,(x,y) in enumerate(P):s.obj(circ(x,y,.060 if i!=7 else .085),BDS if i!=7 else 'gold',w=.05,k=1.3,sh=.6)
    s.star(.0,-.50,.6,'#fff',1.4,.0);s.sparks(26,0,0,1.05,'#ffd0e0',1.6)
@ic('ezra_e',*Z1)
def _(s):
    s.bg((0,0),rays=1.);s.obj(ring(0,0,.90,.035),'gold',w=.02,k=1.3,glow=.8,gc='#ffc86a')
    for i in range(12):a=i*TAU/12;s.obj(T(petalp(.46,.24),cos(a)*.46,sin(a)*.46,a+PI/2),PK,w=.07,k=1.2,glow=.4,gc='#ff8ab0',sh=.5)
    s.obj(circ(0,0,.50),['#2a0e04','#5a2408','#a85a1a','#e8a850','#ffe0a0','#fff'],w=.12,dome=.6 if 0 else 0,k=.9,sh=.5) if 0 else s.obj(circ(0,0,.50),['#1a0a04','#3a1a08','#6a3a14','#b87a34','#ffd890','#fff'],w=.12,k=.9,sh=.5)
    lotusf(s,0,.14,.40,PK,1.,.62,'#ff8ab0');s.star(0,-.10,.8,'#fff0c8',1.4,.0);s.sparks(24,0,0,1.05,'#ffd0a0',1.5,r0=.7)
@ic('ezra_r',*Z1)
def _(s):
    s.bg((0,0),rays=.8,c='#5a3208');s.glow(0,0,.7,'#ffb84a',.7);TX='心無罣礙遠離顛倒夢想究竟'
    for j,(y,R,rt) in enumerate(((-.48,.70,-.10),(.52,.74,.08),(.02,.88,-.03))):
        e=.26;w=.24
        def band(c,y=y,R=R,e=e,w=w):
            c.new_path();n=40
            for i in range(n+1):a=PI*i/n;(c.line_to if i else c.move_to)(cos(a)*R,y+sin(a)*R*e-w/2)
            for i in range(n+1):a=PI*(1-i/n);c.line_to(cos(a)*R,y+sin(a)*R*e+w/2)
            c.close_path();c.fill()
        def back(c,y=y,R=R,e=e,w=w):
            c.new_path();n=40
            for i in range(n+1):a=PI+PI*i/n;(c.line_to if i else c.move_to)(cos(a)*R,y+sin(a)*R*e-w/2)
            for i in range(n+1):a=TAU-PI*i/n;c.line_to(cos(a)*R,y+sin(a)*R*e+w/2)
            c.close_path();c.fill()
        s.obj(T(back,0,0,rt),['#2a1a08','#5a3c14','#8a642a','#b88c48','#e0b870','#fff'],w=.05,k=.7,sh=.3)
        if j==1:pass
        s.obj(T(band,0,0,rt),SUT,w=.06,k=1.1,glow=.7,gc='#ffb84a',sh=.7,nzk=.12)
        for i in range(7):
            a=PI*(.12+.76*i/6);x=-cos(a)*R;yy=y+sin(a)*R*e;s.flat(T(T(glyph(TX[(i+j*4)%len(TX)],.155*sin(a)**.4),0,0,0),x*cos(rt)-yy*sin(rt),x*sin(rt)+yy*cos(rt),rt-cos(a)*.28),'#8a1a10',1.,1.)
    lotusf(s,0,-.10,.22,PK,1.,.62,'#ff8ab0') if 0 else None;s.star(.62,-.60,.5,'#fff',1.4,.2);s.sparks(26,0,0,1.05,'#ffe0a0',1.6)
@ic('ezra_u',*Z1)
def _(s):
    s.bg((0,-.1),rays=1.6);s.glow(0,-.2,.9,'#ffc060',.8);palmf(s,0,-.18,.78,PI,1.1);lotusf(s,0,.62,.72,PK,1.,.50,'#ff8ab0')
    for i in range(17):a=PI*(-.02+1.04*i/16);x,y=cos(a)*.90,.30+sin(a)*.34;s.obj(circ(x,y,.062),BDS if i%8 else 'gold',w=.05,k=1.3,sh=.6)
    s.star(0,.32,.8,'#fff0c8',1.7,.0);s.sparks(36,0,0,1.1,'#ffe0b0',1.7)
# ================================================================ chàng xăm mình
X1=('#2ad8c8','#ff5a5a');INK=['#010304','#050c10','#0c1e24','#1e4a50','#6ae0d4','#ffffff'];KOI=['#4a3a34','#b0a090','#ece2d2','#fff8ee','#ffffff','#ffffff'];KRD=['#2a0206','#7a0a10','#c81e22','#f0584a','#ffc0b0','#ffffff'];PALE='#dffff8'
def splash(s,x,y,r,seed=1,k=1.):
    g=np.random.default_rng(seed);n=22;P=[(x+cos(i/n*TAU)*r*(.62+.38*g.random()),y+sin(i/n*TAU)*r*(.62+.38*g.random())) for i in range(n)];s.obj(smooth(P),INK,w=.10*r/.5,k=k,glow=.5,gc='#1ab8ac',sh=.4)
    for i in range(12):a=g.random()*TAU;q=r*(1.02+.42*g.random());s.obj(circ(x+cos(a)*q,y+sin(a)*q,.018+.045*g.random()*r/.5),INK,w=.03,k=1.,glow=.4,gc='#1ab8ac',sh=.2)
def koif(s,P,w,flip=1,glow=.6):
    D=_cr(P,60);D=np.array(D);n=len(D);t=np.gradient(D,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);N=np.stack([-t[:,1],t[:,0]],1);pf=lambda u:sin(PI*min(1,u*.93+.045)**.62)**.82
    e=D[-1];d=t[-1];m=N[-1]
    for k,a in((1,.62),(-1,.62)):q=[tuple(e-d*.10*w*4),tuple(e+d*w*1.1+m*k*w*.7),tuple(e+d*w*2.3+m*k*w*1.35),tuple(e+d*w*1.5+m*k*w*.35)];s.obj(smooth(q),KRD,w=.05,k=1.2,glow=glow*.5,gc='#ff5a5a',sh=.4)
    for i,k in((int(n*.26),1),(int(n*.26),-1),(int(n*.58),1),(int(n*.58),-1)):
        z=1. if i<n*.4 else .6;o=D[i]+N[i]*k*w*.42;q=[tuple(o),tuple(o+N[i]*k*w*.75*z+t[i]*w*.45*z),tuple(o+N[i]*k*w*.62*z+t[i]*w*1.0*z),tuple(o+t[i]*w*.55*z)];s.obj(smooth(q),KOI,w=.04,k=1.1,sh=.4)
    s.obj(taper([tuple(p) for p in D[::4]],w*1.0,w*1.0,70,prof=lambda u:max(.05,pf(u))),KOI,w=w*.30,k=1.2,glow=glow,gc='#2ad8c8',env=.7)
    for u,k,r in((.10,0,.30),(.34,.25,.34),(.55,-.22,.26),(.76,.10,.22)):i=int(u*n);o=D[i]+N[i]*k*w*.5;a=math.atan2(t[i][1],t[i][0]);s.obj(T(smooth([(-r*w*1.5,0),(-r*w*.6,-r*w*.9),(r*w*.7,-r*w*.8),(r*w*1.6,.0),(r*w*.5,r*w*.9),(-r*w*.7,r*w*.8)]),o[0],o[1],a),KRD,w=.06,k=1.1,sh=0,rim=.3)
    i=int(.09*n)
    for k in(1,-1):o=D[i]+N[i]*k*w*.27;s.obj(circ(o[0],o[1],w*.075),INK,w=.02,sh=0)
def tigerf(s,x,y,sc,glow=.8):
    """mặt hổ khắc âm bản"""
    A=lambda f:T(f,x,y,0,sc)
    for k in(1,-1):s.obj(A(smooth([(k*.46,-.72),(k*.52,-1.04),(k*.80,-1.06),(k*.92,-.76),(k*.74,-.50)])),INK,w=.12,k=1.1,glow=glow*.4,gc='#2ad8c8')
    H=[(0,-.92),(.30,-.90),(.62,-.68),(.82,-.24),(.84,.10),(.70,.42),(.55,.68),(.42,.96),(.16,1.10)];s.obj(A(smooth(H+[(0,1.12)]+[(-a,b) for a,b in H[:0:-1]])),INK,w=.40,k=1.,glow=glow,gc='#2ad8c8',env=.4)
    M=[(.22,.44),(.42,.40),(.47,.60),(.38,.90),(.16,1.02)];s.flat(A(smooth([(0,.40)]+M+[(0,1.03)]+[(-a,b) for a,b in M[::-1]])),'#5a0a14',1.,1.);s.flat(A(smooth([(0,.62),(.18,.68),(.19,.84),(0,.95),(-.19,.84),(-.18,.68)])),'#c83a48',1.,.95)
    L=[([(.10,-.28),(.24,-.40),(.46,-.54)],.055),([(.05,-.30),(.07,-.06),(.12,.16)],.034),([(0,.16),(.14,.14),(.20,.22),(.08,.31)],.040),([(0,.32),(.05,.42),(.22,.45),(.42,.36),(.52,.22)],.050),([(.42,.36),(.53,.62),(.43,.92),(.18,1.07),(0,1.09)],.048),([(0,-.84),(.09,-.62),(.03,-.42)],.090),([(.14,-.80),(.28,-.62),(.22,-.42)],.090),([(.36,-.74),(.52,-.58),(.47,-.42)],.085),([(.82,-.28),(.62,-.14),(.52,-.10)],.095),([(.84,-.02),(.64,.05),(.50,.06)],.095),([(.80,.22),(.62,.20),(.50,.22)],.080),([(.68,.48),(.56,.38),(.48,.36)],.065)]
    for p,w in L:
        for k in(1,-1):s.flat(A(taper([(k*a,b) for a,b in p],w,w*.12,40)),PALE,1.15,.96)
    for k in(1,-1):
        s.flat(A(taper([(k*.05,-.05),(k*.24,-.20),(k*.48,-.36),(k*.72,-.44)],.15,.03,40)),PALE,1.2,1.);s.glow(x+k*.34*sc,y-.08*sc,.26*sc,'#2af0dc',1.);s.flat(A(smooth([(k*.13,.0),(k*.27,-.13),(k*.55,-.20),(k*.42,.03)])),'#8afff0',1.7,1.);s.flat(A(circ(k*.33,-.085,.034)),'#02100f',1.,1.)
        s.obj(A(poly([(k*.31,.44),(k*.15,.45),(k*.21,.82)])),'white',w=.03,sh=.2);s.obj(A(poly([(k*.35,.95),(k*.23,.97),(k*.28,.66)])),'white',w=.03,sh=.2)
def tebf(s,x,y,rot,sc=1.,glow=.7):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(rrect(-.045,-.10,.09,1.15,.04)),['#1a0e04','#4a2c10','#8a5c28','#c8965a','#ffe0b0','#fff'],w=.04,k=1.15)
    for yy in(.0,.36,.72):s.obj(A(rrect(-.066,yy,.132,.065,.02)),'gold',w=.03,k=1.3,sh=.4)
    s.obj(A(poly([(-.07,-.08),(.07,-.08),(.19,-.32),(-.19,-.32)])),'gold',w=.05,k=1.25)
    for i in range(7):q=(i-3)/3;s.obj(A(poly([(q*.15-.016,-.30),(q*.15+.016,-.30),(q*.21,-.92+.12*q*q)])),'silver',w=.015,k=1.4,glow=glow*.5,gc='#2ad8c8',sh=.3)
    s.obj(A(drop_(0,-1.20,.13,.26)),INK,w=.05,k=1.2,glow=1.,gc='#2ad8c8')
@ic('jaxon_b',*X1)
def _(s):
    s.bg((.2,-.2),rays=.6);splash(s,-.22,.32,.52,3,.9);s.slash(-.1,.1,1.05,-2.6,-.4,.20,c0='#ffffff',c1='#2ad8c8',c2='#04262a',k=1.,seed=3);tebf(s,.06,-.02,PI/4,.96);s.star(.72,-.72,.5,'#fff',1.6,.2);s.sparks(26,0,0,1.05,'#a0fff0',1.6)
@ic('jaxon_q',*X1)
def _(s):
    s.bg((0,.1),rays=.7)
    for i,(R,k) in enumerate(((1.0,.7),(.76,1.))):s.slash(0,.56,R,PI+.2+i*.3,TAU-.1+i*.1,.17,ell=.9,c0='#ffffff',c1='#2ad8c8',c2='#04262a',k=k,seed=i+4,back=.6)
    splash(s,0,.86,.46,7,.9);koif(s,[(.46,-.58),(.12,-.70),(-.26,-.42),(-.42,.02),(-.28,.42)],.37);koif(s,[(-.62,-.24) if 0 else (.66,.16),(.40,-.06),(.20,.20),(.26,.52)],.22,glow=.4);s.star(.50,-.70,.45,'#fff',1.4,.2);s.sparks(24,0,.1,1.05,'#a0fff0',1.6)
@ic('jaxon_e',*X1)
def _(s):
    s.bg((0,.3),rays=.7);s.obj(T(circ(0,0,.86),0,.58,0,1.,1.,.36),INK,w=.10,k=1.1,glow=.9,gc='#2ad8c8') if 0 else s.obj(ring(0,0,.001,.001) if 0 else smooth([(cos(i/16*TAU)*(.84+.09*(i%3-1)),.58+sin(i/16*TAU)*(.31+.04*(i%2))) for i in range(16)]),INK,w=.12,k=1.1,glow=1.,gc='#2ad8c8')
    s.obj(smooth([(0,-.62),(.17,-.54),(.20,-.36),(.13,-.22),(.36,-.10),(.44,.20),(.52,.52),(.26,.66),(0,.70),(-.26,.66),(-.52,.52),(-.44,.20),(-.36,-.10),(-.13,-.22),(-.20,-.36),(-.17,-.54)]),INK,w=.18,k=1.25,glow=.9,gc='#2ad8c8')
    for x,y,w,h in((-.30,-.02,.10,.34),(.32,.04,.11,.40),(.10,.10,.09,.30),(-.12,.18,.08,.26)):s.obj(drop_(x,y,w,h),INK,w=.04,k=1.4,glow=.6,gc='#2ad8c8',sh=.3)
    for k in(1,-1):s.flat(smooth([(k*.03,-.40),(k*.13,-.46),(k*.10,-.38)]),'#aafff4',1.8,1.)
    s.glow(0,-.42,.20,'#2af0dc',.8)
    for i in range(7):a=-PI*(.12+.76*i/6);s.obj(circ(cos(a)*.86,.50+sin(a)*.74,.030+.02*(i%3)),INK,w=.03,k=1.2,glow=.6,gc='#2ad8c8',sh=.2)
    s.sparks(24,0,.2,1.05,'#a0fff0',1.6)
@ic('jaxon_r',*X1)
def _(s):
    s.bg((0,0),rays=1.);splash(s,0,.02,.86,5,.6)
    for k,o in((1,-.10),(1,.14),(1,.38)):s.slash(0,0,1.02,-2.5+o,-1.4+o,.10,c0='#ffffff',c1='#ff5a5a',c2='#3a0408',k=.8,seed=int(o*20)+9) if 0 else None
    tigerf(s,0,-.02,.80,.9);s.sparks(30,0,0,1.08,'#a0fff0',1.6,r0=.6)
@ic('jaxon_u',*X1)
def _(s):
    s.bg((0,0),rays=1.2)
    for i in range(3):s.slash(0,.02,.96,i*TAU/3+.3,i*TAU/3+2.2,.24,c0='#e0fff8',c1='#1ab8ac',c2='#021014',k=1.,seed=i+6,back=.8)
    serp(s,[(-1.05,.70),(-.60,.92),(-.05,.70),(.42,.86),(.80,.52),(.66,.10),(.20,.20)],.27,INK,.9,'#2ad8c8',30);dragon(s,-.08,-.14,.86,-.10,INK,1.,'#2ad8c8','#aafff4',True,1,'gold',.35);s.star(-.62,-.62,.5,'#fff',1.4,.2);s.sparks(36,0,0,1.1,'#a0fff0',1.7)
# ================================================================ vua biển
Y1=('#2ac8b8','#ffcf7a');IRS=['#04080c','#142028','#30444c','#6a868c','#c8dcdc','#ffffff'];SEAM=['#021a22','#0a4a54','#1a9a98','#6ae8dc','#e4fffa','#ffffff'];OCT=['#0c0414','#2e1038','#64214c','#a8466a','#f0a0b0','#fff0f0'];FOA=['#4a8a90','#9ad8d4','#e0fbf6','#ffffff','#ffffff','#ffffff']
def ancf(s,x,y,rot,sc=1.,glow=.7,ch=True):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(ring(0,-.92,.17,.075)),'gold',w=.04,k=1.3);s.obj(A(rrect(-.42,-.62,.84,.115,.05)),IRS,w=.06,k=1.3);[s.obj(A(circ(k*.44,-.56,.085)),'gold',w=.06,k=1.3) for k in(1,-1)]
    s.obj(A(rrect(-.075,-.78,.15,1.50,.04)),IRS,w=.06,k=1.3,glow=glow*.4,gc='#2ac8b8')
    for yy in(-.40,-.02,.34):s.obj(A(rrect(-.105,yy,.21,.075,.03)),'gold',w=.03,k=1.3,sh=.4)
    s.obj(A(taper([(-.72,.22),(-.60,.54),(-.32,.76),(0,.84),(.32,.76),(.60,.54),(.72,.22)],.15,.15,60,prof=lambda u:.62+.62*sin(u*PI))),IRS,w=.08,k=1.3,glow=glow,gc='#2ac8b8',env=.9)
    for k in(1,-1):s.obj(A(poly([(k*.72,-.14),(k*.98,.34),(k*.72,.26),(k*.46,.38)])),IRS,w=None,prof='chisel',k=1.6,glow=glow,gc='#2ac8b8',env=.9)
    s.obj(A(poly([(-.10,.80),(.10,.80),(0,1.02)])),'gold',w=.05,k=1.3)
def wavef(s,x,y,sc,flip=1,seed=1,glow=.8):
    """sóng bạc đầu cuộn"""
    A=lambda f:T(f,x,y,0,sc*flip,sc) if 0 else (lambda c:(c.save(),c.translate(x,y),c.scale(sc*flip,sc),f(c),c.restore()))
    B=[(-1.10,.90),(-.98,.42),(-.70,-.10),(-.26,-.52),(.26,-.66),(.68,-.50),(.86,-.18),(.78,.06),(.62,.10),(.62,-.10),(.44,-.24),(.14,-.18),(-.06,.10),(-.02,.46),(.26,.74),(.70,.86),(1.1,.92),(1.1,1.2),(-1.1,1.2)]
    s.obj(A(smooth(B)),SEAM,w=.34,k=1.15,glow=glow,gc='#2ac8b8',env=.7)
    for i,(o,w) in enumerate(((.0,.05),(.13,.035),(.26,.03),(.39,.022))):P=[(-.98+o*.9,.80),(-.74+o*.8,.22+o*.1),(-.40+o*.62,-.20+o*.32),(.02+o*.34,-.40+o*.42),(.36+o*.1,-.40+o*.5)];s.flat(A(taper(P,w,w*.3,50)),'#c8fff4',1.,.55)
    g=np.random.default_rng(seed)
    for t in np.linspace(0,1,20):
        P=_cr([(-.72,-.12),(-.26,-.56),(.26,-.70),(.70,-.54),(.90,-.18),(.80,.08),(.62,.10)],60);p=P[int(t*59)];r=.055+.075*sin(t*PI)**.5*(.6+.5*g.random());s.obj(A(circ(p[0]+g.uniform(-.03,.03),p[1]+g.uniform(-.03,.03),r)),FOA,w=.07,k=1.1,sh=.25,glow=.2,gc='#c8fff4')
    for i in range(12):s.obj(A(circ(.2+g.uniform(-.5,.9),-.80-g.random()*.30,.016+.024*g.random())),FOA,w=.02,k=1.2,sh=.1)
def tentf(s,P,w,glow=.4,side=1):
    s.obj(taper(P,w,w*.12,80),OCT,w=w*.36,k=1.25,glow=glow,gc='#a8466a',env=.8);D=np.array(_cr(P,80));t=np.gradient(D,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)
    N=np.stack([-t[:,1],t[:,0]],1)*side
    for j in range(13):u=.06+.86*j/12;i=int(u*79);r=w*(1-.88*u)*.17;o=D[i]+N[i]*w*(1-.88*u)*.30;s.obj(circ(o[0],o[1],max(.008,r)),['#4a1a24','#a85a64','#f0b0b0','#ffe0dc','#fff','#fff'],w=.03,k=1.2,sh=.4)
@ic('brannoc_b',*Y1)
def _(s):
    s.bg((0,0),rays=.6);s.slash(0,.05,1.04,-2.9,-.2,.34,c0='#ffffff',c1='#2ac8b8',c2='#02242c',k=1.2,seed=3,back=.7);ancf(s,.02,.04,PI/4+PI,.88);s.star(-.60,.62,.5,'#fff',1.5,.2);s.sparks(28,0,0,1.05,'#b0fff0',1.6)
@ic('brannoc_q',*Y1)
def _(s):
    s.bg((0,.3),rays=.8)
    for i,R in enumerate((.98,.74)):s.slash(0,.66,R,i*1.2,i*1.2+4.2,.13,ell=.32,c0='#ffffff',c1='#2ac8b8',c2='#02242c',k=.9,seed=i,back=.6)
    chainf(s,[(1.02,-1.0),(.62,-.92),(.28,-.80),(.02,-.74)],1.,8,.3);ancf(s,0,-.02,0,.84,.9);s.fire([(-.5,.86),(0,.70),(.5,.86)],.2,.0,1) if 0 else None;s.star(-.30,-.50,.4,'#fff',1.3,.2);s.sparks(28,0,.3,1.05,'#b0fff0',1.6)
@ic('brannoc_e',*Y1)
def _(s):
    s.bg((.2,-.2),rays=.7);wavef(s,0,.04,.92,1,4,.9);s.star(.36,-.72,.5,'#fff',1.4,.2);s.sparks(26,0,0,1.05,'#d0fff8',1.6,dirf=0) if 0 else s.sparks(26,0,0,1.05,'#d0fff8',1.6)
@ic('brannoc_r',*Y1)
def _(s):
    s.bg((0,.0),rays=.6);s.glow(0,.05,.3,'#021014',.0)
    for i in range(7):R=.98-.125*i;s.slash(0,.08,R,i*.95,i*.95+4.6,.19-.012*i,ell=.72,c0='#ffffff',c1='#2ac8b8',c2='#02242c',k=1.1-.03*i,seed=i+2,back=.9)
    s.obj(smooth([(cos(i/14*TAU)*.17,.10+sin(i/14*TAU)*.12) for i in range(14)]),['#000','#010608','#04141a','#0c3038','#2ac8b8','#fff'],w=.08,k=.8,sh=.0)
    # mảnh tàu đắm
    A=lambda f:T(f,.42,-.40,.55,.50);s.obj(A(smooth([(-.62,-.06),(.58,-.12),(.44,.22),(.10,.34),(-.36,.28)])),['#140a04','#3c2210','#7a4a22','#b8804a','#ffd8a0','#fff'],w=.12,k=1.2);s.obj(A(rrect(-.035,-.72,.07,.68,.02)),['#140a04','#3c2210','#7a4a22','#b8804a','#ffd8a0','#fff'],w=.03);s.obj(A(smooth([(.05,-.68),(.46,-.46),(.40,-.14),(.05,-.12)])),SUT,w=.07,k=1.1)
    s.star(-.52,-.40,.4,'#fff',1.2,.2);s.sparks(28,0,0,1.05,'#d0fff8',1.6)
@ic('brannoc_u',*Y1)
def _(s):
    s.bg((0,-.1),rays=1.2)
    for P,w,sd in(([(-.62,1.05),(-.86,.40),(-.80,-.30),(-.42,-.78),(-.10,-.62),(-.22,-.40)],.33,1),([(.62,1.05),(.90,.38),(.80,-.36),(.38,-.86),(.06,-.76),(.12,-.52)],.33,-1),([(-.22,1.05),(-.40,.52),(-.20,.05),(-.36,-.24),(-.54,-.10)],.24,-1),([(.26,1.05),(.42,.50),(.22,.02),(.40,-.28),(.56,-.12)],.24,1)):tentf(s,P,w,.5,sd)
    ancf(s,0,.02,0,.44,1.);wavef(s,.05,.66,.62,1,8,.6);s.star(0,-.42,.6,'#fff',1.4,.0);s.sparks(34,0,0,1.1,'#b0fff0',1.7)
