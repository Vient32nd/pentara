from sculpt import *
from tattoo import *
SEX='M';LIGHT=('#ffe8d8','#ff5a1a','#8a4aff');META=dict(c1='#ff6a1a',c2='#ff2a3a',hh=2.02);BODY=dict(uni=1.12,shoulder=1.74,armT=1.66,armL=1.08,chestx=1.42,waistx=1.04,legT=1.10,curlR=40,curlL=40)
def furtex(out,N=1024,c0='#0c0a10',c1='#241c28',c2='#4a3a44',seed=4):
    """lông ngắn: sợi dọc nhiều lớp, sáng dần ở ngọn"""
    r=np.random.default_rng(seed);A0,A1,A2=hexf(c0),hexf(c1),hexf(c2);a=np.zeros((N,N),np.float32)
    for sx,sy_,k in((1.0,14,1.),(1.8,26,.9),(3.6,40,.7)):n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy_);a+=n/n.std()*k
    a=a/a.std();L=cv2.resize(r.normal(size=(9,9)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC);t=np.clip(.42+.20*a+.10*L,0,1)[...,None];im=np.where(t<.5,A0+(A1-A0)*t*2,A1+(A2-A1)*(t*2-1));cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def wolff(x,y,z):
    """đầu sói nhìn về +z, gốc ở giữa hộp sọ"""
    a=abs(x);yb=y-(a-.036)*.52;s=E_(x,y,z,(0,.024,-.018),(.074,.064,.094));s=smin(s,E_(a,yb,z,(.038,.0445,.060),(.030,.0130,.036)),.012);s=smin(s,E_(a,y,z,(.056,-.004,.018),(.040,.046,.056)),.026);s=smin(s,E_(x,y,z,(0,.012,.095),(.040,.036,.075)),.026);s=smin(s,E_(x,y,z,(0,.002,.158),(.031,.026,.050)),.022);s=smin(s,E_(a,y,z,(.020,-.016,.150),(.016,.018,.044)),.012)
    s=smin(s,E_(x,y,z,(0,.030,.120),(.016,.012,.060)),.016);s=smax(s,-E_(a,yb,z,(.041,.0225,.084),(.021,.0110,.022)),.005);s=smax(s,-E_(x,y,z,(0,.058,.062),(.010,.020,.030)),.012);s=smax(s,-E_(a,y,z,(.022,.030,.150),(.006,.004,.030)),.006);s=smax(s,-E_(x,y,z,(0,-.045,.120),(.028,.017,.092)),.006)
    for i in range(3):s=smax(s,-E_(a,y,z,(.026,.020+.0*i,.108+.018*i),(.012,.0030,.006)),.004)
    return s
def wjaw(x,y,z):
    a=abs(x);s=Cp(a,y,z,(.052,-.020,.0),(.034,-.040,.070),.017,.013);s=smin(s,Cp(a,y,z,(.034,-.040,.070),(.012,-.046,.150),.013,.0125),.012);s=smin(s,E_(x,y,z,(0,-.047,.152),(.020,.013,.022)),.010);s=smin(s,E_(x,y,z,(0,-.046,.080),(.026,.010,.070)),.014);return smax(s,-E_(x,y,z,(0,-.026,.100),(.017,.016,.066)),.006)
def wolf(W,M,o,s=1.,jaw=.34,fur=1.,horn=False,seed=1,eye='eyew'):
    """đầu sói hoàn chỉnh: sọ, hàm há, răng, tai, mắt, mũi, lưỡi, bờm má"""
    r=np.random.default_rng(seed);P=[sculpt(wolff,(-.115,-.075,-.13),(.115,.125,.225),.0052,'fur2',W,uvs=2.4,tone=lambda v:.62+.55*smooth(-.05,.09,v[:,1])-.42*smooth(.030,.012,np.hypot((abs(v[:,0])-.041)*1.,(v[:,1]-.026)*1.5))*(v[:,2]>.05)-.30*smooth(-.012,-.032,v[:,1]))];J_=[sculpt(wjaw,(-.085,-.075,-.03),(.085,.02,.19),.0052,'fur2',W,uvs=2.4,tone=.72)]
    P.append(sculpt(lambda x,y,z:smin(E_(x,y,z,(0,.008,.206),(.0185,.0140,.0130)),E_(abs(x),y,z,(.011,.004,.202),(.010,.010,.012)),.006),(-.035,-.015,.18),(.035,.035,.23),.0038,'nose',W))
    for k in(1,-1):
        P.append(ball((k*.0405,.0240,.0740),.0112,eye,W,16));P.append(spike([(k*.0400,.0345,.0845),(k*.0405,.0240,.0862),(k*.0400,.0135,.0838)],.0019,.0010,'slit',n=7,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.5,1],[0,1,0])))
        # răng trên và dưới
        for z,x,L,wd in((.186,.0085,.013,.0040),(.176,.0190,.040,.0078),(.150,.0240,.015,.0055),(.132,.0258,.018,.0062),(.112,.0275,.020,.0068),(.092,.0295,.017,.0064)):P.append(spike([(k*x,-.014,z),(k*(x+.001),-.014-L*.6,z+.003),(k*(x-.001),-.014-L,z-.001)],wd,wd*.8,'ivory',n=8,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.9,1,0])))
        for z,x,L,wd in((.166,.0070,.011,.0036),(.160,.0155,.032,.0068),(.132,.0185,.014,.0052),(.112,.0215,.016,.0056),(.090,.0255,.015,.0056)):J_.append(spike([(k*x,-.036,z),(k*(x+.002),-.036+L*.6,z+.002),(k*(x+.001),-.036+L,z-.002)],wd,wd*.8,'ivory',n=8,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.9,1,0])))
        # tai
        E=cr([(k*.048,.070,-.030),(k*.066,.118,-.036),(k*.074,.168,-.050),(k*.066,.222,-.074)],14);P.append(spike(E,.034,.012,'fur2',edge='fur2',n=14,ref=nrm(A(k*.35,0,1)),w=W,prof=lambda t:np.interp(t,[0,.25,.6,1],[.86,1.,.68,0])));P.append(spike(E[1:-2]+A(-k*.001,-.002,.0085),.020,.004,'inner',n=12,ref=nrm(A(k*.35,0,1)),w=W,prof=lambda t:np.interp(t,[0,.25,.6,1],[.6,1.,.66,0])))
        if horn:P.append(spike(cr([(k*.030,.086,.010),(k*.054,.150,-.004),(k*.060,.215,-.052),(k*.040,.268,-.112)],20),.0170,.0150,'horn',edge='horn',n=20,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,1],[.95,1,0])))
        P.append(tube(cr([(k*.020,.052,.105),(k*.030,.030,.118),(k*.022,.022,.136),(k*.031,.004,.150)],14),.0017,'lava',raw_=True,k=5,w=W,taper=lambda t:np.interp(t,[0,.4,1],[.3,1,.2])))
    for i in range(9):
        z=.050-.016*i;p=A(.006*math.sin(i*2.),.082-.0016*i*(i>3),z);d=nrm(A(.12*math.sin(i*2.6),.62,-.80));l=.050+.006*i;P.append(spike(cr([p-d*.02,p+d*l*.5+A(0,.006,0),p+d*l],8),.0165,.0065,'mane',n=8,ref=A(0,1,0),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
    J_.append(plate(lambda u,v:np.stack([(u*2-1)*.013*(1-.35*v**3),-.030+.010*np.sin(v*2.4)+.004*abs(u*2-1)-.026*smooth(.75,1,v),.050+.130*v+.018*smooth(.7,1,v)],-1),'tongue','tongue',tw=0,th=.005,nu=6,nv=14,out=A(0,1,0),back=True,backmat='tongue',w=W,name='tongue'))
    xf(J_,rotx(jaw),A(0,-.004,.006)-rotx(jaw)@A(0,-.004,.006)*1.);P+=J_
    for q in P:z=q.v[:,2];q.v[:,2]=np.where(z>.06,.06+(z-.06)*1.20,z);q.v[:,0]*=1-.07*smooth(.02,.16,z)
    # bờm: má, gáy, cổ
    for ring,(z0,R0,L,n) in enumerate(((-.010,.078,.070,16),(-.045,.086,.095,17),(-.080,.088,.120,18),(-.105,.078,.150,18))):
        for i in range(int(n*fur)):
            a=i/n*2*math.pi+ring*.2;up=math.cos(a);p=A(math.sin(a)*R0*(1.0),.022+up*R0*.98,z0);d=nrm(A(math.sin(a)*.62,up*.62+(.25 if up>.3 else -.10),-.80));l=L*r.uniform(.8,1.25)*(1.+.35*max(0,up));C=cr([p-d*.02,p+d*l*.35+A(math.sin(a),up,0)*.014,p+d*l*.75+A(math.sin(a),up,0)*.012,p+d*l],10);P.append(spike(C,.0190,.0075,'mane',n=10,ref=A(math.sin(a),up,0),w=W,prof=lambda t:np.interp(t,[0,.25,.6,1],[.55,1.,.70,0]),sway=.12))
    for k in(1,-1):
        for i in range(6):q=i/5;p=A(k*(.070-.006*q),lerp(.030,-.052,q),lerp(.0,.030,q));d=nrm(A(k*.55,-.35-.4*q,-.62));l=lerp(.075,.050,q);P.append(spike(cr([p-d*.015,p+d*l*.4+A(k*.010,0,0),p+d*l],8),.0165,.006,'mane',n=8,ref=A(k,0,.3),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
    return xf(P,np.asarray(M)*s,o)
def cracks(fn,n,L,seed,mat='lava',r0=.0040,w='body',sp=(9.,.030)):
    """vết nứt dung nham chạy trên da: đi ngẫu nhiên theo hai toạ độ của mặt"""
    r=np.random.default_rng(seed);P=[]
    for a,y in n:
        C=[(a,y)];d=r.uniform(-.8,.8)
        for i in range(L):d+=r.uniform(-.9,.9);d=np.clip(d,-1.3,1.3);C.append((C[-1][0]+math.sin(d)*sp[0],C[-1][1]-abs(math.cos(d))*sp[1]))
        Q_=np.array([fn(np.array([q[0]]),np.array([q[1]]),.0016)[0] for q in C]);P.append(tube(Q_,r0,mat,raw_=True,k=5,flat=.6,taper=lambda t:np.interp(t,[0,.3,1],[.5,1,.15]),w=w))
        j=len(C)//2;C2=[C[j]]
        for i in range(max(2,L//2)):C2.append((C2[-1][0]+(1 if d<0 else -1)*sp[0]*r.uniform(.5,1.1),C2[-1][1]-sp[1]*r.uniform(.2,.9)))
        Q_=np.array([fn(np.array([q[0]]),np.array([q[1]]),.0014)[0] for q in C2]);P.append(tube(Q_,r0*.7,mat,raw_=True,k=5,flat=.6,taper=lambda t:np.interp(t,[0,.3,1],[.9,.8,.12]),w=w))
    return P
def spikecollar(o,M,r,W,n=10,mat='iron',h=.036,L=.040):
    P=[lathe([(r-.004,-h/2),(r+.007,-h/2+.004),(r+.010,0),(r+.007,h/2-.004),(r-.004,h/2)],mat,34,w=W,trimrows=(0,3))]
    for y in(-h/2,h/2):P.append(ring3(r+.004,.0044,'gold',36,w=W,o=(0,y,0),M=rotx(math.pi/2)))
    for i in range(n):a=i/n*2*math.pi+.2;d=A(math.sin(a),0,math.cos(a));P.append(spike([d*(r+.006),d*(r+L*.6),d*(r+L+.006)],.0115,.0110,'gold' if 0 else 'steel',n=8,ref=A(0,1,0),w=W,prof=lambda t:np.interp(t,[0,.15,1],[1,.9,0])))
    P.append(ring3(.022,.0056,'steel',22,w=W,o=(0,-h*.80,r+.014)));return xf(P,M,o)
def build(b,D):
    f=Face(b,eyeh=.7);Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={};P=[];M={}
    mats(M,b,D,'#2a2230',main='#2a1c22',mainm=.95,mainr=.34,coat=.4,gold='#c8923a',goldr=.26,suit='#1a1418',cloth='#5a0e14',lining='#a83a14',cape='#1c0e12',gem='#ff5a1a',glow='#ff8a2a',boot='#1c1418',glove='#1a1418',leather='#2c1a12',iron=dict(c='#3a3438',metal=.95,rough=.34,noise=.08),ivory=dict(c='#f4e8d0',rough=.25,coat=.6),nose=dict(c='#0a0709',rough=.18,coat=1.),tongue=dict(c='#c02a34',rough=.25,coat=.7),inner=dict(c='#5a2430',rough=.7,sheen=.3),eyew=dict(c='#ffd070',rough=.2,emit=4.2,ec='#ff8a1a'),slit=dict(c='#1a0402',rough=.4),lava=dict(c='#ffb45a',rough=.3,emit=3.6,ec='#ff5a10'),horn=dict(c='#1c1214',metal=.4,rough=.3,coat=.6),claw_=dict(c='#e8d8bc',rough=.22,coat=.8))
    M['bodyskin']=pmat('bodyskin','#ffffff',0,.62,tex=furtex(D+'/fur.png'),sheen=.35);M['fur2']=pmat('fur2','#ffffff',0,.58,tex=furtex(D+'/fur2.png',c0='#0e0b11',c1='#2a2029',c2='#5a4650',seed=9),sheen=.35);h=Hair(b,f);M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#0c090e','#241820','#c2461a',streak=.26),rough=.5,spec=.3);M['mane']=pmat('mane','#ffffff',0,.62,tex=D+'/hair.png',sheen=.25)
    # ---- thân: bỏ cẳng chân người, thay bằng chân sau của thú
    p=under(b,glove=False,extra=lambda y,x,z,k:'bodyskin');c=p.v[p.t].mean(1);kp=(c[:,1]>J['knL'][1]-.02)&(c[:,1]<Lv['neck']+.02);p.t=p.t[kp];p.m=np.asarray(p.m)[kp];p.uv=tri(p.uv*np.array([5.,2.2]));P.append(muscles(p,b,1.5,2))
    for S in 'LR':
        k=1 if S=='L' else -1;K,F_=J['kn'+S],J['fo'+S];x0=K[0]+k*.012;ky=K[1];hk=A(x0+k*.010,.335,-.175);fb=A(x0+k*.012,.075,-.030)
        def lg(x,y,z,ky=ky,x0=x0,hk=hk,fb=fb):
            s=Cp(x,y,z,(x0,ky+.02,.012),(x0,ky-.055,.018),.086,.080);s=smin(s,Cp(x,y,z,(x0,ky-.05,.016),hk+A(0,.02,.01),.072,.043),.030);s=smin(s,E_(x,y,z,(x0,ky-.10,-.040),(.056,.105,.062)),.030);s=smin(s,E_(x,y,z,hk,(.040,.046,.044)),.020);return smin(s,Cp(x,y,z,hk+A(0,-.01,0),fb+A(0,.02,.0),.037,.043),.022)
        def lw(v,S=S,ky=ky):W=np.zeros((len(v),len(JN)));a=smooth(ky+.05,ky-.05,v[:,1]);W[:,JN.index('th'+S)]=1-a;W[:,JN.index('kn'+S)]=a;return W
        P.append(sculpt(lg,(x0-.12,.03,-.25),(x0+.12,ky+.12,.12),.0085,'fur2',lw,uvs=2.2,tone=lambda v:.66+.40*smooth(.05,.60,v[:,1])))
        # bàn chân ba ngón, móng cong
        def pw(x,y,z):
            s=E_(x,y,z,(0,.052,.000),(.052,.044,.066))
            for q in(-.036,0,.036):s=smin(s,E_(x,y,z,(q*1.15,.034,.078+.010*(q==0)),(.021,.027,.044)),.014)
            return smax(s,.006-y,.006)
        P.append(sculpt(pw,(-.08,.0,-.08),(.08,.11,.15),.0062,'fur2','fo'+S,A(fb[0],0,fb[2]+.020),roty(k*.10),uvs=2.2,tone=.8))
        for q in(-.036,0,.036):o=A(fb[0],0,fb[2]+.020)+roty(k*.10)@A(q*1.2,.034,.112+.010*(q==0));P.append(spike([o,o+A(0,.006,.030),o+A(0,-.012,.056),o+A(0,-.032,.066)],.0115,.0110,'claw_',n=9,ref=A(1,0,0),w='fo'+S,prof=lambda t:np.interp(t,[0,.3,1],[.9,1,0])))
        o=hk+A(0,-.02,-.038);P.append(spike([o,o+A(0,-.020,-.026),o+A(0,-.052,-.032)],.0095,.0090,'claw_',n=8,ref=A(1,0,0),w='kn'+S,prof=lambda t:np.interp(t,[0,.3,1],[.9,1,0])))
        r=np.random.default_rng(5+(k>0))
        for i in range(30):
            y=r.uniform(.40,ky+.16);a=r.uniform(120,240)*D2;q=A(x0+math.sin(a)*.062,y,math.cos(a)*.062-.055*smooth(ky,.34,y));d=nrm(A(math.sin(a)*.5,-.62,math.cos(a)*.6));l=r.uniform(.06,.11);P.append(spike(cr([q-d*.02,q+d*l*.4+A(math.sin(a),0,math.cos(a))*.010,q+d*l],7),.0155,.006,'mane',n=7,ref=A(math.sin(a),0,math.cos(a)),w=lw,prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
        # tay: lông cẳng tay, móng vuốt, giáp cổ tay sắt gai
        U=b.limbs['ua'+S];Fa=b.limbs['fa'+S]
        for L_,n,t0,t1,lk in((U,34,.0,.92,1.),(Fa,40,.05,.74,1.1)):
            for i in range(n):
                t=r.uniform(t0,t1);a=r.uniform(70,250);q=L_(np.array([a]),np.array([t]),-.004)[0];c_=L_.a+L_.d*t;o=nrm(q-c_);d=nrm(L_.x*.80+o*.60);l=r.uniform(.055,.105)*lk;P.append(spike(cr([q-d*.02,q+d*l*.45+o*.010,q+d*l],7),.0150,.0055,'mane',n=7,ref=o,w=('sh' if L_ is U else 'el')+S,prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
        n0=len(P);a_=arm(b,S,mat='metal',cuff=True,elbow=False,claw=.040,spk=3,sp=.060,gemm='gem',flare=.020,rere=False,glove='glove',fil=False);P+=a_
        P+=cuffs(b,S,'ua',((.62,.06),),'iron','gold',.012,gemm=None)
        P+=cracks(lambda a,y,o,U=U:U(a,y,o),[(20,.18),(-30,.30),(60,.40)],7,11+(k>0),w='sh'+S,sp=(11.,.055),r0=.0036)
    # ---- giáp vai sắt gai
    for S in 'LR':
        q,Sh=pauldron(b,[dict(r=(.128,.106,.122),el0=.44,el1=1.04,az=78,pt=.18,flare=.04,nv=7,mat='iron'),dict(r=(.122,.118,.130),el0=-.02,el1=.66,az=92,pt=.28,flare=.09,up=.030,nv=10,tw=.009)],side=S,tilt=12,off=(.004,.006,0));P+=q;w={'chest':.4,'sh'+S:.6}
        for az,L in((-46,.085),(-16,.120),(16,.135),(46,.105)):p=Sh(np.array([az*1.]),np.array([.40]),(.122,.118,.130))[0]+Sh.Y*.006;d=nrm(Sh.X*.8+Sh.Y*.75+Sh.Z*math.sin(az*D2)*.7);P.append(spike([p-d*.012,p+d*L*.5,p+d*L+A(0,L*.10,0)],.0165,.0150,'steel',edge='steel',n=9,ref=Sh.Z,w=w,prof=lambda t:np.interp(t,[0,.2,1],[1,.86,0])))
    # ---- vết nứt dung nham trên ngực, bụng, lưng
    P+=cracks(T,[(8,sy+.02),(-14,cy+.09),(34,cy+.10),(-46,cy+.05),(22,cy-.06),(-8,wy+.05),(58,wy+.02),(-62,wy+.06),(150,sy),(200,cy+.05),(172,wy+.06)],9,21,w='body',sp=(8.5,.028),r0=.0042)
    # ---- đai da chéo ngực và xích
    for s_ in(1,-1):C=np.array([T(np.array([a]),np.array([y]),.012)[0] for a,y in zip(np.linspace(s_*70,-s_*62,26),np.linspace(sy+.020,wy+.010,26))]);P.append(tube(C,.0230,'leather',raw_=True,k=9,flat=.34,w='body'));P.append(tube(C+A(0,0,.004),.0032,'gold',raw_=True,k=5,w='body'))
    c=T(np.array([0.]),np.array([(sy+wy)/2+.016]),.030)[0];P.append(ring3(.046,.0110,'steel',40,w='chest',o=c));P+=gem(c+A(0,0,.004),A(0,.05,1),A(0,1,0),.030,.034,'gem','gold','oval',w='chest')
    # ---- đai hông, khố rách
    y=hy+.036;P+=belt(b,'leather','gold',gemm=None,h=.066,y=y,off=.020);P+=skull(T(np.array([0.]),np.array([y]),.026)[0],.46,'ivory','eyew','hips',tooth='ivory',res=.0062)
    for i,(a0,a1,y1,o,sd) in enumerate(((-32,32,.52,.030,3),(134,226,.50,.026,5),(-104,-50,.70,.028,7),(50,104,.70,.028,9))):P+=tatter(b,a0,a1,y-.020,y1,mat='cloth' if i<2 else 'cape',lin='lining',trim='gold',seed=sd,off=o,flare=.22,nu=30,nf=2.2,full=1.4,wid=1.12,amp=.018,tip=.20,back=.10 if a0>100 else 0,tw=.0035)
    for s_ in(1,-1):P+=chainon(np.array([T(np.array([s_*lerp(16,96,t)]),np.array([y-.030-.085*math.sin(t*math.pi)]),.060)[0] for t in np.linspace(0,1,14)]),.036,.0058,.024,'iron',w='hips')
    # ---- ba cổ và ba đầu
    nk=lambda a,b_,r1,r2:(lambda x,y,z:Cp(x,y,z,a,b_,r1,r2))
    base=A(0,sy+.020,-.030);HC=H+A(0,.050,.070);P.append(sculpt(lambda x,y,z:smin(Cp(x,y,z,base,HC+A(0,-.02,-.075),.112,.078),E_(x,y,z,(0,sy+.0,-.02),(.17,.075,.10)),.05),(-.20,sy-.10,-.18),(.20,HC[1]+.10,.12),.0095,'fur2',{'neck':.55,'chest':.45},uvs=2.2,tone=.85));P+=wolf('head',rotx(.10),HC,1.20,.36,1.,True,1)
    d=nrm(HC-base);P+=spikecollar(base+(HC-base)*.50+A(0,0,-.030),np.stack([A(1,0,0),nrm(d*A(1,1,.8)),np.cross(A(1,0,0),nrm(d*A(1,1,.8)))],1),.122,'neck',12,h=.046,L=.052)
    for i,S in enumerate('LR'):
        k=1 if S=='L' else -1;W='@hd'+str(i+1);B0=A(k*.100,sy+.030,-.030);E0=H+A(k*.285,.010,.055);P.append(sculpt(lambda x,y,z,B0=B0,E0=E0,k=k:smin(Cp(x,y,z,B0,(B0+E0)/2+A(k*.030,-.012,-.030),.096,.080),Cp(x,y,z,(B0+E0)/2+A(k*.030,-.012,-.030),E0+A(-k*.030,-.010,-.070),.080,.068),.03),(min(B0[0],E0[0])-.14,sy-.09,-.20),(max(B0[0],E0[0])+.14,E0[1]+.10,.12),.0095,'fur2',W,uvs=2.2,tone=.82));P+=wolf(W,roty(k*.46)@rotz(-k*.14)@rotx(.12),E0,1.06,(.52,.28)[i],.9,False,3+i)
        mid=(B0+E0)/2+A(k*.026,-.004,-.034);d=nrm(E0-B0);x_=nrm(np.cross(d,A(0,0,1)));P+=spikecollar(mid,np.stack([-x_ if x_@A(1,0,0)<0 else x_,d,np.cross(-x_ if x_@A(1,0,0)<0 else x_,d)],1),.105,W,11,h=.042,L=.046);ND['hd'+str(i+1)]=dict(parent='chest',pivot=B0.tolist(),anim='head',side=k,i=i+1)
        C=cr([mid+A(k*.03,-.05,.10),mid+A(k*.05,-.13,.14),mid+A(k*.03,-.21,.12)],8);P+=chainon(C,.034,.0056,.022,'iron',w=W)
    # ---- bờm lưng cháy đỏ ở ngọn, đuôi
    r=h.rg
    for i in range(64):
        a=r.uniform(112,248);y=lerp(sy+.075,wy+.02,r.random()**1.2);q=T(np.array([a]),np.array([y]),-.006)[0];o=nrm(A(math.sin(a*D2),0,math.cos(a*D2)));d=nrm(o*.72+A(0,-.55+.6*(y-cy),0));l=r.uniform(.11,.20)*(1+.4*(y>cy));P.append(spike(cr([q-d*.02,q+d*l*.40+A(0,.020,0),q+d*l*.75+A(0,.010,0),q+d*l],9),.0210,.0080,'mane',n=9,ref=o,w='chest' if y>cy-.05 else 'spine',prof=lambda t:np.interp(t,[0,.3,.6,1],[.6,1,.7,0]),sway=.10))
    for i in range(34):
        a=r.uniform(-80,80);y=sy+.040+.030*r.random()-.0004*abs(a);q=T(np.array([a]),np.array([y]),-.004)[0];o=nrm(A(math.sin(a*D2),0,math.cos(a*D2)));d=nrm(o*.60+A(0,-.70,0));l=r.uniform(.08,.14);P.append(spike(cr([q-d*.02,q+d*l*.45+o*.016,q+d*l],8),.0190,.0070,'mane',n=8,ref=o,w='chest',prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
    W='@tail0';o0=A(0,hy+.030,float(T(np.array([180.]),np.array([hy+.03]),0)[0][2])+.010);C=cr([o0,o0+A(0,.02,-.12),o0+A(.02,-.10,-.26),o0+A(.05,-.30,-.32),o0+A(.09,-.46,-.24)],30);P.append(tube(C,.034,'fur2',raw_=True,k=12,taper=lambda t:np.interp(t,[0,.3,.7,1],[.9,1.1,.9,.2]),w=W))
    for i in range(86):
        t=r.uniform(.08,.98);j=int(t*29);p=C[j];tg=nrm(C[min(29,j+1)]-C[max(0,j-1)]);a=r.uniform(0,2*math.pi);n1=nrm(np.cross(tg,A(1,0,0)));n2=np.cross(tg,n1);o=n1*math.cos(a)+n2*math.sin(a);d=nrm(tg*.70+o*.72);l=r.uniform(.09,.15)*np.interp(t,[0,.5,1],[.8,1.2,1.1]);P.append(spike(cr([p+o*.020,p+o*.034+d*l*.45,p+o*.020+d*l],7),.0190,.0075,'mane',n=7,ref=o,w=W,prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
    ND['tail0']=dict(parent='hips',pivot=o0.tolist(),anim='tail',i=0);return P,M,ND
