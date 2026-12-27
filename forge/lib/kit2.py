from kit import *
def lathe(prof,mat='gold',n=40,o=(0,0,0),M=None,w=None,name='',trimrows=None,trim='gold',sc=(1,1),tone=1.,wob=None):
    P=np.asarray(prof,float);n=n if LOD_()>=1 else max(16,int(n*.6));a=np.linspace(0,2*math.pi,n+1);r=P[:,0][:,None]*(np.ones_like(a) if wob is None else wob(a));V=np.stack([np.sin(a)*r*sc[0],np.repeat(P[:,1][:,None],n+1,1),np.cos(a)*r*sc[1]],-1);k=len(P);I=np.arange(k*(n+1)).reshape(k,n+1);a_,b_,c_,d_=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];q=np.stack([np.stack([a_,b_,c_],-1),np.stack([a_,c_,d_],-1)],2);m=np.full((k-1,n,2),mat,object)
    if trimrows:
        for i in trimrows:m[i]=trim
    v=V.reshape(-1,3);t=q.reshape(-1,3);m=m.reshape(-1);ar=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1);t,m=t[ar>1e-11],m[ar>1e-11];cy=P[:,1].mean();nn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    # hướng theo biên dạng (thứ tự điểm đi lên = mặt ngoài)
    i=np.argmax(P[:,0]);
    if (nn*v[t[:,0]]*[1,0,1]).sum()<0:t=t[:,::-1]
    p=Part(v,t,m,np.stack(np.broadcast_arrays(a[None]/(2*math.pi),np.linspace(0,1,k)[:,None]),-1).reshape(-1,2),w,0,tone,name);xf(p,M,o);return p
def Rm(rx=0,ry=0,rz=0):return rotz(rz*D2)@roty(ry*D2)@rotx(rx*D2)
def align(d,up=(0,0,1)):
    """ma trận đưa +y về hướng d"""
    y=nrm(np.asarray(d,float));u=np.asarray(up,float);z=u-(u@y)*y
    if np.linalg.norm(z)<1e-4:z=A(1,0,0)-y[0]*y
    z=nrm(z);x=np.cross(y,z);return np.stack([x,y,z],1)
def gearp(r,n=10,th=.02,hole=.55,mat='gold',spokes=5,tooth=.16,w=None,o=(0,0,0),M=None):
    """bánh răng trong mặt xy"""
    k=n*8;a=np.arange(k)/k*2*math.pi;q=np.mod(np.arange(k),8);R=r*np.where(q<3,1+tooth,1.);R=np.where((q==3)|(q==7),r*(1+tooth*.0),R);ri=np.full(k,r*hole);out=np.stack([np.cos(a)*R,np.sin(a)*R],1);inn=np.stack([np.cos(a)*ri,np.sin(a)*ri],1);V=[];b=.12*th
    for ring,z,s in((out,th/2-b,1),(out*.985,th/2,1),(inn*1.03,th/2,1),(inn,th/2-b,1),(inn,-th/2+b,1),(inn*1.03,-th/2,1),(out*.985,-th/2,1),(out,-th/2+b,1)):V.append(np.column_stack([ring,np.full(k,z)]))
    V=np.vstack(V);t=[]
    for i in range(8):
        A0=i*k+np.arange(k);B0=i*k+(np.arange(k)+1)%k;j=(i+1)%8;C0=j*k+(np.arange(k)+1)%k;E0=j*k+np.arange(k);t+=[np.stack([A0,B0,C0],1),np.stack([A0,C0,E0],1)]
    t=np.vstack(t);p=Part(V,t,mat,None,w);c=V[t].mean(1);nn=np.cross(V[t[:,1]]-V[t[:,0]],V[t[:,2]]-V[t[:,0]]);f=np.stack([c[:,0]*0,c[:,1]*0,c[:,2]],1)
    if (nn*f).sum()<0:p.t=p.t[:,::-1]
    ps=[p]
    for i in range(spokes):a=i/spokes*2*math.pi;d=A(math.cos(a),math.sin(a),0);ps.append(tube([d*r*.12,d*r*hole*1.02],r*.055,mat,n=5,k=6,w=w))
    if spokes:ps.append(lathe([(0,-th*.6),(r*.14,-th*.6),(r*.17,0),(r*.14,th*.6),(0,th*.6)],mat,16,M=Rm(90),w=w))
    return xf(ps,M,o)
def ring3(r,rt,mat='gold',n=72,flat=1.,w=None,o=(0,0,0),M=None,sec=None):
    n=n if LOD_()>=1 else int(n*.6);a=np.arange(n)/n*2*math.pi;C=np.stack([np.cos(a)*r,np.sin(a)*r,0*a],1);p=sweep(C,np.full(n,rt),sec if sec is not None else circ(7 if LOD_()>=1 else 5,fy=flat),mat,closed=True,ref=A(0,0,1),w=w);return xf(p,M,o)
def star(r,r2,n=5,th=.01,mat='gold',w=None,o=(0,0,0),M=None,rot=90):
    """sao nổi khối, mặt xy"""
    k=n*2;a=np.arange(k)/k*2*math.pi+rot*D2;R=np.where(np.arange(k)%2==0,r,r2);V=np.vstack([np.stack([np.cos(a)*R,np.sin(a)*R,0*a],1),[[0,0,th],[0,0,-th]]]);t=[[i,(i+1)%k,k] for i in range(k)]+[[(i+1)%k,i,k+1] for i in range(k)];vv=V[np.array(t).ravel()];return xf(Part(vv,np.arange(len(vv)).reshape(-1,3),mat,None,w),M,o)
# ---------------------------------------------------------------- vũ khí (gốc = chỗ nắm, +y = mũi)
def grip(L=.2,r=.0135,mat='leather',trim='gold',w='@weapon',pommel='gem'):
    out=[tube([[0,-L*.55,0],[0,L*.45,0]],r,mat,n=4,k=9,w=w)]
    for i in range(7):y=-L*.5+L*.93*i/6;out.append(ring3(r*1.06,r*.20,trim,20,w=w,o=(0,y,0),M=Rm(90)))
    out.append(lathe([(0,-.020),(.012,-.016),(.019,0),(.014,.014),(.010,.02)],trim,18,o=(0,-L*.55-.008,0),w=w))
    if pommel:out+=gem(A(0,-L*.55-.022,0),A(0,-1,0),A(0,0,1),.010,.010,pommel,trim,'oval',w=w)
    return out
def sword(L=.95,wd=.030,kind='long',mat='steel',edge='edge',trim='gold',gemm='gem',glow=None,w='@weapon',g=.2,guard='wing',curve=0,handle='leather',pom='gem'):
    out=grip(g,mat=handle,trim=trim,w=w,pommel=pom);y0=g*.45+.012
    if kind=='kat':
        t=np.linspace(0,1,26);C=np.stack([0*t,y0+L*t,-curve*(t**2)],1);p=np.where(t<.93,1.-.12*t,(1-t)/.07*.89);sec=np.array([[.0,.55],[.30,.40],[.24,-.35],[0,-1.05],[-.24,-.35],[-.30,.40]]);rr=np.maximum(p,.02);out.append(sweep(C,np.stack([np.full(26,.0095)*rr**.4,wd*.55*rr],1),sec,mat,ref=A(0,0,-1),w=w,mats=[mat,edge,edge,edge,edge,mat]));out.append(lathe([(.008,-.004),(.036,-.0035),(.040,0),(.036,.0035),(.008,.004)],trim,28,o=(0,y0-.006,0),w=w,sc=(.85,1.15)))
        return out
    prof={'long':lambda t:np.interp(t,[0,.06,.12,.80,1],[.9,1.05,1,.72,.0]),'rapier':lambda t:np.interp(t,[0,.1,1],[1,.8,.0]),'great':lambda t:np.interp(t,[0,.05,.14,.2,.75,.88,1],[.8,1.25,1.0,1.05,1.25,1.0,.0])}[kind]
    out.append(spike([[0,y0,0],[0,y0+L*.5,0],[0,y0+L,0]],wd,wd*.27,mat,edge=edge,n=26,ref=A(0,0,1),prof=prof,w=w))
    if glow:out.append(spike([[0,y0+.03,0],[0,y0+L*.4,0],[0,y0+L*.74,0]],wd*.17,wd*.33,glow,n=14,ref=A(0,0,1),prof=lambda t:np.interp(t,[0,.1,.9,1],[.3,1,.8,0]),w=w))
    if guard=='wing':
        for s in(1,-1):
            out.append(spike([[s*.008,y0-.010,0],[s*.055,y0-.004,0],[s*.095,y0+.030,0],[s*.105,y0+.075,0]],.015,.010,trim,n=14,ref=A(0,0,1),w=w));out.append(spike([[s*.010,y0-.012,0],[s*.045,y0-.030,0],[s*.070,y0-.028,0]],.010,.007,trim,n=9,ref=A(0,0,1),w=w))
    if guard=='swept':
        for s in(1,-1):
            c,_=eul((s*.012,y0-.02),90-s*78,.17,1.5,s*1,n=18);out.append(tube(np.column_stack([c,0*c[:,0]]),.0042,trim,raw_=True,k=7,taper=lambda t:1-.45*t,w=w))
        a=np.linspace(-.1,1.05,18)*math.pi;out.append(tube(np.stack([np.sin(a)*.055,y0-.10+np.cos(a)*.11,0*a],1),.0042,trim,raw_=True,k=7,w=w));out.append(lathe([(.010,-.01),(.030,-.004),(.044,.008),(.040,.012),(.012,.006)],trim,26,o=(0,y0-.008,0),w=w))
    if gemm:
        for z in(1,-1):out+=gem(A(0,y0+.004,z*.010),A(0,0,z),A(0,1,0),.011,.015,gemm,trim,'rhomb',w=w)
    return out
def dagger(L=.34,mat='steel',edge='edge',trim='gold',glow='glow',w='@weapon',hook=.05):
    out=grip(.13,.0115,'leather',trim,w,None);y=.066;out.append(spike([[0,y,0],[hook*.35,y+L*.45,0],[-hook*.2,y+L,0]],.027,.0065,mat,edge=edge,n=18,ref=A(0,0,1),prof=lambda t:np.interp(t,[0,.08,.3,.7,1],[.6,1.1,.85,.8,0]),w=w));out.append(spike([[.0,y+.02,0],[hook*.35,y+L*.42,0],[hook*.05,y+L*.75,0]],.0045,.0085,glow,n=10,ref=A(0,0,1),w=w))
    for s in(1,-1):out.append(spike([[s*.004,y-.004,0],[s*.040,y+.002,0],[s*.062,y+s*.032,0]],.010,.008,trim,n=9,ref=A(0,0,1),w=w))
    return out
def staff(L=1.75,r=.0125,mat='gold',trim='gold',w='@weapon',base=.42,rings=4,wood=False):
    y0=-L*base;y1=L*(1-base);n=14;t=np.linspace(0,1,n);C=np.stack([0*t,lerp(y0,y1,t),0*t],1)
    if wood:q=np.random.default_rng(2);C[1:-1,0]+=q.normal(0,.006,n-2);C[1:-1,2]+=q.normal(0,.006,n-2);C=cr(C,40)
    out=[tube(C,r,mat,raw_=True,k=9,w=w)]
    for i in range(rings):
        y=lerp(y0+.05,y1-.04,i/max(1,rings-1));out.append(lathe([(r*.9,-.016),(r*1.5,-.012),(r*1.75,0),(r*1.5,.012),(r*.9,.016)],trim,16,o=(0,y,0),w=w))
    out.append(spike([[0,y0,0],[0,y0-.05,0],[0,y0-.12,0]],r*1.5,r*1.5,trim,n=8,ref=A(0,0,1),w=w));return out,y1
# ---------------------------------------------------------------- đầu: mặt nạ, mũ, vương miện, mũ trùm
def facefn(f,off=.004,wide=1.0):
    """mặt ôm khuôn mặt theo toạ độ đầu (x,y)"""
    P=f.P['skin'];tr=bvh(P['v'],P['t']);H=f.H;az=lambda x:np.asarray(x)
    def at(x,y,o=off):
        x=np.asarray(x,float);y=np.asarray(y,float);sh=x.shape;out=np.empty((x.size,3));o=np.broadcast_to(np.asarray(o,float),sh).ravel()
        for i,(a,b_) in enumerate(zip(x.ravel(),y.ravel())):
            an=np.clip(a/.085,-1.25,1.25);d=A(math.sin(an),0,math.cos(an));c=A(0,b_,.012);h=tr.ray_cast(Vector(c+d*.3),Vector(-d),.4);out[i]=(np.array(h[0]) if h[0] is not None else c+d*.09)+d*o[i]
        return out.reshape(*sh,3)+H
    return at
def facepatch(f,top,bot,off=.004,mid=None,sharp_t=(),sharp_b=(),**k):
    at=facefn(f);g=coons(Curve(top,sharp_t),Curve(bot,sharp_b),Curve(mid) if mid is not None else None);cache={}
    U=np.linspace(0,1,33);Vv=np.linspace(0,1,25);UU,VV=np.meshgrid(U,Vv);Q=g(UU,VV);G=at(Q[...,0],Q[...,1],0*Q[...,0]+0 if 0 else off)
    from scipy.ndimage import gaussian_filter
    for i in range(3):G[...,i]=gaussian_filter(G[...,i],.8,mode='nearest')*.6+G[...,i]*.4
    def fn(u,v):
        c=[np.clip(v,0,1).ravel()*24,np.clip(u,0,1).ravel()*32];return np.stack([map_coordinates(G[...,i],c,order=1).reshape(u.shape) for i in range(3)],-1)
    return fn
def crown(b,f,n=9,h=.075,r=.092,y=.128,mat='gold',trim='gold',gemm='gem',front=1.6,a=150,kind='spike',tilt=-10,band=.018,sc=(1,1.16),back=0,wid=.0085):
    """vương miện ôm đầu; các mũi cao dần về trước"""
    H=f.H;M=Rm(tilt);W='head';ang=np.linspace(-a,a,n);C=lambda an,r_,yy:H+A(0,.0,-.002)+M@A(math.sin(an*D2)*r_*sc[0],y+yy,math.cos(an*D2)*r_*sc[1]);fn=lambda u,v:np.stack([C((q*2-1)*a,r+.003,(.5-z)*band) for q,z in zip(u.ravel(),v.ravel())]).reshape(*u.shape,3);out=[plate(fn,mat,trim,tw=.004,ht=.002,th=.003,nu=44,nv=3,out=('c',*(H+A(0,y,0))),back=True,backmat=mat,w=W)]
    for i,an in enumerate(ang):
        k=1-abs(an)/a;L=h*(.45+(front-.45)*k**1.6)*(1 if i%2==(n//2)%2 else .62)
        if kind=='spike':out.append(spike([C(an,r+.004,0),C(an,r+.010,L*.5),C(an,r+.004-back*L,L)],wid*(1.2 if i%2==(n//2)%2 else .85),.0055,mat,n=10,ref=lambda c,an=an:np.broadcast_to(M@A(math.sin(an*D2),0,math.cos(an*D2)),c.shape),w=W))
        elif kind=='ice':
            q=np.random.default_rng(i);out.append(spike([C(an,r,0),C(an+q.uniform(-3,3),r+.012,L*.55),C(an+q.uniform(-6,6),r+.016,L)],.0125*(1.1 if i%2==(n//2)%2 else .8),.011,mat,n=6,ref=lambda c,an=an:np.broadcast_to(M@A(math.sin(an*D2),0,math.cos(an*D2)),c.shape),prof=lambda t:np.interp(t,[0,.55,1],[.75,1,.0]),w=W))
    if gemm:out+=gem(C(0,r+.010,.002),M@A(0,.15,1),M@A(0,1,0),.0115,.0165,gemm,trim,'drop',w=W)
    return out
def hood(b,f,mat='cape',lin='lining',trim='gold',r=(.118,.150,.140),y=.085,z=-.012,open_=62,tail=.07,tw=.007,drop=.13,peak=.012,name='hood'):
    """mũ trùm: u quanh vành từ trái qua đỉnh sang phải, v từ vành ra sau gáy"""
    H=f.H;rx,ry,rz=r
    def fn(u,v):
        t=(u*2-1);th=t*158*D2;ph=(90-open_)*D2+v*(90+open_+.9)*D2;  # ph: góc từ trước (z+) ra sau
        k=np.sin(ph);c=np.cos(ph);x=np.sin(th)*rx*k;Y=np.cos(th)*ry*k;Z=rz*c;low=np.maximum(0,-np.cos(th));Y=Y-drop*low*(.94+.06*k);x=x*(1+.12*low);Y=Y+peak*np.exp(-(t/.10)**2)*(1-v)+.012*np.exp(-(t/.25)**2)*np.sin(np.minimum(1,v*1.6)*math.pi);Z=Z-tail*np.exp(-(t/.30)**2)*smooth(.45,1.,v)*np.maximum(0,np.cos(th));w=.0035*np.sin(t*16+v*4)*smooth(.1,.5,v);return H+np.stack([x+w,y+Y,z+Z+w],-1)
    return [plate(fn,mat,TRC.get(trim,trim),tw=tw*.8,ht=.0014,th=.0034,nu=66,nv=26,sides='t',out=('c',*(H+A(0,y,z))),back=True,backmat=lin,w=lambda v:_hw(b,v),name=name,tone=lambda u,v:.8+.25*(1-v))],fn
def _hw(b,v):
    H=b.j['head'];W=np.zeros((len(v),len(JN)));k=smooth(H[1]-.10,H[1]+.02,v[:,1]);W[:,JN.index('head')]=k;W[:,JN.index('chest')]=(1-k)*.8;W[:,JN.index('neck')]=(1-k)*.2;return W
def mantle(b,y0=None,L=.17,off=.030,mat='cape',lin='lining',trim='gold',n=7,tip=.05,tw=.006,flare=.05,a0=0,shape='point',nu=70,fil=None,r0=.012,w=None,full=1.26,lam=.085,soft=1.):
    """vạt trùm vai quanh cổ"""
    T=b.torso;Lv=levels(b);y0=(Lv['neck']+.015) if y0 is None else y0;J=b.j;sx=J['shL'][0]+.075
    def fn(u,v):
        a=(u-.5)*(360-2*a0)+180;s=abs(np.sin(a*D2));q=np.mod(u*n+.5,1);e=tip*(1-abs(q*2-1)) if shape=='point' else tip*abs(q*2-1)**2 if shape=='bat' else 0*u;p0=T(a,np.full_like(u,y0),r0);l=(L+e)*v;rx=lerp(.13,sx,smooth(0,.55,v));rz=.115+.055*smooth(0,.8,v)+off;x=np.sin(a*D2)*(rx+off+flare*np.maximum(0,v-.5));z=np.cos(a*D2)*(rz+flare*np.maximum(0,v-.4))-.012;y=y0-.012-l*(.45+.55*smooth(.25,.9,v))-.030*s**2*smooth(.2,.7,v)*0-.040*v*(1-s);k=smooth(0,.42,v)[...,None];p1=np.stack([x,y,z],-1);p=p0*(1-k)+p1*k;return p+(.004*np.sin(a*.35)*v)[...,None]*np.stack([np.sin(a*D2),0*a,np.cos(a*D2)],-1)
    def W(v):
        W=np.zeros((len(v),len(JN)));s=smooth(.10,.30,abs(v[:,0]))*.38;l=v[:,0]>0;W[:,JN.index('chest')]=1-s;W[:,JN.index('shL')]=s*l;W[:,JN.index('shR')]=s*(~l);return W
    trim=TRC.get(trim,trim);n2=12
    if soft and DR.ON:fn=DR.drape(fn,nu=150,nv=36,wrap=a0<=4,full=(1.05,1+(full-1)*soft),lam=lam,amp=.007,keep=.016,steps=420,body=None,seed=5,top=.2,floor=-9,bend=.12);nu=int(nu*1.7);n2=18
    P=[plate(fn,mat,trim,tw=tw,ht=.0012,th=.0030,nu=nu,nv=n2,sides='lrb' if a0>4 else 'b',out='y',back=True,backmat=lin,w=w or W,name='mantle',tone=lambda u,v:.72+.35*v)]
    if fil:P+=filig(fn,fil,r=.0016,h=.0042,mat='trimc',out='y',w=W)
    return P,fn
def bagsleeve(b,S='L',t0=.02,L=.30,D=.34,wd=.062,mat='cape',lin='lining',trim='gold',tw=.0055,seed=1,r0=.008,pw=1.55,amp=.006,nf=3,cut=.05,full=1.42,lam=.085,soft=1.):
    """tay áo thụng: ôm cẳng tay phía trên, phần túi dưới nặng dần và rủ theo trọng lực (khớp sl)"""
    F=b.limbs['fa'+S];Fo=fold(nf,amp,seed);rr=float(F.r(np.array([90.]),np.array([max(t0,.05)]))[0]);J=b.j;ha=J['ha'+S]
    def fn(u,v):
        a=u*359.99*D2;c=np.cos(a);s_=np.sin(a);bk=np.maximum(0,-c);R_s=rr+r0+(wd-rr)*v**1.1+Fo(u,v)*(.4+bk);R_t=rr+r0+.012*v;R_b=rr+r0+D*v**pw+Fo(u,v);x=np.sign(s_)*abs(s_)**np.where(c<0,.72,1.)*R_s;z=np.where(c>0,c*R_t,c*R_b);l=L*v*(1+cut*bk)-.0*bk
        return F.a+F.x*(t0*F.L)+F.x*l[...,None]+F.o*x[...,None]+F.f*z[...,None]
    def W(P):
        q=P-F.a;t=q@F.x;d=-(q@F.f)-rr-r0;k=smooth(.02,D*.55,d)*smooth(L*.15,L*.7,t-t0*F.L);w=np.zeros((len(P),len(JN)));w[:,JN.index('el'+S)]=1-k;w[:,JN.index('sl'+S)]=k;return w
    trim=TRC.get(trim,trim);n1,n2=52,18
    if soft and DR.ON:fn=DR.drape(fn,nu=112,nv=44,wrap=True,full=(1.10,1+(full-1)*soft),lam=lam,amp=.010,g=tuple(-9.8*F.f),keep=.007,steps=520,caps=DR.limbcap(b,S),coff=.007,floor=-9,seed=seed*3+(S=='L'),top=.3,selfd=.006,bend=.07,vk=1.03);n1,n2=96,26
    return [plate(fn,mat,trim,tw=tw,ht=.0010,th=.0022,nu=n1,nv=n2,sides='b',out=('c',*(F.a+F.d*.4)),back=True,backmat=lin,w=W,sway=lambda u,v:np.clip(np.maximum(0,-np.cos(u*2*math.pi))*v,0,1)*.35,name='sleeve',tone=lambda u,v:.70+.36*v)],fn
def sleeve(b,S='L',t0=.05,L=.42,r1=.13,mat='cloth',lin='lining',trim='gold',tip=.12,nf=5,amp=.006,tw=.0055,seed=1,up=False,bone=None,r0=.006,ov=0,full=1.34,lam=.07,soft=1.):
    """tay áo loe: u quanh tay, v từ khuỷu ra ngoài cổ tay"""
    F=b.limbs[('ua' if up else 'fa')+S];Fo=fold(nf,amp,seed);k=1 if S=='L' else -1
    def fn(u,v):
        a=u*359.99;q=F(a,np.full_like(u,t0),r0);r=float(F.r(np.array([90.]),np.array([t0]))[0]);d=np.cos(a*D2)[...,None]*F.f+np.sin(a*D2)[...,None]*F.o;bk=np.maximum(0,-np.cos((a-0)*D2));l=(L+tip*bk**1.5)*v;R=r+r0+(r1-r)*v**1.55*(1+.35*bk)+Fo(u,v);return F.a+F.d*t0+F.x*l[...,None]+d*R[...,None]-F.f*(.10*r1*v**2*0)[...,None]
    trim=TRC.get(trim,trim);n1,n2=44,16
    if soft and DR.ON:fn=DR.drape(fn,nu=96,nv=40,wrap=True,full=(1.10,1+(full-1)*soft),lam=lam,amp=.007,g=tuple(-5.*F.f),keep=.012,steps=460,caps=DR.limbcap(b,S,'ua' if up else 'fa')[:1 if up else 2],coff=.006,floor=-9,seed=seed*3+(S=='L'),top=.3,bend=.07);n1,n2=80,22
    bn=bone or (('sh' if up else 'el')+S);return [plate(fn,mat,trim,tw=tw,ht=.0010,th=.0024,nu=n1,nv=n2,sides='b',out=('c',*(F.a+F.d*.5)),back=True,backmat=lin,w={bn:1.},sway=lambda u,v:np.clip(v-.3,0,1)*.45,name='sleeve',tone=lambda u,v:.65+.42*v)],fn
def cuffs(b,S,limb='fa',ts=((.9,.05),),mat='gold',trim='gold',off=.010,gemm=None,w=None):
    F=b.limbs[limb+S];bn={'fa':'el','ua':'sh','th':'th','sn':'kn'}[limb]+S;out=[]
    for t,h in ts:
        f=lambda u,v,t=t,h=h:F(u*359.99,t+h*(v-.5),off+.002*np.sin(v*math.pi));out.append(plate(f,mat,trim,tw=.0045,ht=.0024,nu=30,nv=3,sides='tb',out=limb_out(F),w=w or {bn:1.}))
        if gemm:p=F(np.array([90.]),np.array([t]),off+.008)[0];n=F(np.array([90.]),np.array([t]),.1)[0]-F(np.array([90.]),np.array([t]),0)[0];out+=gem(p,n,-F.x,.009,.012,gemm,trim,'oval',w=w or {bn:1.})
    return out
def bodice(b,mat='metal',trim='gold',lac=True,off=.008,top=.050,gemm='gem',mid='cloth',vneck=.030,fil=True,back=True,waist=None,tw=.0075,corset=True):
    """áo ngực + nịt eo cho tướng nữ"""
    T=b.torso;Lv=levels(b);ys=np.arange(Lv['chest']-.13,Lv['chest']+.03,.005);yb=ys[np.argmax([T.r(np.array([20.]),np.array([y]))[0]+np.interp(y,T.y,T.zc) for y in ys])];w_=Lv['waist'] if waist is None else waist;out=[];o=lambda u,v:off+.003*np.sin(v*math.pi);U=yb-.058
    g=T.patch([(2,yb+top-vneck),(22,yb+top),(48,yb+top+.004),(78,yb+top-.012),(100,yb+top-.03)],[(2,U-.018),(25,U-.012),(52,U),(78,U+.014),(100,U+.02)],off=o);p=plate(g,mat,trim,tw=tw,nu=16,nv=12,bulge=.003,out='y',w='body',crease=[(lambda A_,B_:B_-.5-.2*A_,.0,.003,.12)],name='cup');q=[p]
    if fil:q+=filig(g,baroque(.42,.50,.36,asp=1.3,kind='s',rot=.7),r=.0021,h=off*.0+.0125,out='y',w='body')
    out+=both(q)
    if corset:
        n=5
        for i in range(n):
            a0=(i-n/2)*30;a1=a0+30.5;V=lambda a:-.055*np.maximum(0,1-abs(a)/62);g=T.patch([(a0,U+.004+(.016*smooth(30,90,abs(a0)))),(a1,U+.004+.016*smooth(30,90,abs(a1)))],[(a0,w_-.018+V(a0)),(a1,w_-.018+V(a1))],off=off*.72);out.append(plate(g,mat if i%2==0 else mid,trim,tw=.0042,ht=.0022,nu=6,nv=12,out='y',w='body'))
            if i%2==0 and fil:out+=filig(g,baroque(.5,.45,.36,asp=.55),r=.0018,h=.0095,out='y',w='body')
        g=T.patch([(74,U+.02),(130,U-.01),(180,U-.03),(230,U-.01),(286,U+.02)],[(74,w_-.012),(130,w_-.01),(180,w_-.035),(230,w_-.01),(286,w_-.012)],off=off*.72);out.append(plate(g,mid,trim,tw=.005,ht=.0022,nu=20,nv=12,out='y',w='body'))
        if lac:
            for i in range(6):
                y=lerp(U-.045,w_+.02,i/5);p0,p1=T(np.array([180-11.,180+11.]),np.array([y+.007,y-.007]),off+.006);p2,p3=T(np.array([180+11.,180-11.]),np.array([y+.007,y-.007]),off+.007);out+=[tube([p0,(p0+p1)/2+A(0,0,-.003),p1],.0018,trim,n=5,k=5,w='body'),tube([p2,(p2+p3)/2+A(0,0,-.003),p3],.0018,trim,n=5,k=5,w='body')]
    if back:g=T.patch([(98,yb+top-.03),(140,yb+.05),(180,yb+.035),(220,yb+.05),(262,yb+top-.03)],[(98,U+.02),(140,U-.01),(180,U-.02),(220,U-.01),(262,U+.02)],off=off);out.append(plate(g,mat,trim,tw=tw,nu=22,nv=8,out='y',w='body'))
    if gemm:p=T(np.array([0.]),np.array([U+.018]),off+.013)[0];out+=gem(p,A(0,.05,1),A(0,1,0),.015,.021,gemm,trim,'drop',w='chest')
    return out,yb,U
def vhair(b,f,D,cols=('#5a2f16','#a8672c','#f0c070'),mat='hair',grow=1.0,name='hair'):
    """tóc ngắn tỉa lọn (mẫu CC0) đổi màu"""
    H=b.h['m']['Hair001'];a=cv2.imread(tfile('HairSample_Male','Hair_00')).astype(np.float32)/255;g=a.mean(2);g=(g-np.percentile(g,2))/(np.percentile(g,99.5)-np.percentile(g,2));g=np.clip(g,0,1)**.8;R,Md,T_=hexf(cols[0]),hexf(cols[1]),hexf(cols[2]);h_,w_=g.shape;v=np.linspace(0,1,h_)[:,None];k=np.clip(g*.9+.25*v*0,0,1)[...,None];c=np.where(k<.5,R+(Md-R)*k*2,Md+(T_-Md)*(k-.5)*2);cv2.imwrite(D+'/hair.png',(np.clip(c,0,1)[:,:,::-1]*255).astype(np.uint8));n=cv2.imread([x for x in glob.glob(SRC+'HairSample_Male/*Hair_00_nml.png')][0]);cv2.imwrite(D+'/hair_n.png',n)
    v=H['v'];t=H['t'];uv=H['tuv'];key=np.concatenate([t.reshape(-1,1),np.round(uv.reshape(-1,2)*8192)],1);_,fi,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);vi=t.reshape(-1)[fi];c0=f.H+A(0,.09,0);p=c0+(v[vi]-c0)*grow;y=p[:,1]-f.H[1];tn=np.clip(.72+(y+.02)/.22*.42,.6,1.12);q=Part(p,inv.reshape(-1,3),mat,uv.reshape(-1,2)[fi],'head',.0,tn,name);d=np.linalg.norm(p-c0,axis=1);q.sway=np.clip((d-.11)/.10,0,.5)*.25;return q
