from forge import *
def bvh(v,t):return BVHTree.FromPolygons([Vector(p) for p in v],[tuple(map(int,q)) for q in t])
class Body:
    def __init__(s,sex='M',**o):
        s.h=human(sex,**o);s.sex=sex;s.j=s.h['j'];B=s.h['m']['Body'];s.B=B;k=np.isin(B['mi'],[i for i,n in enumerate(B['mats']) if 'SKIN' in n]);s.v=B['v'];s.t=B['t'][k];s.tuv=B['tuv'][k];s.w=B['w'];s.F=s.h['m']['Face']
        used=np.unique(s.t);s.kd_i=used;s.kd=cKDTree(s.v[used]);s.dom=s.w.argmax(1)
        s.torso=Torso(s)
        s.limbs={}
        J=s.j
        for S,k in(('L',1),('R',-1)):
            s.limbs['ua'+S]=Limb(s,J['sh'+S],J['el'+S],['sh'+S],k);s.limbs['fa'+S]=Limb(s,J['el'+S],J['ha'+S],['el'+S],k);s.limbs['th'+S]=Limb(s,J['th'+S],J['kn'+S],['th'+S],k);s.limbs['sn'+S]=Limb(s,J['kn'+S],J['fo'+S]+[0,-.02,.0],['kn'+S],k)
    def near(s,v,k=6,p=2):
        d,i=s.kd.query(v,k=k);q=1/np.maximum(d,1e-4)**p;q/=q.sum(1,keepdims=True);return np.einsum('nk,nkj->nj',q,s.w[s.kd_i][i])
    def weights(s,P):
        """quy về ma trận (n,17)"""
        n=len(P.v)
        if P.w is None or (isinstance(P.w,str) and P.w=='body'):W=s.near(P.v)
        elif isinstance(P.w,str):W=np.zeros((n,len(JN)));W[:,JN.index(P.w)]=1
        elif isinstance(P.w,dict):
            W=np.zeros((n,len(JN)))
            for k,x in P.w.items():W[:,JN.index(k)]=x
        elif callable(P.w):W=P.w(P.v)
        else:W=np.asarray(P.w,float)
        return W/np.maximum(W.sum(1,keepdims=True),1e-9)
    def skirt(s,v,top=None,k=.75):
        """vải quanh hông: trộn hông + đùi theo hướng và độ cao"""
        J=s.j;top=J['hips'][1] if top is None else top;W=np.zeros((len(v),len(JN)));y=np.clip((top-v[:,1])/.5,0,1);sd=smooth(-.11,.11,v[:,0]);f=k*smooth(.05,.7,y)*(.55+.45*smooth(-.05,.12,abs(v[:,2])));W[:,JN.index('thL')]=f*sd;W[:,JN.index('thR')]=f*(1-sd);W[:,0]=1-f;return W
class Torso:
    """bán kính thân theo góc (độ, 0 = trước, + = trái) và độ cao"""
    def __init__(s,b):
        dom=b.w[:,[0,1,2,3]].sum(1)+.0;arm=b.w[:,[5,6,7,8]].sum(1);ok=(arm[b.t].max(1)<.35);tr=bvh(b.v,b.t[ok]);lf=b.h['P'].get('lift',0);s.y=np.arange(.70,1.72,.01)+lf;s.lf=lf;s.a=np.arange(0,360,5.);J=b.j;s.zc=np.interp(s.y,[J['hips'][1]-.1,J['spine'][1],J['chest'][1],J['neck'][1],J['head'][1]],[0,.005,.0,-.012,-.004]);T=np.full((len(s.y),len(s.a)),np.nan)
        zc=[]
        for i,y in enumerate(s.y):
            f=[]
            for a in(20,340,150,210,130,230):
                h=tr.ray_cast(Vector((0,y,s.zc[i])),Vector((math.sin(a*D2),0,math.cos(a*D2))),.5);f.append(h[0].z if h[0] is not None else np.nan)
            zc.append((np.nanmean(f[:2])+np.nanmean(f[2:]))/2 if not np.isnan(f).all() else s.zc[i])
        zc=np.array(zc);bad=np.isnan(zc);zc[bad]=np.interp(s.y[bad],s.y[~bad],zc[~bad]);s.zc=gaussian_filter1d(zc,3,mode='nearest')
        for i,y in enumerate(s.y):
            o=Vector((0,y,s.zc[i]))
            for j,a in enumerate(s.a):
                d=Vector((math.sin(a*D2),0,math.cos(a*D2)));h=tr.ray_cast(o,d,.5)
                if h[0] is not None:T[i,j]=h[3]
        hip=int(np.argmin(abs(s.y-(J['thL'][1]-.03))))
        for i in range(hip):T[i]=T[hip]
        # lấp lỗ nách bằng nội suy theo góc
        for i in range(len(s.y)):
            r=T[i];bad=np.isnan(r)
            if bad.all():T[i]=T[i-1];continue
            if bad.any():x=np.arange(len(r));g=~bad;T[i]=np.interp(x,np.r_[x[g]-len(r),x[g],x[g]+len(r)],np.tile(r[g],3))
        s.raw=T.copy();T=gaussian_filter1d(T,1.2,axis=1,mode='wrap');T=gaussian_filter1d(T,1.6,axis=0,mode='nearest');s.R=T
    def r(s,a,y):
        a=np.mod(np.asarray(a,float),360)/5;yy=(np.asarray(y,float)-s.y[0])/.01;R=np.concatenate([s.R,s.R[:,:1]],1);return map_coordinates(R,[np.clip(yy,0,len(s.y)-1).ravel(),a.ravel()],order=1).reshape(np.shape(a))
    def __call__(s,a,y,off=0,flare=0):
        a=np.asarray(a,float);y=np.asarray(y,float);r=s.r(a,y)+off;hy=.98+s.lf;r=r+flare*np.maximum(0,hy-y);z=np.interp(y,s.y,s.zc);return np.stack([np.sin(a*D2)*r,y,z+np.cos(a*D2)*r],-1)
    def patch(s,top,bot,off=.0,mid=None,flare=0,sharp_t=(),sharp_b=(),sharp_m=()):
        """đường (góc, cao) → hàm mặt"""
        f=coons(Curve(top,sharp_t),Curve(bot,sharp_b),Curve(mid,sharp_m) if mid is not None else None);k=sorted(set([round(x,4) for x in Curve(top,sharp_t).k+Curve(bot,sharp_b).k]))
        def g(u,v):
            q=f(u,v);o=off(u,v) if callable(off) else off;return s(q[...,0],q[...,1],o,flare)
        g.k=k;return g
class Limb:
    """ống chi: góc 0 = trước, 90 = ngoài, 180 = sau, 270 = trong; t dọc xương"""
    def __init__(s,b,p0,p1,bones,side):
        s.a=np.asarray(p0,float);s.d=np.asarray(p1,float)-s.a;s.L=np.linalg.norm(s.d);s.x=s.d/s.L;s.side=side;f=A(0,0,1);f=nrm(f-(f@s.x)*s.x);s.f=f;o=np.cross(s.x,f);o=o if o[0]*side>0 else -o;s.o=o;W=b.w[:,[JN.index(k) for k in bones]].sum(1);ok=W[b.t].max(1)>.25;tr=bvh(b.v,b.t[ok]);s.ts=np.linspace(-.1,1.1,37);s.as_=np.arange(0,360,15.);T=np.full((len(s.ts),len(s.as_)),np.nan)
        for i,t in enumerate(s.ts):
            c=s.a+s.d*np.clip(t,.0,1.)
            for j,a in enumerate(s.as_):
                d=f*math.cos(a*D2)+o*math.sin(a*D2);h=tr.ray_cast(Vector(c),Vector(d),.2)
                if h[0] is not None:T[i,j]=h[3]
        md=np.nanmedian(T);T[(T>md*2.1)]=np.nan
        for i in range(len(s.ts)):
            r=T[i];bad=np.isnan(r)
            if bad.all():T[i]=np.nan;continue
            if bad.any():x=np.arange(len(r));g=~bad;T[i]=np.interp(x,np.r_[x[g]-len(r),x[g],x[g]+len(r)],np.tile(r[g],3))
        ok=~np.isnan(T[:,0]);T=np.stack([np.interp(s.ts,s.ts[ok],T[ok,j]) for j in range(T.shape[1])],1);T=gaussian_filter1d(T,1.2,axis=1,mode='wrap');s.R=gaussian_filter1d(T,1.0,axis=0,mode='nearest')
    def r(s,a,t):
        a=np.mod(np.asarray(a,float),360)/15;tt=(np.asarray(t,float)-s.ts[0])/(s.ts[1]-s.ts[0]);R=np.concatenate([s.R,s.R[:,:1]],1);return map_coordinates(R,[np.clip(tt,0,len(s.ts)-1).ravel(),a.ravel()],order=1).reshape(np.shape(a))
    def __call__(s,a,t,off=0):
        a=np.asarray(a,float);t=np.asarray(t,float);r=(s.r(a,t)+off)[...,None];return s.a+s.d*t[...,None]+r*(np.cos(a*D2)[...,None]*s.f+np.sin(a*D2)[...,None]*s.o)
    def patch(s,top,bot,off=.0,mid=None,sharp_t=(),sharp_b=(),sharp_m=()):
        ct,cb=Curve(top,sharp_t),Curve(bot,sharp_b);f=coons(ct,cb,Curve(mid,sharp_m) if mid is not None else None)
        def g(u,v):
            q=f(u,v);o=off(u,v) if callable(off) else off;return s(q[...,0],q[...,1],o)
        g.k=sorted(set([round(x,4) for x in ct.k+cb.k]));return g
    def ring(s,t,off=0,a0=0,a1=360,n=40,wob=None):
        a=np.linspace(a0,a1,n,endpoint=(a1-a0)<360);tt=np.full(n,float(t)) if wob is None else t+wob(a);return s(a,tt,off)
    def c(s):return ('c',*s.a)
def limb_out(L):
    """trả về hàm hướng ngoài cho plate: dùng tâm gần đúng bằng cách truyền tuple giữa xương"""
    return ('c',*(L.a+L.d*.5))
# ---------------------------------------------------------------- vai
class Shoulder:
    """hệ vai: X ra ngoài, Y lên, Z trước; mặt elip"""
    def __init__(s,b,side='L',tilt=14,off=(.0,.012,0)):
        J=b.j;k=1 if side=='L' else -1;s.c=J['sh'+side]+A(off[0]*k,off[1],off[2]);a=tilt*D2;s.X=A(math.cos(a)*k,-math.sin(a),0);s.Y=A(math.sin(a)*k,math.cos(a),0);s.Z=A(0,0,1);s.k=k
    def __call__(s,az,el,r,flare=0):
        """az: -90 (sau) .. 90 (trước) quanh trục X, 0 = đỉnh; el: 0 = phía cổ .. 1 = mép ngoài. r=(rx,ry,rz)"""
        a=np.asarray(az,float)*D2;e=np.asarray(el,float);ph=(e*1.0)*math.pi*.5  # 0: phía trong/đỉnh → 90°: xuôi ra ngoài
        rx,ry,rz=r;q=np.cos(ph);X=np.sin(ph)*rx+flare*np.maximum(0,e-.6)**1.5;R=np.cos(ph*.86);Y=np.cos(a)*R*ry;Z=np.sin(a)*R*rz;return s.c+X[...,None]*s.X+Y[...,None]*s.Y+Z[...,None]*s.Z
def pauldron(b,layers,side='L',tilt=14,off=(0,.012,0),mat='metal',trim='gold',w=None,**kw):
    """layers: mỗi lớp dict(r,el0,el1,az,point,flare,lift,...) – el1 chỗ đỉnh nhọn hơn mép"""
    S=Shoulder(b,side,tilt,off);out=[]
    for i,L in enumerate(layers):
        r=L['r'];az=L.get('az',88);e0,e1=L.get('el0',.0),L.get('el1',.6);pt=L.get('pt',.25);up=L.get('up',.0);fl=L.get('flare',0);dx=L.get('dx',0);pw=L.get('pw',1.6);inn=L.get('inn',.0)
        def fn(u,v,r=r,az=az,e0=e0,e1=e1,pt=pt,up=up,fl=fl,dx=dx,pw=pw,inn=inn):
            a=(u*2-1);tip=(1-abs(a))**pw;ein=e0-inn*tip;eo=e1+pt*tip-.10*abs(a)**3;e=ein+(eo-ein)*v;P=S(a*az,e,r,fl);k=(v**2*tip*up)[...,None];return P+k*(S.Y*.9+S.X*.55)+dx*S.X
        p=plate(fn,L.get('mat',mat),L.get('trim',trim),tw=L.get('tw',.009),ht=L.get('ht',.0035),th=L.get('th',.006),nu=L.get('nu',18),nv=L.get('nv',8),ku=(.5,),crease=L.get('crease',[('u',.5,.006,.12)]),out=('c',*(S.c-S.Y*.03-S.X*.05)),back=True,backmat=L.get('backmat','dark'),bulge=L.get('bulge',.004),hfn=L.get('hfn'),w=w or {'chest':L.get('wc',.45),'sh'+side:1-L.get('wc',.45)},name=f'pauld{i}');out.append(p)
        if L.get('fil'):
            out+=filig(fn,L['fil'],r=L.get('fr',.002),h=L.get('th',.006)+L.get('fh',.0045),out=('c',*(S.c-S.Y*.03-S.X*.05)),mat=L.get('fmat',trim),w=p.w)
        L['fn']=fn
    out[0].name='pauldron';return out,S
# ---------------------------------------------------------------- bàn chân / ủng
def foot(b,side='L',heel=.028,toe=.0,L=.27,wd=.046,mat='boot',sole='dark',lift=0,point=.7):
    J=b.j;k=1 if side=='L' else -1;an=J['fo'+side];x0=an[0];n=22;s_=np.linspace(0,1,n);z0=an[2]-.055;Z=z0+L*s_
    top=np.interp(s_,[0,.10,.25,.42,.6,.8,.93,1.],[.095,.125,.132,.105,.078,.058,.045,.028]);bot=np.interp(s_,[0,.2,.34,.55,.8,1.],[heel,heel,heel*.9,.004,.002,.006+toe]);W=np.interp(s_,[0,.12,.3,.5,.68,.84,.95,1.],[.026,.036,.036,.040,.047,.042*(1-.25*point),.028*(1-.3*point),.010])*wd/.046
    X=x0+k*(.004+.012*np.sin(s_*2.6));a=np.linspace(0,2*math.pi,21);V=[]
    for i in range(n):
        h=top[i]-bot[i];c=np.cos(a);sn=np.sin(a);yy=np.where(c>0,abs(c)**1.0*h*.62,-abs(c)**.35*h*.38);xx=np.sign(sn)*abs(sn)**(.85)*W[i]*np.where(c>0,1-.18*c,1);V.append(np.stack([X[i]+xx,bot[i]+h*.38+yy+lift,np.full(21,Z[i])],1))
    V=np.array(V);I=np.arange(n*21).reshape(n,21);a_,b_,c_,d_=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];t=np.concatenate([np.stack([a_,b_,c_],-1).reshape(-1,3),np.stack([a_,c_,d_],-1).reshape(-1,3)]);v=V.reshape(-1,3);nn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    if (nn*(v[t[:,0]]-V.mean(1)[t[:,0]//21])).sum()<0:t=t[:,::-1]
    # nắp hai đầu
    v2=np.vstack([v,V[0].mean(0),V[-1].mean(0)+[0,0,.004]]);o=len(v);e0=[[o,I[0,i],I[0,i+1]] for i in range(20)];e1=[[o+1,I[-1,i+1],I[-1,i]] for i in range(20)];t=np.vstack([t,e0,e1]);uv=np.vstack([np.stack(np.broadcast_arrays(a[None]/6.283,s_[:,None]),-1).reshape(-1,2),[[0,0],[0,1]]]);P=[Part(v2,t,mat,uv,'fo'+side,name='foot')]
    # đế + gót
    def sole_(z0_,z1_,y0,y1,ex):
        q=np.linspace(z0_,z1_,14);sW=np.interp((q-z0)/L,s_,W)+ex;xc=np.interp((q-z0)/L,s_,X);r=np.concatenate([np.stack([xc+sW,q],1),np.stack([xc-sW,q],1)[::-1]]);return r
    r=sole_(z0-.004,z0+L+.004,0,0,.003);yb=lambda z:np.interp((z-z0)/L,s_,bot)+lift;m=len(r);v=np.vstack([np.stack([r[:,0],yb(r[:,1])+.012,r[:,1]],1),np.stack([r[:,0],np.maximum(yb(r[:,1])-.010,0),r[:,1]],1)]);i=np.arange(m);j=(i+1)%m;t=np.concatenate([np.stack([i,j,m+j],1),np.stack([i,m+j,m+i],1),[[m,m+a,m+a+1] for a in range(1,m-1)]]);P.append(Part(v,t,sole,None,'fo'+side,name='sole'))
    if heel>.015:
        r=sole_(z0-.004,z0+.062,0,0,.002);m=len(r);v=np.vstack([np.stack([r[:,0],np.full(m,heel+lift),r[:,1]],1),np.stack([x0+(r[:,0]-x0)*.8,np.full(m,0.),z0+.022+(r[:,1]-z0-.03)*.75],1)]);i=np.arange(m);j=(i+1)%m;t=np.concatenate([np.stack([i,j,m+j],1),np.stack([i,m+j,m+i],1),[[m,m+a,m+a+1] for a in range(1,m-1)]]);P.append(Part(v,t,sole,None,'fo'+side))
    def surf(az,s,off=0): # az 0 = mu, 90 ngoài
        az=np.asarray(az,float)*D2;s=np.asarray(s,float);T=np.interp(s,s_,top)+lift;Bt=np.interp(s,s_,bot)+lift;w=np.interp(s,s_,W);x=np.interp(s,s_,X);h=T-Bt;c=np.cos(az);sn=np.sin(az);yy=np.where(c>0,abs(c)*(h*.62+off),-abs(c)**.35*(h*.38+off));xx=np.sign(sn)*abs(sn)**.85*(w*np.where(c>0,1-.18*c,1)+off)*k;return np.stack([x+xx,Bt+h*.38+yy,z0+L*s],-1)
    return P,surf
# ---------------------------------------------------------------- ngón tay giáp
def fingers(b,side='L',mat='metal',trim='gold',claw=0,off=.0018,thumb=True):
    B=b.h['bones'];out=[];k=1 if side=='L' else -1;v=b.v[b.kd_i];wn=b.B['W']
    for f in('Index','Middle','Ring','Little')+(('Thumb',) if thumb else ()):
        J=[B[f'J_Bip_{side}_{f}{i}'] for i in(1,2,3)]+[B[f'J_Bip_{side}_{f}3_end']];J=[q-[0,b.h['y0'],0] for q in J]
        for i in range(3):
            a,c=J[i],J[i+1];d=c-a;L=np.linalg.norm(d);x=d/L;ds=b.v[b.kd_i];tt=(ds-a)@x;rd=np.linalg.norm(ds-a-tt[:,None]*x,axis=1);sel=(tt>L*.2)&(tt<L*.8)&(rd<.016);r=np.median(rd[sel]) if sel.sum()>3 else .008
            # lưng ngón: phía ngoài bàn tay
            up=nrm(A(k*1.0,.35,0)) if f!='Thumb' else nrm(A(k*.2,.25,1.));up=nrm(up-(up@x)*x);sd=np.cross(x,up);n=6;az=np.linspace(-95,95,7)*D2;s_=np.array([-.12,.0,.5,.95,1.08]);rr=np.array([.7,1.12,1.0,1.1,.8])*r+off;P=a+x*(s_*L)[:,None,None]+(np.cos(az)[None,:,None]*up+np.sin(az)[None,:,None]*sd)*rr[:,None,None];I=np.arange(35).reshape(5,7);a_,b_,c_,d_=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];t=np.concatenate([np.stack([a_,b_,c_],-1).reshape(-1,3),np.stack([a_,c_,d_],-1).reshape(-1,3)]);vv=P.reshape(-1,3);nn=np.cross(vv[t[:,1]]-vv[t[:,0]],vv[t[:,2]]-vv[t[:,0]]);
            if (nn*(vv[t[:,0]]-(a+c)/2)).sum()<0:t=t[:,::-1]
            row=np.concatenate([np.arange(4).repeat(6)]*2);out.append(Part(vv,t,np.where(np.isin(row,[0,3]),trim,mat),None,'ha'+side,tone=np.repeat([.6,1.1,1.,1.1,.6],7)))
            if i==2 and claw:out.append(spike([a+x*L*.35+up*r*.55,a+x*L*.95+up*r*.9,c+x*claw*.55+up*r*.5,c+x*claw-up*claw*.25],r*1.05,r*.8,trim,n=9,ref=up,w='ha'+side))
    return out
