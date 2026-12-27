from modern import *
from isolde import gowntex
SEX='F';LIGHT=('#ffe8e2','#ff1a3a','#8a7aff');META=dict(c1='#ff2a4a',c2='#ffd0c0');BODY=dict(uni=1.05,shoulder=1.0)
def goblet(W,o=(0,0,0),s=1.):
    """chén thánh: chân vàng khắc, đế ngọc, lòng đầy huyết, dòng huyết xoắn bay lên"""
    P=[lathe([(0,-.150),(.056,-.150),(.060,-.142),(.040,-.128),(.018,-.112),(.0115,-.086),(.0120,-.030),(.0185,-.016),(.0215,0),(.0185,.016),(.0115,.030),(.0125,.052),(.030,.066),(.052,.092),(.062,.132),(.065,.176),(.0625,.176),(.059,.136),(.048,.098),(0,.086)],'gold',40,w=W,trimrows=(0,2)),lathe([(0,.160),(.0605,.160)],'blood',36,w=W),ring3(.0645,.0036,'gold',40,w=W,o=(0,.176,0),M=rotx(math.pi/2))]
    for i in range(6):a=i/6*2*math.pi;d=A(math.sin(a),0,math.cos(a));P+=gem(d*.0585+A(0,.120,0),nrm(d+A(0,-.35,0)),A(0,1,0),.0090,.0125,'gem','gold','drop',w=W);P.append(spike(cr([d*.020+A(0,.050,0),d*.052+A(0,.074,0),d*.071+A(0,.108,0),d*.074+A(0,.150,0)],10),.0070,.0034,'gold',n=10,ref=A(-d[2],0,d[0]),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.7,1,0])))
    for k in range(3):
        t=np.linspace(0,1,40);a=t*2.3*2*math.pi+k*2*math.pi/3;R=.012+.050*np.sin(t*math.pi)**.9;C=np.stack([np.sin(a)*R,.160+.26*t,np.cos(a)*R],1);P.append(tube(C,.0076,'blood',raw_=True,k=7,taper=lambda t:np.interp(t,[0,.15,.7,1],[1.3,1,.6,.1]),w=W))
    r=np.random.default_rng(5)
    for i in range(9):P.append(ball((r.uniform(-.06,.06),r.uniform(.24,.46),r.uniform(-.06,.06)),r.uniform(.004,.011),'blood',W,12))
    return xf(P,np.eye(3)*s,o)
def build(b,D):
    f=Face(b,ear=.012,eyeh=.86,browang=.30,tilt=.0070,low=1.05,smile=.22);SK='#f4e2dc';Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#ff1a30',iris2='#ffb09a',brow='#2a0a14',line='#14060a',emit=1.7,pupil='slit',lips='#9a0a22',shad=.8,shadow='#5a1a2a',blush=.10,contour=.5,lipk=.95)
    mats(M,b,D,SK,main='#1c0a12',mainm=.92,mainr=.20,coat=.8,gold='#e8b878',goldr=.18,suit='#12060c',cloth='#5a0818',lining='#b80a26',cape='#14060c',gem='#ff1430',glow='#ff4a5a',boot='#12060c',glove='#16080e',leather='#1c0a10',blood=dict(c='#b00418',rough=.04,emit=.35,ec='#ff0a22',coat=1),lace=dict(c='#1a0a12',rough=.55,sheen=.5),vel=dict(c='#2a0610',rough=.5,sheen=.8))
    M['gown']=pmat('gown','#ffffff',0,.36,tex=gowntex(D+'/gown.png',c1='#0e0409',c2='#5e0616',ln='#d8283e'),sheen=.5)
    P.append(nothigh(under(b,glove=True,extra=lambda y,x,z,k:'bodyskin' if (y>cy+.010 and k in('chest','neck','shL','shR')) or (x>.120 and k[:2]=='sh') else None),b,.05,.05))
    q,yb,U=bodice(b,'gown','gold',mid='metal',top=.050,vneck=.036,gemm='gem');P+=q;P+=neckguard(b,'lace','gold',h=.024,off=.004,fl=.002,gemm='gem')
    for a_,L in((-22,.050),(-11,.074),(0,.098),(11,.074),(22,.050)):
        p=T(np.array([a_*1.]),np.array([Lv['neck']-.030]),.008)[0];e=T(np.array([a_*.72]),np.array([Lv['neck']-.030-L]),.012)[0];P.append(tube(np.array([p,(p+e)/2+A(0,0,.004),e]),.0014,'gold',n=6,k=5,w='chest'));P+=gem(e,A(0,.1,1),A(0,1,0),.0062,.0088,'gem','gold','drop',w='chest')
    # ---- cổ áo đứng cao lót đỏ, tay loe dài, vuốt vàng
    P+=collar(b,h=.165,a0=86,fl=.100,mat='vel',lin='lining',y=sy+.038,off=.032,pt=.085,back=.045,tw=.008)
    for S in 'LR':
        P+=bagsleeve(b,S,t0=.16,L=.205,cut=.85,D=.36,wd=.060,mat='gown',lin='lining',seed=2+(S=='L'),pw=1.8,r0=.012)[0];P+=cuffs(b,S,'ua',((.26,.045),(.60,.025)),'metal','gold',.009,gemm='gem');P+=arm(b,S,claw=.034,spk=0,mat='metal',gemm='gem',flare=.004,rere=False,elbow=False);P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=0,heel=.075,point=1.1,flare=.006,gemm='gem')
        for t in(.34,.46,.58):a=np.linspace(0,360,36);P.append(tube(b.limbs['th'+S](a,np.full(36,t),.0035),.0050,'lace',raw_=True,k=6,flat=.6,w={'th'+S:1.}))
    # ---- váy dạ hội xẻ trước, ba tầng, đuôi dài
    y=hy+.050;P+=belt(b,'metal','gold',gemm='gem',h=.036,y=y,off=.014,size=(.026,.032),shape='drop')
    for a0,a1,y1,o,sd,m_,fl,sh in((108,252,.015,.012,6,'gown',.70,'round'),(-176,-46,.04,.015,3,'gown',.46,'point'),(46,176,.04,.015,4,'gown',.46,'point'),(-176,-64,.30,.026,7,'vel',.54,'point'),(64,176,.30,.026,8,'vel',.54,'point')):P+=panel(b,a0,a1,y,y1,wid=1.22,tip=.09,flare=fl,nf=3.4,amp=.022,seed=sd,off=o,nu=42,mat=m_,lin='lining',tw=.0085,full=1.55,lam=.085,back=.26 if a0>100 else 0,shape=sh)
    P+=panel(b,-20,20,y+.002,.52,wid=1.0,tip=.16,flare=.16,nf=1.6,amp=.012,seed=11,off=.024,nu=22,mat='metal' if 0 else 'vel',lin='lining',tw=.0085,shape='point')
    for s_ in(1,-1):
        for i in range(3):a=np.linspace(s_*8,s_*(58+i*4),12);t=np.linspace(0,1,12);P+=chainon(T(a,y-.010-(.050+.036*i)*np.sin(t*math.pi),.040+.006*i),.016,.0024,.010,'gold',w='hips')
        p=T(np.array([s_*34.]),np.array([y-.075]),.048)[0];P+=gem(p,A(s_*.5,.05,1),A(0,1,0),.010,.015,'gem','gold','drop',w='hips')
    cp,_=cape(b,a0=116,y0=sy-.01,y1=.05,tip=.10,n=7,flare=.34,nf=5,amp=.022,shape='bat',off=.050,mat='cape',lin='lining',tw=.008);P+=cp
    # ---- tóc đỏ rượu vang dài gợn sóng
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#12030a','#5a0a20','#ff4a62',streak=.26));bk=lambda p,t:A(0,0,-.20*(1-t)**2);h.obstacle([q for q in P if q.name in('cup',)]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.84,w=.0195,grav=.44,d0=lambda az,r:A(math.sin(az*D2)*.7,.60-.3*r,-.55),wave=.024,wf=1.9,boff=.030)
    for s_ in(1,-1):
        for j,(x0,L,w) in enumerate(((.046,.44,.0150),(.058,.56,.0170),(.067,.64,.0180))):p=H+A(s_*x0,.092-.012*j,.072-.016*j);C=cr([p,H+A(s_*(.084+.006*j),.02,.070-.010*j),H+A(s_*(.096+.010*j),-.10,.066-.006*j),H+A(s_*(.106+.014*j),-.10-L*.38,.098),H+A(s_*(.090+.020*j),-.10-L*.72,.114),H+A(s_*(.110+.016*j),-.10-L,.098)],26);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,curtain(1.0,.0135,.022));P+=HH
    # ---- vương miện trăng khuyết
    at=facefn(f);c=at(np.array([0.]),np.array([.108]),.016)[0];P+=gem(c,A(0,.35,1),A(0,1,0),.0120,.0180,'gem','gold','drop',w='head')
    for s_ in(1,-1):
        L=[h.scalp(s_*az,el)[0]*1. for az,el in((6,54),(22,55),(42,54),(64,50),(86,44))];nn=[h.scalp(s_*az,el)[1] for az,el in((6,54),(22,55),(42,54),(64,50),(86,44))];P.append(tube(cr([p+d*.016 for p,d in zip(L,nn)],30),.0042,'gold',raw_=True,k=7,w='head'))
        for az,el,l in((14,55,.044),(30,55,.034),(48,53,.026)):p,d=h.scalp(s_*az,el);u=nrm(A(s_*.10,1,.10)+d*.25);P.append(spike([p+d*.014,p+d*.016+u*l*.45,p+d*.016+u*l],.0078,.0036,'blood',edge='gold',n=9,ref=d,w='head',prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
    # ---- vầng trăng khuyết huyết sau lưng, dải huyết bay quanh người
    W='@halo';a=np.linspace(-2.62,2.62,90)-math.pi/2;R=.47;C=np.stack([np.cos(a)*R,np.sin(a)*R,0*a],1);pr=lambda t:np.clip(np.sin(t*math.pi),0,1)**1.35*1.+.012;P.append(spike(C,.110,.016,'blood',edge='gold',n=90,ref=A(0,0,1),w=W,prof=pr) if 0 else tube(C,.036,'blood',raw_=True,k=12,flat=.55,taper=pr,w=W));C2=np.stack([np.cos(a)*(R+.052*pr(np.linspace(0,1,90))),np.sin(a)*(R+.052*pr(np.linspace(0,1,90))),0*a],1);P.append(tube(C2,.0050,'gold',raw_=True,k=6,taper=lambda t:.35+.65*np.sin(t*math.pi),w=W));C3=np.stack([np.cos(a)*(R-.052*pr(np.linspace(0,1,90))),np.sin(a)*(R-.052*pr(np.linspace(0,1,90))),0*a],1);P.append(tube(C3,.0042,'gold',raw_=True,k=6,taper=lambda t:.35+.65*np.sin(t*math.pi),w=W))
    for i in range(7):q=-math.pi/2+(i-3)*.40;p=A(math.cos(q)*(R+.060),math.sin(q)*(R+.060),0);l=.055+.030*math.cos((i-3)*.6);P.append(tube(np.array([p,p-A(0,.030,0)]),.0016,'gold',n=4,k=5,w=W));P+=gem(p-A(0,.030+l*.5,0),A(0,0,1),A(0,1,0),l*.30,l*.52,'gem','gold','drop',w=W)
    ND['halo']=dict(parent='chest',at=[0,cy+.24,-.24],anim='pulse',am=.025,sp=1.4)
    W='@orb';r=np.random.default_rng(9)
    for k in range(2):
        t=np.linspace(0,1,120);a=t*1.35*2*math.pi+k*math.pi;R=.50+.08*np.sin(t*7+k*2);C=np.stack([np.cos(a)*R,np.sin(a)*R,-.62+.66*t],1);P.append(tube(C,.0165,'blood',raw_=True,k=8,flat=.5,taper=lambda t:np.clip(np.sin(t*math.pi),0,1)**.7*(1+.25*np.sin(t*40))+.02,w=W))
        for i in range(12):j=int(r.uniform(6,114));P.append(ball(C[j]+r.uniform(-.045,.045,3),r.uniform(.006,.017),'blood',W,12))
    ND['orb']=dict(parent='root',at=[0,.92,0],rot=[-math.pi/2,0,0],anim='spin',sp=.75)
    P+=goblet('@weapon',(0,0,0),1.12);ND['weapon']=wnode('R',False);return P,M,ND
