from masks import *
SEX='M';LIGHT=('#eefff6','#1ae88a','#6a9aff');META=dict(c1='#4affb0',c2='#d8fff0',hh=1.9);BODY=dict(uni=1.06,shoulder=1.28,armT=1.12,chestx=1.10,curlR=66,curlL=30)
def hexsuit(out,N=768):
    y,x=np.mgrid[0:N,0:N]/N;s=26;q=x*s*1.1547;r_=y*s-.5*(np.floor(q)%2);a=abs((q%1)-.5);b=abs((r_%1)-.5);d=np.maximum(b,a*.866*1.0+b*.5);k=np.clip((d-.40)/.06,0,1)[...,None];im=hexf('#141a20')*(1-k)+hexf('#07090c')*k;cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def gale(W='@weapon',c=(-.098,0,0),s=1.):
    """phong ma thủ lý kiếm bốn cánh: vòng tay cầm ở giữa, cánh cong xẻ rãnh ngọc"""
    c=A(*c);P=[ring3(.098,.0145,'leather',60,w=W,o=c),ring3(.124,.0110,'metal',60,w=W,o=c),ring3(.137,.0045,'silver',60,w=W,o=c)]
    for i in range(24):a=i/24*2*math.pi;P.append(ring3(.0160,.0030,'metal',10,w=W,o=c+A(math.cos(a),math.sin(a),0)*.098,M=rotz(a)@rotx(math.pi/2)))
    for i in range(4):
        a0=i*math.pi/2+math.pi/4;M_=rotz(a0);K=lambda *p:c+M_@(A(*p)*s);P.append(spike(cr([K(.118,-.010,0),K(.235,.010,0),K(.375,.006,0),K(.510,-.060,0),K(.600,-.180,0)],44),.074,.0125,'blade',edge='edge',n=44,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.08,.30,.62,1],[.46,.66,1.,.70,0])))
        P.append(spike(cr([K(.128,.012,0),K(.230,.040,0),K(.350,.050,0),K(.455,.018,0)],24),.030,.0170,'metal',edge='silver',n=24,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.7,1],[.8,1,.6,0])));P.append(spike(cr([K(.160,-.012,0),K(.280,-.004,0),K(.400,-.020,0),K(.500,-.075,0)],24),.0095,.0190,'glow',n=24,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.15,.7,1],[.2,1,.7,0])))
        P.append(spike(cr([K(.200,-.040,0),K(.245,-.090,0),K(.250,-.150,0)],14),.024,.0100,'blade',edge='edge',n=14,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.25,1],[.9,.9,0])))
        for z in(1,-1):P+=gem(K(.142,0,0)+A(0,0,z*.0110),A(0,0,z),M_@A(1,0,0),.0125,.0170,'gem','silver','rhomb',w=W)
    return P
def build(b,D):
    f=Face(b,eyeh=.7);Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={};P=[];M={}
    mats(M,b,D,'#2a2a2a',main='#1c232b',mainm=.92,mainr=.24,coat=.7,gold='#aebccc',goldr=.18,suit='#0d1115',cloth='#0f151b',lining='#0f7a55',cape='#0d1217',gem='#2affa0',glow='#6affc0',boot='#0f1418',glove='#0d1216',leather='#1c1a1a',silver=dict(c='#c8d4e0',metal=1,rough=.16),blade=dict(c='#8fa0b0',metal=1,rough=.16,noise=.04),visor=dict(c='#0a1014',metal=.6,rough=.10,coat=1.),slitm=dict(c='#eafff6',rough=.3,emit=4.6,ec='#2affa0'),sash=dict(c='#13a06c',rough=.5,sheen=.5),dark=dict(c='#030405',rough=.9))
    M['hexs']=pmat('hexs','#ffffff',.2,.46,tex=hexsuit(D+'/hexs.png'),coat=.3)
    P.append(muscles(nothigh(under(b,glove=True,extra=lambda y,x,z,k:'hexs' if k[:2] in('sh','ch','sp','el','hi') else None),b,.05,.1),b,.6,1,mat='hexs') if 0 else nothigh(under(b,glove=True,extra=lambda y,x,z,k:'hexs' if k[:2] in('sh','ch','sp') else None),b,.05,.1))
    # ---- mũ kín: vỏ trơn thuôn, mỏ trán chữ V, khe mắt ngọc, bốn vây lưỡi vuốt ra sau
    h=Helm(f,off=.0085,keel=.016,kw=22,ky=(-.16,.10),sx=.97,sz=1.03,chin=.012,pw=1.95);P+=void(h,-.012)
    P.append(plate(lambda u,v:h(lerp(-180,180,u),lerp(.171,-.140,np.sin(v*math.pi/2)**.0*v),0),'metal','gold',tw=.0048,ht=.002,th=.004,nu=76,nv=40,sides='b',out=h.c,back=True,backmat='dark',w='head',name='helm'))
    P.append(plate(h.patch([(-74,.052),(-40,.030),(-14,.016),(0,.004),(14,.016),(40,.030),(74,.052)],[(-74,.020),(-40,-.008),(-14,-.024),(0,-.034),(14,-.024),(40,-.008),(74,.020)],o=.0030,sharp_t=(3,),sharp_b=(3,)),'visor','dark',tw=.003,ht=.001,th=.003,nu=44,nv=6,out=h.c,w='head',name='visor'))
    P+=slit(h,[(-60,.026),(-38,.006),(-16,-.006),(-5,-.012)],.0070,'slitm','dark',o=.0118,rk=1.55)+slit(h,[(60,.026),(38,.006),(16,-.006),(5,-.012)],.0070,'slitm','dark',o=.0118,rk=1.55)
    P.append(plate(h.patch([(-128,.110),(-70,.140),(0,.160),(70,.140),(128,.110)],[(-116,.074),(-76,.056),(-36,.032),(0,-.016),(36,.032),(76,.056),(116,.074)],o=.0080,sharp_b=(3,)),'metal','gold',tw=.0058,ht=.0026,th=.005,nu=56,nv=14,out=h.c,w='head',back=True,backmat='dark',crease=[('u',.5,.005,.05)],name='brow'))
    P.append(plate(h.patch([(-96,.020),(-52,-.012),(-22,-.030),(0,-.046),(22,-.030),(52,-.012),(96,.020)],[(-92,-.096),(-52,-.118),(-22,-.142),(0,-.160),(22,-.142),(52,-.118),(92,-.096)],o=.0070,sharp_t=(3,),sharp_b=(3,)),'metal','gold',tw=.0055,ht=.0026,th=.005,nu=56,nv=16,out=h.c,w='head',back=True,backmat='dark',crease=[('u',.5,.006,.05)],name='jaw'))
    for s_ in(1,-1):
        for j in range(4):a0=20+9*j;P.append(tube(h(np.linspace(a0,a0+13,8)*s_,np.linspace(-.052-.004*j,-.094+.003*j,8),.0112),.0030,'dark',raw_=True,k=6,flat=.5,w='head',taper=lambda t:np.interp(t,[0,.2,.8,1],[.2,1,1,.2])))
        for (az,y,L,wd,up_,ou,g_) in ((92,.090,.340,.042,.190,.150,1),(100,.044,.270,.035,.070,.150,1),(100,-.016,.180,.026,-.030,.100,0)):
            p=h(np.array([s_*az*1.]),np.array([y]),.006)[0];C=cr([p+A(0,0,.030),p+A(s_*ou*.45,up_*.28,-L*.34),p+A(s_*ou*.90,up_*.65,-L*.72),p+A(s_*ou*1.0,up_*1.15,-L*1.02)],26);P.append(spike(C,wd,.0080,'metal',edge='gold',n=26,ref=A(s_*1,.25,0),w='head',prof=lambda t:np.interp(t,[0,.16,.55,1],[.45,1,.72,0])))
            if g_:P.append(spike(C[3:20]+A(s_*.0030,0,0),wd*.16,.0120,'glow',n=17,ref=A(s_*1,.25,0),w='head',prof=lambda t:np.interp(t,[0,.2,.8,1],[.2,1,.7,0])))
        o=h(np.array([s_*92.]),np.array([.034]),.012)[0];Mx=align(A(s_*1,.05,-.05),up=(0,1,0));P.append(lathe([(0,.012),(.013,.011),(.019,.006),(.021,-.004)],'gold',24,o=o,M=Mx,w='head'));P.append(lathe([(0,.0145),(.007,.0135),(.009,.009)],'gem',16,o=o,M=Mx,w='head'))
    t=np.linspace(0,1,40);C=np.stack([0*t,np.interp(t,[0,.16,.36,.58,.80,1],[.060,.122,.166,.176,.140,.030]),np.interp(t,[0,.16,.36,.58,.80,1],[.126,.112,.066,-.010,-.092,-.134])],1)+H;nz=np.stack([0*t,np.interp(t,[0,.36,.58,.80,1],[.35,.86,1,.80,.30]),np.interp(t,[0,.36,.58,.80,1],[.93,.5,0,-.6,-1])],1);hh=np.interp(t,[0,.12,.45,.80,1],[.002,.020,.046,.062,.010]);P.append(plate(lambda u,v:np.stack([np.interp(u,t,C[:,i])+np.interp(u,t,nz[:,i]*hh)*v for i in range(3)],-1),'metal','gold',tw=.0045,ht=.002,th=.008,nu=70,nv=5,out=A(1,0,0),back=True,backmat='metal',w='head',name='crest',sides='t'));P.append(tube(C[4:36]+nz[4:36]*(hh[4:36]*.45)[:,None],.0030,'glow',raw_=True,k=6,w='head'))
    P+=neckguard(b,'metal','gold',h=.052,off=.010,fl=.004,gemm='gem')
    # ---- giáp nhẹ, dây đai chéo, vai lệch
    P+=chest(b,'metal','gold',off=.012,style='pec',fil=False,gemm='gem',gshape='rhomb',ab=4,abmat='metal',back=True)
    for o_,a0,y0_,a1,y1_ in((.030,62,sy-.020,-40,wy+.02),(.030,-40,wy+.02,-118,wy-.01),(.030,62,sy-.02,150,sy-.06),(.030,150,sy-.06,238,wy)):t=np.linspace(0,1,20);P.append(tube(T(lerp(a0,a1,t),lerp(y0_,y1_,t),o_),.0165,'leather',raw_=True,k=8,flat=.35,w='body'))
    c=T(np.array([11.]),np.array([cy+.02]),.036)[0]
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.4,'sh'+S:.6}
        L_=[dict(r=(.114,.096,.104),el0=.44,el1=1.05,az=78,pt=.24,flare=.05,nv=8),dict(r=(.112,.104,.112),el0=.10,el1=.74,az=84,pt=.32,flare=.09,up=.026,nv=9,tw=.009)] if S=='L' else [dict(r=(.108,.092,.100),el0=.30,el1=1.05,az=76,pt=.30,flare=.05,up=.012,nv=9)]
        q,Sh=pauldron(b,L_,side=S,tilt=12,off=(-.004,.004,0));P+=q
        if S=='L':
            for i,(az,L) in enumerate(((-34,.15),(0,.20),(34,.15))):p=Sh(np.array([az*1.]),np.array([.50]),(.114,.106,.114))[0];d=nrm(Sh.X*.85+Sh.Y*.62-A(0,0,.35)+Sh.Z*math.sin(az*D2)*.5);P.append(spike(cr([p-d*.012,p+d*L*.5+A(0,.010,0),p+d*L+A(0,.045,-.02)],14),.0230,.0080,'metal',edge='gold',n=14,ref=Sh.Z,w=w,prof=lambda t:np.interp(t,[0,.2,1],[.9,1,0])))
        P+=cuffs(b,S,'ua',((.60,.045),(.72,.018)),'metal','gold',.006,gemm=None);P+=arm(b,S,claw=.012,spk=3,sp=.085,mat='metal',gemm='gem',flare=.010,rere=False);P+=leg(b,S,mat='metal',knee=True,thigh=True,kspike=.040,heel=.016,point=1.,flare=.010,gemm='gem')
        th=b.limbs['th'+S]
        for q_ in(.40,.56):P.append(tube(th(np.linspace(0,360,40),np.full(40,q_),.012),.0115,'leather',raw_=True,k=7,flat=.5,w='th'+S))
        for j in range(3):p=th(np.array([72.+15*j]),np.array([.34]),.030)[0];q2=th(np.array([72.+15*j]),np.array([.62]),.026)[0];d=nrm(q2-p);P.append(ring3(.0110,.0028,'silver',14,w='th'+S,o=p-d*.012,M=roty(k*1.2)));P.append(tube(np.array([p,p+d*.050]),.0055,'leather',n=3,k=7,w='th'+S));P.append(spike([p+d*.050,p+d*.080,p+d*.135],.0115,.0045,'blade',edge='edge',n=9,ref=nrm(np.cross(d,A(0,1,.2))),w='th'+S,prof=lambda t:np.interp(t,[0,.25,1],[.5,1,0])))
    # ---- thắt lưng lụa ngọc, đuôi khăn dài, áo choàng lệch một vai
    y=hy+.042;P+=[tube(T(np.linspace(-180,180,70),np.full(70,y+.012*i-.010)+.005*np.sin(np.linspace(-8,8,70)+i*1.3),.018),.0118,'sash',raw_=True,k=8,flat=.65,w='hips') for i in range(4)];P+=belt(b,'leather','gold',gemm='gem',h=.034,y=y+.002,off=.030,size=(.028,.024),shape='rhomb')
    for a0,a1,y1,o,sd,fl,m_ in((112,248,.16,.020,6,.30,'cape'),(-120,-44,.30,.024,3,.22,'cloth'),(44,120,.30,.024,4,.22,'cloth')):P+=panel(b,a0,a1,y-.010,y1,wid=1.05,tip=.20,flare=fl,nf=2.2,amp=.014,seed=sd,off=o,nu=32,mat=m_,lin='lining',tw=.0070,full=1.34,lam=.090,back=.12 if a0>100 else 0,shape='point')
    P+=panel(b,-15,15,y-.006,.42,wid=.94,tip=.13,flare=.12,nf=1.1,amp=.008,seed=11,off=.034,nu=18,mat='sash',lin='lining',tw=.0070,shape='point')
    for s_ in(1,-1):P+=tasset(b,s_*56,y-.004,L=.21,wd=17,off=.044,flare=.22,gemm='gem')
    p=T(np.array([-150.]),np.array([y]),.040)[0]
    for j,(L,dx) in enumerate(((.92,-.10),(.76,.04))):C=cr([p,p+A(dx*.3,-.02,-.08),p+A(dx*.8,-L*.35,-.17),p+A(dx*1.2,-L*.70,-.22),p+A(dx*1.0,-L,-.30)],34);P.append(tube(C,.044,'sash',raw_=True,k=9,flat=.10,taper=lambda t:np.interp(t,[0,.1,.85,1],[.3,.85,1.05,1.15])*(1+.06*np.sin(t*15)),w='hips',sway=.6))
    # khăn choàng cổ: hai dải dài bay sau lưng
    for i in(0,1):a=np.linspace(-180,180,60);P.append(tube(T(a,np.full(60,Lv['neck']-.024+.018*i)+.008*np.sin(a*D2*2+i),.038-.004*i),.0190,'sash',raw_=True,k=9,flat=.70,w='chest'))
    for s_,L in((1,1.12),(-1,.90)):p=T(np.array([s_*156.]),np.array([Lv['neck']-.014]),.044)[0];C=cr([p,p+A(s_*.05,.01,-.10),p+A(s_*.12,-.10,-.24),p+A(s_*.17,-.10-L*.42,-.30),p+A(s_*.26,-.10-L*.85,-.42)],44);P.append(tube(C,.058,'sash',raw_=True,k=9,flat=.09,taper=lambda t:np.interp(t,[0,.12,.85,1],[.32,.85,1.05,1.15])*(1+.05*np.sin(t*18)),w='chest',sway=.6))
    P+=gale();ND['weapon']=wnode('R',False);return P,M,ND
