"""Khối tạc bằng trường khoảng cách, dùng chung cho mặt nạ, sói, rắn, sọ (dựng lại 27/12)"""
from more import *
import numpy as np,math
from skimage.measure import marching_cubes as _mc
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def E_(x,y,z,c,r):
    p=[(q-c_)/r_ for q,c_,r_ in zip((x,y,z),c,r)];k0=np.sqrt(sum(q*q for q in p));k1=np.sqrt(sum((q/r_)**2 for q,r_ in zip(p,r)));return k0*(k0-1)/np.maximum(k1,1e-6)
def Cp(x,y,z,a,b,ra,rb):
    a=np.asarray(a,float);b=np.asarray(b,float);d=b-a;h=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/max(1e-9,d@d),0,1);return np.sqrt((x-a[0]-h*d[0])**2+(y-a[1]-h*d[1])**2+(z-a[2]-h*d[2])**2)-(ra+(rb-ra)*h)
def tri(uv,V,s=2.):return np.stack([V[:,0]*s+V[:,2]*s*.5,V[:,1]*s],1)
def sculpt(fn,lo,hi,h,mat,w='chest',o=(0,0,0),M=None,uvs=2.,tone=None,name='sculpt'):
    ax=[np.arange(a,b+h,h) for a,b in zip(lo,hi)];X,Y,Z=np.meshgrid(*ax,indexing='ij');d=np.pad(np.asarray(fn(X,Y,Z)),1,constant_values=h);V,T,_,_=_mc(d,0.,spacing=(h,)*3);V=V-h+np.array(lo,float);T=T[:,::-1]
    c=V[T].mean(1);n=nrm(np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]));e=c+n*h*.3
    if np.median(fn(e[:,0],e[:,1],e[:,2])-fn(c[:,0],c[:,1],c[:,2]))<0:T=T[:,::-1]
    tn=np.full(len(V),1.) if tone is None else np.full(len(V),float(tone)) if np.isscalar(tone) else np.asarray(tone(V),float)*np.ones(len(V));uv=tri(None,V,uvs)
    if M is not None:V=V@np.asarray(M,float).T
    return Part(V+np.asarray(o,float),T,mat,uv%1.0 if 0 else uv,w,name=name,tone=tn)
def skull(o,s,mat='bone',eye='eyeg',w='hips',tooth=None,res=.0052):
    f=lambda x,y,z:smax(smax(smin(smin(E_(x,y,z,(0,.045,-.015),(.078,.080,.092)),E_(x,y,z,(0,-.030,.030),(.050,.050,.050)),.03),Cp(abs(x),y,z,(.058,-.004,.035),(.066,.0,-.02),.014,.012),.015),-E_(abs(x),y,z,(.032,.012,.074),(.021,.019,.034)),.006),-E_(x,y,z,(0,-.020,.082),(.011,.017,.020)),.005)
    h=res/max(s,.3)*.6;P=[sculpt(f,(-.10,-.10,-.13),(.10,.14,.11),h,mat,w),sculpt(lambda x,y,z:smax(Cp(abs(x),y,z,(.044,-.072,-.005),(.012,-.098,.058),.014,.016),-9+0*x,.01),(-.08,-.13,-.04),(.08,-.04,.10),h,mat,w)]
    for k in(1,-1):P.append(ball((k*.031,.012,.056),.009,eye,w,12))
    for i in range(8):x=(i-3.5)*.0095;P+=[spike([A(x,yy,.070-abs(x)*.35),A(x,yy+dy*.5,.073-abs(x)*.35),A(x,yy+dy,.070-abs(x)*.35)],.0044,.0040,tooth or mat,n=5,ref=A(1,0,0),w=w) for yy,dy in((-.062,-.013),(-.086,.012))]
    for p in P:p.v=p.v*s+np.asarray(o,float)
    return P
