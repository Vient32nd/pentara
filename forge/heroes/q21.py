"""q21.py: Lucien, hoàng tử xứ Grata; Soren, kiếm sĩ lưỡi tím"""
from softhair import *
import q12 as _q
def crown_(W,o,s=1.):
    o=np.asarray(o,float);R=.092*s;P=[ring3(R,.010*s,'gold',64,w=W,o=o,M=rotx(math.pi/2)),ring3(R*1.01,.0055*s,'gold',64,w=W,o=o+A(0,.036*s,0),M=rotx(math.pi/2))]
    X=np.linspace(0,2*math.pi,49);P.append(tube(np.stack([np.sin(X)*R,np.full(49,.018*s),np.cos(X)*R],1)+o,.016*s,'gold',raw_=True,k=8,flat=.35,w=W))
    for i in range(10):
        a=i/10*2*math.pi;d=A(math.sin(a),0,math.cos(a));p=o+d*R+A(0,.030*s,0);h=(.092 if i%2==0 else .058)*s
        P+=[sp([p,p+A(0,h*.55,0)+d*.008*s,p+A(0,h,0)+d*.018*s],.017*s,.008*s,'gold',W,n=10,prof=PR([0,.45,1],[.8,.75,.05])),ball(p+A(0,h+.006*s,0)+d*.018*s,.0085*s,'white' if i%2==0 else 'gem',W,10)]
        P+=gem(o+d*(R+.010*s)+A(0,.018*s,0),d,A(0,1,0),.0095*s,.0135*s,'gem','gold','oval',w=W)
    return P
def f_lucien(c):
    suit(c,'white','roy',lin='lining',y1=.02,vest='vest',fl=.50)
    pads(c,.86,2,'gold',(),'gold',L=.10,tilt=10);blt(c,'gold',h=.050);limbs(c,'gold','leather',claw=0,heel=.030,glove='glove',ks=.020)
    col(c,'roy','lining',.10,44,.07);cp(c,'cape','lining',y1=.10,flare=.54)
    H=c.H;ch=c.Lv['chest'];sh=c.Lv['sh']
    h=sM(c,('#5a3410','#c8903a','#ffe6a8'),L=.17,part=-1,ye=.050,seed=61)
    c.P+=crown_('head',H+A(0,.150,-.012),1.10)
    # kính một bên: gọng vàng, mắt kính trong, dây xích xuống cổ áo
    e=H+A(.036,.020,.103);c.P+=[ring3(.0255,.0034,'gold',36,w='head',o=e,M=roty(.30)),ring3(.0215,.0013,'white',30,w='head',o=e+A(0,0,.001),M=roty(.30))]
    c.P.append(tube(cr([e+A(.022,-.012,-.004),H+A(.082,-.030,.076),H+A(.090,-.095,.050),H+A(.060,-.150,.050)],24),.0016,'gold',raw_=True,k=5,w='head'))
    # dải đeo chéo đỏ thẫm, huân chương hình mặt trời
    t=np.linspace(0,1,40);c.P.append(tube(c.T(46-86*t,(sh+.012)*(1-t)+(c.y+.02)*t,.040),.030,'sash',raw_=True,k=10,flat=.22,w='chest'))
    q=c.T(np.array([20.]),np.array([ch+.004]),.066)[0];c.P+=[ring3(.034,.0042,'gold',30,w='chest',o=q)]+gem(q,A(0,0,1),A(0,1,0),.017,.017,'gem','gold','oval',w='chest')+[sp([q+A(math.sin(a),math.cos(a),0)*.034,q+A(math.sin(a),math.cos(a),0)*.048,q+A(math.sin(a),math.cos(a),0)*.064],.007,.004,'gold','chest',n=7,prof=PR([0,.3,1],[1,.8,0])) for a in np.arange(12)/12*2*math.pi]
    for k in(1,-1):
        X=np.linspace(0,1,26);c.P.append(tube(c.T(k*(52-40*X),sh+.008-.070*np.sin(X*math.pi/2)-.020*np.sin(X*math.pi),.046),.0038,'gold',raw_=True,k=6,w='chest'))
    # tay phải cầm kiếm lễ, tay trái nâng vương miện
    W='@weapon';c.P+=sword(L=1.02,wd=.030,kind='long',mat='steel',edge='edge',trim='gold',gemm='gem',g=.20,guard='wing');wpn(c)
    W='@weapon2';c.P+=crown_(W,(0,.012,.094),1.0);wpn(c,'L',False,'weapon2')
    orbs(c,3,lambda W,i:crown_(W,(0,0,0),.62),r=.98,y=1.55,sp_=.30,tilt=.20)
mk('lucien','M',('#fffaf0','#ffd870','#c8e0ff'),'#f4c860','#fff0c0',dict(eyeh=.74,browang=.26,browth=1.15,tilt=.010),dict(iris='#3a86e0',iris2='#e0f4ff',brow='#6a4418',lips='#b0705c',shad=.22,contour=.80,emit=1.6),'#f0cdb4',dict(main='#f4f0e6',mainm=.55,mainr=.22,coat=.8,gold='#f4c050',goldr=.13,suit='#f2eee4',cloth='#f8f4ea',lining='#e8b848',gem='#2a6aff',gemk=2.2,glow='#ffe6a0',boot='#f0ead8',glove='#f6f2e8',leather='#e8e0cc',steel='#f4f8ff',white=SM('#fbf8f0',.45,sheen=.6),sash=SM('#8a1222',.45,sheen=.8),cape='#ece6d6'),[('roy',('#ffffff','#f4efe2','#ddd2b8'),'#e8b040','sun',dict(n=(7,10),k=.45,sheen=.8)),('vest',('#fff6dc','#e8c878'),'#8a6a20','dia',dict(n=(14,20),k=.4))],f_lucien,hh=1.92,uni=1.08,shoulder=1.22,armT=1.02,curlR=72,curlL=58)
def f_soren(c):
    suit(c,'shirt','coat',lin='lining',y1=-.02,vest='vest',fl=.54)
    pads(c,1.10,3,'metal',(-28,-4,20),'vio',L=.15,tilt=16);blt(c,'metal',h=.048);limbs(c,'metal','metal',claw=.010,heel=.030,thigh=True,ks=.028)
    col(c,'coat','lining',.15,42,.10);cp(c,'coat','lining',y1=.06,flare=.60)
    H=c.H;ch=c.Lv['chest'];sh=c.Lv['sh']
    h=sM(c,('#05030a','#1c1038','#9a5aff'),L=.74,part=1,ye=.048,seed=62,line='fem',wave=.022,up=.40,back=-.5)
    for k in(1,-1):
        X=np.linspace(0,1,26);c.P.append(tube(c.T(k*(56-50*X),sh+.004-.155*X,.042),.0042,'vio',raw_=True,k=6,w='chest'))
    q=c.T(np.array([0.]),np.array([ch-.006]),.062)[0];c.P+=gem(q,A(0,0,1),A(0,1,0),.020,.036,'gem','metal','rhomb',w='chest')
    # đại kiếm tím: lõi tối, hai mép phát sáng, gai ngược dọc sống
    W='@weapon';c.P+=[tube(np.array([[0,-.16,0],[0,.11,0]]),.0150,'leather',raw_=True,k=12,w=W),ball(A(0,-.178,0),.026,'metal',W,14)]+gem(A(0,.118,.022),A(0,0,1),A(0,1,0),.022,.030,'gem','metal','rhomb',w=W)
    for k in(1,-1):c.P.append(sp([A(k*.012,.118,0),A(k*.095,.128,0),A(k*.165,.200,0)],.030,.014,'metal',W,'vio',n=18,prof=PR([0,.5,1],[1,.75,0])))
    c.P.append(blade_(A(0,.135,0),A(0,1,0),1.14,.056,.014,'dblade',W,'vio'))
    c.P.append(tube(np.array([[0,.17,.0125],[0,.70,.0135],[0,1.16,.006]]),.0046,'glow',raw_=True,k=6,w=W))
    for i in range(4):
        y=.30+.17*i
        for k in(1,-1):c.P.append(sp([A(k*.046,y,0),A(k*.082,y+.030,0),A(k*.092,y+.105,0)],.014,.007,'vio',W,n=9,prof=PR([0,.4,1],[1,.75,0])))
    wpn(c,'R',False)
    orbs(c,5,lambda W,i:[sp([[0,-.10,0],[.018,-.01,0],[-.010,.07,0],[.008,.15,0]],.028,.028,'vio',W,n=14,prof=PR([0,.3,.7,1],[0,1,.55,0])),ball((0,-.035,0),.020,'glow',W,10)],r=.82,y=1.05,sp_=.55,tilt=.30)
mk('soren','M',('#f4eeff','#8a3aff','#ff5ad0'),'#9a4aff','#d0a0ff',dict(eyeh=.66,browang=.44,browth=1.30,tilt=.012),dict(iris='#b060ff',iris2='#f4e0ff',brow='#120a22',lips='#96686e',shad=.55,shadow='#2a1048',contour=.90,emit=3.0),'#e8cabc',dict(main='#1c1630',mainm=.95,mainr=.18,coat=1.,gold='#8c7ab8',goldr=.18,suit='#0c0a14',cloth='#141022',lining='#4a1a88',gem='#a040ff',gemk=3.2,glow='#c890ff',boot='#100c1a',glove='#100c1a',leather='#1c1428',steel='#e8e0ff',vio=dict(c='#8a2aff',rough=.10,coat=1.,emit=1.9,ec='#7a10ff'),dblade=dict(c='#1a0c30',metal=.85,rough=.14,coat=1.),shirt=SM('#1a1428',.6,sheen=.5)),[('coat',('#1a1230','#100a20','#08050f'),'#7a3ad0','feath',dict(n=(9,13),k=.35,sheen=.6)),('vest',('#2c1a50','#160c2c'),'#b080ff','dia',dict(n=(14,20),k=.45))],f_soren,hh=1.95,uni=1.11,shoulder=1.30,armT=1.10,chestx=1.05,curlR=72,curlL=40)
for k_ in('lucien','soren'):open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q21 import *\nfrom q21 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
