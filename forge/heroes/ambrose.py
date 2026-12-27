from masks import *
from nezha import flamep
SEX='M';LIGHT=('#eef4ff','#4a9aff','#ffb04a');META=dict(c1='#8ac8ff',c2='#ffcf7a',hh=2.0);BODY=dict(uni=1.12,shoulder=1.50,armT=1.32,chestx=1.27,curlR=66,curlL=44)
def lantern(W,s=1.):
    """đèn lồng giam hồn: lồng sắt tám nan, mái nhọn, ngọn lửa hồn bên trong"""
    P=[ring3(.046*s,.0058*s,'iron',26,w=W,o=(0,0,0))];P+=chainon(np.array([[0,(-.040-.040*i)*s,0] for i in range(4)],float),.022*s,.0040*s,.015*s,'iron',w=W);y=-.215*s
    P.append(lathe([(0,.062),(.010,.056),(.016,.030),(.050,.010),(.086,-.010),(.092,-.022),(.078,-.026),(0,-.026)],'metal',28,o=(0,y,0),w=W,sc=(s,s)));P.append(ring3(.090*s,.0052*s,'gold',34,w=W,o=(0,y-.016*s,0),M=rotx(math.pi/2)))
    P.append(lathe([(0,-.292),(.040,-.288),(.070,-.270),(.086,-.246),(.080,-.232),(0,-.232)],'metal',28,o=(0,y,0),w=W,sc=(s,s)));P.append(ring3(.084*s,.0052*s,'gold',34,w=W,o=(0,y-.238*s,0),M=rotx(math.pi/2)));P.append(spike([[0,y-.282*s,0],[0,y-.315*s,0],[0,y-.370*s,0]],.014*s,.014*s,'gold',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
    for i in range(8):a=i/8*2*math.pi;d=A(math.sin(a),0,math.cos(a));P.append(tube(cr([d*.074*s+A(0,y-.022*s,0),d*.094*s+A(0,y-.090*s,0),d*.094*s+A(0,y-.170*s,0),d*.074*s+A(0,y-.236*s,0)],14),.0050*s,'iron',raw_=True,k=7,w=W))
    P.append(ring3(.0935*s,.0040*s,'iron',34,w=W,o=(0,y-.130*s,0),M=rotx(math.pi/2)));P.append(ball((0,y-.150*s,0),.040*s,'eyeg',W,18))
    for i in range(7):a=i/7*2*math.pi;P+=flamep(A(math.sin(a)*.026*s,y-.175*s,math.cos(a)*.026*s),A(math.sin(a)*.10,1,math.cos(a)*.10),(.130+.02*math.sin(i*2.3))*s,.028*s,W,ref=A(math.cos(a),0,-math.sin(a)))
    return P
def keyhalberd(W='@weapon'):
    """chìa khóa khổng lồ làm trường kích: vòng ba lá dưới đuôi, răng khóa mài thành lưỡi rìu"""
    P=grip(.40,.0195,'leather','gold',pommel=None);P.append(tube(np.array([[0,-.78,0],[0,.1,0],[0,.98,0]]),.0175,'iron',n=12,k=12,w=W));t=np.linspace(0,1,110)
    for q in(0,1):a=t*7*2*math.pi+q*math.pi;P.append(tube(np.stack([np.cos(a)*.0195,.26+.46*t,np.sin(a)*.0195],1),.0036,'gold',raw_=True,k=6,w=W))
    for y,r in((-.74,.030),(-.30,.028),(.24,.028),(.74,.034),(.80,.030)):P.append(lathe([(.0175,-.020),(r*.86,-.014),(r,0),(r*.86,.014),(.0175,.020)],'gold',26,o=(0,y,0),w=W))
    for a in(90,210,330):
        c=A(math.cos(a*D2)*.072,-.885+math.sin(a*D2)*-.072,0);P.append(ring3(.060,.0135,'metal',34,w=W,o=c));P.append(ring3(.060,.0050,'gold',34,w=W,o=c+A(0,0,.012)));P.append(ring3(.060,.0050,'gold',34,w=W,o=c-A(0,0,.012)))
    for z in(1,-1):P+=gem(A(0,-.885,z*.012),A(0,0,z),A(0,1,0),.024,.024,'gem','gold','oval',w=W)
    P.append(spike([[0,-1.00,0],[0,-1.06,0],[0,-1.16,0]],.022,.016,'metal',edge='gold',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.25,1],[.7,1,0])))
    # đầu chìa: khối răng khóa lưỡi rìu
    def bit(x,y,z):
        u=x-.012;R=.335-.55*(y-1.0)**2;th=np.interp(u,[0,.10,.25,.335],[.0215,.0190,.0140,.0025]);b=np.maximum.reduce([-u-.03,u-R,np.abs(y-1.0)-(.205+.045*np.clip(u/.33,0,1)**2),np.abs(z)-th])
        for yy,x0 in((1.092,.190),(.908,.190)):b=np.maximum(b,-np.maximum(np.abs(y-yy)-.0215,x0-u))
        b=np.maximum(b,-np.maximum(np.abs(y-1.0)-.026,np.abs(u-.150)-.050));b=np.maximum(b,-np.maximum(np.abs(y-1.0)-.066,np.abs(u-.150)-.0145));return b*.8
    P.append(sculpt(bit,(-.03,.74,-.028),(.36,1.26,.028),.0056,'blade',W,uvs=1.6))
    for z in(1,-1):
        for yy in(1.092,.908):P.append(tube(np.array([[.205,yy,z*.004],[.318,yy,z*.003]]),.0085,'glow',n=5,k=6,flat=.5,w=W))
        P.append(tube(cr([(.030,1.185,z*.0215),(.150,1.198,z*.0195),(.285,1.222,z*.010)],14),.0046,'gold',raw_=True,k=6,w=W));P.append(tube(cr([(.030,.815,z*.0215),(.150,.802,z*.0195),(.285,.778,z*.010)],14),.0046,'gold',raw_=True,k=6,w=W))
        P.append(plate(lambda u,v,z=z:np.stack([.162+(u*2-1)*np.interp(v,[0,.45,.55,1],[.0145,.0145,.050,.050])*1.06,lerp(1.070,.930,v),z*.0010+0*u],-1),'glow','glow',tw=0,nu=8,nv=10,out=A(0,0,z),w=W,wall=False))
        for i in range(4):P.append(lathe([(0,.0050),(.0065,.0030),(.0078,0)],'gold',10,o=(.046,.855+.097*i,z*.0205),M=rotx(z*math.pi/2),w=W))
    # móc câu lưng và mũi thương
    P.append(spike(cr([(-.010,.990,0),(-.120,1.030,0),(-.215,.975,0),(-.250,.860,0)],24),.046,.0150,'blade',edge='edge',n=24,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.6,1],[.75,1,.7,0])));P.append(spike([[0,1.13,0],[0,1.32,0],[0,1.58,0]],.040,.0145,'blade',edge='edge',n=18,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.18,.5,1],[.5,1,.72,0])));P.append(spike([[0,1.14,0],[0,1.28,0],[0,1.44,0]],.0085,.0165,'glow',n=12,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.8,1],[.4,1,.7,0])))
    for y in(.79,1.12):P.append(lathe([(.019,-.030),(.036,-.022),(.040,0),(.036,.022),(.019,.030)],'gold',28,o=(0,y,0),w=W))
    P+=chainon(cr([(.020,.72,.02),(.075,.60,.03),(.060,.44,.03),(.022,.33,.02)],12),.034,.0050,.022,'iron',w=W);return P
def cagep(W):
    """lồng sắt úp: mười hai chấn song cong lên chóp, vành đế có gai cắm đất, xích treo"""
    P=[];ho=lambda y,r,rt,m:P.append(ring3(r,rt,m,64,w=W,o=(0,y,0),M=rotx(math.pi/2)));ho(.06,1.02,.050,'metal');ho(.12,1.035,.018,'gold');ho(.92,1.0,.030,'iron');ho(1.62,.985,.034,'metal');ho(1.66,.995,.014,'gold')
    for i in range(12):
        a=i/12*2*math.pi;d=A(math.sin(a),0,math.cos(a));C=cr([d*1.0+A(0,.04,0),d*1.0+A(0,.9,0),d*.98+A(0,1.60,0),d*.80+A(0,2.12,0),d*.42+A(0,2.46,0),d*.09+A(0,2.60,0)],40);P.append(tube(C,.031,'iron',raw_=True,k=8,w=W));P.append(spike([d*1.02+A(0,.06,0),d*1.03+A(0,-.12,0),d*1.02+A(0,-.42,0)],.060,.050,'metal',edge='gold',n=9,ref=np.cross(d,A(0,1,0)),w=W,prof=lambda t:np.interp(t,[0,.25,1],[.8,1,0])))
        P.append(ball(d*1.04+A(0,.92,0),.046,'gold',W,10));P.append(spike(cr([d*.99+A(0,1.64,0),d*1.14+A(0,1.72,0),d*1.24+A(0,1.92,0)],10),.040,.026,'gold',n=10,ref=np.cross(d,A(0,1,0)),w=W,prof=lambda t:np.interp(t,[0,.2,1],[.8,1,0])))
    P.append(lathe([(0,2.80),(.05,2.78),(.085,2.72),(.07,2.66),(.13,2.62),(.17,2.55),(.10,2.50),(0,2.50)],'gold',30,w=W));P.append(ring3(.13,.030,'iron',26,w=W,o=(0,2.92,0)));P+=chainon(np.array([[0,3.06+.17*i,0] for i in range(9)],float),.105,.0200,.070,'iron',w=W);return P
def doorp(W):
    """cửa ngục: khung vòm sắt đinh tán, song cửa, ổ khóa giữa"""
    P=[];t=np.linspace(0,1,60);w,h=.82,1.55;C=np.array([[-w,0,0],[-w,h,0]]+[[-w*math.cos(a),h+w*.95*math.sin(a),0] for a in np.linspace(.12,math.pi-.12,14)]+[[w,h,0],[w,0,0]]);P.append(tube(cr(C,70),.085,'metal',raw_=True,k=8,flat=1.3,w=W));P.append(tube(cr(C*[1.0,1,1]+A(0,0,.10),70),.018,'gold',raw_=True,k=6,w=W));P.append(tube(cr(C-A(0,0,.10),70),.018,'gold',raw_=True,k=6,w=W))
    for i in range(7):x=lerp(-w*.80,w*.80,i/6);y=h+w*.95*math.sqrt(max(0,1-(x/w)**2));P.append(tube(np.array([[x,0,0],[x,y,0]]),.030,'iron',n=4,k=8,w=W));P.append(ball((x,.86,0),.048,'gold',W,10))
    for y in(.34,1.40):P.append(tube(np.array([[-w,y,0],[w,y,0]]),.040,'metal',n=4,k=7,flat=.7,w=W))
    P.append(spike([[0,2.30,0],[0,2.46,0],[0,2.72,0]],.090,.060,'gold',n=12,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.7,1,0])))
    for z in(1,-1):q=padlock(np.zeros(3),np.eye(3),2.3,W,'metal','gold');xf(q,roty(0 if z>0 else math.pi),A(0,.86,z*.07));P+=q
    return P
def build(b,D):
    f=Face(b,eyeh=.7);Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={};P=[];M={}
    mats(M,b,D,'#2a2a2a',main='#272c38',mainm=.95,mainr=.26,coat=.5,gold='#d2a052',goldr=.22,suit='#0c0e14',cloth='#141b30',lining='#24508c',cape='#0e1220',gem='#4aa8ff',glow='#9fd8ff',boot='#13161e',glove='#11131a',leather='#2c1f16',iron=dict(c='#454c5a',metal=.95,rough=.38,noise=.12,bscale=50),blade=dict(c='#9aa8bc',metal=1,rough=.18,noise=.05),eyeg=dict(c='#eef9ff',rough=.3,emit=4.4,ec='#58b2ff'),fire1=dict(c='#6ab8ff',rough=.4,emit=1.5,ec='#1e7aff'),fire2=dict(c='#d8f0ff',rough=.4,emit=2.4,ec='#7ac4ff'),dark=dict(c='#030407',rough=.9))
    P.append(nothigh(under(b,glove=True),b,.05,.05))
    # ---- mũ trụ song sắt: vòm sắt, khung cửa ngục, bảy chấn song, đôi mắt lửa hồn sau song
    h=Helm(f,off=.016,keel=.014,kw=26,ky=(-.16,.05),pw=2.35);P+=void(h,-.022);W0=50
    P+=hskull(h,y0=.046,mat='metal',trim='gold',tw=.007);fn=lambda u,v:h(lerp(W0,360-W0,u),lerp(.052,-.135,v),.001+.010*v**2);P.append(plate(fn,'metal','gold',tw=.007,ht=.0024,th=.005,nu=50,nv=14,sides='lrb',out=h.c,w='head',back=True,backmat='dark',name='helm'))
    fn=lambda u,v:h(lerp(-112,112,u),lerp(.074,.036,v)-.012*np.cos((u*2-1)*math.pi/2)**2*v,.008);P.append(plate(fn,'iron','gold',tw=.0045,ht=.0024,th=.005,nu=50,nv=5,out=h.c,w='head',name='brow'))
    for i in range(13):az=-102+17*i;p=h(np.array([az*1.]),np.array([.058]),.0125)[0];P.append(ball(p,.0042,'gold','head',8))
    fn=lambda u,v:h(lerp(-62,62,u),lerp(-.092-.010*np.cos((u*2-1)*math.pi/2)**2,-.142-.022*np.cos((u*2-1)*math.pi/2)**4,v),.006);P.append(plate(fn,'metal','gold',tw=.006,ht=.0024,th=.005,nu=30,nv=7,out=h.c,w='head',back=True,backmat='dark',name='chin'))
    for s_ in(1,-1):P.append(tube(h(np.full(20,s_*W0*1.),np.linspace(.050,-.110,20),.006),.0085,'gold',raw_=True,k=8,w='head'))
    for i in range(7):az=-39+13*i;P.append(tube(h(np.full(16,az*1.),np.linspace(.048,-.108,16),.004),.0058,'iron',raw_=True,k=8,w='head'));P.append(spike([h(np.array([az*1.]),np.array([y]),.006)[0] for y in(-.098,-.112,-.132)],.0088,.0070,'gold',n=7,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.2,1],[1,.9,0])))
    for y in(-.014,-.062):P.append(tube(h(np.linspace(-W0,W0,26),np.full(26,y),.005),.0052,'iron',raw_=True,k=7,flat=.8,w='head'))
    for s_ in(1,-1):
        C=h(np.array([8.,18.,29.,37.])*s_,np.array([.003,.007,.017,.032]),-.012);P.append(spike(C if len(C)>8 else cr(C,14),.0125,.0070,'eyeg',n=14,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.3,.7,1],[.25,1,.7,0])))
        for j,(az,L) in enumerate(((14,.050),(24,.064),(33,.056))):p=h(np.array([az*s_*1.]),np.array([.008+.006*j]),-.010)[0];P+=flamep(p,A(s_*(.25+.2*j),1,.10),L,.014,'head',ref=A(0,0,1))
        o=h(np.array([s_*88.]),np.array([.010]),.012)[0];d=nrm((o-H)*[1,0,1]);Mx=align(d,up=(0,1,0));P.append(lathe([(0,.012),(.020,.010),(.028,.004),(.031,-.006)],'gold',26,o=o,M=Mx,w='head'));P.append(lathe([(0,.0145),(.011,.0135),(.0135,.008)],'gem',18,o=o,M=Mx,w='head'))
    # mào răng khóa chạy từ trán ra gáy
    t=np.linspace(0,1,60);az0=np.where(t<.52,0.,180.);yy=np.interp(t,[0,.10,.30,.52,.74,1],[.062,.110,.158,.174,.150,.030]);C=np.stack([0*t,yy,np.interp(t,[0,.10,.30,.52,.74,1],[.128,.118,.072,-.006,-.088,-.140])],1)+H;nz=np.stack([0*t,np.interp(t,[0,.3,.52,.74,1],[.25,.86,1,.80,.10]),np.interp(t,[0,.3,.52,.74,1],[.97,.5,0,-.6,-1])],1);hh=.034+.026*(np.sin(t*math.pi))+.018*(np.floor(t*11)%2);hh=hh*np.interp(t,[0,.04,.94,1],[.15,1,1,.2])
    P.append(plate(lambda u,v:np.stack([np.interp(u,t,C[:,i])+(np.interp(u,t,nz[:,i]*hh)*v) for i in range(3)],-1)+0,'metal','gold',tw=.0045,ht=.002,th=.010,nu=120,nv=5,out=A(1,0,0),back=True,backmat='metal',w='head',name='crest',sides='t'))
    P+=lames(h,[(-.098,-.128),(-.122,-.150),(-.140,-.172)],58,302,'metal','gold',flare=.013,o=.014,wk=lambda i:('head','neck','neck')[i])
    # vòng chìa khóa lớn sau đầu
    Wh='@halo';P.append(ring3(.255,.0135,'iron',80,w=Wh));P.append(ring3(.255,.0052,'gold',80,w=Wh,o=(0,0,.0125)));P.append(ring3(.222,.0040,'glow',80,w=Wh))
    for i in range(9):
        a=(i/9+.0)*2*math.pi+math.pi/2;d=A(math.cos(a),math.sin(a),0);L=.105 if i%2==0 else .080;P.append(ring3(.0165,.0040,'gold',16,w=Wh,o=d*.268,M=rotz(a)@rotx(math.pi/2)));P+=keyw(L,1.15,Wh,'gold' if i%2==0 else 'iron',o=d*.300,M=rotz(a+math.pi/2),teeth=3)
    ND['halo']=dict(parent='head',at=[float(H[0]),float(H[1]+.055),float(H[2]-.215)],anim='spin',sp=.22)
    # ---- giáp ngực, ổ khóa giữa ngực, xích bắt chéo
    P+=chest(b,'metal','gold',off=.018,style='pec',fil=True,gemm=None,ab=4,abmat='iron',back=True);P+=neckguard(b,'metal','gold',h=.060,off=.018,fl=.018,gemm=None);c=T(np.array([0.]),np.array([cy-.012]),.034)[0];P+=padlock(c+A(0,-.012,0),rotx(-.12),.78,'chest','metal','gold')
    for s_ in(1,-1):C=T(np.linspace(s_*66,s_*9,16),np.linspace(sy-.012,cy+.030,16),.040);P+=chainon(C,.036,.0056,.023,'iron',w='chest');C=T(np.linspace(s_*9,s_*84,20),np.linspace(cy-.070,wy-.030,20),.036);P+=chainon(C,.036,.0056,.023,'iron')
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.4,'sh'+S:.6}
        if S=='L':
            q,Sh=pauldron(b,[dict(r=(.134,.112,.126),el0=.30,el1=1.04,az=82,pt=.26,flare=.05,nv=8,mat='metal'),dict(r=(.130,.120,.132),el0=-.16,el1=.50,az=88,pt=.30,flare=.08,up=.014,nv=9,mat='iron',tw=.010)],side=S,tilt=12,off=(.004,.006,0));P+=q;o=Sh(np.array([0.]),np.array([.54]),(.146,.128,.140))[0];Mx=roty(k*1.05)@rotx(-.42);P+=padlock(o+A(k*.010,.010,.010),Mx,1.62,w,'metal','gold')
        else:
            q,Sh=pauldron(b,[dict(r=(.132,.108,.124),el0=.50,el1=1.06,az=78,pt=.24,flare=.05,nv=7,mat='iron'),dict(r=(.132,.116,.130),el0=.20,el1=.82,az=84,pt=.27,flare=.06,up=.008,nv=8),dict(r=(.128,.124,.136),el0=-.12,el1=.54,az=90,pt=.32,flare=.09,up=.020,nv=10,tw=.010,fil=baroque(.5,.50,.40,asp=2.0),fr=.0026)],side=S,tilt=12,off=(.004,.008,0));P+=q
            for j in range(3):az=np.linspace(-64,64,14);C=Sh(az,np.full(14,.34-.10*j)-.16*np.cos(az*D2)**2*.5,(.150,.130,.150));P+=chainon(C,.034,.0052,.021,'iron',w=w)
        P+=cuffs(b,S,'ua',((.62,.05),(.74,.018)),'metal','gold',.006,gemm=None);P+=arm(b,S,claw=.018,spk=0,mat='metal',gemm='gem',flare=.024,rere=True);P+=leg(b,S,mat='metal',knee=True,thigh=True,kspike=.030,heel=.018,point=.6,flare=.020,gemm='gem')
        Fa=b.limbs['fa'+S];a=np.linspace(0,2.4*360,40);P+=chainon(Fa(a,np.linspace(.20,.72,40),.020),.030,.0046,.019,'iron',w='el'+S)
    # ---- đai chùm chìa khóa, vạt áo dài thêu lỗ khóa, áo choàng rách
    y=hy+.038;P+=belt(b,'leather','gold',gemm='gem',h=.054,y=y,off=.020,size=(.036,.030),shape='oval')
    for a0,a1,y1,o,sd,m_ in((106,254,.05,.022,6,'cape'),(-126,-30,.10,.026,3,'cloth'),(30,126,.10,.026,4,'cloth')):P+=tatter(b,a0,a1,y-.012,y1,mat=m_,lin='lining',trim='gold',seed=sd,off=o,flare=.24,nu=36,nf=2.6,full=1.45,wid=1.14,amp=.018,tip=.18,back=.12 if a0>100 else 0,tw=.006)
    P+=panel(b,-20,20,y-.006,.20,wid=1.08,tip=.13,flare=.13,nf=1.2,amp=.008,seed=11,off=.036,nu=20,mat='cloth',lin='lining',tw=.0095,shape='point',fil=baroque(.5,.40,.34,asp=.60))
    for s_ in(1,-1):P+=tasset(b,s_*50,y-.004,L=.24,wd=20,off=.046,flare=.24,gemm='gem');P+=tasset(b,s_*88,y-.004,L=.20,wd=19,off=.046,flare=.27)
    p=T(np.array([62.]),np.array([y-.020]),.070)[0];P.append(ring3(.036,.0050,'iron',26,w='hips',o=p-A(0,.030,0),M=roty(1.0)))
    for i in range(6):a=(-.9+.36*i);P+=keyw(.085+.012*(i%3),1.05,'hips',('gold','iron')[i%2],o=p-A(0,.066,0)+roty(1.0)@A(math.sin(a)*.030,0,.002*i),M=roty(1.0+.22*i)@rotz(a*.55))
    m,_=mantle(b,L=.15,n=8,tip=.10,mat='cape',lin='lining',off=.046,flare=.05,a0=72,tw=.006);P+=m;cp,_=cape(b,a0=94,y0=sy+.0,y1=.03,tip=.22,n=8,flare=.36,nf=6,amp=.026,shape='bat',off=.060,tw=.007,mat='cape',trim='gold');P+=cp
    # ---- đạo cụ chiêu thức: ổ khóa lớn, lồng sắt, cửa ngục (ẩn, chỉ hiện khi ra chiêu)
    P+=padlock(np.zeros(3),np.eye(3),4.6,'@lockp','metal','gold');P+=cagep('@cage')+doorp('@door')
    for n in('lockp','cage','door'):ND[n]=dict(parent='root',at=[0,0,0],hide=1)
    P+=keyhalberd();ND['weapon']=wnode('R',True);P+=lantern('@lamp',1.12);ND['lamp']=wnode('L',False,anim='pend',am=.10,sp=1.6);return P,M,ND
