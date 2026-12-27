# Thư viện hoạ tiết cho biểu tượng chiêu
from paint import *
from shapes import *
def V2(a,l=1.): return np.array([cos(a)*l,sin(a)*l])
def at(p,rot,sc=1.): return lambda f:T(f,p[0],p[1],rot,sc)
# ---- đồ vật
def seal(s,x,y,r,mat='gold',n=5,k=2,mc=None,sq=1.,rot=0,gl=.5,lit=1.2):
    c=s.c1 if mc is None else mc
    ln=T(U(ring(0,0,.80,.05),ring(0,0,.62,.035),gram(n,k,.60,.055)),x,y,rot,r,1,sq)
    s.obj(T(circ(0,0,1),x,y,rot,r,1,sq),mat,w=r*.15,bump=s.groove(ln,2.4),glow=gl,k=1.15,dome=.5)
    s.lines(T(U(ring(0,0,.62,.022),gram(n,k,.60,.03)),x,y,rot,r,1,sq),c,lit,.8)
def sword(s,x,y,rot,sc=1.,L=1.5,w=.17,mat='silver',gmat='gold',hmat='dark',glow=.4,gc=None,kind=0,edge=None):
    """gốc lưỡi tại (x,y), mũi hướng lên trước khi xoay"""
    A=lambda f:T(f,x,y,rot,sc)
    if kind==1: B=poly([(-w*.42,0),(-w*.50,-L*.5),(-w*.20,-L*.86),(w*.42,-L),(w*.50,-L*.5),(w*.42,0)])  # katana
    elif kind==2: B=poly([(-w*.35,0),(-w*.62,-L*.30),(-w*.5,-L*.60),(0,-L),(w*.5,-L*.60),(w*.62,-L*.30),(w*.35,0)]) # dao găm lá
    else: B=blade(L,w,w*1.5)
    m=mk(A(B));bp=None
    if kind!=1: bp=s.groove(A(line([(0,-L*.06),(0,-L*.66)],w*.16)),1.6)
    s.obj(A(T(rrect(-w*.17,.02,w*.34,.36,w*.12),0,0)),hmat,w=w*.16,bump=s.groove(A(U(*[line([(-w*.2,.07+i*.06),(w*.2,.04+i*.06)],.018) for i in range(5)])),1.))
    s.obj(m,mat,w=None,prof='chisel',k=1.7,glow=glow,gc=gc,env=.85,bump=bp,nzk=.06)
    G=U(poly([(-w*1.5,.03),(-w*1.15,-.06),(-w*.3,-.03),(0,-.09),(w*.3,-.03),(w*1.15,-.06),(w*1.5,.03),(w*.3,.06),(-w*.3,.06)]),circ(0,.40,w*.36)) if kind!=1 else rrect(-w*.95,-.035,w*1.9,.07,.03)
    s.obj(A(G),gmat,w=.05,k=1.3);
    if kind!=1: s.obj(A(circ(0,-.005,w*.24)),ramp(s.c1),w=.05,sh=0)
def spear(s,x,y,rot,sc=1.,L=1.7,mat='gold',smat='dark',glow=.7,gc=None,hd=0,w=.34):
    A=lambda f:T(f,x,y,rot,sc);s.obj(A(rrect(-.034,-.05,.068,L,.03)),smat,w=.03,bump=s.groove(A(U(*[line([(-.05,.1+i*.22),(.05,.06+i*.22)],.02) for i in range(int(L/.22))])),.9))
    H=[poly([(0,-.92),(w*.30,-.60),(w*.52,-.34),(w*.26,-.16),(.045,0),(-.045,0),(-w*.26,-.16),(-w*.52,-.34),(-w*.30,-.60)]),poly([(0,-1.0),(.09,-.55),(.06,-.2),(.05,0),(-.05,0),(-.06,-.2),(-.09,-.55)])][hd]
    W=U(poly([(.05,-.04),(w*.95,-.40),(w*.80,-.10),(.13,.10)]),poly([(-.05,-.04),(-w*.95,-.40),(-w*.80,-.10),(-.13,.10)]))
    s.obj(A(W),mat,w=None,prof='chisel',k=1.6);s.obj(A(H),mat,w=None,prof='chisel',k=1.9,glow=glow,gc=gc,env=.85);s.obj(A(circ(0,.02,.075)),ramp(s.c1),w=.07,sh=0,spec=1.2)
def arrow(s,x,y,rot,sc=1.,L=1.5,mat=None,glow=.5,gc=None,fl='white',hw=.20):
    """mũi tên: đầu nhọn tại (x,y), thân kéo xuống dưới"""
    A=lambda f:T(f,x,y,rot,sc);mat=ramp(s.c1) if mat is None else mat
    s.obj(A(rrect(-.022,.2,.044,L-.2,.02)),'dark',w=.02);F=[];
    for sd in(-1,1): F.append(poly([(sd*.02,L-.46),(sd*.15,L-.30),(sd*.15,L+.02),(sd*.02,L-.12)]))
    s.obj(A(U(*F)),fl,w=.04,bump=s.groove(A(U(*[line([(sd*.02,L-.36+i*.06),(sd*.16,L-.24+i*.06)],.012) for sd in(-1,1) for i in range(5)])),1.2))
    s.obj(A(poly([(0,0),(hw*.62,.26),(hw,.44),(.05,.36),(-.05,.36),(-hw,.44),(-hw*.62,.26)])),mat,w=None,prof='chisel',k=1.9,glow=glow,gc=gc,env=.8)
def chain(s,p0,p1,n=7,sc=1.,mat='steel',sag=0.,rim=1.2,glow=0,start=0,gc=None):
    p0,p1=np.array(p0,float),np.array(p1,float);P=[p0+(p1-p0)*i/(n-1)+np.array([0,sag*4*(i/(n-1))*(1-i/(n-1))]) for i in range(n)];D=np.gradient(np.array(P),axis=0);l=np.hypot(*(p1-p0))/(n-1)
    for w in(1,0):
        for i in range(n):
            if (i+start)%2!=w: continue
            a=math.atan2(D[i][1],D[i][0])+PI/2
            if w: s.obj(T(linkside(l*1.15,.085*sc),*P[i],a),mat,w=.04*sc,rim=rim,nzk=.14)
            else: s.obj(T(link(l*1.62,.20*sc,.070*sc),*P[i],a),mat,w=.035*sc,rim=rim,env=.8,glow=glow,gc=gc,nzk=.14)
FACE=['#2a1a4a','#6a5a90','#b8a8cc','#f2e6da','#fffaf0','#ffffff']
def card(s,x,y,rot,sc,suit,ink,glow=.4,gc=None,face=None,sx=1.):
    q=lambda f:T(f,x,y,rot,sc,sx,1);s.obj(q(rrect(-.36,-.52,.72,1.04,.07)),FACE if face is None else face,w=.03,glow=glow,gc=gc,nzk=.05,spec=.3,env=.35,edge=.2)
    s.flat(q(cut(rrect(-.31,-.47,.62,.94,.05),rrect(-.285,-.445,.57,.89,.04))),'#b98a3a',.9);s.flat(q(suit(.27)),ink)
    for r in(0,PI): s.flat(q(T(T(suit(.075),-.225,-.36),0,0,r)),ink)
def cardback(s,x,y,rot,sc,glow=.4,sx=1.):
    q=lambda f:T(f,x,y,rot,sc,sx,1);s.obj(q(rrect(-.36,-.52,.72,1.04,.07)),ramp(s.c1,'#14042a'),w=.03,glow=glow,nzk=.08,bump=s.groove(q(U(ring(0,0,.25,.03),star(5,.22,.45))),1.6));s.flat(q(cut(rrect(-.31,-.47,.62,.94,.05),rrect(-.28,-.44,.56,.88,.04))),'#e0b050',.9);s.lines(q(gram(5,2,.20,.02)),'#ffd890',.8,.5)
def eye(s,x,y,r,ic=None,rot=0,open_=.60,slit=1,lid='dark',white=None,glow=.6,gz=(0,0),iris=.42):
    ic=s.c1 if ic is None else hx(ic);A=lambda f:T(f,x,y,rot,r);s.obj(A(eyeshape(1.,open_*1.12)),lid,w=.13*r,glow=glow,gc=ic,k=1.);In=mk(A(eyeshape(.86,open_*.88)))
    s.obj(In,white or ['#2a0838','#6a2a80','#b890c8','#f0dcf4','#ffffff','#ffffff'],w=.30*r,sh=0,rim=0,edge=0,spec=0,ao=0,env=.1,ol=.5);s.dim(In*ss(.35,-.9,(Y-y)/r/open_),.65)
    cx,cy=x+gz[0]*r,y+gz[1]*r;q=np.hypot(X-cx,Y-cy)/(iris*r);a=np.arctan2(Y-cy,X-cx);I=mk(circ(cx,cy,iris*r))*In;st=nz(a/TAU*2.0,q*.10,1.0,9);s.flat(I,ic*.02+.0005)
    s.im+=ic*(np.clip(1.25-q,0,1)*(.35+1.6*ss(.35,.8,st))*I*1.6)[...,None]+(ic*.4+.6)*(I*np.exp(-((q-.42)/.10)**2)*.7)[...,None];s.dim(I*ss(.78,1.02,q),.7)
    if slit: s.flat(mk(T(eyeshape(iris*.92*r,iris*.30*r),cx,cy,PI/2+rot))*In,'#04000a')
    else: s.flat(mk(circ(cx,cy,iris*.40*r))*In,'#04000a')
    s.glow(cx-iris*.35*r,cy-iris*.42*r,.10*r,'#ffffff',2.6);s.glow(cx+iris*.35*r,cy+iris*.35*r,.05*r,'#ffffff',1.1)
def orb(s,x,y,r,c=None,core='#ffffff',k=1.,seed=0,swirl=1.):
    c=s.c1 if c is None else hx(c);dx,dy=(X-x)/r,(Y-y)/r;q=np.hypot(dx,dy);m=ss(1.02,.97,q);z=np.sqrt(np.clip(1-q*q,0,1));w=nz(dx*.3+seed*.2,dy*.3,1.9,61)-.5;n=nz((dx/(z+.45))*.22+w*.6*swirl+seed*.37,(dy/(z+.45))*.22+w*.5,1.5,62)
    col=c*(.05+.55*ss(.35,.75,n)+.9*np.clip(1-z,0,1)**2.2)[...,None]*k+hx(core)*(ss(.60,.86,n)*z*.8*k)[...,None]+hx(core)*np.exp(-(q/.42)**2)[...,None]*.9*k
    s.im+=c*((np.exp(-np.clip(q-1,0,9)*5)*.75*(q>1))*k)[...,None];s.im=s.im*(1-m[...,None])+col*m[...,None];s.glow(x-r*.38,y-r*.45,r*.20,'#ffffff',1.0)
def tornado(s,x,y0,y1,w0,w1,c=None,n=8,seed=0,k=1.,lean=.12,dk=None):
    """lốc xoáy: các vòng elip chồng nhau, nửa sau tối, nửa trước sáng"""
    c=s.c1 if c is None else hx(c);dk=c*.22 if dk is None else hx(dk);q=np.random.default_rng(seed+s.seed);T_=[(i+.5)/n for i in range(n)]
    P=[(x+lean*sin(t*4.4+seed)*(1-t)*.9,y0+(y1-y0)*t**.92,w0+(w1-w0)*t**.72,t) for t in T_]
    body=mk(poly([(p[0]-p[2]*.98,p[1]) for p in P]+[(p[0]+p[2]*.98,p[1]) for p in P[::-1]]));s.im*=(1-.72*blur(body,.03))[...,None];s.im+=dk*(blur(body,.04)*.5)[...,None]
    for cx,cy,w,t in P: s.slash(cx,cy,w,PI*1.02,PI*1.98,.30,ell=.30,rot=.10,c0=c*.9,c1=c*.55,c2=dk,k=.7*k,seed=q.uniform(0,9),back=.15)
    t0=np.clip((Y-y0)/(y1-y0),0,1);w_=w0+(w1-w0)*t0**.72;u=np.clip((X-(x+lean*np.sin(t0*4.4+seed)*(1-t0)*.9))/w_,-1.2,1.2);z=np.sqrt(np.clip(1-u*u,0,1));Y2=Y-.30*w_*z;t=np.clip((Y2-y0)/(y1-y0),0,1);an=np.arcsin(np.clip(u,-1,1))/PI
    mk_=ss(1.03,.94,np.abs(u))*ss(y0-.01,y0+.03,Y2)*ss(y1+.03,y1-.03,Y2);n1=nz(an*.5+seed*.3+t*.5,t*1.7-an*.35,1.3,71);n2=nz(an*.22+seed*.1,t*3.4-an*.5,1.05,72);v=ss(.34,.74,n1*.6+n2*.4)
    s.dim(mk_,.55);s.im+=c*(mk_*(v*.85+.05)*(.35+.65*np.abs(u)**2.5+.35*(u<-.2))*k)[...,None]+(c*.3+.7)*(mk_*v**5*.9*k)[...,None]
    for cx,cy,w,t in P:
        r=.10+q.uniform(-.05,.05);s.slash(cx+q.uniform(-.02,.02),cy,w*q.uniform(.98,1.08),PI*.02+q.uniform(0,.25),PI*.98,.42,ell=.34,rot=r,c0='#fff',c1=c,c2=dk,k=1.05*k,seed=q.uniform(0,9),back=.55,head=q.uniform(.7,1.3))
    s.im+=c*(blur(body,.16)*.18*k)[...,None]
def clockf(s,x,y,r,mat='gold',face='dark',hh=-.9,mh=.7,gl=.5,lit=None,rom=1,hc='#fff2c8',rot=0):
    A=lambda f:T(f,x,y,rot,r);s.obj(A(circ(0,0,1)),mat,w=.10*r,glow=gl,bump=s.groove(A(ring(0,0,.90,.02)),1.2));s.obj(A(circ(0,0,.80)),face,w=.06*r,sh=.3,dome=.4)
    lit=s.c1 if lit is None else lit;tk=[]
    for i in range(12):
        a=i*TAU/12;p=V2(a);tk.append(line([tuple(p*.62),tuple(p*(.74))],.055 if i%3==0 else .03,False))
    s.lines(A(U(*tk)),lit,1.2,.9);s.lines(A(U(ring(0,0,.50,.014))),lit,.7,.5)
    for a,l,w in((hh,.44,.10),(mh,.62,.075)): s.obj(A(T(poly([(-w*.35,.10),(-w*.5,-l*.55),(0,-l),(w*.5,-l*.55),(w*.35,.10)]),0,0,a)),mat,w=None,prof='chisel',k=1.6,glow=.25,gc=lit)
    s.obj(A(circ(0,0,.07)),mat,w=.05*r)
def moon(s,x,y,r,rot=-.5,c=None,k=1.,mat=None,gl=.7,o=.42,q=.84):
    M=mk(crescent(r,o,q,x,y,rot));s.obj(M,mat or ramp(s.c1 if c is None else c),w=r*.28,k=1.1,glow=gl,gc=c,nzk=.2,dome=.3);return M
def rays_o(s,x,y,r0,r1,n,c,w=.08,k=1.,rot=0.):
    s.lines(U(*[poly([(x+cos(rot+i*TAU/n-w)*r0,y+sin(rot+i*TAU/n-w)*r0),(x+cos(rot+i*TAU/n)*(r1 if i%2==0 else r0+(r1-r0)*.6),y+sin(rot+i*TAU/n)*(r1 if i%2==0 else r0+(r1-r0)*.6)),(x+cos(rot+i*TAU/n+w)*r0,y+sin(rot+i*TAU/n+w)*r0)]) for i in range(n)]),c,k,.6)
def wing(s,x,y,sc,side=1,mat='white',n=8,sp=(.10,1.95),w=.24,glow=.25,gc=None,rot=0,layers=2):
    for L,k in((1.,0),(.62,1))[:layers]:
        for f,t in sorted(wingp(n,L,(sp[0]+.12*k,sp[1]),w*(1 if not k else .95)),key=lambda q:-q[1]):
            s.obj(T(f,x,y,rot*side,sc,side,1),mat,w=.07*sc,glow=glow if k==0 else 0,gc=gc,nzk=.05,sh=.45,bump=None,k=1.1)
def shardrock(s,x,y,r,seed,mat='stone',n=16,**k):
    q=np.random.default_rng(seed);p=[(x+cos(i*TAU/9)*r*q.uniform(.78,1.1),y+sin(i*TAU/9)*r*q.uniform(.74,1.08)) for i in range(9)];s.facets(poly(p),mat,n=n,seed=seed,k=1.3,edge=.9,nzk=.3,**k)
def flames(s,x,y,sc=1.,n=5,cols=('#fff6d0','#ffc23a','#ff5a12','#7a0a08'),spread=.5,h=1.,seed=0,k=1.):
    q=np.random.default_rng(seed+s.seed)
    for i in range(n):
        t=(i-(n-1)/2)/max(1,(n-1)/2);l=h*(1-.45*abs(t))*q.uniform(.85,1.1);s.fire([(x+t*spread*.7,y),(x+t*spread*.95+q.uniform(-.06,.06),y-l*.45),(x+t*spread*.8+q.uniform(-.1,.1),y-l)],.24*sc,k,seed+i,cols,tur=.4,hot=.3)
def halo(s,x,y,r,ry=.28,c='#ffe9a0',w=.05,k=1.4,rot=0):
    s.lines(ring(x,y,r,w,0,TAU,ry,rot),c,k,1.,.6)
def magic(s,x,y,r,n=5,k=2,c=None,a=.5,sq=1.,rot=0):
    s.lines(T(U(ring(0,0,1,.016),ring(0,0,.90,.010),gram(n,k,.88,.014),*[line([tuple(V2(i*TAU/24,.92)),tuple(V2(i*TAU/24,.98))],.012,False) for i in range(24)]),x,y,rot,r,1,sq),s.c1 if c is None else c,a,.6,.1)
