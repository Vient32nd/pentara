"""q23.py: Bao, võ giả khí công; Vesper Quill, đạo chích; Rowena Hale, thám tử"""
from q12 import *
import q12 as _q
def chi_(W,o,s=1.):
    o=np.asarray(o,float);return[ball(o,.052*s,'glow',W,18),ring3(.078*s,.004*s,'gold',40,w=W,o=o,M=rotx(1.1)),ring3(.092*s,.003*s,'glow',40,w=W,o=o,M=roty(1.2))]
def f_bao(c):
    c.P.append(under(c.b));q,_=shirt(c.b,'gi',off=.0125,seed=5,blouse=.014);c.P+=q
    skirt(c.b,c.P,c.y,'gi','lining','gold',y1=.40,ys=.45,back=.10,fl=.20,flS=.18,tw=.008,nf=3.,amp=.016,tip=.10)
    blt(c,'sash',h=.085);limbs(c,'metal','leather',claw=0,heel=.02,glove='wrap',ks=.012,thigh=False,knee=False)
    T=c.T;sh=c.Lv['sh']
    for k in(1,-1):
        X=np.linspace(0,1,28);c.P.append(tube(T(k*(40-46*X),sh+.004-.30*X,.040),.018,'sash',raw_=True,k=9,flat=.3,w='chest'))
    for i in range(17):
        a=(i-8)*11.5;p=T(np.array([float(a)]),np.array([sh-.055-.07*math.cos(a*D2)]),.052)[0];c.P.append(ball(p,.0165 if i!=8 else .026,'jade' if i%2==0 else 'gold','chest',10))
    scarf(c.b,c.P,T,c.Lv,'sash',r=.014,n=1,tails=((-1,.70,.060),(1,.62,.050)),y=-.55,back=True)
    H=c.H;h=hM(c,('#050302','#140c08','#4a3020'),L=.11,w=.0150,grav=.01,wave=.003,up=1.40,back=-.90,bk=-.1,sp=.55,bang=fringe(.040,.012,8,.060))
    for k in(0,):
        X=np.linspace(-100,100,48);c.P.append(tube(np.array([h.scalp(x,24,.022)[0] for x in X]),.011,'sash',raw_=True,k=8,flat=.45,w='head'))
    orbs(c,3,lambda W,i:chi_(W,(0,0,0),1.0),r=.72,y=1.05,sp_=.7,tilt=.25)
    W='@weapon';c.P+=chi_(W,(0,.02,.05),1.15);wpn(c,'R',False)
mk('bao','M',('#fff6e0','#ffb030','#4ad0ff'),'#ffb030','#fff0c0',dict(eyeh=.74,browang=.42,browth=1.45,tilt=.008),dict(iris='#e89820',iris2='#fff0c0',brow='#1a0e06',lips='#9c5a48',shad=.12,contour=.95,emit=1.4),'#d8a078',dict(main='#8a5a20',mainm=.8,mainr=.25,gold='#e8b050',goldr=.2,suit='#141820',cloth='#142a4a',lining='#e88820',gem='#ffb020',gemk=2.0,glow='#ffd870',boot='#141014',glove='#1a1210',leather='#2a1a10',gi=SM('#1c3c6a',.6,sheen=.6),sash=SM('#e06818',.5,sheen=.8),wrap=SM('#d8ccb8',.7,sheen=.4),jade=SM('#1c8a6a',.15,coat=1.)),[],f_bao,hh=1.90,uni=1.09,shoulder=1.32,armT=1.22,chestx=1.10,curlR=50,curlL=80)
def f_vesper(c):
    suit(c,'shirt','plum',lin='lining',y1=-.02,vest='vest',fl=.52)
    col(c,'plum','lining',.13,42,.09);cp(c,'cape','lining',y1=.04,flare=.62);blt(c,'gold',h=.042);limbs(c,'gold','leather',claw=0,heel=.032,glove='glove',ks=.016)
    H=c.H;h=hM(c,('#030208','#0e0a1c','#3a3060'),L=.19,w=.0155,grav=.05,wave=.008,up=1.05,back=-.75,bk=0,sp=.55,bang=fringe(.056,.013,8,.066))
    # nửa mặt nạ bên phải và nơ cổ
    c.P.extend(eyemask(c.f,-1,'gold','gold'))
    q=c.T(np.array([0.]),np.array([c.Lv['sh']+.010]),.052)[0]
    for k in(1,-1):c.P.append(sp([q,q+A(k*.045,.012,.004),q+A(k*.085,-.004,-.006)],.030,.010,'sash','chest',n=12,prof=PR([0,.5,1],[.25,1,.55])))
    c.P+=gem(q+A(0,0,.012),A(0,0,1),A(0,1,0),.014,.020,'gem','gold','rhomb',w='chest')
    W='@weapon';c.P+=[tube(np.array([[0,-.34,0],[0,.52,0]]),.0105,'leather',raw_=True,k=10,w=W),ball(A(0,-.35,0),.016,'gold',W,10),ring3(.052,.007,'gold',36,w=W,o=A(0,.57,0))]+gem(A(0,.57,0),A(0,0,1),A(0,1,0),.026,.038,'gem','gold','rhomb',w=W);wpn(c)
    def card(W,i):return[sp([[0,-.085,0],[0,0,0],[0,.085,0]],.055,.003,'white',W,n=10,prof=PR([0,.08,.92,1],[.8,1,1,.8])),ball((0,0,.006),.013,'gem',W,8)]
    orbs(c,6,card,r=.88,y=1.25,sp_=.5,tilt=.28)
mk('quill','M',('#fff0f4','#ff3a6a','#8a5aff'),'#e03060','#ffc0d0',dict(eyeh=.70,browang=.22,browth=1.10,tilt=.016,smile=.22),dict(iris='#e0305a',iris2='#ffd8e0',brow='#2a0c14',lips='#a0505c',shad=.40,shadow='#4a1028',contour=.80,emit=2.0),'#eccab8',dict(main='#3a0a20',mainm=.9,mainr=.2,gold='#e8c478',goldr=.16,suit='#100810',cloth='#2a0818',lining='#e02858',gem='#ff2860',gemk=2.4,glow='#ff90b0',boot='#12080e',glove='#f0e8ec',leather='#1c0c12',white=SM('#f6f0ee',.4,sheen=.6),sash=SM('#c01840',.4,sheen=.9),cape='#180610',shirt=SM('#241018',.55,sheen=.6)),[('plum',('#5a1434','#380a22','#1c0410'),'#e8c478','rose',dict(n=(8,11),k=.3,sheen=.8)),('vest',('#1c0a12','#0c0408'),'#e02858','dia',dict(n=(14,20),k=.5))],f_vesper,hh=1.93,uni=1.08,shoulder=1.18,armT=1.0,curlR=72,curlL=40)
def f_rowena(c):
    suit(c,'shirt','tweed',lin='lining',y1=.02,vest='vest',fl=.46)
    col(c,'tweed','lining',.085,40,.08);blt(c,'leather',h=.052);limbs(c,'gold','leather',claw=0,heel=.048,glove='glove',ks=.016,thigh=True)
    H=c.H;h=hF(c,('#2a1206','#8a3c14','#ffb870'),L=.42,wave=.035,wf=2.2,bang='curtain')
    scarf(c.b,c.P,c.T,c.Lv,'sash',r=.022,n=2,tails=((-1,.46,.050),(1,.34,.046)))
    H=c.H;dome=lambda u,v:H+np.stack([np.sin(u*2*math.pi)*.132*np.cos(v*1.45)**.5,.130+.070*np.sin(v*1.5708)**.8-.020*np.cos(u*2*math.pi)*(1-v),np.cos(u*2*math.pi)*.142*np.cos(v*1.45)**.5-.008],-1)
    c.P.append(plate(dome,'vest_','gold',tw=0,th=.004,nu=56,nv=12,out='y',back=True,backmat='vest_',w='head',name='crown'))
    c.P.append(plate(lambda u,v:H+np.stack([np.sin((u-.5)*2.1)*(.128+.030*v),.148-.012*v*np.cos((u-.5)*2.1),np.cos((u-.5)*2.1)*(.138+.075*v)-.008],-1),'vest_','gold',tw=.004,th=.005,nu=30,nv=6,sides='b',out='y',back=True,backmat='vest_',w='head',name='brim'))
    c.P.append(ball(H+A(0,.204,-.008),.014,'gold','head',10));c.P+=gem(H+A(.074,.160,.108),A(.5,.2,1),A(0,1,0),.012,.018,'gem','gold','drop',w='head')
    W='@weapon';c.P+=[tube(np.array([[0,-.09,0],[0,.09,0]]),.0130,'leather',raw_=True,k=10,w=W),ball(A(0,-.10,0),.018,'gold',W,10),ring3(.100,.012,'gold',56,w=W,o=A(0,.19,0)),sp([A(0,.10,0),A(0,.19,0),A(0,.28,0)],.088,.003,'glassm',W,n=22,prof=PR([0,.15,.5,.85,1],[.1,.75,1,.75,.1]))];wpn(c)
    def clue(W,i):return[sp([[0,-.075,0],[0,0,0],[0,.075,0]],.060,.003,'white',W,n=10,prof=PR([0,.05,.95,1],[.9,1,1,.9]))]+[tube(np.array([[-.040,y,.006],[.040,y,.006]]),.0035,'leather',raw_=True,k=5,w=W) for y in(-.03,0,.03)]
    orbs(c,4,clue,r=.86,y=1.2,sp_=.35,tilt=.2)
mk('rowena','F',('#fff4e4','#d88a30','#4ac0b0'),'#d89040','#ffe0b0',dict(eyeh=.80,browang=.30,tilt=.012,smile=.08),dict(iris='#2a9a8a',iris2='#d8fff0',brow='#4a2008',lips='#a8404a',shad=.45,shadow='#6a3a20',blush=.10,contour=.6,emit=1.4),'#f6dcce',dict(main='#5a3414',mainm=.7,mainr=.25,gold='#e0b868',goldr=.2,suit='#181214',cloth='#4a2c14',lining='#2a8a7a',gem='#30d8c0',gemk=2.0,glow='#c0fff0',boot='#3a1c0a',glove='#3a1c0a',leather='#4a240e',white=SM('#f2e8d0',.6,sheen=.4),sash=SM('#1c7a6c',.55,sheen=.8),shirt=SM('#f0e8d8',.6,sheen=.4),vest_=SM('#6a3c1a',.7,sheen=.8),glassm=dict(c='#d8f8ff',metal=.3,rough=.03,coat=1.,emit=.25,ec='#60b0c0')),[('tweed',('#9a6430','#6a401c','#3a2008'),'#f0d090','dia',dict(n=(16,22),k=.4,sheen=.5)),('vest',('#2a1c14','#140c08'),'#c89858','dia',dict(n=(14,20),k=.45))],f_rowena,hh=1.78,uni=1.02)
for k_ in('bao','quill','rowena'):open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q23 import *\nfrom q23 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
