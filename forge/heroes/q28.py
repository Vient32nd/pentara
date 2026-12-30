"""q28.py: Finnian câu trăng, Auberon kiến trúc sư, Melisande nuôi ong, Lenore nhiếp ảnh, Auguste bếp trưởng"""
from softhair import *
from q24 import loop_
from q27 import lat
import q12 as _q, common as _c
TAU=2*math.pi
def fish_(W,o,s,m='fishm',f='finm'):
    o=np.asarray(o,float);P=[sp([o+A(0,0,.10*s),o+A(0,.006*s,.02*s),o+A(0,0,-.07*s),o+A(0,0,-.10*s)],.030*s,.046*s,m,W,n=16,ref=A(1,0,0),prof=PR([0,.3,.75,1],[.15,1,.45,.2]))]
    for k in(1,-1):P+=[sp([o+A(0,0,-.09*s),o+A(0,k*.030*s,-.135*s),o+A(0,k*.062*s,-.175*s)],.022*s,.003*s,f,W,n=9,ref=A(1,0,0),prof=PR([0,.5,1],[.4,1,.1])),sp([o+A(k*.026*s,-.006*s,.03*s),o+A(k*.060*s,-.022*s,.0),o+A(k*.078*s,-.028*s,-.035*s)],.018*s,.003*s,f,W,n=8,prof=PR([0,.5,1],[.5,1,.1])),ball(o+A(k*.022*s,.012*s,.066*s),.0075*s,'glow',W,8)]
    return P+[sp([o+A(0,.036*s,.045*s),o+A(0,.074*s,-.005*s),o+A(0,.060*s,-.060*s)],.018*s,.003*s,f,W,n=9,ref=A(1,0,0),prof=PR([0,.5,1],[.5,1,.1]))]
def f_finn(c):
    suit(c,'shirt','oil',lin='lining',y1=.04,vest='vest',fl=.50);col(c,'oil','lining',.11,44,.08);blt(c,'leather',h=.056);limbs(c,'leather','leather',claw=0,heel=.024,glove='glove',ks=.010,knee=False);scarf(c.b,c.P,c.T,c.Lv,'knit',.022,2,tails=((1,.44,.052),),back=False)
    sM(c,('#10182c','#3c5478','#d8e8ff'),L=.38,part=1,ye=.044,seed=301,wave=.032,up=.35,back=-.5);H=c.H+A(0,.004,0)
    c.P.append(plate(lambda u,v:H+np.stack([np.sin(u*TAU)*(.126+.150*v),.142-.050*v**1.5+.010*np.sin(u*TAU*2+.6)*v,np.cos(u*TAU)*(.134+.150*v)-.008],-1),'strawm','gold',tw=.005,th=.006,nu=84,nv=10,sides='b',out='y',back=True,backmat='strawm',w='head',name='brim'))
    c.P.append(plate(lambda u,v:H+np.stack([np.sin(u*TAU)*.128*np.cos(v*1.5)**.42,.138+.092*np.sin(v*1.57)**.7,np.cos(u*TAU)*.136*np.cos(v*1.5)**.42-.008],-1),'strawm','strawm',tw=0,th=.004,nu=56,nv=12,out='y',back=True,backmat='strawm',w='head',name='crown'))
    X=np.linspace(0,TAU,49);c.P.append(tube(H+np.stack([np.sin(X)*.131,.158+0*X,np.cos(X)*.139-.008],1),.011,'oil',raw_=True,k=8,flat=.5,w='head'))
    for k in range(3):p=H+A(.075+.030*k,.166-.004*k,.118-.032*k);c.P+=[tube(cr([p,p+A(.01,.045,.02),p+A(.03,.062,.0)],10),.0022,'gold',raw_=True,k=5,w='head'),ball(p+A(.008,.012,.012),.008,('gem','glow','gold')[k],'head',8)]
    W='@weapon';Y=cr([A(0,-.36,0),A(0,.30,0),A(0,.90,.02),A(0,1.36,.12),A(0,1.60,.32)],60)
    c.P.append(sp(Y,.0145,.0145,'bamboo',W,n=60,prof=PR([0,.3,1],[1,.8,.25])));c.P+=[ring3(.017-.0012*i,.004,'gold',20,w=W,o=A(0,.12+.19*i,.0),M=rotx(math.pi/2)) for i in range(7)]
    c.P+=[lat(W,(.0,-.10,.035),[(0,-.03),(.040,-.03),(.040,-.024),(.022,-.02),(.022,.02),(.040,.024),(.040,.03),(0,.03)],'gold',1.,24,rotz(math.pi/2) if 'rotz' in globals() else Z90),tube(cr([A(0,1.60,.32),A(.0,1.25,.40),A(0,.98,.42)],20),.0014,'glow',raw_=True,k=4,w=W),ball(A(0,.94,.42),.034,'moonb',W,18),ring3(.046,.003,'gold',30,w=W,o=A(0,.94,.42)),tube(cr([A(0,.905,.42),A(0,.86,.42),A(0,.835,.45),A(0,.86,.475)],16),.0035,'gold',raw_=True,k=6,w=W)];wpn(c,'R',True)
    orbs(c,6,lambda W,i:fish_(W,(0,0,0),1.35),r=.95,y=1.1,sp_=.50,tilt=.24)
mk('finn','M',('#fff4d8','#4a88ff','#ffd878'),'#6aa8ff','#fff0b8',dict(eyeh=.78,browang=.08,browth=1.15,tilt=.008,smile=.16),dict(iris='#78b0f0',iris2='#fff8d8',brow='#1c2840',lips='#a07060',shad=.28,contour=.80,emit=2.0),'#e2bfa4',dict(main='#2a3a58',mainm=.7,mainr=.3,gold='#d8b468',goldr=.2,suit='#10141e',cloth='#1c2c4a',lining='#e0a838',gem='#4a98ff',gemk=2.4,glow='#fff4c0',boot='#241a14',glove='#3a2a1e',leather='#4a3222',strawm=dict(c='#d8b878',rough=.8),bamboo=dict(c='#a87a40',rough=.35,coat=.6),moonb=dict(c='#fff2c0',rough=.3,emit=2.2,ec='#ffdc80'),fishm=dict(c='#8ac0ff',metal=.4,rough=.12,coat=1.,emit=.5,ec='#2a78ff'),finm=dict(c='#ffe0a0',rough=.3,emit=.9,ec='#ffb840'),knit=SM('#e0b048',.8,sheen=.7),shirt=SM('#ece4d4',.7,sheen=.4)),[('oil',('#24406c','#142844','#0a1424'),'#e0b868','dia',dict(n=(9,13),k=.22,sheen=.7)),('vest',('#7a4a2c','#3c2214'),'#e8c080','dia',dict(n=(12,18),k=.3))],f_finn,hh=1.90,uni=1.05,shoulder=1.16,armT=1.02,curlR=68,curlL=36)
GL=('gl1','gl2','gl3','gl4')
def pane_(W,o,P2,m,th=.006,M=None):
    v=np.array([[x,y,0] for x,y in P2],float);k=len(v);ct=v.mean(0);V_=np.vstack([v+A(0,0,th),v-A(0,0,th),[ct+A(0,0,th*1.7)],[ct-A(0,0,th*1.7)]]);t=[]
    for i in range(k):j=(i+1)%k;t+=[[2*k,j,i],[2*k+1,k+i,k+j],[i,j,k+j],[i,k+j,k+i]]
    V_=(V_@(np.eye(3) if M is None else M).T)+np.asarray(o,float);return Part(V_,np.array(t),m,None,W)
def rose_(W,o,R):
    o=np.asarray(o,float);P=[ring3(R,.030*R,'stonem',72,w=W,o=o),ring3(R*.60,.018*R,'stonem',56,w=W,o=o),ring3(R*.22,.022*R,'gold',36,w=W,o=o),ball(o,R*.15,'gem',W,16)]
    for i in range(12):
        a=i/12*TAU;d=A(math.sin(a),math.cos(a),0);n=A(math.cos(a),-math.sin(a),0);P.append(tube(np.array([o+d*R*.22,o+d*R]),.011*R,'stonem',raw_=True,k=6,w=W));b=(i+.5)/12*TAU;d=A(math.sin(b),math.cos(b),0);n=A(math.cos(b),-math.sin(b),0)
        for r0,r1,h,g in((.25,.57,.105,i%4),(.64,.96,.20,(i+2)%4)):q=[d*R*r0,d*R*(r0*.5+r1*.5)+n*R*h*.8,d*R*r1+n*R*h*.55,d*R*r1-n*R*h*.55,d*R*(r0*.5+r1*.5)-n*R*h*.8];P.append(pane_(W,o,[(x[0],x[1]) for x in q],GL[g],.004))
    return P
def f_aub(c):
    suit(c,'shirt','arch',lin='lining',y1=-.02,vest='vest',fl=.50);pads(c,.98,3,'stonem',(),'gold',tilt=13);blt(c,'gold',h=.052);limbs(c,'gold','leather',claw=0,heel=.028,glove='glove',ks=.016,thigh=True);cp(c,'cape','lining',y1=.0,flare=.56);loop_(c,2)
    sM(c,('#4a3c34','#b0a090','#fff8ec'),L=.62,part=-1,ye=.052,seed=311,wave=.026,up=.45,back=-.5)
    o=A(0,c.Lv['chest']+.27,-.29);c.P+=rose_('@halo',o,.42);c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.05)
    W='@weapon';o=pole(c,1.20,.0150,'stonem',True)
    c.P+=[ball(o+A(0,.03,0),.038,'gold',W,18),ring3(.050,.008,'gold',30,w=W,o=o+A(0,.03,0)),tube(np.array([o+A(0,.05,0),o+A(0,.14,0)]),.012,'gold',raw_=True,k=8,w=W),ball(o+A(0,.15,0),.018,'gem',W,12)]
    for k in(1,-1):c.P.append(sp([o+A(k*.02,.03,0),o+A(k*.13,.20,0),o+A(k*.20,.40,0),o+A(k*.215,.60,0)],.026,.016,'steel',W,'gold',n=26,prof=PR([0,.5,.85,1],[1,.8,.5,0])))
    X=np.linspace(-1,1,30);c.P.append(tube(np.stack([o[0]+X*.175,o[1]+.33-.035*X**2,0*X],1),.0065,'gold',raw_=True,k=7,w=W));c.P+=[pane_(W,o+A(0,.24,0),[(0,-.10),(.075,.05),(.055,.085),(-.055,.085),(-.075,.05)],'gl2',.005)];wpn(c,'R',True)
    S_=[(0,-.095),(.050,-.02),(.042,.075),(0,.105),(-.042,.075),(-.050,-.02)]
    orbs(c,6,lambda W,i:[pane_(W,(0,0,0),S_,GL[i%4],.007)]+[tube(np.array([[*S_[j],0],[*S_[(j+1)%6],0]]),.0055,'gold',raw_=True,k=6,w=W) for j in range(6)],r=.92,y=1.2,sp_=.32,tilt=.22)
mk('aub','M',('#fff6e8','#e86aa0','#6ac8ff'),'#f0a0c0','#fff0d8',dict(eyeh=.70,browang=.20,browth=1.1,tilt=.012,smile=.06),dict(iris='#d06aa0',iris2='#fff4e0',brow='#6a5a4c',lips='#a4705e',shad=.30,contour=.80,emit=2.0),'#ecd2c0',dict(main='#c8b8a0',mainm=.2,mainr=.4,gold='#e8c070',goldr=.14,suit='#1c1820',cloth='#5a4a58',lining='#8a2a5a',gem='#ff5a98',gemk=2.4,glow='#fff0d0',boot='#2a2028',glove='#ece4d8',leather='#3a2a2c',cape='#3a1c34',steel='#f0f0fa',stonem=dict(c='#d8ccb8',rough=.6,metal=.05),gl1=dict(c='#ff4a78',rough=.06,coat=1.,emit=.9,ec='#ff2060'),gl2=dict(c='#4aa8ff',rough=.06,coat=1.,emit=.9,ec='#2080ff'),gl3=dict(c='#ffc040',rough=.06,coat=1.,emit=.9,ec='#ff9a10'),gl4=dict(c='#5ad890',rough=.06,coat=1.,emit=.8,ec='#20c070'),shirt=SM('#f6eee0',.6,sheen=.5)),[('arch',('#efe4d2','#cbb9a4','#8a7484'),'#8a2a5a','dia',dict(n=(6,9),k=.4,sheen=.5)),('vest',('#7a2a54','#40122c'),'#f0c878','dia',dict(n=(12,18),k=.4))],f_aub,hh=1.94,uni=1.08,shoulder=1.22,armT=1.04,curlR=72,curlL=42)
def bee_(W,s=1.):
    P=[sp([(0,.004*s,.022*s),(0,0,-.03*s),(0,-.010*s,-.085*s),(0,-.016*s,-.118*s)],.038*s,.038*s,'beey',W,n=16,prof=PR([0,.35,.8,1],[.6,1,.55,0])),ball((0,.006*s,.040*s),.030*s,'furb',W,12),ball((0,.004*s,.076*s),.021*s,'beek',W,12)]
    P+=[ring3(r*s,.0060*s,'beek',22,w=W,o=(0,y*s,z*s)) for z,r,y in((-.018,.038,.0),(-.050,.031,-.006),(-.078,.022,-.010))]
    for k in(1,-1):P+=[sp([(k*.012*s,.028*s,.035*s),(k*.070*s,.066*s,.015*s),(k*.112*s,.070*s,-.030*s)],.030*s,.002*s,'wingm',W,n=12,prof=PR([0,.6,1],[.25,1,.4])),sp([(k*.012*s,.026*s,.02*s),(k*.050*s,.046*s,-.022*s),(k*.070*s,.046*s,-.055*s)],.020*s,.002*s,'wingm',W,n=9,prof=PR([0,.6,1],[.25,1,.4])),ball((k*.014*s,.010*s,.088*s),.0085*s,'glow',W,8),tube(cr([A(k*.007*s,.018*s,.088*s),A(k*.016*s,.042*s,.100*s),A(k*.028*s,.046*s,.116*s)],8),.0020*s,'beek',raw_=True,k=5,w=W)]
    return P
HX=[(math.sin(i/6*TAU),math.cos(i/6*TAU)) for i in range(6)]
def comb_(W,o,s,M=None,m='honey'):
    o=np.asarray(o,float);M=np.eye(3) if M is None else M;v=np.array([[x*s,y*s,0] for x,y in HX])@M.T+o
    return [pane_(W,o,[(x*s*.86,y*s*.86) for x,y in HX],m,.10*s,M)]+[tube(np.array([v[i],v[(i+1)%6]]),.10*s,'gold',raw_=True,k=6,w=W) for i in range(6)]
def f_meli(c):
    dress(c,'amberv','blackv',top=.040);sk2(c,'hive','lining',y1=-.02,ys=.04,fl=.66,fw=15,fm='amberv');blt(c,'gold');limbs(c,'gold','blackv',claw=0,heel=.056,knee=False,thigh=False,glove='glove');pads(c,.66,2,'gold',(),'gold',tilt=10);slv(c,'hive','lining',t0=.02,L=.26,D=.38)
    h=sF(c,('#2a1204','#c87818','#fff0a0'),L=.84,mid=True,ye=.056,seed=321,wave=.060,wf=2.2)
    for x,e,s in((0,48,.024),(-19,45,.019),(19,45,.019),(-37,40,.016),(37,40,.016),(-10,58,.015),(10,58,.015)):
        p,d=h.scalp(x,e,.036);z=nrm(d);xx=nrm(np.cross(A(0,1,0),z));c.P+=comb_('head',p,s,np.stack([xx,np.cross(z,xx),z],1))
    for k in(1,-1):  # cánh ong trong suốt sau lưng
        for L_,y,w_ in((.62,.34,.15),(.42,.02,.11)):b=A(k*.05,c.Lv['chest']+.06,-.13);c.P.append(sp([b,b+A(k*L_*.55,y*.8,-.10),b+A(k*L_,y,-.16)],w_,.003,'wingm','chest','gold',n=24,ref=A(0,.2,1),prof=PR([0,.55,.9,1],[.12,1,.6,.1])))
    W='@weapon';o=pole(c,1.45,.0125,'gold')
    for y,R in((.02,.040),(.055,.062),(.095,.074),(.135,.070),(.172,.052),(.200,.028)):c.P.append(ring3(R*.62,R*.42,'honey',30,w=W,o=o+A(0,y,0),M=rotx(math.pi/2)))
    c.P+=[ball(o+A(0,.10,0),.052,'honey',W,16),ball(o+A(0,.085,.072),.020,'beek',W,12),ball(o+A(0,.235,0),.016,'gem',W,12)]+[xf(x,np.eye(3),o+A(.10,.19,.05)) for x in bee_(W,.7)];wpn(c,'R',True)
    orbs(c,7,lambda W,i:bee_(W,1.0),r=.92,y=1.2,sp_=.8,tilt=.34)
mk('meli','F',('#fff8dc','#ffb020','#ff7a30'),'#ffb830','#fff0a8',dict(eyeh=.84,browang=.26,tilt=.015,smile=.12),dict(iris='#f0a010',iris2='#fff8c0',brow='#3a1c08',lips='#b0442c',shad=.62,shadow='#a05a10',blush=.12,contour=.55,emit=2.2),'#f2d0b0',dict(main='#c88a1c',mainm=.8,mainr=.2,gold='#f8c848',goldr=.13,suit='#140e08',cloth='#3a2408',lining='#ffd870',gem='#ff8a10',gemk=2.6,glow='#fff2a0',boot='#1c140a',glove='#1c140a',leather='#1c140a',amberv=SM('#d89018',.3,sheen=1.),blackv=SM('#17110c',.35,sheen=.8),honey=dict(c='#ffb020',rough=.08,coat=1.,emit=.6,ec='#ff8a00'),beey=dict(c='#ffbc28',rough=.3,coat=.6,emit=.35,ec='#ff9000'),beek=dict(c='#1a120c',rough=.2,coat=.8),furb=SM('#e0a030',.9,sheen=1.),wingm=dict(c='#fff4d0',rough=.08,coat=1.,emit=.5,ec='#ffe090')),[('hive',('#fff2b8','#f0b030','#7a4208','#160e06'),'#ffe080','dia',dict(n=(9,13),k=.6,sheen=.9))],f_meli,hh=1.76,uni=1.0)
def cam_(W,o,s=1.):
    o=np.asarray(o,float);Mz=rotx(math.pi/2)
    def bx(x,y,z,m,q):v=np.array([[a*x,b*y,c_*z] for a in(-1,1) for b in(-1,1) for c_ in(-1,1)])*s/2+o+np.array(q)*s;return Part(v,np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]]),m,None,W)
    P=[bx(.20,.17,.07,'woodc',(0,0,-.05)),bx(.215,.010,.085,'gold',(0,.088,-.05)),bx(.215,.010,.085,'gold',(0,-.088,-.05))]
    for i in range(5):k=1-.09*i;P.append(bx(.165*k,.145*k,.010,'bell1' if i%2 else 'bell2',(0,0,-.008+.013*i)))
    return P+[bx(.125,.125,.012,'woodc',(0,0,.060)),lat(W,o+A(0,0,.064*s),[(.040,0),(.052,.004),(.052,.034),(.046,.044),(.040,.040),(.040,0)],'gold',s,30,Mz),ball(o+A(0,0,.082*s),.034*s,'lensm',W,18),ball(o+A(.072*s,.118*s,-.045*s),.026*s,'glow',W,14),ring3(.032*s,.005*s,'gold',26,w=W,o=o+A(.072*s,.118*s,-.040*s))]
def foto_(W,i=0,s=1.):
    a,b=.062*s,.078*s;P=[pane_(W,(0,0,0),[(-a,-b),(a,-b),(a,b),(-a,b)],'papr',.003),pane_(W,(0,.010*s,.0032),[(-a*.84,-b*.70),(a*.84,-b*.70),(a*.84,b*.76),(-a*.84,b*.76)],('ph1','ph2','ph3')[i%3],.002)]
    return P+[ball((0,.026*s,.008),.018*s,'papr',W,12),sp([(0,-.040*s,.007),(0,-.012*s,.007),(0,.008*s,.007)],.036*s,.003*s,'papr',W,n=8,ref=A(0,0,1),prof=PR([0,.6,1],[1,.8,.3]))]
def f_lenore(c):
    dress(c,'blackv','ivoryv',top=.034);sk2(c,'film','lining',y1=.06,ys=.12,fl=.60,fw=14,fm='blackv');blt(c,'silver_',h=.05);limbs(c,'silver_','leather',claw=0,heel=.052,knee=False,thigh=False,glove='glove');slv(c,'ivoryv','lining',t0=.02,L=.22,D=.32)
    a=np.linspace(-180,180,60);c.P.append(tube(c.T(a,np.full(60,c.Lv['neck']-.030),.024),.0085,'redv',raw_=True,k=8,flat=.4,w='chest'));q=c.T(np.array([0.]),np.array([c.Lv['neck']-.034]),.034)[0];c.P+=gem(q,A(0,0,1),A(0,1,0),.014,.018,'gem','silver_','oval',w='chest')
    h=sF(c,('#0c0c10','#3c3c48','#f4f0f0'),L=.56,part=1,ye=.050,seed=331,wave=.032,wf=1.6)
    p,d=h.scalp(-38,60,.058);M=align(d,A(0,1,0));P=[lathe([(0,0),(.092,0),(.094,.006),(.050,.012),(.046,.070),(.050,.076),(0,.080)],'blackh',34,o=p,M=M@rotx(math.pi/2),w='head')]
    c.P+=P;c.P.append(tube((np.stack([np.cos(a*D2)*.050,np.sin(a*D2)*.050,0*a+.018],1)@M.T)+p,.0075,'redv',raw_=True,k=7,w='head'))
    for j in range(3):q=p+M@A(.045,.0,.022);c.P.append(sp([q,q+A(-.05-.02*j,.06,-.02),q+A(-.12-.02*j,.05+.02*j,-.06)],.022,.003,'redv','head',n=14,prof=PR([0,.5,1],[.3,1,.1])))
    c.P+=cam_('@weapon',A(0,.10,.06),1.15)+[tube(np.array([[0,-.12,.02],[0,.02,.02]]),.014,'leather',raw_=True,k=10,w='@weapon')];wpn(c)
    orbs(c,6,lambda W,i:foto_(W,i,1.25),r=.92,y=1.2,sp_=.45,tilt=.28)
mk('lenore','F',('#ffffff','#ff4050','#c0c8e0'),'#ffffff','#ffd8d8',dict(eyeh=.80,browang=.22,tilt=.015,smile=.04),dict(iris='#9098a8',iris2='#ffffff',brow='#141418',lips='#b8142c',shad=.70,shadow='#3a3a46',blush=.06,contour=.6,emit=2.0),'#f8e8e2',dict(main='#c8ccd8',mainm=.95,mainr=.16,gold='#d8dce8',goldr=.14,suit='#0c0c10',cloth='#1a1a20',lining='#c0182c',gem='#ff2438',gemk=2.6,glow='#ffffff',boot='#121216',glove='#121216',leather='#1c1a1c',silver_=dict(c='#d8dce8',metal=1.,rough=.16),blackv=SM('#141418',.3,sheen=.9),blackh=SM('#17171d',.4,sheen=.9),ivoryv=SM('#f6f2ea',.45,sheen=.9),redv=SM('#c4142a',.35,sheen=1.),woodc=dict(c='#4a2414',rough=.2,coat=1.),bell1=dict(c='#1a1416',rough=.7),bell2=dict(c='#8a1a26',rough=.6),lensm=dict(c='#28304a',rough=.02,coat=1.,emit=.35,ec='#7090ff'),papr=dict(c='#fbf6ea',rough=.6,emit=.18,ec='#fff4e0'),ph1=dict(c='#5a4838',rough=.4,coat=.6),ph2=dict(c='#38424e',rough=.4,coat=.6),ph3=dict(c='#6a2028',rough=.4,coat=.6)),[('film',('#f4f0ea','#a0a0ac','#34343e','#0a0a0e'),'#ffffff','dia',dict(n=(7,10),k=.5,sheen=.9))],f_lenore,hh=1.76,uni=1.0)
def f_auguste(c):
    suit(c,'shirt','chef',lin='lining',y1=.10,vest='chefw',fl=.42);col(c,'chef','redv',.07,38,.03);blt(c,'leather',h=.054);limbs(c,'gold','leather',claw=0,heel=.024,glove='glove',ks=.010,knee=False)
    for k in(1,-1):
        for i in range(5):q=c.T(np.array([k*17.]),np.array([c.Lv['chest']+.055-.052*i]),.060)[0];c.P.append(ball(q,.0105,'gold','body',12))
    q=c.T(np.array([0.]),np.array([c.Lv['sh']-.004]),.052)[0]
    for k in(1,-1):c.P+=[sp([q,q+A(k*.034,-.035,.012),q+A(k*.052,-.095,.010)],.024,.006,'redv','chest',n=12,prof=PR([0,.5,1],[.4,1,.2]))]
    a=np.linspace(-180,180,60);c.P+=[ball(q,.020,'redv','chest',12)]
    for i,az in enumerate((-70,-58,-46)):q=c.T(np.array([az*1.]),np.array([c.y+.01]),.075)[0];c.P+=[sp([q+A(0,.02,0),q+A(0,-.05,0),q+A(0,-.14-.02*i,0)],.016,.004,'steel','hips',n=10,prof=PR([0,.7,1],[1,.9,0])),tube(np.array([q+A(0,.02,0),q+A(0,.075,0)]),.0085,'leather',raw_=True,k=8,w='hips')]
    sM(c,('#2a1008','#7a3414','#ffc080'),L=.16,part=-1,ye=.044,seed=341,wave=.022,up=.45);H=c.H+A(0,.008,0)
    f1=lambda u,v:H+np.stack([np.sin(u*TAU)*(.124+.008*v),.128+.085*v,np.cos(u*TAU)*(.134+.008*v)-.010],-1);c.P.append(plate(f1,'chefw','gold',tw=.005,th=.005,nu=64,nv=6,sides='tb',out=('c',*(H+A(0,.16,0))),back=True,backmat='chefw',w='head',name='band'))
    f2=lambda u,v:H+np.stack([np.sin(u*TAU)*(.132+.062*np.sin(v*math.pi)**.8)*(1-v**6)*(1+.045*np.cos(u*TAU*11)*np.sin(v*math.pi)),.210+.125*v+.012*np.sin(u*TAU*2)*v,np.cos(u*TAU)*(.142+.062*np.sin(v*math.pi)**.8)*(1-v**6)*(1+.045*np.cos(u*TAU*11)*np.sin(v*math.pi))-.010],-1);c.P.append(plate(f2,'chefw','chefw',tw=0,th=.004,nu=140,nv=20,out=('c',*(H+A(0,.27,0))),back=True,backmat='chefw',w='head',name='puff'))
    at=common.facefn(c.f)
    for k in(1,-1):  # ria mép vểnh
        P=[at(np.array([k*x]),np.array([-.012+y]),.005)[0] for x,y in((.002,.0),(.018,-.003),(.034,.002),(.045,.014))];c.P.append(sp(cr(P,16),.0062,.0045,'beardm','head',n=16,ref=A(0,0,1),prof=PR([0,.35,1],[.7,1,.1])))
    W='@weapon';Mz=rotx(math.pi/2);c.P+=[lat(W,(0,.52,0),[(0,-.018),(.170,-.018),(.205,.030),(.214,.034),(.210,.040),(.196,.036),(.166,-.004),(0,-.004)],'panm',1.,48,Mz),ring3(.209,.006,'gold',60,w=W,o=A(0,.52,.036)),tube(np.array([[0,-.20,0],[0,.34,0]]),.0155,'leather',raw_=True,k=12,w=W),ball(A(0,-.215,0),.020,'gold',W,12),ring3(.020,.007,'gold',20,w=W,o=A(0,.30,0),M=rotx(math.pi/2)),ball(A(0,.52,.012),.050,'glow',W,14)]
    for i in range(7):t=i/7*TAU;q=A(math.sin(t)*.10,.52+math.cos(t)*.10,.02);c.P.append(sp([q,q+A(0,.03,.05),q+A(.01,.09,.075)],.024,.020,'fire1',W,n=10,prof=PR([0,.3,1],[.5,1,0])))
    wpn(c,'R',False)
    def ob(W,i):
        if i%3==0:return [sp([(0,.02,0),(0,.09,0),(0,.17,0)],.024,.004,'steel',W,n=12,prof=PR([0,.7,1],[1,.9,0])),tube(np.array([[0,-.09,0],[0,.02,0]]),.012,'leather',raw_=True,k=8,w=W),ring3(.013,.005,'gold',16,w=W,o=(0,.02,0),M=rotx(math.pi/2))]
        if i%3==1:return [lathe([(.078,0),(.076,.020),(.062,.052),(.036,.074),(0,.082)],'silverd',30,w=W),ring3(.080,.006,'gold',36,w=W,M=rotx(math.pi/2)),ball((0,.094,0),.014,'gold',W,10)]
        return [sp([(0,.07,0),(.012,.02,0),(-.006,-.04,0),(-.045,-.085,0)],.026,.026,'chili',W,n=16,prof=PR([0,.25,.7,1],[.7,1,.6,0])),tube(cr([A(0,.07,0),A(.004,.095,0),A(.022,.110,0)],8),.0055,'stemg',raw_=True,k=6,w=W)]
    orbs(c,6,ob,r=.92,y=1.1,sp_=.55,tilt=.26)
mk('auguste','M',('#fff8ec','#ff6a20','#ffd050'),'#ff8a30','#fff0c0',dict(eyeh=.76,browang=.16,browth=1.3,tilt=.010,smile=.22),dict(iris='#c87830',iris2='#fff4d0',brow='#4a1c0c',lips='#a86858',shad=.16,contour=.84,emit=1.4),'#f0d0b8',dict(main='#e8e0d4',mainm=.2,mainr=.4,gold='#e8b850',goldr=.15,suit='#1a1414',cloth='#f4ece0',lining='#b81c24',gem='#ff5a18',gemk=2.4,glow='#fff0a0',boot='#1a1210',glove='#fbf4ea',leather='#3a1c12',steel='#f0f4fa',chefw=SM('#fffaf2',.6,sheen=.7),redv=SM('#c81e28',.4,sheen=1.),beardm=SM('#5a2410',.6,sheen=.5),panm=dict(c='#22222a',metal=.9,rough=.26),silverd=dict(c='#e8ecf4',metal=1.,rough=.08),chili=dict(c='#e01c1c',rough=.10,coat=1.,emit=.3,ec='#ff2010'),stemg=dict(c='#3a8a2c',rough=.5),fire1=dict(c='#ff8a28',rough=.4,emit=1.9,ec='#ff5a10'),shirt=SM('#fffaf2',.6,sheen=.5)),[('chef',('#fffaf0','#f0e4d4','#d8b8a0'),'#e0b050','dia',dict(n=(10,14),k=.14,sheen=.6))],f_auguste,hh=1.90,uni=1.07,shoulder=1.18,armT=1.10,curlR=66,curlL=36)
_c.HATS|={'finn','auguste'}
IDS=('finn','aub','meli','lenore','auguste')
for k_ in IDS:open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q28 import *\nfrom q28 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
