"""drgkit.py: con rồng dùng chung (đầu, vảy, bờm của dragon.py) rút gọn rồi uốn theo đường cong để quấn quanh tướng"""
import numpy as np,sys,math
from common import *
import forge
def drg(c,X,S,W,cols,keep=.42,det=.42,lift=None,pre='d_'):
    """X: đường từ đuôi tới đầu; S: cỡ; cols: chất liệu -> (màu, kim loại, nhám[, phát sáng, màu sáng])"""
    import dragon as DR
    old=forge.LOD;DR.DET=det;forge.setlod(.42);P,_=DR.build(c.D);forge.setlod(old);DR.DET=1.;rg=np.random.default_rng(5)
    base=dict(scale=('#8f9fc4',.78,.25),skin=('#2c3654',.5,.4),belly=('#8d95ad',.55,.3),horn=('#d8cfb8',.35,.24),mane=('#7f98cc',.1,.34),manel=('#c6daff',.1,.34),fin=('#8ea8dc',.6,.24),eye=('#8fe0ff',0,.1,4.2,'#58c4ff'),maw=('#6a1a2c',0,.4),tooth=('#fbf6ea',0,.2),dark=('#141a30',.3,.7),gold=('#eec27a',1,.2));base.update(cols)
    for k,v in base.items():c.M[pre+k]=pmat(pre+k,v[0],v[1],v[2],coat=.7 if k in('scale','horn','tooth') else 0,**({'emit':v[3],'ec':v[4]} if len(v)>4 else {}))
    X=np.asarray(X,float)[::-1];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))];Ls=np.linspace(0,s[-1],400);C=np.stack([np.interp(Ls,s,X[:,i]) for i in range(3)],1)
    for _ in range(3):C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
    T=-np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];m=C.mean(0);U=np.zeros_like(C)
    for i in range(len(C)):
        g=C[i]-m;g[1]=0;w=(lift(i/399) if lift else .55);u=nrm(g)*w+A(0,1,0) if np.linalg.norm(g)>1e-4 else A(0,1,0);u=u-T[i]*(u@T[i]);U[i]=nrm(u)
    for _ in range(12):U[1:-1]=(U[:-2]+U[1:-1]*2+U[2:])/4
    U/=np.linalg.norm(U,axis=1)[:,None];R=np.cross(U,T);k_=s[-1]/(S*13.3);out=[]
    for p in P:
        mt=p.m if isinstance(p.m,str) else str(np.asarray(p.m).ravel()[0])
        if mt in('mane','manel') and rg.random()>keep and np.ptp(p.v[:,2])>.30 and getattr(p,'name','')=='' :continue
        v=p.v;z=-v[:,2]*S;z0=max(0.,float(z.min()));big=getattr(p,'name','') in('tube','scales','belly');z0=2.62*S if 1.7*S<z0<4.4*S and mt not in('mane','manel') and abs(v[:,0]).mean()>.27 else 7.95*S if 7.0*S<z0<9.8*S and mt not in('mane','manel') and abs(v[:,0]).mean()>.27 else z0;sz=np.where(z>0,z*k_ if big else z0*k_+(z-z0),0);f=lambda Q:np.stack([np.interp(sz,Ls,Q[:,i]) for i in range(3)],1);p.v=f(C)+f(R)*(v[:,0]*S)[:,None]+f(U)*(v[:,1]*S)[:,None]+T[0]*np.where(z<0,-z,0)[:,None]
        p.m=pre+p.m if isinstance(p.m,str) else np.array([pre+str(q) for q in np.asarray(p.m,object)],object);p.w=W
        if hasattr(p,'sway') and isinstance(p.sway,np.ndarray):p.sway=p.sway*.35
        out.append(p)
    return out
