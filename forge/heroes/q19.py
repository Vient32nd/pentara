"""q19.py: Valen (mắt đỏ nuốt không gian), Kestra (thần không gian), Balgor (quỷ đỏ xé trời)"""
from q13 import *
from cut import cut
import q12 as _q;_q.HERO12={}
def dag_(*a,**k):
    from q16 import dag_ as f;return f(*a,**k)
# ---- 1. Valen Scarletgaze: áo dài đen đỏ, hào quang tia vàng đỏ, con mắt đỏ rực
def f_valen(c):
    ch=c.Lv['chest'];b=c.b;P=c.P;y=c.y;sh=c.Lv['sh'];wy=c.Lv['waist']
    # giáp ngực sơn mài đen viền vàng, giáp vai lệch: bên phải ba lớp gai, bên trái nhỏ
    plate_(c,4);pads(c,1.30,3,'metal',(-44,-15,15,44),'scar',L=.16,tilt=17,side='R');pads(c,1.10,3,'metal',(0,),'scar',L=.12,tilt=12,side='L');blt(c,'metal',(.036,.040),.056);tas(c,((30,.24),(58,.29),(88,.26)))
    limbs(c,'metal','metal',claw=.018,heel=.030,thigh=True,ks=.032)
    # tà áo hai lớp: ngoài đen thêu vàng, trong đỏ thẫm
    sk2(c,'noir','blod',y1=-.05,ys=-.01,fl=.62,fm='blod')
    # áo choàng dài sau lưng, cổ áo thấp ôm vai, lông thú đen viền cổ
    cp(c,'noir','blod',y1=-.05,a0=82,flare=.94);col(c,'noir','blod',.115,66,.09);fur(c,'furr',.034,40,.066,.078,12)
    for S in 'LR':P+=cuffs(b,S,'ua',((.30,.030),(.52,.044),(.76,.030)),'metal','gold',.010,gemm='gem')
    # con mắt đỏ khảm giữa ngực, tia vàng toả hai bên
    q=c.T(np.array([0.]),np.array([ch-.012]),.066)[0];P+=[ring3(.044,.0055,'gold',44,w='chest',o=q),ring3(.056,.0025,'glow',44,w='chest',o=q)]+gem(q+A(0,0,.004),A(0,0,1),A(0,1,0),.017,.034,'gem','gold','rhomb',w='chest')
    for k in(1,-1):
        for i_,(an,l) in enumerate(((78,.120),(56,.095),(100,.088),(34,.070),(124,.066))):
            d=A(k*math.sin(an*D2),math.cos(an*D2),-.10);p0=q+d*.052;P.append(sp([p0,p0+d*l*.5+A(0,0,-.006),p0+d*l+A(0,0,-.030)],.0125,.0055,'gold','chest','scar' if i_<1 else None,n=12,prof=PR([0,.25,1],[.6,1,0])))
    # dây xích vàng ba tầng vắt từ vai xuống hông, có ngọc
    for m_ in range(3):
        t=np.linspace(0,1,30);X=T_=c.T(lerp(-46,30-10*m_,t),lerp(sh-.045,ch-.085-.034*m_,t)-.030*np.sin(t*math.pi),.062+.004*m_);P.append(tube(X,.0036,'gold',raw_=True,k=6,w='chest'))
        for z_ in(7,15,23):P.append(ball(X[z_]+A(0,0,.004),.0072,'gem' if z_==15 else 'gold','chest',12))
    # tóc: đen, cắt lớp, mái dài lệch che nửa mắt trái, gáy dài nhọn, ngọn đỏ
    cut(c,('#0b080b','#251218','#d01c2c'),[
        dict(n=17,az=(72,288),e0=34,e1=-22,w=.0185,out=.012,L=.115,g=.55,lift=.10,tw=lambda a:0),
        dict(n=17,az=(62,298),e0=56,e1=2,w=.0200,out=.020,L=.085,g=.35,lift=.42),
        dict(n=15,az=(54,306),e0=74,e1=24,w=.0205,out=.028,L=.070,g=.15,lift=.62),
        dict(n=12,az=(40,320),e0=88,e1=48,w=.0200,out=.034,L=.060,g=.05,lift=.70)],
        [(58,.078,.098,-.030,.0145),(-60,-.078,-.100,-.050,.0150),(-46,-.066,-.090,-.028,.0155),(44,.060,.084,.012,.0145),(-31,-.046,-.072,.038,.0140),(30,.044,.070,.046,.0135),(-16,-.022,-.046,.052,.0135),(17,.026,.052,.036,.0140),(4,.004,.024,.010,.0130),(-6,-.010,-.014,.056,.0120)],seed=11)
    # vầng hào quang: tia dài ngắn xen kẽ, vòng khắc và con mắt nhỏ trên đỉnh
    W='@halo';o=A(0,ch+.36,-.30);R=.40;c.P+=[ring3(R,.0100,'gold',120,w=W,o=o),ring3(R*.88,.0040,'glow',110,w=W,o=o),ring3(R*1.13,.0050,'gold',120,w=W,o=o)]
    for j in range(36):
        a=j/36*2*math.pi;d=A(math.sin(a),math.cos(a),0);L=(.36 if j%6==0 else .20 if j%3==0 else .10)*(1.15 if d[1]>.2 else .85);c.P.append(sp([o+d*R*1.10,o+d*(R*1.10+L*.5),o+d*(R*1.10+L)],.015 if j%3 else .024,.0075,'gold' if j%2 else 'scar',W,'glow' if j%6==0 else None,n=10,prof=PR([0,.3,1],[.7,1,0])))
    for j in range(12):a=j/12*2*math.pi+.13;d=A(math.sin(a),math.cos(a),0);c.P+=gem(o+d*R*1.0,A(0,0,1),d,.010,.016,'gem','gold','rhomb',w=W,claws=0)
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.06)
    # ấn mắt bay quanh: tròng đỏ xoáy, đồng tử sao dọc
    def eye(W,i):
        s=.105;P=[ball(A(0,0,0),s*.98,'scle',W,30),ring3(s*1.10,.0085,'gold',56,w=W),ring3(s*1.30,.0040,'glow',56,w=W,M=rotx(1.2+.5*i))]
        P.append(lathe([(0,s*1.02),(s*.62,s*.80),(s*.66,s*.72)],'scar',40,M=rotx(math.pi/2),w=W))
        # vân tròng mắt: tia mảnh dài ngắn xen kẽ quanh đồng tử hình sao dọc
        for k in range(18):
            an=k/18*2*math.pi+.17;t=np.linspace(0,1,8);r=s*(.30+(.30 if k%2 else .20)*t);z=np.sqrt(np.clip(s*s*1.06-r*r,0,None))+.003;P.append(tube(np.stack([np.cos(an)*r,np.sin(an)*r,z],1),.0050,'inkk' if k%2 else 'gold',raw_=True,k=5,w=W,taper=lambda t:np.interp(t,[0,.3,1],[.2,1,.1])))
        P.append(sp([[-s*.20,0,s*1.05],[0,0,s*1.07],[s*.20,0,s*1.05]],.012,.006,'inkk',W,n=11,prof=PR([0,.5,1],[0,1,0])))
        P.append(sp([[0,-s*.36,s*1.045],[0,0,s*1.075],[0,s*.36,s*1.045]],.020,.006,'inkk',W,n=11,prof=PR([0,.5,1],[0,1,0])));P+=[sp([[math.cos(a)*s*1.12,math.sin(a)*s*1.12,0],[math.cos(a)*s*1.3,math.sin(a)*s*1.3,0],[math.cos(a)*s*1.62,math.sin(a)*s*1.62,0]],.016,.008,'gold',W,n=8,prof=PR([0,.4,1],[.8,1,0])) for a in np.arange(8)/8*2*math.pi];return P
    orbs(c,3,eye,r=1.02,y=1.42,sp_=.42,tilt=.20)
    # kiếm mảnh lưỡi đỏ
    W='@weapon';c.P+=[tube(np.array([[0,-.12,0],[0,0,0],[0,.10,0]]),.0135,'leather',raw_=True,k=12,w=W),ball(A(0,-.14,0),.019,'gem',W,16),ring3(.034,.0065,'gold',30,w=W,o=A(0,.115,0),M=Z90)]+[sp([A(k*.01,.110,0),A(k*.060,.118,0),A(k*.105,.085,0)],.020,.011,'gold',W,n=14) for k in(1,-1)]
    c.P.append(blade_(A(0,.120,0),A(0,1,0),1.08,.027,.0085,'steel',W,'scar',bend=.42));c.P.append(tube(np.array([[.42*1.08*.10*(i/14)**1.9*1.9,.17+.060*i,.0070] for i in range(15)]),.0034,'glow',raw_=True,k=5,w=W,taper=lambda t:np.interp(t,[0,.2,1],[.6,1,.1])));wpn(c,'R',False)
Z('valen','M',('#fff0ea','#ff2a3a','#8a4aff'),'#ff2238','#ffd0b8',dict(eyeh=.80,browang=.30,browth=1.0,tilt=.010,low=1.02),dict(iris='#ff1028',iris2='#ffb0a0',brow='#0c080a',line='#080406',lips='#9a5a5c',shad=.85,shadow='#5a0c18',blush=.02,contour=.70,emit=5.5),'#f0dcd6',dict(main='#191114',mainm=.95,mainr=.15,coat=1.,gold='#f0b45c',goldr=.14,suit='#0c080a',cloth='#140c0e',lining='#a00c1c',gem='#ff1a30',gemk=3.4,glow='#ff8a7a',boot='#141012',glove='#0e0a0c',leather='#1c1214',steel='#f0dce0',white=SM('#ece4e2',.6,sheen=.4),furr=SM('#1c1012',.7,sheen=1.),scar=dict(c='#ff1a2e',rough=.14,coat=1.,emit=1.9,ec='#ff0a20'),scle=dict(c='#fff2ee',rough=.10,coat=1.,emit=.25,ec='#ff9a90'),inkk=SM('#0a0204',.2,coat=1.)),[('noir',('#1e1518','#120c0e','#0a0607'),'#8a1420','stripe',dict(n=(9,1),k=.45,sheen=.8)),('wine',('#6a101c','#34080e'),'#f0a878','dia',dict(n=(16,22),k=.5)),('blod',('#c8142a','#7a0a18','#2c0408'),'#ff8a6a','sun',dict(n=(4,6),k=.4,sheen=.9))],f_valen,hh=1.95,uni=1.11,shoulder=1.24,armT=1.06,chestx=1.05,curlR=64,curlL=26)
# ---- 2. Kestra Skyfold: thần không gian, tóc bob bạc, vòng thiên cầu
def f_kestra(c):
    ch=c.Lv['chest'];dress(c,'metal','cos_',top=.030,armor=1);sk2(c,'cos_','dawn_',y1=.02,ys=.10,fl=.60);blt(c,'metal',(.026,.030),.040);tas(c,((40,.20),(74,.22)));pads(c,.96,2,'metal',(),'gold',tilt=16);limbs(c,'metal','metal',claw=.0,heel=.052,thigh=True);cp(c,'cos_','dawn_',y1=.02,a0=62,flare=.90);col(c,'cos_','dawn_',.13,62,.12)
    h=cut(c,('#7a86c4','#dfe8ff','#ffffff'),[
        dict(n=19,az=(66,294),e0=40,e1=-12,w=.0190,out=.020,L=.150,g=.85,lift=.04,tip=2.2),
        dict(n=19,az=(58,302),e0=62,e1=0,w=.0205,out=.027,L=.125,g=.80,lift=.05,tip=2.2),
        dict(n=17,az=(50,310),e0=88,e1=8,w=.0215,out=.033,L=.110,g=.75,lift=.05,tip=2.0)],
        [(k*a,k*x,k*x2,y_,w_) for k in(1,-1) for a,x,x2,y_,w_ in((58,.080,.094,-.105,.0165),(47,.071,.090,-.060,.0160),(35,.053,.066,.052,.0150),(22,.035,.043,.058,.0150),(9,.013,.016,.062,.0145))],line='fem',seed=5);tiara(c,h,3,.055,'gold',36,wd=.0100)
    # thiên cầu sau lưng: ba vành nghiêng, hành tinh nhỏ, vạch khắc
    W='@halo';o=A(0,ch+.30,-.34);R=.54;c.P+=[ring3(R,.0110,'gold',130,w=W,o=o),ring3(R*.93,.0042,'glow',130,w=W,o=o),ring3(R*.78,.0065,'metal',120,w=W,o=o,M=rotx(.42)),ring3(R*.70,.0040,'glow',110,w=W,o=o,M=rotx(.42)),ring3(R*.86,.0060,'gold',120,w=W,o=o,M=roty(.45)@rotx(-.2))]
    for j in range(36):a=j/36*2*math.pi;d=A(math.sin(a),math.cos(a),0);c.P.append(tube([o+d*R,o+d*R*(1.05 if j%3 else 1.11)],.0036,'gold',raw_=True,k=5,w=W))
    for a,r_,m in((.5,.030,'plA'),(2.3,.022,'plB'),(4.1,.036,'gem'),(5.4,.018,'plB')):d=A(math.sin(a),math.cos(a),0);c.P+=[ball(o+d*R,r_,m,W,20),ring3(r_*1.55,.0028,'gold',30,w=W,o=o+d*R,M=rotx(1.0)@roty(.4))]
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.10)
    # quả cầu không gian: khối trời sao trong lồng vòng
    def orb_(W,i):
        s=.088;return [ball(A(0,0,0),s*.80,'skyb',W,26),ring3(s*1.15,.0060,'gold',50,w=W,M=rotx(.4+i)),ring3(s*1.32,.0042,'glow',50,w=W,M=roty(1.1)@rotx(.8*i)),ring3(s*1.48,.0048,'metal',50,w=W,M=rotx(1.4)@roty(.3+i))]+[sp([[0,k*s*1.45,0],[0,k*s*1.75,0],[0,k*s*2.2,0]],.016,.014,'gem',W,n=8,prof=PR([0,.35,1],[.5,1,0])) for k in(1,-1)]
    orbs(c,4,orb_,r=1.04,y=1.24,sp_=.55,tilt=.28)
    # trượng: hai vành nêm cửa không gian ở đầu
    W='@weapon';t=pole(c,1.62,.0120,'metal')+A(0,.12,0);c.P+=[ring3(.150,.0100,'gold',70,w=W,o=t+A(0,.10,0)),ring3(.128,.0045,'glow',70,w=W,o=t+A(0,.10,0)),ring3(.104,.0060,'metal',60,w=W,o=t+A(0,.10,0),M=roty(.9)),ball(t+A(0,.10,0),.050,'skyb',W,24)]+[sp([t+A(0,.10,0)+d*.150,t+A(0,.10,0)+d*.20,t+A(0,.10,0)+d*(.30 if abs(d[1])>.9 else .25)],.022,.012,'gold',W,'gem',n=10,prof=PR([0,.35,1],[.6,1,0])) for d in(A(0,1,0),A(.8,.6,0),A(-.8,.6,0),A(1,-.1,0),A(-1,-.1,0))];wpn(c,'R',True)
Z('kestra','F',('#f6f8ff','#5a7aff','#ffb0e0'),'#7a9aff','#ffc8ec',dict(eyeh=.90,browang=.18,tilt=.011,smile=.03),dict(iris='#5a8aff',iris2='#ffe8ff',brow='#6a78a8',lips='#c06a88',shad=.55,shadow='#4a4ab0',blush=.12,contour=.44,emit=2.8),'#f6e6e6',dict(main='#c8d2f0',mainm=.92,mainr=.13,coat=.9,gold='#f0d8a8',goldr=.13,suit='#14163a',cloth='#1c2054',lining='#ffb8e0',gem='#7ab0ff',gemk=2.8,glow='#d8e4ff',boot='#aab6e0',glove='#171a42',leather='#252a5c',skyb=dict(c='#141a5a',metal=.5,rough=.10,coat=1.,emit=.55,ec='#4a6aff'),plA=dict(c='#ff9ad0',rough=.2,coat=1.,emit=.5,ec='#ff6ab8'),plB=dict(c='#ffd890',rough=.2,coat=1.,emit=.5,ec='#ffb040')),[('cos_',('#3a48b0','#20266e','#10123a'),'#e8ecff','star',dict(n=(2,3),k=1.,sheen=.9,emit=.18,ec='#6a8aff')),('dawn_',('#ffd0ec','#b89aff','#5a6ae0'),'#ffffff','wave',dict(n=(6,9),k=.45,sheen=.9))],f_kestra,hh=1.80,uni=1.07,curlR=62,curlL=26)
# ---- 3. Balgor Rendfist: quỷ đỏ, sừng, găng khổng lồ, plasma trong da
def f_balgor(c):
    b=c.b;Lv=c.Lv;hy=Lv['hip'];c.P.append(muscles(nothigh(under(b,glove=False,extra=lambda y,x,z,k:'bodyskin' if y>hy-.03 or k[:2] in('ha','el','sh','ch') else 'suit'),b,.05,.05),b,1.45,2))
    blt(c,'metal',(.052,.052),.074);skirt(b,c.P,c.y,'hide','ember_','gold',y1=.14,ys=.26,back=.16,fl=.44,flS=.36,fw=20,fmat='rune_',fy=.22);tas(c,((34,.28),(66,.30)))
    for S in 'LR':c.P+=leg(b,S,mat='metal',knee=True,thigh=True,sab=True,kspike=.05,heel=.026,point=1.,flare=.014,gemm='gem')
    # giáp vai lệch: vai phải mặt đá nứt plasma
    pads(c,1.62,3,'metal',(-38,-12,14,40),'bone_',L=.24,side='R',tilt=18);pads(c,1.34,3,'metal',(-20,20),'bone_',L=.17,side='L',tilt=14)
    h=hM(c,('#5a1a10','#f0e0d0','#ffffff'),L=.62,w=.0250,grav=.12,wave=.045,line='peak',up=1.15,back=-.70,bk=-.20,sp=.95,bang=None)
    # hai sừng lớn cong về trước, chóp cháy
    for k in(1,-1):
        p,d=h.scalp(k*52,40,.004);q=[p-d*.01,p+A(k*.070,.050,-.020),p+A(k*.135,.130,-.010),p+A(k*.130,.235,.045),p+A(k*.080,.315,.105)];c.P.append(tube(cr(q,34),.030,'bone_',raw_=True,k=14,w='head',taper=lambda t:np.interp(t,[0,.1,.5,.82,1],[1,1.06,.78,.42,.05])))
        for i in range(6):t=.10+.11*i;C=cr(q,34);j=int(t*33);c.P.append(ring3(.0305*np.interp(t,[0,.1,.5,.82],[1,1.06,.78,.42]),.0042,'horn_',20,w='head',o=C[j],M=align(nrm(C[j+1]-C[j]))))
        c.P.append(tube(cr(q,34)[26:],.0135,'plas',raw_=True,k=9,w='head',taper=lambda t:np.interp(t,[0,1],[1,.05])));c.P.append(sp([c.H+A(k*.022,-.040,.098),c.H+A(k*.024,-.026,.110),c.H+A(k*.022,-.006,.108)],.0065,.0060,'bone_','head',n=8,prof=PR([0,.3,1],[.8,1,0])))
    # vết nứt plasma chạy trên ngực, bụng, lưng
    g=np.random.default_rng(3)
    for a0,y0,n in((-22,Lv['chest']+.03,7),(18,Lv['chest']+.05,8),(0,Lv['chest']-.10,7),(160,Lv['chest']+.05,8),(200,Lv['chest']+.02,8),(40,Lv['chest']-.16,5),(-44,Lv['chest']-.14,5)):
        X=[];Y=[];a,y=a0,y0
        for i in range(n):X.append(a);Y.append(y);a+=g.uniform(-13,13);y-=g.uniform(.018,.040)
        c.P.append(tube(c.T(np.array(X,float),np.array(Y,float),.0065),.0052,'plas',raw_=True,k=6,flat=.6,w='chest',taper=lambda t:np.interp(t,[0,.3,1],[.4,1,.15])))
    # găng sắt khổng lồ, khớp gai, lõi plasma: gắn vào hai tay như vũ khí
    for S,W,k in(('R','@weapon',1),('L','@weapon2',-1)):
        # mu tay tròn đúc liền, ba lớp giáp chồng, đốt ngón bo tròn
        E_=lambda o,sx,sy,sz,m,n=30:xf([ball(A(0,0,0),1.,m,W,n)],np.diag([sx,sy,sz]).astype(float),o)
        P=[E_(A(0,.015,0),.094,.092,.078,'metal',40),lathe([(.060,-.27),(.088,-.235),(.080,-.17),(.090,-.10),(.076,-.05),(.060,-.02)],'metal',44,w=W)]
        for y,r_ in((-.232,.090),(-.165,.082),(-.098,.092)):P.append(ring3(r_,.0090,'gold' if y!=-.165 else 'plas',52,w=W,o=A(0,y,0),M=Z90))
        for j_,(y,z,sx) in enumerate(((-.030,.040,.080),(.012,.052,.076),(.050,.050,.068))):P+=[E_(A(0,y,z),sx,.030,.038,'metal',30),tube(np.array([[sx*1.0*math.sin(t),y-.018,z+.036*math.cos(t)] for t in np.linspace(-1.25,1.25,20)]),.0042,'gold',raw_=True,k=7,w=W)]
        for i in range(4):
            x=(i-1.5)*.041;P+=[E_(A(x,.088,.028),.0225,.034,.036,'metal',22),E_(A(x,.074,-.030),.0205,.030,.030,'metal',22),ring3(.0225,.0034,'gold',20,w=W,o=A(x,.098,.030)),sp([A(x,.106,.022),A(x,.142,.024),A(x,.172,.020)],.015,.015,'bone_',W,n=11,prof=PR([0,.3,1],[1,.8,0])),ball(A(x,.112,.000),.0070,'plas',W,12)]
        P+=[E_(A(-k*.090,.030,-.010),.026,.050,.030,'metal',24)]+gem(A(0,.004,.092),A(0,0,1),A(0,1,0),.028,.028,'gem','gold','oval',w=W)+[tube(cr([A(s*.080,-.10,.01),A(s*.128,-.13,.02),A(s*.150,-.20,.03),A(s*.140,-.275,.035)],20),.015,'bone_',raw_=True,k=12,w=W,taper=lambda t:np.interp(t,[0,.2,.6,1],[1,1,.7,.05])) for s in(1,-1)]
        for a_ in(.5,1.6,2.7,3.9,5.1):P.append(tube(np.array([[math.sin(a_+.14*math.sin(t*9))*.088,-.225+.12*t,math.cos(a_+.14*math.sin(t*9))*.088] for t in np.linspace(0,1,10)]),.0040,'plas',raw_=True,k=6,w=W,taper=lambda t:np.interp(t,[0,.4,1],[.3,1,.2])))
        # trục găng theo chiều ngón tay, mu tay hướng ra ngoài
        MG_=np.stack([A(0,k,0),A(0,0,1),A(k,0,0)],1).astype(float)
        q=[]
        for p in P:
            for u in (p if isinstance(p,(list,tuple)) else [p]):u.v=(u.v*1.42)@MG_.T+A(0,0,.030);q.append(u)
        c.P+=q;wpn(c,S,W=W[1:])
    # xích lửa nặng vắt chéo và đá plasma bay quanh
    X=np.linspace(-1,1,40);C=c.T(X*64.,Lv['sh']+.030-.26*(1-np.abs(X)**1.6),.030);c.P+=chainon(C,.052,.0085,.036,'iron_','chest')
    orbs(c,4,lambda W,i:[sp([[0,-.12,0],[.012,0,0],[-.01,.13,0]],.085,.070,'rock_',W,n=6,prof=PR([0,.35,.7,1],[.2,1,.85,.1])),tube(np.array([[-.045,-.05,.055],[-.01,-.01,.074],[.012,.03,.068],[.040,.07,.040]]),.0085,'plas',raw_=True,k=6,w=W),ring3(.075,.0055,'plas',9,w=W,M=rotx(1.2+i))],r=1.10,y=1.10,sp_=.36,tilt=.22)
Z('balgor','M',('#ffe8d8','#ff3a1a','#ff8a2a'),'#ff3a1a','#ffb04a',dict(eyeh=.54,browang=.62,browth=1.9,tilt=.014,low=1.10),dict(iris='#ffb02a',iris2='#fff4c0',brow='#3a0c08',line='#1a0404',lips='#5a1410',shad=.7,shadow='#3a0404',contour=1.25,emit=5.6,beard=.55),'#8e1c14',dict(main='#2a1c1c',mainm=.95,mainr=.28,coat=.5,gold='#d89a4a',goldr=.22,suit='#160c0c',cloth='#2a0e0c',lining='#a82a10',gem='#ff7a1a',gemk=3.6,glow='#ffd08a',boot='#1c1212',glove='#1c1212',leather='#2c1612',plas=dict(c='#ffd8a0',rough=.2,emit=4.4,ec='#ff5a14'),bone_=SM('#e8d8c0',.42,coat=.4),horn_=SM('#8a6a50',.5),mane_=SM('#e8dccc',.9,sheen=.7),rock_=SM('#2c2020',.75),iron_=MT('#4a3c3a',.36)),[('hide',('#4a1a12','#2a0e0a','#140605'),'#d87a3a','feath',dict(n=(8,12),k=.4)),('ember_',('#ff7a2a','#c0300e','#4a0e06'),None,None,dict(sheen=.6)),('rune_',('#241010','#120606'),'#ff7a2a','cross',dict(n=(2,6),k=.9,emit=.7,ec='#ff4a10'))],f_balgor,hh=2.10,uni=1.22,shoulder=1.42,armT=1.24,chestx=1.10,curlR=78,curlL=78)
for k_ in _q.HERO12:open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q19 import *\nfrom q19 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
