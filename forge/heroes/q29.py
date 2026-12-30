"""q29.py: Thaddeus hóa thạch, Cosima thợ may, Philippa bản đồ, Leontine gánh xiếc, Jasper vườn ăn thịt"""
from softhair import *
from q24 import loop_
from q27 import lat,star5
from q28 import pane_
import q12 as _q, common as _c
TAU=2*math.pi
def hatb(c,m,band,R0=.126,brim=.085,h=.092,curl=.03,top=.9):
    H=c.H+A(0,.006,0);c.P.append(plate(lambda u,v:H+np.stack([np.sin(u*TAU)*(R0+brim*v),.136+curl*v**2*np.abs(np.sin(u*TAU))-.022*v**2*np.abs(np.cos(u*TAU)),np.cos(u*TAU)*(R0+.010+brim*v)-.008],-1),m,'gold',tw=.004,th=.005,nu=84,nv=8,sides='b',out='y',back=True,backmat=m,w='head',name='brim'))
    c.P.append(plate(lambda u,v:H+np.stack([np.sin(u*TAU)*R0*(1-(1-top)*np.minimum(v*1.4,1))*(1-np.clip(v*4-3,0,1)),.132+h*np.minimum(v*1.34,1),np.cos(u*TAU)*(R0+.010)*(1-(1-top)*np.minimum(v*1.4,1))*(1-np.clip(v*4-3,0,1))-.008],-1),m,m,tw=0,th=.004,nu=64,nv=24,out='y',back=True,backmat=m,w='head',name='crown'))
    X=np.linspace(0,TAU,49);c.P.append(tube(H+np.stack([np.sin(X)*(R0+.003),.152+0*X,np.cos(X)*(R0+.013)-.008],1),.012,band,raw_=True,k=8,flat=.5,w='head'));return H
def bone_(W,a,b,r,m='bonem'):
    a,b=np.asarray(a,float),np.asarray(b,float);d=nrm(b-a);x=nrm(np.cross(d,A(.3,.1,1)));return [tube(np.array([a,a*.5+b*.5,b]),r*.62,m,raw_=True,k=8,w=W)]+[ball(p+x*k*r*.55,r*.78,m,W,9) for p in(a,b) for k in(1,-1)]
def f_thad(c):
    suit(c,'shirt','field',lin='lining',y1=.02,vest='vest',fl=.48);blt(c,'leather',h=.060);limbs(c,'leather','leather',claw=0,heel=.026,glove='glove',ks=.012);pads(c,.86,2,'bonem',(-16,10),'bonem',L=.10,tilt=12,side='L');scarf(c.b,c.P,c.T,c.Lv,'sash',.020,2,tails=((1,.34,.048),),back=False)
    X=np.linspace(0,1,11)
    for i in range(11):q=c.T(np.array([40-22*X[i]*2]),np.array([c.Lv['sh']-.02-.12*math.sin(X[i]*math.pi)]),.052)[0];c.P.append(sp([q+A(0,.012,0),q,q+A(0,-.034,.006)],.011,.007,'bonem','chest',n=7,prof=PR([0,.4,1],[.6,1,0])))
    sM(c,('#4a3018','#b08a50','#f8e8b8'),L=.20,part=-1,ye=.044,seed=401,wave=.024,up=.45);H=hatb(c,'hatm','leather',brim=.115,h=.088,curl=.055)
    for k in(0,1):c.P.append(sp([H+A(.118,.158,.03-.03*k),H+A(.150,.205,.0-.03*k),H+A(.150,.262,-.05-.03*k)],.017,.003,'sash','head',n=12,prof=PR([0,.5,1],[.4,1,.1])))
    W='@weapon';o=pole(c,1.30,.0150,'leather',True);c.P+=[sp([o+A(-.02,.03,0),o+A(.12,.075,0),o+A(.25,.045,0),o+A(.34,-.055,0)],.036,.030,'bonem',W,n=26,prof=PR([0,.3,1],[.9,1,0])),sp([o+A(.02,.03,0),o+A(-.10,.070,0),o+A(-.19,.040,0)],.034,.026,'steel',W,n=16,prof=PR([0,.4,1],[1,1,.7])),ball(o+A(0,.035,0),.040,'gold',W,14)]+gem(o+A(0,.035,.038),A(0,0,1),A(0,1,0),.020,.024,'gem','gold','oval',w=W);wpn(c,'R',True)
    def am(W,i):
        if i%2:return [ring3(.052,.017,'bonem',26,w=W),ring3(.030,.013,'bonem',22,w=W,o=(.004,.004,.004)),ball((0,0,0),.018,'gem',W,10)]+[sp([(math.sin(a)*.052,math.cos(a)*.052,0),(math.sin(a)*.070,math.cos(a)*.070,0),(math.sin(a)*.080,math.cos(a)*.080,0)],.010,.010,'bonem',W,n=5) for a in np.arange(10)/10*TAU]
        return bone_(W,(0,-.085,0),(0,.085,0),.024)
    orbs(c,6,am,r=.90,y=1.05,sp_=.42,tilt=.24)
mk('thad','M',('#fff2d8','#e0a040','#60d8a0'),'#e8b050','#c0ffd8',dict(eyeh=.76,browang=.18,browth=1.35,tilt=.010,smile=.16),dict(iris='#58c890',iris2='#fff8d8',brow='#6a4c28',lips='#a06c54',shad=.22,contour=.88,emit=1.8),'#d8ae8a',dict(main='#6a5438',mainm=.4,mainr=.5,gold='#d8a858',goldr=.2,suit='#1a1612',cloth='#5a4a30',lining='#a8642c',gem='#40e890',gemk=2.8,glow='#c0ffd0',boot='#3a2416',glove='#5a3820',leather='#5a3820',steel='#c8ccd0',bonem=dict(c='#efe2c4',rough=.55,emit=.10,ec='#d8b070'),hatm=SM('#6a4a2c',.8,sheen=.4),sash=SM('#b8482c',.6,sheen=.7),shirt=SM('#efe4cc',.7,sheen=.4)),[('field',('#a8905c','#7a6438','#3c3018'),'#e8d098','dia',dict(n=(12,18),k=.18,sheen=.4)),('vest',('#5a7a5a','#2c4030'),'#e0c080','dia',dict(n=(12,18),k=.25))],f_thad,hh=1.91,uni=1.07,shoulder=1.22,armT=1.10,curlR=70,curlL=44)
def f_cosima(c):
    dress(c,'velv','satin',top=.038);sk2(c,'patch','lining',y1=-.02,ys=.04,fl=.72,fw=14,fm='velv');blt(c,'gold');limbs(c,'gold','velv',claw=0,heel=.056,knee=False,thigh=False,glove='glove');slv(c,'patch','lining',t0=.02,L=.28,D=.38)
    for k in(1,-1):q=c.T(np.array([k*64.]),np.array([c.Lv['sh']+.03]),.055)[0];c.P.append(lat('chest',q,[(0,0),(.062,.004),(.066,.030),(.046,.058),(0,.068)],'pinm',1.));c.P+=[tube(np.array([q+A(math.sin(a)*.03,.045,math.cos(a)*.03),q+A(math.sin(a)*.075,.125,math.cos(a)*.075)]),.0022,'steel',raw_=True,k=5,w='chest') for a in np.arange(6)]+[ball(q+A(math.sin(a)*.075,.127,math.cos(a)*.075),.0085,('gem','gold')[int(a)%2],'chest',8) for a in np.arange(6)]
    h=sF(c,('#1c0a20','#6a2a6a','#f0b8e0'),L=.76,part=1,ye=.050,seed=411,wave=.050,wf=2.0)
    for az,e,ln_ in((36,60,.24),(62,48,.20)):p,d=h.scalp(az,e,.040);u=nrm(A(.75,.65,-.10));c.P+=[tube(np.array([p-u*.10,p+u*ln_*.6]),.0045,'gold',raw_=True,k=7,w='head'),ring3(.014,.0035,'gold',18,w='head',o=p+u*(ln_*.6+.012))]
    a=np.linspace(-180,180,70);c.P.append(tube(c.T(a,np.full(70,c.y+.020)-.02*np.cos(a*D2*2),.080),.010,'tape',raw_=True,k=8,flat=.25,w='hips'))
    # đôi kéo lớn
    W='@weapon'
    for k in(1,-1):
        c.P.append(sp([A(k*.004,.32,k*.006),A(k*.030,.62,k*.006),A(k*.052,.92,k*.006),A(k*.075,1.26,k*.006)],.052,.010,'steel',W,'gold',n=36,ref=A(0,0,1),prof=PR([0,.15,.8,1],[.6,1,.7,0])));c.P.append(tube(cr([A(-k*.004,.34,0),A(-k*.030,.18,0),A(-k*.042,.09,0)],14),.013,'gold',raw_=True,k=9,w=W));c.P.append(ring3(.062,.013,'gold',34,w=W,o=A(-k*.062,.02,0)))
    c.P+=[ball(A(0,.33,.0),.026,'gold',W,14)]+gem(A(0,.33,.024),A(0,0,1),A(0,1,0),.013,.013,'gem','gold','oval',w=W);wpn(c)
    def sp_o(W,i):
        if i%2:return [lat(W,(0,-.06,0),[(0,0),(.046,0),(.046,.014),(.026,.022),(.026,.098),(.046,.106),(.046,.120),(0,.120)],'woodm',1.),lat(W,(0,-.06,0),[(.028,.022),(.038,.030),(.040,.060),(.038,.090),(.028,.098)],('threr','threb','threy')[i//2%3],1.)]
        return [sp([(0,-.14,0),(0,.02,0),(0,.13,0)],.008,.008,'steel',W,n=12,prof=PR([0,.3,1],[0,1,1])),ring3(.016,.0045,'gold',18,w=W,o=(0,.145,0))]
    orbs(c,6,sp_o,r=.90,y=1.2,sp_=.50,tilt=.28)
mk('cosima','F',('#fff0fa','#e050c0','#ffd070'),'#f060d0','#ffe0f8',dict(eyeh=.84,browang=.26,tilt=.015,smile=.12),dict(iris='#d050c0',iris2='#fff0d8',brow='#2a1028',lips='#b82c6a',shad=.62,shadow='#7a2a8a',blush=.12,contour=.55,emit=2.),'#f8e0d6',dict(main='#7a2a78',mainm=.7,mainr=.25,gold='#f0c870',goldr=.13,suit='#1a0c1c',cloth='#4a1c4a',lining='#ffd890',gem='#ff50c8',gemk=2.6,glow='#ffe0f8',boot='#2a1230',glove='#2a1230',leather='#2a1230',steel='#f4f2ff',velv=SM('#6a1c68',.35,sheen=1.),satin=SM('#f0c060',.28,sheen=1.),pinm=SM('#c82850',.6,sheen=.9),tape=dict(c='#ffe070',rough=.5),woodm=dict(c='#b07840',rough=.4,coat=.5),threr=SM('#e02a5a',.5,sheen=1.),threb=SM('#3a8ae0',.5,sheen=1.),threy=SM('#f0b030',.5,sheen=1.)),[('patch',('#fbd8f0','#c050b0','#5a1c6a','#1c0820'),'#ffd890','dia',dict(n=(6,9),k=.6,sheen=1.))],f_cosima,hh=1.76,uni=1.0)
def f_phil(c):
    dress(c,'nav','parch',top=.034);sk2(c,'mapt','lining',y1=.04,ys=.10,fl=.66,fw=16,fm='mapt');blt(c,'leather',h=.050);limbs(c,'gold','leather',claw=0,heel=.036,knee=True,thigh=True,ks=.012,glove='glove');pads(c,.70,2,'gold',(),'gold',tilt=10,side='R')
    h=sF(c,('#2a1410','#8a3c20','#ffb070'),L=.60,part=-1,ye=.052,seed=421,wave=.066,wf=2.5);X=np.linspace(-80,80,40);c.P.append(tube(np.array([h.scalp(x,46-5*(abs(x)/80)**2,.036)[0] for x in X]),.009,'leather',raw_=True,k=8,flat=.5,w='head'))
    for k in(1,-1):p,d=h.scalp(k*17,50,.052);M=align(d,A(0,1,0));c.P+=[ring3(.029,.0065,'gold',30,w='head',o=p,M=M),lathe([(0,0),(.020,.003),(.027,.0)],'lensm',22,o=p,M=M@rotx(math.pi/2),w='head')]
    q=c.T(np.array([-52.]),np.array([c.y+.0]),.090)[0];c.P+=[tube(np.array([q+A(-.02,-.17,0),q+A(.04,.13,0)]),r_,m,raw_=True,k=16,w='hips') for r_,m in((.026,'parchm'),)]+[ring3(.028,.006,'gold',22,w='hips',o=q+A(-.02+.06*t,-.17+.30*t,0),M=rotx(math.pi/2)) for t in(.06,.5,.94)]
    # la bàn thiên cầu trên đầu trượng và cuộn bản đồ bay
    W='@weapon';o=pole(c,1.46,.0125,'woodm');c.P+=[ring3(.105,.009,'gold',54,w=W,o=o+A(0,.12,0)),ring3(.080,.004,'gold',44,w=W,o=o+A(0,.12,0)),lathe([(0,-.006),(.100,-.006),(.100,.004),(0,.004)],'parchm',44,o=o+A(0,.12,0),M=rotx(math.pi/2),w=W),ball(o+A(0,.12,.014),.013,'gold',W,12)]
    for a,m,l in((.6,'gem',.082),(.6+math.pi,'steel',.082)):d=A(math.sin(a),math.cos(a),0);c.P.append(sp([o+A(0,.12,.014),o+A(0,.12,.014)+d*l*.4,o+A(0,.12,.014)+d*l],.020,.006,m,W,n=9,ref=A(0,0,1),prof=PR([0,.2,1],[1,1,0])))
    c.P+=[sp([o+A(0,.225,0),o+A(0,.255,0),o+A(0,.295,0)],.016,.012,'gold',W,n=8,prof=PR([0,.4,1],[.7,1,0]))];wpn(c,'R',True)
    def bo_(W,i):
        if i%3==0:return [tube(np.array([[-.085,0,0],[.085,0,0]]),.018,'parchm',raw_=True,k=16,w=W),ring3(.021,.005,'gem',20,w=W,M=roty(math.pi/2))]+[ball((k*.09,0,0),.017,'gold',W,10) for k in(1,-1)]
        if i%3==1:return [pane_(W,((j-1.5)*.044,0,0),[(-.022,-.055),(.022,-.055),(.022,.055),(-.022,.055)],'parchm',.003,roty(.55*(1 if j%2 else -1))) for j in range(4)]
        return star5(W,(0,0,0),.070,'gold')+[ring3(.052,.005,'gold',30,w=W)]
    orbs(c,6,bo_,r=.92,y=1.15,sp_=.42,tilt=.26)
mk('phil','F',('#fff6e0','#40b8b0','#ff9a50'),'#50c8c0','#fff0c8',dict(eyeh=.90,browang=.12,tilt=.010,smile=.24),dict(iris='#38b0a8',iris2='#fff4d8',brow='#5a2818',lips='#c05a48',shad=.34,shadow='#a85a38',blush=.22,contour=.5,emit=1.5),'#f4d2bc',dict(main='#1c5a68',mainm=.7,mainr=.3,gold='#e8b860',goldr=.16,suit='#14181c',cloth='#1c4a58',lining='#e8a050',gem='#ff5a38',gemk=2.4,glow='#fff0c0',boot='#4a2c1a',glove='#6a4226',leather='#6a4226',steel='#e8eef4',nav=SM('#1a5260',.4,sheen=.9),parch=SM('#f0dcb0',.6,sheen=.5),parchm=dict(c='#f0dcae',rough=.75,emit=.08,ec='#e8c080'),lensm=dict(c='#5ac8d0',rough=.03,coat=1.,emit=.3,ec='#40a0b0'),woodm=dict(c='#7a4a28',rough=.4,coat=.6)),[('mapt',('#f8ecc8','#e0c48c','#8ab0a0','#1c4a58'),'#a8542c','feath',dict(n=(6,9),k=.35,sheen=.5))],f_phil,hh=1.73,uni=.99)
def f_leon(c):
    suit(c,'shirt','ring_',lin='lining',y1=.06,vest='vest',fl=.52);pads(c,.84,2,'gold',(),'gold',tilt=12);blt(c,'gold',h=.054);limbs(c,'gold','leather',claw=0,heel=.054,thigh=True,glove='glove',ks=.012);col(c,'ring_','lining',.13,46,.09);loop_(c,3)
    h=sF(c,('#5a3a10','#e8b040','#fff4c0'),L=.88,part=1,ye=.046,seed=431,wave=.090,wf=2.8);H=hatb(c,'hatm','redv',brim=.062,h=.165,curl=.030,top=1.04)
    c.P+=star5('head',H+A(0,.185,.150),.030,'gold')+[sp([H+A(-.12,.16,.02),H+A(-.17,.26,-.02),H+A(-.13,.36,-.10),H+A(-.04,.36,-.17)],.040,.004,'redv','head',n=20,ref=A(1,0,0),prof=PR([0,.3,.7,1],[.3,1,.9,.1]))]
    W='@weapon';c.P+=[tube(np.array([[0,-.16,0],[0,.92,0]]),.0135,'ebon',raw_=True,k=12,w=W),ball(A(0,-.175,0),.024,'gold',W,14),ring3(.0165,.006,'gold',20,w=W,o=A(0,.12,0),M=rotx(math.pi/2))]+star5(W,A(0,.98,0),.075,'gold')+gem(A(0,.98,.022),A(0,0,1),A(0,1,0),.018,.018,'gem','gold','oval',w=W)
    for i in range(4):a=np.linspace(0,TAU*3.2,60);c.P.append(tube(np.stack([np.sin(a+i*1.57)*.0155,.20+a*.030,np.cos(a+i*1.57)*.0155],1),.0030,('redv','ivor')[i%2],raw_=True,k=5,w=W)) if i<2 else None
    wpn(c,'R',False)
    def ob(W,i):
        if i%2:return [ball((0,0,0),.056,'ivor',W,20)]+[sp([(0,.056,0),(math.sin(a)*.060,0,math.cos(a)*.060),(0,-.056,0)],.022,.004,'redv',W,n=14,prof=PR([0,.5,1],[.1,1,.1])) for a in np.arange(4)*TAU/4]+star5(W,(0,0,.060),.026,'gold')
        s=.9;return [sp([(0,0,-.055*s),(0,.004,0),(0,.010,.050*s)],.030*s,.030*s,'ivor',W,n=12,prof=PR([0,.3,.7,1],[.5,1,.9,.5])),sp([(0,.020,.045*s),(0,.065*s,.070*s),(0,.088*s,.098*s),(0,.070*s,.128*s)],.018*s,.020*s,'ivor',W,n=14,prof=PR([0,.5,.8,1],[1.1,.8,.8,.5])),sp([(0,.030*s,.030*s),(0,.080*s,.052*s),(0,.108*s,.080*s)],.010*s,.018*s,'gold',W,n=9),sp([(0,.008,-.055*s),(0,.0,-.085*s),(0,-.05*s,-.095*s)],.010*s,.012*s,'gold',W,n=8),tube(np.array([[0,-.12*s,0],[0,.15*s,0]]),.0055*s,'gold',raw_=True,k=7,w=W),sp([(0,.034*s,-.024*s),(0,.038*s,0),(0,.034*s,.022*s)],.026*s,.007*s,'redv',W,n=7)]+[tube(cr([A(k*.016*s,-.01,z*s),A(k*.018*s,-.045*s,(z+dz)*s),A(k*.018*s,-.082*s,(z+dz*.2)*s)],8),.0085*s,'ivor',raw_=True,k=7,w=W) for k in(1,-1) for z,dz in((.040,.026),(-.040,-.018))]
    orbs(c,6,ob,r=.92,y=1.12,sp_=.62,tilt=.28)
mk('leon','F',('#fff4d8','#ff3848','#ffd050'),'#ff4050','#fff0b0',dict(eyeh=.84,browang=.30,tilt=.015,smile=.26),dict(iris='#d82c40',iris2='#fff0c0',brow='#8a5c1c',lips='#c81c34',shad=.66,shadow='#b02840',blush=.18,contour=.55,emit=1.9),'#fbe2d4',dict(main='#e8dcc8',mainm=.3,mainr=.3,gold='#f8cc58',goldr=.12,suit='#160c0e',cloth='#8a1420',lining='#ffd878',gem='#ff2c44',gemk=2.4,glow='#fff4c0',boot='#1a0e10',glove='#fbf4e8',leather='#1a0e10',hatm=SM('#16121a',.35,sheen=.9),redv=SM('#c8182c',.4,sheen=1.),ivor=dict(c='#fff6e6',rough=.22,coat=.9),ebon=dict(c='#1a1014',rough=.14,coat=1.),shirt=SM('#fffaf0',.5,sheen=.6)),[('ring_',('#d82034','#a01020','#4a0610'),'#ffd060','dia',dict(n=(8,12),k=.3,sheen=1.)),('vest',('#fff4e0','#e8d0a0'),'#c8182c','dia',dict(n=(9,14),k=.7))],f_leon,hh=1.80,uni=1.02)
def trap_(W,o,s,M=None):
    o=np.asarray(o,float);M=np.eye(3) if M is None else M;T=lambda *L:[o+M@(np.array(x)*s) for x in L];P=[]
    for k in(1,-1):
        P.append(sp(T((0,k*.004,0),(0,k*.052,.050),(0,k*.060,.115),(0,k*.040,.165)),.078*s,.014*s,'leafg',W,'redl',n=22,ref=M@A(0,1,-.4*k),prof=PR([0,.4,.8,1],[.3,1,.85,.3])));P.append(sp(T((0,k*.002,.012),(0,k*.040,.054),(0,k*.048,.112),(0,k*.034,.155)),.060*s,.010*s,'redl',W,n=18,ref=M@A(0,1,-.4*k),prof=PR([0,.4,.8,1],[.3,1,.85,.3])))
        for i in range(7):x=(i-3)*.021;z=.158-.055*(abs(i-3)/3)**2;P.append(sp(T((x,k*.042,z),(x*1.15,k*.024,z+.026),(x*1.2,k*-.006,z+.034)),.0065*s,.0065*s,'thorn',W,n=7,prof=PR([0,.3,1],[1,.9,0])))
    return P
def f_jasper(c):
    suit(c,'shirt','gard',lin='lining',y1=.02,vest='vest',fl=.50);blt(c,'leather',h=.054);limbs(c,'leather','leather',claw=0,heel=.026,glove='glove',ks=.012);cp(c,'cape','lining',y1=.16,flare=.50)
    r=np.random.default_rng(8)
    for k in(1,-1):
        X=np.linspace(0,1,40);base=c.T(k*(66-46*X),c.Lv['sh']+.02-.34*X+.02*np.sin(X*9),.056);c.P.append(tube(base,.0085,'vinem',raw_=True,k=8,w='chest'))
        for i in range(2,40,4):d=nrm(A(k*r.uniform(-.6,.8),r.uniform(-.4,.8),1));c.P.append(sp([base[i],base[i]+d*.03,base[i]+d*.055+A(0,-.012,0)],.017,.003,'leafg','chest',n=8,prof=PR([0,.45,1],[.3,1,0])))
        p=c.T(np.array([k*70.]),np.array([c.Lv['sh']+.050]),.040)[0];c.P+=trap_('chest',p,1.05,roty(k*.75)@rotx(-.55))
    h=sM(c,('#0c2010','#2c6a34','#c0f0a0'),L=.34,part=1,ye=.050,seed=441,wave=.036,up=.65,back=-.6)
    for az,e,s in((-58,46,.030),(-40,54,.022),(-74,36,.020)):p,d=h.scalp(az,e,.036);c.P+=flower(p,s,'redl','thorn','head',6,'gem',M=align(d,A(0,1,0)))
    W='@weapon';o=pole(c,1.34,.0145,'woodm',True);X=np.linspace(0,1,70);c.P.append(tube(np.stack([np.sin(X*30)*.022,-.55+(o[1]+.55)*X,np.cos(X*30)*.022],1),.0055,'vinem',raw_=True,k=6,w=W));c.P+=trap_(W,o+A(0,-.02,0),1.45,rotx(-1.15))
    for i in range(6):a=i*1.9;y=o[1]-.10-.12*i;p=A(math.sin(a)*.024,y,math.cos(a)*.024);d=nrm(A(math.sin(a),.5,math.cos(a)));c.P.append(sp([p,p+d*.045,p+d*.085+A(0,-.02,0)],.024,.004,'leafg',W,n=9,prof=PR([0,.45,1],[.3,1,0])))
    wpn(c,'R',True)
    orbs(c,5,lambda W,i:trap_(W,(0,0,-.07),1.0) if i%2==0 else [sp([(0,-.085,0),(0,0,0),(0,.085,0)],.046,.046,'seedm',W,n=16,prof=PR([0,.4,1],[.1,1,.1]))]+[sp([(math.sin(a)*.043,-.01,math.cos(a)*.043),(math.sin(a)*.062,.004,math.cos(a)*.062),(math.sin(a)*.078,.012,math.cos(a)*.078)],.007,.007,'thorn',W,n=6,prof=PR([0,1],[1,0])) for a in np.arange(7)/7*TAU],r=.92,y=1.05,sp_=.48,tilt=.26)
mk('jasper','M',('#f4ffe0','#60d040','#ff5a80'),'#70e050','#ffd0d8',dict(eyeh=.80,browang=.10,browth=1.1,tilt=.010,smile=.18),dict(iris='#60c838',iris2='#fff8c8',brow='#142c18',lips='#a86a5c',shad=.36,shadow='#4a7a30',contour=.72,emit=1.9),'#ead0b4',dict(main='#3a5a30',mainm=.4,mainr=.45,gold='#d8b860',goldr=.2,suit='#10160e',cloth='#24401e',lining='#c83858',gem='#ff4a78',gemk=2.4,glow='#f0ffb0',boot='#3a2618',glove='#5a4026',leather='#5a4026',cape='#1c3018',leafg=dict(c='#5ab838',rough=.35,coat=.5),redl=dict(c='#e83058',rough=.25,coat=.8,emit=.2,ec='#ff2048'),thorn=dict(c='#fff4c0',rough=.4),vinem=dict(c='#3a7a28',rough=.5),woodm=dict(c='#5a3c24',rough=.75),seedm=dict(c='#8a5a30',rough=.4,coat=.6),shirt=SM('#f0ecd4',.7,sheen=.4)),[('gard',('#4a7a3c','#2a4a24','#122410'),'#c8e090','feath',dict(n=(9,13),k=.3,sheen=.6)),('vest',('#c83858','#6a142c'),'#ffd0a0','dia',dict(n=(12,18),k=.35))],f_jasper,hh=1.89,uni=1.05,shoulder=1.18,armT=1.02,curlR=68,curlL=38)
_c.HATS|={'thad','leon'}
for k_ in('thad','cosima','phil','leon','jasper'):open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q29 import *\nfrom q29 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
