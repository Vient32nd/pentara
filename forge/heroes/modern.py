"""đồ hiện đại: áo sơ mi, quần jean, giày, kính, phù hiệu tự chế, ký hiệu toán"""
from sculpt import *
from scipy.ndimage import gaussian_filter1d as gf1
def gridfn(V):
    """lưới điểm (nv,nu,3) thành hàm mặt"""
    nv,nu=V.shape[:2]
    def fn(u,v):
        c=[np.clip(v,0,1).ravel()*(nv-1),np.clip(u,0,1).ravel()*(nu-1)];return np.stack([map_coordinates(V[...,i],c,order=1).reshape(np.shape(u)) for i in range(3)],-1)
    return fn
def shirt(b,mat='shirt',off=.016,seed=1,ybot=None,blouse=.020,low=0.):
    """áo sơ mi ôm thân, sơ vin, có nếp nhăn ở nách và eo"""
    T=b.torso;Lv=levels(b);yt=Lv['sh']+.058;yb=(Lv['hip']+.030) if ybot is None else ybot
    def g(u,v):
        a=lerp(0.,180.,u);y0=np.interp(a,[0,14,32,58,78,110,145,180],[yt-.030-low,yt-.012-low*.5,yt+.004,yt-.026,yt-.055,yt-.058,yt-.002,yt+.006]);y=lerp(y0,yb,v);q=a*D2
        w=.0036*np.sin(q*4+y*34+seed)*np.sin(y*52+q*2.4+seed*2)+.0085*np.exp(-((a-78)/26)**2)*np.exp(-((v-.26)/.17)**2)*np.sin(v*44+q*5)*.6
        w=w+blouse*np.exp(-((v-.86)/.095)**2)*(.70+.30*np.sin(q*11+seed))-.010*smooth(.93,1.,v)+.0040*np.sin(q*17+y*9)*smooth(.55,.85,v)
        return T(a,y,off+w)
    return both(plate(g,mat,mat,tw=0,th=.0024,nu=44,nv=34,out='y',back=True,backmat=mat,w='body',name='shirt',wall=False,tone=lambda u,v:.86+.16*np.sin(np.clip(v,0,1)*math.pi)**.6-.10*smooth(.82,1,v))),g
def limbcloth(b,S,limb,t0,t1,off,mat,seed=1,amp=.004,nu=34,nv=22,taper=None):
    """ống vải quanh một đoạn chi, có nếp"""
    L=b.limbs[limb+S]
    def g(u,v):
        t=lerp(t0,t1,v);a=u*360.;q=a*D2;w=amp*(np.sin(t*21+q*2+seed)*np.sin(q*3+t*9+seed*3)+.6*np.sin(t*37+q+seed));o=(off if taper is None else off*taper(v))
        return L(a,t,o+w)
    return plate(g,mat,mat,tw=0,th=.0024,nu=nu,nv=nv,out=('c',*(L.a+L.d*(t0+t1)/2)),back=True,backmat=mat,w='body',wall=False,name='cloth',tone=lambda u,v:.90+.12*np.sin(np.clip(v,0,1)*math.pi))
def legw(b,S):
    """trọng số riêng từng chân, không dính sang chân kia"""
    J=b.j;ky,hy=J['kn'+S][1],J['th'+S][1]
    def w(v):
        W=np.zeros((len(v),len(JN)));y=v[:,1];a=smooth(ky+.075,ky-.075,y);h=smooth(hy-.13,hy+.05,y)*.75;W[:,JN.index('th'+S)]=(1-a)*(1-h);W[:,JN.index('kn'+S)]=a;W[:,JN.index('hips')]=(1-a)*h;return W
    return w
def jeans(b,S,mat='jean',hem='jean2',seed=2,off=.013):
    """một ống quần liền từ đùi xuống cổ chân, gấu xắn"""
    lw=legw(b,S);A_,B_=b.limbs['th'+S],b.limbs['sn'+S];a=np.linspace(0,360,41);R=[]
    for t in np.linspace(.04,.96,20):R.append(A_(a,np.full(41,t),off+.006*t))
    for t in np.linspace(.06,.90,22):R.append(B_(a,np.full(41,t),off+.006+.012*t))
    V=np.array(R);c=np.median(V[:,:-1],1)[:,None];d=V-c;q=np.linalg.norm(d,axis=-1,keepdims=True);m=np.median(q[:,:-1],1)[:,None];V=c+d*np.minimum(1,1.16*m/np.maximum(q,1e-6));V=gf1(V,1.7,axis=0,mode='nearest');c=V[:,:-1].mean(1,keepdims=True);n=V-c;n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-6);v=np.linspace(0,1,42)[:,None];q=(a*D2)[None]
    w=.0048*np.exp(-((v-.50)/.10)**2)*np.sin(v*95+q*2)+.0060*np.exp(-((v-.90)/.10)**2)*np.sin(v*120+q*1.5+seed)+.0030*np.sin(v*30+q*3+seed)*np.sin(q*2+v*11);V=V+n*w[...,None]
    fade=lambda u,v:.70+.42*np.exp(-(np.minimum(u,1-u)/.13)**2)*(np.exp(-((v-.26)/.17)**2)+.85*np.exp(-((v-.50)/.07)**2))+.10*np.sin(v*70+u*12)*np.exp(-((v-.92)/.10)**2)
    P=[plate(gridfn(V),mat,mat,tw=0,th=.003,nu=40,nv=44,out=('c',*V.mean((0,1))),back=True,backmat=mat,w=lw,wall=False,name='jean',tone=fade)]
    for y,r in((-1,.0085),(-2,.0070)):C=V[y];P.append(tube(C,r,hem,raw_=True,k=7,flat=.7,w=lw))
    i=10
    for d in(-.4,.4):P.append(tube(np.array([V[j,i]+n[j,i]*.0020+A(0,0,.0022*d*2) for j in range(1,40)]),.0010,'stitch',raw_=True,k=4,w=lw))
    return P
def sneaker(b,S,mat='shoe',sole='sole',acc='glow',s=1.):
    f=b.j['fo'+S];k=1 if S=='L' else -1;W='fo'+S;M=roty(k*.13)*s;o=A(f[0],0,f[2]-.004)
    def bd(x,y,z):
        h=E_(x,y,z,(0,.062,-.018),(.043,.056,.054));t=E_(x,y,z,(0,.036,.118),(.0475,.033,.074));m=E_(x,y,z,(0,.058,.045),(.042,.047,.092));q=smin(smin(h,m,.030),t,.030);return smin(q,Cp(x,y,z,(0,.070,-.010),(0,.112,-.016),.041,.043),.02)
    P=[sculpt(lambda x,y,z:smax(bd(x,y,z),.018-y,.004),(-.07,.0,-.09),(.07,.125,.21),.0062,mat,W,o,M,uvs=2.),sculpt(lambda x,y,z:smax(smax(bd(x,np.maximum(y,.030),z)-.0062,y-.027,.004),.001-y,.003),(-.08,-.006,-.10),(.08,.04,.22),.0062,sole,W,o,M)]
    q=[]
    for i in range(5):z=.050+.0165*i;h=.099-.0125*i;q.append(tube(cr([(-.026,h-.014,z),(-.010,h+.001,z+.004),(.010,h+.001,z-.002),(.026,h-.014,z)],8),.0030,sole,raw_=True,k=5,w=W))
    for s_ in(1,-1):q.append(tube(cr([(s_*.0455,.030,.075),(s_*.0465,.052,.040),(s_*.0455,.066,.0),(s_*.040,.060,-.045)],14),.0034,acc,raw_=True,k=5,flat=.5,w=W))
    return P+xf(q,M,o)
def rbox(x,y,z,h,r):
    d=[np.abs(q)-(k-r) for q,k in zip((x,y,z),h)];return np.sqrt(sum(np.maximum(q,0)**2 for q in d))+np.minimum(np.maximum(np.maximum(d[0],d[1]),d[2]),0)-r
SYM=dict(int_=[[(.30,.80),(.24,.96),(.10,1.0),(.02,.78),(0,0),(-.02,-.78),(-.10,-1.0),(-.24,-.96),(-.30,-.80)]],
 sig=[[(.46,.66),(.42,.92),(-.46,.92)],[(-.46,.92),(.12,.02),(-.48,-.92)],[(-.48,-.92),(.44,-.92),(.50,-.64)]],
 pi=[[(-.66,.46),(-.52,.70),(.0,.72),(.66,.74)],[(-.24,.70),(-.26,.0),(-.34,-.62),(-.52,-.78)],[(.26,.70),(.24,-.2),(.30,-.68),(.54,-.70)]],
 inf=[[(0,0),(.30,.28),(.62,.30),(.80,0),(.62,-.30),(.30,-.28),(0,0),(-.30,.28),(-.62,.30),(-.80,0),(-.62,-.30),(-.30,-.28),(0,0)]],
 rt=[[(-.80,-.10),(-.62,.06)],[(-.62,.06),(-.32,-.84)],[(-.32,-.84),(.02,.84)],[(.02,.84),(.86,.84)]],
 lam=[[(-.46,.92),(-.24,.86),(.10,0),(.50,-.92)],[(.06,.10),(-.52,-.92)]],
 dl=[[(0,.90),(-.74,-.76)],[(-.74,-.76),(.74,-.76)],[(.74,-.76),(0,.90)]],
 brL=[[(.28,1.),(-.20,1.)],[(-.20,1.),(-.20,-1.)],[(-.20,-1.),(.28,-1.)]],brR=[[(-.28,1.),(.20,1.)],[(.20,1.),(.20,-1.)],[(.20,-1.),(-.28,-1.)]])
def sym(k,s,mat='glow',r=.10,w=None,M=None,o=(0,0,0),kk=6):
    """ký hiệu toán dạng ống phát sáng trong mặt xy"""
    P=[]
    for L in SYM[k]:
        C=np.array([(x*s,y*s,0) for x,y in L]);C=cr(C,max(8,6*len(L))) if len(L)>2 else np.linspace(C[0],C[1],4);P.append(tube(C,r*s,mat,raw_=True,k=kk,w=w))
    return xf(P,M,o)
def emblem(c,n,up,s,w,ring='gold',core='glow',back='metal'):
    """phù hiệu tự chế: vành răng cưa, dấu tích phân và tia sét"""
    M=align(nrm(np.asarray(n,float)),up=tuple(up)) if 0 else None;z=nrm(np.asarray(n,float));y=np.asarray(up,float);y=nrm(y-(y@z)*z);x=np.cross(y,z);M=np.stack([x,y,z],1);P=[]
    a=np.linspace(0,2*math.pi,97);R=[]
    for i,q in enumerate(a):R.append(1.0 if (i%8) in(1,2,3,4) else .82)
    R=np.array(R);V=[(0,0,.10*s)]+[(math.cos(q)*r*s,math.sin(q)*r*s,.06*s) for q,r in zip(a[:-1],R[:-1])];t=[[0,1+i,1+(i+1)%96] for i in range(96)];p=Part(np.array(V),np.array(t),back,None,w);P.append(p)
    E=np.array([(math.cos(q)*r*s,math.sin(q)*r*s,.06*s) for q,r in zip(a,R)]);P.append(tube(E,.045*s,ring,raw_=True,k=5,w=w));P.append(ring3(.66*s,.035*s,ring,40,w=w,o=(0,0,.10*s)));P+=sym('int_',.50*s,core,.15,w,o=(0,0,.15*s))
    for k in(1,-1):P.append(spike([(k*.24*s,k*.30*s,.12*s),(k*.40*s,k*.02*s,.13*s),(k*.30*s,k*.0*s,.13*s),(k*.46*s,-k*.32*s,.12*s)] if 0 else [(k*.30*s,k*.34*s,.12*s),(k*.40*s,0,.13*s),(k*.30*s,-k*.34*s,.12*s)],.050*s,.02*s,ring,n=6,ref=A(0,0,1),w=w,prof=lambda t:np.interp(t,[0,.5,1],[0,1,0])))
    return xf(P,M,np.asarray(c,float))
def glasses(b,f,mat='frame',lens='lens',s=1.,hw=.0330,hh=.0225,n=3.6):
    H=f.H;at=facefn(f);ex,ey=f.ex,f.ey-.0015;z0=float(at(np.array([ex]),np.array([ey]),0)[0][2]-H[2])+.0165;P=[];a=np.linspace(0,2*math.pi,41);sg=lambda q,p:np.sign(q)*np.abs(q)**(2/p)
    for k in(1,-1):
        X=k*ex+sg(np.cos(a),n)*hw*s;Y=ey+sg(np.sin(a),n)*hh*s;Z=z0-.30*np.maximum(0,abs(X)-ex)-.05*(Y-ey);C=np.stack([X,Y,Z],1)+H;P.append(tube(C,.0021,mat,raw_=True,k=7,w='head'));c=C[:-1].mean(0);V=np.vstack([c[None],C[:-1]]);t=np.array([[0,1+i,1+(i+1)%40] for i in range(40)]);t=t if k>0 or 1 else t[:,::-1];uv=np.vstack([[.5,.5],np.stack([.5+sg(np.cos(a[:-1]),n)*.5*k,.5+sg(np.sin(a[:-1]),n)*.5],1)]);P.append(Part(V,t,lens,uv,'head'))
        e=H+A(k*(ex+hw*s*.98),ey+.010,z0-.30*hw*s);P.append(tube(cr([e,e+A(k*.006,.001,-.010),H+A(k*.0800,ey+.008,.030),H+A(k*.0830,ey+.004,-.010),H+A(k*.0800,ey-.018,-.030)],18),.0021,mat,raw_=True,k=6,w='head'))
    P.append(tube(cr([H+A(ex-hw*s,ey+.007,z0),H+A(0,ey+.0125,z0+.002),H+A(-ex+hw*s,ey+.007,z0)],8),.0021,mat,raw_=True,k=6,w='head'));return P
def lenstex(out,c=(120,200,255)):
    from PIL import Image,ImageDraw,ImageFilter
    im=Image.new('L',(256,256),34);d=ImageDraw.Draw(im);d.polygon([(40,256),(120,0),(168,0),(88,256)],fill=120);d.polygon([(120,256),(200,0),(214,0),(134,256)],fill=84);im=im.filter(ImageFilter.GaussianBlur(3));q=Image.new('RGBA',(256,256),(*c,255));q.putalpha(im);q.save(out);return out
def denim(out,N=512,c='#2a4670'):
    r=np.random.default_rng(5);im=np.ones((N,N,3),np.float32)*hexf(c);y,x=np.mgrid[0:N,0:N];tw=.5+.5*np.sin((x+y)*2*math.pi/4.);n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),sigmaX=.6,sigmaY=5);L=cv2.resize(r.normal(size=(12,12)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC);im=im*(1+.20*(tw-.5)[...,None]+.55*n[...,None]+.12*L[...,None])+.05*np.clip(n,0,1)[...,None];cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
