from more import *
from ozrath import eye3,eyetex
SEX='M';LIGHT=('#fff6e2','#8fb0ff','#ffd070');META=dict(c1='#ffd76a',c2='#8fc4ff');BODY=dict(uni=1.075,shoulder=1.40,armT=1.34,chestx=1.23,curlR=24,curlL=24)
def wheel(r,wd,th,node,neyes,mat='metal',seed=0,both=True,ray=0,face=0):
    """vành bánh xe bản rộng gắn mắt: trục quay là z, mặt cong hướng ra ngoài"""
    P=[];n=64;hw=wd/2
    def band(R,out,m,o=0.):
        return lambda u,v:np.stack([np.sin(u*2*math.pi)*R,np.cos(u*2*math.pi)*R,(v-.5)*wd*(1.)+0*u],-1)
    # mặt ngoài, mặt trong, hai mép bo vàng
    P.append(plate(band(r+th,1,mat),mat,'gold',tw=wd*.13,ht=.004,th=.002,nu=n,nv=3,sides='tb',out=('c',0,0,0),w=node,name='rim'))
    q=plate(band(r,-1,mat),'dk2','gold',tw=wd*.10,ht=.002,th=.002,nu=n,nv=2,sides='tb',out=('c',0,0,0),w=node,name='rim');q.t=q.t[:,::-1];P.append(q)
    for z in(-hw,hw):P.append(xf(ringplate(r-.002,r+th+.004,0,.006,'gold','gold',n=n,tw=.004,w=node),None,(0,0,z)))
    # hoa văn chạy quanh vành
    for i in range(neyes*2):
        a=(i+.5)/(neyes*2)*2*math.pi;d=A(math.sin(a),math.cos(a),0);t=A(math.cos(a),-math.sin(a),0);c=d*(r+th+.004)
        for s_ in(1,-1):P.append(tube(np.array([c-t*.020+A(0,0,s_*hw*.55),c+d*.003+A(0,0,s_*hw*.20),c+t*.020+A(0,0,s_*hw*.55)]),.0026,'gold',n=6,k=5,w=node))
    for i in range(neyes):
        a=i/neyes*2*math.pi+seed;d=A(math.sin(a),math.cos(a),0);P+=eye3(d*(r+th+.004),d,A(0,0,1),wd*.36*1.25,wd*.24*1.25,node,lash=0)
        if ray and i%2==0:
            a2=a+math.pi/neyes;d2=A(math.sin(a2),math.cos(a2),0);P.append(spike([d2*(r+th),d2*(r+th+ray*.55),d2*(r+th+ray)],.020,.010,'gold',n=10,ref=A(0,0,1),w=node,prof=lambda t:np.interp(t,[0,.25,1],[.7,1,0])))
    if face:
        for i in range(face):
            a=(i+.5)/face*2*math.pi+seed;d=A(math.sin(a),math.cos(a),0)
            for s_ in(1,-1):P+=eye3(d*(r+th*.5)+A(0,0,s_*(hw+.004)),A(0,0,s_),d,th*.85,th*.55,node)
    return P
def build(b,D):
    f=Face(b,eyeh=.80,browang=.34,low=1.12,tilt=.0035,jaw=.0060,cheek=.0016,browth=1.35);SK='#e9c7a6';Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#ffc21a',iris2='#fff6c0',brow='#c9a25a',line='#2a1a0c',emit=2.0,lips='#b4705a',blush=.10,contour=.60,shadow='#8a6a4a',shad=.30,beard=.42)
    mats(M,b,D,SK,main='#e9b84e',mainm=1,mainr=.20,coat=.25,gold='#ffd98a',goldr=.15,suit='#e9c7a6',cloth='#f7f2e8',lining='#d9b25a',cape='#fbf8f0',gem='#5fb4ff',glow='#fff0b0',boot='#8a5a24',glove=SK,leather='#7a4c1e',dk2=dict(c='#6a4310',metal=1,rough=.32,coat=.2),plume=dict(c='#f8f3ea',rough=.55,sheen=.35),plume2=dict(c='#f0d9a0',rough=.5,sheen=.35),white=dict(c='#fbf8f0',rough=.55,sheen=.25),eyeball=dict(c='#ffffff',rough=.08,tex=eyetex2(D+'/eyeball.png','#2f7fe0','#ffe9a0'),coat=1,emit=.0,vcol=False),lid=dict(c='#ffe2a6',metal=1,rough=.16,coat=.3),laur=dict(c='#ffd88a',metal=.62,rough=.40,emit=.16,ec='#ffab3a'))
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#a07838','#e8cc90','#fffae8',streak=.26));bk=lambda p,t:A(0,0,-.40*(1-t)**2)
    P.append(muscles(nothigh(under(b,glove=False,extra=lambda y,x,z,k:'bodyskin'),b,.05,.05),b,.42,2))
    # ---- áo trắng vắt chéo: trước, sau, vai trái; ngực phải để trần
    hb=hy+.012;q,g=togapatch(b,[(120,sy-.040),(96,sy-.034),(66,sy+.020),(38,sy+.050),(12,cy+.050),(-16,cy-.022),(-46,wy+.050),(-80,wy+.004),(-114,wy-.016)],[(120,hb),(80,hb),(40,hb),(0,hb),(-40,hb),(-80,hb),(-114,hb)],(44,sy+.060),n=19,amp=.0135,seed=1,w=lambda v:_tw(v,b));P+=q
    q,g2=togapatch(b,[(116,sy-.040),(132,sy-.006),(154,sy+.046),(186,cy+.055),(216,cy-.030),(250,wy-.016)],[(116,hb),(145,hb),(180,hb),(215,hb),(250,hb)],(146,sy+.060),n=17,amp=.0125,seed=4,w=lambda v:_tw(v,b));P+=q
    def strap(u,v):
        a=T(lerp(26.,66.,u),sy+.048-.012*u,.020);c=T(lerp(160.,116.,u),sy+.046-.016*u,.020);k=(.074-.006*u)*np.sin(v*math.pi)**.7;q=a+(c-a)*v[...,None];q=q.copy();q[...,1]+=k+.0045*np.sin(u*26);q[...,0]+=.006*np.sin(v*math.pi)*u;return q
    P.append(plate(strap,'cloth',TRC.get('gold','gold'),tw=.0055,ht=.0014,th=.0024,gap=.003,gd=.0006,nu=22,nv=14,sides='l',out=A(0,1,0),back=True,backmat='lining',w=lambda v:_sw(v,b),name='strap'))
    pw={'chest':.45,'shL':.55};q,Sh=pauldron(b,[dict(r=(.128,.104,.116),el0=.50,el1=1.10,az=76,pt=.18,flare=.03,nv=7),dict(r=(.124,.112,.122),el0=.24,el1=.84,az=84,pt=.20,flare=.05,nv=8),dict(r=(.120,.120,.130),el0=-.06,el1=.60,az=90,pt=.24,flare=.07,up=.014,nv=10,tw=.009,fil=baroque(.5,.50,.40,asp=2.0),fr=.0024)],side='L',tilt=12,off=(-.016,.004,0));P+=q
    p=Sh(np.array([0.]),np.array([.30]),(.120,.120,.130))[0]+Sh.X*.010+Sh.Y*.012;P+=eye3(p,nrm(Sh.X*.75+Sh.Y*.75),A(0,0,1),.034,.022,pw)
    c=T(np.array([44.]),np.array([sy+.044]),.040)[0];n=nrm(A(.45,.35,1));P+=eye3(c,n,A(-.2,1,0),.036,.024,{'chest':.75,'shL':.25});P.append(ring3(.044,.0048,'gold',36,w={'chest':.75,'shL':.25},o=c-n*.004,M=align(n)@rotx(math.pi/2)));P.append(lathe([(0,-.010),(.040,-.008),(.043,-.002),(.030,.000)],'metal',30,o=c-n*.006,M=align(n)@rotx(0),w={'chest':.75,'shL':.25}))
    # ---- đai lưng vàng có mắt
    P+=belt(b,'metal','gold',gemm=None,h=.046,y=hy+.030,off=.030);c=T(np.array([0.]),np.array([hy+.030]),.044)[0];P+=eye3(c,A(0,0,1),A(0,1,0),.040,.026,'hips')
    for a in(-62,-34,34,62):c=T(np.array([float(a)]),np.array([hy+.030]),.042)[0];d=nrm(A(math.sin(a*D2),0,math.cos(a*D2)));P+=gem(c,d,A(0,1,0),.0085,.0125,'gem','gold','rhomb',w='hips')
    # ---- váy dài nhiều lớp mềm
    y=hy+.022
    P+=panel(b,96,264,y,.22,wid=1.10,tip=.05,flare=.13,back=.06,nf=4,amp=.018,seed=21,off=.018,nu=44,mat='white',lin='white',shape='round',full=1.5,lam=.080)
    P+=panel(b,-66,66,y,.25,wid=1.02,tip=.04,flare=.085,nf=3.4,amp=.016,seed=5,off=.018,nu=40,mat='white',lin='white',shape='round',full=1.5,lam=.078)
    for s_ in(1,-1):P+=panel(b,min(s_*52,s_*112),max(s_*52,s_*112),y+.003,.26,wid=1.06,tip=.06,flare=.14,nf=2.4,amp=.016,seed=7+s_,off=.034,nu=26,mat='cloth',lin='lining',shape='slant',side=s_,full=1.45,lam=.082)
    P+=panel(b,-58,30,y+.006,.56,wid=1.08,tip=.28,flare=.15,nf=2.4,amp=.016,seed=33,off=.032,nu=34,mat='cloth',lin='lining',shape='slant',side=-1,fil=baroque(.42,.52,.20,asp=.7),full=1.45,lam=.082)
    # vạt dài vắt qua vai trái buông sau lưng
    P+=panel(b,128,196,sy+.036,.34,wid=1.3,tip=.22,flare=.16,back=.20,nf=2.4,amp=.018,seed=12,off=.034,nu=28,mat='cloth',lin='lining',shape='slant',side=1,w=lambda v:_bk(v,Lv),full=1.45,lam=.085)
    # ---- tay trần, vòng bắp tay và bao cổ tay vàng có mắt; giày thánh
    for S in 'LR':
        P+=cuffs(b,S,'ua',((.56,.06),),'metal','gold',.010,gemm='gem');P+=arm(b,S,claw=0,spk=0,sp=.0,mat='metal',gemm=None,flare=.010,rere=False,elbow=False,glove='cloth');Fa=b.limbs['fa'+S];p=Fa(np.array([90.]),np.array([.42]),.021)[0];n=Fa(np.array([90.]),np.array([.42]),.06)[0]-p;P+=eye3(p,n,-Fa.x,.030,.019,{'el'+S:1.})
        P+=leg(b,S,mat='metal',knee=False,kspike=.0,heel=.020,point=.75,gemm='gem',flare=.012,thigh=False)
    P+=neckguard(b,'metal','gold',h=.018,off=.007,fl=.003,gemm='gem')
    # ---- tóc vàng trắng gợn sóng chải ngược, vòng nguyệt quế vàng nằm trên tóc
    h.obstacle([q for q in P if q.name in('gorget','pauldron','pauld0','pauld1','pauld2','strap')]);P.append(h.cap(L_));HH=flows(h,L_,[(17,.98,.92,66),(15,1.04,1.05,84),(11,1.05,1.15,102)],bk,L=.48,w=.0190,grav=.36,d0=lambda az,r_:A(math.sin(az*D2)*.42,.86-.18*r_,-.9),wave=.020,wf=2.1,boff=.030)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(84,42,.38),(96,30,.40),(110,14,.40),(124,0,.38),(140,-10,.36),(158,-16,.34),(100,50,.44),(118,36,.44),(136,22,.42),(156,8,.40),(176,2,.38)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.40,.05,-.7)),L,n=24,grav=.46,style=bk,off=.012+.006*(j>5),boff=.030,stiff=.5,wave=.020,wf=2.0,ph=j*1.3,stick=.9,sl=.3);HH+=h.clump(h.push(C,.012),.0205,2)
        for az,el,L,w,x in((62,50,.13,.0120,.090),(76,42,.17,.0120,.097)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.016,-.014,.014),H+A(s_*x,.034,.042),H+A(s_*(x+.012),-.030,.056),H+A(s_*(x-.004),-L*.62,.070),H+A(s_*(x+.016),-L*.86,.080),H+A(s_*(x+.006),-L,.074)],22);HH+=h.clump(h.push(C,.012),w,2)
    P+=HH;P+=laurel(h,13,(40,22),9,.066,.0205,'laur','laur','gem',hp=HH,lift=.002)
    # ---- sau lưng: con mắt khổng lồ và ba vành bánh xe
    C0=A(0,H[1]+.405,-.36);K=.70;W='@core';Q=[q for q in eye3(A(0,0,.02),A(0,0,1),A(0,1,0),.300,.190,W,trim='lid',lash=0)]
    Q.append(lathe([(0,-.17),(.10,-.155),(.17,-.10),(.200,-.02),(.205,.03),(.196,.06)],'metal',40,M=rotx(math.pi/2),o=A(0,0,.0),w=W))
    for s_ in(1,-1):
        for i,q in enumerate(np.linspace(-.86,.86,9)):
            p=A(q*.32,s_*.195*(1-abs(q)**1.8),.06);d=nrm(A(q*.9,s_*1.,.10));L=.125*(1-.45*abs(q))*(1. if i%2==0 else .62);Q.append(spike([p,p+d*L*.5,p+d*L],.0125,.008,'gold',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.25,1],[.55,1,0])))
    for s_ in(1,-1):Q+=gem(A(s_*.335,0,.045),A(0,0,1),A(1,0,0),.011,.019,'gem','gold','rhomb',w=W)
    P+=xf(Q,None,s=K);ND['core']=dict(parent='chest',at=C0.tolist(),anim='eye')
    P+=wheel(.330,.062,.028,'@wh0',10,seed=.1,face=5);P+=wheel(.455,.070,.034,'@wh1',12,seed=.0,face=6);P+=wheel(.610,.062,.048,'@wh2',14,seed=.05,ray=.10,face=14)
    ND['wh0']=dict(parent='chest',at=(C0+A(0,0,-.05)).tolist(),rot=[.34,.20,0],anim='wheel',a=2,sp=.62,i=1.05,wob=.10);ND['wh1']=dict(parent='chest',at=(C0+A(0,0,-.09)).tolist(),rot=[-.22,-.30,0],anim='wheel',a=2,sp=-.42,i=.65,wob=.08);ND['wh2']=dict(parent='chest',at=(C0+A(0,0,-.13)).tolist(),anim='wheel',a=2,sp=.22,i=0,wob=.03)
    # ---- hai đôi cánh có mắt
    B0=A(0,cy+.03,-.150)
    for j,(rz,sc,dy,z,ph) in enumerate(((20,.98,.06,-.05,0),(-30,.80,-.08,-.02,1))):
        for k in(1,-1):
            s_='L' if k>0 else 'R';n_=f'@w{j}{s_}';Q=birdwing(A(0,0,0),k,n_,sc,np_=10,ns=8,L=.92,seed=3+j,armor=True);C=Curve(np.array([(k*x*sc,y*sc,-z_*sc) for x,y,z_ in((.0,.0,.0),(.20,.30,.05),(.50,.50,.04),(.86,.46,-.02))],float))
            for t,sz in((.30,.036),(.55,.040),(.80,.030)):p=C(np.array([t]))[0]+A(k*.02,-.075*sc,.040);Q+=eye3(p,A(0,0,1),A(0,1,0),sz*1.15,sz*.75,n_)
            xf(Q,rotz(k*rz*D2));P+=Q;ND[n_[1:]]=dict(parent='chest',at=(B0+A(k*.07,dy,z)).tolist(),anim='wingn',side=k,i=ph,am=.08)
    return P,M,ND
def _sw(v,b):
    W=np.zeros((len(v),len(JN)));k=smooth(b.j['shL'][0]-.07,b.j['shL'][0]+.03,v[:,0])*.45;W[:,JN.index('chest')]=1-k;W[:,JN.index('shL')]=k;return W
def _bk(v,Lv):
    W=np.zeros((len(v),len(JN)));k=smooth(Lv['sh'],Lv['waist'],v[:,1]);W[:,JN.index('chest')]=1-k;W[:,JN.index('spine')]=k*.6;W[:,0]=k*.4;return W
def _tw(v,b):
    """vải thân: bớt trọng số cánh tay để giơ tay không kéo phồng áo"""
    W=b.near(v);j=[JN.index(q+S) for q in('sh','el','ha') for S in 'LR'];a=W[:,j].sum(1);W[:,j]*=.22;W[:,JN.index('chest')]+=a*.78;return W
