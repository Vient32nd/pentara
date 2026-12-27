from common import *
from rig import Rig
def heart(c,n,up,s,mat='gem',bez='gold',w=None,dep=.42,rim=.0):
    """tim nổi khối; s = nửa bề ngang"""
    c=np.asarray(c,float);n=nrm(np.asarray(n,float));u=np.asarray(up,float);u=nrm(u-(u@n)*n);r=np.cross(u,n);a=np.linspace(0,2*math.pi,41)[:-1];x=16*np.sin(a)**3/16.;y=(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))/16.+.12;R=[(1.,0.),(.94,.34),(.74,.72),(.42,.94),(0.,1.)];V=[];k=len(a)
    for q,z in R[:-1]:V.append(c+(r*(x*q*s)[:,None]+u*(y*q*s)[:,None])+n*(z*dep*s))
    V=np.vstack(V+[c[None]+n*dep*s]);t=[]
    for i in range(len(R)-2):
        A0=i*k+np.arange(k);B0=i*k+(np.arange(k)+1)%k;t+=[np.stack([A0,B0,B0+k],1),np.stack([A0,B0+k,A0+k],1)]
    j=(len(R)-2)*k+np.arange(k);t.append(np.stack([j,(len(R)-2)*k+(np.arange(k)+1)%k,np.full(k,len(V)-1)],1));t=np.vstack(t);nn=np.cross(V[t[:,1]]-V[t[:,0]],V[t[:,2]]-V[t[:,0]])
    if (nn@n).sum()<0:t=t[:,::-1]
    P=[Part(V,t,mat,None,w)];vb=V[t]*1.;
    B=V[:k]-n*0.;P.append(tube(np.vstack([B,B[:1]]),s*.10,bez,raw_=True,k=6,w=w));V2=V-2*n*((V-c)@n)[:,None];P.append(Part(V2,t[:,::-1],mat,None,w));return P
def rose(c,d,s,mat='petal',mat2=None,w=None,seed=0,open_=1.,leaf=None):
    """bông hồng: cánh xếp xoắn; s = bán kính"""
    c=np.asarray(c,float);d=nrm(np.asarray(d,float));M=align(d);r=np.random.default_rng(seed);P=[];n=0
    for ring,(k,R0,h,tilt,wd) in enumerate(((3,.14,.62,.10,1.15),(4,.30,.66,.28,.95),(5,.50,.58,.52,.86),(6,.74,.42,.86,.84))):
        for i in range(k):
            a0=(i+ring*.37)/k*2*math.pi+r.uniform(-.12,.12);tl=tilt*open_
            def fn(u,v,a0=a0,R0=R0,h=h,tl=tl,wd=wd,ring=ring):
                q=(u-.5)*wd*2*math.pi/k*1.25*(1-.30*v**3);R=(R0*(.42+.58*(1-v)**.0*np.clip(v*1.3,.25,1)))*s;R=R+tl*s*.55*v**1.8+.05*s*np.sin(u*9+a0*3)*v**3;y=s*(h*np.sin(v*1.45)-.16*ring*.5)-s*.20*tl*v**3*1.2;y=y+s*.05*np.cos((u-.5)*2*math.pi)*v**2;return np.stack([np.sin(a0+q)*R,y,np.cos(a0+q)*R],-1)
            p=plate(fn,mat2 if (mat2 and (ring+i)%2) else mat,mat,tw=0,th=s*.02,nu=5,nv=4,out=('c',0,-s*.5,0),back=True,backmat=mat,w=w,wall=False,name='petal',tone=lambda u,v:.45+.60*v);P.append(xf(p,M,c))
    if leaf:
        for i in range(4):a=i/4*2*math.pi+.3;q=M@A(math.sin(a),-.15,math.cos(a));P.append(spike([c-d*s*.15,c+q*s*.75-d*s*.12,c+q*s*1.25-d*s*.35],s*.24,s*.05,leaf,n=7,ref=d,w=w,prof=lambda t:np.interp(t,[0,.35,1],[.3,1,0])))
    return P
def bowp(L=.80,mat='metal',trim='gold',string='glow',grip_='leather',W='@weapon',wd=.022,rec=.15,extra=None):
    """cung hồi cong, gốc = chỗ nắm, dây ở phía -z"""
    P=[]
    for s_ in(1,-1):
        C=cr([(0,0,0),(0,s_*.10*L/.8,.030),(0,s_*.27*L/.8,.070),(0,s_*.46*L/.8,.030),(0,s_*.62*L/.8,-.085),(0,s_*.72*L/.8,-rec),(0,s_*.79*L/.8,-rec+.01),(0,s_*.84*L/.8,-rec+.075)],44);P.append(spike(C,wd,.0125,mat,edge=trim,n=44,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.12,.3,.7,1],[.8,1.05,1.,.62,.10])))
        for i in(5,13,22,31):P.append(ring3(wd*.92*np.interp(i/43,[0,.12,.3,.7,1],[.8,1.05,1.,.62,.10])*1.12,.0036,trim,16,w=W,o=C[i],M=align(nrm(C[i+1]-C[i]))))
        if extra:P+=extra(s_,C,W)
        P.append(tube(np.array([[0,s_*.775*L/.8,-rec-.004],[0,s_*.38*L/.8,-rec-.006],[0,0,-rec-.008]]),.0022,string,n=6,k=5,w=W))
    P.append(tube(np.array([[0,-.075,0],[0,0,.004],[0,.075,0]]),.0165,grip_,n=8,k=12,w=W));return P
def tatter(b,a0,a1,y0,y1,**k):
    """vạt vải rách tả tơi"""
    d=dict(shape='bat',tip=.16,flare=.30,nf=2.2,amp=.018,off=.018,tw=.0035,ht=.0008,seed=3);d.update(k);return panel(b,a0,a1,y0,y1,**d)
def armcopy(b,parts,S,pose,node,o,sc=1.,mats=None):
    """chép nguyên cánh tay (da + giáp) theo tư thế mới thành cánh tay phụ gắn nút riêng; o: gốc vai mới"""
    R=Rig(b);W1=R.world(pose);W0=R.world(None);J=[JN.index(q+S) for q in('sh','el','ha')];out=[];sh=b.j['sh'+S]
    for p in parts:
        w=b.weights(p) if not isinstance(p.w,np.ndarray) else p.w
        if isinstance(p.w,str) and p.w.startswith('@'):continue
        k=w[:,J].sum(1);keep=k[p.t].min(1)>.55
        if not keep.any():continue
        q=p.copy();q.t=p.t[keep];q.m=np.asarray(p.m,object)[keep];u=np.unique(q.t);mp=-np.ones(len(p.v),int);mp[u]=np.arange(len(u));v=p.v[u];ww=w[u][:,J];ww=ww/np.maximum(ww.sum(1,keepdims=True),1e-6);X=np.zeros((len(u),3))
        for i,jn in enumerate(J):
            n=JN[jn];M=W1[n]@np.linalg.inv(W0[n]);X+=ww[:,i:i+1]*((np.c_[v,np.ones(len(v))]@M.T)[:,:3])
        q.v=(X-sh)*sc+np.asarray(o,float);q.t=mp[q.t];q.uv=p.uv[u];q.w=node;q.tone=np.asarray(p.tone)[u] if isinstance(p.tone,np.ndarray) and len(p.tone)==len(p.v) else p.tone;q.sway=np.zeros(len(u));
        if mats:q.m=np.array([mats.get(x,x) for x in q.m],object)
        out.append(q)
    return out
def eyetex2(out,c='#2f7fe0',c2='#ffe9a0',white=(.98,.96,.93),pw=.17,ph=.17,vein=.55):
    """nhãn cầu con ngươi tròn, tia vàng quanh"""
    N=256;Y,X=np.mgrid[0:N,0:N];u=(X+.5)/N*2-1;v=(Y+.5)/N*2-1;r=np.hypot(u,v);th=np.arctan2(v,u);im=np.ones((N,N,3))*np.array(white);ve=np.clip(np.sin(th*17+np.sin(r*9)*2)-.92,0,1)*8*smooth(.6,.95,r)*vein;im=im*(1-ve[...,None]*[.0,.45,.45]);C,L=hexf(c),hexf(c2);R=.60;q=np.clip(r/R,0,1);fib=.5+.5*np.sin(th*37+q*5)*.6+.2*np.sin(th*83);ir=C*(.40+.80*q[...,None])*(.72+.56*fib[...,None]);ir=ir+(L-ir)*(np.exp(-((q-.40)/.15)**2)*(.70+.35*fib))[...,None].clip(0,1);ir=ir*(1-smooth(.84,1.,q)[...,None]*.88);m=smooth(R+.01,R-.01,r)[...,None];im=im*(1-m)+ir*m;p=smooth(1.05,.95,np.hypot(u/pw,v/ph))[...,None];im=im*(1-p)+np.array([.03,.02,.05])*p;h=smooth(1.1,.8,np.hypot((u+.20)/.11,(v+.22)/.09))[...,None];im=np.clip(im+h,0,1);cv2.imwrite(out,(im[:,:,::-1]*255).astype(np.uint8));return out

def legrest(d,up=0):
    """ma trận ba đốt chân nhện lúc đứng yên (trùng công thức trong game)"""
    B=np.array(d['b'],float);F=np.array(d['f'],float);l1,l2,l3=d['l'];o=(F-B)*[1,0,1];o=nrm(o);K=B+o*l1*.80+A(0,l1*.60,0);n=F-K;q=np.linalg.norm(n);n=n/q;q=np.clip(q,abs(l2-l3)+.02,(l2+l3)*.998);ca=np.clip((l2*l2+q*q-l3*l3)/(2*l2*q),-1,1);sa=math.sqrt(1-ca*ca);u=np.array([o[0]*.55,1,o[2]*.55]);u=nrm(u-n*(u@n));m=K+n*l2*ca+u*l2*sa;e=m+nrm(F-m)*l3;out=[]
    for a,b in((B,K),(K,m),(m,e)):
        z=nrm(b-a);x=nrm(np.cross(A(0,1,0),z));y=np.cross(z,x);M=np.eye(4);M[:3,0],M[:3,1],M[:3,2],M[:3,3]=x,y,z,a;out.append(M.round(5).tolist())
    return out

def togapatch(b,top,bot,pin,off=.014,amp=.013,n=17,seed=1,bend=1.6,mat='cloth',lin='lining',trim='gold',tw=.0065,nu=54,nv=26,sides='t',out='y',w='body',name='toga',lift_=.012):
    """vải vắt chéo ôm thân: nếp gấp toả ra từ điểm ghim trên vai, võng nhẹ theo sức nặng; đường biên cho theo (góc, cao)"""
    T=b.torso;f=coons(Curve(top),Curve(bot),None);xp,yp=pin
    def g(u,v):
        q=f(u,v);da=(q[...,0]-xp);X=da*D2*.16;Y=yp-q[...,1];r=np.hypot(X,Y);ph=np.arctan2(X,np.maximum(Y,-.2))+bend*r*np.sign(np.mean(np.asarray(bot)[:,0])-xp)*.25;s_=np.sin(n*ph+.7*np.sin(ph*4+seed)+.35*np.sin(r*13+seed));rd=np.clip(.5+.5*s_,0,1)**1.35*2-.85;k=smooth(.02,.26,r)*(.55+.45*np.sin(ph*7+seed*2)**2);return T(q[...,0],q[...,1],off+amp*rd*k+amp*.75*k+lift_*smooth(58,96,abs((q[...,0]+180)%360-180)))
    P=plate(g,mat,TRC.get(trim,trim),tw=tw,ht=.0014,th=.0024,gap=.003,gd=.0006,nu=nu,nv=nv,sides=sides,out=out,back=True,backmat=lin,w=w,name=name,tone=lambda u,v:.80+.24*np.sin(v*math.pi)**.5);return [P],g
def hairtop(h,hp):
    """bán kính ngoài của mái tóc theo hướng nhìn từ tâm đầu"""
    o=h.H+A(0,.095,.015);V=np.vstack([p.v for p in hp])-o;R=np.linalg.norm(V,axis=1);U=V/np.maximum(R,1e-6)[:,None]
    def f(az,el):
        p,d=h.scalp(az,el);k=(U@d)>math.cos(6.5*D2);r=np.percentile(R[k],84) if k.sum()>6 else 0;return o+d*max(r,(p-o)@d+.010),d
    return f
def laurel(h,n=14,el=(40,30),gap=13,L=.046,wd=.0125,mat='gold',mat2=None,berry='gem',lift=.004,w='head',end=172,hp=None):
    """vòng nguyệt quế: hai nhánh lá chạy từ gáy ra trước trán, lá xếp đôi gối nhau"""
    P=[];r=np.random.default_rng(4);S=hairtop(h,hp) if hp else h.scalp
    for s_ in(1,-1):
        az=np.linspace(end,gap,n);C=[];D_=[]
        for i,a in enumerate(az):p,d=S(s_*a,lerp(el[1],el[0],1-a/180.));C.append(p+d*lift);D_.append(d)
        C=np.array(C);C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4;C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4;P.append(tube(C,.0036,mat,raw_=True,k=6,taper=lambda t:1-.5*t,w=w))
        for i in range(n-1):
            t=nrm(C[min(n-1,i+1)]-C[max(0,i-1)]);d=D_[i];d=nrm(d-(d@t)*t);u=nrm(np.cross(t,d));k=1-.24*(i/(n-1))
            for sd,tl in((1,.66),(-1,.66),(0,.10)):
                a=nrm(t*(1-.25*abs(sd))+u*sd*tl+d*(.30 if sd else .46));l=L*k*r.uniform(.92,1.08)*(1 if sd else .9);p=C[i]+d*(.002 if sd else .005);P.append(spike([p,p+a*l*.5+d*l*.07,p+a*l],wd*k,.0030,mat2 or mat,edge=mat,n=11,ref=d,w=w,prof=lambda t:np.interp(t,[0,.12,.45,.75,1],[.22,.60,1.,.72,.02])))
            if berry and i%3==1:q=C[i]+D_[i]*.013+u*.006;P+=gem(q,D_[i],u,.0050,.0050,berry,mat,'oval',w=w)
    return P

def ball(o,r,mat='bead',w=None,n=18,**k):
    """hạt tròn trơn"""
    t=np.linspace(-math.pi/2,math.pi/2,9);return lathe([(math.cos(a)*r,math.sin(a)*r) for a in t],mat,n,o=o,w=w,**k)
def beads(b,n,r,A0,y0,drop,p=4,off=.034,mats=('bead','gold'),every=6,w='chest',big=None):
    """tràng hạt quanh cổ: rủ trước ngực, vắt qua vai và gáy"""
    T=b.torso;P=[]
    for i in range(n):
        a=(i-(n-1)/2)/((n-1)/2)*A0;y=y0-drop*max(0,np.cos(a*D2*.60))**p;o=off+.030*float(smooth(50,95,abs(a)));q=T(np.array([a]),np.array([y+.018*float(smooth(60,110,abs(a)))]),o)[0];g=big and i==(n-1)//2;P.append(ball(q,r*(1.28 if g else 1),mats[1] if g or i%every==(n-1)//2%every else mats[0],w))
    return P
