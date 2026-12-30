"""q26.py: Severin huyết kiếm, Cassius liềm xích, Thalia san hô, Barnaby hạc giấy, Ottilie nấm rừng"""
from softhair import *
from q24 import loop_
import q12 as _q
TAU=2*math.pi
def f_severin(c):
    suit(c,'shirt','crim',lin='lining',y1=-.02,vest='vest',fl=.52);pads(c,1.02,3,'metal',(-20,10),'redm',L=.13,tilt=15);blt(c,'metal',h=.050);limbs(c,'metal','metal',claw=.008,heel=.030,thigh=True,ks=.024)
    col(c,'crim','lining',.17,48,.11);cp(c,'cape','lining',y1=.0,flare=.60)
    sM(c,('#1a0206','#7a0c1c','#ff6a70'),L=.52,part=1,ye=.048,seed=121,wave=.024,up=.55,back=-.55)
    q=c.T(np.array([0.]),np.array([c.Lv['sh']-.012]),.060)[0]
    for k in(1,-1):
        for j in range(3):c.P.append(sp([q+A(k*.010,-.02*j,0),q+A(k*.035,-.02-.032*j,.010),q+A(k*(.050-.008*j),-.070-.030*j,.004)],.024,.004,'laceb','chest',n=12,prof=PR([0,.5,1],[.3,1,.7])))
    c.P+=gem(q,A(0,0,1),A(0,1,0),.017,.024,'gem','gold','oval',w='chest')
    W='@weapon';c.P+=[tube(np.array([[0,-.20,0],[0,.10,0]]),.0155,'leather',raw_=True,k=12,w=W),ball(A(0,-.215,0),.026,'gem',W,14)]
    for k in(1,-1):c.P.append(sp([A(k*.01,.115,0),A(k*.11,.105,0),A(k*.19,.165,0),A(k*.17,.25,0)],.032,.015,'metal',W,'redm',n=20,prof=PR([0,.5,1],[1,.8,0])))
    c.P.append(blade_(A(0,.13,0),A(0,1,0),1.16,.074,.015,'dblade',W,'redm'));c.P.append(sp([A(0,.16,.015),A(0,.55,.016),A(0,1.10,.008)],.014,.004,'redm',W,n=30,prof=PR([0,.1,.8,1],[.3,1,.6,0])))
    for i in range(5):y=.28+.17*i;c.P+=gem(A(0,y,.017),A(0,0,1),A(0,1,0),.013,.022,'gem','redm','drop',w=W)
    c.P+=gem(A(0,.115,.022),A(0,0,1),A(0,1,0),.030,.034,'gem','gold','oval',w=W);wpn(c,'R',False)
    orbs(c,5,lambda W,i:[sp([[0,-.13,0],[0,-.03,0],[0,.05,0],[0,.13,0]],.042,.042,'redm',W,n=16,prof=PR([0,.25,.55,1],[.5,1,.55,0])),ball((0,-.05,.02),.012,'glow',W,8)],r=.86,y=1.12,sp_=.45,tilt=.28)
mk('severin','M',('#fff0f0','#ff2a40','#ff9a60'),'#ff3048','#ffb0a8',dict(eyeh=.68,browang=.34,browth=1.2,tilt=.014),dict(iris='#e0182c',iris2='#ffd0c0',brow='#2a060a',lips='#a04048',shad=.50,shadow='#5a1020',contour=.85,emit=2.8),'#f0d8d0',dict(main='#2a1014',mainm=.95,mainr=.18,coat=1.,gold='#d8a868',goldr=.16,suit='#100608',cloth='#2a080e',lining='#b81428',gem='#ff1830',gemk=3.,glow='#ffb0a0',boot='#140809',glove='#140809',leather='#24090d',cape='#1a060a',redm=dict(c='#d81028',metal=.3,rough=.08,coat=1.,emit=.8,ec='#ff1020'),dblade=dict(c='#2a0a10',metal=.9,rough=.14,coat=1.),laceb=SM('#f4ece6',.5,sheen=.8),shirt=SM('#f0e6e0',.5,sheen=.6)),[('crim',('#5a0a18','#34060e','#160306'),'#d8a868','dia',dict(n=(8,12),k=.4,sheen=.8)),('vest',('#200a0e','#0e0406'),'#c02034','dia',dict(n=(14,20),k=.45))],f_severin,hh=1.95,uni=1.09,shoulder=1.26,armT=1.06,curlR=72,curlL=44)
def link_(W,o,s,m,al):return ring3(s,s*.30,m,16,w=W,o=o,M=roty(math.pi/2) if al else np.eye(3))
def f_cassius(c):
    suit(c,'shirt','shade',lin='lining',y1=.06,vest='vest',fl=.48);pads(c,.90,2,'metal',(),'metal',tilt=12);blt(c,'leather',h=.052);limbs(c,'metal','leather',claw=.010,heel=.026,ks=.018,thigh=True)
    scarf(c.b,c.P,c.T,c.Lv,'sash',.024,2,tails=((-1,.80,.060),(-1.3,.62,.048)),back=True);t=np.linspace(0,1,17)
    for i,u in enumerate(t):p=c.T(np.array([48-96*u]),np.array([(c.Lv['sh']+.01)*(1-u)+(c.y+.03)*u]),.050)[0];c.P.append(link_('chest',p,.0155,'chainm',i%2))
    sM(c,('#0a1210','#1c3a34','#7ad0b0'),L=.17,part=-1,ye=.044,seed=131,wave=.018,up=.75,sp=.7)
    W='@weapon';o=pole(c,1.20,.0140,'leather',True)
    c.P.append(sp([o+A(-.05,-.02,0),o+A(.13,.12,0),o+A(.36,.12,0),o+A(.54,-.10,0)],.068,.013,'steel',W,'jadem',n=34,ref=A(0,0,1),prof=PR([0,.2,.7,1],[.6,1,.7,0])));c.P.append(sp([o+A(.0,-.02,0),o+A(-.09,.05,0),o+A(-.13,.17,0)],.030,.012,'steel',W,'jadem',n=14,prof=PR([0,.4,1],[1,.8,0])));c.P+=gem(o+A(.01,.0,.020),A(0,0,1),A(0,1,0),.022,.030,'gem','gold','rhomb',w=W)
    for i in range(10):u=i/9;c.P.append(link_(W,A(.05*math.sin(u*5),-.52-.035*i,.02*math.cos(u*7)),.0165,'chainm',i%2))
    c.P.append(sp([A(-.02,-.84,.0),A(-.02,-.92,0),A(-.02,-1.02,0)],.026,.026,'steel',W,n=10,prof=PR([0,.3,1],[.5,1,0])));wpn(c,'R',True)
    def ck(W,i):return[link_(W,A(0,-.075+.030*j,0),.022,'chainm',j%2) for j in range(5)]+[sp([[0,.08,0],[0,.12,0],[0,.18,0]],.024,.014,'steel',W,'jadem',n=10,prof=PR([0,.35,1],[.4,1,0]))]
    orbs(c,5,ck,r=.88,y=1.1,sp_=.55,tilt=.30)
mk('cassius','M',('#eafff4','#30d090','#5a7aff'),'#40d8a0','#d0ffe8',dict(eyeh=.70,browang=.32,browth=1.25,tilt=.013),dict(iris='#38d898',iris2='#f0fff4',brow='#0c1a16',lips='#9a6860',shad=.45,shadow='#143a30',contour=.88,emit=2.6),'#dcbca4',dict(main='#28343a',mainm=.92,mainr=.24,gold='#b8c0a8',goldr=.2,suit='#0a0e0e',cloth='#12201e',lining='#1c6a50',gem='#30f0a0',gemk=3.,glow='#b0ffe0',boot='#0c1212',glove='#0c1212',leather='#1c1a14',steel='#dcf0ea',jadem=dict(c='#38e8a0',metal=.3,rough=.1,coat=1.,emit=1.,ec='#10c878'),chainm=dict(c='#8a948e',metal=1.,rough=.26),sash=SM('#1c7a5a',.5,sheen=.8),shirt=SM('#101816',.6,sheen=.5)),[('shade',('#1c302c','#10201c','#060e0c'),'#50b890','feath',dict(n=(9,13),k=.35,sheen=.6)),('vest',('#2a3a34','#141e1a'),'#8ad8b0','dia',dict(n=(14,20),k=.4))],f_cassius,hh=1.92,uni=1.07,shoulder=1.22,armT=1.10,curlR=68,curlL=50)
def coral_(W,o,s,m='coralm',seed=1,n=5):
    r=np.random.default_rng(seed);o=np.asarray(o,float);P=[]
    for i in range(n):
        a=(i-(n-1)/2)*.42+r.uniform(-.1,.1);d=A(math.sin(a),math.cos(a),r.uniform(-.2,.2));l=s*(1-.12*abs(i-(n-1)/2));e=o+d*l;P.append(sp([o,o+d*l*.5+A(.02*s,0,0),e],.10*s,.09*s,m,W,n=10,prof=PR([0,.6,1],[1,.7,.45])));P.append(ball(e,.055*s,m,W,8))
        for k in(1,-1):q=o+d*l*.55;v=nrm(d+A(k*.8,.1,0));P.append(sp([q,q+v*l*.18,q+v*l*.34],.06*s,.055*s,m,W,n=7,prof=PR([0,1],[1,.5])));P.append(ball(q+v*l*.34,.036*s,m,W,8))
    return P
def f_thalia(c):
    dress(c,'scal','pearl',top=.038);sk2(c,'tide','lining',y1=-.03,ys=.03,fl=.66,fw=14,fm='scal');blt(c,'gold');limbs(c,'gold','scal',claw=0,heel=.052,knee=False,thigh=True);pads(c,.70,2,'pearlm',(),'gold',tilt=10)
    h=sF(c,('#08403c','#20a898','#b8fff0'),L=.98,part=1,ye=.052,seed=141,wave=.070,wf=2.2)
    for az,e,s in((66,42,.115),(-66,42,.115),(82,30,.080),(-82,30,.080)):
        p,d=h.scalp(az,e,.026);c.P+=coral_('head',p,s,seed=int(abs(az)),n=3)
    X=np.linspace(-66,66,15);[c.P.append(ball(h.scalp(x,45-6*(abs(x)/66)**2,.034)[0],.0085 if i!=7 else .015,'pearlm','head',10)) for i,x in enumerate(X)]
    a=np.linspace(-60,60,17);[c.P.append(ball(c.T(np.array([x]),np.array([c.Lv['sh']-.030-.055*math.cos(x*D2*1.4)]),.020)[0],.0095,'pearlm','chest',10)) for x in a]
    W='@weapon';o=pole(c,1.62,.0125,'gold')
    for k in(-1,0,1):c.P.append(sp([o,o+A(k*.10,.05,0),o+A(k*.115,.18,0),o+A(k*.085,.34+(.10 if k==0 else 0),0)],.024,.014,'aqua',W,'gold',n=20,prof=PR([0,.4,.8,1],[.6,.8,1.1,0])))
    c.P+=coral_(W,o+A(0,-.05,.0),.10,seed=7,n=3);c.P.append(ball(o+A(0,.03,.022),.026,'pearlm',W,14));wpn(c,'R',True)
    def sh_(W,i):return coral_(W,(0,-.05,0),.12,seed=i+3,n=3) if i%2 else [ball((0,0,0),.040,'pearlm',W,16),ring3(.062,.005,'gold',30,w=W,M=rotx(.8))]
    orbs(c,6,sh_,r=.88,y=1.15,sp_=.42,tilt=.28)
mk('thalia','F',('#effffc','#20c8b8','#ff8a78'),'#30d8c8','#ffd8cc',dict(eyeh=.86,browang=.18,tilt=.013,smile=.10),dict(iris='#20c8b8',iris2='#fff4e8',brow='#0c4a44',lips='#d05858',shad=.55,shadow='#1c8a80',blush=.16,contour=.5,emit=2.),'#f0d0bc',dict(main='#1c7a78',mainm=.8,mainr=.2,gold='#f4cc98',goldr=.14,suit='#08201e',cloth='#0e4a48',lining='#ffc4b0',gem='#ff7a68',gemk=2.4,glow='#d0fff4',boot='#0e4a48',glove='#0e4a48',leather='#0e4a48',pearl=SM('#fff0e8',.3,sheen=1.),coralm=dict(c='#ff7a68',rough=.4,coat=.5,emit=.25,ec='#ff4a38'),pearlm=dict(c='#fff4ee',metal=.2,rough=.10,coat=1.,emit=.15,ec='#ffd8d0'),aqua=dict(c='#8affee',metal=.4,rough=.08,coat=1.,emit=.5,ec='#18c0b0')),[('tide',('#e8fff8','#78e0d4','#18807c','#04302e'),'#ffd8b0','dia',dict(n=(9,13),k=.3,sheen=1.)),('scal',('#1c9a90','#0c4a48'),'#a8fff0','dia',dict(n=(16,24),k=.5,sheen=.9))],f_thalia,hh=1.77,uni=1.0)
def crane_(W,s=1.,m='paperw',e='paperr'):
    F=[]
    def tri(P,mm):
        v=np.array(P,float)*s;return sp([v[0],(v[0]+v[1]+v[2])/3*.6+v[0]*.4,(v[1]+v[2])/2],np.linalg.norm(v[1]-v[2])*.5,.004*s,mm,W,n=8,ref=nrm(np.cross(v[1]-v[0],v[2]-v[0])),prof=PR([0,1],[.04,1]))
    def fl(P,mm):  # mặt giấy phẳng hai phía
        v=np.array(P,float)*s;n=nrm(np.cross(v[1]-v[0],v[2]-v[0]));k=len(v);V_=np.vstack([v+n*.0015,v-n*.0015]);t=[[0,i,i+1] for i in range(1,k-1)]+[[k,k+i+1,k+i] for i in range(1,k-1)];return Part(V_,np.array(t),mm,None,W)
    for k in(1,-1):F+=[fl([(k*.005,.0,.075),(k*.20,.135,.030),(k*.235,.155,-.045),(k*.005,.010,-.075)],m),fl([(k*.150,.098,.043),(k*.202,.138,.031),(k*.237,.158,-.045),(k*.172,.115,-.056)],e),fl([(0,-.045,0),(k*.030,.008,.085),(k*.030,.012,-.085)],m),fl([(k*.024,.006,.070),(0,-.012,.090),(0,.125,.185)],m),fl([(0,.125,.185),(k*.014,.100,.166),(0,.088,.232)],e),fl([(k*.024,.008,-.070),(0,-.012,-.090),(0,.110,-.215)],m)]
    return F
def f_barnaby(c):
    suit(c,'shirt','origa',lin='lining',y1=.0,vest='vest',fl=.50);col(c,'origa','lining',.10,44,.07);blt(c,'sash',h=.072);limbs(c,'gold','leather',claw=0,heel=.026,glove='glove',ks=.012,knee=False);cp(c,'cape','lining',y1=.10,flare=.52)
    sM(c,('#3a2c20','#a88860','#f4e4c0'),L=.24,part=1,ye=.050,seed=151,wave=.026,up=.6)
    P0=len(c.P);p=c.T(np.array([-34.]),np.array([c.Lv['sh']+.02]),.070)[0];c.P+=[xf(x,np.eye(3),p) for x in crane_('chest',.55)]
    W='@weapon'  # quạt giấy lớn gập nan
    for i in range(11):
        a=(i-5)*13*D2;d=A(math.sin(a),math.cos(a),0);o=A(0,.06,.002*i);c.P.append(sp([o,o+d*.24,o+d*.47],.054,.004,'paperw' if i%2 else 'paperr',W,'gold',n=12,ref=nrm(A(.25 if i%2 else -.25,0,1)),prof=PR([0,1],[.10,1])))
    c.P+=[tube(np.array([[0,-.12,0],[0,.07,0]]),.012,'leather',raw_=True,k=10,w=W),ball(A(0,.06,.02),.017,'gold',W,12)];wpn(c)
    orbs(c,7,lambda W,i:crane_(W,.78,'paperw' if i%2 else 'paperr','paperr' if i%2 else 'paperw'),r=.92,y=1.25,sp_=.55,tilt=.32)
mk('barnaby','M',('#fffaf0','#ff6a50','#5ab0e8'),'#ff7a60','#fff4e4',dict(eyeh=.80,browang=.10,browth=1.0,tilt=.008,smile=.22),dict(iris='#4a9ad8',iris2='#f4fcff',brow='#6a5030',lips='#b07060',shad=.18,blush=.10,contour=.66,emit=1.4),'#f2d6c0',dict(main='#8a6a48',mainm=.8,mainr=.25,gold='#e0b870',goldr=.18,suit='#1c1814',cloth='#e8dcc4',lining='#e0503c',gem='#4ab0f0',gemk=2.2,glow='#fff0d8',boot='#3a2418',glove='#f4ead8',leather='#4a2e1c',cape='#d8c8a8',sash=SM('#d84434',.45,sheen=.8),paperw=dict(c='#fffaf0',rough=.75,emit=.12,ec='#fff0d8'),paperr=dict(c='#ec4c38',rough=.7,emit=.12,ec='#ff4028'),shirt=SM('#fbf6ea',.6,sheen=.5)),[('origa',('#fbf4e4','#ecdcc0','#c8a880'),'#d84a38','dia',dict(n=(6,9),k=.35,sheen=.5)),('vest',('#2a6a9a','#143a5a'),'#f4e4c0','dia',dict(n=(12,18),k=.4))],f_barnaby,hh=1.88,uni=1.05,shoulder=1.14,armT=1.0,curlR=64,curlL=32)
def shroom_(W,o,s,m='capm',tl=0.):
    o=np.asarray(o,float);R=.075*s;pr=[(0,.105*s),(R*.45,.097*s),(R*.82,.070*s),(R,.034*s),(R*.94,.022*s),(R*.30,.036*s)];q=[lathe([(0,-.055*s),(.024*s,-.050*s),(.017*s,0),(.019*s,.040*s)],'stemm',14,o=o,w=W),lathe(pr[::-1],m,22,o=o,w=W)]
    for i in range(7):a=i*2.4;r=R*(.25+.55*((i*37)%10)/10);y=np.interp(r,[0,R*.45,R*.82,R],[.106*s,.098*s,.071*s,.036*s]);q.append(ball(o+A(math.cos(a)*r,y,math.sin(a)*r),.0085*s,'glow',W,8))
    return q
def f_ottilie(c):
    dress(c,'mossv','barkv',top=.034);sk2(c,'fern','lining',y1=.10,ys=.17,fl=.56,fw=14,fm='mossv');blt(c,'leather',h=.048);limbs(c,'leather','leather',claw=0,heel=.036,thigh=False,glove='glove');slv(c,'white','lining',t0=.02,L=.24,D=.34)
    h=sF(c,('#3a1c10','#a05028','#ffc080'),L=.66,part=-1,ye=.054,seed=161,wave=.070,wf=2.6);H=c.H
    # mũ nấm lớn, rủ mềm
    f=lambda u,v:H+np.stack([np.sin(u*TAU)*(.265*np.sin(np.clip(v,0,1)*1.62)**.85),.262-.150*np.clip(v,0,1)**2.1+.010*np.sin(u*TAU*3)*v**3,np.cos(u*TAU)*(.265*np.sin(np.clip(v,0,1)*1.62)**.85)-.030],-1)
    c.P.append(plate(f,'capm','capm',tw=0,th=.012,nu=72,nv=20,out='y',back=True,backmat='gillm',w='head',name='hat'))
    g=np.random.default_rng(5)
    for i in range(24):u,v=g.uniform(0,1),g.uniform(.15,.88);p=f(np.array([u]),np.array([v]))[0];c.P.append(ball(p+A(0,.002,0),float(g.uniform(.008,.021)),'spotm','head',10))
    for k,a in((1,30),(1,-14),(-1,20)):p=c.T(np.array([k*60.+a]),np.array([c.y+.006]),.070)[0];c.P+=shroom_('hips',p,.55,'capm' if k>0 else 'capb')
    W='@weapon';o=pole(c,1.42,.0150,'woodm',True);c.P+=shroom_(W,o+A(0,.045,0),1.7)+shroom_(W,o+A(.085,-.02,.01),.75,'capb')+shroom_(W,o+A(-.075,-.05,.01),.60,'capb');wpn(c,'R',True)
    orbs(c,6,lambda W,i:shroom_(W,(0,-.02,0),1.05 if i%2 else .85,'capm' if i%2 else 'capb'),r=.88,y=1.05,sp_=.5,tilt=.28)
mk('ottilie','F',('#fff8e8','#ff6a48','#7ae070'),'#ff7a50','#d8ffb0',dict(eyeh=.98,browang=.04,tilt=.006,smile=.28),dict(iris='#6ab848',iris2='#f8ffd8',brow='#6a3018',lips='#c86058',shad=.25,shadow='#a05030',blush=.24,contour=.4,emit=1.3),'#fbe0d0',dict(main='#6a4a28',mainm=.6,mainr=.35,gold='#d8b060',goldr=.24,suit='#1c1810',cloth='#3a4a20',lining='#ffe8c0',gem='#8af060',gemk=2.4,glow='#f0ffc0',boot='#4a2c18',glove='#6a4428',leather='#5a3620',white=SM('#fbf4e4',.6,sheen=.7),barkv=SM('#8a5a30',.55,sheen=.5),capm=dict(c='#d83c24',rough=.35,coat=.6),capb=dict(c='#4a9ad8',rough=.3,coat=.6,emit=.35,ec='#2a80e0'),gillm=dict(c='#f0dcc0',rough=.8),stemm=dict(c='#f8ecd4',rough=.7),spotm=dict(c='#fff4e0',rough=.6),woodm=dict(c='#5a3a20',rough=.8)),[('fern',('#e8f0b8','#8ab848','#3a6a24','#14300c'),'#fff0b0','feath',dict(n=(8,12),k=.35,sheen=.8)),('mossv',('#4a7a30','#24441a'),'#c8e080','feath',dict(n=(10,14),k=.4,sheen=.7))],f_ottilie,hh=1.62,uni=.96)
for k_ in('severin','cassius','thalia','barnaby','ottilie'):open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q26 import *\nfrom q26 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
