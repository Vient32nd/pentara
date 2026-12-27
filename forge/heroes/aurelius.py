from sculpt import *
from wuchang import robetex
SEX='M';LIGHT=('#fff4dc','#ffd070','#9ac0ff');META=dict(c1='#ffd35a',c2='#fff2c0',hh=2.06);BODY=dict(uni=1.085,shoulder=1.40,armT=1.18,chestx=1.20,curlR=62,curlL=18)
def facef(mood):
    def fn(x,y,z):
        a=abs(x);t=(-.30,.42,-.10,-.55,0.,.10)[mood];yb=y-(a-.030)*t
        s=E_(x,y,z,(0,.032,-.012),(.0755,.0980,.0920));s=smin(s,E_(x,y,z,(0,-.040,.012),(.0560,.0660,.0660)),.030);s=smin(s,E_(x,y,z,(0,-.093,.040),(.0190,.0150,.0190)),.020);s=smin(s,E_(a,y,z,(.040,-.016,.048),(.0240,.0250,.0260)),.020);s=smin(s,E_(a,yb,z,(.0300,.0310,.0670),(.0290,.0068,.0130)),.010)
        s=smax(s,-E_(a,y,z,(.0310,.0120,.0880),(.0190,.0105,.0140)),.008);s=smin(s,E_(a,y,z,(.0310,.0108,.0665),(.0155,.0098,.0122)),.003);s=smin(s,Cp(x,y,z,(0,.030,.0760),(0,-.018,.0975),.0062,.0082),.008);s=smin(s,E_(x,y,z,(0,-.0215,.0985),(.0102,.0082,.0100)),.005);s=smin(s,E_(a,y,z,(.0100,-.0235,.0905),(.0060,.0056,.0080)),.004)
        c=(0,0,.0055,-.0050,0,.0030)[mood]*(a/.020)**2;o=.0085 if mood==4 else 0;s=smin(s,E_(x,y-c,z,(0,-.0462,.0800),(.0205,.0050,.0100)),.004);s=smin(s,E_(x,y-c,z,(0,-.0560-o,.0780),(.0165,.0058,.0100)),.004);s=smax(s,-E_(x,y-c,z,(0,-.0510-o*.5,.0910),(.0215,.0012+o*.55,.0140)),.0022);return smin(s,E_(a,y,z,(.0775,.0,-.006),(.0080,.0240,.0150)),.005)
    return fn
def saint(W,M,o,s,mood,mat='aur',crown_=5,seed=1):
    """đầu thánh bằng vàng ròng: mặt nhắm hờ mắt, mũ miện, hào quang, tóc lượn"""
    P=[sculpt(facef(mood),(-.095,-.115,-.11),(.095,.135,.115),.0058,mat,W,uvs=2.,tone=lambda v:.72+.36*smooth(-.10,.06,v[:,1])-.30*np.exp(-((abs(v[:,0])-.031)/.017)**2-((v[:,1]-.018)/.010)**2)*(v[:,2]>.05))];r=np.random.default_rng(seed)
    for k in(1,-1):
        P.append(spike(cr([(k*.0165,.0070,.0770),(k*.0250,.0044,.0800),(k*.0340,.0042,.0800),(k*.0450,.0085,.0730)],12),.0030 if mood!=1 else .0040,.0012,'eyew',n=12,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.35,.7,1],[0,1,.9,0])))
        if mood==3:P.append(spike([(k*.031,.001,.0800),(k*.032,-.012,.0790),(k*.032,-.026,.0745)],.0046,.0030,'gem2',n=8,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.65,.88,1],[.2,.8,1,0])))
    P+=gem(A(0,.058,.0790),A(0,.35,1),A(0,1,0),.0062,.0092,'gem','gold','drop',w=W)
    a=np.linspace(0,2*math.pi,49);bd=lambda y,q=0.:np.stack([np.sin(a)*(.0800+q),0*a+y+.010*np.cos(a),np.cos(a)*(.0930+q)-.012],1);P.append(tube(bd(.078),.0060,'gold',raw_=True,k=7,w=W));P.append(tube(bd(.090,-.003),.0034,'gold',raw_=True,k=6,w=W))
    for i in range(crown_):q=(i-(crown_-1)/2)*.46;d=A(math.sin(q),0,math.cos(q));p=A(d[0]*.0800,.086+.008*d[2],d[2]*.0900-.012);h=.062-.013*abs(i-(crown_-1)/2);P.append(spike([p,p+A(0,h*.5,0)+d*.006,p+A(0,h,0)+d*.004],.0125,.0045,'gold',n=9,ref=d,w=W,prof=lambda t:np.interp(t,[0,.3,.55,1],[.55,1,.62,0])));P+=gem(p+A(0,.012,0)+d*.008,d,A(0,1,0),.0042,.0060,'gem','gold','drop',w=W,claws=0)
    for i in range(18):
        q=math.pi+(i-8.5)/8.5*2.05;d=A(math.sin(q),0,math.cos(q));p=A(d[0]*.076,.074,d[2]*.088-.012);L=r.uniform(.15,.20);wv=lambda t,i=i:.010*math.sin(t*9+i);C=cr([p,p+d*.018+A(0,-L*.30,0)+d*wv(.3),p+d*.020+A(0,-L*.62,0)+d*wv(.6),p+d*.010+A(0,-L,0)+d*wv(1.)],16);P.append(spike(C,.0170,.0080,'hairg',n=16,ref=d,w=W,prof=lambda t:np.interp(t,[0,.2,.7,1],[.8,1,.9,.1])))
    P.append(sculpt(lambda x,y,z:Cp(x,y,z,(0,-.070,-.012),(0,-.165,-.040),.044,.050),(-.06,-.225,-.10),(.06,-.02,.05),.0085,mat,W));return xf(P,np.asarray(M)*s,o)
def rayhalo(W,r,n,mat='gold',sc=1.,gm=True):
    """mặt trời vàng: hai vành, tia dài ngắn xen kẽ"""
    P=[ring3(r,.0105*sc,mat,72,w=W),ring3(r*.86,.0050*sc,mat,64,w=W)]
    for i in range(n):
        a=i/n*2*math.pi;d=A(math.sin(a),math.cos(a),0);L=(.26 if i%4==0 else .17 if i%2==0 else .11)*r/.5;P.append(spike([d*(r+.006),d*(r+L*.35),d*(r+L)],(.020 if i%2==0 else .012)*sc,.006*sc,mat,edge=mat,n=11,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.55,1,0])))
        if i%2==0:P.append(tube(np.array([d*r*.86,d*r]),.0038*sc,mat,n=3,k=5,w=W))
    return P
def build(b,D):
    f=Face(b,eyeh=.72,browang=.40,low=1.10,tilt=.004,browth=1.5);SK='#f0d2a6';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    def gild(col,x,y,z,ax,fr,mix,mul):
        k=(np.exp(-((ax-.043)/.0016)**2)*smooth(.040,.030,y)*smooth(-.050,-.030,y)+np.exp(-(x/.0014)**2)*smooth(-.066,-.070,y)+np.exp(-((np.hypot(x,(y-.106))-.010)/.0013)**2))*(z>0);k=np.clip(k,0,1);return col*(1-k[...,None])+np.array([.86,.60,.20])*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#ffcf4a',iris2='#fff8d8',brow='#c89a4a',line='#5a3a14',emit=2.6,lips='#c8906a',blush=.05,contour=.22,fn=gild)
    mats(M,b,D,SK,main='#f2e6cc',mainm=.35,mainr=.18,coat=1.,gold='#ffc648',goldr=.14,suit='#e8d8b4',cloth='#f6ecd4',lining='#e0a838',cape='#f0e0bc',gem='#fff0b0',glow='#ffe08a',boot='#e8d4a4',glove=SK,leather='#8a6428',aur=dict(c='#ffcf6a',metal=.72,rough=.28,coat=.7,noise=.05),hairg=dict(c='#e09a28',metal=.85,rough=.32,coat=.4),eyew=dict(c='#fffbe8',rough=.2,emit=5.0,ec='#ffe89a'),gem2=dict(c='#bfe6ff',rough=.05,emit=1.4,ec='#8accff',coat=1),blue=dict(c='#2a5ab8',metal=.3,rough=.2,coat=1.))
    M['gown']=pmat('gown','#ffffff',.04,.46,tex=robetex(D+'/gown.png','#f6ecd2','#e8c26a','#b87a1a',seed=12),sheen=.35)
    P.append(muscles(nothigh(under(b,glove=False,extra=lambda y,x,z,k:'bodyskin' if k[:2]=='ha' or (y>sy-.02 and x<.075) else 'suit'),b,.05,.05),b,.8,2))
    # ---- giáp ngực men trắng nạm vàng, khăn vai
    P+=chest(b,mat='metal',trim='gold',off=.014,style='pec',fil=True,gemm='gem',back=True);P+=neckguard(b,'metal','gold',h=.040,off=.008,fl=.008,gemm='gem')
    m,_=mantle(b,L=.20,n=9,tip=.05,mat='gown',lin='lining',off=.030,flare=.05,a0=26,tw=.010,shape='point',fil=[c for i in range(9) for c in baroque((i+.5)/9,.60,.22,asp=9.,kind='pal')]);P+=m;P+=collar(b,h=.135,a0=50,fl=.060,mat='gown',lin='lining',y=sy+.036,off=.034,pt=.05,back=.02,tw=.010)
    for S in 'LR':
        k=1 if S=='L' else -1;P+=bagsleeve(b,S,t0=-.02,L=.250,cut=.42,D=.42,wd=.084,mat='gown',lin='lining',seed=2+(S=='L'),pw=1.6,r0=.018)[0];P+=arm(b,S,claw=.0,spk=0,mat='metal',gemm='gem',flare=.020,rere=False,glove='leather');P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=0,heel=.022,point=.5,flare=.012,gemm='gem')
        q,Sh=pauldron(b,[dict(r=(.120,.098,.112),el0=.44,el1=1.04,az=76,pt=.20,flare=.04,nv=7,mat='metal'),dict(r=(.116,.110,.120),el0=-.02,el1=.66,az=88,pt=.28,flare=.09,up=.032,nv=11,tw=.011,fil=baroque(.5,.50,.40,asp=2.0),fr=.0028)],side=S,tilt=12,off=(.002,.016,0));P+=q
        w={'chest':.4,'sh'+S:.6}
        for az,L in((-44,.075),(-22,.105),(0,.130),(22,.105),(44,.075)):p=Sh(np.array([az*1.]),np.array([.42]),(.116,.110,.120))[0]+Sh.Y*.006;d=nrm(Sh.X*.7+Sh.Y*.9+Sh.Z*math.sin(az*D2)*.7);P.append(spike([p-d*.010,p+d*L*.4,p+d*L],.0130,.0060,'gold',edge='gold',n=9,ref=Sh.Z,w=w,prof=lambda t:np.interp(t,[0,.3,1],[.55,1,0])))
    # ---- đai, áo dài chấm đất, dải lụa thánh
    y=hy+.042;P+=belt(b,'metal','gold',gemm='gem',h=.066,y=y,off=.020,size=(.036,.034),shape='oval',studs=0)
    P+=panel(b,112,248,y-.014,.045,wid=1.12,tip=.04,flare=.20,back=.12,nf=3,amp=.018,seed=6,off=.022,nu=38,mat='gown',lin='lining',tw=.011,shape='round',full=1.46,lam=.092)
    for s_ in(1,-1):
        P+=panel(b,min(s_*12,s_*122),max(s_*12,s_*122),y-.012,.06,wid=1.08,tip=.04,flare=.20,nf=2.6,amp=.016,seed=8+s_,off=.026,nu=34,mat='gown',lin='lining',tw=.011,shape='slant',side=s_,full=1.44,lam=.092)
        P+=panel(b,min(s_*15,s_*31),max(s_*15,s_*31),y+.0,.17,wid=1.04,tip=.05,flare=.14,nf=.6,amp=.005,seed=20+s_,off=.046,nu=12,mat='lining',lin='gown',tw=.008,fil=[c for i in range(3) for c in baroque(.5,.18+.28*i,.12,asp=.22)],full=1.06)
        P+=tasset(b,s_*58,y-.004,L=.19,wd=18,off=.042,flare=.24,gemm='gem');P+=tasset(b,s_*94,y-.004,L=.17,wd=17,off=.042,flare=.26)
    P+=panel(b,-13,13,y-.010,.13,wid=1.06,tip=.09,flare=.13,nf=.8,amp=.006,seed=30,off=.038,nu=16,mat='cape',lin='lining',tw=.010,fil=baroque(.5,.30,.24,asp=.30),full=1.12)
    cp,_=cape(b,a0=100,y0=sy,y1=.04,tip=.05,n=5,flare=.36,nf=5,amp=.024,shape='round',off=.062,tw=.011,mat='gown',trim='gold');P+=cp
    for s_ in(1,-1):P+=chainon(np.array([T(np.array([s_*lerp(4,64,t)]),np.array([sy-.010-.085*math.sin(t*math.pi)]),.052)[0] for t in np.linspace(0,1,12)]),.028,.0042,.018,'gold',w='chest')
    # ---- năm gương mặt vàng quanh gương mặt chính
    W='@heads'
    for i,(p,yw,rl,s,md) in enumerate((((.158,-.004,-.052),.66,-.05,.90,1),((-.158,-.004,-.052),-.66,.05,.90,2),((.272,-.040,-.128),1.18,-.10,.78,4),((-.272,-.040,-.128),-1.18,.10,.78,3),((0,.262,-.070),0.,0,.86,0))):P+=saint(W,roty(yw)@rotz(rl)@rotx(.04 if i<4 else .10),A(*p)+A(0,.050,.0),s,md,seed=i+1)
    P.append(sculpt(lambda x,y,z:smin(Cp(x,y,z,(0,-.10,-.06),(0,.13,-.075),.060,.050),smin(Cp(abs(x),y,z,(.02,-.10,-.06),(.150,-.055,-.075),.046,.040),Cp(abs(x),y,z,(.08,-.10,-.08),(.265,-.085,-.140),.036,.032),.03),.03),(-.32,-.18,-.20),(.32,.20,.02),.0110,'aur',W));ND['heads']=dict(parent='head',pivot=[0,0,0],at=H.tolist())
    # ---- mặt chính: tóc dài vàng sáng, vương miện sáu cánh
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#b07a24','#f0c86a','#fff6d8',streak=.24));P.append(h.cap(L_));r=h.rg;HH=[]
    for ring,(nn,L,w,azm,e0) in enumerate(((13,.40,.0200,150,8),(13,.44,.0210,150,22),(11,.46,.0215,140,38))):
        for i in range(nn):
            az=180+(i-(nn-1)/2)/((nn-1)/2)*(azm-30);az=az if az<180 else az-360;p,d=h.scalp(az,e0+r.uniform(-3,3));s_=1 if d[0]>0 else -1;l=L*r.uniform(.85,1.1);wv=r.uniform(0,6);C=cr([p-d*.004,p+d*.026+A(0,-.02,0),p+d*.030+A(s_*.008,-l*.32,-.018+.012*math.sin(wv)),p+A(s_*.022,-l*.66,-.050+.014*math.sin(wv+2)),p+A(s_*.014,-l,-.058+.016*math.sin(wv+4))],22);HH+=h.clump(h.push(C,.014),w,2)
    for s_ in(1,-1):
        for i in range(5):
            t=i/4;az=s_*lerp(6,62,t);p,d=h.scalp(az,lerp(62,40,t));at0=H+A(s_*lerp(.050,.080,t),lerp(.086,.050,t),lerp(.088,.040,t));C=cr([p-d*.003,p+d*.022+A(s_*.006,.004,.006),at0,H+A(s_*(.088+.004*t),-.030,.040-.020*t),H+A(s_*(.094+.004*t),-.130,.046-.012*t),H+A(s_*(.082+.006*t),-.230+.03*t,.060)],24);HH+=h.clump(C,.0165,2)
    P+=HH;P+=crown(b,f,n=6,h=.080,r=.108,y=.122,mat='gold',trim='gold',gemm='gem',front=1.5,a=150,kind='spike',tilt=-10,band=.020,wid=.0110)
    # ---- vầng luân quang lớn sau lưng: sáu huy hiệu
    W='@halo';P+=rayhalo(W,.60,48);P.append(ring3(.36,.0062,'gold',64,w=W))
    for i in range(6):
        a=i/6*2*math.pi;d=A(math.sin(a),math.cos(a),0);c=d*.455;P.append(ring3(.082,.0080,'gold',34,w=W,o=c));P.append(ringplate(.030,.078,0,.006,'metal','gold',30,.004,W,o=c));P+=gem(c+A(0,0,.006),A(0,0,1),d,.026,.034,'gem','gold','drop',w=W);P+=gem(c-A(0,0,.006),A(0,0,-1),d,.026,.034,'gem','gold','drop',w=W)
        a2=a+math.pi/6;d2=A(math.sin(a2),math.cos(a2),0);P.append(tube(np.array([d2*.36,d2*.516]),.0052,'gold',n=3,k=6,w=W));P.append(ball(d2*.44,.0140,'gold',W,14))
    ND['halo']=dict(parent='chest',at=[0,cy+.30,-.34],anim='spin',sp=.12)
    # ---- quyền trượng nhật luân
    W='@weapon';q,yt=staff(1.72,.0135,'gold','gold',W,.44,5);P+=q;o=A(0,yt+.13,0);q=rayhalo(W,.092,24,sc=.62);P+=xf(q,None,o);P.append(sculpt(lambda x,y,z:E_(x,y,z,(0,0,0),(.034,.034,.034)),(-.05,-.05,-.05),(.05,.05,.05),.0075,'gem',W,o));P.append(ring3(.050,.0040,'gold',36,w=W,o=o,M=rotx(math.pi/2)));P.append(ring3(.050,.0040,'gold',36,w=W,o=o,M=roty(math.pi/2)))
    P.append(lathe([(.012,-.05),(.030,-.030),(.016,-.012),(.034,.010),(.012,.036)],'gold',22,o=(0,yt,0),w=W));P+=grip(.26,.0170,'leather','gold',pommel=None)
    for s_ in(1,-1):P.append(ring3(.022,.0032,'gold',22,w=W,o=(s_*.040,yt-.010,0)))
    ND['weapon']=wnode('R',True);return P,M,ND
