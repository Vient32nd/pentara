"""q20.py: Lạc Việt: nữ chủ trống đồng, cánh đen đỏ khép quanh thân, chim Lạc bay quanh"""
from q13 import *
import q12 as _q;_q.HERO12={}
# chim Lạc: mỏ dài, mào vút ra sau, cánh xoè, đuôi dài; mỏ hướng +z
def lac_(W,s=1.,m='brz',m2='scar',mt='gold'):
    P=[sp([[0,-.004,-.075],[0,.010,-.010],[0,.016,.050],[0,.022,.088]],.021,.019,m,W,n=16,prof=PR([0,.35,.75,1],[.35,1,.62,.52])),sp([[0,.022,.078],[0,.024,.130],[0,.012,.235]],.0125,.0105,mt,W,n=14,prof=PR([0,.2,1],[1,.8,.04])),
       sp([[0,.030,.096],[0,.062,.030],[0,.066,-.060],[0,.050,-.125]],.0115,.0045,m2,W,mt,n=16,prof=PR([0,.3,1],[.5,1,.02]))]
    P+=[ball((k*.0105,.027,.094),.0052,'gem',W,10) for k in(1,-1)]
    for i,x in enumerate((0,-1,1)):P.append(sp([[x*.006,0,-.060],[x*.028,.004,-.165],[x*.058,.016,-.290-.03*(i==0)]],.0150,.0040,m2 if i else m,W,mt,n=14,prof=PR([0,.45,1],[.4,1,.04])))
    for k in(1,-1):
        for i in range(6):
            a=lerp(.35,-1.05,i/5);l=lerp(.235,.130,i/5);r=A(k*.014,.012,.034-.014*i);d=A(k*math.cos(a),.16,math.sin(a));P.append(sp([r,r+d*l*.5+A(0,.018,0),r+d*l],.0155,.0040,m if i%2==0 else m2,W,mt if i==0 else None,n=13,prof=PR([0,.4,.8,1],[.45,1,.8,.05])))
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
def f_lacviet(c):
    ch=c.Lv['chest'];sh=c.Lv['sh'];b=c.b;H=c.H
    dress(c,'lacq','blod',top=.032,armor=1);sk2(c,'lacq','blod',y1=-.02,ys=.05,fl=.60,fm='blod');blt(c,'metal',(.032,.036),.050);tas(c,((26,.26),(52,.25),(80,.22)),'gold')
    limbs(c,'metal','metal',claw=.018,heel=.058,thigh=True,ks=.026);pads(c,1.08,3,'metal',(-26,0,26),'gold',L=.13,tilt=18);col(c,'lacq','blod',.14,58,.11)
    for S in 'LR':c.P+=cuffs(b,S,'ua',((.34,.026),(.60,.030)),'metal','gold',.009,gemm='gem')
    # mặt trống nhỏ trước ngực, chuỗi hạt đồng
    q=c.T(np.array([0.]),np.array([ch-.004]),.064)[0];c.P+=[ring3(.046,.0050,'gold',44,w='chest',o=q),ring3(.030,.0026,'gold',36,w='chest',o=q),ball(q,.0105,'gem','chest',16)]+[sp([q+A(math.sin(a),math.cos(a),0)*.010,q+A(math.sin(a),math.cos(a),0)*.019,q+A(math.sin(a),math.cos(a),0)*.030],.0052,.0040,'glow','chest',n=7,prof=PR([0,.3,1],[1,.8,0])) for a in np.arange(12)/12*2*math.pi]
    X=np.linspace(-1,1,25);c.P+=[ball(c.T(np.array([x*58.]),np.array([sh+.020-.150*(1-abs(x)**1.7)]),.050)[0],.0105 if i%6 else .0165,'gold' if i%6 else 'gem','chest',12) for i,x in enumerate(X)]
    # tóc đen dài, vương miện lông chim dựng
    h=hF(c,('#050406','#110c11','#2c161e'),L=1.12,wave=.012,wf=1.6);tiara(c,h,7,.070,'gold',62)
    for i in range(11):
        t=i/10*2-1;a=t*62*D2;p=H+A(math.sin(a)*.083,.070+math.cos(a)*.034,-.055-.020*(1-abs(t)));d=nrm(A(math.sin(a)*.92,math.cos(a),-.20));l=.285*(1-.30*abs(t))
        c.P+=[feather(p,d,l,.0235,A(0,0,1),'plume','plume',bend=.05*t,W='head',n=9),feather(p+A(0,0,.006),d,l*.52,.0190,A(0,0,1),'plumr','plumr',bend=.04*t,W='head',n=7)]
        if i%2==0:c.P+=gem(p+A(0,-.004,.016),A(0,0,1),A(0,1,0),.0075,.0115,'gem','gold','drop',w='head')
    # đôi cánh lớn đen, lông phủ đỏ; đôi cánh phụ đỏ thẫm
    o1=lambda k:A(k*.060,ch+.115,-.125);o2=lambda k:A(k*.055,ch-.030,-.115)
    for k,s_ in((1,'L'),(-1,'R')):
        c.P+=birdwing(o1(k),k,'@wing'+s_,1.40,mat='plume',mat2='plumr',np_=15,ns=11,L=.98,armor=True,seed=7);c.P+=birdwing(o2(k),k,'@wingb'+s_,.86,pts=((.0,.0,.0),(.24,.06,.08),(.52,.06,.08),(.80,-.08,.04)),mat='plumr',mat2='plume',np_=10,ns=7,L=.92,seed=5,drop=24,armor=False)
        c.ND['wing'+s_]=dict(parent='chest',pivot=o1(k).tolist(),anim='flap',side=k);c.ND['wingb'+s_]=dict(parent='chest',pivot=o2(k).tolist(),anim='flap',side=k,ph=.8)
    # hào quang: mặt trống đồng sau đầu
    o=A(0,ch+.40,-.30);R=.40;c.P+=drumf('@halo',o,R)
    for j in range(28):
        a=j/28*2*math.pi;d=A(math.sin(a),math.cos(a),0);L=.12 if j%4==0 else .055;c.P.append(sp([o+d*R*1.02,o+d*(R*1.02+L*.5),o+d*(R*1.02+L)],.013,.007,'gold' if j%2 else 'scar','@halo',n=9,prof=PR([0,.3,1],[.7,1,0])))
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=-.10)
    orbs(c,4,lambda W,i:lac_(W,1.05,'brz' if i%2 else 'plume','scar'),r=1.06,y=1.36,sp_=.50,tilt=.26)
    # cả chiếc trống, giấu đi, chỉ gọi ra khi dùng chiêu
    W='@drumx';pr=[(.0,-.23),(.335,-.23),(.345,-.215),(.300,-.13),(.262,-.05),(.262,.03),(.300,.085),(.362,.120),(.378,.165),(.362,.205),(.345,.222),(.0,.222)];D=[lathe(pr,'brzd',72,w=W)]
    for y,r in((-.22,.343),(-.12,.297),(-.05,.265),(.03,.265),(.10,.330),(.165,.380),(.21,.360)):D.append(ring3(r,.0075,'gold',72,w=W,o=A(0,y,0),M=Z90))
    for j in range(24):a=j/24*2*math.pi;D.append(tube([A(math.sin(a)*.268,-.04,math.cos(a)*.268),A(math.sin(a)*.268,.02,math.cos(a)*.268)],.0050,'gold',raw_=True,k=5,w=W))
    for k in(0,1,2,3):a=k*math.pi/2+.4;D.append(tube(cr([A(math.sin(a)*.27,-.03,math.cos(a)*.27),A(math.sin(a)*.36,.0,math.cos(a)*.36),A(math.sin(a)*.37,.07,math.cos(a)*.37),A(math.sin(a)*.33,.11,math.cos(a)*.33)],16),.013,'gold',raw_=True,k=8,w=W))
    D+=xf(drumf(W,A(0,0,0),.350,0),rotx(-math.pi/2),A(0,.226,0));c.P+=D;c.ND['drumx']=dict(parent='chest',at=[0,1.2,-.2],anim='none',hide=1)
    # giáo đồng: lưỡi lá, hai chim Lạc đỡ lưỡi, tua đỏ
    W='@weapon';t=pole(c,1.80,.0125,'leather',True)+A(0,.04,0);c.P.append(blade_(t+A(0,.03,0),A(0,1,0),.44,.050,.013,'steel',W,'scar'));c.P+=[ring3(.030,.0070,'gold',30,w=W,o=t+A(0,y,0),M=Z90) for y in(-.02,.03)]+gem(t+A(0,.045,.020),A(0,0,1),A(0,1,0),.017,.026,'gem','gold','rhomb',w=W)
    for k in(1,-1):c.P+=xf(lac_(W,.62,'gold','scar'),rotz(k*-.35)@roty(k*math.pi/2),t+A(k*.045,.055,0))
    for j in range(9):a=j/9*2*math.pi;c.P.append(tube(cr([t+A(math.sin(a)*.018,-.03,math.cos(a)*.018),t+A(math.sin(a)*.040,-.10,math.cos(a)*.040),t+A(math.sin(a)*.034,-.21,math.cos(a)*.034)],10),.0085,'scar_',raw_=True,k=6,w=W,taper=lambda t:np.interp(t,[0,.3,1],[.6,1,.1])))
    wpn(c,'R',True)
Z('lacviet','F',('#fff0e0','#ff2a2a','#ffb050'),'#e8202e','#ffc060',dict(eyeh=.80,browang=.32,browth=1.05,tilt=.014,smile=.02),dict(iris='#ff5a2a',iris2='#ffe0a0',brow='#0c0608',line='#0a0406',lips='#b01828',shad=.95,shadow='#6a0a14',blush=.07,contour=.62,emit=3.6),'#f0cdb0',dict(main='#a8763a',mainm=.95,mainr=.20,coat=.7,gold='#f0b850',goldr=.15,suit='#120a0c',cloth='#160c0e',lining='#86101a',gem='#ff2a20',gemk=3.2,glow='#ffd890',boot='#8a5e2c',glove='#140a0c',leather='#2a1210',steel='#ffe4b8',plume=SM('#0e0a0e',.32,sheen=1.),plumr=SM('#b81020',.36,sheen=.9),brz=MT('#d89a48',.20),brzd=dict(c='#8a5a28',metal=.75,rough=.38,emit=.10,ec='#c07a30'),scar=dict(c='#ff2430',rough=.16,coat=1.,emit=.9,ec='#ff1020'),scar_=SM('#c01420',.6,sheen=.8)),[('lacq',('#241418','#160c10','#0c0608'),'#d8963c','sun',dict(n=(5,7),k=.55,sheen=.9)),('blod',('#b20f1f','#6c0812','#2a0408'),'#ffb060','feath',dict(n=(10,14),k=.45,sheen=.9))],f_lacviet,hh=1.82,uni=1.08,shoulder=1.06,curlR=62,curlL=24)
for k_ in _q.HERO12:open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q20 import *\nfrom q20 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
