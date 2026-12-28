"""q20.py: Lạc Việt: nữ chủ trống đồng, cánh đen đỏ khép quanh thân, chim Lạc bay quanh"""
from q13 import *
import q12 as _q;_q.HERO12={}
# chim Lạc: mỏ dài, mào vút ra sau, cánh xoè, đuôi dài; mỏ hướng +z
def lac_(W,s=1.,m='brz',m2='scar',mt='gold',hc=0):
    P=[sp([[0,-.004,-.075],[0,.010,-.010],[0,.016,.050],[0,.022,.088]],.021,.019,m,W,n=16,prof=PR([0,.35,.75,1],[.35,1,.62,.52])),sp([[0,.022,.078],[0,.024,.130],[0,.012,.235]],.0125,.0105,mt,W,n=14,prof=PR([0,.2,1],[1,.8,.04])),
       sp([[0,.030,.096],[0,.062,.030],[0,.066,-.060],[0,.050,-.125]],.0115,.0045,m2,W,mt,n=16,prof=PR([0,.3,1],[.5,1,.02]))]
    P+=[ball((k*.0105,.027,.094),.0052,'gem',W,10) for k in(1,-1)]
    for i,x in enumerate((0,-1,1)):P.append(sp([[x*.006,0,-.060],[x*.028,.004,-.165],[x*.058,.016,-.290-.03*(i==0)]],.0150,.0040,m2 if i else m,W,mt,n=14,prof=PR([0,.45,1],[.4,1,.04])))
    for k in(1,-1):
        for i in range(6):
            a=lerp(.35,-1.05,i/5);l=lerp(.235,.130,i/5);r=A(k*.014,.012,.034-.014*i);d=A(k*math.cos(a),.16,math.sin(a));P.append(sp([r,r+d*l*.5+A(0,.018,0),r+d*l],.0155,.0040,(m2 if i<2 else m) if hc else m if i%2==0 else m2,W,mt if i==0 and not hc else None,n=13,prof=PR([0,.4,.8,1],[.45,1,.8,.05])))
    return xf(fl_(P),None,(0,0,0),s)
def fl_(P):
    o=[]
    for p in P:o+=fl_(p) if isinstance(p,(list,tuple)) else [p]
    return o
# mặt trống: ngôi sao mười bốn cánh, vành hoa văn, đoàn chim bay ngược chiều kim đồng hồ
def drumf(W,o,R,rich=1):
    o=np.asarray(o,float);P=[lathe([(0,-.010*R/.44),(R*.985,-.010*R/.44),(R*.985,.002),(0,.002)],'brzd',96,M=Z90 if 0 else rotx(math.pi/2),w=W,o=o) if 0 else xf([lathe([(0,-.016),(R*.985,-.016),(R*.985,.0),(0,.0)],'brzd',96,w=W)],rotx(math.pi/2),o)]
    for r,w,m in((1.,.0125,'gold'),(.935,.0045,'brz'),(.80,.0060,'gold'),(.745,.0035,'brz'),(.50,.0060,'gold'),(.455,.0035,'brz'),(.36,.0050,'gold')):P.append(ring3(R*r,w*R/.44,m,110,w=W,o=o+A(0,0,.004)))
    P.append(ball(o+A(0,0,.004),R*.062,'glow',W,20))
    for j in range(14):
        a=j/14*2*math.pi;d=A(math.sin(a),math.cos(a),0);P.append(sp([o+d*R*.04+A(0,0,.004),o+d*R*.16+A(0,0,.008),o+d*R*.345+A(0,0,.004)],R*.046,R*.030,'gold',W,'glow' if j%2==0 else None,n=9,prof=PR([0,.3,1],[1,.75,.0]),ref=np.cross(d,A(0,0,1))))
    N=36 if rich else 20
    for j in range(N):
        a=j/N*2*math.pi;d=A(math.sin(a),math.cos(a),0);P+=[ring3(R*.028,R*.0095,'gold',16,w=W,o=o+d*R*.868+A(0,0,.005)),tube([o+d*R*.40+A(0,0,.004),o+d*R*.435+A(0,0,.004)],R*.008,'gold',raw_=True,k=5,w=W)]
    n=8 if rich else 6
    for j in range(n):
        # dựng đứng con chim nhìn nghiêng, bay theo vòng
        a=j/n*2*math.pi;d=A(math.sin(a),math.cos(a),0);t=A(-math.cos(a),math.sin(a),0);c0=o+d*R*.625+A(0,0,.008);f=lambda x,y:c0+t*x*R+d*y*R
        P+=[sp([f(-.10,-.015),f(-.01,0),f(.075,.012)],R*.040,R*.030,'gold',W,n=12,prof=PR([0,.45,1],[.25,1,.4]),ref=d),sp([f(.065,.012),f(.11,.012),f(.185,-.004)],R*.018,R*.018,'gold',W,n=9,prof=PR([0,.2,1],[1,.8,.0]),ref=d),sp([f(.075,.022),f(.03,.062),f(-.05,.066)],R*.011,R*.007,'scar',W,n=10,prof=PR([0,.3,1],[.6,1,.0]),ref=d),
            sp([f(-.085,-.012),f(-.16,-.02),f(-.235,.004)],R*.030,R*.018,'gold',W,n=10,prof=PR([0,.6,1],[.5,1,.1]),ref=d),sp([f(.01,.01),f(-.03,.075),f(-.085,.105)],R*.030,R*.018,'gold',W,n=10,prof=PR([0,.4,1],[.7,1,.0]),ref=d),sp([f(.01,-.01),f(-.03,-.065),f(-.075,-.088)],R*.026,R*.018,'gold',W,n=10,prof=PR([0,.4,1],[.7,1,.0]),ref=d)]
    return fl_(P)
def f_auco(c):
    ch=c.Lv['chest'];sh=c.Lv['sh'];b=c.b;H=c.H;hy=c.Lv['hip'];Z1=A(0,0,1)
    dress(c,'cham','pati',top=.030,armor=1);sk2(c,'cham','pati',y1=.02,ys=.10,fl=.50,fm='pati');blt(c,'metal',(.034,.038),.056);tas(c,((24,.24),(50,.24),(78,.21)),'gold')
    limbs(c,'metal','metal',claw=0,heel=.030,thigh=False,ks=.022);pads(c,.96,2,'metal',(),'gold',tilt=14)
    for S in 'LR':c.P+=cuffs(b,S,'ua',((.34,.026),(.52,.018),(.66,.030)),'metal','gold',.009,gemm='gem')
    # khăn vai kết lông chim: hai hàng, trắng ngà xen lục đồng
    for r_,(l,y0,o_,w) in enumerate(((.200,.030,.050,.026),(.130,.052,.062,.023))):
        for i in range(30):
            a=i/30*360+(6 if r_ else 0);p=c.T(np.array([a]),np.array([sh+y0-.010]),o_)[0];d=nrm(A(p[0]*1.5,-.10,(p[2]-.0)*1.5)+A(0,-.075,0));c.P.append(feather(p,d,l*(1+.12*((i*7)%3-1)),w,nrm(A(p[0],.35,p[2])),'plume' if (i+r_)%2 else 'plumr','gold' if r_ and i%5==0 else None,bend=0,W='chest',n=7))
    # váy phủ ngoài bằng lá và lông chim dài
    for i in range(34):
        a=-152+i/33*304;p=c.T(np.array([a]),np.array([c.y+.004]),.034)[0];d=nrm(A(p[0]*1.05,-.50,p[2]*1.05));c.P.append(feather(p,d,.46+.10*((i*5)%4)/3,.030,nrm(A(p[0],.2,p[2])),('plume','plumr','leafd')[i%3],None,bend=0,W='hips',n=9))
    # mặt trống nhỏ trước ngực, chuỗi hạt đồng
    q=c.T(np.array([0.]),np.array([ch-.004]),.066)[0];c.P+=[ring3(.052,.0055,'gold',44,w='chest',o=q),ring3(.034,.0028,'gold',36,w='chest',o=q),ball(q,.0115,'gem','chest',16)]+[sp([q+A(math.sin(a),math.cos(a),0)*.011,q+A(math.sin(a),math.cos(a),0)*.021,q+A(math.sin(a),math.cos(a),0)*.034],.0058,.0044,'gold','chest',n=7,prof=PR([0,.3,1],[1,.8,0])) for a in np.arange(12)/12*2*math.pi]
    h=hF(c,('#030303','#0a080a','#1a1312'),L=1.18,wave=.010,wf=1.4);tiara(c,h,5,.050,'gold',58)
    # mũ lông chim cao, xoè như đuôi chim
    for i in range(13):
        t=i/12*2-1;a=t*70*D2;p=H+A(math.sin(a)*.085,.066+math.cos(a)*.038,-.050-.020*(1-abs(t)));d=nrm(A(math.sin(a)*.95,math.cos(a),-.16));l=.40*(1-.34*abs(t)**1.4)
        c.P+=[feather(p,d,l,.0265,Z1,'plume','plume',bend=.05*t,W='head',n=10),feather(p+A(0,0,.006),d,l*.66,.0215,Z1,'plumr','plumr',bend=.05*t,W='head',n=8),feather(p+A(0,0,.011),d,l*.34,.0170,Z1,'leafd','leafd',bend=.04*t,W='head',n=6)]
        if i%2==0:c.P+=gem(p+A(0,-.002,.020),Z1,A(0,1,0),.0080,.0120,'gem','gold','drop',w='head')
    # hào quang: vầng lông đuôi chim xoè tròn, vành vàng, hạt ngọc
    o=A(0,ch+.34,-.24);R=.33;c.P+=[ring3(R,.0110,'gold',110,w='@halo',o=o),ring3(R*.90,.0040,'glow',100,w='@halo',o=o),ring3(R*.60,.0060,'gold',90,w='@halo',o=o)]
    for j in range(32):
        a=j/32*2*math.pi;d=A(math.sin(a),math.cos(a),0);m_=('plume','plumr','leafd','plumr')[j%4];L=(.34,.25,.29,.25)[j%4]
        c.P.append(feather(o+d*R*1.0+A(0,0,-.004*(j%3)),d,L,.034,Z1,m_,m_,bend=0,W='@halo',n=10))
        if j%4==0:c.P+=gem(o+d*R*1.03+A(0,0,.010),Z1,d,.0125,.0190,'gem','gold','drop',w='@halo')
    for j in range(12):a=j/12*2*math.pi;d=A(math.sin(a),math.cos(a),0);c.P.append(sp([o+d*R*.62,o+d*R*.74,o+d*R*.88],.0115,.006,'gold','@halo',n=8,prof=PR([0,.3,1],[.7,1,0])))
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=-.08)
    # trứng tiên: vỏ ngà, vân vàng nứt sáng
    def egg(W,s=1.,i=0):
        pr=[(max(.0,math.sin(t))*.074*s*(1-.16*math.cos(t)*-1*-1),-math.cos(t)*.100*s) for t in np.linspace(0,math.pi,26)];P=[lathe(pr,'eggs',40,w=W)];g=np.random.default_rng(5+i)
        rr=lambda y:.074*s*math.sqrt(max(.0,1-(y/(.100*s))**2))*(1-.16*(y/(.100*s)))+.0012*s
        for q in range(5):
            a=q/5*2*math.pi+i;y=-.055*s;X=[]
            for n_ in range(9):X.append([math.sin(a)*rr(y),y,math.cos(a)*rr(y)]);a+=g.uniform(-.34,.34);y+=.0145*s
            P.append(tube(np.array(X),.0036*s,'glow' if q%2 else 'gold',raw_=True,k=5,w=W,taper=lambda t:np.interp(t,[0,.4,1],[.3,1,.2])))
        P+=[ring3(rr(-.070*s)+.001,.0050*s,'gold',36,w=W,o=A(0,-.070*s,0),M=Z90)]+[sp([A(math.sin(a)*rr(-.088*s),-.090*s,math.cos(a)*rr(-.088*s)),A(math.sin(a)*(rr(-.050*s)+.010*s),-.050*s,math.cos(a)*(rr(-.050*s)+.010*s)),A(math.sin(a)*(rr(-.010*s)+.004*s),-.012*s,math.cos(a)*(rr(-.010*s)+.004*s))],.017*s,.005*s,'plumr' if n_%2 else 'leafd',W,None,n=9,prof=PR([0,.45,1],[.6,1,.04]),ref=A(math.sin(a),0,math.cos(a))) for n_,a in enumerate(np.arange(8)/8*2*math.pi)]
        return P
    orbs(c,5,lambda W,i:egg(W,1.,i),r=1.02,y=1.20,sp_=.42,tilt=.24)
    for i in range(2):W='@lac%d'%i;c.P+=lac_(W,1.05,'plume','plumr' if i else 'leafd');c.ND['lac%d'%i]=dict(parent='chest',at=[0,1.2,-.2],anim='none',hide=1)
    # giáo đồng: lưỡi lá, hai chim Lạc đỡ lưỡi, tua đỏ
    W='@weapon';t=pole(c,1.80,.0125,'leather',True)+A(0,.04,0);c.P.append(blade_(t+A(0,.03,0),A(0,1,0),.44,.050,.013,'steel',W,'scar'));c.P+=[ring3(.030,.0070,'gold',30,w=W,o=t+A(0,y,0),M=Z90) for y in(-.02,.03)]+gem(t+A(0,.045,.020),A(0,0,1),A(0,1,0),.017,.026,'gem','gold','rhomb',w=W)
    for k in(1,-1):c.P+=xf(lac_(W,.62,'gold','scar'),rotz(k*-.35)@roty(k*math.pi/2),t+A(k*.045,.055,0))
    for j in range(9):a=j/9*2*math.pi;c.P.append(tube(cr([t+A(math.sin(a)*.018,-.03,math.cos(a)*.018),t+A(math.sin(a)*.040,-.10,math.cos(a)*.040),t+A(math.sin(a)*.034,-.21,math.cos(a)*.034)],10),.0085,'scar_',raw_=True,k=6,w=W,taper=lambda t:np.interp(t,[0,.3,1],[.6,1,.1])))
    wpn(c,'R',True)
Z('auco','F',('#fff4e0','#3ad8b0','#ffb850'),'#2ad0a8','#ffc860',dict(eyeh=.84,browang=.24,browth=1.05,tilt=.011,smile=.05),dict(iris='#e8a030',iris2='#fff0b0',brow='#0c0808',line='#0a0608',lips='#b84a3a',shad=.70,shadow='#1a5a50',blush=.12,contour=.55,emit=2.4),'#e6ba94',dict(main='#b07c3c',mainm=.95,mainr=.20,coat=.7,gold='#f2bc54',goldr=.15,suit='#14121c',cloth='#161a38',lining='#1f8a78',gem='#2affc0',gemk=2.8,glow='#ffe0a0',boot='#8a5e2c',glove='#e6ba94',leather='#4a2c18',steel='#ffe8c0',plume=SM('#f0e6cc',.42,sheen=.9),plumr=SM('#167a6c',.36,sheen=1.),leafd=SM('#c8863a',.40,sheen=.8),brz=MT('#e0a450',.18),brzd=dict(c='#8a5a28',metal=.75,rough=.38,emit=.10,ec='#c07a30'),scar=dict(c='#2ae0b0',rough=.16,coat=1.,emit=.8,ec='#10d0a0'),eggs=SM('#f6ecd4',.34,sheen=.4,coat=.5),scar_=SM('#167a6c',.5,sheen=.9)),[('cham',('#1c2250','#12163a','#0a0c22'),'#e0a04a','sun',dict(n=(5,7),k=.6,sheen=.9)),('pati',('#2aa08a','#14665a','#08302c'),'#f0c060','feath',dict(n=(10,14),k=.45,sheen=.9))],f_auco,hh=1.80,uni=1.07,shoulder=1.04,curlR=62,curlL=24)
# ---- Lạc Việt: chủ trống đồng, mũ vàng cao, khoác áo choàng đỏ, chân trần dép quai
def f_lacviet(c):
    b=c.b;H=c.H;ch=c.Lv['chest'];sh=c.Lv['sh'];hy=c.Lv['hip'];wy=c.Lv['waist'];Z1=A(0,0,1);T=c.T
    c.P.append(muscles(nothigh(under(b,glove=False,extra=lambda y,x,z,k:'suit' if abs(y-(hy-.10))<.13 and k[:2] not in('ha','el','sh') else 'leather' if k[:2]=='fo' and y<.020 else 'bodyskinf' if y<b.j['knL'][1]+.02 and k[:2] in('kn','fo','th') else 'bodyskin'),b,.05,-.07),b,.95,2))
    # chân trần: ngón chân, đế dép, quai chéo quấn tới bắp
    for S,k in(('L',1),('R',-1)):
        x0=b.j['fo'+S][0];z0=b.j['fo'+S][2]-.055
        for i in range(5):c.P.append(xf([ball(A(0,0,0),1.,'bodyskinf','fo'+S,14)],np.diag([.0135-.0016*i,.0125-.0012*i,.024-.0022*i]).astype(float),A(x0-k*(.030-.0165*i),.026-.001*i,z0+.247-.0075*i-.003*i*i))[0])
        fo=lambda u,z,h:A(x0+u,h,z0+z)
        for u0,u1,za,zb in((-.050,.050,.150,.175),(.050,-.050,.110,.200)):c.P.append(tube(cr([fo(u0,za,.022),fo(u0*.55,(za*.7+zb*.3),.086),fo(0,(za+zb)/2,.105),fo(u1*.55,(za*.3+zb*.7),.080),fo(u1,zb,.022)],18),.0078,'leather',raw_=True,k=7,flat=.5,w='fo'+S))
        F=b.limbs['sn'+S];
        for sg in(1,-1):
            t=np.linspace(.96,.16,80);c.P.append(tube(F(sg*(1-t)*640,t,.0050),.0078,'leather',raw_=True,k=7,flat=.5,w='kn'+S))
        c.P+=cuffs(b,S,'sn',((.955,.034),),'leather','gold',.008)
        c.P+=cuffs(b,S,'fa',((.70,.30),),'leather','gold',.010);F=b.limbs['fa'+S]
        for i in range(4):
            u=np.linspace(-1,1,16);c.P.append(tube(F(90*k+u*42,.60+.062*i+.050*np.abs(u),.0185),.0040,'gold',raw_=True,k=6,w='el'+S))
        c.P+=cuffs(b,S,'ua',((.50,.040),),'metal','gold',.009,gemm='gem')
    # đai áo da nâu ôm bụng, mép trên nhọn viền vàng
    yt=lambda a:wy+.075+.085*np.exp(-(np.where(a>180,a-360,a)/26.)**2);y0=c.y-.02
    c.P.append(plate(lambda u,v:T(np.clip(u,0,.9999)*360-180,yt(np.abs(np.clip(u,0,.9999)*360-180))*(1-v)+y0*v,.0165),'hide','gold',tw=.0105,ht=.0040,nu=84,nv=14,sides='tb',out='y',w=None,name='waist'))
    for i in range(3):
        a=np.linspace(-15+3.5*i,15-3.5*i,20);c.P.append(tube(T(a,yt(np.abs(a))-.040-.026*i,.0235),.0034,'gold',raw_=True,k=6))
    # váy nâu viền vàng, vạt cam nhọn phía trước
    skirt(b,c.P,c.y+.004,'hide','hide','gold',y1=.70,ys=.69,back=.03,fl=.24,flS=.20,fw=0,tw=.016,shape='flat',o=.018,amp=.016,tip=.03)
    c.P+=panel(b,-15,15,c.y+.004,.56,wid=.92,tip=.15,flare=.16,off=.050,nf=1,amp=.004,mat='cam',lin='lining',trim='gold',tw=.0135,seed=2,full=1.02,shape='point')
    c.P+=belt(b,'leather','gold',gemm=None,h=.060,y=c.y+.010,off=.040)
    q=T(np.array([0.]),np.array([c.y+.010]),.064)[0];bx=lambda r,z:np.array([[r*x,r*y,z] for x,y in((-1,-.8),(-1,.8),(-.8,1),(.8,1),(1,.8),(1,-.8),(.8,-1),(-.8,-1),(-1,-.8))])+q
    c.P+=[tube(bx(.040,0),.0085,'gold',raw_=True,k=8,w='hips'),tube(bx(.026,.002),.0040,'metal',raw_=True,k=6,w='hips')]+[sp([q+A(math.sin(a),math.cos(a),0)*.002+A(0,0,.004),q+A(math.sin(a),math.cos(a),0)*.012+A(0,0,.007),q+A(math.sin(a),math.cos(a),0)*.029+A(0,0,.003)],.0062,.0050,'gold','hips',n=7,prof=PR([0,.3,1],[1,.8,0])) for a in np.arange(14)/14*2*math.pi]
    # áo choàng đỏ, khăn vắt vai thắt nút trước ngực
    cp(c,'cape','wine',flare=.70,y1=.06,a0=74)
    kn=T(np.array([0.]),np.array([ch+.040]),.040)[0]
    for k in(1,-1):
        for i,(dy,r_) in enumerate(((.0,.029),(-.024,.020),(.024,.019))):
            a=np.linspace(86,4,22)*k;t=np.linspace(0,1,22);y=(sh+.052+dy*.8)*(1-t**1.35)+(ch+.045+dy*.35)*t**1.35;c.P.append(tube(T(a,y,.020+.012*t),r_,'cape',raw_=True,k=12,flat=.55,w='chest',taper=lambda t:np.interp(t,[0,.6,1],[1.,1.,.72])))
        d=A(k*.045,-1,.05);d=nrm(d);c.P.append(sp([kn+A(k*.008,-.010,0),kn+d*.10+A(k*.018,0,.012),kn+d*.22+A(k*.030,0,.004),kn+d*(.30+.03*k)+A(k*.036,0,-.006)],.034,.0095,'cape','chest',n=16,prof=PR([0,.12,.7,1],[.45,.72,1,.86]),ref=Z1))
    c.P+=xf([ball(A(0,0,0),1.,'cape','chest',26)],np.diag([.034,.030,.024]).astype(float),kn+A(0,0,.010));c.P+=[tube(cr([kn+A(-.026,.018,.020),kn+A(0,.004,.038),kn+A(.024,-.018,.022)],12),.0085,'wine',raw_=True,k=8,w='chest')]
    # tóc đen dài
    h=hM(c,('#020202','#060505','#140f0e'),bang=None,streak=.10,L=.62,w=.0200,grav=.75,wave=.012,line='peak',up=.35,back=-.9,bk=-.75,sp=.22)
    for s_ in(1,-1):
        for j,(x0,l,w_) in enumerate(((.062,.26,.0150),(.070,.34,.0165),(.076,.40,.0170))):
            C=cr([H+A(s_*x0,.066-.014*j,.050-.020*j),H+A(s_*(.093+.005*j),.0,.052-.016*j),H+A(s_*(.100+.008*j),-.11,.046-.016*j),H+A(s_*(.108+.010*j),-.11-l*.4,.058-.012*j),H+A(s_*(.098+.014*j),-.11-l*.75,.070-.012*j),H+A(s_*(.108+.012*j),-.11-l,.060-.012*j)],24);c.P+=h.clump(h.push(C,.012),w_,2)
    # mũ vàng: đai trán, thân chụp, lá giữa cao vút khắc chữ V, hai lá cánh hai bên
    X=np.linspace(-180,179.9,96);yb=lambda x:41-15*(np.abs(x)/180)**1.4
    for dy,r_,m_ in((0,.0090,'gold'),(5.5,.0060,'metal'),(11,.0080,'gold')):c.P.append(tube(np.array([h.scalp(x,yb(x)+dy,.036)[0] for x in X]),r_,m_,raw_=True,k=8,flat=.7,w='head'))
    G=np.array([[h.scalp(x,yb(x)+v*11,.034)[0] for x in X] for v in np.linspace(0,1,4)]);c.P.append(plate(lambda u,v:np.stack([cv2_(G[...,q_],u,v) for q_ in range(3)],-1),'gold','gold',tw=.004,ht=.001,nu=95,nv=4,sides='tb',out='head',w='head'))
    for i in range(24):p,d=h.scalp(-172+i*15,yb(-172+i*15)+5.5,.044);c.P.append(ball(p,.0058,'gold','head',10))
    p0,_=h.scalp(0,52,.036);up=nrm(A(0,1,-.10));fw_=nrm(np.cross(A(1,0,0),up))
    def leafp(o,up_,sd,nn,Hh,wf,m,bl=.022,chev=5,lean=0.):
        f=lambda u,v:o+(((u-.5)*2)*wf(v))[...,None]*sd+(v*Hh-(np.abs(u-.5)*2)**1.6*Hh*.115*np.clip((v-.55)/.45,0,1)*2)[...,None]*up_+(bl*(1-((u-.5)*2)**2)*(1-.4*v))[...,None]*nn
        P=[plate(f,m,'gold',tw=.0085,ht=.0046,th=.010,nu=18,nv=26,sides='tblr',out=np.asarray(nn).tolist(),w='head',back=True)]
        for i in range(chev):
            v=.30+.115*i;u=np.linspace(.10,.90,17);vv=v+.055*(1-np.abs(u-.5)*2);P.append(tube(f(u,vv)+nn*.0135,.0052,'gold',raw_=True,k=6,w='head'))
        for x in(.30,.42,.58,.70):P.append(tube(f(np.full(8,x),np.linspace(.86,.94-.06*abs(x-.5),8))+nn*.0135,.0036,'gold',raw_=True,k=5,w='head'))
        return P
    c.P+=leafp(p0-up*.018,up,A(1,0,0),fw_,.385,lambda v:np.interp(v,[0,.12,.66,.82,1],[.046,.042,.062,.058,.003]),'brzm')
    c.P+=gem(p0+up*.026+fw_*.034,fw_,up,.0205,.0205,'gem','gold','oval',w='head')
    for k in(1,-1):
        p1,d1=h.scalp(k*62,46,.034);u1=nrm(A(k*.36,1,-.06));n1=nrm(A(k*.62,.0,.78));n1=nrm(n1-u1*(n1@u1));s1=np.cross(u1,n1);c.P+=leafp(p1-u1*.012,u1,s1,n1,.255,lambda v:np.interp(v,[0,.15,.45,.80,1],[.032,.030,.036,.021,.001]),'brzm',.014,4)
        p2,d2=h.scalp(k*128,40,.034);u2=nrm(A(k*.40,1,-.35));n2=nrm(A(k*.75,0,-.66));n2=nrm(n2-u2*(n2@u2));c.P+=leafp(p2-u2*.012,u2,np.cross(u2,n2),n2,.150,lambda v:np.interp(v,[0,.15,.55,.85,1],[.030,.028,.034,.024,.003]),'brzm',.012,3)
    # vòng nanh, mặt đồng nhỏ
    X=np.linspace(-1,1,40);c.P.append(tube(T(X*52,sh+.030-.085*(1-np.abs(X)**1.7),.012),.0040,'leather',raw_=True,k=6,w='chest'))
    # hào quang và trống lớn: chỗ gắn, lưới trống có hoa văn do game dựng
    o=A(0,ch+.38,-.30);c.P.append(ring3(.02,.002,'gold',12,w='@halo',o=o));c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=-.10)
    c.P.append(ring3(.02,.002,'gold',12,w='@drumx',o=A(0,0,0)));c.ND['drumx']=dict(parent='chest',at=[0,1.2,-.2],anim='none',hide=1)
    orbs(c,4,lambda W,i:lac_(W,1.05,'plumw','plumk','gold',1),r=1.30,y=1.72,sp_=.42,tilt=.22)
    # đoản kiếm đồng đeo hông trái
    W='hips';q=T(np.array([62.]),np.array([hy+.02]),.075)[0];d=nrm(A(.10,-.72,-.62));n_=nrm(A(.95,0,.2));c.P+=[sp([q,q+d*.16,q+d*.34],.026,.014,'leather',W,'gold',n=12,prof=PR([0,.8,1],[1,.85,.25]),ref=n_)];c.P+=[tube(np.array([q-d*.12,q]),.0120,'gold',raw_=True,k=10,w=W),ball(q-d*.135,.019,'gold',W,14),sp([q-A(0,.0,.040),q-d*.006,q+A(0,.0,.040)],.013,.011,'gold',W,n=9,prof=PR([0,.5,1],[.6,1,.6]))]
    # kiếm đồng: lưỡi lá, sống nổi, chuôi hình người và vành khắc
    W='@weapon';c.P+=[tube(np.array([[0,-.13,0],[0,-.02,0],[0,.10,0]]),.0165,'gold',raw_=True,k=14,w=W)]+[ring3(.0185,.0042,'metal',24,w=W,o=A(0,-.10+.034*i,0),M=Z90) for i in range(6)]
    c.P+=[ball(A(0,-.158,0),.030,'gold',W,18),ring3(.030,.0055,'gold',28,w=W,o=A(0,-.158,0))]+gem(A(0,-.158,.024),Z1,A(0,1,0),.0125,.0125,'gem','gold','oval',w=W)
    for k in(1,-1):c.P+=[sp([A(0,.118,0),A(k*.070,.108,0),A(k*.118,.142,0),A(k*.126,.182,0)],.024,.017,'gold',W,n=16,prof=PR([0,.6,1],[1,.8,.12]))]
    c.P.append(sp([A(0,.110,0),A(0,.30,0),A(0,.60,0),A(0,.80,0),A(0,1.02,0)],.062,.0165,'bld',W,'edg',n=30,ref=Z1,prof=PR([0,.10,.32,.62,.82,1],[.74,.70,.62,.98,.72,.0])));c.P.append(sp([A(0,.12,.010),A(0,.45,.013),A(0,.86,.004)],.0075,.0070,'gold',W,n=14,prof=PR([0,.7,1],[1,.7,0])))
    for i in range(5):y=.20+.065*i;c.P+=[tube(np.array([[-.026,y-.016,.0085],[0,y,.0165],[.026,y-.016,.0085]]),.0034,'gold',raw_=True,k=5,w=W)]
    wpn(c,'R',False)
nrm_=lambda P:P/np.maximum(np.linalg.norm(P,axis=-1,keepdims=True),1e-9)
def cv2_(G,u,v):
    a=np.clip(v,0,1)*(G.shape[0]-1);b_=np.clip(u,0,1)*(G.shape[1]-1);i=np.minimum(a.astype(int),G.shape[0]-2);j=np.minimum(b_.astype(int),G.shape[1]-2);f=a-i;g=b_-j;return (G[i,j]*(1-f)+G[i+1,j]*f)*(1-g)+(G[i,j+1]*(1-f)+G[i+1,j+1]*f)*g
Z('lacviet','M',('#fff0d8','#ff9a4a','#ffd070'),'#ff9a3a','#ffe0a0',dict(eyeh=.92,browang=.20,browth=1.30,tilt=.008,low=1.02),dict(iris='#c87a20',iris2='#ffe6a0',brow='#0c0806',line='#0a0604',lips='#a8604a',shad=.45,shadow='#5a2c14',blush=.04,contour=.85,emit=2.0),'#cf9064',dict(main='#a86a30',mainm=.95,mainr=.26,coat=.4,gold='#f0b040',goldr=.20,suit='#2a1812',cloth='#3a2016',lining='#6a1410',cape='#8c1212',gem='#ff2a20',gemk=2.2,glow='#ffd890',boot='#4a2c18',glove='#dca67c',leather='#3e2414',steel='#ffe0b0',brzm=dict(c='#d98a1e',metal=.55,rough=.42),bld=MT('#c88a4a',.24),edg=MT('#ffd89a',.14),bodyskinf=SM('#cf9064',.5),cam=SM('#e0801c',.75,sheen=.3),hide=SM('#43230f',.78,sheen=.1),wine=SM('#6e1010',.8,sheen=.3),plumw=dict(c='#fbf8f0',rough=.8,emit=.35,ec='#d8d8e0'),plumk=SM('#1a1a20',.6)),[('pati_',('#4a2a18','#38200f'),None,None,dict())],f_lacviet,hh=1.98,uni=1.12,shoulder=1.32,armT=1.16,chestx=1.10,curlR=66,curlL=30)
# ---- Thessaly Dreadwing: đế vương ngủ trong đôi cánh đen đỏ
def f_thessaly(c):
    ch=c.Lv['chest'];sh=c.Lv['sh'];b=c.b;H=c.H
    dress(c,'lacq','blod',top=.032,armor=1);sk2(c,'lacq','blod',y1=-.04,ys=.00,fl=.66,fm='blod');blt(c,'metal',(.032,.036),.050);tas(c,((30,.25),(60,.27),(90,.24)),'metal')
    limbs(c,'metal','metal',claw=.022,heel=.062,thigh=True,ks=.030);pads(c,1.12,3,'metal',(-34,-10,14,38),'scar',L=.16,tilt=20);col(c,'lacq','blod',.17,60,.13)
    q=c.T(np.array([0.]),np.array([ch-.004]),.064)[0];c.P+=gem(q,A(0,0,1),A(0,1,0),.020,.038,'gem','gold','rhomb',w='chest')+[ring3(.050,.0040,'gold',44,w='chest',o=q)]
    for k in(1,-1):
        for i_,(an,l) in enumerate(((70,.13),(96,.11),(122,.08))):d=A(k*math.sin(an*D2),math.cos(an*D2),-.12);p0=q+d*.050;c.P.append(sp([p0,p0+d*l*.5+A(0,0,-.006),p0+d*l+A(0,0,-.034)],.013,.006,'metal','chest','gold',n=12,prof=PR([0,.25,1],[.6,1,0])))
    for m_ in range(3):
        t=np.linspace(-1,1,34);X=c.T(t*(50-6*m_),sh-.005-(.085+.045*m_)*(1-np.abs(t)**1.7),.050+.004*m_);c.P.append(tube(X,.0034,'gold',raw_=True,k=6,w='chest'));c.P.append(ball(X[17]+A(0,-.006,.004),.0095,'gem','chest',12))
    # tóc đỏ rượu dài, vương miện gai đen
    h=hF(c,('#1c0408','#5a0c18','#c82a3a'),L=1.20,wave=.030,wf=2.0);tiara(c,h,9,.17,'metal',72,wd=.0150)
    for i in range(9):
        t=i/8*2-1;a=t*72*D2;p=H+A(math.sin(a)*.090,.060+math.cos(a)*.036,-.030);c.P.append(sp([p,p+A(math.sin(a)*.05,.070,-.02),p+A(math.sin(a)*.085,.150*(1-.35*abs(t)),-.05)],.011,.009,'scar','head',n=10,prof=PR([0,.3,1],[.9,1,0])))
    o1=lambda k:A(k*.060,ch+.115,-.125);o2=lambda k:A(k*.055,ch-.030,-.115)
    for k,s_ in((1,'L'),(-1,'R')):
        c.P+=birdwing(o1(k),k,'@wing'+s_,1.46,mat='plume',mat2='plumr',np_=15,ns=11,L=.98,armor=True,seed=7);c.P+=birdwing(o2(k),k,'@wingb'+s_,.90,pts=((.0,.0,.0),(.24,.06,.08),(.52,.06,.08),(.80,-.08,.04)),mat='plumr',mat2='plume',np_=10,ns=7,L=.92,seed=5,drop=24,armor=False)
        c.ND['wing'+s_]=dict(parent='chest',pivot=o1(k).tolist(),anim='flap',side=k);c.ND['wingb'+s_]=dict(parent='chest',pivot=o2(k).tolist(),anim='flap',side=k,ph=.8)
    # vành gai mảnh sau đầu
    o=A(0,ch+.40,-.26);R=.34;c.P+=[ring3(R,.0085,'metal',110,w='@halo',o=o),ring3(R*.90,.0035,'glow',100,w='@halo',o=o)]
    for j in range(24):
        a=j/24*2*math.pi;d=A(math.sin(a),math.cos(a),0);L=.20 if j%6==0 else .10 if j%2==0 else .05;c.P.append(sp([o+d*R*1.01,o+d*(R+L*.5),o+d*(R+L)],.013,.007,'scar' if j%6==0 else 'metal','@halo','gold' if j%6==0 else None,n=9,prof=PR([0,.3,1],[.7,1,0])))
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.12)
    # lông vũ hoá đao
    orbs(c,5,lambda W,i:[feather(A(0,-.16,0),A(0,1,0),.36,.044,A(0,0,1),'plume' if i%2 else 'plumr','plume' if i%2 else 'plumr',bend=.05,W=W,n=12),sp([[0,-.20,.004],[.006,.0,.010],[.012,.215,.004]],.0125,.0060,'steel',W,'scar',n=14,prof=PR([0,.3,1],[.7,1,0]))],r=1.04,y=1.30,sp_=.46,tilt=.24)
    W='@weapon';c.P+=[tube(np.array([[0,-.14,0],[0,0,0],[0,.11,0]]),.0140,'leather',raw_=True,k=12,w=W),ring3(.034,.0065,'gold',30,w=W,o=A(0,.12,0),M=Z90)]+gem(A(0,-.165,0),A(0,0,1),A(0,1,0),.018,.026,'gem','gold','rhomb',w=W)+[sp([A(k*.01,.125,0),A(k*.085,.150,0),A(k*.150,.095,0),A(k*.195,.150,0)],.026,.013,'metal',W,'gold',n=20) for k in(1,-1)]
    c.P.append(blade_(A(0,.130,0),A(0,1,0),1.16,.040,.012,'obs_',W,'scar'));c.P+=[sp([A(k*.036,.26+.16*i,0),A(k*.062,.30+.16*i,0),A(k*.085,.36+.16*i,0)],.013,.006,'scar',W,n=8,prof=PR([0,.3,1],[1,.8,0])) for i in range(4) for k in(1,-1)];wpn(c,'R',False)
Z('thessaly','F',('#fff0ea','#ff2030','#c03aff'),'#e8182c','#ff8a6a',dict(eyeh=.78,browang=.36,browth=1.05,tilt=.015,smile=.02),dict(iris='#ff2a3a',iris2='#ffc0b0',brow='#2a060c',line='#0a0406',lips='#9a0c1c',shad=1.,shadow='#3a0410',blush=.03,contour=.64,emit=4.2),'#f4e0da',dict(main='#1c1216',mainm=.95,mainr=.15,coat=1.,gold='#e8b060',goldr=.14,suit='#0e080a',cloth='#140a0e',lining='#8a0c18',gem='#ff1a2e',gemk=3.4,glow='#ff8a7a',boot='#140c10',glove='#0e080a',leather='#1e1014',steel='#ffd8d0',obs_=dict(c='#1a0a10',metal=.8,rough=.12,coat=1.),plume=SM('#0e0a0e',.32,sheen=1.),plumr=SM('#b81020',.36,sheen=.9),scar=dict(c='#ff1a2e',rough=.14,coat=1.,emit=1.3,ec='#ff0a20')),[('lacq',('#241418','#160c10','#0c0608'),'#a01828','rose',dict(n=(6,8),k=.5,sheen=.9)),('blod',('#b20f1f','#6c0812','#2a0408'),'#ff9a70','feath',dict(n=(10,14),k=.4,sheen=.9))],f_thessaly,hh=1.86,uni=1.09,shoulder=1.05,curlR=66,curlL=30)
for k_ in _q.HERO12:open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q20 import *\nfrom q20 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
