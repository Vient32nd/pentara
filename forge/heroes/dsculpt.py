"""Đầu rồng tạc bằng trường khoảng cách: xương gò mày, hốc mắt sâu, sống mũi gợn, cánh mũi, môi cuộn, gò má, vảy nổi."""
import numpy as np,math
from scipy.interpolate import PchipInterpolator as PI
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from skimage.measure import marching_cubes
import fast_simplification as fs
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
smax=lambda a,b,k:-smin(-a,-b,k)
def ell(X,c,r,R=None):
    p=X-np.array(c,np.float32)
    if R is not None:p=p@np.array(R,np.float32)
    r=np.array(r,np.float32);k0=np.sqrt(((p/r)**2).sum(-1));k1=np.sqrt(((p/r**2)**2).sum(-1));return k0*(k0-1)/np.maximum(k1,1e-6)
def cap(X,P,R,k=.0):
    """chuỗi đoạn bo tròn, bán kính đổi dần"""
    d=None
    for a,b,ra,rb in zip(P[:-1],P[1:],R[:-1],R[1:]):
        a=np.array(a,np.float32);b=np.array(b,np.float32);ab=b-a;h=np.clip(((X-a)@ab)/(ab@ab),0,1);q=np.sqrt(((X-a-h[...,None]*ab)**2).sum(-1))-(ra+(rb-ra)*h);d=q if d is None else smin(d,q,.02)
    return d
rx=lambda a:np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);ry=lambda a:np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
def grid(lo,hi,h):
    ax=[np.arange(a,b+h,h,dtype=np.float32) for a,b in zip(lo,hi)];return np.stack(np.meshgrid(*ax,indexing='ij'),-1)
_ly=PI([-.2,.10,.30,.50,.75,.95,1.12,1.30],[-.110,-.085,-.050,-.042,-.055,-.040,-.012,.02])   # đường môi trên: nhếch dần về mũi
_lx=PI([.0,.25,.5,.75,.95,1.10,1.20,1.28],[.255,.225,.185,.163,.155,.135,.095,.03])
LIP=lambda z:(float(_lx(z)),float(_ly(z)))
def hexs(u,v):
    """vảy ngói: trả về độ cao 0..1 và rãnh"""
    r=np.floor(v);f=v-r;x=u+.5*(r%2);x=x-np.floor(x)-.5
    # vảy hàng này và hàng trước đè lên
    def one(x,f):e=np.sqrt((x/.56)**2+(np.maximum(f-.25,0)/.80)**2);return np.clip(1-e,0,1),f
    a,fa=one(x,f);x2=u+.5*((r-1)%2);x2=x2-np.floor(x2)-.5;b,fb=one(x2,f+1);return np.where(b>.02,.62+.38*np.clip(b*3,0,1)-.10,np.clip(a*3,0,1)*(.35+.45*f))
def field(X):
    Y=X.copy();Y[...,0]=np.sqrt(X[...,0]**2+1e-5);x,y,z=Y[...,0],Y[...,1],Y[...,2]
    d=ell(Y,(0,.075,-.06),(.285,.265,.46));d=smin(d,cap(Y,[(0,.085,.25),(0,.085,.62),(0,.078,1.00)],[.240,.192,.160]),.10)
    d=smin(d,ell(Y,(.110,.000,.80),(.088,.085,.36)),.05)                                    # môi dày hai bên
    d=smin(d,ell(Y,(0,.095,1.085),(.112,.084,.130)),.06);d=smin(d,ell(Y,(.088,.128,1.075),(.044,.042,.085),ry(.50)),.026) # mũi và cánh mũi
    d=smin(d,cap(Y,[(.030,.185,1.13),(.085,.215,1.055),(.146,.185,.985),(.165,.100,.985)],[.016,.027,.027,.015]),.022)   # nếp cuộn quanh cánh mũi
    for i,zc in enumerate((.965,.875,.785,.695,.605,.520)):d=smin(d,cap(Y,[(0,.205+.012*i,zc),(.060,.196+.012*i,zc-.012),(.108,.158+.010*i,zc-.045)],[.036,.031,.016]),.020)  # đốt gợn sống mũi
    d=smin(d,cap(Y,[(.052,.205,.570),(.140,.212,.505),(.224,.236,.395),(.280,.300,.210),(.300,.350,-.04)],[.042,.064,.072,.062,.040]),.030)       # gò mày hung
    d=smin(d,cap(Y,[(.030,.235,.40),(.060,.290,.18),(.080,.320,-.10)],[.045,.050,.045]),.05)          # gờ trán
    d=smax(d,-ell(Y,(.236,.150,.420),(.062,.038,.092),ry(.30)),.022)                            # hốc mắt
    d=smin(d,cap(Y,[(.145,.130,.555),(.205,.100,.480),(.252,.104,.365),(.268,.150,.265)],[.018,.024,.026,.018]),.018)   # mi dưới
    d=smin(d,cap(Y,[(.150,.085,.600),(.215,.055,.46),(.275,.045,.26),(.315,.075,-.02)],[.026,.046,.064,.050]),.035)   # gò má
    d=smin(d,ell(Y,(.245,-.075,-.02),(.095,.150,.215)),.06)                                  # cơ hàm
    d=smin(d,cap(Y,[(.150,-.012,1.02),(.172,-.030,.80),(.200,-.030,.55),(.232,-.052,.32),(.250,-.090,.16)],[.020,.028,.030,.032,.030]),.020)   # viền môi cuộn
    d=smax(d,-ell(Y,(.118,.134,1.135),(.017,.013,.040),ry(.75)),.008)                      # lỗ mũi
    yl=_ly(np.clip(z,-.2,1.3)).astype(np.float32);m=np.where(z>.06,yl-y,-9.);m=np.where(z<.22,m-(.22-z)*1.6,m);d=smax(d,m,.018);d=smax(d,-ell(Y,(0,-.09,.62),(.118,.075,.58)),.02)      # khoang miệng
    return d
def disp(X):
    x,y,z=np.abs(X[...,0]),X[...,1],X[...,2]
    a=np.arctan2(x,y-.06);w=.070+.030*ss(.8,-.2,z);u=a*(.20+.10*ss(1.,0,z))/w;v=-z/(w*.80);h=hexs(u,v)
    k=1.0-.75*ss(1.06,1.16,z);k*=ss(.028,.062,y-_ly(np.clip(z,-.2,1.3))) if True else 1;e=np.sqrt(((x-.225)/.085)**2+((y-.165)/.070)**2+((z-.41)/.13)**2);k*=ss(.85,1.25,e)
    # nếp nhăn gằn hai bên mõm
    wr=np.sin((z*1.0+y*1.3)*62.)*ss(.58,.70,z)*ss(1.06,.95,z)*ss(.05,.10,x)*ss(.19,.10,y)*ss(-.05,.02,y);return h*.021*k+wr*.006,h,k
def mesh(fn,lo,hi,h,nt,dfn=None):
    X=grid(lo,hi,h);d=fn(X)
    if dfn is not None:q,_,_=dfn(X);d=d-q*(np.abs(d)<.10)
    V,T,_,_=marching_cubes(d.astype(np.float32),0.,spacing=(h,)*3);V=V+np.array(lo);T=T[:,::-1]
    V,T=fs.simplify(V.astype(np.float32),T.astype(np.int32),target_reduction=max(0,1-nt/len(T)));c=V[T].mean(1);n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);g=(fn((c+n/np.linalg.norm(n,axis=1)[:,None].clip(1e-9)*.004).astype(np.float32))-fn(c.astype(np.float32)));
    if np.median(g)<0:T=T[:,::-1]
    return V.astype(float),T
_K=None
def head_mesh(nt=27000):
    global _K
    V,T=mesh(field,(-.46,-.34,-.50),(.46,.50,1.34),.0088,nt,disp);_,h,k=disp(V);cav=np.clip(field((V+0).astype(np.float32))/.02,-1,1)
    n=np.full(len(V),1.);n*=1-k*(1-(.20+1.05*h));e=np.sqrt(((np.abs(V[:,0])-.225)/.085)**2+((V[:,1]-.165)/.060)**2+((V[:,2]-.41)/.125)**2);n*=.30+.70*ss(.6,1.15,e);nz=np.sqrt(((np.abs(V[:,0])-.118)/.030)**2+((V[:,1]-.134)/.024)**2+((V[:,2]-1.135)/.06)**2);n*=.25+.75*ss(.6,1.2,nz)
    n*=.72+.34*ss(-.10,.28,V[:,1]);_K=(cKDTree(V),V);return V,T,n
def snap(p):
    d,i=_K[0].query([p]);return _K[1][i[0]].copy()
JR=.40;_p=np.array([0,-.10,.02]);_R=rx(JR).T
def JA(v):return (np.asarray(v,float)-_p)@_R+_p
_jw=PI([-.10,.05,.36,.62,.88,1.03,1.12,1.18],[.250,.245,.200,.160,.136,.108,.070,.02])
def squash(v):
    '''rút ngắn mõm, giữ nguyên sọ'''
    v=np.array(v,float);z=v[:,2];v[:,2]=np.where(z>.36,.36+(z-.36)*.66,z);return v
def jfield(X):
    Y=X.copy();Y[...,0]=np.sqrt(X[...,0]**2+1e-5);x,y,z=Y[...,0],Y[...,1],Y[...,2]
    d=cap(Y,[(.170,-.165,.0),(.140,-.170,.36),(.085,-.170,.70),(.045,-.170,.98)],[.092,.082,.074,.074]);d=smin(d,cap(Y,[(0,-.205,.05),(0,-.195,.55),(0,-.180,.98)],[.090,.070,.060]),.08);d=smin(d,ell(Y,(0,-.185,1.045),(.088,.070,.085)),.04)
    d=smin(d,cap(Y,[(.215,-.150,.20),(.182,-.142,.50),(.142,-.142,.80),(.098,-.140,1.02),(.02,-.142,1.10)],[.026,.024,.022,.022,.020]),.020);d=smax(d,y+.140,.018);d=smax(d,-ell(Y,(0,-.115,.58),(.110,.062,.50)),.02);return d
def jdisp(X):
    x,y,z=np.abs(X[...,0]),X[...,1],X[...,2];a=np.arctan2(x,-(y+.10));w=.070;h=hexs(a*.17/w,-z/(w*.8));k=ss(-.150,-.185,y)*ss(1.09,1.0,z);return h*.013*k,h,k
def jaw_mesh(nt=9000):
    V,T=mesh(jfield,(-.34,-.36,-.16),(.34,-.06,1.22),.0088,nt,jdisp);_,h,k=jdisp(V);n=(1-k*(1-(.22+1.0*h)))*(.55+.45*ss(-.30,-.14,V[:,1]));return JA(V),T,n
