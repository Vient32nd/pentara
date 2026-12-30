"""tóc mềm: lọn mảnh, chẻ ngôi lệch, mái vắt ngang nhiều lớp dài ngắn khác nhau, có đung đưa"""
from q12 import *
import common
from common import facefn
def softbang(h,f,part=1,ye=.050,seed=3,mid=False,long=.0,off=.012):
    """mái chẻ lệch: từ ngôi (x=part*.022) vắt sang hai bên, cong chữ S, ngọn hất nhẹ"""
    at=facefn(f);r=np.random.default_rng(seed);out=[];x0=0. if mid else part*.024
    for layer,(m,wd,lift) in enumerate(((11,.0125,.010),(8,.0085,.016),(7,.0048,.021))):
        for side in(-1,1):
            big=mid or side!=part;n=m if big else max(4,int(m*.6))
            for i in range(n):
                u=(i+r.uniform(.1,.9))/n                      # 0 sát ngôi .. 1 thái dương
                xe=side*(np.interp(u,[0,.5,1],[.018,.060,.094] if big else [.020,.058,.094]))+x0*.55*(1-u);y=ye+.030*(1-u)**2-(.085+long)*u**2.2+r.uniform(-.010,.010)
                az=np.degrees(np.arctan2(x0*(1-u)+side*u*.062,.085))
                xm=x0*(1-u)*.9+side*np.interp(u,[0,1],[.010,.070]);P=[h.scalp(az*.5+np.degrees(x0/.12)*.5,86)[0]+A(0,.008,0)]
                for k,e,q in((.80,74,.016),(.95,61,.021),(1.,51,.021)):p,d=h.scalp(az*k,e);P.append(p+d*(q+lift*.35))
                P+=[at(np.array([xm]),np.array([.116]),off+lift)[0],at(np.array([lerp(xm,xe,.42)+side*.005]),np.array([lerp(.116,y,.45)]),off+lift*.9)[0],at(np.array([lerp(xm,xe,.86)+side*.004]),np.array([lerp(.116,y,.82)]),off+lift*.7)[0]]
                e_=at(np.array([np.clip(xe,-.092,.092)]),np.array([y]),off*.9+lift*.6)[0];P.append(e_+A(side*r.uniform(-.002,.012),0,r.uniform(0,.006)))
                for q in h.clump(cr(P,30),wd*r.uniform(.85,1.2),2 if layer==0 else 1,spread=.9,sway=False,root=.45,tip=1.25,flat=.24):
                    n_=len(q.v);v=q.v[:,1]-h.H[1];q.sway=np.clip((.095-v)/.20,0,.42)**1.2;out.append(q)
    return out
def wisps(h,L,seed=9,n=12,mat='hair'):
    """sợi tơ mảnh nổi trên lớp tóc, làm viền tóc bớt cứng"""
    r=np.random.default_rng(seed);o=[]
    for i in range(n):
        az=r.uniform(75,285);e=r.uniform(-5,38);p,d=h.scalp(az,e,.012);t=A(0,-1.2,0);l=L*r.uniform(.5,1.)
        C=h.flow(p,nrm(d*.22+t),l,n=16,grav=.70,off=.018,boff=.040,wave=.010,wf=1.3,ph=r.uniform(0,6));o.append(h.lock(C,.0036*r.uniform(.8,1.4),mat=mat,flat=.4,tip=1.1))
    return o
def sM(c,cols,L=.13,part=1,ye=.050,seed=3,mid=False,**k):
    kw=dict(w=.0165,grav=.22,wave=.014,up=.75,back=-.7,bk=-.12,sp=.6);kw.update(k);h=hM(c,cols,L=L,bang=None,**kw);c.P+=softbang(h,c.f,part,ye,seed,mid);c.P+=wisps(h,max(.09,min(L*.8,.30)),seed);return h
def sF(c,cols,L=.8,part=1,ye=.050,seed=3,mid=False,**k):
    kw=dict(w=.0170,wave=.040,wf=1.7);kw.update(k);h=hF(c,cols,L=L,bang=None,**kw);c.P+=softbang(h,c.f,part,ye,seed,mid,long=.02);c.P+=wisps(h,min(.34,L*.42),seed,14);return h
