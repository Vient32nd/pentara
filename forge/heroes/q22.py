"""q22.py: Ilaria, người giữ gương (ảo ảnh); Kai, người đưa thư nhanh nhất"""
from q12 import *
import q12 as _q
def mirror_(W,o,s=1.):
    o=np.asarray(o,float);P=[ring3(.095*s,.011*s,'gold',56,w=W,o=o),ring3(.078*s,.0035*s,'glow',48,w=W,o=o+A(0,0,.004))]
    P.append(sp([o+A(0,-.080*s,0),o,o+A(0,.080*s,0)],.078*s,.004,'glassm',W,n=24,prof=PR([0,.15,.5,.85,1],[.1,.75,1,.75,.1])))
    for i in range(8):
        a=i/8*2*math.pi+math.pi/8;d=A(math.sin(a),math.cos(a),0);P.append(sp([o+d*.098*s,o+d*.125*s,o+d*(.175 if i%2 else .150)*s],.011*s,.005,'gold',W,n=8,prof=PR([0,.3,1],[1,.8,0])))
    P+=gem(o+A(0,.104*s,.008),A(0,0,1),A(0,1,0),.012*s,.018*s,'gem','gold','drop',w=W);return P
def shard_(W,i,o=(0,0,0)):
    o=np.asarray(o,float);return[sp([o+A(-.01,-.09,0),o+A(.018,-.01,0),o+A(-.008,.10,0)],.038,.004,'glassm',W,n=14,prof=PR([0,.35,1],[0,1,0])),sp([o+A(-.01,-.09,0),o+A(.022,-.01,.002),o+A(-.008,.10,0)],.0036,.0036,'glow',W,n=14)]
def f_ilaria(c):
    dress(c,'mist','silk',top=.042);b=c.b
    sk2(c,'veil','lining',y1=-.02,ys=.04,fl=.66,fw=15,fm='mist')
    blt(c,'gold');limbs(c,'metal','silk',claw=.010,heel=.058,knee=False,thigh=True)
    h=hF(c,('#4a3a6a','#b8a8e8','#ffffff'),L=.90,wave=.045,wf=2.0,bang='curtain');tiara(c,h,5,.085,'gold',64)
    for k in(1,-1):
        p=c.T(np.array([k*84.]),np.array([c.Lv['sh']+.022]),.045)[0]
        for i in range(3):d=nrm(A(k*(.95-.2*i),.55+.25*i,-.18-.14*i));c.P.append(sp([p,p+d*.10,p+d*(.24-.03*i)],.034,.004,'glassm','chest',n=12,prof=PR([0,.35,1],[.6,1,0])))
    W='@weapon';c.P+=grip(.17,.0125,'metal','gold')+mirror_(W,(0,.235,0),1.0);wpn(c)
    orbs(c,6,lambda W,i:shard_(W,i),r=.84,y=1.15,sp_=.45,tilt=.30)
mk('ilaria','F',('#f4f0ff','#8a7aff','#4affe0'),'#9a8aff','#8afff0',dict(eyeh=.90,browang=.20,tilt=.013,smile=.14),dict(iris='#40e8d8',iris2='#e8ffff',brow='#3a2c5a',lips='#b04a80',shad=.75,shadow='#6a5ac8',blush=.14,contour=.5,emit=2.2),'#fbece8',dict(main='#6a5ab8',mainm=.8,mainr=.2,gold='#e8e4f8',goldr=.14,suit='#1a1630',cloth='#3a2c7a',lining='#8af0e0',gem='#40ffe0',gemk=2.4,glow='#c8fff8',boot='#2a2250',glove='#e8e4f8',leather='#2a2250',steel='#eef4ff',glassm=dict(c='#bff4ff',metal=.6,rough=.04,coat=1.,emit=.45,ec='#5ac8e8'),silk=SM('#4a3a9a',.3,sheen=.9),mist=SM('#2a2060',.34,sheen=.9)),[('veil',('#e8e0ff','#9a86e8','#4a38a0','#181040'),'#b8fff4','dia',dict(n=(9,13),k=.4,sheen=1.))],f_ilaria,hh=1.74,uni=1.0)
def f_kai(c):
    suit(c,'shirt','teal',lin='lining',y1=c.y-.06,cuff='leather',vest='vest',fl=.20)
    col(c,'teal','lining',.075,40,.06);blt(c,'metal',h=.044);limbs(c,'metal','teal',claw=0,heel=.028,glove='glove',ks=.020,thigh=False)
    scarf(c.b,c.P,c.T,c.Lv,'sash',r=.020,n=2,tails=((-1,.72,.056),(1,.56,.050)),back=True)
    H=c.H;h=hM(c,('#5a6478','#d0dcf0','#ffffff'),L=.13,w=.0160,grav=.01,wave=.004,up=1.35,back=-.9,bk=-.1,sp=.55,bang=fringe(.048,.012,8,.062))
    # kính chắn gió đẩy lên trán
    for k in(1,-1):
        p,d=h.scalp(k*17,30,.030);M=align(d,A(0,1,0));c.P+=[ring3(.030,.0065,'metal',36,w='head',o=p,M=M),ring3(.022,.0022,'glow',30,w='head',o=p+d*.002,M=M)]
    X=np.linspace(-95,95,48);c.P.append(tube(np.array([h.scalp(x,29,.024)[0] for x in X]),.0085,'leather',raw_=True,k=8,flat=.5,w='head'))
    # túi thư đeo chéo
    t=np.linspace(0,1,40);sh=c.Lv['sh'];c.P.append(tube(c.T(-44+84*t,(sh+.012)*(1-t)+(c.y+.02)*t,.040),.017,'leather',raw_=True,k=9,flat=.3,w='chest'))
    for s_,W in((1,'@weapon'),(-1,'@weapon2')):
        c.P+=grip(.14,.0125,'leather','gold')if False else []
        c.P+=[tube(np.array([[0,-.09,0],[0,.06,0]]),.0135,'leather',raw_=True,k=10,w=W),ball(A(0,-.10,0),.018,'metal',W,10),blade_(A(0,.07,0),A(0,1,0),.36,.030,.008,'steel',W,'glow')]+gem(A(0,.065,.014),A(0,0,1),A(0,1,0),.012,.016,'gem','metal','rhomb',w=W)
    wpn(c,'R',False);wpn(c,'L',False,'weapon2')
    orbs(c,3,lambda W,i:[sp([[-.06,-.01,0],[0,.008,0],[.07,0,0]],.028,.006,'glow' if i==1 else 'metal',W,n=12,prof=PR([0,.4,1],[0,1,0]))],r=.70,y=.55,sp_=1.4,tilt=.10)
mk('kai','M',('#f4fffc','#2ad8c0','#ffb04a'),'#2ad8c0','#c8fff4',dict(eyeh=.76,browang=.34,browth=1.20,tilt=.010,smile=.10),dict(iris='#20c8b0',iris2='#e0fff8',brow='#4a5468',lips='#a86a5c',shad=.20,contour=.80,emit=1.8),'#e8bc9a',dict(main='#d8dee8',mainm=.95,mainr=.18,gold='#c8d0dc',goldr=.16,suit='#10202a',cloth='#0e3a40',lining='#ff9a3a',gem='#2affd8',gemk=2.6,glow='#b0fff0',boot='#e8ecf0',glove='#10181e',leather='#3a2418',steel='#eef8ff',shirt=SM('#e8ecee',.55,sheen=.5),sash=SM('#ff8a24',.45,sheen=.8)),[('teal',('#1aa898','#0e6a68','#08383c'),'#e8fff8','dia',dict(n=(12,18),k=.3,sheen=.6)),('vest',('#1c2a34','#0c141c'),'#2ad8c0','dia',dict(n=(14,20),k=.4))],f_kai,hh=1.82,uni=1.04,shoulder=1.16,armT=1.0,curlR=72,curlL=72)
for k_ in('ilaria','kai'):open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q22 import *\nfrom q22 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
