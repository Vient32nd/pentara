"""q30.py: Cornelius khách sạn vô tận, Horatio kho báu, Rosalba thủy tinh, Tamsin thả diều, Octavio bàn bi"""
from softhair import *
from q24 import loop_
from q27 import lat,star5,lamp_
from q28 import pane_
from q29 import hatb
import q12 as _q, common as _c
TAU=2*math.pi
def box_(W,o,x,y,z,m,M=None):
    v=np.array([[a*x,b*y,c_*z] for a in(-1,1) for b in(-1,1) for c_ in(-1,1)])/2;v=v@(np.eye(3) if M is None else M).T+np.asarray(o,float);F=[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]];V_=[];t=[]
    for f in F:i=len(V_);V_+=[v[j] for j in f];t+=[[i,i+1,i+2],[i,i+2,i+3]]
    return Part(np.array(V_),np.array(t),m,None,W)
def door_(W,o,s,m='doorm'):
    o=np.asarray(o,float);P=[box_(W,o,.10*s,.17*s,.012*s,m)]
    for x in(-1,1):P.append(box_(W,o+A(x*.056*s,0,0),.012*s,.186*s,.022*s,'gold'))
    P+=[box_(W,o+A(0,.092*s,0),.124*s,.012*s,.022*s,'gold')]
    for y,h in((.040,.062),(-.042,.062)):P+=[box_(W,o+A(0,y*s,.007*s),.066*s,h*s,.004*s,'doorl'),box_(W,o+A(0,y*s,-.007*s),.066*s,h*s,.004*s,'doorl')]
    return P+[ball(o+A(.036*s,-.002*s,.014*s),.008*s,'glow',W,10),ball(o+A(.036*s,-.002*s,-.014*s),.008*s,'glow',W,10)]
def key_(W,o,s,m='gold',M=None):
    M=np.eye(3) if M is None else M;o=np.asarray(o,float);T=lambda x,y,z=0:o+M@(A(x,y,z)*s);P=[tube(np.array([T(0,-.10),T(0,.10)]),.009*s,m,raw_=True,k=10,w=W)]
    for a in(0,1,2):t=(a-1)*1.9;P.append(ring3(.027*s,.0075*s,m,26,w=W,o=T(math.sin(t)*.030,-.132-math.cos(t)*.022*(1 if a==1 else -1)),M=M))
    return P+[ball(T(0,-.105),.014*s,'gem',W,12),box_(W,T(.024,.090),.046*s,.012*s,.011*s,m,M),box_(W,T(.024,.066),.046*s,.012*s,.011*s,m,M),box_(W,T(.042,.078),.010*s,.034*s,.011*s,m,M),ring3(.0125*s,.004*s,m,18,w=W,o=T(0,.045),M=M@rotx(math.pi/2))]
def f_corne(c):
    suit(c,'shirt','hall',lin='lining',y1=.04,vest='vest',fl=.42);pads(c,.78,2,'gold',(),'gold',tilt=9);blt(c,'gold',h=.050);limbs(c,'gold','leather',claw=0,heel=.028,glove='glove',ks=.010,knee=False);col(c,'hall','lining',.10,42,.06);loop_(c,3)
    for k in(1,-1):
        for i in range(5):q=c.T(np.array([k*(15+2.2*i)]),np.array([c.Lv['chest']+.075-.055*i]),.060)[0];c.P.append(ball(q,.0105,'gold','body',12))
    sM(c,('#0c0a10','#302a3c','#a8a0c0'),L=.17,part=1,ye=.046,seed=501,wave=.018,up=.42);H=c.H+A(0,.010,0)
    c.P.append(plate(lambda u,v:H+np.stack([np.sin(u*TAU)*(.116-.006*v)*(1-np.clip(v*5-4,0,1)),.128+.082*np.minimum(v*1.25,1),np.cos(u*TAU)*(.126-.006*v)*(1-np.clip(v*5-4,0,1))-.008],-1),'hatm','hatm',tw=0,th=.004,nu=60,nv=20,out='y',back=True,backmat='hatm',w='head',name='pill'))
    X=np.linspace(0,TAU,49);c.P+=[tube(H+np.stack([np.sin(X)*r_,y+0*X,np.cos(X)*(r_+.010)-.008],1),.0055,'gold',raw_=True,k=7,w='head') for r_,y in((.119,.134),(.113,.206))]+[ball(H+A(0,.222,-.008),.012,'gold','head',12)]+gem(H+A(0,.170,.124),A(0,.1,1),A(0,1,0),.013,.017,'gem','gold','oval',w='head')
    for i in range(4):q=c.T(np.array([44.+5*i]),np.array([c.y-.01]),.085)[0];c.P+=key_('hips',q+A(0,-.075-.012*(i%2),0),.62,'gold',rotx(.1*i)@np.diag([1,-1,-1]))
    # xe đẩy hành lý thu nhỏ thành trượng: cột vòm vàng, móc chìa khóa phòng
    W='@weapon';o=pole(c,1.50,.0130,'gold');a=np.linspace(0,math.pi,24)
    c.P+=[tube(np.stack([o[0]+np.cos(a)*.105,o[1]+.05+np.sin(a)*.16,0*a],1),.0095,'gold',raw_=True,k=9,w=W),tube(np.array([o+A(-.105,.05,0),o+A(.105,.05,0)]),.0095,'gold',raw_=True,k=9,w=W),ball(o+A(0,.225,0),.020,'gold',W,14)]+door_(W,o+A(0,.128,0),.70)
    for k in(1,-1):c.P+=[tube(np.array([o+A(k*.105,.05,0),o+A(k*.105,.0,0)]),.003,'gold',raw_=True,k=5,w=W)]+key_(W,o+A(k*.105,-.050,0),.55,'gold',np.diag([1,-1,-1]))
    wpn(c,'R',True);orbs(c,6,lambda W,i:door_(W,(0,0,0),1.05,('doorm','doorb','doorg')[i%3]) if i%2==0 else key_(W,(0,.01,0),.85),r=.94,y=1.15,sp_=.36,tilt=.24)
mk('corne','M',('#fff0dc','#d83a5a','#ffc860'),'#ffb860','#ffe8c0',dict(eyeh=.70,browang=.12,browth=1.1,tilt=.012,smile=.12),dict(iris='#e8a030',iris2='#fff8d8',brow='#17131f',lips='#98605a',shad=.50,shadow='#3a2440',contour=.82,emit=2.4),'#eccfc0',dict(main='#7a1828',mainm=.5,mainr=.3,gold='#f0c060',goldr=.13,suit='#120c10',cloth='#5a1020',lining='#1c4038',gem='#40c890',gemk=2.4,glow='#ffe8a0',boot='#140e10',glove='#f8f2e6',leather='#1c1214',hatm=SM('#7a1426',.4,sheen=1.),doorm=dict(c='#7a2030',rough=.25,coat=.8),doorb=dict(c='#1c4a6a',rough=.25,coat=.8),doorg=dict(c='#1c5a40',rough=.25,coat=.8),doorl=dict(c='#3a1014',rough=.35,coat=.5),shirt=SM('#f8f2e6',.5,sheen=.6)),[('hall',('#8a1c30','#5a0e1e','#2a060e'),'#f0c060','dia',dict(n=(9,13),k=.28,sheen=.9)),('vest',('#1c4a40','#0c2420'),'#f0c060','dia',dict(n=(12,18),k=.4))],f_corne,hh=1.93,uni=1.05,shoulder=1.14,armT=1.0,curlR=68,curlL=36)
def coin_(W,o,s,M=None):
    M=np.eye(3) if M is None else M;return [lathe([(0,-.008*s),(.044*s,-.008*s),(.050*s,-.004*s),(.050*s,.004*s),(.044*s,.008*s),(0,.008*s)],'gold',26,o=np.asarray(o,float),M=M@rotx(math.pi/2),w=W)]+gem(np.asarray(o,float)+M@A(0,0,.009*s),M@A(0,0,1),M@A(0,1,0),.017*s,.021*s,'gem','gold','rhomb',w=W)
def f_horatio(c):
    suit(c,'shirt','vault',lin='lining',y1=.0,vest='vest',fl=.50);pads(c,1.16,3,'ironv',(),'gold',tilt=14);blt(c,'gold',h=.066);limbs(c,'ironv','ironv',claw=0,heel=.026,thigh=True,ks=.022);cp(c,'cape','lining',y1=.06,flare=.54)
    for k in(1,-1):
        q=c.T(np.array([k*70.]),np.array([c.Lv['sh']+.03]),.085)[0];c.P+=[ring3(.044,.008,'gold',34,w='chest',o=q,M=roty(k*1.1)),ring3(.020,.006,'gold',24,w='chest',o=q,M=roty(k*1.1))]+[tube(np.array([q,q+roty(k*1.1)@A(math.sin(a)*.044,math.cos(a)*.044,0)]),.0045,'gold',raw_=True,k=6,w='chest') for a in np.arange(6)/6*TAU]
    t=np.linspace(0,1,19)
    for i,u in enumerate(t):p=c.T(np.array([-46+92*u]),np.array([c.Lv['chest']+.06-.13*math.sin(u*math.pi)]),.066)[0];c.P.append(ring3(.0145,.0045,'gold',16,w='chest',o=p,M=roty(math.pi/2) if i%2 else np.eye(3)))
    c.P+=key_('chest',c.T(np.array([0.]),np.array([c.Lv['chest']-.10]),.080)[0]+A(0,-.03,0),.62,'gold',np.diag([1,-1,-1]))
    h=sM(c,('#3a3a44','#8a8a98','#ffffff'),L=.26,part=-1,ye=.052,seed=511,wave=.022,up=.55,back=-.7);at=_c.facefn(c.f)
    a=np.linspace(0,TAU,33);c.P.append(tube(np.array([at(np.array([c.f.ex+.027*math.cos(x)]),np.array([c.f.ey+.024*math.sin(x)]),.010)[0] for x in a]),.0030,'gold',raw_=True,k=6,w='head'));p0=at(np.array([c.f.ex+.026]),np.array([c.f.ey-.010]),.010)[0];c.P.append(tube(cr([p0,p0+A(.018,-.05,.0),p0+A(.012,-.12,-.01),p0+A(.03,-.17,-.02)],14),.0017,'gold',raw_=True,k=5,w='head'))
    W='@weapon';o=pole(c,1.30,.0165,'ironv',True);c.P+=[ring3(.021,.006,'gold',24,w=W,o=o+A(0,y,0),M=rotx(math.pi/2)) for y in(-.04,-.36,-.70)]
    c.P+=[box_(W,o+A(.085,.10,0),.150,.040,.036,'gold'),box_(W,o+A(.085,.0,0),.150,.040,.036,'gold'),box_(W,o+A(.150,.05,0),.036,.130,.036,'gold'),box_(W,o+A(.060,.05,0),.028,.030,.034,'gem'),tube(np.array([o+A(0,-.02,0),o+A(0,.16,0)]),.022,'gold',raw_=True,k=14,w=W),ball(o+A(0,.175,0),.027,'gem',W,14)]
    c.P+=[ring3(.052,.012,'gold',34,w=W,o=A(math.sin(x)*.050,-.66-math.cos(x)*.045,0)) for x in(-1.9,0,1.9)];wpn(c,'R',True)
    orbs(c,6,lambda W,i:key_(W,(0,.01,0),1.0) if i%2==0 else coin_(W,(0,0,0),1.15),r=.92,y=1.12,sp_=.40,tilt=.24)
mk('horatio','M',('#fff4d8','#ffc040','#50a0ff'),'#ffc850','#fff0b0',dict(eyeh=.72,browang=.24,browth=1.3,tilt=.010),dict(iris='#e0a828',iris2='#fffbd8',brow='#5a5a66',lips='#96685a',shad=.30,contour=.95,emit=2.0),'#e2c0a8',dict(main='#3a4452',mainm=.95,mainr=.26,gold='#f4c450',goldr=.12,suit='#0e1218',cloth='#1c2838',lining='#b8862c',gem='#3a90ff',gemk=2.6,glow='#ffe890',boot='#10151c',glove='#10151c',leather='#20262e',cape='#141c28',ironv=dict(c='#5a6474',metal=.95,rough=.26,coat=.6),shirt=SM('#e8e4dc',.6,sheen=.5)),[('vault',('#28405c','#16263c','#080f1a'),'#f4c450','dia',dict(n=(7,10),k=.5,sheen=.6)),('vest',('#c08a28','#6a4610'),'#fff0b0','dia',dict(n=(12,18),k=.4))],f_horatio,hh=1.96,uni=1.11,shoulder=1.34,armT=1.20,chestx=1.08,curlR=70,curlL=52)
def f_rosalba(c):
    dress(c,'moltv','copv',top=.036);sk2(c,'glas','lining',y1=.0,ys=.06,fl=.66,fw=14,fm='moltv');blt(c,'gold');limbs(c,'gold','copv',claw=0,heel=.046,knee=True,thigh=False,ks=.010,glove='glove');slv(c,'glas','lining',t0=.02,L=.24,D=.36)
    h=sF(c,('#3a0c04','#c8401c','#ffd090'),L=.78,part=-1,ye=.050,seed=521,wave=.062,wf=2.1)
    for i in range(7):  # vương miện giọt thủy tinh
        x=(i-3)*17;p,d=h.scalp(x,47-5*(abs(x)/55)**2,.036);l=.082-.014*abs(i-3);c.P.append(sp([p,p+A(0,l*.5,0)+d*.006,p+A((i-3)*.003,l,0)+d*.014],.0165,.0165,('gla','glb','glc')[i%3],'head',n=14,prof=PR([0,.3,.7,1],[.45,1,.55,.12])));c.P.append(ball(p+A((i-3)*.003,l+.006,0)+d*.014,.0085,('gla','glb','glc')[i%3],'head',10))
    a=np.linspace(-58,58,9)
    for i,x in enumerate(a):q=c.T(np.array([x]),np.array([c.Lv['sh']-.040-.045*math.cos(x*D2*1.4)]),.022)[0];c.P+=[ball(q,.0125,('gla','glb','glc')[i%3],'chest',12),sp([q+A(0,-.008,0),q+A(0,-.030,.003),q+A(0,-.052,.0)],.0095,.0095,('glb','glc','gla')[i%3],'chest',n=9,prof=PR([0,.6,1],[.3,1,.1]))]
    W='@weapon';o=pole(c,1.46,.0110,'copm')  # ống thổi, đầu ống là bầu thủy tinh nóng
    c.P+=[ring3(.0145,.005,'gold',20,w=W,o=A(0,y,0),M=rotx(math.pi/2)) for y in(-.42,-.12,.16)]+[lat(W,o,[(0,-.03),(.018,-.02),(.040,.02),(.074,.075),(.088,.130),(.076,.185),(.044,.222),(.020,.240),(.016,.262),(.022,.275),(0,.280)],'moltg',1.,34),ball(o+A(0,.125,0),.045,'glow',W,16)]
    for i in range(3):a=np.linspace(0,TAU*1.3,40);c.P.append(tube(np.stack([o[0]+np.sin(a+i*2.1)*(.045+.045*np.sin(a/8.2*math.pi)),o[1]+.03+a*.025,np.cos(a+i*2.1)*(.045+.045*np.sin(a/8.2*math.pi))],1),.0048,('gla','glb','glc')[i],raw_=True,k=7,w=W))
    wpn(c,'R',True)
    def va(W,i):
        m=('gla','glb','glc')[i%3]
        if i%2:return [ball((0,0,0),.058,m,W,20),ring3(.058,.004,'gold',30,w=W,M=rotx(.7)),ball((-.018,.022,.044),.012,'glow',W,8)]
        return [lat(W,(0,-.075,0),[(0,0),(.034,0),(.030,.008),(.012,.020),(.038,.052),(.046,.082),(.030,.112),(.013,.132),(.022,.156),(.016,.156),(0,.140)],m,1.,26),ring3(.014,.0035,'gold',18,w=W,o=(0,.056,0),M=rotx(math.pi/2))]
    orbs(c,6,va,r=.90,y=1.18,sp_=.42,tilt=.28)
mk('rosalba','F',('#fff4e4','#ff7030','#40d8e8'),'#ff8a40','#c8fbff',dict(eyeh=.84,browang=.22,tilt=.014,smile=.12),dict(iris='#38c8d8',iris2='#fff4e0',brow='#5a1c0c',lips='#c04838',shad=.48,shadow='#c05020',blush=.16,contour=.55,emit=2.),'#f4d2bc',dict(main='#a85a30',mainm=.85,mainr=.22,gold='#f4c070',goldr=.14,suit='#1a0e0a',cloth='#7a2a14',lining='#a8f0f8',gem='#38d0e8',gemk=2.6,glow='#fff0a0',boot='#5a2a18',glove='#5a2a18',leather='#5a2a18',moltv=SM('#b83a18',.32,sheen=1.),copv=SM('#e89050',.30,sheen=1.),copm=dict(c='#c87a48',metal=1.,rough=.2),moltg=dict(c='#ff9a40',rough=.05,coat=1.,emit=1.1,ec='#ff5a10'),gla=dict(c='#6af0ff',metal=.1,rough=.03,coat=1.,emit=.5,ec='#18b0d0'),glb=dict(c='#ff8a60',metal=.1,rough=.03,coat=1.,emit=.5,ec='#ff4a20'),glc=dict(c='#c8a0ff',metal=.1,rough=.03,coat=1.,emit=.5,ec='#8a50ff')),[('glas',('#e8ffff','#80e0ea','#f08040','#5a1408'),'#fff0c8','dia',dict(n=(9,13),k=.25,sheen=1.))],f_rosalba,hh=1.75,uni=1.0)
def kite_(W,o,s,m1='kr',m2='kw',M=None):
    M=np.eye(3) if M is None else M;o=np.asarray(o,float);T=lambda x,y,z=0:o+M@(A(x,y,z)*s);P=[pane_(W,o,[(0,.10*s),(.066*s,.018*s),(0,.018*s)],m1,.003,M),pane_(W,o,[(0,.10*s),(0,.018*s),(-.066*s,.018*s)],m2,.003,M),pane_(W,o,[(.066*s,.018*s),(0,-.105*s),(0,.018*s)],m2,.003,M),pane_(W,o,[(-.066*s,.018*s),(0,.018*s),(0,-.105*s)],m1,.003,M),tube(np.array([T(0,.10,.004),T(0,-.105,.004)]),.0032*s,'gold',raw_=True,k=5,w=W),tube(np.array([T(-.066,.018,.004),T(.066,.018,.004)]),.0032*s,'gold',raw_=True,k=5,w=W)]
    X=np.linspace(0,1,16);P.append(sp(np.array([T(.022*math.sin(x*8),-.105-.13*x,-.01*x) for x in X]),.0085*s,.002*s,m1,W,n=20))
    for i in range(3):q=T(.022*math.sin((.3+.3*i)*8),-.105-.13*(.3+.3*i),-.004);P+=[sp([q,q+M@A(k*.013*s,.008*s,0),q+M@A(k*.024*s,-.002*s,0)],.009*s,.002*s,m2,W,n=5) for k in(1,-1)]
    return P
def f_tamsin(c):
    dress(c,'skyv','sunv2',top=.034);sk2(c,'wind_','lining',y1=.12,ys=.20,fl=.74,fw=14,fm='skyv');blt(c,'leather',h=.046);limbs(c,'leather','leather',claw=0,heel=.026,thigh=False,glove='glove',ks=.010);slv(c,'white','lining',t0=.02,L=.22,D=.36);scarf(c.b,c.P,c.T,c.Lv,'kr',.018,2,tails=((-1,.86,.052),(1.2,.70,.046)),back=True)
    h=sF(c,('#5a3a1c','#d09a50','#fff4c8'),L=.52,part=1,ye=.052,seed=531,wave=.080,wf=2.7)
    for az,e,s,a,b in((56,46,.42,'kr','kw'),(74,34,.32,'kb','kw')):p,d=h.scalp(az,e,.040);c.P+=kite_('head',p,s,a,b,align(d,A(.4,1,0)))
    X=np.linspace(-75,75,40);c.P.append(tube(np.array([h.scalp(x,47-5*(abs(x)/75)**2,.034)[0] for x in X]),.0070,'kr',raw_=True,k=7,flat=.5,w='head'))
    # diều lớn đeo lưng như đôi cánh
    for k in(1,-1):
        b=A(k*.05,c.Lv['chest']+.06,-.15);T=lambda x,y,z:b+A(k*x,y,z)
        P_=[T(0,.10,0),T(.34,.36,-.10),T(.66,.30,-.20),T(.46,.06,-.14),T(.30,-.20,-.10),T(0,-.16,0)];tr=[(0,1,3,'kr'),(1,2,3,'kw'),(0,3,4,'kb'),(0,4,5,'kw')]
        for i,j,l,m in tr:
            v=np.array([P_[i],P_[j],P_[l]]);n=nrm(np.cross(v[1]-v[0],v[2]-v[0]));c.P.append(Part(np.vstack([v+n*.002,v-n*.002]),np.array([[0,1,2],[3,5,4]]),m,None,'chest'))
        c.P+=[tube(np.array([P_[0],P_[j]]),.0065,'gold',raw_=True,k=6,w='chest') for j in(1,3,4)]+[tube(np.array([P_[1],P_[2]]),.0055,'gold',raw_=True,k=6,w='chest'),tube(np.array([P_[3],P_[2]]),.0055,'gold',raw_=True,k=6,w='chest')]+[ball(P_[2],.013,'gold','chest',10)]
    W='@weapon';o=pole(c,1.10,.0130,'woodk',True)  # cuộn dây trên gậy, diều bay ở đầu
    c.P+=[lat(W,o+A(0,-.12,0),[(0,-.055),(.062,-.055),(.062,-.043),(.034,-.036),(.034,.036),(.062,.043),(.062,.055),(0,.055)],'gold',1.,30),lat(W,o+A(0,-.12,0),[(.036,-.036),(.050,-.030),(.053,0),(.050,.030),(.036,.036)],'kr',1.,26)]+kite_(W,o+A(.02,.26,.02),1.55,'kr','kw')+[tube(cr([o+A(.05,-.12,0),o+A(.09,.04,.03),o+A(.02,.20,.02)],14),.0018,'glow',raw_=True,k=4,w=W)]+kite_(W,o+A(-.13,.12,-.02),.75,'kb','kw',rotz_(.45));wpn(c,'R',True)
    orbs(c,7,lambda W,i:kite_(W,(0,.03,0),1.15,('kr','kb','ky')[i%3],'kw'),r=.95,y=1.3,sp_=.55,tilt=.36)
def rotz_(a):s_,k_=math.sin(a),math.cos(a);return np.array([[k_,-s_,0],[s_,k_,0],[0,0,1.]])
mk('tamsin','F',('#fffdf0','#40a8ff','#ff5a50'),'#60b8ff','#fff4d0',dict(eyeh=1.0,browang=.04,tilt=.006,smile=.32),dict(iris='#4aa8f0',iris2='#ffffff',brow='#8a6030',lips='#d86a60',shad=.18,shadow='#60a0d0',blush=.28,contour=.4,emit=1.4),'#fbdcc8',dict(main='#d8a868',mainm=.3,mainr=.4,gold='#f0c070',goldr=.2,suit='#16202c',cloth='#2a6ab0',lining='#fff4d8',gem='#ff5a48',gemk=2.2,glow='#ffffff',boot='#7a4c28',glove='#8a5a34',leather='#8a5a34',skyv=SM('#2f7cc8',.45,sheen=.9),sunv2=SM('#fff0c8',.5,sheen=.8),white=SM('#fffaf0',.6,sheen=.7),kr=dict(c='#f0483c',rough=.55,emit=.16,ec='#ff3020'),kw=dict(c='#fff8e8',rough=.55,emit=.12,ec='#fff0d0'),kb=dict(c='#3a90e8',rough=.55,emit=.16,ec='#2070ff'),ky=dict(c='#ffc838',rough=.55,emit=.16,ec='#ffa010'),woodk=dict(c='#b88448',rough=.5,coat=.4)),[('wind_',('#fffaf0','#b8e0ff','#4a98e0','#1c4a88'),'#ffffff','dia',dict(n=(8,12),k=.22,sheen=.9))],f_tamsin,hh=1.68,uni=.97)
def f_octavio(c):
    suit(c,'shirt','neon',lin='lining',y1=.10,vest='vest',fl=.46);pads(c,.90,2,'chrom',(),'nblu',tilt=12);blt(c,'chrom',h=.052);limbs(c,'chrom','leather',claw=0,heel=.028,thigh=True,glove='glove',ks=.016);col(c,'neon','lining',.14,46,.10)
    for k in(1,-1):
        for i in range(3):q=c.T(np.array([k*(26-3*i)]),np.array([c.Lv['chest']+.04-.075*i]),.066)[0];c.P+=[ring3(.021,.0055,'chrom',26,w='body',o=q),ball(q,.0145,('npk','nblu','nyl')[i],'body',14)]
    sM(c,('#1c0a34','#7a2ad0','#ff80e0'),L=.30,part=1,ye=.046,seed=541,wave=.030,up=.95,back=-.7);at=_c.facefn(c.f)
    X=np.linspace(-.098,.098,34)
    c.P.append(plate(lambda u,v:np.array([[at(np.array([(uu-.5)*.196]),np.array([c.f.ey+.024-.050*vv+.010*abs(uu-.5)]),.014)[0] for uu,vv in zip(ru,rv)] for ru,rv in zip(np.atleast_2d(u),np.atleast_2d(v))]).reshape(np.shape(u)+(3,)),'visr','chrom',tw=.003,th=.003,nu=40,nv=6,sides='tb',out='z',back=True,backmat='visr',w='head',name='visor'))
    W='@weapon';o=pole(c,1.12,.0150,'chrom',True)  # búa cần bi: đầu là nút bật tròn phát sáng
    c.P+=[lathe([(0,-.085),(.078,-.085),(.090,-.070),(.090,-.052),(.062,-.044),(.062,.044),(.090,.052),(.090,.070),(.078,.085),(0,.085)],'chrom',34,o=o+A(0,.07,0),M=rotz_(math.pi/2),w=W),lathe([(.064,-.040),(.070,-.034),(.070,.034),(.064,.040)],'npk',34,o=o+A(0,.07,0),M=rotz_(math.pi/2),w=W)]
    for k in(1,-1):M=rotz_(-k*math.pi/2);c.P+=[lathe([(0,0),(.060,0),(.054,.022),(.030,.036),(0,.040)],'nblu',28,o=o+A(k*.085,.07,0),M=M,w=W)]+star5(W,o+A(k*.128,.07,0),.030,'nyl',roty(math.pi/2))[:1]
    a=np.linspace(0,TAU*7,150);c.P.append(tube(np.stack([o[0]+np.sin(a)*.024,o[1]-.06-a*.0062,np.cos(a)*.024],1),.0040,'chrom',raw_=True,k=6,w=W));c.P.append(ball(o+A(0,.185,0),.030,'chrom',W,18));wpn(c,'R',True)
    def ob(W,i):
        if i%2==0:return [ball((0,0,0),.056,'chrom',W,24),ring3(.070,.0035,('npk','nblu','nyl')[i//2%3],34,w=W,M=rotx(1.2))]
        m=('nblu','nyl','npk')[i//2%3];return [lathe([(0,-.050),(.052,-.050),(.040,-.036),(.036,.0),(.062,.016),(.064,.034),(.040,.052),(0,.058)],m,30,w=W),ring3(.058,.008,'chrom',34,w=W,o=(0,.006,0),M=rotx(math.pi/2)),ball((0,.058,0),.012,'glow',W,10)]
    orbs(c,6,ob,r=.92,y=1.12,sp_=.70,tilt=.28)
mk('octavio','M',('#fff0ff','#ff40c0','#30c8ff'),'#ff60d0','#c0f4ff',dict(eyeh=.76,browang=.22,browth=1.1,tilt=.012,smile=.24),dict(iris='#30c8ff',iris2='#fff0ff',brow='#3a1460',lips='#b06078',shad=.30,contour=.76,emit=2.2),'#d8a888',dict(main='#8a90a8',mainm=.95,mainr=.14,gold='#d8dcec',goldr=.12,suit='#0e0a18',cloth='#2a1450',lining='#ff50c0',gem='#30d0ff',gemk=3.,glow='#ffffff',boot='#140e20',glove='#140e20',leather='#1c1430',chrom=dict(c='#eef2ff',metal=1.,rough=.05,coat=1.),npk=dict(c='#ff50c0',rough=.15,coat=1.,emit=1.3,ec='#ff20a0'),nblu=dict(c='#40d0ff',rough=.15,coat=1.,emit=1.3,ec='#10a0ff'),nyl=dict(c='#ffe040',rough=.15,coat=1.,emit=1.2,ec='#ffb000'),visr=dict(c='#40d8ff',rough=.05,coat=1.,emit=.7,ec='#10a0ff'),shirt=SM('#1c1430',.5,sheen=.7)),[('neon',('#4a1c8a','#2a0e58','#0e0424'),'#ff60d0','dia',dict(n=(8,12),k=.55,sheen=.8)),('vest',('#1c5ab0','#0c1c50'),'#60f0ff','dia',dict(n=(12,18),k=.5))],f_octavio,hh=1.88,uni=1.06,shoulder=1.20,armT=1.08,curlR=70,curlL=40)
_c.HATS|={'corne'}
for k_ in('corne','horatio','rosalba','tamsin','octavio'):open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q30 import *\nfrom q30 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
