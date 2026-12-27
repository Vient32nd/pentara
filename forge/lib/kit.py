from hair import *
def levels(b):
    J=b.j;return dict(neck=J['neck'][1],sh=J['shL'][1],chest=J['chest'][1],waist=J['spine'][1]-(.02 if b.sex=='M' else -.05),hip=J['hips'][1],leg=J['thL'][1],head=J['head'][1])
def splitmesh(v,t,uv,w,g):
    """cắt tam giác theo mặt g(v)=0 để ranh giới vật liệu gọn mép; uv theo góc"""
    d=g(v);d=np.where(abs(d)<1e-7,1e-7,d);S=d[t]>0;k=S.sum(1);keep=(k==0)|(k==3);T=[t[keep]];U=[uv[keep]];nv=[v];nw=[w];n=len(v)
    for lone in(1,2):
        sel=np.flatnonzero(k==lone)
        if not len(sel):continue
        tt,uu,ss=t[sel],uv[sel],S[sel];i=np.argmax(ss if lone==1 else ~ss,axis=1);r=np.arange(len(sel));A0,B0,C0=tt[r,i],tt[r,(i+1)%3],tt[r,(i+2)%3];ua,ub,uc=uu[r,i],uu[r,(i+1)%3],uu[r,(i+2)%3];p=(d[A0]/(d[A0]-d[B0]))[:,None];q=(d[A0]/(d[A0]-d[C0]))[:,None];ab=v[A0]+(v[B0]-v[A0])*p;ac=v[A0]+(v[C0]-v[A0])*q;wab=w[A0]+(w[B0]-w[A0])*p;wac=w[A0]+(w[C0]-w[A0])*q;uab=ua+(ub-ua)*p;uac=ua+(uc-ua)*q;ia=n+np.arange(len(sel));ic=ia+len(sel);n+=2*len(sel);nv+=[ab,ac];nw+=[wab,wac]
        T+=[np.stack([A0,ia,ic],1),np.stack([ia,B0,C0],1),np.stack([ia,C0,ic],1)];U+=[np.stack([ua,uab,uac],1),np.stack([uab,ub,uc],1),np.stack([uab,uc,uac],1)]
    return np.vstack(nv),np.vstack(T),np.vstack(U),np.vstack(nw)
def bodyparts(b,rule,cuts=()):
    """thân gốc: rule(y,|x|,z,xương) -> vật liệu / None; cuts: các hàm g(v) cắt gọn mép"""
    V,T_,UV,W=b.v,b.t,b.tuv,b.w
    for g in cuts:V,T_,UV,W=splitmesh(V,T_,UV,W,g)
    c=V[T_].mean(1);d=[JN[i] for i in W[T_].sum(1).argmax(1)];m=np.array([rule(p[1],abs(p[0]),p[2],k) or '' for p,k in zip(c,d)],object);ok=m!='';t=T_[ok];uv=UV[ok];mm=m[ok];key=np.concatenate([t.reshape(-1,1),np.round(uv.reshape(-1,2)*8192)],1);_,fi,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);vi=t.reshape(-1)[fi];return Part(V[vi],inv.reshape(-1,3),mm,uv.reshape(-1,2)[fi],W[vi],name='body')
def armt(b,limb='ua'):
    """tham số t dọc chi cho từng đỉnh (cả hai bên)"""
    def g(v):
        out=np.full(len(v),-9.)
        for S,k in(('L',1),('R',-1)):
            L=b.limbs[limb+S];m=v[:,0]*k>0;out[m]=((v[m]-L.a)@L.x)/L.L
        return out
    return g
def skin_tex(b,out,skin):
    ref=np.array([.965,.87,.79]);s=cv2.imread(tfile(b.h['src'],'Body_00')).astype(np.float32)/255;s=cv2.resize(s,(1024,1024),interpolation=cv2.INTER_AREA);r=np.clip(s[:,:,::-1]/ref,0,1.1);r=1-(1-r)*[.7,.9,.9];cv2.imwrite(out,(np.clip(r*hexf(skin),0,1)[:,:,::-1]*255).astype(np.uint8));return out
def P2(*a):return [tuple(map(float,q)) for q in a]
# ---------------------------------------------------------------- giáp ngực
def chest(b,mat='metal',trim='gold',off=.012,style='pec',fil=True,gemm='gem',gshape='rhomb',gsize=(.017,.03),ab=3,abmat=None,back=True,tw=.0085,ribs=0,ribm=None,low=None,dv=0,pk='s',prot=.5):
    T=b.torso;Lv=levels(b);s,c,w=Lv['sh'],Lv['chest'],Lv['waist'];M=b.sex=='M';out=[];top=s+.050;pb=c-.045+dv if M else c-.070+dv;o=lambda u,v:off+.010*np.sin(np.clip(v,0,1)*math.pi)
    abmat=abmat or mat
    for i in range(ab):  # nẹp bụng xếp lớp từ dưới lên
        k=i/max(1,ab);y1=lerp(w-.015,pb+.02,k);y0=y1+(pb-w+.05)/ab*1.35;a=lerp(50,64,k);g=T.patch([(-a,y0),(-a*.5,y0-.004),(0,y0-.012),(a*.5,y0-.004),(a,y0)],[(-a*1.05,y1+.012),(-a*.5,y1+.004),(0,y1-.026),(a*.5,y1+.004),(a*1.05,y1+.012)],off=off*.55+.0035*i,sharp_b=(2,),sharp_t=(2,));out.append(plate(g,abmat,trim,tw=tw*.72,ht=.0028,nu=20,nv=5,ku=(.5,),crease=[('u',.5,.006,.16)],bulge=.002,out='y',w='body',name='ab'))
    if style=='pec':
        for sd in(1,):
            t=[(4,top-.012),(24,top+.002),(46,top-.004),(62,top-.040)];bt=[(4,pb-.022),(24,pb-.030),(50,pb-.020),(88,pb+.026)];md=[(4,(top+pb)/2),(28,(top+pb)/2-.008),(56,(top+pb)/2),(80,(top+pb)/2-.01)]
            bul=.0065 if M else .012
            plat=lambda x:np.clip(x*1.75,0,1)**1.4*(3-2*np.clip(x*1.75,0,1)**1.4) if M else x
            g=T.patch(t,bt,off=lambda u,v:off+(bul*.82*np.minimum(1,plat(np.sin(np.clip(v,0,1)*math.pi)**.8*np.sin(np.clip(u*.86+.1,0,1)*math.pi)**.7))-.0045*smooth(.35,.95,v)*(1-abs(u-.45)*.9)+.0035*smooth(.45,.0,v) if M else bul*np.sin(np.clip(v,0,1)*math.pi)**.8*np.sin(np.clip(u*.86+.1,0,1)*math.pi)**.7),mid=md);p=plate(g,mat,trim,tw=tw,nu=16,nv=12,bulge=.0015 if M else .004,out='y',w='body',crease=[(lambda U,V:V-.36*U-.30,.0,.0045,.10)],name='pec');q=[p]
            if fil:q+=filig(g,baroque(.46,.50,.43,asp=1.15,kind=pk,rot=prot),r=.0027,h=.0150,out='y',w='body')
            out+=both(q)
        g=T.patch([(-9,top-.004),(0,top-.020),(9,top-.004)],[(-6,pb-.055),(0,pb-.095),(6,pb-.055)],off=lambda u,v:off+.014+.004*np.sin(v*math.pi),sharp_b=(1,),sharp_t=(1,));out.append(plate(g,trim,trim,tw=.004,ht=.002,nu=8,nv=14,ku=(.5,),crease=[('u',.5,.006,.4)],out='y',w='body',name='sternum'))
    if ribs:
        for i in range(ribs):
            y=pb-.030-i*(pb-w)/ribs*.86
            for sd in(1,-1):
                a=np.linspace(6,86-4*i,12);C=T(a*sd,y-.030*smooth(6,40,a)*1.0+.050*smooth(35,86,a),off+.012-.004*smooth(50,86,a));out.append(spike(C,.0068,.0055,ribm or trim,n=18,ref=lambda c:c*[1,0,1],w='body',prof=lambda t:np.interp(t,[0,.12,.6,1],[.55,1,.8,.02])))
    if gemm:
        y=(top+pb)/2+.012;p=T(np.array([0.]),np.array([y]),off+.0215)[0];out+=gem(p,A(0,.12,1),A(0,1,0),*gsize,gemm,trim,gshape,w='chest')
    if back:
        g=T.patch([(112,top-.05),(140,top-.004),(180,top+.004),(220,top-.004),(248,top-.05)],[(96,pb+.02),(140,pb-.045),(180,pb-.10),(220,pb-.045),(264,pb+.02)],off=off+.004,sharp_b=(2,));out.append(plate(g,mat,trim,tw=tw,nu=26,nv=14,ku=(.5,),crease=[('u',.5,.007,.05)],bulge=.006,out='y',w='body',name='backplate'))
        for i in range(3):
            y=pb-.085-i*.045;a=26-3*i;g=T.patch([(180-a,y+.030),(180,y+.018),(180+a,y+.030)],[(180-a*.8,y-.012),(180,y-.036),(180+a*.8,y-.012)],off=off*.6-.001*i+.006,sharp_b=(1,),sharp_t=(1,));out.append(plate(g,mat,trim,tw=.0055,ht=.0025,nu=10,nv=5,ku=(.5,),crease=[('u',.5,.005,.3)],out='y',w='body'))
    return out
def neckguard(b,mat='metal',trim='gold',h=.05,off=.010,fl=.012,gemm=None):
    T=b.torso;n=levels(b)['neck'];g=lambda u,v:T((u-.5)*330,n+.002+h*(1-v)-.020*np.cos((u-.5)*330*D2)*(1-v)*0-.012*np.cos((u-.5)*330*D2),off+fl*(1-v)**1.6);out=[plate(g,mat,trim,tw=.0065,ht=.003,nu=30,nv=6,out='y',back=True,backmat='dark',w={'neck':.55,'chest':.45},name='gorget')]
    if gemm:out+=gem(T(np.array([0.]),np.array([n+.012]),off+.012)[0],A(0,.1,1),A(0,1,0),.0095,.013,gemm,trim,'oval',w={'neck':.5,'chest':.5})
    return out
def belt(b,mat='leather',trim='gold',y=None,h=.042,off=.012,gemm='gem',size=(.030,.024),shape='rhomb',studs=0,tilt=0):
    T=b.torso;y=(levels(b)['hip']+.030) if y is None else y;fn=lambda u,v:T(u*360,y+h*(.5-v)-tilt*np.cos(u*2*math.pi),off);out=[plate(lambda u,v:fn(np.clip(u,0,.9999),v),mat,trim,tw=.0065,ht=.0028,nu=56,nv=3,sides='tb',out='y',w='body',name='belt')]
    c=T(np.array([0.]),np.array([y-tilt]),off+.010)[0]
    if gemm:
        x,q=size;g=lambda u,v:c+np.stack([(u-.5)*2*x*1.75,(.5-v)*2*q*1.6*(1-abs(u*2-1)**1.5*.55),-.028*(u*2-1)**2],-1);out.append(plate(g,trim,trim,tw=.005,ht=.003,nu=14,nv=8,out=A(0,0,1),ku=(.5,),w='body'));out+=gem(c+A(0,0,.007),A(0,0,1),A(0,1,0),x*.72,q*.86,gemm,trim,shape,w='hips')
    for i in range(studs):
        a=(i+.5)/studs*360
        if min(a,360-a)<22:continue
        p=T(np.array([a]),np.array([y-tilt*math.cos(a*D2)]),off+.007)[0];n=nrm(p*[1,0,1]);out+=[gem(p,n,A(0,1,0),.006,.006,trim,trim,'rhomb',claws=0,w='body')[0]]
    return out
# ---------------------------------------------------------------- vạt áo / vải treo quanh hông
import drape as DR
TRC={'gold':'trimc'}
LEGS={}
def legc(b):
    k=id(b)
    if k not in LEGS:LEGS[k]=DR.legs(b)
    return LEGS[k]
def fold(nf,amp,seed=0,sharp=.65,k0=.25):
    r=np.random.default_rng(seed);ph=r.uniform(0,6.28);w=r.uniform(-.25,.25);j=r.uniform(.8,1.2,6)
    def f(u,v):
        x=u*nf*math.pi*2+ph+np.sin(u*5+ph)*.7+w*v*3+np.sin(v*3+u*4+ph)*.35;s=np.sin(x);s=np.sign(s)*abs(s)**sharp;s2=np.sin(x*2.07+1.3+ph)*.28;return amp*(k0+(1-k0)*np.clip(v,0,1)**.85)*(s+s2)*(.75+.25*np.sin(u*9+ph*2))
    return f
def panel(b,a0,a1,y0,y1,wid=1.,tip=.10,flare=.30,back=0,off=.018,nf=2,amp=.010,mat='cloth',lin='lining',trim='gold',tw=.0055,seed=0,curl=0,nu=22,nv=26,split=None,shape='point',w=None,wave=.0,wph=0,tipx=0,lift=0,th=.0022,ht=.0010,ystart=None,uvs=(1,1),name='panel',side=0,fil=None,full=1.36,lam=.092,soft=1.):
    """vạt vải từ góc a0..a1 (độ) ở độ cao y0 rủ xuống y1; back: đẩy ra sau; tip: đuôi nhọn"""
    T=b.torso;F=fold(nf,amp,seed);am=(a0+a1)/2;ha=(a1-a0)/2;d=A(math.sin(am*D2),0,math.cos(am*D2));Lh=y0-y1
    def fn(u,v):
        s=u*2-1;w_=1+(wid-1)*v;a=am+ha*s*np.interp(v,[0,.15,1],[1,1,1]);
        if shape=='point':e=tip*(1-abs(s-tipx))
        elif shape=='bat':q=abs(np.mod((s+1)*2.5,1)-.5)*2;e=tip*(q**1.8)
        elif shape=='swallow':e=tip*abs(s)**1.3
        elif shape=='round':e=tip*np.sqrt(np.maximum(0,1-s*s))
        elif shape=='slant':e=tip*(s*side*.5+.5)
        else:e=0*s
        L=Lh+e-tip*.5;y=y0-L*v+lift*np.sin(v*math.pi)*0
        base=T(a,np.maximum(y0-L*v*.35,y0-.12),off+F(u,v)+flare*Lh*(v**1.25)*.55);sd=A(d[2],0,-d[0]);p=base.copy();p[...,1]=y;p=p+sd*((s*ha*D2*.15*(w_-1)*2.2*Lh)[...,None]);p[...,2]-=back*Lh*v**1.5;p=p+d*((curl*np.maximum(0,v-.55)**2*3*Lh)[...,None]+(wave*np.sin(v*6.5+wph+u*1.2)*v)[...,None]);p[...,1]=np.maximum(p[...,1],.02);return p
    trim=TRC.get(trim,trim)
    if soft and DR.ON:fn=DR.drape(fn,nu=int(np.clip(1.9*np.linalg.norm(np.diff(fn(np.linspace(0,1,24),np.full(24,.96)),axis=0),axis=1).sum()/lam*9,36,130)),nv=48,full=(1+.06*soft,1+(full-1)*soft),lam=lam,amp=max(.006,amp*.6),keep=.010,body=b,caps=legc(b),coff=min(off*.6,.012),seed=int(seed*7+a0));nu=int(np.clip(fn.W/lam*12,28,76)) if hasattr(fn,'W') else nu;nv=int(nv*1.15)
    P=plate(fn,mat,trim,tw=tw,ht=ht,th=th,gap=.003,gd=.0006,nu=nu,nv=nv,out=d+A(0,0,0),back=True,backmat=lin,ku=((.5+tipx/2,) if shape=='point' else ()),w=w or (lambda v:b.skirt(v,y0)),sway=lambda u,v:np.clip(v,0,1)**1.3*Lh/.8,uvs=uvs,name=name,tone=lambda u,v:.62+.45*v**.6);out=[P]
    if fil:out+=filig(fn,fil,r=.0013,h=th+.0008,mat='trimc',out=d,w=P.w,sway=lambda u,v:np.clip(v,0,1)**1.3*Lh/.8)
    return out
def cape(b,a0=78,y0=None,y1=.10,mat='cape',lin='lining',trim='gold',off=.035,flare=.36,nf=5,amp=.022,tip=.10,shape='bat',n=5,seed=3,tw=.0075,back=.12,spread=1.35,nu=64,nv=40,w=None,uvs=(1,1),drape=.03,name='cape',th=.0024,wave=.03,full=1.46,lam=.135,soft=1.):
    """áo choàng sau lưng, vắt từ vai"""
    T=b.torso;Lv=levels(b);y0=(Lv['sh']+.055) if y0 is None else y0;F=fold(nf,amp,seed,.7,.12);J=b.j;xs=J['shL'][0]+.035
    top=Curve([(xs,y0-.050,.030),(xs*.96,y0-.005,-.035),(xs*.62,y0+.030,-.088),(xs*.3,y0+.040,-.108),(0,y0+.040,-.112),(-xs*.3,y0+.040,-.108),(-xs*.62,y0+.030,-.088),(-xs*.96,y0-.005,-.035),(-xs,y0-.050,.030)])
    def fn(u,v):
        s=u*2-1;t=top(u);q=np.mod((s+1)*n/2,1);e=tip*(abs(q-.5)*2)**1.7 if shape=='bat' else tip*(1-abs(s)) if shape=='point' else tip*abs(s)**1.4 if shape=='swallow' else 0*s;L=(t[...,1]-y1)+e-tip*.6;x=t[...,0]*(1+(spread-1)*v**.9);z=t[...,2]-off*np.sin(np.minimum(1,v*3)*math.pi/2)-flare*.45*v**1.35-back*v**2+.18*(abs(s)**2.2)*v**.8*.6;y=t[...,1]-L*(v**1.02);f=F(u,v)*(1-.35*abs(s)**3);p=np.stack([x+f*s*.55,y+drape*np.sin(s*math.pi)**2*np.exp(-((v-.09)/.06)**2)*0,z+f+wave*np.sin(v*5+s*2.2+seed)*v**1.5],-1);p[...,1]=np.maximum(p[...,1],.016);return p
    def W(v):
        n_=len(v);W=np.zeros((n_,len(JN)));y=v[:,1];k=smooth(y0-.02,y0-.55,y);k2=smooth(.95,.35,y);W[:,JN.index('chest')]=1-k;W[:,JN.index('spine')]=k*(1-k2)*.7;W[:,0]=k*(1-k2)*.3+k2;return W
    trim=TRC.get(trim,trim)
    if soft and DR.ON:fn=DR.drape(fn,nu=120,nv=84,full=(1+.10*soft,1+(full-1)*soft),lam=lam,amp=.016,keep=.006,steps=560,body=b,caps=legc(b),coff=.018,seed=seed,top=.25,selfd=.010,bend=.16);nu=int(np.clip(fn.W/lam*11,60,150)) if hasattr(fn,'W') else nu;nv=int(nv*1.15)
    return [plate(fn,mat,trim,tw=tw,ht=.0012,th=th,gap=.004,gd=.0008,nu=nu,nv=nv,sides='lrb',out=A(0,0,-1),back=True,backmat=lin,w=w or W,sway=lambda u,v:np.clip(v,0,1)**1.25*1.5,uvs=uvs,name=name,tone=lambda u,v:.55+.5*v**.5)],fn
def collar(b,h=.17,a0=52,fl=.07,mat='cape',lin='lining',trim='gold',y=None,off=.030,pt=.05,tw=.0075,back=.03,tipw=1.0):
    """cổ áo dựng xoè, hai mũi nhọn"""
    T=b.torso;Lv=levels(b);y=(Lv['neck']-.012) if y is None else y
    def fn(u,v):
        s=u*2-1;a=180+s*(180-a0);k=1-v;hh=h*(.62+.38*np.cos(s*math.pi*.5)**.8)+pt*np.exp(-((abs(s)-.80)/.13)**2)*tipw-h*.62*smooth(.86,1.0,abs(s));r=off+fl*k**1.4*(1+.35*abs(s))+.004;p=T(a,y-.02*np.cos(a*D2)*0+0*k,r);p=p.copy();p[...,1]=y-.030*smooth(.55,1.,abs(s))+hh*k;p[...,2]-=back*k**1.2;p[...,0]*=1+.10*k*abs(s);return p
    return [plate(fn,mat,TRC.get(trim,trim),tw=tw*.8,ht=.0016,th=.0038,nu=44,nv=10,sides='tlr',out=('c',0,y+.05,.02),back=True,backmat=lin,w={'chest':.9,'neck':.1},name='collar',tone=lambda u,v:.75+.3*(1-v))]
# ---------------------------------------------------------------- tay
def arm(b,side='L',mat='metal',trim='gold',cuff=True,elbow=True,claw=.0,fil=True,gemm='gem',flare=.018,spk=2,glove='glove',fmat=None,rere=True,off=.008,sp=.055,smat=None,fk='pal'):
    S=side;F=b.limbs['fa'+S];U=b.limbs['ua'+S];out=[];c=limb_out(F);k=1 if S=='L' else -1;w={'el'+S:1.}
    # bao cẳng tay: hai mảnh ôm, mảnh ngoài nhọn trùm khuỷu
    top=[(-60,.12),(0,.10),(45,.02),(90,-.16),(135,.02),(180,.10),(240,.12)];bot=[(-60,.90),(0,.93),(60,.97),(90,1.02),(120,.97),(180,.93),(240,.90)]
    f=lambda u,v:off+flare*(1-v)**2.2+flare*.55*v**4;g=F.patch(top,bot,off=f,sharp_t=(3,),sharp_b=(3,));out.append(plate(g,mat,trim,tw=.0085,nu=26,nv=14,ku=g.k,crease=[('u',.5,.006,.10)],bulge=.002,out=c,w=w,back=True,backmat='dark',name='bracer'))
    if fil:out+=filig(g,baroque(.5,.62,.26,asp=.95,kind=fk),r=.0022,h=.0118,out=c,w=w)
    if gemm:p=F(np.array([90.]),np.array([.33]),off+.0165)[0];n=F(np.array([90.]),np.array([.33]),off+.05)[0]-p;out+=gem(p,n,-F.x,.0098,.016,gemm,trim,'drop',w=w)
    g=F.patch([(-120,.16),(-90,.12),(-60,.16)],[(-120,.88),(-90,.92),(-60,.88)],off=off*.5);out.append(plate(g,glove,trim,tw=.004,ht=.002,nu=6,nv=8,out=c,w=w))
    if spk:
        for i in range(spk):
            t0=.10+.20*i;q0=F(np.array([98.]),np.array([t0]),off+.008)[0];d=nrm(F(np.array([98.]),np.array([t0]),.1)[0]-F(np.array([98.]),np.array([t0]),.0)[0]);L=sp*(1-.22*i);out.append(spike([q0-d*.006,q0+d*L*.45-F.x*L*.35,q0+d*L*.75-F.x*L*1.15],.0095,.0062,smat or mat,edge=trim,n=12,ref=np.cross(d,F.x),w=w))
    if rere:
        f=lambda u,v:off*.8+.010*v**2.5;g=U.patch([(-40,.40),(20,.38),(90,.30),(160,.38),(220,.40)],[(-40,.72),(20,.75),(90,.84),(160,.75),(220,.72)],off=f,sharp_b=(2,));out.append(plate(g,mat,trim,tw=.007,ht=.003,nu=20,nv=7,ku=(.5,),crease=[('u',.5,.005,.14)],out=limb_out(U),w={'sh'+S:1.},back=True,backmat='dark',name='rerebrace'))
    # mu bàn tay
    B=b.h['bones'];y0=A(0,b.h['y0'],0);h0=b.j['ha'+S];m=[B[f'J_Bip_{S}_{f}1']-y0 for f in('Index','Middle','Ring','Little')];x=nrm(m[1]-h0);nrm_=nrm(np.cross(m[0]-m[3],x));o=nrm_*(1 if nrm_[0]*k>0 else -1)
    e0,e1=m[0]+(m[0]-m[3])*.12,m[3]+(m[3]-m[0])*.16;L0=np.linalg.norm(m[1]-h0)
    g=lambda u,v:(h0-x*.018+(e1-e0)*((u-.5)*.78)[...,None])*(1-v)[...,None]+((e0+(e1-e0)*u[...,None])-x*.004+x*(.016*(1-abs(u*2-1)))[...,None])*v[...,None]+o*(.0165+.0075*(1-(u*2-1)**2)-.003*v)[...,None];out.append(plate(g,fmat or mat,trim,tw=.0045,ht=.0022,th=.0035,nu=12,nv=8,ku=(.5,),crease=[('u',.5,.0035,.25)],out=o,w='ha'+S,back=False,name='handplate'))
    out+=fingers(b,S,fmat or mat,trim,claw)
    return out
# ---------------------------------------------------------------- chân
def leg(b,side='L',mat='metal',trim='gold',knee=True,fil=True,off=.010,heel=.028,boot='boot',sole='dark',thigh=True,point=.8,gemm=None,kspike=.05,sab=True,flare=.016,shin=(.06,.90),cuffmat=None,fk='pal'):
    S=side;N=b.limbs['sn'+S];H=b.limbs['th'+S];out=[];w={'kn'+S:1.};c=limb_out(N)
    # ống ủng da bên trong
    g=N.patch([(0,.03),(180,.03),(359.9,.03)],[(0,.97),(180,.97),(359.9,.97)],off=.006);out.append(plate(g,boot,boot,tw=0,nu=26,nv=16,out=c,w=w,wall=False,name='bootshaft'))
    ft,surf=foot(b,S,heel=heel,mat=boot,sole=sole,point=point);out+=ft
    t0,t1=shin
    if mat:
        f=lambda u,v:off+flare*(1-v)**2.4+.006*v**3;g=N.patch([(-105,t0+.06),(-60,t0+.03),(-28,t0+.0),(0,t0-.09),(28,t0+.0),(60,t0+.03),(105,t0+.06)],[(-105,t1-.10),(-60,t1-.03),(-28,t1+.03),(0,t1+.09),(28,t1+.03),(60,t1-.03),(105,t1-.10)],off=f,sharp_t=(3,),sharp_b=(3,));out.append(plate(g,mat,trim,tw=.0095,ht=.0036,nu=26,nv=18,ku=(.5,),crease=[('u',.5,.010,.14)],out=c,w=w,back=True,backmat='dark',name='greave'))
        if fil:out+=filig(g,baroque(.5,.34,.21,asp=.62,kind=fk),r=.0024,h=.0152,out=c,w=w)
        g2=N.patch([(120,.10),(180,.06),(240,.10)],[(130,.62),(180,.72),(230,.62)],off=off*.7,sharp_b=(1,));out.append(plate(g2,mat,trim,tw=.007,ht=.003,nu=12,nv=12,out=c,w=w,name='calf'))
        # vòng cổ chân
        for i,tt in enumerate((.93,1.0)):
            f=lambda u,v,tt=tt:N(u*359.99,tt+.05*(v-.5),off*.9+.004*i);out.append(plate(f,trim if i==0 else mat,trim,tw=.0042,ht=.0022,nu=28,nv=2,sides='tb',out=c,w={'kn'+S:.5,'fo'+S:.5}))
    if knee and mat:
        K=b.j['kn'+S];r=float(H.r(np.array([0.]),np.array([1.]))[0])+off
        def kn(u,v,kf=1.):
            a=(u*2-1);h=.5-v;yy=h*.150*(1-abs(a)**2*.45);x=np.sin(a*1.35)*r*1.02;z=np.cos(a*1.35)*r*1.05+.012*(1-abs(a))-.05*h*h*4*.4;return K+np.stack([x,yy+.012,z],-1)
        up=lambda u,v:kn(u,v)+np.stack([0*u,.032*np.exp(-((u-.5)/.16)**2)*(1-v)**3-.030*np.exp(-((u-.5)/.16)**2)*v**3,.010*np.exp(-((u-.5)/.2)**2)],-1);out.append(plate(up,mat,trim,tw=.0075,ht=.0035,nu=18,nv=12,ku=(.5,),crease=[('u',.5,.008,.16)],bulge=.005,out=('c',*(K-A(0,0,.05))),w={'kn'+S:.55,'th'+S:.45},back=True,backmat='dark',name='knee'))
        if gemm:out+=gem(K+A(0,.012,r*1.05+.027),A(0,0,1),A(0,1,0),.012,.019,gemm,trim,'rhomb',w={'kn'+S:.55,'th'+S:.45})
        if kspike:out.append(spike([K+A(0,.05,r+.012),K+A(0,.05+kspike*.6,r+.030),K+A(0,.05+kspike*1.5,r+.026)],.012,.008,mat,edge=trim,n=10,ref=A(0,0,1),w={'kn'+S:.55,'th'+S:.45}))
    if thigh and mat:
        f=lambda u,v:off*.9+.010*v**2;g=H.patch([(-60,.40),(-20,.34),(20,.30),(70,.24),(120,.34)],[(-60,.74),(-20,.80),(20,.86),(70,.78),(120,.70)],off=f,sharp_b=(2,));out.append(plate(g,mat,trim,tw=.0085,nu=22,nv=12,crease=[('u',.45,.006,.12)],out=limb_out(H),w={'th'+S:1.},back=True,backmat='dark',name='cuisse'))
        if fil:out+=filig(g,baroque(.45,.5,.32,asp=1.2,kind='s'),r=.0023,h=.0125,out=limb_out(H),w={'th'+S:1.})
    if sab and mat:
        cf=('c',*(b.j['fo'+S]+A(0,-.07,.06)));wf={'fo'+S:1.}
        for i,(s0,s1) in enumerate(((.62,.99),(.50,.72),(.38,.60),(.26,.48))):
            g=lambda u,v,s0=s0,s1=s1,i=i:surf((u-.5)*lerp(170,190,i/3),s0+(s1-s0)*v+.05*(1-abs(u*2-1))*(v-.3)*(1 if i else .0),.004+.0028*i);out.append(plate(g,mat,trim,tw=.0055,ht=.0026,th=.004,nu=16,nv=5,ku=(.5,),crease=[('u',.5,.005,.2)],out=cf,w=wf,name='sabaton'))
    return out
def tasset(b,a,y0,L=.24,wd=26,mat='metal',trim='gold',off=.028,tip=.06,flare=.16,fil=True,gemm=None,th=.006,back=0,lam=0,tw=.0085):
    """mảnh che hông nhọn đuôi"""
    T=b.torso;d=A(math.sin(a*D2),0,math.cos(a*D2))
    def fn(u,v):
        s=u*2-1;w_=wd*np.interp(v,[0,.45,.8,1],[.82,1.,.72,.05]);l=L*v;p=T(a+s*w_,y0-.0*v,off);p=p.copy();p[...,1]=y0-l;p=p+d*(flare*l*(1-.35*v)+.012*np.sin(v*math.pi))[...,None];return p
    W=lambda v:b.skirt(v,y0+.02,k=.9);out=[plate(fn,mat,trim,tw=tw,th=th,nu=14,nv=16,ku=(.5,),sides='tblr',crease=[('u',.5,.008,.16)],bulge=.004,out=d,back=True,backmat='dark',w=W,name='tasset')]
    if fil:out+=filig(fn,baroque(.5,.42,.26,asp=.62),r=.0022,h=th+.0065,out=d,w=W)
    if gemm:p=fn(np.array([.5]),np.array([.16]))[0];out+=gem(p+d*(th+.008),d,A(0,1,0),.011,.016,gemm,trim,'drop',w=W)
    return out
