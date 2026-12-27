from modern import *
from wuchang import strip
SEX='M';LIGHT=('#fff4e2','#4a8aff','#ffb04a');META=dict(c1='#6aa8ff',c2='#ffcf6a');BODY=dict(uni=1.07,shoulder=1.26,armT=1.12,chestx=1.10,curlR=70,curlL=70)
def spearf(W,k):
    """hai cây thương song sinh: k=0 mặt trời vàng, k=1 mặt trăng bạc"""
    ba,bl,gm,co=(('gold','edge','sung','glow2'),('silver','edge','moong','glow'))[k];P=grip(.36,.0150,'leather',ba,pommel=None);P.append(tube(np.array([[0,-.66,0],[0,.10,0],[0,.80,0]]),.0135,'shaft',n=10,k=12,w=W));t=np.linspace(0,1,90)
    for q in(0,1):a=t*4.5*2*math.pi+q*math.pi;P.append(tube(np.stack([np.cos(a)*.0150,.22+.52*t,np.sin(a)*.0150],1),.0034,ba,raw_=True,k=6,w=W))
    P.append(lathe([(0,-.74),(.010,-.72),(.020,-.690),(.0235,-.670),(.0165,-.652),(.0135,-.640)],ba,22,w=W));P.append(spike([[0,-.72,0],[0,-.79,0],[0,-.88,0]],.016,.012,ba,edge=bl,n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,1],[.7,1,0])))
    for y in(.20,.76):P.append(lathe([(.0135,-.018),(.0230,-.013),(.0250,0),(.0230,.013),(.0135,.018)],ba,24,o=(0,y,0),w=W))
    P.append(spike([[0,.80,0],[0,.98,0],[0,1.16,0],[0,1.34,0]],.052 if k==0 else .040,.0105,bl,edge=bl,n=22,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.10,.34,.70,1],[.42,.62,1.,.66,0])));P.append(spike([[0,.82,0],[0,1.0,0],[0,1.22,0]],.0095,.0130,co,n=14,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.7,1],[.6,1,.7,0])))
    if k==0:
        for s_ in(1,-1):
            for i,(y0,L,a_) in enumerate(((.800,.170,58),(.790,.130,30),(.785,.095,6))):d=A(s_*math.cos(a_*D2),math.sin(a_*D2),0);n=A(-d[1],d[0],0)*s_;o=A(s_*.012,y0,0);P.append(spike(cr([o,o+d*L*.5-n*.012,o+d*L+n*.022],12),.0150-.002*i,.0060,'gold',edge=bl,n=12,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.75,1,0])))
    else:
        a=np.linspace(-1.35,1.75,40);P.append(spike(np.stack([.098*np.cos(a)+.024,.845+.098*np.sin(a),0*a],1),.030,.0070,'silver',edge=bl,n=40,ref=A(0,0,1),w=W,prof=lambda t:np.clip(np.sin(t*math.pi),0,1)**.8+.02));P.append(tube(np.array([[.010,.80,0],[.060,.83,0]]),.0070,'silver',n=4,k=7,w=W));P.append(spike(cr([(-.012,.80,0),(-.060,.815,0),(-.095,.860,0)],10),.0140,.0060,'silver',edge=bl,n=10,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.8,1,0])))
    for z in(1,-1):P+=gem(A(0,.800,z*.016),A(0,0,z),A(0,1,0),.0170,.0220,gm,ba,'rhomb',w=W)
    for i in range(16):a=i/16*2*math.pi;d=A(math.cos(a),0,math.sin(a));o=A(0,.735,0)+d*.016;P.append(spike(cr([o,o+d*.016-A(0,.050,0),o+d*.012-A(0,.170,0)],8),.0078,.0036,'tas0' if k==0 else 'tas1',n=8,ref=d,w=W,prof=lambda t:np.interp(t,[0,.3,1],[.7,1,.25]),sway=.4))
    return P
def startx(out,N=1024):
    r=np.random.default_rng(8);y=np.linspace(0,1,N)[:,None,None];im=hexf('#0c1630')*(1-y)+hexf('#1c3a7e')*y+np.zeros((N,N,3));G=np.zeros((N,N),np.uint8)
    for i in range(520):q=r.uniform(0,1)**.6;cv2.circle(G,(int(r.uniform(0,N)),int(q*N)),int(r.choice([1,1,2,3])),int(r.uniform(90,255)),-1,cv2.LINE_AA)
    for i in range(7):
        x0,y0,l=r.uniform(.05,.8)*N,r.uniform(.35,.9)*N,r.uniform(.12,.26)*N
        for k in range(26):t=k/25;cv2.circle(G,(int(x0+l*t),int(y0-l*.55*t)),max(1,int(5*t)),int(40+190*t),-1,cv2.LINE_AA)
    k=(G/255.)[...,None];im=im*(1-k)+hexf('#ffe2a0')*k
    for yy in(.90,.955):im[int(yy*N):int(yy*N)+7]=hexf('#e8b858')
    cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def build(b,D):
    f=Face(b,eyeh=.80,browang=.36,low=1.05,tilt=.005,jaw=.002,smile=.14);SK='#efc6a4';Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#4a9cff',iris2='#ffe6a0',brow='#0e101c',line='#120c12',emit=1.5,lips='#b8705a',blush=.10,contour=.62,shad=.34,shadow='#7a5a4a',lipk=.4)
    mats(M,b,D,SK,main='#16264e',mainm=.94,mainr=.22,coat=.8,gold='#ffc65a',goldr=.17,suit='#10141f',cloth='#e8ecf6',lining='#d89a3a',cape='#1a2c5e',gem='#5ab0ff',glow='#8ad0ff',boot='#12182a',glove=SK,leather='#2a2030',silver=dict(c='#d8e2f0',metal=1,rough=.15),shaft=dict(c='#141a2e',metal=.8,rough=.24,coat=.8),sung=dict(c='#ff9a2a',rough=.08,emit=1.4,ec='#ff7a12',coat=1),moong=dict(c='#6ac0ff',rough=.08,emit=1.4,ec='#3a9aff',coat=1),glow2=dict(c='#ffd86a',rough=.3,emit=2.2,ec='#ffa82a'),tas0=dict(c='#d8341c',rough=.6,sheen=.4),tas1=dict(c='#2a6ad8',rough=.6,sheen=.4),scarf=dict(c='#cfe2ff',rough=.5,sheen=.6))
    M['star']=pmat('star','#ffffff',0,.44,tex=startx(D+'/star.png'),sheen=.5)
    P.append(muscles(nothigh(under(b,glove=False,cuts=[lambda v:np.where(v[:,1]>cy-.16,abs(v[:,0])-.150,-1.)],extra=lambda y,x,z,k:'bodyskin' if (x>.150 and k[:2] in('sh','ch','el','ha')) else None),b,.05,.1),b,.85,2))
    P+=chest(b,'metal','gold',off=.013,style='pec',fil=True,gemm='gem',ab=4,abmat='metal',back=True);P+=neckguard(b,'metal','gold',h=.030,off=.007,fl=.006,gemm=None)
    # ---- vai trái mặt trời, vai phải mặt trăng
    for S in 'LR':
        k=1 if S=='L' else -1;mt=('gold','metal') if S=='L' else ('silver','metal');w={'chest':.4,'sh'+S:.6}
        q,Sh=pauldron(b,[dict(r=(.110,.094,.102),el0=.46,el1=1.06,az=78,pt=.22,flare=.05,nv=8,mat=mt[1]),dict(r=(.110,.102,.110),el0=.14,el1=.78,az=84,pt=.26,flare=.08,up=.016,nv=9,mat=mt[0],fil=baroque(.5,.5,.36,asp=1.9) if S=='L' else None,fr=.0022),dict(r=(.106,.106,.114),el0=-.10,el1=.46,az=80,pt=.24,flare=.09,up=.014,nv=9,mat=mt[1])],side=S,tilt=11,off=(-.004,.003,0));P+=q
        if S=='L':
            for i in range(7):az=lerp(-54,54,i/6);p=Sh(np.array([az*1.]),np.array([.60]),(.110,.102,.110),.012)[0];d=nrm(Sh.X*.55+Sh.Y*1.+Sh.Z*math.sin(az*D2)*.8);L=.085 if i%2==0 else .058;P.append(spike(cr([p-d*.01,p+d*L*.5,p+d*L],8),.0140,.0070,'gold',edge='gold',n=9,ref=Sh.Z,w=w,prof=lambda t:np.interp(t,[0,.2,1],[1,.86,0])))
        else:
            p=Sh(np.array([0.]),np.array([.46]),(.110,.102,.110),.020)[0];a=np.linspace(-2.2,2.2,44);C=p+Sh.Z*(np.sin(a)*.074)[:,None]+Sh.Y*(.030-np.cos(a)*.074)[:,None]+Sh.X*(.016+.0*a)[:,None];P.append(spike(C,.0220,.0080,'silver',edge='edge',n=44,ref=Sh.X,w=w,prof=lambda t:np.clip(np.sin(t*math.pi),0,1)**.8+.02));P+=gem(p+Sh.X*.012+Sh.Y*.030,Sh.X,Sh.Y,.016,.020,'moong','silver','oval',w=w)
        P+=cuffs(b,S,'ua',((.56,.05),(.68,.018)),'metal','gold' if S=='L' else 'silver',.006,gemm=None);P+=arm(b,S,claw=0,spk=0,mat='metal',trim='gold' if S=='L' else 'silver',gemm='gem',flare=.020,rere=True,glove='leather');P+=leg(b,S,mat='metal',knee=True,thigh=True,kspike=.02,heel=.018,point=.9,flare=.016,gemm='gem')
    # ---- đai lụa, tà áo sao băng xẻ
    y=hy+.042;P+=belt(b,'leather','gold',gemm='gem',h=.050,y=y,off=.018,size=(.034,.028),shape='rhomb');P+=[tube(T(np.linspace(-180,180,70),np.full(70,y+.036+.012*i)+.006*np.sin(np.linspace(-9,9,70)+i),.016),.0105,'cloth',raw_=True,k=8,flat=.7,w='hips') for i in range(3)]
    for a0,a1,y1,o,sd,fl in((110,250,.07,.018,6,.36),(-128,-34,.14,.022,3,.28),(34,128,.14,.022,4,.28)):P+=panel(b,a0,a1,y-.008,y1,wid=1.12,tip=.14,flare=fl,nf=2.4,amp=.016,seed=sd,off=o,nu=34,mat='star',lin='lining',tw=.0085,full=1.36,lam=.090,back=.14 if a0>100 else 0,shape='point')
    P+=panel(b,-17,17,y-.004,.34,wid=1.0,tip=.13,flare=.14,nf=1.2,amp=.008,seed=11,off=.030,nu=18,mat='cloth',lin='lining',tw=.0085,shape='point',fil=baroque(.5,.40,.30,asp=.60))
    for s_ in(1,-1):P+=tasset(b,s_*48,y-.004,L=.20,wd=18,off=.042,flare=.24,gemm='gem')
    # ---- khăn quàng dài bay
    for i in(0,1,2):a=np.linspace(-180,180,64);P.append(tube(T(a,np.full(64,Lv['neck']-.010+.016*i)+.008*np.sin(a*D2*2+i),.030-.004*i),.0175,'scarf',raw_=True,k=9,flat=.70,w='chest' if i==0 else 'neck'))
    for s_,L in((1,.92),(-1,.78)):p=T(np.array([s_*158.]),np.array([Lv['neck']-.006]),.034)[0];C=cr([p,p+A(s_*.05,.0,-.09),p+A(s_*.10,-.12,-.20),p+A(s_*.14,-.12-L*.45,-.24),p+A(s_*.20,-.12-L*.85,-.32)],40);P.append(tube(C,.052,'scarf',raw_=True,k=9,flat=.10,taper=lambda t:np.interp(t,[0,.12,.85,1],[.35,.85,1.05,1.1])*(1+.05*np.sin(t*18)),w='chest',sway=.6))
    # ---- tóc đen ánh lam: đuôi ngựa cao dài, mái rẽ
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#06070e','#16203c','#6a9ae8',streak=.24));CAP=h.cap(L_);P.append(CAP);kn=H+A(0,.138,-.104);HH=[]
    for ring,(nn,wd,azm) in enumerate([(19,.0185,96),(17,.020,130),(15,.021,160)]):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm;yl=L_(abs(az));best=None
            for el in np.arange(-30,88,2):
                p,d=h.scalp(az,el)
                if p[1]-H[1]>yl+ring*.028+.003:best=(p,d);break
            if best is None:continue
            p,d=best;q_=nrm(p-(H+A(0,.06,0)));m=(p+kn)/2+q_*.045*(1-ring*.2);HH+=h.clump(h.push(cr([p-d*.003,p+(m-p)*.55+d*.014,m,kn+(p-kn)*.10],14),.010),wd,1,sway=False)
    P.append(lathe([(.030,-.020),(.036,-.014),(.038,0),(.036,.014),(.030,.020)],'gold',30,w='head',o=kn+A(0,.012,-.012),M=rotx(-.80)));P+=gem(kn+A(0,.046,.014),A(0,.8,.6),A(0,1,0),.012,.016,'gem','gold','rhomb',w='head');r=np.random.default_rng(6)
    for i in range(30):
        a=i/30*2*math.pi;d=A(math.sin(a),0,math.cos(a));l=r.uniform(.86,1.10);s0=A(d[0]*.018,.028+.010*d[2],-.02);HH+=h.clump(cr([kn+s0,kn+A(d[0]*.036,.090,-.070+.03*d[2]),kn+A(d[0]*.070,.060,-.165+.04*d[2]),kn+A(d[0]*.085,-.10,-.235+.035*d[2]),kn+A(d[0]*.092,-.06-l*.42,-.250+.03*d[2]),kn+A(d[0]*.105,-.06-l*.76,-.270+.05*d[2]),kn+A(d[0]*.075,-.06-l,-.250+.04*d[2])],30),.0225,2)
    HH+=bangs(h,f,[(-46,-.070,-.098,-.026,.0130),(-32,-.052,-.084,.012,.0140),(-18,-.030,-.062,.040,.0135),(-5,-.010,-.036,.058,.0120),(9,.012,.024,.064,.0115),(22,.034,.058,.042,.0130),(36,.054,.082,.008,.0140),(49,.070,.098,-.034,.0130)])
    for s_ in(1,-1):
        for az,el,L,w,x in((62,46,.24,.0130,.090),(76,40,.31,.0125,.096)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.014,-.018,.012),H+A(s_*x,.02,.034),H+A(s_*(x+.006),-.08,.050),H+A(s_*(x-.004),-L*.72,.080),H+A(s_*(x+.012),-L,.092)],20);HH+=h.clump(h.push(C,.010),w,2)
    P+=HH;at=facefn(f);P.append(tube(np.array([at(np.array([x]),np.array([.096-.10*abs(x)]),.010)[0] for x in np.linspace(-.066,.066,20)]),.0042,'gold',raw_=True,k=7,w='head'));P+=gem(at(np.array([0.]),np.array([.096]),.015)[0],A(0,.25,1),A(0,1,0),.0080,.0110,'gem','gold','rhomb',w='head')
    P+=spearf('@weapon',0)+spearf('@weapon2',1);ND['weapon']=wnode('R',False);ND['weapon2']=wnode('L',False);return P,M,ND
