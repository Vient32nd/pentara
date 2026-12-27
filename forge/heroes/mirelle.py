from modern import *
SEX='F';LIGHT=('#f4f8ff','#8ac8ff','#ffb0f0');META=dict(c1='#c0e8ff',c2='#ffc0f0');BODY=dict(uni=1.06,shoulder=1.0)
def prism(poly,th,bev,mat,W,M=None,o=(0,0,0),rim=None,s=1.):
    """mảnh gương: mặt phẳng tuyệt đối, cạnh vát; mỗi mặt có pháp tuyến riêng"""
    Q=np.asarray(poly,float);c=Q.mean(0);I=c+(Q-c)*(1-bev);n=len(Q);V=[];F=[];m=[]
    def face(p,mt):
        k=len(V);V.extend(p);[F.append((k,k+i,k+i+1)) for i in range(1,len(p)-1)];m.extend([mt]*(len(p)-2))
    z=th/2;face([(*q,z) for q in I],mat);face([(*q,-z) for q in I[::-1]],mat);rm=rim or mat
    for i in range(n):
        j=(i+1)%n;a,b_=Q[i],Q[j];c_,d=I[i],I[j];face([(*c_,z),(*a,0),(*b_,0),(*d,z)],rm);face([(*a,0),(*c_,-z),(*d,-z),(*b_,0)],rm)
    P=Part(np.array(V,float),np.array(F),mat,w=W,name='mirror');P.m=np.array(m,object);P.uv=P.v[:,:2]*1.6+.35;return xf([P],M,o,s)[0]
def mirtex(out,a='#8fb4d8',b_='#f4f9ff',c='#d8c8f0',N=512,seed=2):
    """ánh gương: các dải sáng chéo sắc cạnh, chuyển lam sang hồng"""
    r=np.random.default_rng(seed);y,x=np.mgrid[0:N,0:N]/N;t=(x*.75+y*.55)%1.;k=.5+.5*np.sin(t*2*math.pi*1.0+.6);im=hexf(a)*(1-k[...,None])+hexf(c)*k[...,None]
    for i in range(9):q=r.uniform(0,1.3);w=r.uniform(.012,.075);m=smooth(w,w*.72,np.abs((x*.75+y*.55)-q));im=im+(hexf(b_)-im)*(m*r.uniform(.45,1.))[...,None]
    for i in range(5):q=r.uniform(0,1.3);w=r.uniform(.010,.030);m=smooth(w,w*.7,np.abs((x*.75+y*.55)-q));im=im*(1-.55*m[...,None])+hexf('#3a4a78')*(.55*m)[...,None]
    cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def shardp(L,w,seed=0,sq=.30):
    r=np.random.default_rng(seed);return [(-w*.5*r.uniform(.5,.9),L*r.uniform(.0,.10)),(-w*r.uniform(.42,.55),L*r.uniform(.30,.48)),(-w*r.uniform(.12,.25),L*r.uniform(.80,.90)),(w*r.uniform(-.06,.06),L),(w*r.uniform(.30,.42),L*r.uniform(.62,.78)),(w*r.uniform(.45,.55),L*r.uniform(.20,.38)),(w*.5*r.uniform(.4,.8),L*r.uniform(.0,.06))][::-1]
def frm(d,n):
    y=nrm(np.asarray(d,float));z=np.asarray(n,float);z=nrm(z-(z@y)*y);return np.stack([np.cross(y,z),y,z],1)
def oval(W,rx,ry,mat='mir',o=(0,0,0),M=None,s=1.,orn=1.):
    """gương bầu dục khung bạc chạm: mặt gương phẳng, khung lượn sóng, đỉnh và đáy hoa văn"""
    a=np.linspace(0,2*math.pi,73)[:-1];P=[prism(np.stack([np.cos(a)*rx,np.sin(a)*ry],1),.010,.06,mat,W,rim='silver')];C=lambda k,z=0:np.stack([np.cos(a)*(rx+k),np.sin(a)*(ry+k),0*a+z],1)
    cl=lambda q:np.concatenate([q,q[:1]]);P+=[tube(cl(C(.014)),.0155,'silver',raw_=True,k=9,w=W),tube(cl(C(.034)),.0070,'gold',raw_=True,k=7,w=W),tube(cl(C(-.004,.006)),.0042,'gold',raw_=True,k=6,w=W)]
    for i in range(20):
        q=i/20*2*math.pi+math.pi/2;c,s_=math.cos(q),math.sin(q);p=A(c*(rx+.030),s_*(ry+.030),0);n=nrm(A(c/rx,s_/ry,0));t=A(-n[1],n[0],0);k=1.55 if i%10==0 else 1.2 if i%5==0 else .85
        for sg in(1,-1):P.append(spike(cr([p,p+n*.030*k*orn+t*sg*.020*k,p+n*.050*k*orn+t*sg*.048*k,p+n*.030*k*orn+t*sg*.062*k,p+n*.022*k*orn+t*sg*.046*k],14),.0080*k,.0060,'silver',n=14,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.8,1,.25])))
        P+=gem(p+n*.020*k,A(0,0,1),n,.0095*k,.0135*k,'gem','gold','drop',w=W) if i%2==0 else [ball(p+n*.016,.0085,'silver',W,12)]
    return xf(P,M,o,s)
def build(b,D):
    f=Face(b,ear=.0,eyeh=.92,browang=.08,tilt=.0055,low=1.05,smile=.10);SK='#ece6f2';Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#a8d8ff',iris2='#ffd0f8',brow='#a8a4c0',line='#2a2438',emit=1.8,lips='#c87aa0',shad=.6,shadow='#9a8ad0',blush=.22,contour=.40,lipk=.8)
    mats(M,b,D,SK,main='#c8d4ec',mainm=1,mainr=.10,coat=.4,gold='#e8d8f0',goldr=.12,suit='#d8d4ea',cloth='#cfc8ec',lining='#f0d0f0',cape='#c8d8f4',gem='#ffa0ec',glow='#e0f4ff',boot='#d8dcf0',glove='#e4e0f4',leather='#b0a8d0',silver=dict(c='#eef2fa',metal=1,rough=.14),silk=dict(c='#ded6f4',rough=.36,sheen=.7,coat=.25),tul=dict(c='#efe6fa',rough=.5,sheen=.8))
    M['mir']=pmat('mir','#ffffff',.55,.07,tex=mirtex(D+'/mir.png'),coat=1);M['mirp']=pmat('mirp','#ffffff',.55,.07,tex=mirtex(D+'/mirp.png','#c89ad8','#fff4ff','#ffc8ec',seed=5),coat=1);M['mirb']=pmat('mirb','#ffffff',.55,.07,tex=mirtex(D+'/mirb.png','#5a9ad8','#eefaff','#a8d8f8',seed=8),coat=1)
    P.append(nothigh(under(b,glove=True,extra=lambda y,x,z,k:'bodyskin' if (y>cy+.016 and k in('chest','neck','shL','shR')) or (x>.120 and k[:2]=='sh') else None),b,.05,.05))
    q,yb,U=bodice(b,'silk','silver',mid='mir',top=.050,vneck=.030,gemm='gem',fil=False);P+=q;P+=neckguard(b,'silver','gold',h=.024,off=.004,fl=.003,gemm='gem')
    # ---- mảnh gương ôm ngực và vai
    for s_ in(1,-1):
        for i,(a_,yy,L,rt) in enumerate(((12,U-.030,.100,-.35),(26,U-.018,.115,-.10),(42,U-.022,.110,.18),(58,U-.034,.095,.40),(20,wy+.075,.090,-.2),(40,wy+.070,.090,.2))):p=T(np.array([s_*a_*1.]),np.array([yy-.045 if i<4 else yy-.03]),.020 if i<4 else .014)[0];n=nrm(p*A(1,0,1)-A(0,0,T(np.array([0.]),np.array([yy]),0)[0][2]*.15));P.append(prism(shardp(L,.044,i*3+(s_>0)),.0065,.16,('mir','mirp','mirb')[i%3],'chest' if i<4 else 'spine',frm(A(s_*math.sin(rt),1,0),n),p,rim='silver'))
    for S in 'LR':
        k=1 if S=='L' else -1;Sh=Shoulder(b,S,16,(0,.006,0));w={'chest':.4,'sh'+S:.6}
        for row,(n,L0,el) in enumerate(((6,.185,.22),(5,.140,.52),(3,.100,.80))):
            for i in range(n):az=lerp(-62,62,i/(n-1));p=Sh(np.array([az*1.]),np.array([el]),(.096,.084,.090),.010+.008*row)[0];d=nrm(Sh.X*1.0+Sh.Y*(.02+.42*row)+Sh.Z*math.sin(az*D2)*.62);nn=nrm(Sh.Y*.9+Sh.X*.35+Sh.Z*math.sin(az*D2)*.8);P.append(prism(shardp(L0*(1-.22*abs(i-(n-1)/2)/((n-1)/2)),.060-.008*row,20+i+row*7),.008,.16,('mir','mirb','mirp')[(i+row)%3],w,frm(d,nn),p-d*.02,rim='silver'))
        P+=cuffs(b,S,'ua',((.46,.05),(.60,.02)),'silver','gold',.007,gemm='gem');P+=bagsleeve(b,S,t0=.34,L=.155,cut=1.05,D=.42,wd=.060,mat='tul',lin='silk',trim='silver',seed=2+(S=='L'),r0=.014)[0];P+=arm(b,S,claw=.020,spk=0,mat='mir',gemm='gem',flare=.006,rere=False,elbow=False);P+=leg(b,S,mat='mir',knee=True,thigh=False,kspike=0,heel=.070,point=1.1,flare=.010,gemm='gem')
    # ---- váy lụa nhiều lớp dưới, vảy gương dài phủ ngoài
    y=hy+.052;P+=belt(b,'silver','gold',gemm='gem',h=.036,y=y,off=.014,size=(.028,.032),shape='drop')
    for a0,a1,y1,o,sd,m_,fl in((108,252,.02,.012,6,'silk',.62),(-176,-22,.05,.014,3,'silk',.44),(22,176,.05,.014,4,'silk',.44),(-40,40,.12,.018,5,'tul',.26)):P+=panel(b,a0,a1,y,y1,wid=1.20,tip=.06,flare=fl,nf=4.2,amp=.020,seed=sd,off=o,nu=46,mat=m_,lin='lining',tw=.007,trim='silver',full=1.55,lam=.066,back=.24 if a0>100 else 0,shape='round')
    for lay,(n_,L,wd,off,fl,z0) in enumerate(((13,.52,.115,.034,.30,0),(12,.36,.105,.044,.36,14),(11,.22,.085,.054,.44,0))):
        for i in range(n_):
            a_=(i/n_*360+z0+180)%360-180
            if lay==0 and abs(a_)<16:continue
            p=T(np.array([a_]),np.array([y-.012]),off)[0];n=nrm(p*A(1,0,1));d=nrm(A(0,-1,0)+n*(fl+(.22 if abs(a_)>110 else 0)));P.append(prism(shardp(L*(1.22 if abs(a_)>120 else 1.)*(1.+.12*math.sin(i*2.3)),wd,40+i+lay*17),.010,.13,('mir','mirb','mir','mirp')[(i+lay)%4],'hips',frm(d,n),p,rim='silver'))
    # ---- tóc bạc ánh tím dài thẳng
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#7a74a8','#d0ccec','#ffffff',streak=.24));bk=lambda p,t:A(0,0,-.16*(1-t)**2);h.obstacle([q for q in P if q.name in('cup',)]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=1.02,w=.0190,grav=.56,d0=lambda az,r:A(math.sin(az*D2)*.45,.45-.25*r,-.75),wave=.008,wf=1.0,boff=.026)
    for s_ in(1,-1):
        for j,(x0,L,w) in enumerate(((.046,.52,.0145),(.058,.66,.0165),(.067,.76,.0175))):p=H+A(s_*x0,.092-.012*j,.072-.016*j);C=cr([p,H+A(s_*(.082+.006*j),.02,.068-.010*j),H+A(s_*(.092+.008*j),-.10,.064-.006*j),H+A(s_*(.092+.010*j),-.10-L*.4,.092),H+A(s_*(.090+.012*j),-.10-L,.100)],26);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,curtain(1.0,.0135,.018));P+=HH
    # ---- vương miện mảnh gương
    for i,(az,el,L,w_) in enumerate(((0,54,.130,.034),(17,55,.098,.028),(-17,55,.098,.028),(34,54,.074,.024),(-34,54,.074,.024),(52,51,.054,.020),(-52,51,.054,.020))):p,d=h.scalp(az,el);u=nrm(A(math.sin(az*D2)*.30,1,.02)+d*.12);P.append(prism(shardp(L,w_,70+i),.0070,.18,('mir','mirb','mirp')[i%3],'head',frm(u,nrm(d*A(1,.2,1))),p+d*.014,rim='silver'))
    P.append(tube(np.array([h.scalp(q,52-3*abs(q)/60)[0]+h.scalp(q,52-3*abs(q)/60)[1]*.017 for q in np.linspace(-72,72,40)]),.0046,'silver',raw_=True,k=7,w='head'));p,d=h.scalp(0,50);P+=gem(p+d*.022,d,A(0,1,0),.0100,.0140,'gem','gold','drop',w='head')
    # ---- gương lớn sau lưng, bốn mảnh gương bay quanh
    P+=oval('@halo',.40,.58);ND['halo']=dict(parent='chest',at=[0,cy+.22,-.34],anim='pulse',am=.02,sp=1.1)
    for i in range(4):
        W=f'@sh{i}';P.append(prism(shardp(.34+.05*(i%2),.17,90+i),.014,.12,('mir','mirp','mirb','mir')[i],W,None,(0,-.17,0),rim='silver'));P.append(prism(shardp(.13,.06,96+i),.010,.14,'mirb',W,rotz(.5),(.13,-.04,.02),rim='silver'));ND[f'sh{i}']=dict(parent='root',at=[.9,1.2,0],anim='orbit',i=i,n=4,r=.86,y=1.18+.14*(i%2),sp=.42)
    # ---- quyền trượng gương
    st,y1=staff(1.74,.0120,'silver','gold',base=.42,rings=4);P+=st;P+=oval('@weapon',.088,.120,'mir',(0,y1+.150,0),None,1.,.85)
    ND['weapon']=wnode('R',True);return P,M,ND
