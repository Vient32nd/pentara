from modern import *
from nezha import flamep
SEX='M';LIGHT=('#fff0dc','#ff7a1a','#6a8aff');META=dict(c1='#ff8a1a',c2='#8affb0',hh=1.95);BODY=dict(uni=1.13,shoulder=1.52,armT=1.34,chestx=1.28,curlR=64,curlL=58)
def pumpkin(W,o,s=1.,M=None):
    """đèn bí ngô: múi khía sâu, mắt mũi miệng khoét, lõi lửa bên trong"""
    def outer(x,y,z):
        a=np.arctan2(x,z);r=np.sqrt(x*x+z*z);rb=1-.085*np.abs(np.cos(a*5))**.55*0+.075*(np.abs(np.sin(a*5))**.6-.5);dim=.030*np.exp(-(r/.030)**2);return E_(x/rb,(y+dim*np.sign(y)*1.)/1.,z/rb,(0,0,0),(.132,.104,.132))
    def eyeh(x,y,z,k):
        # mắt tam giác xếch
        u=x*k-.046;v=y-.022;return np.maximum.reduce([-(v+.022+u*.10),v-.020-u*.62,u-.034+v*.35,-(u+.030)-v*.10*0])
    def mouth(x,y,z):
        u=np.abs(x);c=-.040+.95*(u/.10)**2*.052;t=.0135*np.cos(np.clip(u/.088,0,1)*math.pi/2)**.6+.004*np.sign(np.sin(u*170));return np.maximum(np.abs(y-c)-t,u-.088)
    def fn(x,y,z):
        s_=outer(x,y,z);inn=outer(x*1.16,y*1.18,z*1.16);sh=smax(s_,-inn*.86,.004);cut_=np.minimum.reduce([eyeh(x,y,z,1),eyeh(x,y,z,-1),mouth(x,y,z),np.maximum.reduce([-(y+.012),y-.012-(.012-np.abs(x))*1.,np.abs(x)-.013])]);cut_=np.maximum(cut_,-z+.02);return smax(sh,-cut_,.003)
    P=[sculpt(fn,(-.16,-.125,-.16),(.16,.125,.16),.0055,'pump',W,uvs=2.,tone=lambda v:np.clip(.62+.42*np.abs(np.sin(np.arctan2(v[:,0],v[:,2])*5))**.6+.8*(v[:,1]),.35,1.15)),ball((0,-.004,0),.086,'core',W,22)]
    P.append(tube(cr([(0,.085,0),(.004,.118,-.004),(.020,.146,-.012),(.046,.158,-.010)],14),.0165,'stem',raw_=True,k=7,taper=lambda t:np.interp(t,[0,.3,1],[1.5,.9,.8]),w=W))
    for i in range(3):a=i*2.1+.4;P.append(tube(cr([(0,.096,0),(math.sin(a)*.05,.112,math.cos(a)*.05),(math.sin(a+.5)*.10,.088,math.cos(a+.5)*.10),(math.sin(a+.9)*.135,.040,math.cos(a+.9)*.135),(math.sin(a+1.1)*.120,.052,math.cos(a+1.1)*.155)],22),.0036,'stem',raw_=True,k=5,taper=lambda t:1-.6*t,w=W))
    return xf(P,(np.eye(3) if M is None else M)*s,o)
def horse(W):
    """chiến mã ma đang phi: da đen nứt lửa, bờm và đuôi bằng lửa, mặt nạ thép"""
    Lg=[[(.14,1.06,.42),(.155,.82,.86),(.15,.56,1.20),(.15,.47,1.32)],[(-.14,1.06,.42),(-.16,.74,.72),(-.155,.60,.36),(-.15,.62,.24)],[(.15,1.08,-.68),(.18,.84,-.62),(.165,.62,-1.10),(.16,.28,-1.36),(.16,.20,-1.46)],[(-.15,1.08,-.68),(-.18,.80,-.42),(-.165,.52,-.78),(-.16,.18,-.70),(-.16,.09,-.60)]]
    Rf=[.115,.066,.040,.046];Rb=[.150,.110,.056,.040,.048]
    def fn(x,y,z):
        a=np.abs(x);s=E_(x,y,z,(0,1.16,-.16),(.255,.285,.62));s=smin(s,E_(x,y,z,(0,1.17,.34),(.225,.300,.28)),.10);s=smin(s,E_(a,y,z,(.085,1.20,-.62),(.175,.255,.32)),.09);s=smin(s,E_(a,y,z,(.10,1.02,.52),(.105,.150,.13)),.06)
        s=smin(s,Cp(x*1.18,y,z,(0,1.30,.46),(0,1.60,.74),.205,.150),.10);s=smin(s,Cp(x*1.18,y,z,(0,1.60,.74),(0,1.90,.92),.150,.105),.06);s=smin(s,Cp(x*1.12,y,z,(0,1.93,.98),(0,1.68,1.30),.108,.066),.05);s=smin(s,E_(a,y,z,(.030,1.80,1.02),(.060,.105,.105)),.04);s=smin(s,E_(x,y,z,(0,1.625,1.345),(.062,.060,.070)),.03);s=smax(s,-E_(a,y,z,(.036,1.640,1.402),(.014,.018,.018)),.010);s=smax(s,-Cp(a,y,z,(0,1.585,1.385),(.050,1.640,1.270),.0095,.0060),.008)
        for k,L in enumerate(Lg):
            R=Rf if k<2 else Rb
            for i in range(len(L)-1):s=smin(s,Cp(x,y,z,L[i],L[i+1],R[i],R[i+1]),.045 if i==0 else .022)
        return s
    P=[sculpt(fn,(-.36,.02,-1.60),(.36,2.10,1.52),.0230,'mare',W,uvs=.8,tone=lambda v:.50+.45*smooth(.6,1.6,v[:,1]))]
    for k,L in enumerate(Lg):
        e=A(*L[-1]);d=nrm(e-A(*L[-2]));P.append(spike([e-d*.035,e+d*.03,e+d*.080],.062,.056,'iron',n=8,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.8,1],[.72,1.05,1.])));n1=nrm(np.cross(d,A(1,0,0)));
        for i in range(7):a=i/7*2*math.pi;o=A(1,0,0)*math.cos(a)+n1*math.sin(a);P+=flamep(e-d*.02+o*.040,nrm(-d*.8+o*.35+A(0,0,-.55)),.17+.03*math.sin(i*2.),.040,W,ref=o)
    for k in(1,-1):
        P.append(ball((k*.078,1.858,1.075),.0185,'core',W,14));P.append(spike([(k*.040,1.985,.945),(k*.060,2.060,.955),(k*.062,2.150,.985)],.038,.020,'mare',edge='gold',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.35,1],[.8,1,0])))
        P.append(tube(cr([(k*.066,1.665,1.300),(k*.100,1.60,1.12),(k*.150,1.50,.80),(k*.140,1.55,.40)],22),.0085,'gold',raw_=True,k=6,w=W))
    P.append(plate(lambda u,v:np.stack([(u*2-1)*lerp(.074,.044,v)*(1-.30*np.abs(v-.0)*0),lerp(1.985,1.700,v)+.020*(1-(u*2-1)**2),lerp(1.045,1.372,v)+.048*(1-(u*2-1)**2)**.6-.010],-1),'metal','gold',tw=.010,ht=.004,th=.012,nu=12,nv=16,out=A(0,.75,.70),back=True,backmat='dark',w=W,name='chamfron'));P.append(spike(cr([(0,1.925,1.150),(0,2.030,1.225),(0,2.185,1.270)],10),.030,.030,'gold',edge='gold',n=12,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.2,1],[1,.8,0])))
    for i in range(5):
        t=i/4;P.append(plate(lambda u,v,t=t:np.stack([np.sin((u*2-1)*1.05)*lerp(.225,.150,t),lerp(1.44,1.86,t)+.050-.075*v-.055*(u*2-1)**2,lerp(.42,.80,t)-.045+.050*v+(np.cos((u*2-1)*1.05)-1)*.05],-1),'metal','gold',tw=.010,ht=.004,th=.010,nu=18,nv=5,out=A(0,.7,-.6),back=True,backmat='dark',w=W,name='crinet'))
    C=cr([(0,2.03,.95),(0,1.92,.78),(0,1.72,.56),(0,1.50,.34)],18);r=np.random.default_rng(8)
    for i in range(18):
        for s_ in(1,-1):P+=flamep(C[i]+A(s_*.018,-.01,0),nrm(A(s_*r.uniform(.10,.45),.70,-.85)),r.uniform(.24,.42),.060,W,ref=A(1,0,.2))
    for i in range(15):P+=flamep(A(r.uniform(-.05,.05),1.30+r.uniform(-.03,.05),-.93),nrm(A(r.uniform(-.30,.30),r.uniform(-.25,.35),-1)),r.uniform(.40,.78),.085,W,ref=A(1,0,.1))
    P+=[plate(lambda u,v:np.stack([np.sin((u*2-1)*1.75)*.285,1.16+np.cos((u*2-1)*1.75)*.315,lerp(-.52,.10,v)],-1),'moss','gold',tw=.014,ht=.004,th=.010,nu=30,nv=8,out=('c',0,1.16,0) if 0 else A(0,1,0),back=True,backmat='moss',w=W,name='saddle')];return P
def bigpump(W,top):
    """nửa trên và nửa dưới bí ngô khổng lồ, đường cắt là hàm răng cưa"""
    def line(x,z):
        a=np.arctan2(x,z);u=a/(2*math.pi)*22;t=np.abs((u%1)*2-1);return -.020+.030*np.sin(a/2)**2*1.2+(t-.5)*.040*np.clip(1.35-np.abs(a)/2.2,.25,1)
    def fn(x,y,z):
        a=np.arctan2(x,z);r=np.sqrt(x*x+z*z);rb=1+.075*(np.abs(np.sin(a*5))**.6-.5);dim=.030*np.exp(-(r/.030)**2);o=E_(x/rb,y+dim*np.sign(y),z/rb,(0,0,0),(.132,.104,.132));i=E_(x*1.16,y*1.18,z*1.16,(0,0,0),(.132,.104,.132));s=smax(o,-i*.86,.004);l=line(x,z)
        if top:
            for k in(1,-1):u=x*k-.046;v=y-.034;s=smax(s,-np.maximum.reduce([-(v+.020+u*.12),v-.018-u*.62,u-.034+v*.35,-(u+.030),-z+.02]),.003)
            return smax(s,l-y+.0015,.002)
        return smax(s,y-l+.0015,.002)
    P=[sculpt(fn,(-.16,-.125,-.16),(.16,.125,.16),.0036,'pump',W,uvs=2.,tone=lambda v:np.clip(.62+.42*np.abs(np.sin(np.arctan2(v[:,0],v[:,2])*5))**.6+.8*(v[:,1]),.35,1.15))]
    if top:P.append(tube(cr([(0,.085,0),(.004,.118,-.004),(.020,.146,-.012),(.046,.158,-.010)],14),.0165,'stem',raw_=True,k=7,taper=lambda t:np.interp(t,[0,.3,1],[1.5,.9,.8]),w=W))
    return P
def mosstex(out,N=768,c0='#0c120c',c1='#24301c',c2='#5a6a38'):
    r=np.random.default_rng(6);n=np.zeros((N,N),np.float32)
    for q,a in((6,1.),(14,.8),(40,.5),(110,.3)):n+=cv2.resize(r.normal(size=(q,q)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)*a
    w=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),sigmaX=.7,sigmaY=7);t=np.clip(.40+.22*n/n.std()+.45*w/w.std()*.3,0,1)[...,None];A0,A1,A2=hexf(c0),hexf(c1),hexf(c2);im=np.where(t<.5,A0+(A1-A0)*t*2,A1+(A2-A1)*(t*2-1));cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def build(b,D):
    f=Face(b,eyeh=.7);Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={};P=[];M={}
    mats(M,b,D,'#2a2a2a',main='#2c3038',mainm=.95,mainr=.28,coat=.5,gold='#d8954a',goldr=.24,suit='#0f1014',cloth='#24301c',lining='#c8541a',cape='#141a12',gem='#ff8a1a',glow='#ffa02a',boot='#16181c',glove='#14161a',leather='#2a1c12',iron=dict(c='#1c2026',metal=.95,rough=.36,noise=.10),stl=dict(c='#a8b0bc',metal=1,rough=.20,noise=.06),pump=dict(c='#f0761a',rough=.30,coat=.7),core=dict(c='#ffd86a',rough=.4,emit=4.6,ec='#ff9a1a'),stem=dict(c='#4a5a22',rough=.6),fire1=dict(c='#ff7a14',rough=.4,emit=1.6,ec='#ff5a08'),fire2=dict(c='#ffe08a',rough=.4,emit=2.4,ec='#ffc040'),mare=dict(c='#14100e',rough=.32,metal=.25,coat=.5),bone=dict(c='#d8ccb0',rough=.5,coat=.3))
    M['moss']=pmat('moss','#ffffff',0,.72,tex=mosstex(D+'/moss.png'),sheen=.3)
    p=under(b,glove=True,extra=lambda y,x,z,k:'suit');c=p.v[p.t].mean(1);kp=c[:,1]<Lv['neck']-.012;p.t=p.t[kp];p.m=np.asarray(p.m)[kp];P.append(nothigh(p,b,.05,.05))
    # ---- giáp ngực nứt than, cổ giáp cao rỗng, lửa trào lên thay đầu
    P+=chest(b,mat='metal',trim='gold',off=.016,style='pec',ribs=4,ribm='bone',ab=3,abmat='iron',gemm='gem',gshape='rhomb',gsize=(.022,.038))
    ny=Lv['neck'];nz=float(T(np.array([0.]),np.array([ny-.02]),0)[0][2]+T(np.array([180.]),np.array([ny-.02]),0)[0][2])/2
    for i,(r0,r1,h0,h1,m_) in enumerate(((.098,.122,-.050,.018,'metal'),(.084,.108,-.010,.060,'iron'))):P.append(plate(lambda u,v,r0=r0,r1=r1,h0=h0,h1=h1:np.stack([np.sin(u*2*math.pi)*lerp(r1,r0,v)*1.02,lerp(h1,h0,v)-.026*np.cos(u*2*math.pi)*(1-v)+.012*np.abs(np.sin(u*math.pi*6))*(1-v),np.cos(u*2*math.pi)*lerp(r1,r0,v)],-1)+A(0,ny,nz),m_,'gold',tw=.008,ht=.003,th=.006,nu=56,nv=8,out=('c',0,ny,nz),back=True,backmat='dark',w='chest',name='gorget2'))
    P.append(lathe([(0,.0),(.080,-.004),(.086,-.030)],'core',28,o=(0,ny-.004,nz),w='neck'));r=np.random.default_rng(4)
    for i in range(20):
        a=i/20*2*math.pi+r.uniform(-.1,.1);R=.060*r.uniform(.4,1.);p=A(math.sin(a)*R,ny-.01,nz+math.cos(a)*R);d=nrm(A(math.sin(a)*.20,1,math.cos(a)*.20-.10));q=flamep(p,d,r.uniform(.12,.26)*(1.25-R/.06*.5),.034,'neck',ref=A(math.cos(a),0,-math.sin(a)));P+=q
        for z in q:z.sway=np.clip((z.v[:,1]-ny)/.26,0,1)*.8
    # ---- giáp vai gai, tay, chân
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.4,'sh'+S:.6};q,Sh=pauldron(b,[dict(r=(.130,.110,.122),el0=.50,el1=1.06,az=76,pt=.26,flare=.05,nv=7,mat='iron'),dict(r=(.130,.116,.128),el0=.20,el1=.80,az=84,pt=.28,flare=.06,nv=8,mat='metal'),dict(r=(.126,.124,.134),el0=-.12,el1=.52,az=90,pt=.34,flare=.10,up=.030,nv=10,tw=.010,fil=baroque(.5,.50,.40,asp=2.0),fr=.0026)],side=S,tilt=12,off=(.004,.008,0));P+=q
        for az,L in((-52,.10),(-26,.15),(0,.20),(26,.15),(52,.10)):p=Sh(np.array([az*1.]),np.array([.62]),(.130,.116,.128))[0]+Sh.Y*.010;d=nrm(Sh.X*.62+Sh.Y*1.+Sh.Z*math.sin(az*D2)*.7);P.append(spike(cr([p-d*.012,p+d*L*.45+Sh.X*.006,p+d*L+Sh.X*-.020],10),.0190,.0130,'metal',edge='gold',n=10,ref=Sh.Z,w=w,prof=lambda t:np.interp(t,[0,.2,1],[1,.86,0])))
        P+=arm(b,S,claw=.030,spk=3,sp=.055,mat='metal',gemm='gem',flare=.022,rere=True);P+=leg(b,S,mat='metal',knee=True,thigh=True,kspike=.045,heel=.020,point=1.,flare=.018,gemm='gem')
    # ---- đai đầu lâu bí ngô nhỏ, tà áo và áo choàng rách màu rêu
    y=hy+.036;P+=belt(b,'leather','gold',gemm=None,h=.052,y=y,off=.022);P+=pumpkin('hips',T(np.array([0.]),np.array([y+.002]),.044)[0],.40)
    for a0,a1,y1,o,sd,m_ in((108,252,.06,.022,6,'moss'),(-124,-26,.12,.026,3,'moss'),(26,124,.12,.026,4,'moss'),(-26,26,.26,.034,8,'cape')):P+=tatter(b,a0,a1,y-.012,y1,mat=m_,lin='lining',trim='gold',seed=sd,off=o,flare=.24,nu=36,nf=2.6,full=1.45,wid=1.14,amp=.020,tip=.24,back=.12 if a0>100 else 0,tw=.003)
    for s_ in(1,-1):P+=tasset(b,s_*52,y-.004,L=.22,wd=20,off=.044,flare=.26,gemm='gem');P+=tasset(b,s_*88,y-.004,L=.19,wd=18,off=.044,flare=.28)
    m,_=mantle(b,L=.17,n=8,tip=.11,mat='moss',lin='lining',off=.044,flare=.05,a0=70,tw=.004);P+=m;cp,_=cape(b,a0=96,y0=sy+.0,y1=.03,tip=.26,n=8,flare=.36,nf=6,amp=.028,shape='bat',off=.060,tw=.004,mat='moss',trim='gold');P+=cp
    # ---- đèn bí ngô chính là cái đầu, xách ở tay trái
    W='@lamp';P+=pumpkin(W,(0,-.40,0),1.18);P+=chainon(np.array([[0,.02-.046*i,0] for i in range(6)],float),.024,.0042,.016,'iron',w=W);P.append(ring3(.050,.0050,'iron',28,w=W,o=(0,-.262,0)))
    for i in range(7):a=i/7*2*math.pi;P+=flamep(A(math.sin(a)*.045,-.285,math.cos(a)*.045),A(math.sin(a)*.25,1,math.cos(a)*.25),.085,.020,W,ref=A(math.cos(a),0,-math.sin(a)))
    ND['lamp']=wnode('L',False,anim='pend',am=.10,sp=1.6)
    # ---- đao đồ tể: bản rộng, sống gai, lưỡi cháy
    W='@weapon';P+=grip(.34,.0185,'leather','gold',pommel='gem');P.append(plate(lambda u,v:np.stack([lerp(np.interp(v,[0,.06,.5,.86,1],[-.030,-.050,-.052,-.050,-.020]),np.interp(v,[0,.05,.20,.55,.80,.94,1],[.050,.074,.092,.112,.128,.100,-.010]),u),lerp(.19,1.10,v),.013*np.sin(np.clip(u,0,1)*math.pi)**.7*(1-.5*u)+.001],-1),'stl','gold',tw=.0065,ht=.002,th=.010,nu=16,nv=36,out=A(0,0,1),back=True,backmat='stl',w=W,name='cleaver'))
    P.append(tube(cr([(.052,.20,0),(.092,.36,0),(.112,.68,0),(.128,.92,0),(.100,1.045,0),(-.006,1.10,0)],40),.0085,'glow',raw_=True,k=6,flat=.5,w=W))
    for i in range(6):yy=.30+.13*i;P.append(spike([[-.046,yy,0],[-.085,yy+.030,0],[-.130,yy+.082,0]],.030,.012,'metal',edge='gold',n=10,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.25,1],[.9,.8,0])))
    for s_ in(1,-1):
        for i in range(3):P.append(tube(cr([(-.02+.02*i,.30+.24*i,s_*.0155),(.010+.020*i,.36+.24*i,s_*.0160),(-.012+.022*i,.42+.24*i,s_*.0155),(.030+.02*i,.50+.24*i,s_*.0150)],12),.0034,'glow',raw_=True,k=5,w=W))
    P.append(spike(cr([(-.070,.17,0),(0,.19,0),(.090,.17,0)],12),.024,.020,'metal',edge='gold',n=12,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.5,1],[.3,1,.3])));P+=gem(A(.005,.19,.022),A(0,0,1),A(0,1,0),.016,.018,'gem','gold','rhomb',w=W);P+=gem(A(.005,.19,-.022),A(0,0,-1),A(0,1,0),.016,.018,'gem','gold','rhomb',w=W)
    for i in range(7):yy=.42+.09*i;x=np.interp(yy,[.36,.68,.92,1.05],[.092,.112,.128,.10]);P+=flamep(A(x-.006,yy,0),A(.62,.8,0),.085+.02*math.sin(i*2),.022,W,ref=A(0,0,1))
    P+=horse('@horse')+bigpump('@ptop',1)+bigpump('@pbot',0)
    for n in('horse','ptop','pbot'):ND[n]=dict(parent='root',at=[0,0,0],hide=1)
    ND['weapon']=wnode('R',False);return P,M,ND
