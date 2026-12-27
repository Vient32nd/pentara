from masks import *
SEX='F';LIGHT=('#fff0f6','#ff3aa8','#4ae0d0');META=dict(c1='#ff4ab8',c2='#7affe8',hh=1.86);BODY=dict(curlR=66,curlL=26)
def chitin(out,N=1024,cols=('#1c0a26','#5a1258','#c02a8a','#2a9a9a','#0e3a4a')):
    """vỏ cánh cứng ánh ngũ sắc: chuyển hồng tím sang lam ngọc, gân dọc và chấm lõm"""
    y,x=np.mgrid[0:N,0:N]/N;t=np.clip(y+.08*np.sin(x*9)+.05*np.sin(x*23+y*7),0,1)*4;C=np.stack([hexf(c) for c in cols]);i=np.clip(t.astype(int),0,3);f=(t-i)[...,None];im=C[i]*(1-f)+C[i+1]*f;g=.5+.5*np.sin(x*2*math.pi*16);im*=(.62+.55*g**.7)[...,None];r=np.random.default_rng(4);G=np.zeros((N,N),np.uint8)
    for a in range(16):
        for b in range(60):cv2.circle(G,(int((a+.5)/16*N+N/32),int((b+r.uniform(.2,.8))/60*N)),3,200,-1,cv2.LINE_AA)
    im*=(1-.5*(G/255.))[...,None];cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def gauze(out,N=512,c='#8a1a78',c2='#38c8c0'):
    """cánh màng: gân mảnh phân nhánh trên nền mờ trong"""
    im=np.zeros((N,N,4),np.uint8);y,x=np.mgrid[0:N,0:N]/N;B=hexf(c)*(1-y[...,None])+hexf(c2)*y[...,None];al=.34+.20*y+.06*np.sin(x*30);L=np.zeros((N,N),np.uint8);r=np.random.default_rng(7)
    for i in range(9):
        x0=.5+(i-4)*.012;x1=(i+.5)/9;P=np.array([[int(N*(x0+(x1-x0)*t**1.25+.012*math.sin(t*6+i))),int(N*t)] for t in np.linspace(0,1,40)]);cv2.polylines(L,[P],False,255,5 if i%2==0 else 3,cv2.LINE_AA)
        for k in range(9):
            a=P[8+k*3];d=1 if (k+i)%2 else -1;cv2.line(L,tuple(map(int,a)),(int(a[0]+d*N*.055),int(a[1]+N*.030)),150,2,cv2.LINE_AA)
    l=(L/255.)[...,None];B=B*(1-l)+hexf('#ffe6fa')*l;al=np.clip(al+l[...,0]*.75,0,1);im[...,:3]=(np.clip(B,0,1)*255).astype(np.uint8)[:,:,::-1];im[...,3]=(al*255).astype(np.uint8);cv2.imwrite(out,im);return out
def whip(W='@weapon'):
    """xà kiếm: mười tám đốt lưỡi nối bằng dây sáng, uốn thành sóng"""
    P=grip(.24,.0145,'leather','gold',pommel='gem');P.append(lathe([(.012,-.016),(.030,-.008),(.040,.004),(.030,.012),(.014,.018)],'gold',26,o=(0,.128,0),w=W,sc=(1,.7)))
    for s_ in(1,-1):P.append(spike(cr([(s_*.010,.130,0),(s_*.050,.140,0),(s_*.085,.110,0),(s_*.080,.060,0)],16),.0125,.0080,'gold',n=16,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.8,1,0])))
    C=cr([(0,.140,0),(.020,.30,0),(.120,.46,.0),(.090,.66,0),(-.070,.80,0),(-.060,1.00,0),(.090,1.13,0),(.080,1.30,0),(-.030,1.42,0)],180);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];L=d[-1];n=20;P.append(tube(C,.0045,'glow',raw_=True,k=6,w=W))
    for i in range(n):
        s0=L*(i+.10)/n;s1=L*(i+1.22)/n;p=np.array([np.interp(s,d,C[:,j]) for s in(s0,(s0+s1)/2,min(s1,L)) for j in range(3)]).reshape(3,3);k=lerp(1.,.62,i/n)*(1.05 if i==n-1 else 1);P.append(spike(p,.036*k,.0100*k,'blade',edge='edge',n=12,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.16,.42,1],[.55,1.,.74,.0])));u=nrm(p[2]-p[0]);v_=A(-u[1],u[0],0)
        for s_ in(1,-1):P.append(spike(cr([p[0]+v_*s_*.016*k,p[0]+v_*s_*.044*k+u*.006,p[0]+v_*s_*.058*k-u*.024*k],9),.0085*k,.0060*k,'chit2',edge='edge',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[1,.8,0])))
    return P
def build(b,D):
    f=Face(b,eyeh=.92,tilt=.010,low=1.0,jaw=-.001,lip=1.18) if 0 else Face(b);SK='#f0d6d2';Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#ff4ab8',iris2='#ffd0f0',brow='#1a0a16',line='#14060e',emit=1.6,lips='#8a1240',blush=.16,contour=.6,shad=.7,shadow='#5a1a44',lipk=.95)
    mats(M,b,D,SK,main='#2a0e30',mainm=.80,mainr=.22,coat=1.,gold='#f0b868',goldr=.18,suit='#150a18',cloth='#24102c',lining='#c02a7a',cape='#1a0c20',gem='#ff3aa8',glow='#ff7ad0',boot='#180a1c',glove='#1a0c1e',leather='#2a1420',chit2=dict(c='#7a1a6a',metal=.75,rough=.18,coat=1.),blade=dict(c='#d8c8e0',metal=1,rough=.14),eyeg=dict(c='#ffe6f6',rough=.3,emit=4.2,ec='#ff3aa8'),dark=dict(c='#06030a',rough=.9))
    M['chit']=pmat('chit','#ffffff',.72,.20,tex=chitin(D+'/chit.png'),coat=1.);M['silkc']=pmat('silkc','#ffffff',.10,.38,tex=chitin(D+'/silk.png',cols=('#12081a','#2e0c36','#6a1658','#a8286e','#1c6a72')),sheen=.6);M['gauze']=pmat('gauze','#ffffff',.0,.22,tex=gauze(D+'/gauze.png'),alpha=1,emit=.22,ec='#ff6ac8')
    P.append(nothigh(under(b,glove=True,cuts=[lambda v:np.where(v[:,1]>cy-.10,abs(v[:,0])-.105,-1.)],extra=lambda y,x,z,k:'bodyskin' if (x>.10 and k[:2] in('sh','ch')) or y>cy-.015 else None),b,.05,.1))
    # ---- mặt nạ sừng: che nửa trên khuôn mặt, khe mắt hồng sáng, sừng bọ hung vuốt cao
    at=facefn(f);top=Curve([(-.088,.064),(-.060,.094),(-.026,.112),(0,.134),(.026,.112),(.060,.094),(.088,.064)],(3,));bot=Curve([(-.090,.004),(-.066,-.040),(-.040,-.018),(-.018,-.002),(0,-.034),(.018,-.002),(.040,-.018),(.066,-.040),(.090,.004)],(1,4,7))
    g_=lambda x,s:np.exp(-(x/s)**2)
    def fn(u,v):t=top(u);q=bot(u);x=lerp(t[...,0],q[...,0],v);y=lerp(t[...,1],q[...,1],v);o=.0080+.006*g_(x,.010)*smooth(-.03,.05,y)+.0055*g_(abs(x)-.040,.026)*g_(y-.052,.012)-.0025*g_(abs(x)-.036,.018)*g_(y-.020,.010);G=at(x,y,0.);a=np.clip(x/.085,-1.25,1.25);return G+np.stack([np.sin(a)*o,0*o,np.cos(a)*o],-1)
    G=fn(*np.meshgrid(np.linspace(0,1,57),np.linspace(0,1,29)));fs=lambda u,v:np.stack([map_coordinates(G[...,i],[np.clip(v,0,1).ravel()*28,np.clip(u,0,1).ravel()*56],order=1).reshape(np.shape(u)) for i in range(3)],-1)
    P.append(plate(fs,'chit','gold',tw=.0046,ht=.0020,th=.0036,nu=60,nv=24,out=('c',*(H+A(0,.04,0))),w='head',name='mask'))
    for s_ in(1,-1):
        x=np.linspace(.013,.064,20);yc=.012+.020*((x-.013)/.051)**1.2;C=at(s_*x,yc,.0080+.006*g_(x,.010)*smooth(-.03,.05,yc)+.0055*g_(abs(x)-.040,.026)*g_(yc-.052,.012)+.0052);P.append(tube(C,.0090,'dark',raw_=True,k=9,flat=.35,w='head',taper=lambda t:np.interp(t,[0,.25,.75,1],[.25,1,.85,.1])));P.append(tube(C+A(0,0,.0036),.0052,'eyeg',raw_=True,k=8,flat=.4,w='head',taper=lambda t:np.interp(t,[0,.25,.75,1],[.15,1,.85,.05])))
        C=at(s_*np.linspace(.010,.078,22),.040+.034*np.sin(np.linspace(0,1,22)*2.0),.0205);P.append(tube(C,.0026,'gold',raw_=True,k=6,w='head',taper=lambda t:np.interp(t,[0,.5,1],[.4,1,.3])))
        for j,(x_,y_,L) in enumerate(((.050,-.030,.034),(.066,-.034,.046),(.080,-.012,.034))):p=at(np.array([s_*x_]),np.array([y_]),.012)[0];P.append(spike([p+A(0,.012,0),p+A(s_*.004,-L*.4,.002),p+A(s_*.002,-L,-.002)],.0060,.0034,'chit2',edge='gold',n=9,ref=A(s_*.5,0,1),w='head',prof=lambda t:np.interp(t,[0,.3,1],[.8,1,0])))
        # sừng chính chẻ đôi + sừng phụ quặp sau
        o=H+A(s_*.056,.104,.062);C=cr([o,o+A(s_*.050,.062,.034),o+A(s_*.094,.158,.026),o+A(s_*.086,.262,-.006),o+A(s_*.030,.340,-.020)],40);P.append(spike(C,.0250,.0190,'chit',edge='chit2',n=40,ref=A(0,.2,1),w='head',prof=lambda t:np.interp(t,[0,.08,.45,.8,1],[.80,1.,.78,.44,0])));q_=C[23];P.append(spike(cr([q_-A(s_*.008,.014,0),q_+A(s_*.040,.026,.002),q_+A(s_*.066,.084,-.010),q_+A(s_*.050,.130,-.020)],18),.0150,.0110,'chit',edge='chit2',n=18,ref=A(0,.2,1),w='head',prof=lambda t:np.interp(t,[0,.2,1],[.9,1,0])))
        for j in(3,8,13):P.append(ring3(.0265*np.interp(j/40,[0,.08,.45],[.8,1,.78]),.0032,'gold',20,w='head',o=C[j],M=align(C[j+1]-C[j])@rotx(math.pi/2)))
        P.append(tube(C[4:34]+A(0,0,.0150)*np.interp(np.linspace(0,1,30),[0,.6,1],[1,.75,.4])[:,None],.0026,'glow',raw_=True,k=6,w='head'))
        o=H+A(s_*.080,.076,.024);C=cr([o,o+A(s_*.060,.036,-.030),o+A(s_*.118,.104,-.090),o+A(s_*.128,.192,-.130)],26);P.append(spike(C,.0190,.0140,'chit',edge='chit2',n=26,ref=A(0,.4,1),w='head',prof=lambda t:np.interp(t,[0,.15,.6,1],[.8,1,.62,0])));P.append(ring3(.0190,.0030,'gold',18,w='head',o=C[3],M=align(C[4]-C[3])@rotx(math.pi/2)))
    P+=gem(at(np.array([0.]),np.array([.088]),.022)[0],A(0,.25,1),A(0,1,0),.0115,.0190,'gem','gold','drop',w='head')
    # ---- tóc đen tuyền ngọn hồng tím, dài quá hông
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#08050c','#1e0c26','#d83a9a',streak=.24));bk=lambda p,t:A(0,0,-.22*(1-t)**2);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.92,w=.0195,grav=.44,d0=lambda az,r:A(math.sin(az*D2)*.7,.60-.3*r,-.55),wave=.030,wf=1.6,boff=.030)
    for s_ in(1,-1):
        for j,(x0,L,w) in enumerate(((.060,.50,.0150),(.068,.62,.0170),(.074,.72,.0180))):p=H+A(s_*x0,.070-.014*j,.052-.018*j);C=cr([p,H+A(s_*(.092+.006*j),.0,.058-.010*j),H+A(s_*(.102+.010*j),-.12,.060-.006*j),H+A(s_*(.116+.014*j),-.12-L*.36,.096),H+A(s_*(.096+.020*j),-.12-L*.70,.112),H+A(s_*(.122+.016*j),-.12-L,.092)],26);HH+=h.clump(h.push(C,.012),w,2)
    P+=HH
    # ---- giáp ngực vỏ bọ, cổ yếm, tay
    q_=bodice(b,'chit','gold',lac=False,off=.010,top=.052,gemm='gem',mid='chit2',vneck=.030,fil=True,tw=.0068);P+=q_[0] if isinstance(q_,tuple) else q_;P+=neckguard(b,'chit2','gold',h=.034,off=.005,fl=.004,gemm='gem')
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.4,'sh'+S:.6}
        q,Sh=pauldron(b,[dict(r=(.098,.080,.088),el0=.44,el1=1.05,az=74,pt=.26,flare=.05,nv=8,mat='chit'),dict(r=(.098,.090,.098),el0=.08,el1=.72,az=82,pt=.36,flare=.10,up=.030,nv=10,mat='chit',tw=.0075)],side=S,tilt=13,off=(-.006,.006,0));P+=q
        for az,L in((-40,.085),(0,.140),(40,.085)):p=Sh(np.array([az*1.]),np.array([.66]),(.100,.086,.096))[0];d=nrm(Sh.X*.55+Sh.Y*1.+Sh.Z*math.sin(az*D2)*.7);P.append(spike(cr([p-d*.010,p+d*L*.5+Sh.X*.012,p+d*L-Sh.X*.012],12),.0120,.0090,'chit2',edge='gold',n=12,ref=Sh.Z,w=w,prof=lambda t:np.interp(t,[0,.2,1],[1,.86,0])))
        P+=cuffs(b,S,'ua',((.52,.05),(.66,.020)),'chit','gold',.005,gemm='gem');P+=arm(b,S,claw=.030,spk=3,sp=.045,mat='chit',gemm='gem',flare=.012,rere=True);P+=leg(b,S,mat='chit',knee=True,thigh=True,kspike=.030,heel=.055,point=1.,flare=.012,gemm='gem')
    # ---- cánh cứng sau lưng hé mở, dưới là hai lớp cánh màng
    for s_ in 'LR':
        k=1 if s_=='L' else -1;o=T(np.array([k*158.]),np.array([cy+.090]),.030)[0];W='@wing'+s_;R_=rotz(k*.62)@rotx(.34);wd=lambda v:.150*np.sin(np.clip(v*1.02+.06,0,1)*math.pi)**.62+.004
        fn=lambda u,v:o+(np.stack([k*((u*1.)*wd(v)*1.35-.018),-v*.74,-(.075*np.sin(np.clip(u,0,1)*math.pi)**.8*np.sin(np.clip(v*.96+.04,0,1)*math.pi)**.7+.010)],-1))@R_.T;P.append(plate(fn,'chit','gold',tw=.0075,ht=.0026,th=.0060,nu=20,nv=34,out=A(0,0,-1),back=True,backmat='chit2',w=W,name='elytra'))
        ND['wing'+s_]=dict(parent='chest',pivot=o.tolist(),anim='flap',side=k)
        for j,(L,wx,an,z) in enumerate(((1.02,.230,.95,.030),(.84,.200,.46,.022))):
            W='@wingb'+s_ if j==0 else '@wingc'+s_;R2=rotz(k*an)@rotx(.30);o2=o+A(0,-.010*j,-.012-.010*j);sh=lambda v:np.interp(v,[0,.10,.42,.72,.92,1],[.05,.32,.82,1.,.60,.06]);fn=lambda u,v,L=L,wx=wx,R2=R2,o2=o2:o2+(np.stack([k*((u-.35)*wx*1.5*sh(v)),-v*L,-.020*np.sin(v*3)-.018*np.sin(u*5)*v],-1))@R2.T;P.append(plate(fn,'gauze','glow',tw=.0040,ht=.0008,th=.0014,nu=14,nv=26,out=A(0,0,-1),back=True,backmat='gauze',w=W,name='gauze'))
            for i in range(6):uu=.06+.17*i;t=np.linspace(.02,.96,22);P.append(tube(fn(lerp(.35,uu,np.clip(t*2.2,0,1)),t)+A(0,0,-.002),.0024,'glow',raw_=True,k=5,w=W,taper=lambda t:1-.6*t))
            ND[W[1:]]=dict(parent='chest',pivot=o2.tolist(),anim='flap',side=k,ph=.6+.5*j)
    # ---- đai, váy xẻ cánh sen lụa ánh vỏ bọ, đuôi váy dài
    y=hy+.050;P+=belt(b,'chit2','gold',gemm='gem',h=.036,y=y,off=.014,size=(.026,.032),shape='drop')
    for a0,a1,y1,o,sd,fl in((112,248,-.02,.014,6,.46),(-126,-46,.12,.018,3,.34),(46,126,.12,.018,4,.34)):P+=panel(b,a0,a1,y-.012,max(.02,y1),wid=1.24,tip=.16,flare=fl,nf=3.2,amp=.020,seed=sd,off=o,nu=42,mat='silkc',lin='lining',tw=.0080,full=1.50,lam=.085,back=.26 if a0>100 else .02,shape='point')
    P+=panel(b,-15,15,y-.006,.38,wid=.90,tip=.16,flare=.12,nf=1.1,amp=.008,seed=11,off=.026,nu=18,mat='silkc',lin='lining',tw=.0080,shape='point')
    for s_ in(1,-1):
        for a_,L in((30,.20),(62,.26),(96,.22)):P+=tasset(b,s_*a_,y-.002,L=L,wd=17,off=.030,flare=.22,mat='chit',tw=.0060)
    # ---- bọ hung (ẩn): thân óng, sừng chẻ, sáu chân
    W='@scar';E=lambda c,r,m,n=18:(lambda p:(setattr(p,'v',p.v*np.array(r)+np.array(c)),p)[1])(ball((0,0,0),1.,m,W,n));P+=[E((0,.0,-.10),(.30,.20,.40),'chit',26),E((0,.02,.30),(.25,.17,.17),'chit2',20),E((0,.0,.48),(.13,.10,.12),'chit2',14)]
    P.append(tube(np.array([[0,.205,-.48],[0,.21,-.1],[0,.19,.17]]),.012,'gold',n=12,k=6,w=W));P.append(tube(cr([(-.24,.09,.20),(-.12,.17,.185),(0,.19,.18),(.12,.17,.185),(.24,.09,.20)],16),.013,'gold',raw_=True,k=6,w=W))
    for s_ in(1,-1):
        P.append(spike(cr([(s_*.05,.05,.54),(s_*.10,.14,.70),(s_*.08,.28,.80),(s_*.02,.36,.78)],16),.034,.026,'chit2',edge='gold',n=16,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.2,1],[.9,1,0])));P.append(ball((s_*.085,.045,.545),.026,'eyeg',W,10))
        for j,z in enumerate((.28,.02,-.24)):P.append(tube(cr([(s_*.20,-.04,z),(s_*.42,.06,z+.05*(1-j)),(s_*.52,-.16,z+.10*(1-j)),(s_*.62,-.20,z+.16*(1-j))],14),.020,'chit2',raw_=True,k=6,w=W,taper=lambda t:np.interp(t,[0,.4,1],[1.2,1,.35])))
    ND['scar']=dict(parent='root',at=[0,0,0],hide=1)
    P+=whip();ND['weapon']=wnode('R',False);return P,M,ND
