import sys;sys.path.insert(0,"/home/claude/forge/lib");sys.path.insert(0,"/home/claude/forge/heroes")
from common import *
import forge,asm
W_='@dragon';L_=13.2;DET=1.
_s=np.array([-.4,0,.6,1.5,3.,5.,7.,9.,10.6,12.,13.2]);_r=np.array([.290,.285,.290,.325,.385,.420,.400,.315,.215,.115,.024])
from scipy.interpolate import PchipInterpolator
Rf=PchipInterpolator(_s,_r)
def BP(s,a,off=0.):
    """điểm trên thân rồng: s mét sau đầu, a độ (0 = sống lưng)"""
    s=np.asarray(s,float);a=np.asarray(a,float)*D2;r=Rf(np.clip(s,-.4,L_))+off;fl=1-.10*np.clip(-np.cos(a),0,1);return np.stack([np.sin(a)*r*.96,np.cos(a)*r*1.05*fl,-s+0*a],-1)
def loftz(S,mat,k=26,name='',pw=2.2,tone=None):
    """nối các mặt cắt (z, yc, nửa rộng, trên, dưới) theo trục z"""
    S=np.array(S,float);zz=np.linspace(0,1,len(S));n=44;t=np.linspace(0,1,n);P=[PchipInterpolator(zz,S[:,i])(t) for i in range(5)];a=np.linspace(0,2*math.pi,k+1);V=[];U=[]
    for i in range(n):
        c,s_=np.cos(a),np.sin(a);hy=np.where(c>=0,P[3][i]-P[1][i],P[1][i]-P[4][i]);V.append(np.stack([np.sign(s_)*abs(s_)**(2/pw)*P[2][i],P[1][i]+np.sign(c)*abs(c)**(2/pw)*hy,np.full(k+1,P[0][i])],1));U.append(np.stack([a/6.2832,np.full(k+1,t[i])],1))
    V=np.vstack(V);U=np.vstack(U);T=[]
    for i in range(n-1):
        for j in range(k):q=i*(k+1)+j;T+=[[q,q+1,q+k+2],[q,q+k+2,q+k+1]]
    T=np.array(T);c0=V[T].mean(1);ax=np.stack([0*c0[:,0],np.interp(c0[:,2],P[0],P[1]),c0[:,2]],1);nn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])
    if (nn*(c0-ax)).sum()<0:T=T[:,::-1]
    return Part(V,T,mat,U,W_,name=name) if tone is None else Part(V,T,mat,U,W_,name=name,tone=tone(V))
def scales(rg,s0,s1,amax,n,mat,k=1.):
    V=[];T=[];TO=[];s=s0;row=0
    while s<s1:
        R=float(Rf(s));l=(.46*R+.040)*k;da=amax/n*1.10;off=(row%2)*.5
        for j in range(n+(1 if row%2==0 else 0)):
            a=(-amax+2*amax*(j+off)/n)
            if abs(a)>amax+2:continue
            q=rg.uniform(.94,1.06);w=da;P=np.vstack([BP(np.array([s,s,s+l*.52,s+l*.52,s+l*1.06*q,s+l*.45]),np.array([a-w*.62,a+w*.62,a-w,a+w,a,a]),np.array([.004,.004,.016,.016,.030,.034])*(.5+R*1.0))]);o=len(V);V+=list(P);T+=[[o,o+5,o+1] ,[o,o+2,o+5],[o+1,o+5,o+3],[o+2,o+4,o+5],[o+3,o+5,o+4]];b=.80+.18*math.cos(a*D2)+rg.uniform(-.05,.05);TO+=[b*.28,b*.28,b*.70,b*.70,b*1.35,b*.98]
        s+=l*.56;row+=1
    V=np.array(V);T=np.array(T);c0=V[T].mean(1);nn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);f=(nn*(c0*[1,1,0])).sum(1)<0;T[f]=T[f][:,::-1]
    return Part(V,T,mat,np.zeros((len(V),2)),W_,name='scales',tone=np.array(TO))
RG=np.random.default_rng(3)
def sp(pts,w,th,mat,n=9,ref=None,sway=None,prof=None,**k):
    q=spike(pts,w,th,mat,n=n,ref=ref,w=W_,prof=prof or (lambda t:np.interp(t,[0,.18,.55,1],[.55,1.,.72,0])),**k)
    if mat in('mane','manel','fin') or (mat=='scale' and len(pts)==4):
        P0=np.asarray(pts,float);d=np.linalg.norm(q.v-P0[0],axis=1);d=d/max(1e-6,d.max());lo,hi=(.22,1.25) if mat!='scale' else (.30,1.5);q.tone=(lo+(hi-lo)*d**1.25)*RG.uniform(.72,1.22)
    if sway is not None:q.sway=np.clip(np.interp(np.arange(len(q.v)),[0,len(q.v)],[0,1])*0+sway(q.v),0,2)
    return q
def sheet(fn,mat,nu,nv,ctr,tone=None,name=''):
    u=np.linspace(0,1,nu+1);v=np.linspace(0,1,nv+1);UU,VV=np.meshgrid(u,v,indexing='ij');X=fn(UU,VV).reshape(-1,3);T=[]
    for i in range(nu):
        for j in range(nv):q=i*(nv+1)+j;T+=[[q,q+1,q+nv+2],[q,q+nv+2,q+nv+1]]
    T=np.array(T);c0=X[T].mean(1);nn=np.cross(X[T[:,1]]-X[T[:,0]],X[T[:,2]]-X[T[:,0]])
    if (nn*(c0-np.array(ctr))).sum()<0:T=T[:,::-1]
    return Part(X,T,mat,np.stack([UU.ravel(),VV.ravel()],1),W_,name=name,tone=tone(UU,VV).ravel() if tone else None)
def build(D):
    rg=np.random.default_rng(7);os.makedirs(D,exist_ok=True);P=[];M={};pm=lambda n,**k:M.__setitem__(n,pmat(n,**k))
    pm('scale',c='#8f9fc4',metal=.78,rough=.25,coat=.6,noise=.05);pm('skin',c='#2c3654',metal=.5,rough=.4);pm('belly',c='#8d95ad',metal=.55,rough=.30,coat=.4);pm('horn',c='#d8cfb8',metal=.35,rough=.24,coat=.3);pm('mane',c='#7f98cc',rough=.34,sheen=.5);pm('manel',c='#c6daff',rough=.34,emit=.12,ec='#6fa4ff');pm('fin',c='#8ea8dc',metal=.6,rough=.24,emit=.06,ec='#5f9cff',coat=1);pm('eye',c='#8fe0ff',rough=.1,emit=4.2,ec='#58c4ff');pm('dark',c='#141a30',rough=.7);pm('maw',c='#6a1a2c',rough=.4,coat=.5);pm('tooth',c='#fbf6ea',rough=.2,coat=.6);pm('gold',c='#eec27a',metal=1,rough=.2)
    # ---------------- thân
    s=np.linspace(-.35,L_-.02,150);a=np.linspace(0,360,25);SS,AA=np.meshgrid(s,a,indexing='ij');V=BP(SS,AA).reshape(-1,3);T=[]
    for i in range(149):
        for j in range(24):q=i*25+j;T+=[[q,q+1,q+26],[q,q+26,q+25]]
    T=np.array(T);c0=V[T].mean(1);nn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])
    if (nn*(c0*[1,1,0])).sum()<0:T=T[:,::-1]
    P.append(Part(V,T,'skin',np.zeros((len(V),2)),W_,tone=np.full(len(V),.55),name='tube'));P.append(scales(rg,-.12,L_-.25,122,max(8,int(13*DET**.5)),'scale',.92/DET**.35))
    # vảy bụng từng đốt
    s=-.1
    while s<L_-.5:
        R=float(Rf(s));l=.10+.20*R
        fn=lambda u,v,s=s,l=l:BP(s+l*1.25*v+.05*(1-abs(u*2-1))**1.0*v,118+(u)*124,.006+.030*v*(1-.3*abs(u*2-1))+.010*np.sin(np.clip(v,0,1)*math.pi))
        P.append(sheet(fn,'belly',12,3,(0,0,-s-l*.5),lambda u,v:.60+.50*v+0*u,'belly'));s+=l
    # sống lưng: vây lửa lởm chởm, mỗi cụm một gai dài ngả sau kèm hai gai nhỏ
    s=.35;lens0=lambda t:np.interp(t,[0,.10,.38,.75,1],[.62,1.,.92,.44,0])
    while s<L_-.30:
        R=float(Rf(s));h_=(.30+.22*math.exp(-((s-1.8)/1.8)**2))*(.35+R/.40*.75)*rg.uniform(.78,1.22)
        for j,(da,q,lean) in enumerate(((0,1.,1.15),(rg.uniform(7,13),.62,1.5),(-rg.uniform(7,13),.58,1.45))):
            p=BP(np.array([s+j*.05]),np.array([da]),-.03)[0];o=nrm(p*[1,1,0]);l=h_*q*1.12;P.append(sp([p,p+o*l*.52+A(0,0,-l*.16),p+o*l*.86+A(0,0,-l*.55*lean),p+o*l*1.18+A(0,0,-l*1.05*lean)],l*.20,.030,'fin' if j==0 else 'scale',n=10 if j==0 else 8,ref=A(1,0,0) if j==0 else nrm(np.cross(o,A(0,0,1))),prof=lens0))
        s+=.17+.30*R
    # chùm đuôi
    for i in range(34):
        a=rg.uniform(0,2*math.pi);l=rg.uniform(.9,1.7);d=A(math.cos(a)*.24,math.sin(a)*.42,0);p=A(0,0,-L_+.35)+d*.07;P.append(sp([p,p+d*.8+A(0,0,-l*.30),p+d*1.15+A(0,0,-l*.72),p+d*.7+A(0,.06,-l)],.072,.012,'mane' if i%3 else 'manel',n=12,ref=nrm(np.cross(A(0,0,1),d)+A(1e-3,0,0)),sway=lambda v,p=p,l=l:np.clip((p[2]-v[:,2])/l,0,1)*1.3))
    # ---------------- đầu tạc bằng trường khoảng cách
    from dsculpt import head_mesh,jaw_mesh,JA
    hv,ht,hn=head_mesh(int((27000 if len(sys.argv)>1 and __name__=='__main__' else 20000)*DET));P.append(Part(hv,ht,'scale',np.zeros((len(hv),2)),W_,name='skull',tone=hn));jv,jt,jn=jaw_mesh(int((9000 if len(sys.argv)>1 and __name__=='__main__' else 6500)*DET));P.append(Part(jv,jt,'scale',np.zeros((len(jv),2)),W_,name='jaw',tone=jn))
    from dsculpt import LIP,snap
    lens=lambda t:np.interp(t,[0,.10,.40,.75,1],[.45,.95,1.,.52,0])
    for k in(1,-1):
        e=A(k*.196,.152,.420);P.append(lathe([(math.sin(x)*.045,math.cos(x)*.045) for x in np.linspace(0,math.pi,12)],'eye',18,w=W_,o=e));
        # sừng: hai nhánh thanh, vuốt ngược ra sau
        H0=A(k*.150,.330,-.06);C=cr([H0,H0+A(k*.07,.20,-.16),H0+A(k*.17,.40,-.48),H0+A(k*.25,.58,-.88),H0+A(k*.27,.86,-1.22),H0+A(k*.20,1.16,-1.42)],40);P.append(tube(C,.058,'horn',raw_=True,k=12,w=W_,taper=lambda t:np.interp(t,[0,.06,.5,.85,1],[1.25,1.,.66,.30,.03])*(1+.05*np.sin(t*90)*(t<.35))))
        for ti,pts in((.20,[(0,0,0),(k*.06,.20,.06),(k*.13,.40,.02),(k*.14,.56,-.10)]),(.50,[(0,0,0),(k*.14,.12,-.10),(k*.26,.28,-.30),(k*.28,.46,-.50)])):
            p=C[int(ti*39)];P.append(tube(cr([p+A(*q) for q in pts],18),.034,'horn',raw_=True,k=9,w=W_,taper=lambda t:np.interp(t,[0,.12,.5,1],[.45,1.,.62,.03])))
        # vảy lửa trên trán, dọc cung mày và thái dương: càng về sau càng dài, cong ngược
        for (x0,y0,z0),(x1,y1,z1),n,l0,l1,out in(((.045,.262,.46),(.085,.345,-.20),10,.12,.44,.05),((.150,.300,.40),(.215,.350,-.16),10,.12,.50,.18),((.235,.285,.30),(.290,.270,-.22),10,.12,.50,.42),((.285,.165,.16),(.315,.120,-.26),8,.12,.44,.80),((.285,.030,.10),(.300,-.040,-.24),7,.12,.40,1.0)):
            for i in range(n):
                t=i/(n-1);p=snap(A(k*lerp(x0,x1,t),lerp(y0,y1,t),lerp(z0,z1,t)));l=lerp(l0,l1,t**.9)*rg.uniform(.88,1.15);up=1-out*.85;d=A(k*out*.55,up*.80,-.62-.35*t);d=nrm(d);cu=A(k*out*.10,up*.30,-.02);C=[p-d*.03,p+d*l*.36,p+d*l*.74+cu*l*.45,p+d*l*1.02+cu*l*1.35];P.append(sp(C,.026+.030*l,.020,'scale' if (i+n)%3 else 'fin',n=11,ref=nrm(np.cross(d,A(k*(1-out*.3),out*.4,.1))),prof=lens,edge=None))
        # lông mày dài hất ngược
        for i in range(5):
            p=snap(A(k*(.17+.030*i),.292,.40-.085*i));l=.42+.10*i;P.append(sp([p,p+A(k*.07,.10,-.10)*l*1.6,p+A(k*.20,.19,-.42)*l*1.3,p+A(k*.22,.42,-.80)*l],.050,.016,'mane' if i%2 else 'manel',n=13,ref=A(0,1,0),prof=lens,sway=lambda v,p=p,l=l:np.clip((p[2]-v[:,2])/l,0,1)))
        # râu dài mảnh uốn chữ S
        w0=snap(A(k*.150,.055,1.10));C=cr([w0,w0+A(k*.22,-.05,.10),w0+A(k*.48,-.10,-.16),w0+A(k*.60,.06,-.72),w0+A(k*.88,.24,-1.25),w0+A(k*1.02,.14,-1.95),w0+A(k*.90,.34,-2.7),w0+A(k*1.12,.56,-3.35)],64);q=tube(C,.016,'manel',raw_=True,k=6,w=W_,taper=lambda t:np.interp(t,[0,.05,.25,1],[1.5,1.,.72,.08]));q.sway=np.clip((w0[2]+.1-q.v[:,2])/3.2,0,1)*1.6;P.append(q)
        # răng trên: nanh lớn phía trước, răng nhọn xếp dọc môi
        for i,(z,L__,w_) in enumerate(((1.175,.060,.018),(1.115,.215,.036),(1.02,.075,.022),(.945,.10,.024),(.865,.075,.022),(.785,.12,.027),(.70,.075,.022),(.62,.085,.022),(.54,.060,.019),(.46,.050,.017))):
            x,y=LIP(z);p=A(k*x*.90,y+.022,z);P.append(sp([p,p+A(k*.010,-L__*.55,.012),p+A(-k*.004,-L__,-.026-L__*.12)],w_,w_*.9,'tooth',n=8,ref=A(1,0,0),prof=lambda t:np.interp(t,[0,.3,.7,1],[1.,.92,.52,0])))
    # bờm: từng chùm lớn uốn sóng, gốc dày ngọn nhọn, tỏa ra sau
    def lock(p,o,l,w,ph,mat,n=15,am=.10,dr=-.05):
        sd=nrm(np.cross(o,A(0,0,1))+A(1e-4,0,0));C=[]
        for t in np.linspace(0,1,12):C.append(p+o*(l*(.34*(1-(1-t)**2.2)))+A(0,dr*l*t*t,-l*t*.98)+sd*math.sin(ph+t*5.6)*am*l*t+o*math.sin(ph*1.7+t*6.4)*am*.8*l*t)
        for q_ in range(3 if w>.032 else 1):
          f_=np.linspace(0,1,12)[:,None]**1.4;off=sd*rg.uniform(-.17,.17)*l*f_+o*rg.uniform(-.06,.10)*l*f_+sd*(q_-1)*w*.55;C_=np.array(C)*1.+off;C_=p+(C_-p)*rg.uniform(.80,1.08);P.append(sp(C_,w*.62,w*.24,mat if q_ else 'manel' if rg.random()<.22 else mat,n=n,ref=o,prof=lambda t:np.interp(t,[0,.12,.45,.8,1],[.55,1.,.86,.42,0]),sway=lambda v:np.clip((p[2]-v[:,2])/l,0,1)**1.3*1.25))
    for ring_,(z,rr,n,l0) in enumerate(((.02,.88,24,1.25),(-.10,.95,26,1.55),(-.24,1.0,28,1.85),(-.40,1.0,28,2.15),(-.58,.95,24,2.2))):
        for i in range(n):
            a=(i+.5*(ring_%2)+rg.uniform(-.25,.25))/n*2*math.pi;c,s_=math.sin(a),math.cos(a)
            if s_<-.86:continue
            p=snap(A(c*.31*rr,.03+s_*.30*rr,max(z,-.30)))+A(0,0,min(0,z+.30));o=nrm(A(c,s_,0));l=l0*rg.uniform(.72,1.18)*(1-.22*(s_<-.2));lock(p-o*.03,o,l,rg.uniform(.040,.070),rg.uniform(0,6.28),('mane','mane','manel','mane','mane')[i%5],n=17,am=rg.uniform(.10,.17))
            if i%3==0:lock(p-o*.03+A(0,0,-.05),nrm(o+A(rg.uniform(-.3,.3),rg.uniform(-.3,.3),0)),l*.8,.030,rg.uniform(0,6.28),'manel' if i%4==1 else 'mane',n=11,am=.20)
    # hàm dưới: răng, lưỡi, râu cằm
    for k in(1,-1):
        for z,L__,w_ in((1.085,.17,.032),(1.01,.065,.020),(.93,.085,.022),(.85,.065,.020),(.76,.095,.023),(.67,.065,.020),(.58,.060,.018),(.49,.045,.016)):
            x=float(np.interp(z,[.05,.36,.62,.88,1.03,1.12],[.235,.195,.155,.130,.100,.055]));p=JA([[k*x*.90,-.150,z],[k*x*.93,-.150+L__*.55,z+.012],[k*x*.88,-.150+L__,z-.022]]);P.append(sp(p,w_,w_*.9,'tooth',n=8,ref=A(1,0,0),prof=lambda t:np.interp(t,[0,.3,.7,1],[1.,.92,.52,0])))
        for i in range(36):
            z=rg.uniform(.02,1.10);x=k*rg.uniform(.01,.13)*(1.5-.8*z);p=JA([[x,-.225+.045*z,z]])[0];l=rg.uniform(.34,.66)*(1.25 if z>.85 else 1.);ph=rg.uniform(0,6.28);C=[p+A(k*.06*l*t+math.sin(ph+5*t)*.05*l*t,-l*(.72*t-.18*t*t),-l*(.15*t+.62*t*t)) for t in np.linspace(0,1,7)];P.append(sp(C,.034,.012,'mane' if i%3 else 'manel',n=11,ref=A(k,0,.2),prof=lens,sway=lambda v,p=p,l=l:np.clip((p[1]-v[:,1])/l,0,1)*1.1))
        # râu mép
        for i in range(7):
            p=snap(A(k*.20,-.045,.30-.055*i));l=.42+.07*i;P.append(sp([p,p+A(k*.16,-.10,-.16)*l*1.5,p+A(k*.24,-.16,-.52)*l*1.2,p+A(k*.20,-.05,-1.)*l],.062,.014,'mane' if i%2 else 'manel',n=12,ref=A(0,1,0),prof=lens,sway=lambda v,p=p,l=l:np.clip((p[2]-v[:,2])/l,0,1)))
    C=JA([[0,-.11,.18],[0,-.075,.42],[0,-.080,.70],[0,-.020,.94],[0,.045,1.06]]);P.append(tube(cr(list(C),22),.075,'maw',raw_=True,k=12,w=W_,taper=lambda t:np.interp(t,[0,.6,1],[1,.82,.12])))
    P.append(loftz([(.05,-.07,.17,-.02,-.12),(.5,-.05,.125,-.01,-.085),(.9,-.035,.095,.0,-.06),(1.08,-.02,.05,.0,-.035)],'maw',name='roof'))
    P.append(loftz([(.02,-.10,.19,.02,-.24),(.16,-.10,.17,.0,-.22),(.26,-.10,.02,-.09,-.11)],'maw',name='throat'))
    # ---------------- chân: bắp nổi, phủ vảy, vuốt cong
    def limb(C,rf,mat,n=11,l=.085,cov=1.):
        C=np.asarray(C);N_=len(C);T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None];U_=[nrm(np.cross(T_[0],A(.3,.2,1.)))]
        for t_ in T_[1:]:u=U_[-1]-t_*(U_[-1]@t_);U_.append(nrm(u))
        U_=np.array(U_);B_=np.cross(T_,U_);S_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]);Lt=S_[-1];P.append(tube(C,1.,'skin',raw_=True,k=14,w=W_,taper=lambda t:np.array([rf(x) for x in np.atleast_1d(t)])))
        def at(s,a,o):
            t=np.clip(s/Lt,0,1);f=lambda X:np.stack([np.interp(s,S_,X[:,q]) for q in range(3)],-1);r=np.array([rf(x) for x in t])+o;return f(C)+(f(U_)*np.cos(a)[:,None]+f(B_)*np.sin(a)[:,None])*r[:,None]
        V=[];T=[];TO=[];s=0.;row=0
        while s<Lt-.01:
            r=rf(s/Lt);l_=l*(.55+r*4.5);da=math.pi/n*1.1
            for j in range(n):
                a=(j+.5*(row%2))/n*2*math.pi;q=at(np.minimum(np.array([s,s,s+l_*.52,s+l_*.52,s+l_*1.08,s+l_*.45]),Lt),np.array([a-da*.6,a+da*.6,a-da,a+da,a,a]),np.array([.002,.002,.009,.009,.020,.022]));o=len(V);V+=list(q);T+=[[o,o+5,o+1],[o,o+2,o+5],[o+1,o+5,o+3],[o+2,o+4,o+5],[o+3,o+5,o+4]];b=1+rg.uniform(-.07,.07);TO+=[b*.26,b*.26,b*.70,b*.70,b*1.35,b*1.0]
            s+=l_*.60;row+=1
        V=np.array(V);T=np.array(T);c0=V[T].mean(1);ax=C[np.argmin(((c0[:,None]-C[None])**2).sum(-1),1)];nn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);f=(nn*(c0-ax)).sum(1)<0;T[f]=T[f][:,::-1];P.append(Part(V,T,mat,np.zeros((len(V),2)),W_,name='lsc',tone=np.array(TO)))
    for s0,sc in((2.75,.98),(8.1,.92)):
        for k in(1,-1):
            p=BP(np.array([s0]),np.array([k*104.]),-.16)[0];e=p+A(k*.52,-.16,-.50)*sc;h=e+A(k*.22,-.42,.46)*sc;f_=h+A(k*.05,-.05,.16)*sc
            limb(cr([p,(p+e)/2+A(k*.07,.09,.02),e],16),lambda t:sc*np.interp(t,[0,.35,.75,1],[.215,.205,.135,.112]),'scale',12);limb(cr([e+A(0,.02,-.03),(e+h)/2+A(k*.02,-.03,-.05),h],16),lambda t:sc*np.interp(t,[0,.25,.7,1],[.118,.132,.082,.074]),'scale',10,.075);P.append(tube(cr([h-A(0,0,.05),h+A(k*.02,.0,.06),f_],10),.092*sc,'skin',raw_=True,k=12,w=W_,taper=lambda t:np.interp(t,[0,.4,1],[.78,1.05,.85])))
            for i in range(5):
                th=i==4;a=(i-1.5)*.46;d=nrm(A(k*.12+math.sin(a),.02,math.cos(a))) if not th else nrm(A(-k*.75,-.15,-.65));o=f_+d*.03-(A(0,0,.10) if th else 0);c1=o+d*.13*sc+A(0,.062,0)*sc;c2=o+d*.27*sc+A(0,.030,0)*sc;c3=o+d*.36*sc-A(0,.045,0)*sc;limb(cr([o,c1,c2,c3],12),lambda t:sc*np.interp(t,[0,.3,.42,.62,.74,1],[.050,.043,.050,.039,.046,.034]),'scale',7,.05);cl=[c3-d*.02,c3+d*.09*sc+A(0,.008,0),c3+d*.19*sc-A(0,.060,0)*sc,c3+d*.20*sc-A(0,.185,0)*sc];P.append(sp(cl,.040*sc,.040*sc,'horn',n=11,ref=A(0,1,0),prof=lambda t:np.interp(t,[0,.15,.6,1],[.9,1.,.58,0])))
            for i in range(6):
                t=i/5;o=e+(h-e)*t*.75;d=nrm(A(k*.55,.22,-1.));l=(.34-.03*i)*sc;P.append(sp([o,o+d*l*.45+A(0,-.01,0),o+d*l+A(0,.05,0)],.070*sc,.020,'fin' if i%2 else 'scale',n=9,ref=A(k*.2,1,0),prof=lens))
            for i in range(13):
                l=rg.uniform(.42,.85);o=e+A(0,rg.uniform(-.06,.10),0);ph=rg.uniform(0,6);P.append(sp([o+A(k*(.30*t+.07*math.sin(ph+5*t)*t)*l,(.12+.10*math.sin(ph*1.6+5*t))*l*t,-l*t) for t in np.linspace(0,1,7)],.055,.013,'mane' if i%3 else 'manel',n=11,ref=A(0,1,0),prof=lens,sway=lambda v,p=o,l=l:np.clip((p[2]-v[:,2])/l,0,1)))
    from dsculpt import squash
    for p in P:
        p.w=W_
        p.v=squash(p.v)
    return P,M
class Dm:j={'hips':(0,0,0)};sex='M';h={'fg':{'L':[],'R':[]}}
if __name__=='__main__':
    import sys,time
    prev=len(sys.argv)>1 and sys.argv[1]=='v';D='/home/claude/forge/out/dragon';forge.setlod(1. if prev else .75);reset();t=time.time();P,M=build(D);ND=dict(dragon=dict(parent='root'));G=asm.merge(Dm,P,ND);print({k:len(d['t']) for k,d in G.items()},sum(len(d['t']) for d in G.values()),round(time.time()-t,1))
    if prev:
        setup(900,560,14,(.035,.04,.07));asm.place(G,M);area([5,6,5],[0,0,0],900,3,'#fff4e8');area([-5,4,-6],[0,0,-3],1800,3,'#8fb4ff');area([5,-1,-8],[0,0,-6],900,3,'#c8a0ff');cam([1.9,1.05,3.0],[0,.14,.25],32);render('/tmp/dr1.png');cam([6,2.6,4.5],[0,0,-3.2],46);render('/tmp/dr2.png')
        import cv2;cv2.imwrite('/tmp/dragon.jpg',np.vstack([cv2.imread('/tmp/dr1.png')[:,:,:3],cv2.imread('/tmp/dr2.png')[:,:,:3]]));cam([.35,.35,4.6],[0,.12,.3],26);render('/tmp/dr3.png')
    else:
        for k in range(1):asm.vao(G,n=16,dist=.30)
        print(asm.export(Dm,G,M,ND,D,dict(dragon=1)))
