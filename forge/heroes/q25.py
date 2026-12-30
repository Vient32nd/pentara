"""q25.py: Emeric đồng hồ, Amara mặt trời, Hector thợ rèn, Odessa mực tàu, Linnea vĩ cầm"""
from softhair import *
from q24 import loop_
import q12 as _q
TAU=2*math.pi
def dial_(W,o,R,num=12,hands=(35,150),m='gold',face=None):
    o=np.asarray(o,float);P=[ring3(R,.012*R/.2,m,80,w=W,o=o),ring3(R*.84,.005*R/.2,m,70,w=W,o=o),ring3(R*.42,.004*R/.2,'glow',50,w=W,o=o)]
    for i in range(num):a=i/num*TAU;d=A(math.sin(a),math.cos(a),0);P.append(sp([o+d*R*.70,o+d*R*.76,o+d*R*.82],R*(.045 if i%3==0 else .022),R*.02,'glow' if i%3==0 else m,W,n=6))
    for a,l in zip(hands,(.52,.72)):d=A(math.sin(a*D2),math.cos(a*D2),0);P.append(sp([o-d*R*.10,o+d*R*l*.5,o+d*R*l],R*.050,R*.02,m,W,n=12,ref=A(0,0,1),prof=PR([0,.6,.75,1],[.4,.55,1.,0])))
    return P+[ball(o,R*.07,'gem',W,14)]
def cog_(W,o,R,n=10,m='gold'):
    o=np.asarray(o,float);P=[ring3(R,R*.20,m,40,w=W,o=o),ball(o,R*.25,'gem',W,10)]
    for i in range(n):a=i/n*TAU;d=A(math.sin(a),math.cos(a),0);P.append(sp([o+d*R,o+d*R*1.2,o+d*R*1.38],R*.17,R*.14,m,W,n=5,prof=PR([0,1],[1,.7])))
    for i in range(4):a=i/4*TAU;d=A(math.sin(a),math.cos(a),0);P.append(tube(np.array([o,o+d*R]),R*.09,m,raw_=True,k=6,w=W))
    return P
def f_emeric(c):
    suit(c,'shirt','clock',lin='lining',y1=-.02,vest='vest',fl=.52);pads(c,.84,2,'metal',(),'gold',tilt=11);blt(c,'gold',h=.048);limbs(c,'gold','leather',claw=0,heel=.030,glove='glove',ks=.016)
    col(c,'clock','lining',.13,46,.08);cp(c,'cape','lining',y1=.06,flare=.54);loop_(c,3,'gold')
    sM(c,('#2a2018','#7a6a58','#e8dcc8'),L=.46,part=1,ye=.050,seed=71,wave=.022,up=.5,back=-.55)
    o=A(0,c.Lv['chest']+.24,-.27);c.P+=dial_('@halo',o,.40);c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.12)
    q=c.T(np.array([26.]),np.array([c.Lv['chest']-.06]),.062)[0];c.P+=dial_('chest',q,.034,12,(20,130))
    o=pole(c,1.62,.0120,'gold');c.P+=dial_('@weapon',o+A(0,.17,0),.135)
    for k in(1,-1):c.P.append(sp([o+A(k*.02,.0,0),o+A(k*.13,.02,0),o+A(k*.19,.13,0)],.024,.012,'gold','@weapon',n=14,prof=PR([0,.5,1],[1,.8,0])))
    wpn(c,'R',True);orbs(c,5,lambda W,i:cog_(W,(0,0,0),.052) if i%2 else dial_(W,(0,0,0),.070),r=.90,y=1.2,sp_=.35,tilt=.25)
mk('emeric','M',('#fff6e4','#d8a040','#50d8c8'),'#e0b050','#a0fff0',dict(eyeh=.72,browang=.20,browth=1.05,tilt=.012,smile=.06),dict(iris='#30c8b8',iris2='#f0fff8',brow='#4a3a2a',lips='#a0705c',shad=.30,contour=.78,emit=2.),'#ecd0ba',dict(main='#4a3a28',mainm=.9,mainr=.2,gold='#e8bc60',goldr=.14,suit='#14120f',cloth='#1c2a2c',lining='#b8863c',gem='#30e0c8',gemk=2.6,glow='#b0fff0',boot='#1c140e',glove='#f0e8d8',leather='#2a1c12',cape='#12201f',shirt=SM('#f0e8d8',.5,sheen=.6)),[('clock',('#24484a','#152c30','#0a181a'),'#e0b050','dia',dict(n=(9,13),k=.4,sheen=.7)),('vest',('#c89a4a','#8a642a'),'#3a2810','dia',dict(n=(14,20),k=.4))],f_emeric,hh=1.93,uni=1.07,shoulder=1.18,armT=1.0,curlR=72,curlL=40)
def sun_(W,o,R,n=14,m='gold',th=.012):
    o=np.asarray(o,float);P=[ring3(R,.010*R/.2,m,64,w=W,o=o),ring3(R*.72,.004*R/.2,'glow',50,w=W,o=o)]
    for i in range(n):a=i/n*TAU;d=A(math.sin(a),math.cos(a),0);l=R*(.72 if i%2==0 else .42);P.append(sp([o+d*R*1.02,o+d*(R+l*.5),o+d*(R+l)],R*.13,R*.05,m if i%2==0 else 'sunm',W,n=10,ref=A(0,0,1),prof=PR([0,.35,1],[.7,1,0])))
    return P+[ball(o,R*.30,'glow',W,18)]
def f_amara(c):
    dress(c,'white','gold2',top=.036);sk2(c,'sunv','lining',y1=-.02,ys=.05,fl=.60,fw=15,fm='white');pads(c,.72,2,'gold',(-14,14),'gold',L=.10,tilt=12)
    blt(c,'gold',h=.050);limbs(c,'gold','gold',claw=0,heel=.052,knee=True,thigh=True,ks=.014)
    a=np.linspace(-180,180,64)
    for j in range(3):c.P.append(tube(c.T(a,np.full(64,c.Lv['neck']-.052-.020*j)-.016*np.cos(a*D2)*(1+j*.4),.022+.006*j),.0065,'gold',raw_=True,k=8,flat=.5,w='chest'))
    h=sF(c,('#120806','#2e1810','#a06a40'),L=.88,mid=True,ye=.056,seed=81,wave=.056,wf=2.6);tiara(c,h,7,.090,'gold',66,g=True)
    o=A(0,c.Lv['chest']+.26,-.27);c.P+=sun_('@halo',o,.34,20);c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.10)
    o=pole(c,1.70,.0125,'gold');c.P+=sun_('@weapon',o+A(0,.12,0),.085,12);c.P.append(blade_(o+A(0,.24,0),A(0,1,0),.30,.034,.012,'sunm','@weapon','gold'));wpn(c,'R',True)
    orbs(c,5,lambda W,i:sun_(W,(0,0,0),.050,10),r=.90,y=1.2,sp_=.45,tilt=.28)
mk('amara','F',('#fff4d8','#ffb020','#ff6a30'),'#ffb830','#fff0b0',dict(eyeh=.84,browang=.24,tilt=.014,smile=.08),dict(iris='#f0a818',iris2='#fff8c8',brow='#1c0e08',lips='#a04838',shad=.55,shadow='#b87820',blush=.10,contour=.6,emit=2.2),'#a06a48',dict(main='#c8963a',mainm=.92,mainr=.18,gold='#f8c848',goldr=.12,suit='#2a1a0c',cloth='#f4e8cc',lining='#f0a030',gem='#ff7a20',gemk=2.6,glow='#fff0a0',boot='#5a3a18',glove='#5a3a18',leather='#5a3a18',white=SM('#fbf4e4',.4,sheen=.9),gold2=SM('#e8a830',.32,sheen=1.),sunm=dict(c='#ffd860',metal=.4,rough=.1,coat=1.,emit=.7,ec='#ff9a10')),[('sunv',('#fff8e8','#ffe0a0','#f0a030','#a04a10'),'#ffd870','sun',dict(n=(7,10),k=.4,sheen=1.))],f_amara,hh=1.77,uni=1.01)
def f_hector(c):
    c.P.append(under(c.b));q,_=shirt(c.b,'linen',off=.0125,seed=5,blouse=.012);c.P+=q
    c.P+=jacket(c.b,'apron','gold',a0=2,open_=1,off=.020,tw=.006,lap=False,ybot=c.Lv['hip']+.02,name='vest');skirt(c.b,c.P,c.y,'apron','lining','gold',y1=.46,ys=.55,back=.10,fl=.16,flS=.14,tw=.008,nf=2.,amp=.010,tip=.03,shape='flat')
    pads(c,1.12,3,'metal',(),'metal',tilt=15,side='R');blt(c,'leather',h=.070);limbs(c,'metal','metal',claw=0,heel=.022,thigh=True,ks=.020)
    for k in(1,-1):X=np.linspace(0,1,24);c.P.append(tube(c.T(k*(44-30*X),c.Lv['sh']+.006-.20*X,.040),.013,'leather',raw_=True,k=8,flat=.3,w='chest'))
    sM(c,('#1c0a06','#5a2010','#e0683a'),L=.15,part=-1,ye=.054,seed=91,wave=.018,up=.85,back=-.8)
    at=common.facefn(c.f);r=np.random.default_rng(4)
    for i in range(46):  # râu quai nón gọn
        x=np.interp(i,[0,45],[-.058,.058]);y=-.030+.040*(abs(x)/.058)**2;p=at(np.array([x]),np.array([y]),.003)[0];c.P.append(sp([p,p+A(x*.10,-.018,.007),p+A(x*.05,-.036-.014*(1-abs(x)/.058),.002)],.0072,.0050,'beardm','head',n=7,ref=A(0,0,1),prof=PR([0,.3,1],[.7,1,0])))
    W='@weapon';o=pole(c,1.05,.0175,'leather',True)
    def bx(cx,hx_,hy,hz,m):return lathe([(0,-hx_),(1,-hx_),(1.12,-hx_*.86),(1.12,hx_*.86),(1,hx_),(0,hx_)],m,6,o=o+A(cx,.06,0),M=Z90,w=W)
    r0=.095;c.P+=[lathe([(0,-.17),(r0*.86,-.17),(r0,-.14),(r0,.14),(r0*.86,.17),(0,.17)],'iron_',8,o=o+A(0,.07,0),M=Z90,w=W)]
    for x in(-.125,0,.125):c.P.append(ring3(r0*1.02,.013,'gold' if x else 'molt',8,w=W,o=o+A(x,.07,0),M=roty(math.pi/2)))
    for k in(1,-1):c.P+=gem(o+A(0,.07,k*.105),A(0,0,k),A(0,1,0),.034,.034,'gem','gold','oval',w=W)
    wpn(c,'R',True)
    orbs(c,4,lambda W,i:[ball((0,0,0),.052,'iron_',W,8),ring3(.055,.007,'molt',20,w=W,M=rotx(.7*i)),ring3(.054,.006,'molt',20,w=W,M=roty(.9))],r=.90,y=1.0,sp_=.5,tilt=.25)
mk('hector','M',('#ffecd8','#ff7020','#ffc040'),'#ff8030','#ffd890',dict(eyeh=.76,browang=.30,browth=1.55,tilt=.006,smile=.08),dict(iris='#e07a20',iris2='#ffe8b0',brow='#4a1a0c',lips='#9a5a48',shad=.14,contour=1.,emit=1.5),'#d0a080',dict(main='#4a4650',mainm=.95,mainr=.30,gold='#d8a050',goldr=.22,suit='#1a1614',cloth='#3a2418',lining='#6a3a1c',gem='#ff6a18',gemk=3.,glow='#ffd070',boot='#1c1410',glove='#2a1a10',leather='#4a2a14',linen=SM('#d8c8b0',.75,sheen=.4),beardm=SM('#7a2c14',.6,sheen=.6),iron_=dict(c='#34303a',metal=.95,rough=.34),molt=dict(c='#ff8a30',rough=.4,emit=2.2,ec='#ff5a10')),[('apron',('#6a3e20','#4a2812','#2c1608'),'#c88a48','dia',dict(n=(8,11),k=.25,sheen=.3))],f_hector,hh=1.97,uni=1.14,shoulder=1.42,armT=1.34,chestx=1.16,curlR=60,curlL=70)
def f_odessa(c):
    suit(c,'shirt','ink',lin='lining',y1=.0,vest='vest',fl=.54);slv(c,'ink','lining',t0=.02,L=.26,D=.36);sk2(c,'wash','lining',y1=.04,ys=.12,fl=.48,two=False)
    blt(c,'sash',h=.075);limbs(c,'gold','leather',claw=0,heel=.044,knee=False,glove='glove')
    h=sF(c,('#050508','#14141e','#5a5a78'),L=.92,part=1,ye=.052,seed=101,wave=.030)
    for k,a in((1,28),(-1,-24)):  # hai cây bút cài tóc
        p,d=h.scalp(180,40,.055);q=nrm(A(k*1.,.42,.0));c.P+=[tube(np.array([p-q*.13,p+q*.15]),.0052,'lacq',raw_=True,k=8,w='head'),ball(p+q*.155,.010,'gold','head',10)]
    p,d=h.scalp(70,46,.036);c.P+=flower(p,.030,'petalw','petalw','head',5,'gem',M=align(d,A(0,1,0)))
    W='@weapon';o=pole(c,1.50,.0140,'lacq');c.P+=[ring3(.019,.006,'gold',24,w=W,o=o+A(0,y,0),M=rotx(math.pi/2)) for y in(-.02,.02,-.40)]
    c.P.append(sp([o+A(0,.0,0),o+A(0,.10,0),o+A(.01,.22,0),o+A(.035,.33,0)],.050,.050,'white',W,n=20,prof=PR([0,.30,.65,1],[.40,1,.72,0])));c.P.append(sp([o+A(.002,.15,0),o+A(.012,.24,0),o+A(.037,.345,0)],.050,.050,'inkm',W,n=16,prof=PR([0,.25,.55,1],[.6,.86,.62,0])))
    for k in range(3):a=k*2.1;c.P.append(sp([o+A(0,-.02,0),o+A(math.sin(a)*.05,-.12,math.cos(a)*.05),o+A(math.sin(a)*.04,-.26,math.cos(a)*.04)],.012,.003,'sash',W,n=12))
    wpn(c,'R',True)
    orbs(c,5,lambda W,i:[sp([[0,-.10,0],[.030,-.02,0],[-.020,.07,0],[.020,.15,0]],.040,.036,'inkm',W,n=16,prof=PR([0,.3,.7,1],[0,1,.55,0])),ball((.05,.05,.01),.014,'inkm',W,8),ball((-.045,-.01,.0),.011,'gem',W,8)],r=.88,y=1.15,sp_=.40,tilt=.26)
mk('odessa','F',('#f6f4ff','#5a5a80','#ff4a50'),'#6a6a90','#f4f0e8',dict(eyeh=.80,browang=.18,tilt=.012,smile=.10),dict(iris='#6a6a90',iris2='#f8f4ff',brow='#101018',lips='#c02c38',shad=.45,shadow='#a02a34',blush=.10,contour=.5,emit=1.2),'#fae8de',dict(main='#2a2a38',mainm=.8,mainr=.22,gold='#d8b878',goldr=.18,suit='#0e0e16',cloth='#1c1c28',lining='#e8e4da',gem='#ff3a44',gemk=2.2,glow='#ffe0dc',boot='#14141c',glove='#1c1c26',leather='#1c1c26',white=SM('#f8f4ea',.6,sheen=.6),sash=SM('#c02834',.4,sheen=.9),lacq=dict(c='#4a0c14',rough=.12,coat=1.),inkm=dict(c='#0c0c1c',rough=.06,coat=1.,emit=.10,ec='#4a4aa0'),petalw=SM('#fff0ee',.4,sheen=1.),shirt=SM('#f4f0e6',.5,sheen=.6)),[('ink',('#f6f2e8','#d8d4d0','#5a5a70','#14141e'),'#2a2a3a','feath',dict(n=(7,10),k=.3,sheen=.8)),('wash',('#f8f4ea','#a8a8b8','#3a3a50','#0c0c14'),'#c02834','feath',dict(n=(7,10),k=.25,sheen=.9)),('vest',('#24242f','#101018'),'#d8b878','dia',dict(n=(14,20),k=.4))],f_odessa,hh=1.75,uni=1.0)
def note_(W,s=1.):return[sp([[-.012*s,-.055*s,0],[0,-.050*s,0],[.028*s,-.044*s,0]],.024*s,.016*s,'gem',W,n=10,prof=PR([0,.5,1],[.5,1,.5])),tube(np.array([[.020*s,-.048*s,0],[.020*s,.080*s,0]]),.005*s,'gold',raw_=True,k=6,w=W),sp([[.020*s,.080*s,0],[.055*s,.050*s,0],[.050*s,.008*s,0]],.014*s,.004*s,'gold',W,n=10,prof=PR([0,.4,1],[1,.8,0]))]
def f_linnea(c):
    dress(c,'silkv','laceb',top=.040);sk2(c,'waltz','lining',y1=-.02,ys=.04,fl=.68,fw=14,fm='silkv');blt(c,'gold');limbs(c,'gold','silkv',claw=0,heel=.056,knee=False,glove='glove');slv(c,'waltz','lining',t0=.02,L=.26,D=.36)
    h=sF(c,('#6a4a3a','#e0b088','#fff4dc'),L=.80,part=-1,ye=.052,seed=111,wave=.075,wf=2.8)
    p,d=h.scalp(-62,46,.036);u=nrm(np.cross(d,A(0,1,0)))
    for k in(1,-1):c.P.append(sp([p,p+u*k*.050+A(0,.022,0),p+u*k*.095+A(0,-.008,0)],.032,.012,'laceb','head',n=12,ref=d,prof=PR([0,.5,1],[.25,1,.6])));c.P.append(sp([p,p+u*k*.02+A(0,-.07,0)+d*.02,p+u*k*.035+A(0,-.15,0)+d*.025],.015,.003,'laceb','head',n=12,ref=d))
    c.P+=gem(p+d*.012,d,A(0,1,0),.013,.013,'gem','gold','oval',w='head')
    # vĩ (tay phải) và đàn (tay trái)
    W='@weapon';c.P+=[tube(cr([A(0,-.10,0),A(.012,.20,0),A(.012,.50,0),A(-.004,.76,0)],30),.0062,'wood_',raw_=True,k=8,w=W),tube(np.array([[-.022,-.06,0],[-.018,.75,0]]),.0028,'glow',raw_=True,k=5,w=W),ball(A(-.010,-.07,0),.016,'gold',W,10),ball(A(-.008,.77,0),.011,'gold',W,8)];wpn(c,'R',False)
    W='@weapon2';y=np.linspace(0,1,40);hw=np.interp(y,[0,.06,.22,.45,.58,.80,.95,1],[.02,.072,.092,.055,.055,.078,.05,.01]);C=np.stack([0*y,.10+.34*y,0*y],1)
    c.P.append(sp(C,1.,.028,'wood_',W,'gold',n=40,ref=A(0,0,1),prof=lambda t:np.interp(t,y,hw)));c.P+=[tube(np.array([[0,.40,.022],[0,.70,.030]]),.012,'ebon',raw_=True,k=8,flat=.7,w=W),tube(np.array([[0,.16,.034],[0,.42,.034]]),.013,'ebon',raw_=True,k=8,flat=.4,w=W),ball(A(0,.72,.028),.018,'wood_',W,12)]+[tube(np.array([[x,.16,.044],[x*.6,.70,.044]]),.0012,'glow',raw_=True,k=4,w=W) for x in(-.009,-.003,.003,.009)]
    for k in(1,-1):c.P.append(tube(cr([A(k*.034,.22,.028),A(k*.044,.25,.029),A(k*.032,.29,.029),A(k*.042,.32,.028)],14),.0026,'ebon',raw_=True,k=5,w=W))
    wpn(c,'L',False,'weapon2');orbs(c,6,lambda W,i:note_(W,1.15),r=.88,y=1.2,sp_=.5,tilt=.30)
mk('linnea','F',('#fff2f8','#c080ff','#ffc890'),'#c890ff','#ffe8f8',dict(eyeh=.92,browang=.12,tilt=.010,smile=.16),dict(iris='#a868e8',iris2='#fff0ff',brow='#8a5a40',lips='#c05878',shad=.45,shadow='#8a5ac0',blush=.18,contour=.45,emit=1.6),'#fce6dc',dict(main='#6a4aa0',mainm=.8,mainr=.2,gold='#f4d090',goldr=.14,suit='#1c1430',cloth='#4a3080',lining='#fbe8f0',gem='#c070ff',gemk=2.4,glow='#fff0d0',boot='#3a2468',glove='#f8f0f4',leather='#3a2468',silkv=SM('#5a3a98',.32,sheen=1.),laceb=SM('#f0d8f4',.4,sheen=.9),wood_=dict(c='#a04a1c',rough=.14,coat=1.),ebon=dict(c='#140e10',rough=.2,coat=.8)),[('waltz',('#fbf0ff','#d0a8f0','#7a50b8','#34206a'),'#fff0d0','dia',dict(n=(9,13),k=.35,sheen=1.))],f_linnea,hh=1.72,uni=.99)
for k_ in('emeric','amara','hector','odessa','linnea'):open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q25 import *\nfrom q25 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
