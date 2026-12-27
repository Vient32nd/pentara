from modern import *
from mirelle import prism
SEX='F';LIGHT=('#fff0d8','#3ad8c8','#ff9a4a');META=dict(c1='#ffb060',c2='#5ae0d0');BODY=dict(uni=1.02,shoulder=1.05,armT=1.05)
RX=rotx(math.pi/2)
def rivets(W,r,y,n,rb,M=None,o=(0,0,0),mat='gold'):return xf([ball((math.cos(i/n*2*math.pi)*r,y,math.sin(i/n*2*math.pi)*r),rb,mat,W,8) for i in range(n)],M,o)
def gauge(W,c,n,up,r):
    M=frm_(n,up);P=[lathe([(0,-.012),(r*.96,-.012),(r*1.06,-.004),(r*1.10,.010),(r*.98,.016),(r*.93,.008),(r*.90,.004)],'gold',34,w=W),lathe([(0,.0045),(r*.92,.0045)],'dial',34,w=W)]
    for i in range(9):a=(-130+i*32.5)*D2;d=A(math.sin(a),0,-math.cos(a));P.append(tube(np.array([d*r*.66+A(0,.006,0),d*r*.84+A(0,.006,0)]),r*.030,'iron' if i<7 else 'red',n=3,k=5,w=W))
    a=62*D2;d=A(math.sin(a),0,-math.cos(a));P.append(spike([-d*r*.22+A(0,.008,0),d*r*.2+A(0,.009,0),d*r*.76+A(0,.008,0)],r*.07,r*.03,'red',n=8,ref=A(0,1,0),w=W,prof=lambda t:np.interp(t,[0,.3,1],[1,.8,0])));P.append(ball((0,.009,0),r*.12,'gold',W,12));return xf(P,M,c)
def frm_(n,up):y=nrm(np.asarray(n,float));z=np.asarray(up,float);z=-nrm(z-(z@y)*y);return np.stack([np.cross(y,z),y,z],1)
def boiler(W):
    P=[lathe([(0,-.215),(.090,-.205),(.116,-.170),(.120,-.150),(.120,.110),(.112,.150),(.082,.190),(.040,.212),(0,.216)],'gold',46,w=W)]
    for y in(-.150,-.02,.110):P.append(ring3(.121,.0080,'iron',46,w=W,o=(0,y,0),M=RX,flat=1.6));P+=rivets(W,.130,y,16,.0052)
    P+=xf([lathe([(0,-.010),(.062,-.010),(.066,0),(.062,.016),(.050,.020)],'iron',34,w=W),lathe([(0,.010),(.050,.010)],'fire',30,w=W)],roty(math.pi)@RX,(0,-.085,-.122))
    for i in range(5):P.append(tube(np.array([[-.044,-.085+(i-2)*.018,-.139],[.044,-.085+(i-2)*.018,-.139]]),.0042,'iron',n=3,k=6,w=W))
    P+=gauge(W,(0,.055,-.122),(0,0,-1),(0,1,0),.036)
    for s_ in(1,-1):
        P.append(lathe([(0,-.150),(.030,-.145),(.044,-.120),(.044,.060),(.030,.090),(0,.096)],'copper',26,o=(s_*.158,-.03,-.01),w=W));[P.append(ring3(.045,.0045,'gold',26,w=W,o=(s_*.158,y,-.01),M=RX)) for y in(-.12,.0)]
        P.append(tube(cr([(s_*.158,.06,-.01),(s_*.158,.12,-.01),(s_*.120,.165,-.01),(s_*.085,.170,0)],14),.0115,'copper',raw_=True,k=8,w=W));P.append(tube(cr([(s_*.055,.185,-.02),(s_*.075,.250,-.040),(s_*.120,.330,-.075),(s_*.135,.430,-.095)],18),.026,'iron',raw_=True,k=14,w=W));e=A(s_*.135,.430,-.095);P.append(lathe([(.026,-.02),(.028,.01),(.044,.052),(.047,.058),(.040,.058),(.022,.012)],'gold',26,o=e,M=rotx(-.22)@rotz(-s_*.12),w=W));[P.append(ring3(.0285,.0046,'gold',22,w=W,o=p,M=rotx(math.pi/2-.4)@roty(0))) for p in(A(s_*.098,.290,-.060),)]
        P.append(tube(cr([(s_*.10,-.18,.03),(s_*.17,-.21,.06),(s_*.21,-.12,.10),(s_*.20,.02,.12)],16),.0098,'copper',raw_=True,k=8,w=W))
    P.append(tube(np.array([[0,.21,0],[0,.255,0]]),.012,'gold',n=4,k=10,w=W));P.append(ring3(.034,.0062,'red',26,w=W,o=(0,.258,0),M=RX));[P.append(tube(np.array([[0,.258,0],[math.cos(a)*.034,.258,math.sin(a)*.034]]),.0040,'red',n=3,k=5,w=W)) for a in np.arange(4)*math.pi/2];return P
def wrench(W):
    """cờ lê khổng lồ: hàm mở, tim bánh răng, ống hơi quấn cán"""
    P=grip(.34,.0170,'leather','gold',pommel=None);P.append(tube(np.array([[0,-.52,0],[0,.10,0],[0,.80,0]]),.0165,'iron',n=10,k=12,w=W))
    def head(x,y,z,c,r,sl,ang):
        ca,sa=math.cos(ang),math.sin(ang);X=(x*ca+(y-c)*sa);Y=(-x*sa+(y-c)*ca);d=np.sqrt(X*X+Y*Y)-r;sl_=np.maximum(np.abs(X)-sl,-Y-r*.10);d=smax(d,-sl_,.008);hexd=np.maximum(np.abs(X)*.866+np.abs(Y+r*.10)*.5,np.abs(Y+r*.10))-sl*1.12;d=smax(d,-hexd,.006);nk=np.maximum(np.abs(x)-.042,np.abs(y-(c-r*1.05))-.075);return smax(smin(d,nk,.03),np.abs(z)-.026,.010)
    P.append(sculpt(lambda x,y,z:head(x,y,z,.985,.150,.058,.26),(-.19,.76,-.045),(.19,1.17,.045),.0068,'stl',W,uvs=3.));P.append(sculpt(lambda x,y,z:head(x,-y,z,.585,.070,.028,-.3),(-.09,-.68,-.045),(.09,-.42,.045),.0060,'stl',W,uvs=3.))
    for z in(1,-1):
        q=gearp(.058,12,.012,.45,'gold',5,.18,w=W,o=(0,.800,z*.030));P+=q if isinstance(q,list) else [q];P+=gem(A(0,.800,z*.040),A(0,0,z),A(0,1,0),.017,.017,'glow','gold','oval',w=W);P.append(tube(cr([(-.036,.76,z*.026),(-.050,.86,z*.029),(-.100,.93,z*.029),(-.118,1.02,z*.028)],14),.0052,'gold',raw_=True,k=6,w=W));P.append(tube(cr([(.036,.76,z*.026),(.060,.85,z*.029),(.106,.90,z*.029),(.128,.97,z*.028)],14),.0052,'gold',raw_=True,k=6,w=W))
    t=np.linspace(0,1,70);a=t*5*2*math.pi;P.append(tube(np.stack([np.cos(a)*.0255,.20+.52*t,np.sin(a)*.0255],1),.0062,'copper',raw_=True,k=7,w=W))
    for y in(.18,.74,-.46):P.append(lathe([(.0165,-.016),(.028,-.012),(.030,0),(.028,.012),(.0165,.016)],'gold',24,o=(0,y,0),w=W))
    return P
def train(W):
    """đầu máy hơi nước: nồi hơi, ống khói loe, buồng lái, bánh đỏ, mũi gạt"""
    P=[];L=lambda pr,m,o,n=44,M=RX:P.append(lathe(pr,m,n,o=o,M=M,w=W));Y=.98
    L([(0,-.60),(.42,-.60),(.42,1.30),(0,1.30)],'loco',(0,Y,0));L([(.425,1.22),(.475,1.24),(.480,1.52),(.455,1.56),(0,1.56)],'iron',(0,Y,0));L([(0,1.545),(.36,1.56),(.33,1.60),(.16,1.65),(0,1.665)],'loco',(0,Y,0));L([(.355,1.555),(.385,1.565),(.385,1.585),(.350,1.590)],'gold',(0,Y,0))
    for z in(-.45,-.05,.35,.75,1.14):P.append(ring3(.428,.0135,'gold',56,w=W,o=(0,Y,z),flat=1.7))
    P+=xf(rivets(W,.462,0,22,.0125,None,(0,0,0),'gold'),RX,(0,Y,1.565));P.append(tube(np.array([[-.10,Y,1.66],[.10,Y,1.66]]),.017,'gold',n=3,k=8,w=W));P.append(ball((0,Y,1.675),.040,'gold',W,16))
    L([(.10,.36),(.115,.40),(.115,.72),(.150,.80),(.245,.98),(.260,1.02),(.235,1.03),(.215,1.02),(.10,.80)],'iron',(0,Y,1.30),34,np.eye(3));P.append(ring3(.250,.0170,'gold',38,w=W,o=(0,Y+1.005,1.30),M=RX));P.append(ring3(.118,.0140,'gold',30,w=W,o=(0,Y+.46,1.30),M=RX))
    L([(.15,.34),(.165,.42),(.165,.52),(.135,.60),(.06,.645),(0,.65)],'gold',(0,Y,.55),34,np.eye(3));L([(.09,.36),(.10,.44),(.10,.52),(.05,.57),(0,.575)],'gold',(0,Y,.0),28,np.eye(3));P.append(tube(np.array([[.0,Y+.42,.98],[.0,Y+.56,.98]]),.016,'iron',n=3,k=8,w=W));L([(0,.05),(.030,.045),(.050,0),(.070,-.075),(.060,-.075),(0,-.02)],'gold',(0,Y+.60,.98),24,np.eye(3))
    # đèn pha
    L([(0,-.10),(.10,-.10),(.120,-.02),(.128,.10),(.112,.10)],'gold',(0,Y+.60,1.50),34);L([(0,.085),(.112,.085)],'lamp',(0,Y+.60,1.50),30)
    # bệ, buồng lái, mái vòm
    bx=lambda w,h,d,m,o,b_=.03,rim=None:P.append(prism([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],d,b_,m,W,None,o,rim=rim))
    bx(1.10,.075,2.72,'iron',(0,.60,.12),.10,'gold');bx(.70,.22,2.4,'iron',(0,.48,.10))
    for s_ in(1,-1):bx(.035,1.10,.80,'loco',(s_*.50,1.15,-1.0),.06);P.append(prism([(-.24,-.17),(.24,-.17),(.24,.17),(-.24,.17)],.050,.10,'lamp',W,roty(math.pi/2),(s_*.505,1.40,-1.0),rim='gold'));P.append(tube(np.array([[s_*.50,.62,-.60],[s_*.50,1.72,-.60]]),.022,'gold',n=3,k=8,w=W));P.append(tube(np.array([[s_*.50,.62,-1.40],[s_*.50,1.72,-1.40]]),.022,'gold',n=3,k=8,w=W))
    bx(.98,1.10,.035,'loco',(0,1.15,-.62),.05);P.append(prism([(-.15,-.13),(.15,-.13),(.15,.13),(-.15,.13)],.05,.10,'lamp',W,None,(-.28,1.52,-.60),rim='gold'));P.append(prism([(-.15,-.13),(.15,-.13),(.15,.13),(-.15,.13)],.05,.10,'lamp',W,None,(.28,1.52,-.60),rim='gold'))
    P.append(plate(lambda u,v:np.stack([np.sin((u*2-1)*1.12)*.64,1.42+np.cos((u*2-1)*1.12)*.36,lerp(-1.52,-.46,v)],-1),'iron','gold',tw=.026,ht=.010,th=.030,nu=26,nv=8,out=A(0,1,0),back=True,backmat='iron',w=W,name='roof'))
    # bánh xe, thanh truyền
    def wheel(x,z,r,sp_=12):
        q=[ring3(r*.90,r*.085,'red',46,w=W),ring3(r,r*.060,'stl',46,w=W),lathe([(0,-.035),(r*.24,-.030),(r*.26,0),(r*.24,.030),(0,.035)],'gold',24,M=RX,w=W)]
        for i in range(sp_):a=i/sp_*2*math.pi;d=A(math.cos(a),math.sin(a),0);q.append(tube(np.array([d*r*.20,d*r*.88]),r*.042,'red',n=3,k=7,w=W))
        return xf(q,roty(math.pi/2),(x,r,z))
    for s_ in(1,-1):
        for z in(-.95,-.17,.61):P.extend(wheel(s_*.50,z,.350))
        P.extend(wheel(s_*.44,1.28,.190,8))
        P.append(tube(np.array([[s_*.575,.24,-.95],[s_*.575,.24,.61]]),.030,'stl',n=4,k=8,w=W,flat=.7));[P.append(ball((s_*.580,.24,z),.046,'gold',W,14)) for z in(-.95,-.17,.61)];P.append(tube(np.array([[s_*.605,.24,-.17],[s_*.605,.42,1.02]]),.026,'stl',n=4,k=8,w=W));L([(0,-.20),(.115,-.20),(.125,-.17),(.125,.17),(.115,.20),(0,.20)],'loco',(s_*.52,.44,1.16),26);P.append(ring3(.127,.0120,'gold',30,w=W,o=(s_*.52,.44,1.32)))
        P.append(tube(cr([(s_*.40,1.13,-.55),(s_*.435,1.14,.3),(s_*.445,1.13,1.10),(s_*.40,1.02,1.36)],24),.022,'copper',raw_=True,k=8,w=W));P.append(tube(np.array([[s_*.515,.74,-.55],[s_*.515,.74,1.40]]),.014,'gold',n=6,k=7,w=W));[P.append(tube(np.array([[s_*.515,.63,z],[s_*.515,.75,z]]),.010,'gold',n=3,k=6,w=W)) for z in(-.4,.0,.4,.8,1.2)]
    # mũi gạt đường ray
    bx(1.02,.14,.10,'red',(0,.52,1.60),.10,'gold')
    for i in range(11):x=(i-5)/5;P.append(tube(cr([(x*.48,.47,1.62),(x*.46*(1-.25*(1-abs(x))),.26,1.66+.20*(1-abs(x))),(x*.40,.060,1.70+.44*(1-abs(x)**1.2))],8),.022,'gold' if i%2 else 'red',raw_=True,k=8,w=W))
    P.append(tube(cr([(-.42,.065,1.72),(-.2,.060,1.96),(0,.058,2.15),(.2,.060,1.96),(.42,.065,1.72)],18),.026,'gold',raw_=True,k=8,w=W));return P
def tartan(out,N=512):
    y,x=np.mgrid[0:N,0:N]/N;im=np.ones((N,N,3),np.float32)*hexf('#17504e')
    for f_,o,wd,c,k in((4,.0,.16,'#0c2c30',.75),(4,.5,.05,'#c87a3a',.65),(4,.56,.02,'#ffe0a0',.55),(8,.25,.03,'#3aa89a',.45)):
        for q in(x,y):im=im+(hexf(c)-im)*(k*(np.abs(((q*f_+o)%1)-.5)<wd*.5)*(.62+.38*(((x+y)*N/3).astype(int)%2)))[...,None]
    cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def build(b,D):
    f=Face(b,ear=.0,eyeh=.94,browang=.12,tilt=.0045,low=1.08,smile=.34);SK='#f0c6a6';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={};R_=np.random.default_rng(6);FR=[(R_.uniform(-.050,.050),R_.uniform(.006,.040),R_.uniform(.0010,.0017)) for _ in range(34)]
    def paint(col,x,y,z,ax,fr,mix,mul):
        k=0*x
        for a,b_,r in FR:k=np.maximum(k,.42*smooth(1.3,.6,np.hypot(x-a,y-b_)/r))
        s=.62*smooth(1.1,.5,np.hypot((x-.046)/.014,(y-.010-.35*(x-.046))/.0065))*(.7+.3*np.sin(x*900));k=k*(z>0)*(np.abs(y-f.ey)>.012);col=col*(1-k[...,None])+np.array([.55,.25,.13])*k[...,None];s=s*(z>0);return col*(1-s[...,None])+np.array([.10,.08,.08])*s[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#1ec8b4',iris2='#c8fff0',brow='#8a3a18',line='#2a120c',emit=1.2,lips='#c8604a',shad=.3,shadow='#a05a3a',blush=.40,contour=.34,lipk=.7,fn=paint)
    mats(M,b,D,SK,main='#7a4a26',mainm=.4,mainr=.40,coat=.4,gold='#e0a040',goldr=.22,suit='#33261f',cloth='#f2ead8',lining='#7a3a1c',cape='#17504e',gem='#3ae0c8',glow='#ffb84a',boot='#3a2016',glove='#5a341c',leather='#6a3a1c',iron=dict(c='#2a2e34',metal=.95,rough=.36,noise=.08),stl=dict(c='#b4bcc8',metal=1,rough=.20,noise=.05),copper=dict(c='#d0703a',metal=1,rough=.22),red=dict(c='#b01c18',metal=.3,rough=.28,coat=.7),dial=dict(c='#fff6e2',rough=.35),fire=dict(c='#ff9a2a',rough=.4,emit=3.,ec='#ff6a12'),lens=dict(c='#2ad8c0',metal=.5,rough=.05,emit=.55,ec='#1ac8b0',coat=1),loco=dict(c='#123a3c',metal=.7,rough=.20,coat=.9),lamp=dict(c='#ffe8a8',rough=.3,emit=3.4,ec='#ffc04a'))
    M['tart']=pmat('tart','#ffffff',0,.66,tex=tartan(D+'/tart.png'),sheen=.35)
    P.append(under(b,glove=True,extra=lambda y,x,z,k:'bodyskin' if (y>cy+.050 and k in('chest','neck')) or (k=='elL') else None))
    q,sg_=shirt(b,'cloth',off=.008,seed=4,ybot=cy+.002,blouse=.0,low=.046);P+=q;q,yb,U=bodice(b,'leather','gold',mid='copper',top=.024,vneck=.016,gemm=None,waist=wy-.004);P+=q
    for S in 'LR':
        P.append(limbcloth(b,S,'ua',-.10,.94,.0170,'cloth',seed=3+(S=='L'),amp=.0050,nu=40,nv=26,taper=lambda v:.55+.65*smooth(0,.3,v)));a=np.linspace(0,360,40)
        for t,o in((.90,.0205),(.96,.0215)):P.append(tube(b.limbs['ua'+S](a,np.full(40,t),o),.0098,'cloth',raw_=True,k=7,w={'sh'+S:1.}))
        P+=leg(b,S,mat='leather',boot='boot',knee=True,thigh=False,kspike=0,heel=.036,point=.7,flare=.012,gemm=None)
        for t in(.30,.56,.80):P.append(tube(b.limbs['sn'+S](a,np.full(40,t),.0165),.0068,'boot',raw_=True,k=6,flat=.5,w={'kn'+S:1.}));p=b.limbs['sn'+S](np.array([90.]),np.array([t]),.022)[0];P.append(ring3(.0100,.0024,'gold',14,w={'kn'+S:1.},o=p))
        # dây đeo vai
        for a0,a1,yy in((22,28,wy+.050),(158,152,wy+.050)):
            C=np.array([T(np.array([(1 if S=='L' else -1)*lerp(a0,a1,t)]),np.array([lerp(yy,sy+.030,t)]),.020)[0] for t in np.linspace(0,1,18)]);P.append(tube(C,.0125,'leather',raw_=True,k=7,flat=.30,w='chest'))
    # ---- tay phải máy đồng: vỏ đinh tán, pít tông, bánh răng khuỷu; tay trái găng da
    F=b.limbs['faR'];w={'elR':1.}
    for t0,t1,o0,o1,m_ in((.00,.30,.030,.040,'gold'),(.33,.62,.038,.034,'copper'),(.65,.93,.032,.040,'gold')):P.append(plate(lambda u,v,t0=t0,t1=t1,o0=o0,o1=o1:F(u*359.99,lerp(t0,t1,v),lerp(o0,o1,v)+.006*np.sin(v*math.pi)),m_,'iron',tw=.010,ht=.0035,th=.006,nu=40,nv=6,sides='tb',out=('c',*(F(np.array([0.]),np.array([(t0+t1)/2]),0)[0]*.5+F(np.array([180.]),np.array([(t0+t1)/2]),0)[0]*.5)),back=True,backmat='dark',w=w,name='mech'))
    for t in(.03,.27,.68,.90):P+=[ball(F(np.array([i*30.]),np.array([t]),.047)[0],.0058,'iron',w,8) for i in range(12)]
    for a_ in(60,120,240,300):p0,p1,p2=[F(np.array([a_*1.]),np.array([t]),o)[0] for t,o in((.02,.062),(.46,.066),(.94,.054))];P.append(tube(np.array([p0,p1]),.0150,'iron',n=4,k=10,w=w));P.append(tube(np.array([p1,p2]),.0085,'stl',n=4,k=9,w=w));P+=[ball(p0,.0170,'gold',w,12),ball(p2,.0125,'gold',w,12)]
    e=b.j['elR'];ex=nrm(F(np.array([90.]),np.array([.0]),.1)[0]-F(np.array([90.]),np.array([.0]),0)[0]);q=gearp(.060,14,.018,.45,'gold',6,.18,w=w,o=(0,0,0));q=q if isinstance(q,list) else [q];P+=xf(q,frm_(ex,A(0,1,0))@RX.T,F(np.array([90.]),np.array([.0]),.052)[0]);P+=gauge(w,F(np.array([90.]),np.array([.48]),.070)[0],nrm(F(np.array([90.]),np.array([.48]),.1)[0]-F(np.array([90.]),np.array([.48]),0)[0]),F.x if hasattr(F,'x') else A(0,1,0),.028)
    P+=arm(b,'R',claw=0,spk=0,mat='gold',gemm=None,flare=.004,rere=False,elbow=False,cuff=False);P+=arm(b,'L',claw=0,spk=0,mat='leather',gemm=None,flare=.014,rere=False,elbow=False)
    # ---- đai đồ nghề, túi, váy len ca rô vạt sau
    y=hy+.040;P+=belt(b,'leather','gold',gemm=None,h=.046,y=y,off=.016);P+=belt(b,'boot','gold',gemm=None,h=.026,y=y-.042,off=.030);c=T(np.array([0.]),np.array([y]),.030)[0];q=gearp(.036,12,.010,.5,'gold',0,.2,w='hips',o=c);P+=q if isinstance(q,list) else [q];P+=gem(c+A(0,0,.006),A(0,0,1),A(0,1,0),.013,.013,'gem','gold','oval',w='hips')
    for a0,a1,y1,o,sd in((100,260,.34,.018,6),(-172,-52,.46,.022,3),(52,172,.46,.022,4)):P+=panel(b,a0,a1,y-.004,y1,wid=1.10,tip=.05,flare=.34,nf=3.4,amp=.018,seed=sd,off=o,nu=40,mat='tart',lin='lining',tw=.008,full=1.5,lam=.080,back=.12 if a0>99 and a1>200 else 0,shape='round')
    for a_ in(-50,-76,54,80):
        p=T(np.array([a_*1.]),np.array([y-.050]),.044)[0];n=nrm(p*A(1,0,1));Mx=np.stack([nrm(np.cross(A(0,1,0),n)),A(0,1,0),n],1);P.append(sculpt(lambda x,y,z:rbox(x,y,z,(.030,.036,.020),.012),(-.044,-.050,-.034),(.044,.050,.034),.0068,'leather','hips',p,Mx));P.append(xf([plate(lambda u,v:np.stack([(u*2-1)*.032,.034-.044*v,.0225+.002*np.sin(u*math.pi)],-1),'boot','gold',tw=.004,ht=.0012,th=.004,nu=8,nv=6,out=A(0,0,1),back=True,backmat='boot',w='hips')],Mx,p)[0]);P.append(ball(p+n*.026-A(0,.010,0),.0056,'gold','hips',10))
    p=T(np.array([102.]),np.array([y-.020]),.046)[0];P.append(tube(np.array([p+A(0,.03,0),p-A(0,.17,-.01)]),.0085,'stl',n=5,k=8,w='hips'));P.append(tube(np.array([p-A(0,.05,0),p-A(0,.17,-.01)]),.0125,'red',n=5,k=9,w='hips'))
    # ---- khăn quàng ngắn, tóc đồng cắt ngang, kính hàn đẩy lên trán
    P+=[tube(T(np.linspace(-180,180,60),np.full(60,Lv['neck']-.004+0*i)+.010*np.cos(np.linspace(-180,180,60)*D2)*-1+.012*i,.018+.004*(1-i)),.0130,'red',raw_=True,k=9,flat=.75,w='neck' if i else 'chest') for i in(0,1)];c=T(np.array([8.]),np.array([Lv['neck']-.020]),.030)[0];P.append(ball(c,.016,'red','chest',14));[P.append(tube(cr([c,c+A(s_*.016,-.040,.014),c+A(s_*.026,-.095,.010)],12),.0175,'red',raw_=True,k=7,flat=.25,taper=lambda t:np.interp(t,[0,.3,1],[.5,.9,1.25]),w='chest')) for s_ in(1,-1)]
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#5a1c08','#c8561a','#ffb870',streak=.28));P.append(h.cap(L_));bk=lambda p,t:A(0,0,-.10*(1-t)**2);HH=flows(h,L_,[(19,1.,.95,72),(17,1.05,1.1,88),(13,1.05,1.15,106)],bk,L=.235,w=.0190,grav=.62,d0=lambda az,r:A(math.sin(az*D2)*.75,.45-.3*r,-.45),wave=.014,wf=1.6,boff=.024)
    for s_ in(1,-1):
        for az,el,L,w in((56,50,.170,.0150),(68,46,.205,.0160),(80,42,.215,.0160),(90,36,.215,.0150)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.014,-.01,.012),H+A(s_*.090,.03,.046-.0005*(az-56)),H+A(s_*.100,-.05,.054-.0008*(az-56)),H+A(s_*.080,-L+.03,.066-.001*(az-56)),H+A(s_*.062,-L-.005,.078-.001*(az-56))],20);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,[(-40,-.060,-.088,.0,.013),(-26,-.042,-.068,.034,.0135),(-13,-.022,-.046,.052,.0130),(0,-.004,-.024,.062,.0120),(12,.018,.006,.064,.0125),(24,.036,.034,.050,.0135),(38,.056,.072,.016,.0135),(50,.070,.092,-.020,.0125)]);P+=HH
    for s_ in(1,-1):
        c=H+A(s_*.040,.118,.094);n=nrm(A(s_*.34,.62,1));Mx=frm_(n,A(0,1,0));P+=xf([lathe([(.024,-.016),(.036,-.012),(.0385,.004),(.0360,.020),(.0300,.022),(.0285,.012)],'gold',32,w='head',trimrows=(3,)),lathe([(0,.0135),(.0290,.0120)],'lens',28,w='head')],Mx,c);P+=[xf([ball((math.cos(i*math.pi/3)*.0375,.006,math.sin(i*math.pi/3)*.0375),.0042,'iron','head',8)],Mx,c)[0] for i in range(6)]
    P.append(tube(cr([H+A(-.010,.126,.108),H+A(0,.130,.110),H+A(.010,.126,.108)],6),.0070,'gold',raw_=True,k=7,w='head'));P.append(tube(np.array([h.scalp(q,46-14*(1-math.cos((abs(q)-40)*D2)))[0]+h.scalp(q,46-14*(1-math.cos((abs(q)-40)*D2)))[1]*.020 for q in np.concatenate([np.linspace(38,180,30),np.linspace(-180,-38,30)])]),.0125,'leather',raw_=True,k=8,flat=.40,w='head'))
    # ---- nồi hơi đeo lưng, cờ lê khổng lồ, đầu tàu (ẩn, dùng cho chiêu cuối)
    P+=boiler('@pack');ND['pack']=dict(parent='chest',at=[0,cy-.010,-.250],anim='pulse',am=.010,sp=7.)
    P+=wrench('@weapon');ND['weapon']=wnode('R',True);P+=train('@train');ND['train']=dict(parent='root',at=[0,0,0],hide=1);return P,M,ND
