"""q27.py: Gaspard kỳ thủ, Quentin tàu ma, Ingrid chòm sao, Bartholomew thuyền ma, Orsolya rối dây"""
from softhair import *
from q24 import loop_
import q12 as _q
TAU=2*math.pi
def lat(W,o,pr,m,s=1.,n=22,M=None):return lathe([(a*s,b*s) for a,b in pr],m,n,o=np.asarray(o,float),M=M,w=W)
BASE_=[(0,0),(.050,0),(.052,.012),(.044,.020),(.046,.030),(.034,.042)]
PAWN=BASE_+[(.018,.070),(.016,.095),(.028,.102),(.015,.110),(.026,.122),(.030,.138),(.024,.156),(0,.164)]
KING=BASE_+[(.022,.075),(.018,.150),(.036,.160),(.020,.170),(.034,.215),(.030,.222),(0,.232)]
ROOK=BASE_+[(.026,.065),(.024,.115),(.038,.126),(.038,.158),(.026,.158),(.026,.146),(0,.146)]
def f_gaspard(c):
    suit(c,'shirt','chk',lin='lining',y1=-.02,vest='vest',fl=.50);col(c,'chk','lining',.14,46,.09);pads(c,.80,2,'ivory',(),'gold',tilt=11,side='L');pads(c,.80,2,'ebony',(),'gold',tilt=11,side='R');blt(c,'gold',h=.050);limbs(c,'gold','leather',claw=0,heel=.032,glove='glove',ks=.014);cp(c,'cape','lining',y1=.02,flare=.58);loop_(c,2)
    h=sM(c,('#08080c','#22222c','#f4f0e6'),L=.30,part=1,ye=.050,seed=171,wave=.020,up=.6)
    for i in range(9):  # vương miện quân hậu
        x=(i-4)*17;p,d=h.scalp(x,46-5*(abs(x)/70)**2,.034);c.P.append(sp([p,p+A(0,.028,0)+d*.004,p+A(0,.052,0)+d*.010],.013,.007,'ivory' if i%2 else 'ebony','head',n=9,ref=d,prof=PR([0,.6,1],[1,.75,.15])));c.P.append(ball(p+A(0,.058,0)+d*.011,.0085,'gold','head',10))
    W='@weapon';o=pole(c,1.50,.0140,'ebony');c.P+=[ring3(.018,.005,'gold',24,w=W,o=o+A(0,y,0),M=rotx(math.pi/2)) for y in(-.02,-.06,-.45)];c.P.append(lat(W,o+A(0,-.01,0),KING,'ivory',1.35));c.P+=[sp([o+A(0,.30,0),o+A(0,.35,0),o+A(0,.40,0)],.012,.010,'gold',W),sp([o+A(-.032,.362,0),o+A(0,.362,0),o+A(.032,.362,0)],.012,.010,'gold',W)];wpn(c,'R',True)
    orbs(c,6,lambda W,i:[lat(W,(0,-.09,0),[PAWN,ROOK,KING][i%3],'ivory' if i%2 else 'ebony',.95),ring3(.050,.004,'gold',26,w=W,o=(0,-.088,0),M=rotx(math.pi/2))],r=.92,y=1.15,sp_=.35,tilt=.22)
mk('gaspard','M',('#fffaf0','#e8c070','#8090c0'),'#e8d8b0','#ffffff',dict(eyeh=.70,browang=.22,browth=1.1,tilt=.012,smile=.10),dict(iris='#c8a050',iris2='#fffbe8',brow='#101014',lips='#a06c60',shad=.35,contour=.80,emit=1.9),'#ecd2c0',dict(main='#e8e0d0',mainm=.3,mainr=.2,gold='#e8bc60',goldr=.13,suit='#121216',cloth='#1c1c22',lining='#8a1c2c',gem='#d82840',gemk=2.2,glow='#fff4d0',boot='#121216',glove='#f8f4ea',leather='#1c1a1c',cape='#14141a',ivory=dict(c='#fbf2de',rough=.18,coat=1.),ebony=dict(c='#15131a',rough=.12,coat=1.),shirt=SM('#f8f4ea',.5,sheen=.6)),[('chk',('#24242c','#16161c','#0a0a0e'),'#f0e6d0','dia',dict(n=(8,11),k=.8,sheen=.6)),('vest',('#fbf4e4','#d8ccb0'),'#1a1a20','dia',dict(n=(10,15),k=.8))],f_gaspard,hh=1.93,uni=1.07,shoulder=1.18,armT=1.0,curlR=68,curlL=40)
def caphat(c,m,band,badge='gem',y=.0,R=.128):
    H=c.H+A(0,.012+y,-.004);f1=lambda u,v:H+np.stack([np.sin(u*TAU)*(R+.022*np.sin(v*math.pi/2)),.118+.062*v+.018*np.cos(u*TAU)*v,np.cos(u*TAU)*(R+.012+.022*np.sin(v*math.pi/2))-.008],-1)
    c.P.append(plate(f1,m,'gold',tw=.005,th=.006,nu=64,nv=6,sides='tb',out=('c',*(H+A(0,.14,0))),back=True,backmat=m,w='head',name='cap'))
    c.P.append(plate(lambda u,v:H+np.stack([np.sin(u*TAU)*(R+.022)*(1-v),.180+.018*np.cos(u*TAU)*(1-v)+.010*np.sin(v*1.57),np.cos(u*TAU)*(R+.034)*(1-v)-.008],-1),m,m,tw=0,th=.005,nu=64,nv=8,out='y',back=True,backmat=m,w='head',name='captop'))
    c.P.append(plate(lambda u,v:H+np.stack([np.sin((u-.5)*2.0)*(R+.006+.040*v),.124-.022*v,np.cos((u-.5)*2.0)*(R+.016+.066*v)-.008],-1),'visor','gold',tw=.004,th=.005,nu=34,nv=6,sides='b',out='y',back=True,backmat='visor',w='head',name='visor'))
    X=np.linspace(0,TAU,49);c.P.append(tube(H+np.stack([np.sin(X)*(R+.006),.130+0*X,np.cos(X)*(R+.018)-.008],1),.010,band,raw_=True,k=8,flat=.5,w='head'));c.P+=gem(H+A(0,.152,R+.026),A(0,.1,1),A(0,1,0),.017,.020,badge,'gold','oval',w='head')
def lamp_(W,o,s=1.,g='glow'):
    o=np.asarray(o,float);q=[lat(W,o,[(0,-.10),(.055,-.10),(.058,-.086),(.040,-.074)],'gold',s),lat(W,o,[(.040,.062),(.058,.074),(.050,.090),(.022,.104),(0,.110)],'gold',s),ball(o,.034*s,g,W,16),ring3(.030*s,.004*s,'gold',24,w=W,o=o+A(0,.135*s,0))]
    return q+[tube(np.array([o+A(math.sin(a)*.044*s,-.076*s,math.cos(a)*.044*s),o+A(math.sin(a)*.044*s,.066*s,math.cos(a)*.044*s)]),.0042*s,'gold',raw_=True,k=6,w=W) for a in np.arange(6)/6*TAU]
def f_quentin(c):
    suit(c,'shirt','rail',lin='lining',y1=.02,vest='vest',fl=.44);col(c,'rail','lining',.09,42,.05);blt(c,'leather',h=.052);limbs(c,'leather','leather',claw=0,heel=.026,glove='glove',ks=.010,knee=False)
    for k in(1,-1):
        for i in range(4):q=c.T(np.array([k*20.]),np.array([c.Lv['chest']+.045-.062*i]),.058)[0];c.P.append(ball(q,.0105,'gold','body',12))
        X=np.linspace(-1,1,13)
        for u in X:q=c.T(np.array([k*(62+18*u)]),np.array([c.Lv['sh']+.030-.02*u*u]),.046)[0];c.P.append(sp([q,q+A(k*.012,-.026,.006),q+A(k*.014,-.055,.004)],.0065,.0065,'gold','chest',n=7))
    a=np.linspace(0,1,24);c.P.append(tube(c.T(6+30*a,c.Lv['waist']+.05-.055*np.sin(a*math.pi),.060),.0032,'gold',raw_=True,k=6,w='body'))
    sM(c,('#4a5258','#a8b4ba','#f4fcff'),L=.16,part=-1,ye=.040,seed=181,wave=.018,up=.4);caphat(c,'capm_','lining')
    W='@weapon';o=pole(c,1.45,.0135,'ebony');c.P.append(tube(cr([o+A(0,-.02,0),o+A(0,.06,0),o+A(.06,.13,0),o+A(.13,.10,0)],18),.009,'gold',raw_=True,k=8,w=W));c.P+=lamp_(W,o+A(.13,-.07,0),1.15);wpn(c,'R',True)
    def wh(W,i):return lamp_(W,(0,0,0),.75) if i%2 else [ring3(.070,.009,'iron_',40,w=W),ring3(.058,.004,'glow',36,w=W),ball((0,0,0),.017,'gold',W,12)]+[tube(np.array([[0,0,0],[math.sin(a)*.066,math.cos(a)*.066,0]]),.0055,'iron_',raw_=True,k=6,w=W) for a in np.arange(8)/8*TAU]
    orbs(c,5,wh,r=.90,y=1.12,sp_=.45,tilt=.25)
mk('quentin','M',('#f0fffa','#50e0c0','#ffb050'),'#60f0d0','#ffd890',dict(eyeh=.72,browang=.10,browth=1.2,tilt=.008),dict(iris='#50e8c8',iris2='#ffffff',brow='#6a767c',lips='#8a7470',shad=.40,shadow='#2a5a58',contour=.92,emit=3.2),'#d8dcd4',dict(main='#2a3a40',mainm=.8,mainr=.3,gold='#d8a850',goldr=.18,suit='#0c1214',cloth='#142428',lining='#a02c24',gem='#50ffd8',gemk=3.,glow='#b0fff0',boot='#0e1214',glove='#ece8dc',leather='#241a14',capm_=SM('#16303a',.5,sheen=.7),visor=dict(c='#0a0c10',rough=.08,coat=1.),ebony=dict(c='#141214',rough=.16,coat=1.),iron_=dict(c='#3a444a',metal=.95,rough=.3),shirt=SM('#ece8dc',.6,sheen=.5)),[('rail',('#1c4450','#102830','#06141a'),'#c89a48','dia',dict(n=(14,20),k=.18,sheen=.6)),('vest',('#a83428','#5a1812'),'#e8b860','dia',dict(n=(12,18),k=.3))],f_quentin,hh=1.90,uni=1.06,shoulder=1.18,armT=1.02,curlR=68,curlL=40)
def star5(W,o,s,m='starm',M=None):
    o=np.asarray(o,float);P=[ball(o,.30*s,m,W,10)]
    for i in range(8):a=i/8*TAU;d=A(math.sin(a),math.cos(a),0);l=s*(1. if i%2==0 else .5);P.append(sp([o,o+d*l*.4,o+d*l],.20*s,.12*s,m,W,n=7,prof=PR([0,.3,1],[1,.6,0])))
    return P
def f_ingrid(c):
    dress(c,'nightv','goldv',top=.040);sk2(c,'galax','lining',y1=-.03,ys=.03,fl=.70,fw=14,fm='nightv');blt(c,'gold');limbs(c,'gold','nightv',claw=0,heel=.054,knee=False,thigh=False,glove='glove');slv(c,'galax','lining',t0=.02,L=.28,D=.38)
    h=sF(c,('#141c5a','#4a6ae0','#fff0d0'),L=1.0,part=-1,ye=.052,seed=191,wave=.060,wf=1.6)
    r=np.random.default_rng(3);pts=[]
    for i in range(11):
        x=-150+30*i;e=34+16*math.sin(i*1.7);p,d=h.scalp(x,e,.034);pts.append(p);c.P+=star5('head',p,.016 if i%3 else .026)
    c.P+=[tube(np.array([pts[i],pts[i+1]]),.0014,'glow',raw_=True,k=4,w='head') for i in range(10)]
    # vòng thiên cầu sau lưng: ba vòng nghiêng và một chòm sao
    o=A(0,c.Lv['chest']+.26,-.28);c.P+=[ring3(.42,.0085,'gold',90,w='@halo',o=o),ring3(.40,.0055,'gold',80,w='@halo',o=o,M=rotx(1.0)),ring3(.38,.0055,'gold',80,w='@halo',o=o,M=roty(1.0))];K=[(-.30,.10),(-.18,.26),(.02,.20),(.14,.32),(.31,.16),(.24,-.08),(.06,-.02),(-.14,-.10)]
    for i,(x,y) in enumerate(K):c.P+=star5('@halo',o+A(x,y,0),.045 if i%3==0 else .030);x2,y2=K[(i+1)%8];c.P.append(tube(np.array([o+A(x,y,0),o+A(x2,y2,0)]),.0026,'glow',raw_=True,k=5,w='@halo'))
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.07)
    W='@weapon';o=pole(c,1.56,.0115,'gold');c.P+=[ring3(.095,.007,'gold',50,w=W,o=o+A(0,.11,0)),ring3(.092,.005,'gold',50,w=W,o=o+A(0,.11,0),M=roty(1.2)),ring3(.090,.005,'gold',50,w=W,o=o+A(0,.11,0),M=rotx(1.2))]+star5(W,o+A(0,.11,0),.075);wpn(c,'R',True)
    orbs(c,7,lambda W,i:star5(W,(0,0,0),.075 if i%2 else .055)+[ring3(.085,.003,'gold',30,w=W,M=rotx(.9+i))],r=.95,y=1.25,sp_=.40,tilt=.34)
mk('ingrid','F',('#f4f4ff','#6a8aff','#ffe0a0'),'#80a0ff','#ffe8b0',dict(eyeh=.88,browang=.14,tilt=.012,smile=.08),dict(iris='#7a9cff',iris2='#fff4d0',brow='#1c2458',lips='#b85a70',shad=.60,shadow='#3a4ab0',blush=.12,contour=.45,emit=2.6),'#fbe8de',dict(main='#28308a',mainm=.8,mainr=.2,gold='#f4d488',goldr=.13,suit='#0a0c24',cloth='#1a2060',lining='#ffe8b8',gem='#80a8ff',gemk=2.8,glow='#fff4d0',boot='#161c58',glove='#161c58',leather='#161c58',nightv=SM('#161c60',.3,sheen=1.),goldv=SM('#e8c068',.3,sheen=1.),starm=dict(c='#fff4c8',rough=.2,emit=1.8,ec='#ffd870')),[('galax',('#c0d0ff','#4a5ce0','#1c1c80','#070720'),'#fff0b0','sun',dict(n=(9,13),k=.35,sheen=1.))],f_ingrid,hh=1.75,uni=1.0)
def f_barth(c):
    suit(c,'shirt','brig',lin='lining',y1=.0,vest='vest',fl=.52);pads(c,.92,2,'gold',(),'gold',tilt=12);blt(c,'leather',h=.066);limbs(c,'metal','leather',claw=0,heel=.028,thigh=True,ks=.014);cp(c,'cape','lining',y1=.10,flare=.52)
    sM(c,('#0c0806','#3a2014','#c88050'),L=.44,part=-1,ye=.040,seed=201,wave=.040,up=.35,back=-.5);H=c.H+A(0,.006,0)
    # mũ ba góc
    def br(u,v):a=u*TAU;k=np.cos(3*a)*.5+.5;R=.128+(.095+.055*k)*v;return H+np.stack([np.sin(a)*R,.125+(.085*(1-k)**1.2)*v**1.3,np.cos(a)*R*1.05-.006],-1)
    c.P.append(plate(br,'hatm','gold',tw=.007,th=.006,nu=90,nv=10,sides='b',out='y',back=True,backmat='hatm',w='head',name='brim'));c.P.append(plate(lambda u,v:H+np.stack([np.sin(u*TAU)*.128*np.cos(v*1.5)**.5,.122+.092*np.sin(v*1.57)**.8,np.cos(u*TAU)*.136*np.cos(v*1.5)**.5-.006],-1),'hatm','hatm',tw=0,th=.004,nu=48,nv=10,out='y',back=True,backmat='hatm',w='head',name='crown'))
    for j in range(3):p=H+A(-.105,.150,.02-.03*j);c.P.append(sp([p,p+A(-.05,.10,-.05-.02*j),p+A(-.02,.20,-.15-.03*j),p+A(.03,.20,-.26-.03*j)],.030,.004,'plumem','head',n=18,ref=A(1,.2,0),prof=PR([0,.2,.7,1],[.4,1,.9,.1])))
    p=eyemask(c.f,-1,'hatm','gold',inner=None);at=common.facefn(c.f);a=np.linspace(0,TAU,25)[:-1];Q=at(-c.f.ex+.030*np.cos(a),c.f.ey+.024*np.sin(a),.007);V_=np.vstack([Q.mean(0)[None]+A(0,0,.006),Q]);c.P.append(Part(V_,np.array([[0,1+i,1+(i+1)%24] for i in range(24)]),'hatm',None,'head'))
    X=np.linspace(-1,1,40);c.P.append(tube(np.array([at(np.array([-c.f.ex+.095*x]),np.array([c.f.ey+.004+.030*x*(-1)]),.0065)[0] for x in X*.95]),.0030,'hatm',raw_=True,k=5,w='head'))
    # súng thần công tay
    W='@weapon';Mz=rotx(math.pi/2);c.P.append(lat(W,(0,.10,-.18),[(0,0),(.066,.0),(.078,.03),(.074,.09),(.064,.10),(.060,.30),(.070,.31),(.070,.34),(.056,.35),(.052,.55),(.072,.57),(.078,.62),(.050,.63),(.046,.50),(0,.50)],'brassm',1.,30,Mz));c.P+=[ring3(.071,.010,'gold',36,w=W,o=A(0,.10,-.18+z)) for z in(.10,.33,.58)]+[ball(A(0,.10,.30),.040,'glow',W,14),tube(np.array([[0,-.10,-.02],[0,.05,-.03]]),.017,'leather',raw_=True,k=10,w=W),ball(A(0,.10,-.21),.030,'gold',W,14)];wpn(c,'R',False)
    orbs(c,5,lambda W,i:[ball((0,0,0),.060,'ironb',W,18),ring3(.062,.004,'glow',30,w=W,M=rotx(.6+i)),ball((0,.066,0),.010,'glow',W,8)],r=.92,y=1.0,sp_=.5,tilt=.25)
mk('barth','M',('#f0fff8','#38e0b0','#ffb060'),'#48f0c0','#ffe0a8',dict(eyeh=.78,browang=.26,browth=1.5,tilt=.010,smile=.24),dict(iris='#38d8a8',iris2='#fff4d8',brow='#1c100a',lips='#985848',shad=.40,shadow='#1c4a40',contour=.96,emit=2.4),'#c89878',dict(main='#3a4a48',mainm=.9,mainr=.28,gold='#e0b050',goldr=.18,suit='#0e1412',cloth='#143230',lining='#8a1c20',gem='#40ffc0',gemk=2.8,glow='#a0ffe0',boot='#1a120c',glove='#1a120c',leather='#3a2214',cape='#102a2a',hatm=SM('#14201e',.6,sheen=.5),plumem=SM('#e8f4ec',.5,sheen=.9),brassm=dict(c='#8a6a34',metal=.95,rough=.24),ironb=dict(c='#20282a',metal=.9,rough=.3),shirt=SM('#f0e8d8',.6,sheen=.5)),[('brig',('#1c5a52','#103834','#061a18'),'#e0b050','dia',dict(n=(8,11),k=.3,sheen=.6)),('vest',('#8a2420','#480e0e'),'#e8b860','dia',dict(n=(12,18),k=.35))],f_barth,hh=1.94,uni=1.10,shoulder=1.30,armT=1.16,chestx=1.06,curlR=70,curlL=50)
def pup_(W,s=1.,m='woodp',e='dollr'):
    P=[ball((0,.085*s,0),.034*s,m,W,14),sp([[0,.052*s,0],[0,.0,0],[0,-.030*s,0]],.030*s,.022*s,e,W,n=10,prof=PR([0,.5,1],[.8,.8,1.2])),ball((0,.112*s,-.004*s),.036*s,'hairp',W,12)]
    for k in(1,-1):P+=[tube(np.array([[k*.026*s,.044*s,0],[k*.060*s,.010*s,.008*s]]),.0075*s,m,raw_=True,k=7,w=W),tube(np.array([[k*.060*s,.010*s,.008*s],[k*.070*s,.050*s,.020*s]]),.0068*s,m,raw_=True,k=7,w=W),ball((k*.060*s,.010*s,.008*s),.0105*s,'gold',W,8),tube(np.array([[k*.013*s,-.03*s,0],[k*.018*s,-.095*s,.006*s]]),.0080*s,m,raw_=True,k=7,w=W),ball((k*.018*s,-.098*s,.010*s),.0115*s,e,W,8),tube(np.array([[k*.070*s,.050*s,.020*s],[k*.036*s,.22*s,0]]),.0012*s,'glow',raw_=True,k=4,w=W),ball((k*.012*s,.088*s,.031*s),.0045*s,'ebony',W,6)]
    return P+[sp([[-.05*s,.22*s,0],[0,.22*s,0],[.05*s,.22*s,0]],.008*s,.006*s,m,W,n=5),sp([[0,.22*s,-.035*s],[0,.22*s,0],[0,.22*s,.035*s]],.008*s,.006*s,m,W,n=5)]
def f_orsolya(c):
    dress(c,'dollr','laceb',top=.038);sk2(c,'stage','lining',y1=.08,ys=.14,fl=.78,fw=15,fm='dollr');blt(c,'gold');limbs(c,'woodp','woodp',claw=0,heel=.044,knee=True,thigh=True,ks=.0,glove='woodg');slv(c,'laceb','lining',t0=.02,L=.24,D=.36)
    a=np.linspace(-180,180,60)
    for j in range(2):c.P.append(tube(c.T(a,np.full(60,c.Lv['neck']-.022-.018*j)+.006*np.sin(a*D2*14),.026+.012*j),.012,'laceb',raw_=True,k=7,flat=.5,w='chest'))
    h=sF(c,('#3a0c14','#a8283c','#ffb0a0'),L=.72,mid=True,ye=.056,seed=211,wave=.085,wf=3.2)
    for k in(1,-1):
        p,d=h.scalp(k*70,44,.036);u=nrm(np.cross(d,A(0,1,0)))
        for q in(1,-1):c.P.append(sp([p,p+u*q*.045+A(0,.024,0),p+u*q*.085+A(0,-.006,0)],.030,.012,'laceb','head',n=12,ref=d,prof=PR([0,.5,1],[.25,1,.6])))
        c.P+=gem(p+d*.012,d,A(0,1,0),.013,.013,'gem','gold','oval',w='head')
    # tay cầm rối hình chữ thập, dây sáng buông xuống con rối
    W='@weapon';c.P+=[tube(np.array([[0,-.12,0],[0,.34,0]]),.015,'woodp',raw_=True,k=10,w=W)]+[tube(np.array([[-l,y,0],[l,y,0]]),.012,'woodp',raw_=True,k=10,w=W) for l,y in((.22,.30),(.13,.16))]+[ball((x,y,0),.018,'gold',W,10) for x,y in((-.22,.30),(.22,.30),(-.13,.16),(.13,.16),(0,.35),(0,-.13))]
    c.P+=[tube(cr([A(x,y,0),A(x*.9,y-.12,.10),A(x*.5,y-.18,.26)],14),.0018,'glow',raw_=True,k=4,w=W) for x,y in((-.22,.30),(.22,.30),(-.13,.16),(.13,.16))];c.P+=[xf(x,np.eye(3),A(0,-.06,.27)) for x in pup_(W,.95)];wpn(c)
    orbs(c,4,lambda W,i:pup_(W,1.15,'woodp',('dollr','dollb','dollg','laceb')[i]),r=.94,y=1.05,sp_=.42,tilt=.20)
mk('orsolya','F',('#fff4f0','#ff4a60','#ffd090'),'#ff5a70','#ffe8d8',dict(eyeh=1.0,browang=.02,tilt=.004,smile=.26),dict(iris='#c83048',iris2='#ffe8e0',brow='#5a141c',lips='#c82c40',shad=.55,shadow='#a03040',blush=.38,contour=.35,emit=1.8),'#fff0e8',dict(main='#b8854a',mainm=.0,mainr=.4,gold='#f0c870',goldr=.15,suit='#2a0c12',cloth='#7a1c2a',lining='#fff0e0',gem='#ff3a54',gemk=2.4,glow='#ffe8e0',boot='#7a4a24',glove='#c89a60',leather='#7a4a24',laceb=SM('#fff6ee',.45,sheen=1.),dollr=SM('#b82034',.35,sheen=1.),dollb=SM('#2a5ab8',.4,sheen=.9),dollg=SM('#2a8a5a',.4,sheen=.9),woodp=dict(c='#c8935a',rough=.32,coat=.7),woodg=dict(c='#c8935a',rough=.32,coat=.7),hairp=SM('#4a1c14',.6,sheen=.6),ebony=dict(c='#141014',rough=.2,coat=1.)),[('stage',('#fff4ec','#f0a0a0','#b82038','#4a0814'),'#ffe0a8','dia',dict(n=(7,10),k=.4,sheen=1.))],f_orsolya,hh=1.70,uni=.98)
import common as _c
_c.HATS|={'quentin','barth'}
for k_ in('gaspard','quentin','ingrid','barth','orsolya'):open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q27 import *\nfrom q27 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
