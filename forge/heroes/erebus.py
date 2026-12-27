from common import *
SEX='M';LIGHT=('#efe4ff','#a24bff','#5a3cff');META=dict(c1='#a24bff',c2='#e2b8ff');BODY=dict(uni=1.05,shoulder=1.21,armT=1.08,chestx=1.12,waistx=.95,curlR=44,curlL=38)
# thực thể vũ trụ: thân là bầu trời đêm đen tím, tóc và hào quang là lửa tím, sau đầu là hố đen có vành sáng
def flat(out,c=(255,255,255)):cv2.imwrite(out,np.full((8,8,3),c,np.uint8));return out
def disc(r0,r1,mat,o=(0,0,0),M=None,w='@halo',na=72,nr=6,dz=lambda q:0*q):
    a=np.linspace(0,2*math.pi,na+1);q=np.linspace(0,1,nr);R=(r0+(r1-r0)*q)[:,None];V=np.stack([R*np.sin(a)[None],R*np.cos(a)[None],np.repeat(np.asarray(dz(q))[:,None],na+1,1)],-1).reshape(-1,3);I=np.arange(nr*(na+1)).reshape(nr,na+1);a_,b_,c_,d_=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];t=np.concatenate([np.stack([a_,d_,c_],-1).reshape(-1,3),np.stack([a_,c_,b_],-1).reshape(-1,3)]);uv=np.stack([np.tile(a/(2*math.pi),nr),np.repeat(q,na+1)],1);V=V if M is None else V@np.asarray(M).T;return Part(V+np.asarray(o,float),t,mat,uv,w)
def build(b,D):
    f=Face(b,eyeh=.80,browang=.46,low=1.12,tilt=.0070,smile=.02,browth=1.25);SK='#a08ce0';Lv=levels(b);T=b.torso;H=f.H;r=np.random.default_rng(7)
    def stars(col,x,y,z,ax,fr,mix,mul):
        # vệt sáng dưới mắt và giữa trán
        g=np.array([.86,.62,1.]);k=np.exp(-((ax-(.036+.16*(.004-y)))/.0013)**2)*smooth(-.052,-.040,y)*smooth(.000,-.008,y);k=np.maximum(k,.85*np.exp(-((ax-(.047+.10*(.004-y)))/.0010)**2)*smooth(-.036,-.026,y)*smooth(.002,-.006,y));k=np.maximum(k,np.exp(-((ax-.0)/.0015)**2)*smooth(.066,.076,y)*smooth(.118,.104,y));return col*(1-(k*fr)[...,None])+g*(k*fr)[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#c86bff',iris2='#ffffff',brow='#b98aff',line='#08020f',pupil='slit',emit=3.4,lips='#b06ae0',shad=.62,shadow='#3a1a8a',blush=.05,contour=.75,warm=[.62,.48,.95],fn=stars)
    w=cv2.imread(D+'/white.png');cv2.imwrite(D+'/white.png',np.clip(w*np.array([.80,.52,.60]),0,255).astype(np.uint8))
    tx=flat(D+'/cosw.png')
    mats(M,b,D,SK,main='#1d1038',mainr=.22,coat=.7,gold='#a88bf0',goldr=.20,suit='#0b0618',cloth='#150a2c',lining='#2a0f5a',cape='#0c0620',gem='#d9a0ff',gemk=2.4,glow='#c07bff',boot='#0d071c',glove='#0c0619',leather='#170c2c',steel='#8d78d8',edge='#e6d4ff',cos=dict(c='#0b0518',rough=.34,coat=.35),cosc=dict(c='#10082a',rough=.62,sheen=.3))
    for n,e in(('vflm',1.),):M[n]=pmat(n,'#ffffff',0,.6,emit=e,ec='#a24bff',tex=tx,vcol=False)
    q=nothigh(under(b,glove=False),b);q.m=np.array(['cos' if x in('suit','bodyskin') else x for x in np.asarray(q.m,object)],object);P.append(q)
    fl=Hair(b,f)
    def HL(C,wd,**k):
        q=fl.lock(C,wd,mat='vflm',root=.80,tip=1.0,flat=.34,**k);n=len(q.v)//9;x=np.array([1,.62,.22,-.18,-.6,-1,-.4,.4,1.]);q.uv=np.stack([np.tile((x+1)/2,n),np.repeat(1-np.linspace(0,1,n),9)],1);return q
    def lick(p,d,L,wd,W,ref=None,bend=.16,n=14):
        p=np.asarray(p,float);d=nrm(np.asarray(d,float));s=nrm(np.cross(d,A(0,0,1) if ref is None else ref));k=1 if r.random()<.5 else -1;C=cr([p-d*.012,p+d*L*.30+s*k*L*bend*.7,p+d*L*.66-s*k*L*bend*.5,p+d*L+s*k*L*bend],n);q=HL(C,wd,ref=nrm(np.asarray(ref if ref is not None else A(0,0,1),float)));q.w=W;q.sway=np.repeat(np.linspace(0,1.1,len(q.v)//9),9)[:len(q.v)] if len(q.v)%9==0 else q.sway;return q
    # ---- tóc lửa: bắt đầu từ đường chân tóc, cuộn ngược lên và ra sau, lớp ngoài to, lớp trong mảnh và sáng
    L_=LINE['peak'];cp_=fl.cap(L_,off=.003);cp_.m=np.array(['cos']*len(cp_.t),object);P.append(cp_);bk=lambda p_,t:A(0,.10,-.36*(1-t))
    for ring,(nn,L,wd,azm,up_,out_) in enumerate(((15,.19,.030,78,.62,.62),(15,.27,.036,96,.85,.44),(13,.33,.040,120,1.0,.30),(9,.37,.042,150,1.1,.18))):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm+r.uniform(-3,3);yl=L_(abs(az));bst=None
            for el in np.arange(-30,88,2):
                p,d=fl.scalp(az,el)
                if p[1]-H[1]>yl+ring*.022-.004:bst=(p,d);break
            if bst is None:continue
            p,d=bst;k=1.22 if abs(az)<30 else 1.;C=fl.flow(p-d*.006,nrm(d*out_+A(math.sin(az*D2)*.18,up_,-.20)),L*k*r.uniform(.82,1.18),n=18,grav=-.40,style=bk,off=.010+.008*ring,stiff=.52,wave=.046,wf=1.1,ph=i*2.1+ring*1.4);P.append(HL(C,wd*r.uniform(.85,1.15)))
            if ring%2==0:P.append(HL(C[:int(len(C)*.72)]+d*.010,wd*.46))
    for s_ in(1,-1):
        for az,el,L in((90,16,.26),(104,0,.28),(120,-12,.28),(140,-16,.30),(160,-16,.30),(178,-16,.28),(100,34,.32),(126,20,.34),(152,16,.36),(172,28,.38)):p,d=fl.scalp(az*s_,el);C=fl.flow(p-d*.004,nrm(d*.62+A(0,.42,-.45)),L*r.uniform(.9,1.15),n=18,grav=-.34,off=.010,stiff=.55,wave=.028,wf=1.2,ph=az);P.append(HL(C,.036))
    # vòng trán mảnh và bốn gai tinh thể hai bên thái dương
    at=facefn(f);C=[]
    for a_ in np.linspace(-96,96,49):
        yl=L_(abs(a_));q0=None
        for el in np.arange(-30,88,1.):
            p,d=fl.scalp(a_,el)
            if p[1]-H[1]>yl+.001:q0=p+d*.0065;break
        if q0 is not None:C.append(q0)
    C=np.array(C);C=np.stack([np.convolve(np.r_[[C[0,i]]*3,C[:,i],[C[-1,i]]*3],np.ones(7)/7,'valid') for i in range(3)],1);P.append(tube(C,.0046,'gold',raw_=True,k=8,w='head'));c=C[len(C)//2]+A(0,-.002,.009);P+=gem(c,A(0,.25,1),A(0,1,0),.0115,.0185,'gem','gold','rhomb',w='head')
    for s_ in(1,-1):
        for az,L in((38,.10),(60,.17),(82,.24)):p,d=fl.scalp(az*s_,30);u=nrm(d*.55+A(0,.85,-.35));P.append(spike([p+d*.004,p+d*.020+u*L*.45,p+d*.004+u*L+A(0,.02,-.02)],.0125,.0070,'metal',edge='gold',n=11,ref=d,w='head',prof=lambda t_:np.interp(t_,[0,.25,.6,1],[.6,1.,.62,0])))
    # ---- giáp ngực đá đen, lõi sao giữa ngực
    P+=chest(b,ab=4,gemm=None,pk='s',fil=True);p=T(np.array([0.]),np.array([Lv['chest']+.006]),.034)[0];P+=[lathe([(0,.010),(.026,.007),(.033,-.001),(0,-.004)],'gold',30,o=p,M=rotx(math.pi/2),w='chest')];P+=gem(p+A(0,0,.007),A(0,.05,1),A(0,1,0),.020,.020,'gem','gold','oval',w='chest')
    for i in range(8):a=i*45*D2;d=A(math.sin(a),math.cos(a),0);P.append(spike([p+d*.030,p+d*.050,p+d*(.105 if i%4==0 else .080 if i%2==0 else .058)],.0080,.0042,'metal',edge='gold',n=8,ref=A(0,0,1),w='chest'))
    for s_ in(1,-1):
        for (a0,y0,a1,y1) in((8,Lv['chest']-.02,40,Lv['waist']+.05),(20,Lv['chest']+.05,58,Lv['chest']+.09)):P.append(tube(T(np.linspace(a0,a1,10)*s_,np.linspace(y0,y1,10),.0250 if y0>Lv['chest'] else .0215),.0016,'glow',raw_=True,k=5,w='body'))
    P+=neckguard(b,'metal','gold',h=.046,fl=.016);P+=belt(b,'leather','gold',gemm='gem',size=(.022,.026),shape='rhomb',h=.044)
    for S in 'LR':
        q,Sh=pauldron(b,[dict(r=(.128,.098,.104),el0=.62,el1=1.05,az=66,pt=.30,flare=.05,nv=6,tw=.006),dict(r=(.126,.108,.114),el0=.38,el1=.88,az=72,pt=.36,flare=.08,up=.012,nv=7,tw=.006),dict(r=(.122,.116,.122),el0=.14,el1=.64,az=78,pt=.40,flare=.10,up=.022,nv=8,tw=.006),dict(r=(.116,.122,.128),el0=-.10,el1=.40,az=82,pt=.44,flare=.12,up=.034,nv=9,tw=.007)],side=S,tilt=12,off=(0,.020,0));P+=q;w={'chest':.45,'sh'+S:.55};R3=(.116,.122,.128)
        for az,L in((-30,.15),(-4,.22),(24,.17)):p=Sh(np.array([az*1.]),np.array([.36]),R3)[0];d=nrm(Sh.X*.62+Sh.Y*.95+Sh.Z*math.sin(az*D2)*.7);P.append(spike([p-d*.012,p+d*L*.5+Sh.X*.012,p+d*L+Sh.Y*.030-Sh.X*.012],.0150,.0080,'metal',edge='gold',n=13,ref=nrm(np.cross(d,Sh.Z)*.2+Sh.Z),w=w,prof=lambda t:np.interp(t,[0,.25,.6,1],[.7,1.,.62,0])))
        p=Sh(np.array([0.]),np.array([.50]),R3,.10)[0]+Sh.X*.012+Sh.Y*.010;P+=gem(p,nrm(Sh.X+Sh.Y*.6),Sh.Y,.014,.020,'gem','gold','rhomb',w=w)
        # lửa trên vai
        for i in range(9):az=(i-4)*21+r.uniform(-6,6);p=Sh(np.array([az*1.]),np.array([r.uniform(.45,.80)]),R3)[0];d=nrm(Sh.X*r.uniform(.05,.42)+Sh.Y*1.0+Sh.Z*(math.sin(az*D2)*.4-.30));P.append(lick(p,d,r.uniform(.22,.38)*(1.15-.10*abs(i-4)),.044,w,ref=Sh.Z))
        P+=arm(b,S,claw=.026,spk=3,sp=.075,smat='metal',gemm='gem',fil=True,flare=.012,glove='cos');F=b.limbs['fa'+S];U=b.limbs['ua'+S]
        for i in range(8):a=90+(i-3.5)*24;t=.10+.10*(i%3);p=F(np.array([a*1.]),np.array([t]),.014)[0];n_=nrm(F(np.array([a*1.]),np.array([t]),.1)[0]-p);P.append(lick(p,nrm(n_*.55-F.x*1.1 if hasattr(F,'x') else n_),r.uniform(.15,.25),.034,{'el'+S:1.},ref=np.cross(n_,F.x)))
        P+=leg(b,S,kspike=.055,fil=True,gemm='gem',flare=.020,heel=.020,point=.95);N=b.limbs['sn'+S]
        for i in range(7):a=-90+(i-3)*30;t=.55+.12*(i%3);p=N(np.array([a*1.]),np.array([t]),.022)[0];n_=nrm(N(np.array([a*1.]),np.array([t]),.1)[0]-p);P.append(lick(p,nrm(n_*.7+A(0,1.,-.25)),r.uniform(.18,.30),.038,{'kn'+S:1.},ref=np.cross(n_,A(0,1,0))))
    # ---- tà áo sao, viền cháy
    y=Lv['hip']+.020;P+=panel(b,-19,19,y,.12,wid=1.05,tip=.20,flare=.14,nf=1.1,amp=.008,off=.032,seed=3,mat='cosc',lin='lining',nu=16)
    for s_ in(1,-1):
        P+=panel(b,min(s_*24,s_*100),max(s_*24,s_*100),y+.002,.08,wid=1.14,tip=.20,flare=.34,nf=2.4,amp=.016,seed=4,off=.024,nu=24,mat='cosc',lin='lining',shape='slant',side=-s_);P+=panel(b,min(s_*94,s_*182),max(s_*94,s_*182),y,.05,wid=1.2,tip=.16,flare=.46,back=.18,nf=3,amp=.020,seed=9,off=.020,nu=26,mat='cosc',lin='lining',shape='slant',side=s_)
        P+=tasset(b,s_*44,y+.030,L=.27,wd=18,off=.038,gemm='gem');P+=tasset(b,s_*80,y+.030,L=.23,wd=17,off=.036,flare=.22)
    cp,_=cape(b,tip=.20,n=5,y1=.04,flare=.62,back=.20,spread=1.5,mat='cosc',lin='lining');P+=cp
    # ---- mảnh thiên thạch trôi quanh
    for i in range(4):
        W=f'@orb{i}';k=.55+.25*(i%2);o=A(0,0,0)
        for d,L in((A(0,1,0),.13),(A(0,-1,0),.19),(A(1,.1,0),.060),(A(-1,-.1,0),.055),(A(0,0,1),.05),(A(0,0,-1),.05)):P.append(spike([o-d*.004,o+d*L*k*.5,o+d*L*k],.026*k,.020*k,'metal',edge='gold',n=8,ref=A(.1,.2,1) if abs(d[2])<.5 else A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.4,1],[1.,.72,0])))
        P+=gem(A(0,0,.020*k),A(0,0,1),A(0,1,0),.012*k,.018*k,'gem','gold','rhomb',w=W)
    nd={f'orb{i}':dict(parent='root',anim='orbit',i=i,n=4,r=1.22,y=1.12,sp=.36) for i in range(4)};return P,M,nd
