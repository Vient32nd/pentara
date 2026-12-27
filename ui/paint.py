# Bộ vẽ biểu tượng: hình khối 2.5D có ánh sáng + nét năng lượng, rồi lọc nét cọ
import numpy as np, cv2, cairocffi as cairo, ctypes, math
from functools import lru_cache
_k=ctypes.CDLL('/home/claude/ui/k.so');_fp=ctypes.POINTER(ctypes.c_float)
import os
S=int(os.environ.get('PS','384'));Wp=int(os.environ.get('PW',S));Hp=int(os.environ.get('PH',S))
PI=math.pi;TAU=2*PI
sin,cos=math.sin,math.cos
Yg,Xg=np.mgrid[0:Hp,0:Wp].astype(np.float32);X=(Xg+.5-Wp/2)/S*2;Y=(Yg+.5-Hp/2)/S*2;Rr=np.hypot(X,Y);An=np.arctan2(Y,X)
def hx(c):
    if not isinstance(c,str): return np.asarray(c,np.float32)
    c=c.lstrip('#');c=c if len(c)>3 else ''.join(x*2 for x in c);v=np.array([int(c[i:i+2],16) for i in(0,2,4)],np.float32)/255
    return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4).astype(np.float32)
def mix(a,b,t): return hx(a)*(1-t)+hx(b)*t
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def blur(m,s): 
    s=s*S/2
    if s>10:
        q=4;h=cv2.resize(m,(Wp//q,Hp//q),interpolation=cv2.INTER_AREA);h=cv2.GaussianBlur(h,(0,0),s/q);return cv2.resize(h,(Wp,Hp),interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(m,(0,0),max(s,.3))
@lru_cache(None)
def noise(beta=1.7,seed=1,n=512,aniso=1):
    r=np.random.default_rng(seed);fx=np.fft.rfftfreq(n)[None,:]*aniso;fy=np.fft.fftfreq(n)[:,None];f=np.hypot(fx,fy);f[0,0]=1
    a=np.fft.irfft2((r.normal(size=f.shape)+1j*r.normal(size=f.shape))/f**beta*(f<.35),s=(n,n));a-=a.mean();a/=a.std();return (np.clip(a/5+.5,0,1)).astype(np.float32)
def nz(x,y,beta=1.7,seed=1,aniso=1):
    n=noise(beta,seed,512,aniso);return cv2.remap(n,(x*512%512).astype(np.float32),(y*512%512).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def mk(fn,clip=None):
    sf=cairo.ImageSurface(cairo.FORMAT_A8,Wp,Hp);c=cairo.Context(sf);c.translate(Wp/2,Hp/2);c.scale(S/2,S/2);c.set_source_rgba(1,1,1,1);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);fn(c);sf.flush()
    a=np.frombuffer(sf.get_data(),np.uint8).reshape(Hp,sf.get_stride())[:,:Wp].astype(np.float32)/255;return a
# ---------- dải màu vật liệu: tối -> sáng
RAMP=dict(
 gold=['#170708','#552408','#b8701a','#f2b93e','#ffe88e','#fffdf0'],
 steel=['#070914','#1d2744','#4c6190','#92abd0','#d6e4f8','#ffffff'],
 dark=['#04040a','#0f1020','#262a48','#4b5586','#8f9ed0','#eef2ff'],
 silver=['#0c0d1c','#3a3f62','#7e88b2','#bcc6e4','#eef2ff','#ffffff'],
 stone=['#0a0a12','#2b2a36','#5a5866','#8f8c90','#c9c3b2','#fff8e4'],
 wood=['#0c0608','#2c1712','#5a341e','#8f5c30','#cc9a5c','#ffe9b8'],
 bone=['#140a14','#4a3040','#94747a','#d8bca4','#f7ead0','#ffffff'],
 white=['#1a1a3a','#5a5e94','#a2abd6','#dfe6fa','#ffffff','#ffffff'],
 red=['#100006','#4a0414','#a01022','#e8323a','#ff8a72','#ffeee0'],
 leather=['#0a0506','#2a1512','#55301f','#8a5634','#c48f60','#ffe2ba'],
 skin=['#2a0e16','#7a3a30','#c4785a','#eeb48c','#ffe0c0','#fff6ea'],
 leaf=['#04100a','#0f3418','#2c7a24','#74c23a','#d2f27a','#ffffe0'],
)
def ramp(c,dk=None,hi='#ffffff',deep=None):
    """dải màu từ một màu gốc"""
    c=hx(c);d=hx(dk) if dk is not None else c*np.array([.05,.03,.09],np.float32)
    return [d*.5+.0008,d+c*.05,c*.26,c*.82,c*.55+.45*hx(hi),hx(hi)]
def rampv(r,v):
    r=RAMP[r] if isinstance(r,str) and r in RAMP else r
    cs=np.array([hx(c) for c in r],np.float32);p=np.linspace(0,1,len(cs));v=np.clip(v,0,1).ravel()
    return np.stack([np.interp(v,p,cs[:,i]) for i in range(3)],-1).reshape(Hp,Wp,3).astype(np.float32)
nrm=lambda v:np.array(v,np.float32)/np.linalg.norm(v)
LK=nrm((-.55,-.72,.62));LR=nrm((.80,.25,.30));LF=nrm((.1,.95,.25))
class Ic:
    def __init__(s,c1,c2,seed=1):
        s.h1,s.h2=c1,c2;s.c1=hx(c1);s.c2=hx(c2);s.im=np.zeros((Hp,Wp,3),np.float32);s.al=np.zeros((Hp,Wp),np.float32);s.rng=np.random.default_rng(seed);s.seed=seed
    def rn(s,a=1.,b=None): return s.rng.uniform(0,a) if b is None else s.rng.uniform(a,b)
    # ---- nền
    def bg(s,f=(0,0),c=None,e=1.,rays=.5,swirl=1.,dark=None,r=.95):
        c=s.c1 if c is None else hx(c);d=hx(dark) if dark is not None else c*.03+hx('#05040f')
        dx,dy=X-f[0],Y-f[1];q=np.hypot(dx,dy);a=np.arctan2(dy,dx);sd=s.seed
        w=nz(X*.35+.1*sd,Y*.35,2.0,3)-.5;w2=nz(X*.35,Y*.35+.13*sd,2.0,4)-.5
        n=nz(q*.22-a/TAU+w*.5*swirl,a/TAU+q*.18*swirl+w2*.4,1.8,5+sd%5)
        b=np.exp(-(q/r)**2*1.7)*(.30+1.5*ss(.38,.78,n))
        s.im+=d[None,None]*1.0+c*(b*.24*e)[...,None]
        s.im+=(c*.6+.4*c.max())*((np.exp(-(q/(r*.55))**2*1.8)*ss(.5,.9,n))*.16*e)[...,None]
        if rays: s.rays(f,c,rays*.34)
        return s
    def rays(s,f,c,k=1.,n=1.,r=1.3,seed=0,p=2.2):
        dx,dy=X-f[0],Y-f[1];q=np.hypot(dx,dy);a=np.arctan2(dy,dx)/TAU
        v=nz(a*1.0*n+.37*seed+.11*s.seed,q*.03,1.05,7);v=ss(.52,.95,v)**p*3
        s.im+=hx(c)*(v*k*np.exp(-(q/r)**2)*ss(.02,.3,q))[...,None];return s
    def add(s,m,c,k=1.): s.im+=hx(c)*(m*k)[...,None];return s
    def dim(s,m,k=.6): s.im*=(1-np.clip(m,0,1)*k)[...,None];return s
    def glow(s,x,y,r,c,k=1.,ax=1.,rot=0.,p=1.):
        dx,dy=X-x,Y-y
        if rot or ax!=1: dx,dy=dx*cos(rot)+dy*sin(rot),(-dx*sin(rot)+dy*cos(rot))*ax
        q=np.hypot(dx,dy)/r;s.im+=hx(c)*(k*np.exp(-(q**2)*2.2)**p)[...,None];return s
    def star(s,x,y,r,c='#ffffff',k=2.,rot=0.,n=4,thin=.05):
        dx,dy=X-x,Y-y;v=0
        for i in range(n//2):
            a=rot+i*PI/(n/2);u=dx*cos(a)+dy*sin(a);w=-dx*sin(a)+dy*cos(a);rr=r*(1 if i==0 else .7);v=v+np.exp(-np.abs(u)/(rr*.28))*np.exp(-(w/(r*thin))**2)*ss(rr,0,np.abs(u))
        s.im+=hx(c)*(v*k)[...,None];s.glow(x,y,r*.35,c,k*.6);return s
    # ---- khối
    def height(s,m,w=None,prof='round',sm=1.1):
        b=(m>.5).astype(np.uint8);d=cv2.distanceTransform(b,cv2.DIST_L2,cv2.DIST_MASK_PRECISE).astype(np.float32)-.5+m*.5;d=np.maximum(d,0)
        w=max(d.max(),1) if w is None else w*S/2;t=np.clip(d/w,0,1)
        h=w*(np.sqrt(np.clip(1-(1-t)**2,0,1)) if prof=='round' else t if prof=='chisel' else t*t*(3-2*t))
        return cv2.GaussianBlur(h,(0,0),sm) if sm else h
    def obj(s,m,mat='gold',w=.12,prof='round',k=1.,bump=None,nzk=.10,env=.55,spec=.8,rim=1.,rc=None,sh=.6,so=(.035,.055),glow=0.,gc=None,ao=.7,lift=0.,tint=None,h=None,sm=1.1,a=1.,edge=.35,shine=48,ol=.75,tilt=.18,dome=0.):
        if not isinstance(m,np.ndarray): m=mk(m)
        h=s.height(m,w,prof,sm) if h is None else h;h=h+blur(m,.22)*dome*S*.16 if dome else h;H=h if bump is None else h+bump
        gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=3)/8
        nx,ny=-gx*k,-gy*k;l=1/np.sqrt(nx*nx+ny*ny+1);nx,ny,nZ=nx*l,ny*l,l
        df=np.clip(nx*LK[0]+ny*LK[1]+nZ*LK[2],0,1);rx,ry,rz=2*nZ*nx,2*nZ*ny,2*nZ*nZ-1
        up=-ry;ev=ss(-.25,.95,up)*.75+.9*np.exp(-((rx+.45)**2+(ry+.55)**2)/.10)-.28*np.exp(-(up-.02)**2/.012)*(np.abs(ry)+np.abs(rx)>.05)+.25*np.exp(-((rx-.6)**2+(ry-.5)**2)/.08)
        v=lift-.03+df*.60+ev*env*.50
        if tilt: v=v+s.tl(m)*tilt
        if nzk: v=v+(nz(X*.9+Y*.25,Y*.32-X*.1,1.35,11)-.5)*nzk*2.2+(nz(X*.5,Y*.5,1.9,12)-.5)*nzk*1.6
        if ao:
            c=blur(H,.05)-H;v=v*(1-np.clip(c/(S*.045),0,1)*ao)
        col=rampv(mat,v)
        if tint is not None: col=col*tint
        rc=s.c1*1.2+.12 if rc is None else hx(rc)
        fr=(1-nZ);rl=np.clip(nx*LR[0]+ny*LR[1]+nZ*LR[2],0,1)**1.2*np.clip(fr*2.4,0,1)
        col=col+rc*(rl*rim*1.5)[...,None]
        hv=nrm(LK+np.array((0,0,1),np.float32));sp=np.clip(nx*hv[0]+ny*hv[1]+nZ*hv[2],0,1)**shine;fl=(hv[2])**shine
        col=col+(np.clip(sp-fl*.9,0,1)*spec*1.6)[...,None]*(np.array([1,.97,.9],np.float32))
        if edge:
            e=np.clip(df-.72,0,1)*np.clip(fr*3,0,1);col=col+(e*edge*3)[...,None]*np.array([1,.96,.88],np.float32)
        if sh:
            M=np.float32([[1,0,so[0]*S/2],[0,1,so[1]*S/2]]);d=cv2.warpAffine(m,M,(Wp,Hp));s.im*=(1-sh*np.clip(blur(d,.035)*.75+blur(d,.10)*.45,0,1))[...,None]
        if glow: s.im+=(s.c1 if gc is None else hx(gc))*((blur(m,.07)*.55+blur(m,.22)*.5)*glow)[...,None]
        if ol: s.outl(m,ol*a)
        s.al=np.maximum(s.al,m*a);q=(m*a)[...,None];s.im=s.im*(1-q)+col*q;return s
    def tl(s,m):
        ys,xs=np.nonzero(m>.5)
        if len(xs)<4: return 0
        x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();r=max(x1-x0,y1-y0)*.5+2;return np.clip(-((Xg-(x0+x1)*.5)*.55+(Yg-(y0+y1)*.5)*.83)/r,-1.2,1.2)
    def outl(s,m,k=.75,w=.012):
        o=np.clip(blur(m,w)*2.4,0,1);s.im*=(1-k*o)[...,None]
    def flat(s,m,c,k=1.,a=1.):
        if not isinstance(m,np.ndarray): m=mk(m)
        s.al=np.maximum(s.al,m*a);q=(m*a)[...,None];s.im=s.im*(1-q)+hx(c)*k*q;return s
    def lines(s,fn,c,k=1.,g=.6,core=.35):
        m=mk(fn) if not isinstance(fn,np.ndarray) else fn;c=hx(c);s.im+=c*((m*k+blur(m,.025)*g*k*1.3+blur(m,.08)*g*k)[...,None])+(m*k*core)[...,None];return s
    def groove(s,fn,d=1.6,sm=.8): # rãnh khắc: trả về bản đồ độ cao âm
        m=mk(fn) if not isinstance(fn,np.ndarray) else fn;return -cv2.GaussianBlur(m,(0,0),sm)*d
    def facets(s,m,mat,n=26,k=.9,seed=0,edge=.5,**kw):
        """đá/tinh thể: ô Voronoi, mỗi ô một mặt phẳng"""
        if not isinstance(m,np.ndarray): m=mk(m)
        r=np.random.default_rng(s.seed*7+seed);ys,xs=np.nonzero(m>.5);i=r.integers(0,len(xs),n);px,py=xs[i].astype(np.float32),ys[i].astype(np.float32)
        d=np.stack([(Xg-a)**2*r.uniform(.6,1.6)+(Yg-b)**2*r.uniform(.6,1.6) for a,b in zip(px,py)]);o=np.argsort(d,0)[:2];c=o[0];d1=np.sqrt(np.take_along_axis(d,o[:1],0)[0]);d2=np.sqrt(np.take_along_axis(d,o[1:2],0)[0])
        cx,cy=px.mean(),py.mean();tx=(px-cx)/(S*.25)*k+r.normal(0,.35,n)*k;ty=(py-cy)/(S*.25)*k+r.normal(0,.35,n)*k
        H=-(tx[c]*(Xg-px[c])+ty[c]*(Yg-py[c]))*.9;h0=s.height(m,.09,'round')
        nx=tx[c];ny=ty[c];l=1/np.sqrt(nx*nx+ny*ny+1);nx,ny,nZ=nx*l,ny*l,l;nx=cv2.GaussianBlur(nx.astype(np.float32),(0,0),.7);ny=cv2.GaussianBlur(ny.astype(np.float32),(0,0),.7);nZ=cv2.GaussianBlur(nZ.astype(np.float32),(0,0),.7)
        gx=cv2.Sobel(h0,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h0,cv2.CV_32F,0,1,ksize=3)/8;nx=nx-gx*.8;ny=ny-gy*.8;l=1/np.sqrt(nx*nx+ny*ny+nZ*nZ);nx*=l;ny*=l;nZ*=l
        df=np.clip(nx*LK[0]+ny*LK[1]+nZ*LK[2],0,1);v=kw.get('lift',0)+.02+df*.95+(nz(X*.8,Y*.5,1.4,11)-.5)*kw.get('nzk',.12)*2
        e=ss(2.6,.4,d2-d1);col=rampv(mat,v);col=col*(1-.35*e*(df<.5))[...,None]+(e*edge*np.clip(df-.35,0,1)*1.4)[...,None]*(rampv(mat,np.full((Hp,Wp),.9,np.float32)))
        rl=np.clip(nx*LR[0]+ny*LR[1]+nZ*LR[2],0,1)**2;rc=hx(kw.get('rc',s.c1*1.1+.05));col=col+rc*(rl*kw.get('rim',.8)*np.clip((1-nZ)*2,0,1))[...,None]
        sh=kw.get('sh',.6)
        if sh:
            M=np.float32([[1,0,.035*S/2],[0,1,.055*S/2]]);q=cv2.warpAffine(m,M,(Wp,Hp));s.im*=(1-sh*np.clip(blur(q,.035)*.75+blur(q,.10)*.45,0,1))[...,None]
        g=kw.get('glow',0)
        if g: s.im+=hx(kw.get('gc',s.c1))*((blur(m,.07)*.55+blur(m,.22)*.5)*g)[...,None]
        s.outl(m,.75)
        s.al=np.maximum(s.al,m*kw.get('a',1));q=(m*kw.get('a',1))[...,None];s.im=s.im*(1-q)+col*q;return s
    def cryst(s,x,y,rot,L,w,mat=None,tip=.38,seed=0,glow=.3,inner=.8,rc=None,a=1.,skew=.18,ol=.7,gc=None,base=1.):
        mat=ramp(s.c1) if mat is None else mat;q=np.random.default_rng(s.seed*11+seed);k=q.uniform(-1,1)*skew*w;t=w*(1+tip);cs,sn=cos(rot),sin(rot)
        A=lambda p:(x+p[0]*cs-p[1]*sn,y+p[0]*sn+p[1]*cs);b=w*.5*base;h=w*.5
        F=[([(0+k*.3,-L),(-h,-L+t),(-h*.38+k,-L+t*1.12)],.80),([(0+k*.3,-L),(-h*.38+k,-L+t*1.12),(h*.42+k,-L+t*.98)],.97),([(0+k*.3,-L),(h*.42+k,-L+t*.98),(h,-L+t*.86)],.46),
           ([(-h,-L+t),(-h*.38+k,-L+t*1.12),(-b*.38+k,0),(-b,-.02)],.55),([(-h*.38+k,-L+t*1.12),(h*.42+k,-L+t*.98),(b*.42+k,0),(-b*.38+k,0)],.72),([(h*.42+k,-L+t*.98),(h,-L+t*.86),(b,-.02),(b*.42+k,0)],.26)]
        def P(p):
            def f(c):
                c.move_to(*A(p[0]))
                for z in p[1:]: c.line_to(*A(z))
                c.close_path();c.fill()
            return f
        M=mk(lambda c:[P(p)(c) for p,_ in F]);M=np.clip(M*1.02,0,1)
        if glow: s.im+=(s.c1 if gc is None else hx(gc))*((blur(M,.06)*.55+blur(M,.2)*.5)*glow)[...,None]
        s.outl(M,ol);v=np.zeros((Hp,Wp),np.float32);W=np.zeros((Hp,Wp),np.float32)
        for p,l in F: m=mk(P(p));v+=m*l;W+=m
        v=v/np.maximum(W,1e-3);cs2,sn2=cos(rot),sin(rot);lu=((X-x)*cs2+(Y-y)*sn2);lv=(-(X-x)*sn2+(Y-y)*cs2)/L
        v=v*(.62+.5*np.clip(-lv,0,1))+(nz(lu*1.3+seed*.3,lv*.35+seed*.7,1.3,51)-.5)*.55*inner+(nz(lu*.6+seed*.3+lv*.3,lv*.9,1.2,52)-.5)*.35*inner
        col=rampv(mat,v)
        def E(c):
            c.set_line_width(.008)
            for p,_ in F: c.move_to(*A(p[0]));[c.line_to(*A(z)) for z in p[1:]];c.close_path();c.stroke()
        e=mk(E);col=col+(e*(.35+.9*np.clip(-lv,0,1)))[...,None]*np.array(hx(mat[4]),np.float32)*.9
        s.al=np.maximum(s.al,M*a);g=(M*a)[...,None];s.im=s.im*(1-g)+col*g;return s
    # ---- năng lượng
    def uv(s,pts):
        P=(np.asarray(pts,np.float32)*.5*S+np.array([Wp/2,Hp/2],np.float32)).astype(np.float32).copy();U=np.empty((Hp,Wp),np.float32);Vv=np.empty((Hp,Wp),np.float32)
        _k.polydist(P.ctypes.data_as(_fp),len(P),Wp,Hp,U.ctypes.data_as(_fp),Vv.ctypes.data_as(_fp));return U,Vv/(S/2)
    def ribbon(s,pts,w=.12,c0='#ffffff',c1=None,c2=None,k=1.,tp=(.25,.35),st=.8,fu=1.6,fv=.35,side=0,seed=0,core=1.,soft=1.,erode=.35,back=0.):
        """nét năng lượng: side=0 đối xứng, ±1 mép ngoài sắc"""
        c1=s.c1 if c1 is None else hx(c1);c2=c1*.5 if c2 is None else hx(c2)
        U,Vv=s.uv(pts);tw=ss(0,tp[0],U)**.8*ss(1,1-tp[1],U)**.8 if tp[0]+tp[1]>0 else 1;W=np.maximum(w*tw,1e-4);a=Vv/W;n=nz(U*fu*.5+seed*.17,a*fv*.5+seed*.31,1.45,21,1);n2=nz(U*fu*.9+seed*.3,a*fv*.25,1.2,22)
        if side:
            a=a*side;t=np.clip((1-a)/2,0,1);body=ss(1.0,.93,a)*np.exp(-t*2.6)*ss(-1,-.55,a);cr=ss(1.0,.95,a)*np.exp(-t*13)
        else: body=np.exp(-(a*1.5)**2*soft);cr=np.exp(-(a*4.2)**2)
        body=body*(1-st+st*2.1*ss(.30,.78,n))*ss(0,erode,tw+(n2-.5)*erode*1.6) ;cr=cr*(1-.45*st+.9*st*ss(.35,.7,n))*ss(.02,.3,tw)
        if back: s.dim(np.clip(body*1.2,0,1),back)
        s.im+=c1*(body*k*1.5)[...,None]+c2*(blur(body,.05)*k*.8)[...,None]+hx(c0)*(cr*k*2.2*core)[...,None];return s
    def arc(s,x,y,r,a0,a1,w=.2,side=1,ell=1.,rot=0.,n=48,**kw):
        t=np.linspace(a0,a1,n);px=r*np.cos(t);py=r*np.sin(t)*ell;cs,sn=cos(rot),sin(rot);P=np.stack([x+px*cs-py*sn,y+px*sn+py*cs],-1);return s.ribbon(P,w,side=side*(1 if a1>a0 else -1)*-1,**kw)
    def slash(s,x,y,r,a0,a1,w=.35,ell=1.,rot=0.,c0='#ffffff',c1=None,c2=None,k=1.,seed=0,st=1.,flip=0,head=.7,back=.5):
        c1=s.c1 if c1 is None else hx(c1);c2=c1*.35 if c2 is None else hx(c2);dx,dy=X-x,Y-y;cs,sn=cos(rot),sin(rot);u,v=dx*cs+dy*sn,(-dx*sn+dy*cs)/ell;q=np.hypot(u,v)/r;a=(np.arctan2(v,u)-a0)%TAU;t=a/(a1-a0)
        if flip: t=1-t
        ok=(t>=0)&(t<=1);t=np.clip(t,0,1);W=w*np.clip(np.sin(PI*t**head),0,1)**.85+1e-4;e=(q-(1-W))/W;n=nz(t*.55+seed*.31,q*1.3+seed*.17,1.25,23);n2=nz(t*.25+seed*.11,q*3.2,1.1,24)
        tp=ss(0,.18,W/w)*ok;ed=np.exp(-np.clip(1-e,0,9)*4.2)*(e<=1)*tp;bd=np.clip(e,0,1)**1.35*(e<=1)*(1-st*.8+st*1.7*ss(.38,.72,n*.6+n2*.4))*tp;out=np.exp(-np.clip(e-1,0,9)*5.)*(e>1)*tp
        if back: s.dim(np.clip(bd*1.2+ed,0,1),back)
        s.im+=c1*((bd*1.25+out*.55)*k)[...,None]+c2*(blur(bd,.05)*k*.7)[...,None]+hx(c0)*((ed*2.4+bd**3*.9)*k)[...,None];return s
    def bolt(s,p0,p1,c=None,k=1.,j=.16,w=.022,br=4,seed=0,lv=6):
        r=np.random.default_rng(s.seed*13+seed);c=s.c1 if c is None else hx(c)
        def path(a,b,j,lv):
            P=[np.array(a,float),np.array(b,float)]
            for _ in range(lv):
                Q=[P[0]]
                for u,v in zip(P,P[1:]):
                    d=v-u;n=np.array([-d[1],d[0]]);Q+= [(u+v)/2+n*r.normal(0,j)+d*r.normal(0,.05),v]
                P=Q
            return P
        M=path(p0,p1,j,lv);B=[(M,1.)]
        for _ in range(br):
            i=int(r.uniform(.12,.8)*len(M));d=np.subtract(p1,p0)*r.uniform(.22,.5);an=r.choice([-1,1])*r.uniform(.4,1.0);d=(d[0]*cos(an)-d[1]*sin(an),d[0]*sin(an)+d[1]*cos(an));B.append((path(M[i],M[i]+np.array(d),j,lv-1),.5))
        def dr(q):
            def f(c_):
                for P,g in B:
                    N=len(P)
                    for i in range(N-1):
                        t=i/N;c_.set_line_width(max(.004,w*q*g*(1-.75*t if g<1 else 1-.35*t)));c_.move_to(*P[i]);c_.line_to(*P[i+1]);c_.stroke()
            return f
        a=mk(dr(1.));b=mk(dr(2.6));s.im+=c*((blur(b,.02)*1.6+blur(b,.07)*1.5+blur(b,.2)*1.2)*k)[...,None]+(a*k*3.2)[...,None]*(c*.25+.75);return s
    def sparks(s,n=26,x=0.,y=0.,r=.9,c=None,k=1.6,ln=(.004,.085),sz=(.005,.015),dirf='out',r0=.25,seed=0):
        q=np.random.default_rng(s.seed*31+seed);c=s.c1*.7+.3 if c is None else hx(c)
        def f(g):
            for _ in range(n):
                a=q.uniform(0,TAU);d=q.uniform(r0,1)**.8*r;px,py=x+cos(a)*d,y+sin(a)*d;b=a if dirf=='out' else dirf if not callable(dirf) else dirf(px,py);l=q.uniform(*ln);g.set_line_width(q.uniform(*sz));g.move_to(px,py);g.line_to(px+cos(b)*l,py+sin(b)*l);g.stroke()
        m=mk(f);s.im+=c*((m*k*1.6+blur(m,.02)*k*1.4+blur(m,.06)*k)[...,None])+(m*k*.7)[...,None];return s
    def smoke(s,m,c,k=1.,seed=0,sc=.5,hi=None,a=.85):
        """khói cuộn trong vùng mặt nạ"""
        n=nz(X*sc*.5+seed*.21,Y*sc*.5+seed*.37,1.75,31);n2=nz(X*sc*.5+seed*.21+.012,Y*sc*.5+seed*.37+.018,1.75,31);l=np.clip((n2-n)*9+.45,0,1);al=ss(.30,.62,n*.6+m*.62)*np.clip(m*1.6,0,1)*a
        c=hx(c);hi=c*2.5+.05 if hi is None else hx(hi);col=c*(.25+.9*(1-l))[...,None]*k+hi*(l**1.5*.75*k)[...,None];s.im=s.im*(1-al[...,None])+col*al[...,None];return s
    def fire(s,pts,w=.35,k=1.,seed=0,cols=('#fff6d0','#ffc23a','#ff5a12','#7a0a08'),tp=(.12,.75),tur=.5,hot=.0,a=1.):
        """lửa theo đường: đầu pts là gốc nóng, cuối là ngọn"""
        w1=(nz(X*.42+seed*.31,Y*.42+seed*.17,1.65,41)-.5)*tur;w2=(nz(X*.42+seed*.13,Y*.42+seed*.27,1.65,42)-.5)*tur
        U,Vv=s.uv(pts);dx=cv2.remap(U,(Xg+w1*S*.55).astype(np.float32),(Yg+w2*S*.55).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);dv=cv2.remap(Vv,(Xg+w1*S*.55).astype(np.float32),(Yg+w2*S*.55).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        W=w*(ss(0,tp[0],dx)*.35+.65)*(1-ss(1-tp[1],1,dx)*.92);q=np.abs(dv)/np.maximum(W,1e-3);n=nz(dx*.55+seed*.4,dv*1.1+seed*.2,1.35,43)
        v=np.clip(1-q,0,1)*(1.25-.75*dx)+(n-.5)*1.1*(.35+dx*.8);v=v*ss(1.06,.86,dx)*ss(1.12,.72,q)+hot*np.exp(-(q*1.5)**2)*(1-dx)
        cs=[hx(c) for c in cols];r=[np.zeros(3,np.float32),cs[3]*.5,cs[3]*1.1,cs[2]*.95,cs[1]*1.15,cs[0]*1.7];p=[0,.10,.28,.56,.92,1.36];vv=np.clip(v,0,1).ravel();col=np.stack([np.interp(vv,p,[x[i] for x in r]) for i in range(3)],-1).reshape(Hp,Wp,3).astype(np.float32)
        al=ss(.10,.40,v)*a;s.im=s.im*(1-al[...,None]*.92)+col*k*a;s.im+=cs[2]*(blur(al,.12)*.25*k)[...,None];return s
    def out(s,n=192,paint=.7,ex=1.,vig=.75,sat=1.08,circ=False,sharp=.55):
        im=s.im*ex;im=im*(1-vig*ss(.62,1.22,Rr))[...,None]
        hi=np.clip(im-.85,0,6);b=np.stack([blur(hi[...,i],.02)*.35+blur(hi[...,i],.06)*.28+blur(hi[...,i],.18)*.22 for i in range(3)],-1);im=im+b
        im=np.maximum(im,0);t=(im*(2.51*im+.03))/(im*(2.43*im+.59)+.14);t=np.clip(t,0,1)
        g=np.where(t<=.0031308,t*12.92,1.055*np.power(np.maximum(t,1e-6),1/2.4)-.055).astype(np.float32)
        if paint:
            o=np.empty_like(g);gc=np.ascontiguousarray(g);_k.kuwa(gc.ctypes.data_as(_fp),Wp,Hp,5,o.ctypes.data_as(_fp),ctypes.c_float(4.));g=g*(1-paint)+o*paint
        l=g@np.array([.3,.59,.11],np.float32);g=l[...,None]+(g-l[...,None])*sat;g=g+(g-cv2.GaussianBlur(g,(0,0),2.2))*sharp
        g=np.clip(g,0,1);o=(g*255+.5).astype(np.uint8);o=cv2.resize(o,(n,n),interpolation=cv2.INTER_AREA);return o[...,::-1]

    def rgba(s,w=None,h=None,paint=.35,ex=1.,sat=1.05,sharp=.5,shadow=.0,glow=1.,keep=None):
        """xuất kèm alpha: vật thể đặc, phần phát sáng thành alpha cộng"""
        a=np.clip(s.al,0,1);im=np.maximum(s.im*ex,0);t=np.clip((im*(2.51*im+.03))/(im*(2.43*im+.59)+.14),0,1);g=np.where(t<=.0031308,t*12.92,1.055*np.power(np.maximum(t,1e-6),1/2.4)-.055).astype(np.float32)
        if paint:
            o=np.empty_like(g);gc=np.ascontiguousarray(g);_k.kuwa(gc.ctypes.data_as(_fp),Wp,Hp,4,o.ctypes.data_as(_fp),ctypes.c_float(4.));g=g*(1-paint)+o*paint
        l=g@np.array([.3,.59,.11],np.float32);g=l[...,None]+(g-l[...,None])*sat;g=np.clip(g+(g-cv2.GaussianBlur(g,(0,0),1.6))*sharp,0,1)
        L=np.clip(g.max(-1),0,1)*glow;A=a+(1-a)*L;P=np.where(A[...,None]>1e-4,(g*(a+(1-a)*glow)[...,None])/np.maximum(A,1e-4)[...,None],0);P=np.clip(P,0,1)
        if shadow: sh=np.clip(blur(a,.03)*shadow,0,1)*(1-A);A2=A+sh;P=P*(A/np.maximum(A2,1e-4))[...,None];A=A2
        if keep is not None: A=A*keep
        o=np.dstack([P[...,::-1]*A[...,None],A]);w=w or Wp;h=h or Hp;o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA) if (w,h)!=(Wp,Hp) else o;AA=np.maximum(o[...,3:],1e-4);o=np.dstack([o[...,:3]/AA,o[...,3]]);return (np.clip(o,0,1)*255+.5).astype(np.uint8)
