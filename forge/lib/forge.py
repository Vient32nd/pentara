"""Xưởng rèn: mảnh giáp, viền, hoa văn, ngọc, gai, vải, tóc. Mọi thứ là tam giác trong hệ game."""
from human import *
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d,map_coordinates
from mathutils import Vector
from mathutils.bvhtree import BVHTree
R0=np.random.default_rng(7)
D2=math.pi/180
A=lambda *a:np.array(a,float)
def smooth(a,b,x):
    t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def lerp(a,b,t):return a+(b-a)*t
class Part:
    __slots__=('lk','v','t','m','uv','w','sway','tone','name','mo')
    def __init__(s,v,t,m,uv=None,w=None,sway=None,tone=None,name=''):
        s.v=np.asarray(v,float);s.t=np.asarray(t,int).reshape(-1,3);n=len(s.v);s.m=np.array([m]*len(s.t),object) if isinstance(m,str) else np.asarray(m,object)
        s.uv=np.zeros((n,2)) if uv is None else np.asarray(uv,float);s.w=w;s.sway=np.zeros(n) if sway is None else np.asarray(sway,float)*np.ones(n);s.tone=np.ones(n) if tone is None else np.asarray(tone,float)*np.ones(n);s.name=name;s.mo=None
    def copy(s):return Part(s.v.copy(),s.t.copy(),s.m.copy(),s.uv.copy(),None if s.w is None else (s.w if isinstance(s.w,(str,dict)) else s.w.copy()),s.sway.copy(),s.tone.copy(),s.name)
SW=[JN.index(n.replace('L','#').replace('R','L').replace('#','R')) if n[-1] in 'LR' else i for i,n in enumerate(JN)]
def mirror(p,**k):
    q=p.copy();q.v=q.v*[-1,1,1];q.t=q.t[:,::-1]
    if isinstance(q.w,str):q.w=q.w.replace('L','#').replace('R','L').replace('#','R')
    elif isinstance(q.w,dict):q.w={(a.replace('L','#').replace('R','L').replace('#','R') if a[-1] in 'LR' else a):b for a,b in q.w.items()}
    elif q.w is not None:q.w=q.w[:,SW]
    return q
def both(ps):
    ps=ps if isinstance(ps,list) else [ps];return ps+[mirror(p) for p in ps]
def setw(ps,w):
    for p in (ps if isinstance(ps,list) else [ps]):p.w=w
    return ps
def xf(ps,M=None,t=(0,0,0),s=1):
    for p in (ps if isinstance(ps,list) else [ps]):
        v=p.v*s
        if M is not None:v=v@np.asarray(M).T
        p.v=v+np.asarray(t)
        if M is not None and np.linalg.det(M)<0:p.t=p.t[:,::-1]
    return ps
# ---------------------------------------------------------------- đường cong
def cr(pts,n=24,closed=False,sharp=()):
    """Catmull-Rom centripetal; sharp: chỉ số điểm góc nhọn"""
    P=np.asarray(pts,float)
    if sharp:
        idx=[0]+[i for i in sharp if 0<i<len(P)-1]+[len(P)-1];out=[];L=[np.linalg.norm(np.diff(P[a:b+1],axis=0),axis=1).sum() for a,b in zip(idx[:-1],idx[1:])];S=sum(L)
        for (a,b),l in zip(zip(idx[:-1],idx[1:]),L):
            q=cr(P[a:b+1],max(3,int(round(n*l/S))+1));out.append(q[:-1] if b!=idx[-1] else q)
        return np.concatenate(out)
    if len(P)==2:return P[0]+(P[1]-P[0])*np.linspace(0,1,n)[:,None]
    if closed:P=np.vstack([P[-1],P,P[0],P[1]])
    else:P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]])
    k=len(P)-3;d=np.maximum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.5,1e-5);T=np.concatenate([[0],np.cumsum(d)]);ts=np.linspace(T[1],T[-2],n+(1 if closed else 0))
    if closed:ts=ts[:-1]
    i=np.clip(np.searchsorted(T,ts,side='right')-1,1,k);t=ts[:,None];g=lambda o:T[i+o][:,None];p=lambda o:P[i+o]
    a1=(g(0)-t)/(g(0)-g(-1))*p(-1)+(t-g(-1))/(g(0)-g(-1))*p(0);a2=(g(1)-t)/(g(1)-g(0))*p(0)+(t-g(0))/(g(1)-g(0))*p(1);a3=(g(2)-t)/(g(2)-g(1))*p(1)+(t-g(1))/(g(2)-g(1))*p(2)
    b1=(g(1)-t)/(g(1)-g(-1))*a1+(t-g(-1))/(g(1)-g(-1))*a2;b2_=(g(2)-t)/(g(2)-g(0))*a2+(t-g(0))/(g(2)-g(0))*a3;return (g(1)-t)/(g(1)-g(0))*b1+(t-g(0))/(g(1)-g(0))*b2_
class Curve:
    """đường cong tham số 0..1, có thể có góc nhọn"""
    def __init__(s,pts,sharp=(),n=200):
        s.p=cr(pts,n,sharp=tuple(sharp));P=np.asarray(pts,float);s.k=[]
        if len(P)>2:
            c=cKDTree(s.p)
            for i in sharp:s.k.append(c.query(P[i])[1]/(len(s.p)-1))
    def __call__(s,u):
        u=np.clip(np.asarray(u,float),0,1)*(len(s.p)-1);i=np.minimum(u.astype(int),len(s.p)-2);f=(u-i)[...,None];return s.p[i]*(1-f)+s.p[i+1]*f
def coons(top,bot,mid=None):
    """mặt nối 2-3 đường cong ngang"""
    if mid is None:return lambda u,v:top(u)*(1-v[...,None])+bot(u)*v[...,None]
    def f(u,v):
        v=v[...,None];a,b,c=top(u),mid(u),bot(u);return a*(1-v)*(1-2*v)+b*4*v*(1-v)+c*v*(2*v-1)
    return f
def loft(cs):
    """mặt trơn qua nhiều đường cong (u dọc theo đường, v qua các đường)"""
    cs=list(cs);K=len(cs)
    def f(u,v):
        v=np.clip(v,0,1)*(K-1);i=np.minimum(v.astype(int),K-2);t=(v-i)[...,None];C=np.stack([c(u) for c in cs]);sh=np.indices(u.shape)
        g=lambda o:C[(np.clip(i+o,0,K-1),*sh)]
        p0,p1,p2,p3=g(-1),g(0),g(1),g(2);p0=np.where((i==0)[...,None],2*p1-p2,p0);p3=np.where((i==K-2)[...,None],2*p2-p1,p3)
        return .5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3)
    return f
# ---------------------------------------------------------------- tấm giáp / vải có viền
PROF=[(0,-.9),(.10,.35),(.30,.95),(.70,1.0),(.90,.45),(1.0,-.35)]
PROF_HI,PROF_LO=PROF,[(0,-.9),(.16,.8),(.84,.95),(1.0,-.35)]
PT_HI,PT_LO=[.62,.9,1.1,1.12,.85,.34,.34,.8],[.66,1.08,1.1,.36,.36,.8]
LOD=1.
def setlod(x):
    global LOD,PROF
    LOD=x;PROF=PROF_HI if x>=1 else PROF_LO
def Q(n,lo=2):return max(lo,int(round(n*LOD)))
def plate(fn,mat='metal',trim='gold',tw=.009,ht=.0035,th=.006,gap=.004,gd=.0016,nu=14,nv=10,bulge=0,crease=(),hfn=None,out=None,ku=(),kv=(),back=False,backmat=None,sides='tblr',w=None,sway=0,tone=None,name='',uvs=(1,1),fine=False,wall=True):
    """fn(u,v)->(…,3). u: trái→phải, v: trên→dưới. out: hướng ngoài (vector) hoặc tâm ('c',x,y,z) hoặc 'y' trục đứng"""
    nu,nv=(nu,nv) if LOD>=1 else (max(3,int(round(nu*lerp(LOD,1,.25)))),max(2,int(round(nv*lerp(LOD,1,.2)))))
    q=np.linspace(0,1,17);U0,V0=np.meshgrid(q,q);P0=fn(U0,V0);Lu=np.linalg.norm(np.diff(P0,axis=1),axis=2).sum(1);Lv=np.linalg.norm(np.diff(P0,axis=0),axis=2).sum(0)
    def loops(L,n,lo,hi,knots):
        e=np.array([a*tw for a,_ in PROF]+[tw+gap*.5,tw+gap]);k=len(e);s=e/max(L,1e-5)
        lim=.44 if (lo and hi) else .8
        if s[-1]>lim:s=s*lim/s[-1]
        a=s if lo else np.array([0.]);b=(1-s[::-1]) if hi else np.array([1.]);I=np.linspace(a[-1],b[0],n+2)[1:-1];return a,I,b
    base=np.linspace(0,1,nu);T=tw>0
    # số vòng giống nhau cho mọi hàng để thành lưới
    def build(Ls,n,lo,hi,knots,N):
        rows=[]
        for L in Ls:
            a,I,b=loops(L,n,lo and T,hi and T,knots)
            for kn in knots:
                j=np.argmin(abs(I-kn));I=I.copy();I[j]=kn
            rows.append(np.concatenate([a,I,b]))
        return np.array(rows)
    Ur=build(Lu,nu,'l' in sides,'r' in sides,ku,17);Vc=build(Lv,nv,'t' in sides,'b' in sides,kv,17);NU,NV=Ur.shape[1],Vc.shape[1]
    vi=np.linspace(0,1,NV);ui=np.linspace(0,1,NU)
    # lặp vài lần để U phụ thuộc V và ngược lại
    U=np.tile(Ur.mean(0),(NV,1));V=np.tile(Vc.mean(0)[:,None],(1,NU))
    for _ in range(3):
        U2=np.stack([np.interp(V[:,i],q,Ur[:,i]) for i in range(NU)],1);V2=np.stack([np.interp(U[j],q,Vc[:,j]) for j in range(NV)],0);U,V=U2,V2
    P=fn(U,V);e=1e-3
    du=fn(np.clip(U+e,0,1),V)-fn(np.clip(U-e,0,1),V);dv=fn(U,np.clip(V+e,0,1))-fn(U,np.clip(V-e,0,1));N=np.cross(du,dv);l=np.linalg.norm(N,axis=2,keepdims=True);bad=l[...,0]<1e-12
    if bad.any():
        ok=np.argwhere(~bad);tr=cKDTree(ok);bi=np.argwhere(bad);_,ix=tr.query(bi);N[bad]=N[tuple(ok[ix].T)];l=np.linalg.norm(N,axis=2,keepdims=True)
    N=N/np.maximum(l,1e-12)
    if out is None:ref=P-[0,0,0];ref=ref*[1,0,1]
    elif isinstance(out,str):ref=P*[1,0,1]
    elif isinstance(out,tuple):ref=P-np.array(out[1:])
    else:ref=np.broadcast_to(np.asarray(out,float),P.shape)
    sg=np.sign((N*ref).sum());sg=sg if sg else 1.;N=N*sg
    k=len(PROF)+2;iu=np.arange(NU);iv=np.arange(NV)
    dl=iu if 'l' in sides and T else np.full(NU,99);dr=iu[::-1] if 'r' in sides and T else np.full(NU,99);dt=iv if 't' in sides and T else np.full(NV,99);db=iv[::-1] if 'b' in sides and T else np.full(NV,99)
    D=np.minimum(np.minimum(dl,dr)[None],np.minimum(dt,db)[:,None]);prof=np.array([h*ht for _,h in PROF]+[-gd,0.]);Hh=np.where(D<k,prof[np.minimum(D,k-1)],0.);tn=np.where(D<k,np.array(PT_HI if LOD>=1 else PT_LO)[np.minimum(D,k-1)],1.)
    if bulge:Hh=Hh+bulge*(4*U*(1-U)*4*V*(1-V))**.6
    for c in crease:
        ax,c0,dep,wd=c;x=(U if ax=='u' else V) if isinstance(ax,str) else ax(U,V);Hh=Hh+dep*np.maximum(0,1-abs(x-c0)/wd)**1.0*(D>=k-2)
    if hfn is not None:
        hh=hfn(U,V);Hh=Hh+hh*(D>=k-2)
    O=P+N*(th+Hh)[...,None]
    if tone is not None:tn=tn*(tone(U,V) if callable(tone) else tone)
    v=[O.reshape(-1,3)];uv=[np.stack([U*uvs[0],V*uvs[1]],-1).reshape(-1,2)];tone_=[tn.ravel()];idx=np.arange(NU*NV).reshape(NV,NU);sv=(sway(U,V) if callable(sway) else np.full(U.shape,float(sway)));sw=[sv.ravel()]
    def quads(I):
        a,b,c,d=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];return np.concatenate([np.stack([a,d,c],-1).reshape(-1,3),np.stack([a,c,b],-1).reshape(-1,3)])
    t=quads(idx);Dq=np.minimum(np.minimum(D[:-1,:-1],D[:-1,1:]),np.minimum(D[1:,1:],D[1:,:-1]));mm=np.where(Dq.ravel()<len(PROF)-1,trim,mat) if T else np.full(Dq.size,mat,object);m=np.concatenate([mm,mm]).astype(object)
    off=NU*NV
    # cạnh dày
    if wall:
        ring=np.concatenate([idx[0,:],idx[1:,-1],idx[-1,-2::-1],idx[-2:0:-1,0]]);bp=(P-N*(.0005 if not back else 0))[np.unravel_index(ring,(NV,NU))];tp=O.reshape(-1,3)[ring];n=len(ring);v+=[tp,bp];uv+=[uv[0][ring]]*2;tone_+=[tone_[0][ring]*.9,tone_[0][ring]*.6];sw+=[sw[0][ring]]*2
        i=np.arange(n);j=(i+1)%n;a,b,c,d=off+i,off+j,off+n+j,off+n+i;t=np.concatenate([t,np.stack([a,c,d],-1),np.stack([a,b,c],-1)]);m=np.concatenate([m,np.full(2*n,trim if T else mat,object)]);off+=2*n
    if back:
        ru=np.r_[0,np.arange(k if 'l' in sides and T else 1,NU-(k if 'r' in sides and T else 1)),NU-1] if T else iu;rv=np.r_[0,np.arange(k if 't' in sides and T else 1,NV-(k if 'b' in sides and T else 1)),NV-1] if T else iv
        Q=P[np.ix_(rv,ru)];I=np.arange(len(rv)*len(ru)).reshape(len(rv),len(ru))+off;v.append(Q.reshape(-1,3));uv.append(np.stack([U*uvs[0],V*uvs[1]],-1)[np.ix_(rv,ru)].reshape(-1,2));tone_.append(np.full(Q.shape[0]*Q.shape[1],.82));sw.append(sv[np.ix_(rv,ru)].ravel());tb=quads(I)[:,::-1];t=np.concatenate([t,tb]);m=np.concatenate([m,np.full(len(tb),backmat or mat,object)])
    v=np.concatenate(v);main=quads(idx);fn_=np.cross(v[main[:,1]]-v[main[:,0]],v[main[:,2]]-v[main[:,0]]);nv_=N.reshape(-1,3)[main[:,0]]
    if (fn_*nv_).sum()<0:t=t[:,::-1]
    # bỏ tam giác suy biến
    ar=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1);ok=ar>1e-10
    return Part(v,t[ok],m[ok],np.concatenate(uv),w,np.concatenate(sw),np.concatenate(tone_),name)
# ---------------------------------------------------------------- ống, gai, lưỡi
def frames(C,up=None,ref=None):
    T=nrm(np.gradient(C,axis=0));n=len(C)
    if ref is not None:
        r=ref(C) if callable(ref) else np.broadcast_to(np.asarray(ref,float),C.shape);N=nrm(r-(r*T).sum(1,keepdims=True)*T);return T,N,np.cross(T,N)
    a=np.asarray(up if up is not None else ([0,1,0] if abs(T[0][1])<.9 else [1,0,0]),float);N=np.zeros_like(C);x=a-(a@T[0])*T[0];N[0]=x/np.linalg.norm(x)
    for i in range(1,n):
        x=N[i-1]-(N[i-1]@T[i])*T[i];N[i]=x/max(np.linalg.norm(x),1e-9)
    return T,N,np.cross(T,N)
def sweep(C,rad,sec,mat='gold',ref=None,up=None,caps=True,w=None,sway=0,uvv=1.,tone=None,name='',mats=None,closed=False):
    """quét tiết diện sec (k,2: [bên, ngoài]) dọc đường C; rad: hệ số (n,) hoặc (n,2)"""
    C=np.asarray(C,float);n=len(C);sec=np.asarray(sec,float);k=len(sec);T,N,B=frames(C,up,ref)
    if closed:
        T=nrm(np.roll(C,-1,0)-np.roll(C,1,0));
        if ref is not None:
            r=ref(C) if callable(ref) else np.broadcast_to(np.asarray(ref,float),C.shape);N=nrm(r-(r*T).sum(1,keepdims=True)*T);B=np.cross(T,N)
    r=np.asarray(rad(np.linspace(0,1,n)) if callable(rad) else rad,float);r=np.broadcast_to(r,(n,)) if r.ndim<2 else r;rs=r if r.ndim==1 else r[:,0];rn=r if r.ndim==1 else r[:,1]
    s2=np.vstack([sec,sec[:1]]);V=C[:,None]+B[:,None]*(s2[None,:,0:1]*rs[:,None,None])+N[:,None]*(s2[None,:,1:2]*rn[:,None,None]);uv=np.stack(np.broadcast_arrays(np.linspace(0,1,k+1)[None,:],np.linspace(0,uvv,n)[:,None]),-1);I=np.arange(n*(k+1)).reshape(n,k+1)
    if closed:I=np.vstack([I,I[:1]])
    a,b,c,d=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];t=np.concatenate([np.stack([a,b,c],-1).reshape(-1,3),np.stack([a,c,d],-1).reshape(-1,3)]);v=V.reshape(-1,3);uv=uv.reshape(-1,2)
    m=np.full(len(t),mat,object)
    if mats is not None:mm=np.tile(np.array(mats,object),I.shape[0]-1);m=np.concatenate([mm,mm])
    if caps and not closed:
        for e,r_ in((0,rs[0]),(n-1,rs[-1])):
            if r_>1e-4:
                o=len(v);v=np.vstack([v,C[e][None],v[I[e,:]]]);uv=np.vstack([uv,[[.5,.5]],uv[I[e,:]]]);j=np.arange(k);tt=np.stack([np.full(k,o),o+1+j,o+2+j],-1);tt=tt if e else tt[:,::-1];t=np.concatenate([t,tt[:,::-1]]);m=np.concatenate([m,np.full(k,mat,object)])
    # hướng mặt
    q=t[:len(t)//2];nn=np.cross(v[q[:,1]]-v[q[:,0]],v[q[:,2]]-v[q[:,0]]);ct=C[np.minimum(q[:,0]//(k+1),n-1)];
    if (nn*(v[q[:,0]]-ct)).sum()<0:t=t[:,::-1]
    ar=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1);ok=ar>1e-11;tn=np.ones(len(v))*(1 if tone is None else tone);sw=np.zeros(len(v))
    if callable(sway):s_=sway(np.linspace(0,1,n));sw[:n*(k+1)]=np.repeat(s_,k+1)
    elif np.ndim(sway)==0:sw[:]=sway
    return Part(v,t[ok],m[ok],uv,w,sw,tn,name)
def circ(k,a0=0,fx=1,fy=1):
    a=np.arange(k)/k*2*math.pi+a0;return np.stack([np.cos(a)*fx,np.sin(a)*fy],1)
def tube(pts,r,mat='gold',n=20,k=7,taper=None,flat=1,raw_=False,sharp=(),**o):
    k=k if LOD>=1 else max(4,k-2);C=np.asarray(pts,float) if raw_ else cr(pts,max(5,Q(n)) if LOD<1 else n,sharp=tuple(sharp));t=np.linspace(0,1,len(C));rr=r*(taper(t) if taper else np.ones(len(C)));return sweep(C,np.stack([rr,rr*flat],1),circ(k,math.pi/k),mat,**o)
def ringtube(C,r,mat='gold',k=7,ref=None,**o):
    return sweep(C,np.full(len(C),r) if np.ndim(r)==0 else r,circ(k),mat,closed=True,ref=ref if ref is not None else (lambda p:p-p.mean(0)),**o)
def spike(pts,wid,th,mat='metal',edge=None,n=16,ref=None,prof=None,ridge=1.,sharp=(),**o):
    """lưỡi / gai: tiết diện thoi, sống giữa nổi"""
    C=cr(pts,max(6,Q(n)) if LOD<1 else n,sharp=tuple(sharp));t=np.linspace(0,1,len(C));p=prof(t) if prof else np.minimum(1,.55+t*2.2)*np.maximum(0,1-t**1.7)**.8+1e-4
    e=.66;sec=np.array([[1,0],[e,.42*ridge],[0,ridge],[-e,.42*ridge],[-1,0],[-e,-.42*ridge],[0,-ridge],[e,-.42*ridge]]) if edge else np.array([[1,0],[0,ridge],[-1,0],[0,-ridge]]);ms=[edge,mat,mat,edge,edge,mat,mat,edge] if edge else None
    return sweep(C,np.stack([wid*p,th*p**.7],1),sec,mat,ref=ref,mats=ms,**o)
# ---------------------------------------------------------------- ngọc
def gem(c,n,up,rx,ry,mat='gem',bez='gold',shape='oval',dep=.45,claws=4,w=None,rim=.18):
    c=np.asarray(c,float);n=nrm(np.asarray(n,float));u=np.asarray(up,float);u=nrm(u-(u@n)*n);s=np.cross(u,n)
    if shape=='oval':a=np.arange(12)/12*2*math.pi;o=np.stack([np.cos(a),np.sin(a)],1)
    elif shape=='rhomb':o=np.array([[1,0],[.5,.42],[0,1],[-.5,.42],[-1,0],[-.5,-.42],[0,-1],[.5,-.42]])
    elif shape=='drop':a=np.arange(14)/14*2*math.pi;o=np.stack([np.cos(a)*(.78-.22*np.sin(a)),np.sin(a)*.95+.12*(np.sin(a)>.9)],1)
    elif shape=='hex':a=np.arange(6)/6*2*math.pi+math.pi/6;o=np.stack([np.cos(a),np.sin(a)],1)
    k=len(o);P=lambda q,z,h:c+s*(q[:,0:1]*z*rx)+u*(q[:,1:2]*z*ry)+n*h;d=dep*min(rx,ry)
    L=[P(o,1,.0),P(o,.92,d*.42),P(np.roll(o,0,0),.55,d*.92)];v=np.vstack(L+[c+n*d]);t=[]
    for r in range(2):
        for i in range(k):j=(i+1)%k;a_,b_,c_,d_=r*k+i,r*k+j,(r+1)*k+j,(r+1)*k+i;t+=[[a_,b_,c_],[a_,c_,d_]]
    for i in range(k):t.append([2*k+i,2*k+(i+1)%k,3*k])
    t=np.array(t);nn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);t=t if (nn@n).sum()>0 else t[:,::-1]
    # mỗi mặt cắt một pháp tuyến riêng
    vv=v[t.ravel()];G=Part(vv,np.arange(len(vv)).reshape(-1,3),mat,np.tile([[.5,.5]],(len(vv),1)),w)
    r=rim*min(rx,ry);O=cr(o,max(16,k*2),closed=True) if shape in('oval','drop') else np.repeat(o,2,0)*.97+np.roll(np.repeat(o,2,0),-1,0)*.03
    C=c+s*(O[:,0:1]*(rx+r*.6))+u*(O[:,1:2]*(ry+r*.6))+n*(r*.25);B=sweep(C,np.full(len(C),r),np.array([[1,-.4],[.75,.55],[0,.95],[-.75,.55],[-1,-.4],[0,-.7]]),bez,ref=n,closed=True,w=w);out=[G,B]
    for i in range(claws):
        a=(i+.5)/claws*2*math.pi;q=A(math.cos(a),math.sin(a));p0=c+s*q[0]*(rx+r*1.7)+u*q[1]*(ry+r*1.7);p1=c+s*q[0]*(rx+r*.7)+u*q[1]*(ry+r*.7)+n*(r*1.6);p2=c+s*q[0]*(rx*.78)+u*q[1]*(ry*.78)+n*(d*.75);out.append(tube([p0,p1,p2],r*.55,bez,n=6,k=5,taper=lambda t:1-.6*t,w=w))
    return out
# ---------------------------------------------------------------- hoa văn cuộn
def scroll(p,ang,L,curl=2.6,flip=1,n=26,k=1.3):
    """đường cuộn: đi thẳng rồi xoắn ốc vào trong"""
    t=np.linspace(0,1,n);a=ang+flip*curl*2*t**(1.4*k);ds=L/n*(1-.55*t);return np.asarray(p,float)+np.stack([np.cumsum(np.cos(a)*ds),np.cumsum(np.sin(a)*ds)],1)-np.array([math.cos(ang),math.sin(ang)])*L/n
def onsurf(fn,uv,h,out=None):
    uv=np.asarray(uv,float);u,v=np.clip(uv[:,0],.001,.999),np.clip(uv[:,1],.001,.999);P=fn(u,v);e=2e-3;N=nrm(np.cross(fn(np.clip(u+e,0,1),v)-fn(np.clip(u-e,0,1),v),fn(u,np.clip(v+e,0,1))-fn(u,np.clip(v-e,0,1))))
    ref=P*[1,0,1] if out is None or isinstance(out,str) else (P-np.array(out[1:]) if isinstance(out,tuple) else np.broadcast_to(np.asarray(out,float),P.shape));s=np.sign((N*ref).sum()) or 1;return P+N*s*h,N*s
def filig(fn,curves,r=.0025,h=.006,mat='gold',out=None,w=None,k=5,tap=(.35,1,.25),tone=None,sway=0):
    """curves: danh sách (m,2) trong uv của mặt; biến thành chỉ kim loại nổi"""
    ps=[]
    for c in curves:
        c=np.asarray(c,float);ok=(c[:,0]>.0)&(c[:,0]<1.)&(c[:,1]>.0)&(c[:,1]<1.);c=c[ok]
        if len(c)<4:continue
        if LOD<1:c=c[np.unique(np.r_[np.arange(0,len(c),2),len(c)-1])];k=3
        P,N=onsurf(fn,c,h,out);t=np.linspace(0,1,len(P));rr=r*np.interp(t,[0,.35,1],tap);sv=np.interp(np.linspace(0,1,2),[0,1],[sway(c[:1,0],c[:1,1])[0],sway(c[-1:,0],c[-1:,1])[0]]) if callable(sway) else None
        ps.append(sweep(P,np.stack([rr,rr*.85],1),circ(k,math.pi/2),mat,ref=lambda q,N=N:N,w=w,caps=False,tone=tone,sway=(lambda t,sv=sv:np.interp(t,[0,1],sv)) if sv is not None else sway))
    return ps
def eul(p,ang,L,turn=2.1,flip=1,n=30,s0=0):
    """nhánh cuộn Euler: thẳng rồi xoắn dần; ang tính bằng độ"""
    t=np.linspace(0,1,n);a=ang*D2+flip*turn*math.pi*(t**2*(1-s0)+t*s0);d=np.stack([np.cos(a),np.sin(a)],1)*L/(n-1);q=np.vstack([[0,0],np.cumsum((d[1:]+d[:-1])/2,0)]);return np.asarray(p,float)+q,a/D2
def _tree(p,ang,L,flip,depth,turn=2.1,sc=.55):
    c,a=eul(p,ang,L,turn,flip);out=[c]
    if depth>0:
        for f,da,k in((.30,34,sc),(.52,30,sc*.72)):
            i=int(f*(len(c)-1));out+=_tree(c[i],a[i]-flip*da,L*k,-flip,depth-1,turn*.95,sc)
    return out
def motif(kind='s'):
    """hoa văn trong ô [-1,1], y lên trên"""
    if kind=='s':return [c*1.12 for c in _tree((0,0),48,1.9,1,1,2.1,.62)+_tree((0,0),228,1.9,1,1,2.1,.62)]
    if kind=='pal':
        o=[]
        for m in(1,-1):o+=[c*1.15 for c in _tree((0,-.35),90-m*24,1.9,-m*1,1,2.0,.6)+_tree((0,-.35),-90+m*30,1.1,m,0,2.1)+_tree((0,.15),90-m*8,1.05,-m,0,1.7)]
        return o+[np.array([[0,-.95],[0,-.5],[0,0],[0,.45],[0,.95]])]
    if kind=='half':return _tree((-.55,-.8),72,2.1,-1,1,1.9,.5)+_tree((-.55,-.8),20,1.35,1,1,2.0,.45)
    if kind=='flame':
        o=[]
        for m in(1,-1):
            for x,h,L in((0.05,1.0,1.5),(.30,.62,1.15),(.58,.30,.8)):c,_=eul((m*x*.6,-.85),90-m*18*x*3,L,.55,m,s0=.0);o.append(c)
        return o
    if kind=='tech':
        o=[]
        for m in(1,-1):o+=[np.array([[m*.12,-1],[m*.12,-.3],[m*.45,.1],[m*.45,.75]]),np.array([[m*.35,-.9],[m*.35,-.35],[m*.75,.05],[m*.75,.5]]),np.array([[m*.12,.2],[m*.12,.9]])]
        return [np.vstack([np.linspace(a,b,6)[:-1] for a,b in zip(c[:-1],c[1:])]+[c[-1:]]) for c in o]
    if kind=='sun':
        o=[]
        for i in range(16):
            a=i/16*2*math.pi;r=1. if i%2==0 else .68;o.append(np.stack([np.cos(a)*np.linspace(.42,r,6),np.sin(a)*np.linspace(.42,r,6)],1))
        a=np.linspace(0,2*math.pi,34);return o+[np.stack([np.cos(a)*.34,np.sin(a)*.34],1)]
    if kind=='leaf':
        o=[]
        for m in(1,-1):
            for y in(-.6,-.25,.1,.42):c,_=eul((0,y),90-m*52,.62-.1*y,.45,m,n=14);o.append(c)
        return o+[np.stack([np.zeros(10),np.linspace(-.95,.95,10)],1)]
    if kind=='wave':
        o=[]
        for i in range(3):c,_=eul((-.95,-.45+i*.42),12,1.5-.2*i,1.9,1);o.append(c)
        return o
def baroque(x0=.5,y0=.5,s=.3,asp=1.,mir=True,rot=0,seed=0,n=1,kind=None,flip=1):
    """đặt hoa văn vào mặt uv; asp = rộng/cao vật lý"""
    out=[];kind=kind or ('pal' if mir else 's')
    for c in motif(kind):
        q=c*[flip,1]*s;q=np.stack([q[:,0]*math.cos(rot)-q[:,1]*math.sin(rot),q[:,0]*math.sin(rot)+q[:,1]*math.cos(rot)],1);out.append(np.stack([x0+q[:,0]/abs(asp),y0-q[:,1]],1))
    return out
