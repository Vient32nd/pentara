"""Thả vải thật: lấy mặt thiết kế fn(u,v), cho vải rộng hơn khung rồi mô phỏng rủ xuống, trả về mặt mới cũng gọi được như fn(u,v)"""
import ctypes,numpy as np,math
from scipy.ndimage import map_coordinates,spline_filter,gaussian_filter1d
_l=ctypes.CDLL('/home/claude/forge/lib/libdrape.so');_f=np.ctypeslib.ndpointer(np.float32,flags='C')
_l.drape.argtypes=[ctypes.c_int]*3+[_f]*6+[ctypes.c_int]*2+[_f,ctypes.c_float,ctypes.c_float]+[ctypes.c_int]*2+[_f,_f]+[ctypes.c_float]*3+[ctypes.c_int,_f,ctypes.c_float,ctypes.c_int,ctypes.c_float]
ON=True
class Surf:
    def __init__(s,P,wrap):
        s.nv,s.nu=P.shape[:2];s.wrap=wrap;s.pd=6 if wrap else 0
        if wrap:P=np.concatenate([P[:,-6:],P,P[:,:7]],1)
        s.c=[spline_filter(P[...,k].astype(np.float64),order=3) for k in range(3)]
    def __call__(s,u,v):
        u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float));x=(u*s.nu if s.wrap else np.clip(u,0,1)*(s.nu-1))+s.pd;y=np.clip(v,0,1)*(s.nv-1);c=[y.ravel(),x.ravel()]
        return np.stack([map_coordinates(k,c,order=3,prefilter=False,mode='nearest').reshape(u.shape) for k in s.c],-1)
def body_table(b):
    T=b.torso;return T.R.astype(np.float32),T.zc.astype(np.float32),float(T.y[0]),.01
def legs(b,arms=False):
    C=[];J=b.j
    for S in'LR':
        for a,p,q in(('th','th','kn'),('sn','kn','fo')):
            F=b.limbs[a+S];r=[float(F.r(np.arange(0,360,30.),np.full(12,t)).mean()) for t in(.18,.85)];C.append([*J[p+S],*J[q+S],*r])
    return np.array(C,np.float32)
def limbcap(b,S,k='fa'):
    F=b.limbs[k+S];r=[float(F.r(np.arange(0,360,30.),np.full(12,t)).mean()) for t in(.15,.9)];return np.array([[*F.a,*(F.a+F.d*1.0),*r],[*(F.a+F.d),*(F.a+F.d*1.32),.034,.030]],np.float32)
def drape(fn,nu=72,nv=48,wrap=False,full=(1.08,1.34),lam=.075,amp=.010,pin=None,g=(0,-9.8,0),keep=.008,steps=460,it=5,bend=.10,damp=.985,seed=0,body=None,caps=None,coff=.007,floor=.012,selfd=.007,vk=.975,top=0.,pw=.8,edge=.0):
    if not ON:return fn
    rg=np.random.default_rng(int(seed)%99991+100);u=np.linspace(0,1,nu,endpoint=not wrap);v=np.linspace(0,1,nv);U,V=np.meshgrid(u,v);T=np.asarray(fn(U,V),float)
    nx=np.roll(T,-1,1) if wrap else np.concatenate([T[:,1:],2*T[:,-1:]-T[:,-2:-1]],1);lu=np.linalg.norm(nx-T,axis=2);lu=gaussian_filter1d(lu,2,axis=1,mode='wrap' if wrap else 'nearest');W=lu[:,:nu if wrap else nu-1].sum(1)
    fl=full[0]+(full[1]-full[0])*V**pw
    # độ rộng thêm phân bố không đều: chỗ dồn nhiều, chỗ phẳng
    x=u*W[-1];ph=rg.uniform(0,6.28,4);mod=1+.45*np.sin(2*math.pi*u*max(1,round(W[-1]/lam/3))+ph[0]);ru=lu*(1+(fl-1)*mod[None]);ny=np.concatenate([T[1:],2*T[-1:]-T[-2:-1]],0);rv=np.linalg.norm(ny-T,axis=2)*vk
    # mồi nếp gấp dọc, lệch dần theo chiều rủ
    k0=W[-1]/lam;f=np.zeros_like(U)
    for q,a in((1.,1.),(.62,.55),(1.55,.42)):
        n=max(1,round(k0*q)) if wrap else k0*q;f+=a*np.sin(2*math.pi*n*(U+.010*np.sin(V*2.6+rg.uniform(0,6))*(0 if wrap else 1))+rg.uniform(0,6.28)+rg.uniform(-.35,.35)*V)
    du=np.gradient(T,axis=1);dv=np.gradient(T,axis=0);N=np.cross(du,dv);N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9);P=T+N*(f*amp*(top+(1-top)*V**.7))[...,None]
    w=np.ones((nv,nu),np.float32);w[0]=0
    if pin is not None:w[pin(U,V)]=0
    kp=np.full((nv,nu),keep,np.float32)*(1.6-.9*V.astype(np.float32));win=max(2,int(round(nu/max(1.,k0)*.75)))
    if body is not None:R,zc,y0,dy=body_table(body);ny_,na=R.shape
    else:R=np.zeros((1,1),np.float32);zc=np.zeros(1,np.float32);y0=0.;dy=1.;ny_=na=1
    C=np.zeros((1,8),np.float32) if caps is None or not len(caps) else np.ascontiguousarray(caps,np.float32);nc=0 if caps is None else len(C);p=np.ascontiguousarray(P,np.float32).copy();c_=lambda a:np.ascontiguousarray(a,np.float32)
    _l.drape(nu,nv,int(wrap),p,c_(T),c_(ru),c_(rv),w,kp,steps,it,c_(np.array(g)),bend,damp,ny_,na,c_(R),c_(zc),y0,dy,coff,nc,C,floor,win,selfd)
    p=p.astype(float);m='wrap' if wrap else 'nearest'
    for _ in range(2):q=gaussian_filter1d(gaussian_filter1d(p,1.0,axis=1,mode=m),1.9,axis=0,mode='nearest');k=np.clip(V*5,0,1)[...,None];p=q*k+gaussian_filter1d(p,.8,axis=1,mode=m)*(1-k);p[0]=T[0]
    if not np.isfinite(p).all():print('  !! vải nổ, dùng mặt gốc');return fn
    s=Surf(p,wrap);s.W=float(W[-1]);return s
