from modern import *
# ---------------------------------------------------------------- mũ trụ và mặt nạ kín
HY=np.array([-.150,-.120,-.085,-.050,-.010,.030,.070,.105,.135,.158,.172])
HX=np.array([.058,.068,.077,.085,.091,.0945,.0945,.089,.073,.046,.0])
ZF=np.array([.066,.084,.098,.105,.108,.109,.106,.097,.078,.048,.0])
ZB=np.array([.066,.080,.096,.108,.116,.120,.118,.107,.085,.052,.0])
from scipy.interpolate import PchipInterpolator as _P
_C={}
def hr_(y,T):
    k=id(T)
    if k not in _C:_C[k]=_P(HY[:7],T[:7],extrapolate=True)
    y=np.asarray(y,float);return np.where(y<=.070,_C[k](np.minimum(y,.070)),T[6]*np.sqrt(np.clip(1-(np.maximum(y-.070,0)/.1022)**2,0,1)))
class Helm:
    """mặt cong ôm trọn đầu: toạ độ (góc quanh đầu, độ cao so với tâm đầu)"""
    def __init__(s,f,off=.010,keel=0.,kw=16,ky=(-.12,.06),sx=1.,sz=1.,chin=0.,pw=2.0):s.H=f.H;s.off=off;s.keel=keel;s.kw=kw;s.ky=ky;s.sx=sx;s.sz=sz;s.chin=chin;s.pw=pw
    def __call__(s,az,y,o=0.):
        az=np.asarray(az,float);y=np.asarray(y,float);a=az*D2;hx=hr_(y,HX)*s.sx;zf=hr_(y,ZF)*s.sz;zb=hr_(y,ZB)*s.sz;k0=np.sqrt(np.clip(1-(np.maximum(y-.070,0)/.1022)**2,0,1));k1=s.off+o;hx=hx+k1*np.clip(k0*1.6,0,1);zf=zf+k1*np.clip(k0*1.6,0,1);zb=zb+k1*np.clip(k0*1.6,0,1);c=np.cos(a);n=np.sin(a);z=np.where(c>0,zf,zb);k=(abs(n)**s.pw+abs(c)**s.pw)**(-1/s.pw)
        X=n*hx*k;Z=c*z*k;kk=s.keel*np.exp(-(((az+180)%360-180)/s.kw)**2)*smooth(s.ky[0]-.03,s.ky[0]+.02,y)*smooth(s.ky[1]+.05,s.ky[1]-.03,y);Z=Z+kk+s.chin*np.exp(-((y+.105)/.030)**2)*np.maximum(0,c)**3
        return s.H+np.stack([X,y+0*X+k1*smooth(.075,.165,y),Z-.004],-1)
    def dome(s,el,az,o=0.,h=None):
        """vòm sọ: el 0 ở vành mũ, 90 ở đỉnh"""
        el=np.asarray(el,float);yy=np.interp(el,[0,30,55,75,90],[.050,.105,.140,.163,.172]);return s(az,yy,o)
    def patch(s,top,bot,mid=None,o=0.,sharp_t=(),sharp_b=()):
        g=coons(Curve(top,sharp_t),Curve(bot,sharp_b),Curve(mid) if mid is not None else None)
        def fn(u,v):q=g(u,v);return s(q[...,0],q[...,1],o(u,v) if callable(o) else o)
        return fn
    @property
    def c(s):return ('c',*(s.H+A(0,.03,0)))
def hskull(h,y0=.040,mat='metal',trim='gold',o=0.,a=180,ribs=0,rib='gold',rr=.0022,tw=.006,rw=1.,front=.0):
    """chỏm mũ: vành ở y0, lên tới đỉnh"""
    fn=lambda u,v:h(lerp(-a,a,u),lerp(y0+front*np.maximum(0,np.cos(lerp(-a,a,u)*D2))**4,.172,np.sin(v*math.pi/2)**.92*.985),o);P=[plate(fn,mat,trim,tw=tw,ht=.0022,th=.004,nu=64,nv=16,sides='t',out=h.c,w='head',name='helm',back=True,backmat='dark')]
    for i in range(ribs):
        az=-a+(i+.5)/ribs*2*a;t=np.linspace(.02,.96,22);y=y0+front*max(0,math.cos(az*D2))**4+(.172-y0)*np.sin(t*math.pi/2)**.92*.985;P.append(tube(h(np.full(22,az),y,o+.0060),rr*rw,rib,raw_=True,k=6,w='head',taper=lambda t:np.interp(t,[0,.8,1],[1,.8,.3])))
    return P
def lames(h,ys,az0,az1,mat='metal',trim='gold',flare=.018,o=.004,back=.0,nu=46,tw=.0055,lace=None,w='head',wk=None,sides='tb'):
    """giáp gáy nhiều lớp xếp ngói, loe dần"""
    P=[]
    for i,(y1,y0) in enumerate(ys):
        k=i;fn=lambda u,v,y1=y1,y0=y0,k=k:h(lerp(az0,az1,u),np.full_like(u,1.)*np.maximum(y0+(y1-y0)*(1-v),-.150),o+flare*(k+v**1.3))+np.stack([0*u,np.minimum(0,(y0+(y1-y0)*(1-v))+.150),-back*(k+v)*np.maximum(0,-np.cos(lerp(az0,az1,u)*D2))],-1)
        P.append(plate(fn,lace or mat,trim,tw=tw,ht=.0022,th=.0040,nu=nu,nv=6,sides=sides,out=h.c,w=wk(i) if wk else w,name='lame',back=True,backmat='dark',uvs=(6,1)))
    return P
def horn(h,p,D_,wid,th,mat='horn',edge=None,n=26,ref=A(0,0,1),prof=(0,.12,.55,1),pv=(.85,1.,.62,0),w='head',rings=0,rmat='gold'):
    C=cr([p]+[p+A(*q) for q in D_],n);P=[spike(C,wid,th,mat,edge=edge,n=n,ref=ref,w=w,prof=lambda t:np.interp(t,prof,pv))]
    for i in range(rings):
        j=int(n*(.06+.075*i));d=nrm(C[j+1]-C[j]);r=wid*np.interp(j/n,prof,pv)*1.12;P.append(ring3(r,.0026,rmat,18,w=w,o=C[j],M=align(d) if 0 else np.stack([nrm(np.cross(ref,d)),d,ref],1) if abs(d@ref)<.99 else np.eye(3),flat=1.))
    return P
def slit(h,C,wd=.0045,mat='eyeg',rim='dark',o=.004,rk=2.1):
    """khe mắt phát sáng nằm trên mặt mũ: C = [(az,y)...]"""
    q=np.array(C,float);c=Curve([tuple(x) for x in q]);t=np.linspace(0,1,34);Z=c(t);pt=h(Z[:,0],Z[:,1],o);return [tube(h(Z[:,0],Z[:,1],o-.0030),wd*rk,rim,raw_=True,k=8,flat=.5,w='head',taper=lambda t:np.interp(t,[0,.12,.88,1],[.25,1,1,.25])),tube(pt,wd,mat,raw_=True,k=8,flat=.6,w='head',taper=lambda t:np.interp(t,[0,.12,.88,1],[.15,1,1,.15]))]
def void(h,o=-.006,mat='dark',a=180):
    """khối tối bên trong mũ"""
    fn=lambda u,v:h(lerp(-a,a,u),lerp(-.148,.160,v),o);return [plate(fn,mat,mat,tw=0,th=.002,nu=40,nv=20,sides='',out=h.c,w='head',name='void',wall=False)]
def lacetex(out,c0='#141012',c1='#a5141e',c2='#e8b04a',rows=1,cols=16,N=512):
    """dây lụa đan giáp: từng sợi dọc bện chéo trên bản giáp sơn mài"""
    im=np.zeros((N,N,3))+hexf(c0);y,x=np.mgrid[0:N,0:N]/N;cx=x*cols%1;b=np.clip(1-abs(cx-.5)/.34,0,1);tw=.5+.5*np.sin((y*22+np.where(cx>.5,.5,0))*2*math.pi+(cx-.5)*5);m=(b>0)*np.clip(b*3,0,1);col=hexf(c1)*(.42+.75*tw*(.4+.6*b))[...,None];im=im*(1-m[...,None])+col*m[...,None];e=(y<.055)|(y>.945);im[e]=hexf(c2)*.9;d=np.minimum(abs(y-.055),abs(y-.945))<.010;im[d]=hexf('#0a0607');cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def padlock(o,M,s=1.,w=None,body='metal',trim='gold',glow='glow',shackle='iron',open_=0.):
    """ổ khóa đúc: thân cong, vòng khóa, lỗ khóa phát sáng"""
    P=[];K=lambda x,y,z:o+(np.stack(np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(z,float)),-1)*s)@M.T
    n=M@A(0,0,1)
    for sd in(1,-1):
        fn=lambda u,v,sd=sd:K((u*2-1)*.060*(1-.18*np.clip(v-.45,0,1)**2*3)*np.sqrt(np.clip(1-(np.clip(v,0,1)*2-1)**8*.25,0,1)),lerp(.052,-.070,v),sd*(.022+.010*(1-(u*2-1)**2)*(1-(v*2-1)**4)));P.append(plate(fn,body,trim,tw=.0085*s,ht=.003*s,th=.006*s,nu=18,nv=14,out=n*sd,w=w,name='lock'))
    a=np.linspace(0,2*math.pi,44);P.append(tube(K(.0605*np.sign(np.cos(a))*abs(np.cos(a))**.55,-.009+.063*np.sign(np.sin(a))*abs(np.sin(a))**.55,0*a),.0165*s,trim,raw_=True,k=8,flat=.8,w=w))
    t=np.linspace(0,1,30);P.append(tube(K(.040*np.cos(t*math.pi)*(1+.0*t),.050+.012*(1-abs(t*2-1)**6)*2+.052*np.sin(t*math.pi)**.6+open_*.03,0*t),.0125*s,shackle,raw_=True,k=10,w=w))
    P.append(ring3(.0165*s,.0040*s,trim,26,w=w,o=K(0.,.002,.0385),M=M))
    fn=lambda u,v:K((u*2-1)*np.interp(v,[0,.30,.46,.52,1],[.0085,.0115,.0055,.0045,.0085])*np.interp(v,[0,.05,1],[.4,1,1]),lerp(.014,-.030,v),.0402+0*u);P.append(plate(fn,glow,glow,tw=0,nu=6,nv=14,out=n,w=w,wall=False,name='keyhole'))
    return P
def keyw(L,s=1.,w=None,mat='gold',glow='glow',o=(0,0,0),M=None,teeth=3):
    """chìa khóa nhỏ: vòng ba lá, thân tròn, răng khóa"""
    M=np.eye(3) if M is None else M;o=np.asarray(o,float);K=lambda p:o+(np.asarray(p,float)*s)@M.T;P=[]
    for a in(90,210,330):P.append(ring3(.0125*s,.0032*s,mat,16,w=w,o=K([[math.cos(a*D2)*.012,.020+math.sin(a*D2)*.012,0]])[0],M=M@rotx(math.pi/2)))
    P.append(tube(K([[0,.006,0],[0,-L,0]]),.0042*s,mat,n=4,k=8,w=w));P.append(tube(K([[0,-.004,0],[0,-.012,0]]),.0075*s,mat,n=3,k=8,w=w))
    for i in range(teeth):y=-L+.006+i*.0125;P.append(tube(K([[0,y,0],[.020-.005*(i==1),y,0]]),.0046*s,mat,n=3,k=4,flat=.6,w=w))
    return P
