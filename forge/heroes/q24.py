"""q24.py: Lysander công tước băng, Selene trăng khuyết, Rosalind gai hồng, Zane lôi thương, Nadia quạt lửa"""
from softhair import *
import q12 as _q
from q21 import crown_
TAU=2*math.pi
def loop_(c,n=2,m='gold',y=.03,z=.046):
    for j in range(n):
        for k in(1,-1):
            X=np.linspace(0,1,24);c.P.append(tube(c.T(k*(52-42*X),c.Lv['sh']+.006-(y+.035*j)*np.sin(X*math.pi)-.05*X,z),.0034,m,raw_=True,k=6,w='chest'))
def f_lysander(c):
    suit(c,'shirt','frost',lin='lining',y1=-.02,vest='vest',fl=.52)
    pads(c,.92,2,'metal',(-20,12),'ice',L=.13,tilt=12);blt(c,'metal',h=.048);limbs(c,'metal','leather',claw=0,heel=.030,glove='glove',ks=.020)
    cp(c,'cape','lining',y1=.02,flare=.58);fur(c,'furw',n=60,L=.062,r=.060);fur(c,'furw',n=54,L=.050,r=.074,seed=4);loop_(c,2,'gold')
    sM(c,('#6a86b8','#c8dcf4','#ffffff'),L=.72,part=-1,ye=.052,seed=11,line='fem',wave=.022,up=.45,back=-.5)
    q=c.T(np.array([0.]),np.array([c.Lv['sh']-.030]),.060)[0];c.P+=gem(q,A(0,0,1),A(0,1,0),.017,.026,'gem','gold','drop',w='chest')
    o=pole(c,1.72,.0125,'metal');W='@weapon'
    c.P.append(blade_(o,A(0,1,0),.46,.044,.013,'iceb',W,'gold'));c.P+=gem(o+A(0,.005,.016),A(0,0,1),A(0,1,0),.020,.030,'gem','gold','rhomb',w=W)
    for k in(1,-1):
        for l,y in((.24,.03),(.15,-.03)):c.P.append(blade_(o+A(0,y,0),A(k*.75,.75,0),l,.026,.009,'iceb',W,'gold',bend=k*-.5))
    wpn(c,'R',True)
    orbs(c,5,lambda W,i:[sp([[0,-.10,0],[0,0,0],[0,.15,0]],.028,.028,'iceb',W,n=8,prof=PR([0,.35,1],[0,1,0])),sp([[.02,-.06,0],[.045,.01,0],[.06,.07,0]],.014,.014,'ice',W,n=7,prof=PR([0,.4,1],[0,1,0]))],r=.88,y=1.15,sp_=.35,tilt=.25)
mk('lysander','M',('#f0f8ff','#5ab4ff','#c8e8ff'),'#6ac0ff','#e8f8ff',dict(eyeh=.70,browang=.24,browth=1.0,tilt=.014),dict(iris='#4ab0f0',iris2='#f0fcff',brow='#7088b0',lips='#a87078',shad=.35,shadow='#4a6a9a',contour=.75,emit=2.2),'#f2dcd2',dict(main='#5a7aa8',mainm=.9,mainr=.18,coat=1.,gold='#dce4f4',goldr=.14,suit='#101828',cloth='#1c2c4c',lining='#8ac4f0',gem='#3aa8ff',gemk=2.6,glow='#c8f0ff',boot='#141e34',glove='#eef4fc',leather='#1c2844',steel='#e8f4ff',iceb=dict(c='#a8dcff',metal=.35,rough=.05,coat=1.,emit=.55,ec='#3a9cf0'),ice=dict(c='#d0f0ff',metal=.2,rough=.05,coat=1.,emit=.5,ec='#6ac4ff'),furw=SM('#f0f4fc',.8,sheen=1.),cape='#1a2c54',shirt=SM('#e8f0fa',.5,sheen=.6)),[('frost',('#34508a','#203464','#101c3c'),'#c8dcf8','dia',dict(n=(9,13),k=.4,sheen=.8)),('vest',('#e0ecfa','#a8c0e0'),'#5a80b8','dia',dict(n=(14,20),k=.4))],f_lysander,hh=1.94,uni=1.08,shoulder=1.20,armT=1.0,curlR=72,curlL=40)
def cres(W,o,R,w=.05,m='moon',e='gold',a0=-150,a1=150,th=.012,M=None):
    a=np.linspace(a0,a1,60)*D2;C=np.stack([np.sin(a)*R,np.cos(a)*R,0*a],1);C=C@(np.eye(3) if M is None else M).T+np.asarray(o);n=(np.zeros(3)+A(0,0,1))@(np.eye(3) if M is None else M).T
    return sp(C,w,th,m,W,e,n=56,ref=n,prof=PR([0,.5,1],[.04,1,.04]))
def f_selene(c):
    dress(c,'night','silk',top=.040);sk2(c,'veil','lining',y1=-.03,ys=.03,fl=.62,fw=14,fm='night')
    blt(c,'gold');limbs(c,'gold','night',claw=0,heel=.058,knee=False,thigh=True);slv(c,'veil','lining',t0=.02,L=.28,D=.38)
    h=sF(c,('#14103a','#3a3490','#c0c8ff'),L=.98,ye=.054,seed=21,mid=True,wave=.050)
    X=np.linspace(-82,82,48);c.P.append(tube(np.array([h.scalp(x,40-7*(abs(x)/82)**2,.036)[0] for x in X]),.0050,'gold',raw_=True,k=8,flat=.6,w='head'))
    p,d=h.scalp(0,46,.044);c.P.append(cres('head',p+A(0,.045,0),.044,.013,'moon','gold',30,330,.006));c.P+=gem(p+A(0,-.004,.006),A(0,0,1),A(0,1,0),.011,.017,'gem','gold','drop',w='head')
    # vầng trăng lớn sau lưng
    o=A(0,c.Lv['chest']+.24,-.28);c.P.append(cres('@halo',o,.46,.075,'moon','gold',35,325,.012));c.P.append(ring3(.37,.0035,'glow',90,w='@halo',o=o))
    for i in range(8):a=(i/8*360+22)*D2;c.P.append(ball(o+A(math.sin(a)*.37,math.cos(a)*.37,0),.013,'gem' if i%2 else 'glow','@halo',10))
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.10)
    W='@weapon';o=pole(c,1.60,.0115,'gold');c.P.append(cres(W,o+A(0,.17,0),.17,.040,'moon','gold',-140,140,.012,M=rotz(math.pi) if 'rotz' in globals() else None));c.P+=[ball(o+A(0,.17,0),.040,'glow',W,18),ring3(.062,.004,'gold',40,w=W,o=o+A(0,.17,0))];wpn(c,'R',True)
    orbs(c,5,lambda W,i:[cres(W,(0,0,0),.060,.018,'moon','gold',30,330,.006),ball((0,0,0),.014,'glow',W,10)],r=.88,y=1.2,sp_=.40,tilt=.28)
mk('selene','F',('#eef0ff','#6a78ff','#ffe8b0'),'#8a94ff','#fff0c8',dict(eyeh=.86,browang=.18,tilt=.013,smile=.08),dict(iris='#8a9cff',iris2='#fff4d8',brow='#1c1848',lips='#b0506c',shad=.65,shadow='#4a40a0',blush=.12,contour=.5,emit=2.2),'#fae6de',dict(main='#2a2870',mainm=.8,mainr=.2,gold='#f0d490',goldr=.14,suit='#0e0c26',cloth='#1c1a50',lining='#c8ccff',gem='#7a90ff',gemk=2.6,glow='#fff2cc',boot='#1a1848',glove='#1a1848',leather='#1a1848',moon=dict(c='#fff0c8',metal=.5,rough=.12,coat=1.,emit=.75,ec='#e8c070'),silk=SM('#e4e4ff',.3,sheen=.9),night=SM('#1a1850',.32,sheen=.9)),[('veil',('#d8dcff','#6a70d0','#282a80','#0e0e34'),'#fff0c0','dia',dict(n=(9,13),k=.35,sheen=1.))],f_selene,hh=1.76,uni=1.0)
def f_rosalind(c):
    suit(c,'shirt','rose_',lin='lining',y1=.04,vest='vest',fl=.50);sk2(c,'petal','lining',y1=.10,ys=.18,fl=.46,two=False)
    pads(c,.70,2,'gold',(),'gold',tilt=10,side='L');blt(c,'leather',h=.046);limbs(c,'gold','leather',claw=0,heel=.050,thigh=True,glove='glove',ks=.016);loop_(c,2,'gold')
    h=sF(c,('#5a0c14','#c02c34','#ff9a80'),L=.62,part=1,ye=.050,seed=31,wave=.055,wf=2.1)
    for az,e,s in((58,44,.036),(74,34,.026),(44,56,.024)):
        p,d=h.scalp(az,e,.034);c.P+=flower(p,s,'petal2','petal','head',6,'gold',M=align(d,A(0,1,0)))
    q=c.T(np.array([0.]),np.array([c.Lv['sh']+.004]),.056)[0];c.P+=flower(q,.034,'petal2','petal','chest',6,'gem')
    W='@weapon';c.P+=[tube(np.array([[0,-.11,0],[0,.09,0]]),.0115,'leather',raw_=True,k=10,w=W),ball(A(0,-.125,0),.018,'gold',W,12),blade_(A(0,.10,0),A(0,1,0),1.06,.0150,.0085,'rapm',W,'gold')]
    a=np.linspace(0,1,40)
    for k in(0,1,2):t=a*math.pi;c.P.append(tube(np.stack([np.sin(t)*.074*math.cos(k*.8-.8),-.10+.20*a,np.sin(t)*.074*math.sin(k*.8-.8)+.0*a],1)@roty(0.).T,.0048,'gold',raw_=True,k=7,w=W))
    X=a*TAU*2.4;c.P.append(tube(np.stack([np.sin(X)*.026*(1-.6*a),.12+.52*a,np.cos(X)*.026*(1-.6*a)],1),.0042,'vine',raw_=True,k=6,w=W));c.P+=flower(A(0,.115,.020),.034,'petal2','petal',W,6,'gem');wpn(c,'R',False)
    orbs(c,6,lambda W,i:flower(np.zeros(3),.046 if i%2 else .036,'petal2','petal',W,6,'gem'),r=.86,y=1.15,sp_=.45,tilt=.30)
mk('rosalind','F',('#fff0ea','#ff4a58','#ffd090'),'#ff5060','#ffd8c0',dict(eyeh=.84,browang=.30,tilt=.014,smile=.10),dict(iris='#3aa868',iris2='#e8ffd8',brow='#5a1418',lips='#b83848',shad=.45,shadow='#8a3040',blush=.14,contour=.55,emit=1.7),'#fae0d2',dict(main='#7a1420',mainm=.85,mainr=.2,gold='#f0c878',goldr=.14,suit='#1a0c10',cloth='#6a1420',lining='#f0c8a8',gem='#ff3a50',gemk=2.4,glow='#ffc8b0',boot='#2a1014',glove='#f6ece4',leather='#3a141a',steel='#f8f4ff',rapm=dict(c='#fff4f0',metal=.6,rough=.12,coat=1.,emit=.45,ec='#e0b8c0'),petal=SM('#a81828',.4,sheen=1.),petal2=SM('#e8384a',.4,sheen=1.),vine=SM('#2a6a34',.5,sheen=.4),shirt=SM('#fbf4ea',.5,sheen=.6)),[('rose_',('#fbf2e6','#ecd8c4','#c8a088'),'#c8404c','rose',dict(n=(8,11),k=.35,sheen=.8)),('vest',('#8a1a28','#4a0a14'),'#f0c878','dia',dict(n=(14,20),k=.45))],f_rosalind,hh=1.77,uni=1.02)
def bolt_(W,o,s,m='glow',fl=1):
    o=np.asarray(o,float);Z=[(0,1.),(-.28,.12),(.06,.16),(-.10,-1.),(.30,-.02),(-.02,-.06),(.22,1.)];q=[]
    for z in(1,-1):
        v=np.array([[0,0,z*.012*s*3]]+[[x*s*fl,y*s,z*.004*s] for x,y in Z]);t=[[0,1+i,1+(i+1)%7] for i in range(7)];q.append(sp([o+A(.10*s*fl,s,0),o+A(-.04*s*fl,.08*s,0),o+A(.10*s*fl,.04*s,0),o+A(-.06*s*fl,-s,0)],.17*s,.05*s,m,W,n=22,prof=PR([0,.45,.55,1],[.75,1,.9,0])))
        break
    return q
def f_zane(c):
    suit(c,'shirt','storm',lin='lining',y1=.10,vest='vest',fl=.46)
    pads(c,1.02,3,'metal',(-18,14),'volt',L=.12,tilt=15);blt(c,'leather',h=.054);limbs(c,'metal','metal',claw=.008,heel=.026,thigh=True,ks=.024)
    col(c,'storm','lining',.10,46,.07);scarf(c.b,c.P,c.T,c.Lv,'sash',.018,1,tails=((-1,.74,.054),(-1.25,.58,.044)),back=True)
    sM(c,('#1c1408','#5a4018','#f0c860'),L=.15,part=1,ye=.044,seed=41,wave=.018,up=.9,sp=.8)
    for k in(1,-1):
        for y in(0,.075,.15):q=c.T(np.array([k*22.]),np.array([c.Lv['chest']+.02-y]),.058)[0];c.P.append(ring3(.012,.003,'gold',20,w='chest',o=q))
    o=pole(c,1.76,.0135,'metal');W='@weapon'
    c.P.append(blade_(o,A(0,1,0),.40,.036,.013,'steel',W,'volt'));c.P.append(blade_(o+A(.03,-.02,0),A(.80,.60,0),.30,.050,.012,'steel',W,'volt',bend=1.0));c.P.append(blade_(o+A(-.02,-.02,0),A(-.85,.35,0),.17,.028,.010,'steel',W,'volt'))
    c.P+=gem(o+A(0,.0,.018),A(0,0,1),A(0,1,0),.020,.026,'gem','gold','rhomb',w=W);X=np.linspace(0,1,40);c.P.append(tube(np.stack([np.sin(X*26)*.020,o[1]-.02-.42*X,np.cos(X*26)*.020],1),.0036,'glow',raw_=True,k=6,w=W));wpn(c,'R',True)
    orbs(c,4,lambda W,i:bolt_(W,(0,0,0),.105,'volt')+[ball((0,0,0),.022,'glow',W,12)],r=.88,y=1.15,sp_=.7,tilt=.30)
mk('zane','M',('#fffbe0','#ffd020','#4a8aff'),'#ffd030','#fff8c0',dict(eyeh=.74,browang=.34,browth=1.35,tilt=.012,smile=.12),dict(iris='#f0b818',iris2='#fffbd0',brow='#3a2810',lips='#a06850',shad=.25,contour=.90,emit=2.2),'#d8a884',dict(main='#2a3a6a',mainm=.92,mainr=.2,coat=1.,gold='#e8c050',goldr=.16,suit='#0c101c',cloth='#16203c',lining='#e8b820',gem='#ffc81a',gemk=2.8,glow='#fff4a0',boot='#101626',glove='#141a2c',leather='#2a1c10',steel='#eef2ff',volt=dict(c='#ffd838',metal=.3,rough=.10,coat=1.,emit=1.5,ec='#ffb010'),sash=SM('#d89818',.5,sheen=.8),shirt=SM('#141a30',.6,sheen=.5)),[('storm',('#2a3c74','#1a2650','#0c1228'),'#e8c050','dia',dict(n=(10,14),k=.35,sheen=.6)),('vest',('#e0b428','#a87a10'),'#3a2808','dia',dict(n=(14,20),k=.4))],f_zane,hh=1.92,uni=1.09,shoulder=1.28,armT=1.15,chestx=1.05,curlR=72,curlL=50)
def fan_(W,k=1):
    P=[ball(A(0,.10,0),.018,'gold',W,12)]
    for i in range(9):
        a=(i-4)*17*D2;d=A(math.sin(a),math.cos(a),0);o=A(0,.10,.002*i);P+=[sp([o,o+d*.20,o+d*.36],.046,.004,'fanr' if i%2 else 'fang',W,'gold',n=14,ref=A(0,0,1),prof=PR([0,.35,.85,1],[.18,.62,1,.35])),tube(np.array([o+A(0,0,.006),o+d*.355+A(0,0,.006)]),.0032,'gold',raw_=True,k=6,w=W)]+gem(o+d*.350+A(0,0,.008),A(0,0,1),d,.008,.013,'gem','gold','drop',w=W)
    return P+[tube(np.array([[0,-.08,0],[0,.10,0]]),.011,'leather',raw_=True,k=10,w=W)]
def f_nadia(c):
    dress(c,'silkf','silkg',top=.036);sk2(c,'flame_','lining',y1=.02,ys=.10,fl=.60,fw=15,fm='silkg')
    blt(c,'gold',h=.050);limbs(c,'gold','leather',claw=0,heel=.050,knee=False,thigh=False)
    for j in range(3):
        a=np.linspace(-180,180,72);c.P.append(tube(c.T(a,np.full(72,c.y-.035-.020*j)-.010*np.cos(a*D2*8),.060+.004*j),.0030,'gold',raw_=True,k=6,w='body'))
    h=sF(c,('#1a0806','#4a1a0c','#e8783a'),L=.86,part=-1,ye=.050,seed=51,wave=.060,wf=2.4);tiara(c,h,7,.055,'gold',62)
    for k in(1,-1):
        p=c.H+A(k*.088,.010,.010);c.P+=[ring3(.018,.0028,'gold',28,w='head',o=p+A(0,-.016,0))]+gem(p+A(0,-.046,0),A(k,0,.4),A(0,1,0),.008,.014,'gem','gold','drop',w='head')
    c.P+=fan_('@weapon');wpn(c);c.P+=fan_('@weapon2');wpn(c,'L',False,'weapon2')
    orbs(c,5,lambda W,i:[sp([[0,-.09,0],[.022,-.01,0],[-.014,.07,0],[.010,.15,0]],.034,.034,'fire1',W,n=14,prof=PR([0,.3,.7,1],[0,1,.55,0])),ball((0,-.028,0),.024,'glow',W,10)],r=.84,y=1.1,sp_=.6,tilt=.30)
mk('nadia','F',('#fff0dc','#ff6a20','#ffd040'),'#ff7a28','#ffe0a0',dict(eyeh=.86,browang=.26,tilt=.015,smile=.20),dict(iris='#f08a20',iris2='#fff4c0',brow='#2a100a',lips='#b03830',shad=.60,shadow='#8a3018',blush=.14,contour=.6,emit=1.9),'#e0b090',dict(main='#8a2a10',mainm=.85,mainr=.2,gold='#f8c850',goldr=.13,suit='#1c0c08',cloth='#7a2010',lining='#ffc050',gem='#ff4a18',gemk=2.6,glow='#ffe080',boot='#3a140a',glove='#3a140a',leather='#3a140a',silkf=SM('#c03418',.34,sheen=1.),silkg=SM('#f0a030',.34,sheen=1.),fanr=dict(c='#ff4a1c',metal=0,rough=.4,emit=.5,ec='#e02a08'),fang=dict(c='#ffc040',metal=0,rough=.4,emit=.5,ec='#f08010'),fire1=dict(c='#ff8a28',rough=.4,emit=1.8,ec='#ff5a10')),[('flame_',('#ffd060','#f07820','#b02c14','#4a0c08'),'#ffe090','dia',dict(n=(9,13),k=.35,sheen=1.))],f_nadia,hh=1.75,uni=1.0)
for k_ in('lysander','selene','rosalind','zane','nadia'):open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q24 import *\nfrom q24 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
