from ic12 import *
E1=('#a24bff','#e2b8ff');VF=('#fff0ff','#d88aff','#8a2cff','#1c0450');OBS=['#05020c','#160a30','#3a1c78','#7a4ad8','#cdb0ff','#ffffff']
def pal_(h,w=0.):
    f=lambda a,b,x:ss(a,b,x)[...,None];c0,c1,c2,c3=[np.array(q,np.float32) for q in((.04,.0,.15),(.40,.05,1.),(.86,.44,1.),(1.6,1.45,1.7))];c=c0+(c1-c0)*f(.08,.5,h);c=c+(c2-c)*f(.45,.85,h);c=c+(c3-c)*f(.85,1.3,h);k0,k1=np.array((.45,.40,.80),np.float32),np.array((1.9,1.75,2.0),np.float32);k=k0+(k1-k0)*f(.1,.9,h);return c*(1-w)+k*w
def bh(s,x,y,sz,w=0.,ti=.26,ro=-.22,k=1.,seed=0,core=True,clip=None):
    """hố đen hoặc hố trắng: bóng tối, vòng sáng, đĩa bồi tụ nghiêng"""
    dx,dy=(X-x)/sz,(Y-y)/sz;c_,s_=cos(ro),sin(ro);px,py=dx*c_-dy*s_,-(dx*s_+dy*c_);r=np.hypot(px,py);an=np.arctan2(py,px);R=.24;C=np.zeros((Hp,Wp,3),np.float32);A_=np.zeros((Hp,Wp),np.float32)
    lg=np.log(r+.05)*.42;sw=nz(an/TAU*3+lg+seed*.2,r*.5+lg*.3,1.5,21);hz=ss(1.,.30,r)*ss(R*.9,R*1.5,r)*(.10+.75*ss(.45,.8,sw));C+=pal_(.22+sw*.45,w)*hz[...,None];A_=np.maximum(A_,hz*.6)
    lr=(r-R*1.06)/(R*.62);le=ss(0.,.10,lr)*np.clip(1-lr,0,1)**1.5*(.7+.6*nz(an/TAU*4,r*2,1.4,22));C+=pal_(.45+le*.75,w)*(le*1.3)[...,None];A_=np.maximum(A_,le*.9);ph=np.exp(-((r-R*1.05)/.013)**2);C+=pal_(np.full_like(r,1.25),w)*(ph*1.6)[...,None];A_=np.maximum(A_,ph)
    if core:co=ss(R*1.05,R*.98,r)[...,None];C=C*(1-co)+(np.array([2.4,2.2,2.5],np.float32)*w)*co;A_=np.maximum(A_,co[...,0])
    qx,qy=px,py/ti;dr=np.hypot(qx,qy);da=np.arctan2(qy,qx);xx=(dr-R*1.32)/(1-R*1.32);fr=np.where(py<0,1.,ss(R,R*1.08,r));nn=nz(da/TAU*2+xx*.8+seed*.13,xx*1.3,1.5,23);bd=.60+.40*np.sin(xx*42+nn*8);di=ss(0.,.05,xx)*np.clip(1-xx,0,1)**1.2*(.35+1.1*nn)*bd*fr*(xx>0)*(xx<1);dp=.85+.6*np.cos(da-2.8);dc=pal_(.30+(1-xx)*.72+nn*.25,w)*(.9+dp*.9)[...,None];C=C*(1-np.clip(di,0,1)*.75)[...,None]+dc*(di*1.5)[...,None];A_=np.maximum(A_,np.clip(di*1.1,0,1));ed=ss(1.,.86,r);A_=A_*ed;C=C*ed[...,None]
    if clip is not None:A_=A_*clip;C=C*clip[...,None]
    s.im=s.im*(1-np.clip(A_,0,1))[...,None]+C*k;return s
@ic('erebus_b',*E1)
def _(s):
    s.bg((.3,-.3),rays=.7);s.fire([(.40,-.40),(-.25,.25),(-1.05,1.05)],.44,1.,3,VF,tur=.5,hot=.4);[s.ribbon([(-1.1+o,1.05+o),(-.4+o*.8,.4+o*.8),(.38+o*.4,-.38+o*.4)],.08,'#fff',s.c1,'#2a0a6a',.9,tp=(.85,.05),seed=int(o*10)+4) for o in(.26,-.26)];bh(s,.40,-.40,.86,0,.30,-.5,1.15);s.star(.40,-.40,.0,'#fff',0,.2);s.sparks(30,0,0,1.05,'#d8a8ff',1.8)
@ic('erebus_q',*E1)
def _(s):
    s.bg((0,0),rays=1.);s.slash(-.10,.10,1.02,-2.75,.50,.42,c0='#fff4ff',c1='#a24bff',c2='#14032e',k=1.15,seed=3);s.slash(-.06,.08,.74,-2.5,.25,.20,c0='#ffffff',c1='#e2b8ff',c2='#4a14a0',k=.9,seed=6);bh(s,-.10,.14,.52,0,.22,.0,1.);s.star(.62,-.46,.8,'#fff0ff',1.6,.2);s.sparks(38,0,0,1.1,'#d8a8ff',1.9)
@ic('erebus_e',*E1)
def _(s):
    # hai cửa hư không, vệt sao băng lao từ cửa này sang cửa kia
    s.bg((0,0),rays=1.1);bh(s,-.58,.52,.72,0,.62,-.75,1.05,2);bh(s,.56,-.54,.62,0,.62,-.75,1.0,5)
    s.fire([(-.50,.45),(-.26,.30),(.02,.02),(.30,-.26),(.48,-.46)],.24,1.15,4,VF,tur=.42,hot=.6)
    for i,(o,w) in enumerate(((.17,.035),(-.17,.035),(.30,.020),(-.30,.020))):s.ribbon([(-.50+o*.4,.46+o*.4),(-.02+o*.9,.02+o*.9),(.48+o*.35,-.46+o*.35)],w,c0='#fff',c1='#d8a8ff',c2='#2a0a6a',k=.95,seed=i+2,tp=(.5,.5))
    s.star(.14,-.12,.62,'#ffffff',1.5,-.5);s.sparks(40,0,0,1.05,'#e2c0ff',1.9)
@ic('erebus_r',*E1)
def _(s):
    s.bg((0,.2),rays=.9);s.obj(ring(0,.70,.80,.05,0,TAU,.26),OBS,w=.03,k=1.4,glow=1.3,gc='#a24bff');magic(s,0,.70,.86,6,2,'#c07bff',.8,.26)
    for x,w,k in((0,.34,1.2),(-.30,.10,.8),(.30,.10,.8)):s.ribbon([(x*.35,-1.05),(x*.8,-.2),(x,.70)],w,c0='#ffffff',c1='#a24bff',c2='#1a0446',k=k,seed=int(x*10)+3,tp=(.05,.12))
    bh(s,0,-.66,.92,0,.26,.0,1.1);[s.cryst(x,y,r,.40,.14,OBS,tip=.5,seed=i+2,glow=.6) for i,(x,y,r) in enumerate(((-.62,.72,-.7),(.62,.72,.7),(-.34,.84,-.35),(.36,.84,.35)))];s.star(0,.66,.7,'#ffffff',1.7,.2);s.sparks(38,0,.4,1.05,'#d8a8ff',1.9,dirf=-PI/2)
@ic('erebus_u',*E1)
def _(s):
    s.bg((0,0),rays=1.4);d=(X+Y*.55);m=ss(-.02,.02,d);bh(s,0,0,1.12,0,.28,-.35,1.1,1,clip=1-m);bh(s,0,0,1.12,1.,.28,-.35,1.0,1,clip=m);g=np.exp(-(d/.022)**2)*ss(1.15,.4,Rr);s.im+=np.array([1.2,.9,1.6],np.float32)*g[...,None];s.star(.0,.0,.5,'#ffffff',.6,-.5);s.sparks(44,0,0,1.1,'#efdcff',2.)
O2=('#ff3df2','#ffc870');LID=['#0a0216','#2a0a4a','#5a1a8a','#a04ad0','#f0b8ff','#ffffff']
@ic('ozrath_u',*O2)
def _(s):
    s.bg((0,0),rays=1.4);[eye(s,x,y,r,'#ff3df2',q,.62,0,'gold',None,.5) if 0 else None for x,y,r,q in()]
    s.im+=hx('#ff3df2')*(np.exp(-(Rr/.75)**2)*.5)[...,None];eye(s,0,.02,.86,'#ff3df2',0,.80,0,'gold',glow=1.4)
    for k in(-1,1):
        s.obj(T(smooth([(-1.02,.02),(-.60,k*.52),(0,k*.72),(.60,k*.52),(1.02,.02),(1.05,k*1.2),(0,k*1.5),(-1.05,k*1.2)]),0,0),LID,w=.18,k=1.15,glow=.6,gc='#ff3df2')
        for i in range(7):t=(i-3)/3;x=t*.80;y=k*(.70-.62*abs(t)**2.1);s.obj(taper([(x,y),(x+t*.06,y-k*.10),(x+t*.12,y-k*.27)],.075,.008,20),'gold',w=.03,k=1.5,glow=.8,gc='#ffb84a')
    s.star(0,.02,.8,'#ffe0ff',1.4,.2);s.sparks(40,0,0,1.1,'#ffb0f8',1.9)
