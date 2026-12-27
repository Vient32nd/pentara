# biểu tượng mười hai cung và cung thứ mười ba
from ic15 import *
import re as _re
_a=None
def _a(x,y,r,a0,a1,n=14):t=np.radians(np.linspace(a0,a1,n));return [(x+r*cos(k),y+r*sin(k)) for k in t]
GLY=eval([l for l in open('/home/claude/forge/heroes/q13.py') if l.startswith('GLY=')][0][4:])
ZC=['#ff5a2a','#5ad88a','#ffe05a','#a8ccff','#ffb030','#f4eca0','#ff9ab8','#ff3a6a','#9a8aff','#7ae8c8','#5ad0ff','#ff9ab4']
def seal_(i):
    def f(s,x,y,r,sc):
        A=at((x,y),0,sc);c=ZC[i];ob(s,A,circ(0,0,.86),'dark',.12*sc,gc=c,glow=.4);s.glow(x,y,.55*sc,c,.45);ob(s,A,ring(0,0,.86,.17),'gold',.08*sc,gc=c)
        g=U(*[line([(px*.52,-py*.52) for px,py in L],.13 if sc>.5 else .17,False) for L in GLY[i] if len(L)>1]);s.obj(A(g),['#fff']*2+ramp(c)[3:]+['#fff'],w=.05*sc,k=1.3,glow=1.5,gc=c,sh=.6)
    f.__name__='seal_';return f
def horn_(s,x,y,r,sc):
    A=at((x,y),r,sc)
    for m in(1,-1):
        t=np.linspace(0,1,34);an=-2.0+t*6.0;R=.62*(1-t*.72);P=[(m*(.46+R[i]*cos(an[i])*.86),-.02+R[i]*sin(an[i])) for i in range(34)]
        s.obj(A(taper(P,.40,.05,60)),IVO,w=.15*sc,k=1.35,glow=.5,gc='#ff7a2a')
    s.fire([(x,y+.5*sc),(x-.1*sc,y-.1*sc),(x+.1*sc,y-1.0*sc)],.42*sc,1.,3,tur=.4)
def hal_(s,x,y,r,sc):spear(s,x,y,r,sc,1.9,BRZ,'gold',.9,'#ff5a2a',0,.40)
def dax_(s,x,y,r,sc):
    A=at((x,y),r,sc);ob(s,A,rrect(-.06,-.70,.12,1.75,.04),WD_,.05*sc)
    for m in(1,-1):ob(s,A,smooth([(m*.06,-.60),(m*.42,-.92),(m*.86,-.86),(m*.98,-.40),(m*.86,.06),(m*.42,.12),(m*.06,-.20)]),'steel',.13*sc,gc='#5ad88a');s.lines(A(line([(m*.70,-.74),(m*.80,-.40),(m*.70,-.06)],.03)),'#a8ffc8',1.4,.6)
    s.obj(A(circ(0,-.40,.17)),ramp('#5ad88a'),w=.09*sc,k=1.3,glow=1.3,gc='#5ad88a')
def rock_(s,x,y,r,sc):s.cryst(x-sin(r)*.8*sc,y+cos(r)*.8*sc,r,1.6*sc,.62*sc,['#120e0a','#3a2e22','#6e5a44','#a89070','#e4d4b4','#fff'],tip=.5,seed=int(x*9)+5,glow=.8,gc='#5aff8a',rc='#5aff8a')
def twb_(s,x,y,r,sc):sword(s,x,y,r+.36,sc*1.0,1.5,.24,'steel','gold','dark',.8,'#ffe05a');sword(s,x,y,r-.36,sc*1.0,1.5,.24,ramp('#8a7aff'),'gold','dark',.8,'#8a7aff')
def twm1(s,x,y,r,sc,sad):
    A=at((x,y),r,sc);c='#8a7aff' if sad else '#ffd84a';M=ramp('#8a7aff') if sad else ['#4a2a04','#a87414','#ffd84a','#fff0a8','#fffcec','#fff'];F=smooth([(-.52,-.62),(0,-.72),(.52,-.62),(.58,-.05),(.36,.50),(0,.80),(-.36,.50),(-.58,-.05)])
    k=-1 if sad else 1;E=[T(eyeshape(.30,.19),m*.24,-.18,m*(.45 if sad else -.35)) for m in(1,-1)];Mo=line([(-.28,.26+.0*k),(-.12,.26+.14*k),(.12,.26+.14*k),(.28,.26)],.12);H=F
    for q in E+[Mo]:H=cut(H,q)
    ob(s,A,H,M,.17*sc,gc=c);[s.glow(*(np.array([x,y])+0),.3*sc,c,.3)]
def twm_(s,x,y,r,sc):twm1(s,x-.30*sc,y-.16*sc,-.28,sc*.84,1);twm1(s,x+.30*sc,y+.12*sc,.22,sc*.84,0)
def moon_(s,x,y,r,sc):
    A=at((x,y),r,sc);s.glow(x,y,.7*sc,'#a8ccff',.7);s.obj(A(cut(circ(0,0,.86),circ(.34,-.12,.70))),['#2a3a6a','#6a88c8','#b8d0ff','#e8f2ff','#ffffff','#ffffff'],w=.20*sc,k=1.3,glow=1.,gc='#a8ccff');s.star(x+.26*sc,y-.1*sc,.7*sc,'#fff',1.1,.2)
def claw_(s,x,y,r,sc):
    A=at((x,y),r,sc);M=['#4a1a2a','#a84a62','#ff9ab0','#ffd4dc','#fff4f4','#fff']
    ob(s,A,smooth([(-.10,.95),(-.52,.40),(-.62,-.20),(-.40,-.86),(-.16,-.98),(-.24,-.50),(-.06,-.12),(.10,-.42),(.34,-.80),(.44,-.30),(.34,.30),(.12,.95)]),M,.22*sc,gc='#a8ccff');[s.obj(A(circ(px,py,.05)),'white',w=.03*sc,k=1.3,glow=.4) for px,py in((-.36,.1),(-.30,.34),(-.40,-.16))]
def chak_(s,x,y,r,sc):
    A=at((x,y),r,sc);G=['#3a1804','#9a5210','#f0a828','#ffdc78','#fff8d8','#fff']
    for i in range(12):a=i/12*TAU;s.obj(A(T(poly([(-.13,0),(0,-.44 if i%2 else -.34),(.13,0)]),sin(a)*.56,-cos(a)*.56,a)),G,w=.06*sc,k=1.3,glow=.6,gc='#ffb030')
    ob(s,A,ring(0,0,.60,.18),G,.09*sc,gc='#ffb030');s.glow(x,y,.35*sc,'#ffcf60',.8);s.obj(A(circ(0,0,.20)),ramp('#ffb030'),w=.12*sc,k=1.4,glow=1.6,gc='#ffb030');[s.lines(A(line([(cos(a)*.2,sin(a)*.2),(cos(a)*.52,sin(a)*.52)],.04)),'#ffe8a0',1.1,.4) for a in np.arange(6)*PI/3]
def bal_(s,x,y,r,sc):
    A=at((x,y),r*.0,sc);ob(s,A,rrect(-.055,-.80,.11,1.60,.04),'gold',.05*sc);ob(s,A,smooth([(-.36,.92),(-.14,.72),(.14,.72),(.36,.92)]),'gold',.08*sc);ob(s,A,line([(-.80,-.46),(-.3,-.62),(0,-.64),(.3,-.70),(.80,-.62)],.10),'gold',.05*sc);s.obj(A(circ(0,-.84,.13)),ramp('#ff9ab8'),w=.08*sc,k=1.3,glow=1.3,gc='#ff9ab8')
    for m,yy,c in((-1,-.46,'#ff9ab8'),(1,-.62,'#5ae0d0')):
        s.lines(A(U(line([(m*.80,yy),(m*.80-.28,yy+.62)],.025,False),line([(m*.80,yy),(m*.80+.28,yy+.62)],.025,False))),'#ffe8b0',.9,.2);ob(s,A,smooth([(m*.80-.34,yy+.60),(m*.80+.34,yy+.60),(m*.80+.20,yy+.80),(m*.80-.20,yy+.80)]),'gold',.07*sc);s.obj(A(circ(m*.80,yy+.48,.15)),ramp(c),w=.09*sc,k=1.3,glow=1.6,gc=c)
def scor_(s,x,y,r,sc):
    A=at((x,y),r,sc);M=['#12040c','#3a1024','#7a2444','#c85a78','#ffc0d0','#fff'];P=[(-.30,.98),(-.52,.74),(-.64,.44),(-.66,.12),(-.58,-.20),(-.38,-.46),(-.10,-.60),(.20,-.58)]
    for i,(px,py) in enumerate(P):ob(s,A,circ(px,py,.27-.013*i),M,.12*sc,gc='#ff3a6a')
    ob(s,A,smooth([(.10,-.78),(.52,-.70),(.72,-.32),(.66,.10),(.46,.52),(.44,.06),(.30,-.22),(.06,-.38)]),['#3a0010','#a00a30','#ff3a6a','#ff9ab0','#fff','#fff'],.12*sc,gc='#ff1a4a',glow=1.1);s.drop(x+.52*sc,y+.66*sc,.10*sc,'#ff3a6a') if hasattr(s,'drop') else s.glow(x+.5*sc,y+.6*sc,.2*sc,'#ff3a6a',1.)
def stin_(s,x,y,r,sc):s.obj(at((x,y),r,sc)(taper([(.10,-1.05),(.04,-.5),(-.02,.1),(-.18,.7)],.0,.42,40)),['#1a0410','#5a0a28','#d02a58','#ff8aa4','#fff0f4','#fff'],w=.14*sc,k=1.35,glow=1.,gc='#ff1a4a')
def arr_(s,x,y,r,sc):
    A=at((x,y),r,sc);ob(s,A,rrect(-.04,-.60,.08,1.40,.02),'silver',.04*sc);ob(s,A,poly([(0,-1.12),(.24,-.52),(0,-.66),(-.24,-.52)]),['#1a0a5a','#4a34c0','#9a8aff','#d4ccff','#fff','#fff'],.09*sc,gc='#9a8aff',glow=1.2);[ob(s,A,poly([(m*.03,.44),(m*.26,.66),(m*.26,1.02),(m*.03,.84)]),['#4a1a04','#a8541a','#ffa85a','#ffd8b0','#fff','#fff'],.06*sc) for m in(1,-1)]
def bow_(s,x,y,r,sc):
    A=at((x,y),r,sc);P=[(-.95,.10),(-.72,-.36),(-.34,-.50),(0,-.40),(.34,-.50),(.72,-.36),(.95,.10)];s.lines(A(line([(-.93,.10),(0,.62),(.93,.10)],.025,False)),'#e0d8ff',1.4,.5);ob(s,A,line(P,.15),'gold',.08*sc,gc='#9a8aff');arr_(s,x,y,r,sc*.92)
def hour_(s,x,y,r,sc):
    A=at((x,y),r*.6,sc);s.obj(A(smooth([(-.42,-.72),(.42,-.72),(.34,-.30),(.05,0),(.34,.30),(.42,.72),(-.42,.72),(-.34,.30),(-.05,0),(-.34,-.30)])),['#04201c','#0c5048','#2a9a88','#8af0dc','#f0fffc','#fff'],w=.16*sc,k=1.3,glow=.8,gc='#7ae8c8')
    s.obj(A(poly([(-.30,.66),(.30,.66),(.12,.40),(0,.26),(-.12,.40)])),ramp('#ffd070'),w=.08*sc,k=1.3,glow=1.,gc='#ffd070',sh=.4);s.obj(A(poly([(-.22,-.40),(.22,-.40),(0,-.08)])),ramp('#ffd070'),w=.07*sc,k=1.3,glow=1.,gc='#ffd070',sh=.4);s.lines(A(line([(0,-.1),(0,.4)],.03)),'#ffe8a0',1.4,.4)
    [ob(s,A,rrect(-.56,yy,.112*10,.16,.05),'gold',.06*sc) for yy in(-.90,.74)];[ob(s,A,rrect(m*.50-.04,-.76,.08,1.52,.03),'gold',.04*sc) for m in(1,-1)]
def urn_(s,x,y,r,sc):
    A=at((x,y),r*.0-.55,sc);s.ribbon([(x+(-.52)*sc,y-.62*sc),(x-.98*sc,y-.20*sc),(x-.92*sc,y+.9*sc)],.34*sc,c0='#ffffff',c1='#5ad0ff',c2='#04304a',k=1.3,seed=3,tp=(.6,.3))
    M=['#0a1a3a','#1c4a7a','#4a9ac8','#a8e0ff','#f4fdff','#fff'];ob(s,A,smooth([(-.20,-.62),(.20,-.62),(.24,-.40),(.56,-.10),(.52,.34),(.22,.70),(-.22,.70),(-.52,.34),(-.56,-.10),(-.24,-.40)]),M,.26*sc,gc='#5ad0ff');ob(s,A,rrect(-.32,-.78,.64,.18,.07),'gold',.07*sc);ob(s,A,rrect(-.28,.66,.56,.15,.05),'gold',.06*sc);ob(s,A,rrect(-.55,-.02,1.10,.10,.03),'gold',.04*sc);[ob(s,A,line([(m*.24,-.62),(m*.62,-.60),(m*.68,-.28),(m*.52,-.10)],.085),'gold',.05*sc) for m in(1,-1)];s.star(x-.7*sc,y-.3*sc,.5*sc,'#fff',1.1,.2)
def koi_(s,x,y,r,sc):
    a=int(abs(x*10+y*7))%2;M=(['#5a0a1c','#c03a54','#ff9ab4','#ffd8e0','#fff','#fff'] if a else ['#04304a','#1a80a8','#8af0ff','#d8fcff','#fff','#fff']);A=at((x,y),r,sc);ob(s,A,smooth([(0,.42),(.40,.70),(.46,1.08),(.12,.86),(0,.72),(-.18,.90),(-.50,1.0),(-.36,.64)]),M,.10*sc,gc=M[2]);[ob(s,A,smooth([(m*.20,-.34),(m*.66,-.18),(m*.70,.16),(m*.24,.02)]),M,.08*sc,gc=M[2]) for m in(1,-1)]
    ob(s,A,smooth([(0,-1.02),(.24,-.76),(.32,-.30),(.20,.22),(.05,.62),(-.05,.62),(-.20,.22),(-.32,-.30),(-.24,-.76)]),'white',.22*sc,gc=M[2]);[s.obj(A(smooth(q)),M,w=.05*sc,k=1.25,glow=.4,sh=.3) for q in([(-.05,-.72),(.20,-.62),(.16,-.32),(-.08,-.36)],[(-.18,-.12),(.08,-.16),(.10,.14),(-.10,.20)])];[s.flat(A(circ(m*.15,-.76,.045)),'#1a0610') for m in(1,-1)]
FW2=feat_('white','#f4eca0') if callable(feat_) else None
def fea_(s,x,y,r,sc):FW2(s,x,y,r,sc)
def gsw_(s,x,y,r,sc):
    # trượng hỗn thiên: cán vàng, quả cầu nhiều vành
    A=at((x,y),r,sc);ob(s,A,rrect(-.055,-.10,.11,1.25,.04),'gold',.05*sc,gc='#5ae8d8');ob(s,A,poly([(0,-1.18),(.09,-.86),(0,-.78),(-.09,-.86)]),'gold',.04*sc);ob(s,A,ring(0,-.42,.42,.10),'gold',.06*sc,gc='#5ae8d8')
    ob(s,A,T(ring(0,0,.36,.07,0,TAU,.36),0,-.42,.7),'gold',.035*sc);ob(s,A,T(ring(0,0,.36,.07,0,TAU,.36),0,-.42,-.7),['#04201c','#0c6a60','#3ad8c8','#b0fff4','#fff','#fff'],.035*sc,glow=1.);s.obj(A(circ(0,-.42,.15)),ramp('#3af0e0'),w=.10*sc,k=1.4,glow=1.5,gc='#3af0e0')
R0={'seal_','horn_','chak_','moon_','claw_','twm_','bal_','urn_','whea_','koi_','fea_','hour_','scor_'}
Z=dict(rowan=(proj,hal_,proj,horn_,dshI,horn_,orbi,0,fall,hal_),bastian=(swp,dax_,rise,rock_,dshI,dax_,cag,rock_,fall,dax_),juno=(swp,twb_,proj,twm_,dshI,twm_,swp,twb_,orbi,2),nerissa=(proj,moon_,fall,claw_,dshI,claw_,swp,moon_,orbi,3),
 regina=(proj,chak_,swp,chak_,dshI,lion_,cag,chak_,fall,chak_),vesta=(proj,whea_,rise,whea_,dshI,fea_,fall,fea_,orbi,5),edmund=(proj,seal_(6),fall,bal_,dshI,seal_(6),swp,bal_,orbi,6),ravenna=(proj,stin_,swp,scor_,dshI,stin_,cag,stin_,fall,scor_),
 archer=(proj,arr_,fanq,arr_,dshI,bow_,rise,arr_,fall,bow_),silvan=(proj,hour_,rise,rock_,dshI,hour_,fall,hour_,orbi,9),lorelei=(proj,urn_,swp,urn_,dshI,urn_,fall,urn_,orbi,10),marisol=(proj,koi_,swp,koi_,dshI,koi_,cag,koi_,orbi,11))
OB=dict(rowan=horn_,juno=twm_,nerissa=claw_,vesta=whea_,edmund=bal_,silvan=hour_,lorelei=urn_,marisol=koi_)
for hi,(h,v) in enumerate(Z.items()):
    c=ZC[hi]
    for k,(fr,o) in zip(('b','q','e','r','u'),zip(v[0::2],v[1::2])):
        def go(s,fr=fr,o=o,c=c,h=h):
            nm=fr.__name__
            if nm=='orbi':
                hb=OB[h];orbi(s,lambda s,x,y,r,q:hb(s,x,y,(r if hb is koi_ else 0),q),c,.30 if o!=0 else .27,n=6,mid=seal_(o),msc=.60,R=.80);return
            sc=dict(proj=.74,fanq=.52,rise=.70,fall=.80,dshI=.66,swp=.70,cag=.52)[nm];r0=getattr(o,'__name__','') in R0;kw={}
            if r0:
                if nm in('proj','dshI','swp'):kw['rot']=0. if o is not koi_ else .9
                if nm=='fall':kw['inv']=0
            if o is bow_:kw['inv' if nm=='fall' else 'rot']=PI if nm=='fall' else PI/2
            fr(s,o,c,sc,**kw)
        ic(f'{h}_{k}',c,'#ffffff')(go)
AC='#7fb4ff'
def whe(s,R=.78,sc=.20,off=0):[seal_(i)(s,sin(i/12*TAU+off)*R,-cos(i/12*TAU+off)*R,0,sc) for i in range(12)]
@ic('auren_b',AC,'#ffe0a0')
def _(s):proj(s,gsw_,AC,.86);[seal_(i)(s,x,y,0,.22) for i,x,y in((4,-.70,-.55),(8,.72,.62),(10,-.20,.80))]
@ic('auren_q',AC,'#ffe0a0')
def _(s):
    s.bg((.2,-.2),rays=1.1);s.ribbon([(-1.0,.95),(-.2,.75),(.1,.0),(.62,-.55)],.40,c0='#fff',c1=AC,c2='#1a1a5a',k=1.,seed=2,tp=(.8,.2));[seal_(i)(s,x,y,0,k) for i,x,y,k in((11,-.82,.80,.20),(9,-.44,.74,.24),(6,-.08,.50,.29),(2,.08,.10,.34),(4,.42,-.40,.52))];s.sparks(36,0,0,1.05,AC,1.8,dirf=2.35)
@ic('auren_e',AC,'#ffe0a0')
def _(s):dshI(s,seal_(8),AC,.62,rot=0)
@ic('auren_r',AC,'#ffe0a0')
def _(s):s.bg((0,0),rays=1.4);s.lines(ring(0,0,.60,.03),AC,1.5,.9);[s.lines(line([(sin(i/12*TAU)*.7,-cos(i/12*TAU)*.7),(0,0)],.03,False),ZC[i],1.2,.5) for i in range(12)];whe(s);s.star(0,0,1.2,'#fff',2.,.1);s.sparks(30,0,0,1.,AC,1.7)
@ic('auren_u',AC,'#ffe0a0')
def _(s):s.bg((0,.4),rays=2.2);whe(s,.82,.17,.13);s.ribbon([(0,-1.15),(0,0),(0,1.0)],.62,c0='#fff',c1=AC,c2='#1a1a5a',k=1.1,seed=1,tp=(.3,.3));gsw_(s,0,-.02,PI,.98);s.star(0,.80,1.4,'#fff',2.,.05,4,.06);s.sparks(46,0,.4,1.1,'#ffe8c0',2.)
@ic('auren_x5',AC,'#ffe0a0')
def _(s):
    s.bg((0,0),rays=1.6);magic(s,0,0,1.02,12,5,AC,.9);whe(s,.84,.15);ob(s,at((0,0),0,1.),ring(0,0,.56,.13),'gold',.06,gc=AC);s.obj(circ(0,0,.48),'dark',w=.1,k=1.3,glow=.6,gc=AC);s.star(0,0,1.1,'#ffffff',2.2,0,4,.09);s.star(0,0,.8,'#ffe0a0',1.6,PI/4,4,.07);s.sparks(36,0,0,1.05,'#fff0d0',1.8)
