from more import *
from PIL import Image
SEX='M';LIGHT=('#fff0dc','#2ac8b8','#ffb45a');META=dict(c1='#2ac8b8',c2='#ffcf7a');BODY=dict(uni=1.17,shoulder=1.54,armT=1.50,chestx=1.34,curlR=66,curlL=46)
def coattex(out,N=1024,c1='#0c1c34',c2='#0f3a44',gold='#d8a850'):
    """dạ xanh hải quân sẫm dần thành màu nước, chỉ vàng dệt sóng ở gấu"""
    r=np.random.default_rng(3);y=np.linspace(0,1,N)[:,None,None];im=hexf(c1)*(1-y**1.6)+hexf(c2)*y**1.6;im=np.repeat(im,N,1).astype(np.float32);n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),26);im*=(1+.10*n/n.std())[...,None];w=r.normal(size=(N,N)).astype(np.float32);im*=(1+.035*cv2.GaussianBlur(w,(0,0),.8))[...,None];G=np.zeros((N,N),np.uint8)
    for k,(yy,s) in enumerate(((.90,70),(.80,52))):
        for i in range(int(N/s)+2):
            cx=int(i*s+(k*s/2));cy=int(yy*N)
            for j,q in enumerate((.50,.34,.18)):cv2.ellipse(G,(cx,cy),(int(s*q),int(s*q*.95)),0,180,360,230-50*j,3 if j==0 else 2,cv2.LINE_AA)
        cv2.line(G,(0,int(yy*N)+6),(N,int(yy*N)+6),220,4,cv2.LINE_AA)
    k=(G/255.)[...,None];im=im*(1-k)+hexf(gold)*k;cv2.imwrite(out,(np.clip(im,0,1)[::-1,:,::-1]*255).astype(np.uint8));return out
def octotex(out,N=512,c1='#2a1040',c2='#7a2a5a',c3='#e8a0a8'):
    r=np.random.default_rng(5);n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),12);n/=n.std();im=np.ones((N,N,3),np.float32)*hexf(c1);im=im+(hexf(c2)-hexf(c1))*np.clip(.45+.30*n,0,1)[...,None];sp=cv2.GaussianBlur((r.random((N,N))>.9985).astype(np.float32),(0,0),3.4)*70;im=im+(hexf(c3)-im)*np.clip(sp,0,.75)[...,None];cv2.imwrite(out,(np.clip(im,0,1)[:,:,::-1]*255).astype(np.uint8));return out
def barnacle(p,d,s,w=None,seed=0):
    """con hà: chóp cụt có miệng"""
    r=np.random.default_rng(seed);P=[]
    for i in range(3):
        q=align(d);a=i*2.3+seed;o=p+q@A(math.cos(a)*s*1.05,0,math.sin(a)*s*1.05)*(i>0);k=s*(1.,.66,.52)[i];P.append(lathe([(k*1.0,-k*.2),(k*.80,k*.55),(k*.50,k*1.0),(k*.36,k*.96),(k*.30,k*.45),(0,k*.40)],'barn',12,o=o,M=q@rotx(r.uniform(-.2,.2)),w=w,wob=lambda a,v=0:1+.10*np.cos(a*6)) if 0 else lathe([(k*1.0,-k*.2),(k*.80,k*.55),(k*.50,k*1.0),(k*.36,k*.96),(k*.30,k*.45),(0,k*.40)],'barn',12,o=o,M=q,w=w))
    return P
def coral(p,d,L,w=None,seed=0,r=.0085,mat='coral'):
    """nhánh san hô phân nhánh"""
    g=np.random.default_rng(seed);P=[]
    def go(p,d,L,r,k):
        u=nrm(np.cross(d,A(.3,1,.2)));e=p+d*L;C=cr([p,p+d*L*.5+u*L*.10*g.choice([-1,1]),e],8);P.append(tube(C,r,mat,raw_=True,k=7,taper=lambda t:1-.30*t,w=w))
        if k==0:P.append(ball(e,r*.92,mat,w,9));return
        for s_ in(1,-1):q=nrm(d+u*s_*g.uniform(.35,.75)+np.cross(d,u)*g.uniform(-.45,.45));go(C[int(4+3*(s_>0))],q,L*g.uniform(.58,.80),r*.72,k-1)
    go(np.asarray(p,float),nrm(np.asarray(d,float)),L,r,3);return P
def braid(C,r,n,mat='hair',w=None,sway=.2,amp=.62):
    """bím ba lọn"""
    C=cr(C,int(12*n));t=np.linspace(0,1,len(C));T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);X=np.cross(T,A(0,0,1));X/=np.linalg.norm(X,axis=1,keepdims=True);Z=np.cross(X,T);k=np.interp(t,[0,.12,.8,1],[.85,1,.80,.45]);P=[]
    for j in range(3):a=2*math.pi*(t*n*.5+j/3);Q=C+X*(np.sin(a)*r*amp*1.35*k)[:,None]+Z*(np.sin(2*a)*r*amp*.62*k)[:,None];P.append(tube(Q,r*.62,mat,raw_=True,k=9,taper=lambda t:np.interp(t,[0,.12,.8,1],[.85,1,.80,.45]),w=w,sway=sway))
    return P,C
def tentacle(C,r0,w,n=54,seed=0,cups=26):
    """vòi bạch tuộc thuôn dần, hai hàng giác hút ở bụng"""
    C=cr(C,n);t=np.linspace(0,1,n);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);K=np.gradient(T,axis=0);tp=lambda t:np.interp(t,[0,.15,.6,1],[1.,.90,.46,.05]);P=[tube(C,r0,'octo',raw_=True,k=14,taper=tp,w=w)];N=np.zeros_like(C);p=nrm(K[2]+1e-6)
    for i in range(n):q=p-T[i]*(p@T[i]);q=nrm(q+.25*(K[i]-T[i]*(K[i]@T[i]))/max(1e-5,np.linalg.norm(K[i]))) if np.linalg.norm(K[i])>1e-5 else nrm(q);N[i]=q;p=q
    B=np.cross(T,N);u=0
    for j in range(cups):
        u=.05+.91*(j/(cups-1))**.86;i=min(n-2,int(u*(n-1)));f_=u*(n-1)-i;c=C[i]*(1-f_)+C[i+1]*f_;rr=r0*float(tp(u))
        for s_ in(1,-1):
            d=nrm(N[i]+B[i]*s_*.46);k=rr*.36
            if k<.0022:continue
            P.append(lathe([(k,-k*.55),(k*1.06,k*.22),(k*.78,k*.40),(k*.46,k*.10),(0,-.02*k)],'cup',10,o=c+d*rr*.93,M=align(d),w=w))
    return P
def anchor(W='@weapon'):
    """mỏ neo cổ: thân vuông, hai càng cong có lưỡi, thanh ngang, vòng xích"""
    P=[];y0,y1=-.52,1.06;P.append(tube(np.array([[0,y0,0],[0,.2,0],[0,y1-.02,0]]),.0190,'iron',n=14,k=8,w=W,taper=lambda t:.86+.42*t));P+=grip(.34,.0215,'leather','gold',pommel=None)
    for y,r in((y0+.10,.030),(.22,.028),(.44,.028),(.66,.031),(y1-.17,.036)):P.append(lathe([(r*.7,-.020),(r,-.012),(r*1.12,0),(r,.012),(r*.7,.020)],'gold',20,o=(0,y,0),w=W))
    for s_ in(1,-1):
        C=cr([(0,y1-.010,0),(s_*.130,y1-.030,0),(s_*.250,y1-.110,0),(s_*.320,y1-.240,0),(s_*.335,y1-.350,0)],26);P.append(spike(C,.036,.026,'iron',edge='gold',n=26,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.8,1],[1.2,1.,.78,.35])))
        P.append(spike([[s_*.262,y1-.185,0],[s_*.330,y1-.330,0],[s_*.352,y1-.485,0]],.076,.016,'iron',edge='edge',n=16,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.28,.55,1],[.35,1,.72,0])));P+=gem(A(s_*.316,y1-.300,.017),A(0,0,1),nrm(A(s_*.4,-1,0)),.014,.020,'gem','gold','drop',w=W);P+=gem(A(s_*.316,y1-.300,-.017),A(0,0,-1),nrm(A(s_*.4,-1,0)),.014,.020,'gem','gold','drop',w=W)
    P.append(spike([[0,y1-.03,0],[0,y1+.06,0],[0,y1+.15,0]],.036,.026,'iron',edge='gold',n=10,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[1,.9,0])))
    P.append(tube(np.array([[-.230,y0+.10,0],[0,y0+.10,0],[.230,y0+.10,0]]),.0135,'iron',n=10,k=8,w=W,taper=lambda t:1-.35*abs(t*2-1)));P+=[ball((s_*.236,y0+.10,0),.021,'gold',W,16) for s_ in(1,-1)]
    P.append(ring3(.048,.0095,'gold',28,w=W,o=(0,y0-.040,0),M=rotx(math.pi/2)));P+=chainon(cr([(0,y0-.075,0),(.03,y0-.17,.02),(.09,y0-.25,.03),(.17,y0-.29,.02)],20),.050,.0070,.032,'iron',w=W)
    for i,(x,y,z,d) in enumerate(((.10,y1-.026,.020,(0,.3,1)),(-.20,y1-.066,.018,(0,.4,1)),(.018,.78,.012,(1,0,.4)),(-.018,.56,.010,(-1,0,.5)),(.28,y1-.16,-.018,(.4,.2,-1)))):P+=barnacle(A(x,y,z),nrm(A(*d)),.0135,W,i)
    P+=coral((.045,y1-.02,.012),(.35,1,.35),.060,W,3,.0070);P+=coral((-.030,y0+.32,.010),(-.8,.5,.5),.045,W,5,.0055);return P
def build(b,D):
    f=Face(b,eyeh=.66,browang=.52,low=1.18,browth=1.8,jaw=.0060,cheek=.0030);SK='#c4957a';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    def old(col,x,y,z,ax,fr,mix,mul):
        for yy,k in((.104,.34),(.113,.30),(.122,.24)):col=mul([.68,.46,.40],k*np.exp(-((y-yy-.004*np.cos(ax*60))/.0011)**2)*smooth(.045,.03,ax))
        col=mul([.66,.44,.40],.55*np.exp(-((ax-(.026+(.02-y)*.42))/.0016)**2)*smooth(-.022,-.01,y)*smooth(.026,.016,y))
        k=np.exp(-((x+.030+.16*(y-.05))/.0016)**2)*smooth(.100,.094,y)*smooth(-.012,-.004,y)*(z>0)*(1-smooth(.034,.038,y)*smooth(.068,.064,y));return col*(1-.75*k[...,None])+np.array([.86,.62,.55])*.75*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#2ad8c0',iris2='#d8fff0',brow='#a8b8b4',line='#161412',emit=1.7,lips='#8a5648',blush=.08,contour=.8,fn=old)
    mats(M,b,D,SK,main='#1f5a5c',mainm=.95,mainr=.30,coat=.5,gold='#e8b85a',goldr=.22,suit='#101c33',cloth='#e8dfcc',lining='#7a1c1c',cape='#0c1c34',gem='#3affdc',glow='#7affea',boot='#1a1410',glove='#241812',leather='#2e1c12',coral=dict(c='#ff5a3c',rough=.45,sheen=.3,emit=.10,ec='#ff3a1a'),barn=dict(c='#cfc6b2',rough=.7),cup=dict(c='#f0b8b0',rough=.32,coat=.6),iron=dict(c='#2c3a40',metal=.95,rough=.36,noise=.10,bscale=30),pearl=dict(c='#fff6ec',rough=.14,coat=1.,sheen=.4),shell=dict(c='#f2d8c0',metal=.2,rough=.26,coat=.8),hat=dict(c='#0c1a30',rough=.62,sheen=.35))
    M['coat']=pmat('coat','#ffffff',0,.62,tex=coattex(D+'/coat.png'),sheen=.35);M['octo']=pmat('octo','#ffffff',.05,.24,tex=octotex(D+'/octo.png'),coat=.8)
    P.append(nothigh(under(b),b,.05,.05))
    # ---- áo sơ mi diềm, áo khoác đô đốc hai hàng cúc
    P+=jacket(b,'cloth','gold',a0=2,off=.010,open_=1.2,lapm='cloth',ytop=sy+.045,ybot=hy)
    P+=jacket(b,'coat','gold',a0=15,off=.026,open_=7.5,lapm='coat',tw=.009,ytop=sy+.052,ybot=hy-.01,wide=.004);P+=collar(b,h=.115,a0=40,fl=.045,mat='coat',lin='lining',y=sy+.040,off=.034,pt=.02,tw=.009)
    for i in range(4):
        y=lerp(cy+.058,wy+.012,i/3);w_=23-1.6*i;a=np.linspace(-w_,w_,15);C=T(a,y-.018*np.cos(np.linspace(-1,1,15)*math.pi/2),.040+.004*np.cos(np.linspace(-1,1,15)*math.pi/2))
        for dy in(0,.0095):P.append(tube(C+A(0,dy,0),.0040,'gold',raw_=True,k=6,w='body'))
        for s_ in(1,-1):q=T(np.array([s_*w_]),np.array([y+.004]),.040)[0];d=nrm(q*[1,0,1]);P.append(lathe([(0,-.004),(.0155,-.003),(.0165,.002),(.0120,.0045),(0,.0065)],'gold',20,o=q,M=align(d),w='body',trimrows=(2,)));P.append(ball(q+d*.0058,.0058,'pearl','body',12))
    # khăn quàng cổ diềm trắng, trâm vỏ sò
    for i in range(4):y=sy+.030-.028*i;P.append(plate(lambda u,v,y=y,i=i:T(lerp(-11-2*i,11+2*i,u),y-.046*v+.006*np.sin(u*17+i),.020+.018*v+.0045*np.sin(u*26+i*2)),'cloth','gold',tw=.003,ht=.0008,th=.0024,nu=22,nv=7,sides='b',out='y',back=True,backmat='cloth',w='chest',name='jabot'))
    p=T(np.array([0.]),np.array([sy+.022]),.046)[0]
    for i in range(7):a=(i-3)*.32;d=A(math.sin(a),math.cos(a),.0);P.append(spike([p-A(0,.012,0),p+d*.012+A(0,0,.006),p+d*.030],.0072,.0050,'shell',edge='gold',n=9,ref=A(0,0,1),w='chest',prof=lambda t:np.interp(t,[0,.7,1],[.4,1,.55])))
    P+=gem(p+A(0,-.012,.007),A(0,0,1),A(0,1,0),.0085,.0095,'gem','gold','oval',w='chest')
    # ---- cầu vai: đĩa vỏ sò, tua vàng, san hô và hà bám
    for S in 'LR':
        k=1 if S=='L' else -1;q,Sh=pauldron(b,[dict(r=(.134,.118,.126),el0=.50,el1=1.08,az=80,pt=.10,flare=.04,nv=6,mat='coat'),dict(r=(.140,.124,.136),el0=.10,el1=.74,az=90,pt=.16,flare=.06,up=.024,nv=9,tw=.012,fil=baroque(.5,.52,.38,asp=2.1),fr=.0028)],side=S,tilt=8);P+=q;w={'chest':.4,'sh'+S:.6}
        for i in range(22):az=-84+i*8.;p=Sh(np.array([az]),np.array([.10]),(.146,.128,.142))[0];P.append(tube(np.array([p,p+A(k*.006,-.030,0),p+A(k*.004,-.068,0)]),.0052,'gold',n=5,k=6,w=w,taper=lambda t:1-.25*t))
        p=Sh(np.array([-20.*1]),np.array([.92]),(.142,.126,.138))[0];P+=coral(p,nrm(Sh.Y+Sh.X*.35+A(0,0,.35)),.070 if S=='L' else .054,w,11+(S=='R'),.0085)
        for i,(az,el) in enumerate(((30,.62),(52,.40),(-52,.52))):p=Sh(np.array([az*1.]),np.array([el]),(.146,.130,.142))[0];P+=barnacle(p,nrm(p-Sh.c) if hasattr(Sh,'c') else nrm(Sh.X+Sh.Y),.0125,w,i+3)
        q=sleeve(b,S,t0=.06,L=.215,r1=.090,mat='coat',lin='lining',tip=.02,nf=3,seed=3);P+=q[0] if isinstance(q,tuple) else q
        P+=arm(b,S,claw=0,spk=0,sp=.03,rere=False,mat='metal',gemm='gem',flare=.026);P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=.02,heel=.026,point=.5,flare=.026,gemm='gem')
    # ---- đai lớn mặt la bàn, tà áo khoác dài
    y=hy+.036;P+=belt(b,'leather','gold',gemm=None,h=.070,y=y,off=.034);p=T(np.array([0.]),np.array([y]),.052)[0];Mz=rotx(math.pi/2);P.append(lathe([(0,-.008),(.040,-.008),(.047,-.002),(.043,.006),(.036,.003),(0,.003)],'metal',36,o=p,M=Mz,w='hips',trimrows=(1,2,3)))
    for i in range(8):a=i*math.pi/4;d=A(math.sin(a),math.cos(a),0);P.append(spike([p+A(0,0,.006),p+d*.014+A(0,0,.010),p+d*(.042 if i%2==0 else .026)+A(0,0,.006)],.0070 if i%2==0 else .0050,.0040,'gold',n=8,ref=A(0,0,1),w='hips',prof=lambda t:np.interp(t,[0,.3,1],[.5,1,0])))
    P+=gem(p+A(0,0,.009),A(0,0,1),A(0,1,0),.0085,.0085,'gem','gold','oval',w='hips')
    P+=panel(b,118,242,y-.012,.16,wid=1.14,tip=.10,flare=.24,back=.10,nf=3,amp=.018,seed=7,off=.030,nu=38,mat='coat',lin='lining',tw=.009,shape='swallow',full=1.42,lam=.095)
    for s_ in(1,-1):P+=panel(b,min(s_*20,s_*122),max(s_*20,s_*122),y-.010,.19,wid=1.10,tip=.10,flare=.26,nf=2.6,amp=.018,seed=4+s_,off=.034,nu=34,mat='coat',lin='lining',tw=.009,shape='slant',side=s_,full=1.42,lam=.095)
    P+=panel(b,-30,30,y-.016,.46,wid=1.1,tip=.10,flare=.12,nf=2,amp=.012,seed=12,off=.020,nu=22,mat='cloth',lin='cloth',tw=.006,shape='round',full=1.24)
    # dây hạt trân trai và vỏ ốc bên hông
    for s_,dr in((1,.10),(-1,.075)):
        for i in range(12):t=i/11;a=s_*lerp(14,72,t);p=T(np.array([a]),np.array([y-.020-dr*math.sin(t*math.pi)]),.056)[0];P.append(ball(p,.0085,'pearl' if i%4 else 'gold','hips',12))
    # ---- râu tết và ria dài
    h=Hair(b,f);M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#4c5e5c','#9fb2ac','#e6f2ea',streak=.26));L_=LINE['peak'];P.append(h.cap(L_));r=h.rg;at=facefn(f)
    for ring,(ys,L,w,z) in enumerate(((-.030,.12,.0140,.006),(-.046,.17,.0160,.012),(-.058,.20,.0170,.004))):
        for i in range(9):
            x=(i-4)/4*(.056-.008*ring);yy=ys+.036*abs(i-4)/4*(1.15-.2*ring);p=at(np.array([x]),np.array([max(yy,-.060)]),.002)[0];l=L*(1-.36*abs(i-4)/4)*r.uniform(.90,1.10);C=cr([p,p+A(x*.32,-l*.26,.026+z),p+A(-x*.02,-l*.62,.032+z),p+A(-x*.42,-l,.022+z)],14);P+=h.clump(C,w,1,sway=False)
    q0=H+A(0,-.170,.098)
    for x,l,rr in((0,.40,.030),(.050,.29,.0205),(-.050,.29,.0205)):
        yt=q0[1];Pt=lambda y,o:T(np.array([x*330]),np.array([y]),o)[0];B,C=braid([q0+A(x*.55,.085,-.022),q0+A(x*.95,.030,.010),Pt(yt-l*.30,.078),Pt(yt-l*.64,.070),Pt(yt-l,.066)],rr,11 if x==0 else 9,w='chest',sway=0);P+=B
        for t in(.10,.52,.93):i=int(t*(len(C)-1));P.append(lathe([(rr*.92,-.012),(rr*1.20,-.007),(rr*1.24,0),(rr*1.20,.007),(rr*.92,.012)],'gold',20,o=C[i],M=align(nrm(C[min(i+1,len(C)-1)]-C[i-1])),w='chest',sc=(1,1)))
        e=C[-1]
        for i in range(7):a=i/7*2*math.pi;d=A(math.cos(a),0,math.sin(a));P+=h.clump(cr([e+d*.004,e+d*rr*.55+A(0,-.03,0),e+d*rr*.35+A(0,-.075,0)],8),.0085,1,sway=False)
        P.append(ball(e+A(0,.004,rr*1.25),.0095 if x==0 else .0070,'gem','chest',12))
    for s_ in(1,-1):
        for k_,(x0,L,w) in enumerate(((.004,.150,.0125),(.007,.120,.0110),(.010,.090,.0095))):p=at(np.array([s_*x0]),np.array([-.0020]),.004)[0];C=cr([p,at(np.array([s_*.022]),np.array([-.006]),.016)[0],at(np.array([s_*.046]),np.array([-.030]),.022)[0],H+A(s_*(.070+.010*k_),-.045-L*.55,.092),H+A(s_*(.082+.012*k_),-.045-L,.076)],18);P+=h.clump(C,w,1,sway=False)
    # tóc dài gợn sóng sau mũ
    for i in range(26):
        az=180+(i-12.5)*11.;az=az if az<180 else az-360;p,d=h.scalp(az,16-14*(i%2));l=r.uniform(.30,.44);C=h.flow(p,nrm(A(d[0]*.8,-.35,d[2]*.6-.2)),l,n=20,grav=.60,off=.014,boff=.075,stiff=.5,wave=.016,wf=2.4,ph=i);P+=h.clump(C,.020,2)
    # ---- mũ ba góc
    hc=H+A(0,.108,-.006);Mh=rotx(-.07);HP=[]
    def fold(a):return 1-abs(np.cos(1.5*a))**1.35
    def brim(u,v):
        a=u*2*math.pi;fo=fold(a)*1.36;R0=.110;L=.076+.082*abs(np.cos(1.5*a))**2.2;v=np.clip(v,0,1);rr=R0+L*v*np.cos(fo*v**.6);yy=L*v*np.sin(fo*v**.6)-.004;return np.stack([np.sin(a)*rr,yy,np.cos(a)*rr*1.10],-1)
    HP.append(plate(brim,'hat','gold',tw=.0085,ht=.0030,th=.0060,gap=.004,gd=.001,nu=78,nv=9,sides='b',out=A(0,1,0),back=True,backmat='hat',w='head',name='brim'))
    HP.append(lathe([(.1110,-.012),(.1140,.012),(.1120,.050),(.0960,.086),(.0560,.104),(0,.109)],'hat',44,w='head',sc=(1,1.12)));HP.append(lathe([(.1130,.004),(.1165,.007),(.1165,.021),(.1130,.024)],'gold',44,w='head',sc=(1,1.12)))
    c=A(0,.052,.146)*0+A(.052,.060,.100);n=nrm(A(.45,.25,1))
    for i in range(7):a=(i-3)*.33;q=align(n);u=nrm(A(0,1,0)-n*n[1]);x=np.cross(u,n);d=u*math.cos(a)+x*math.sin(a);HP.append(spike([c-u*.014,c+d*.014+n*.007,c+d*.036],.0088,.0060,'shell',edge='gold',n=9,ref=n,w='head',prof=lambda t:np.interp(t,[0,.7,1],[.4,1,.55])))
    HP.append(ball(c-nrm(A(0,1,0)-n*n[1])*.008+n*.008,.0105,'pearl','head',16));HP+=coral(A(.082,.045,.050),(.55,1,.15),.074,'head',21,.0095);HP+=coral(A(.094,.040,.012),(.9,.75,-.1),.056,'head',25,.0080);HP+=coral(A(-.088,.050,-.030),(-.6,1,-.3),.050,'head',29,.0075)
    for i,(x,y_,z_) in enumerate(((-.070,.074,.072),(-.050,.088,.050),(.020,.100,-.040),(.060,.080,-.070))):HP+=barnacle(A(x,y_,z_),nrm(A(x*4,1,z_*4)),.0125,'head',i+8)
    P+=xf(HP,Mh,hc)
    # ---- bốn vòi bạch tuộc vươn từ sau lưng
    for i,(k,C,r0) in enumerate(((1,[(.05,0,0),(.26,.10,-.10),(.52,.34,-.06),(.60,.66,.06),(.42,.84,.14),(.28,.74,.17),(.33,.62,.18)],.058),(-1,[(-.05,0,0),(-.28,.14,-.10),(-.56,.30,-.02),(-.72,.60,.08),(-.62,.88,.16),(-.44,.90,.20),(-.42,.76,.20)],.058),(1,[(.05,-.16,0),(.30,-.20,-.10),(.62,-.14,-.02),(.82,.08,.12),(.76,.30,.22),(.60,.32,.26),(.60,.20,.26)],.050),(-1,[(-.05,-.16,0),(-.32,-.24,-.10),(-.64,-.22,.0),(-.84,-.04,.14),(-.80,.16,.24),(-.64,.20,.28),(-.62,.09,.28)],.050))):
        P+=tentacle([A(*p) for p in C],r0,f'@xt{i}',seed=i);ND[f'xt{i}']=dict(parent='chest',at=[0,cy+.02,-.150],anim='limb',side=k,i=i,ax=.34,sp=.26)
    P+=anchor();ND['weapon']=wnode('R',True);return P,M,ND
