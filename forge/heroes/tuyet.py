from common import *
SEX='F';LIGHT=('#f4faff','#6ab8ff','#c8e4ff');META=dict(c1='#7fc8ff',c2='#e0f2ff');BODY=dict(uni=1.03)
def build(b,D):
    f=Face(b,eyeh=.84,browang=.06,tilt=.0062,smile=.05);SK='#f3e2de';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris='#4ab0f0',iris2='#e8fbff',brow='#9ab4d0',line='#142034',emit=.9,lips='#c86a86',shad=.5,shadow='#6a9ad8',blush=.26,contour=.38,lipk=.66,warm=[.74,.56,.66])
    mats(M,b,D,SK,main='#bfe0f8',mainm=.85,mainr=.20,coat=.6,gold='#dfeaf6',goldr=.16,suit='#e8f2fc',cloth='#8cc4f0',lining='#dff0ff',cape='#a8d4f6',gem='#3aa8ff',glow='#a8ecff',boot='#d4e6f6',glove='#f3e2de',leather='#8ab0d8',silk=dict(c='#eef7ff',rough=.36,sheen=.5,coat=.1),ice=dict(c='#a6dcff',rough=.06,emit=.35,ec='#5ab8ff',coat=1))
    def aodai(out,N=1024):
        r=np.random.default_rng(4);v=np.linspace(0,1,N)[:,None,None];im=np.repeat(hexf('#6fb2ec')*(1-v)+hexf('#f2f9ff')*v,N,1);G=np.zeros((N,N),np.float32)
        def flake(x,y,s,a0):
            for i in range(6):
                a=a0+i*math.pi/3;e=(int(x+math.cos(a)*s),int(y+math.sin(a)*s));cv2.line(G,(int(x),int(y)),e,1.,max(1,int(s/14)),cv2.LINE_AA)
                for t in(.45,.7):
                    for q in(.7,-.7):p=(x+math.cos(a)*s*t,y+math.sin(a)*s*t);cv2.line(G,(int(p[0]),int(p[1])),(int(p[0]+math.cos(a+q)*s*.28),int(p[1]+math.sin(a+q)*s*.28)),1.,max(1,int(s/18)),cv2.LINE_AA)
        for i in range(46):y=(1-r.random()**1.7)*N;flake(r.uniform(0,N),N-y if 0 else N*(r.random()**2.0)*.75,r.uniform(12,54),r.uniform(0,1))
        im=im+(1-im)*(cv2.GaussianBlur(G,(0,0),.6)*.85)[...,None];cv2.imwrite(out,(np.clip(im,0,1)[:,:,::-1]*255).astype(np.uint8));return out
    M['aodai']=pmat('aodai','#ffffff',0,.38,tex=aodai(D+'/cloth.png'),sheen=.4,coat=.15)
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#7fa8d8','#d4e8fb','#ffffff',streak=.2));bk=lambda p,t:A(0,0,-.30*(1-t)**2)
    P.append(nothigh(bodyparts(b,lambda y,x,z,k:'bodyskin' if (k in('neck','head') or y>Lv['neck']-.004) and x<.12 or k[:2]=='ha' else 'silk',cuts=[lambda v:np.minimum(v[:,1]-(Lv['neck']-.004),.12-abs(v[:,0]))]),b))
    # ---- thân áo dài ôm + cổ cao
    g=T.patch([(0,Lv['neck']-.0),(60,Lv['sh']+.02),(120,Lv['sh']+.02),(180,Lv['neck']+.0),(240,Lv['sh']+.02),(300,Lv['sh']+.02),(359.9,Lv['neck']-.0)],[(0,Lv['hip']+.02),(90,Lv['hip']+.02),(180,Lv['hip']+.02),(270,Lv['hip']+.02),(359.9,Lv['hip']+.02)],off=.0055);P.append(plate(g,'aodai','aodai',tw=0,th=.002,nu=60,nv=26,out='y',w='body',uvs=(1,1),name='pec'))
    g=lambda u,v:T((u-.5)*350,Lv['neck']+.002+.044*(1-v)-.016*np.cos((u-.5)*350*D2),.0055+.004*(1-v));P.append(plate(g,'aodai','gold',tw=.004,ht=.0016,nu=34,nv=5,sides='tlr',out='y',back=True,backmat='silk',w={'neck':.55,'chest':.45}));P+=gem(T(np.array([0.]),np.array([Lv['neck']-.004]),.014)[0],A(0,.15,1),A(0,1,0),.0105,.0145,'gem','gold','drop',w='chest')
    # tà vạt chéo với khuy bạc
    X=T(np.linspace(0,64,14),Lv['neck']-.012-.075*smooth(0,1,np.linspace(0,1,14))*1.0,.0082);P.append(tube(X,.0020,'gold',raw_=True,k=5,w='body'))
    for t in(.25,.5,.75,.98):i=int(t*13);P+=gem(X[i],X[i]*[1,0,1],A(0,1,0),.0052,.0052,'gem','gold','oval',claws=0,w='body')
    # nịt eo bạc
    q,yb,U=bodice(b,'metal','gold',mid='ice2',top=.0,vneck=0.,fil=True,back=False,gemm=None);M['ice2']=pmat('ice2','#6fb4ec',.6,.24,coat=.5);P+=[p for p in q if p.name!='cup' and not(p.name=='' and p.v[:,1].mean()>U+.01)]
    P+=gem(T(np.array([0.]),np.array([U-.010]),.018)[0],A(0,.05,1),A(0,1,0),.016,.022,'gem','gold','rhomb',w='chest')
    for s_ in(1,-1):
        for i,(an,L) in enumerate(((28,.075),(4,.062),(52,.055),(-22,.045))):
            c=T(np.array([0.]),np.array([U-.010]),.018)[0];d=A(s_*math.cos(an*D2),math.sin(an*D2),0);pts=[c+d*.020]+[(lambda e:A(e[0],e[1],T(np.array([math.degrees(math.atan2(e[0],.09))]),np.array([e[1]]),.0155)[0][2]))(c+d*L*t) for t in(.55,1.)];P.append(spike(pts,.0062,.004,'gold',n=9,ref=A(0,0,1),w='chest'))
    for S in 'LR':
        k=1 if S=='L' else -1;q,Sh=pauldron(b,[dict(r=(.096,.082,.088),el0=.42,el1=.96,az=76,pt=.20,flare=.05,nv=6,mat='ice2'),dict(r=(.092,.092,.098),el0=.0,el1=.62,az=84,pt=.24,flare=.06,up=.02,nv=9,fil=baroque(.5,.56,.32,asp=1.8),fr=.0019)],side=S,tilt=16,off=(.0,.008,0));P+=q;w={'chest':.5,'sh'+S:.5};r=np.random.default_rng(3)
        for i,(az,e,L,wd) in enumerate(((-44,.42,.13,.015),(-20,.30,.21,.021),(4,.36,.27,.024),(26,.32,.18,.019),(48,.44,.11,.014),(-8,.55,.12,.014),(18,.58,.10,.012))):
            p=Sh(np.array([az*1.]),np.array([e]),(.092,.092,.098))[0];d=nrm(Sh.X*(.45+.5*e)+Sh.Y*(1.0-.3*e)+Sh.Z*math.sin(az*D2)*.8);P.append(spike([p-d*.02,p+d*L*.6,p+d*L],wd,wd*.86,'ice',n=5,ref=nrm(np.cross(d,Sh.Z)+Sh.Z*.4),prof=lambda t:np.interp(t,[0,.62,1],[.72,1,0]),w=w))
        P+=bagsleeve(b,S,t0=.02,L=.255,D=.33,wd=.056,mat='aodai',lin='lining',seed=2,pw=1.6)[0];P+=cuffs(b,S,'fa',((.93,.05),),'metal','gold',.005,gemm='gem');P+=cuffs(b,S,'ua',((.70,.05),),'metal','gold',.006)
        P+=leg(b,S,mat='metal',gemm=None,kspike=0,knee=False,heel=.058,point=1.,thigh=False,flare=.006,shin=(.42,.90),fil=False)
    y=Lv['hip']+.045;P+=belt(b,'metal','gold',gemm='gem',size=(.022,.022),shape='rhomb',h=.022,y=y,tilt=.014)
    # ---- hai tà trước sau + lớp voan hai bên
    P+=panel(b,-44,44,y-.004,.10,wid=1.06,tip=.10,flare=.15,nf=1.5,amp=.010,seed=3,off=.012,nu=26,nv=34,mat='aodai',lin='lining',tw=.009,shape='round',fil=None)
    P+=panel(b,132,228,y-.004,.07,wid=1.15,tip=.12,flare=.22,back=.14,nf=2,amp=.014,seed=6,off=.012,nu=28,nv=34,mat='aodai',lin='lining',tw=.009,shape='round')
    for s_ in(1,-1):P+=panel(b,min(s_*40,s_*136),max(s_*40,s_*136),y,.16,wid=1.12,tip=.22,flare=.34,back=.06,nf=2.6,amp=.017,seed=5,off=.016,nu=26,mat='cape',lin='silk',shape='slant',side=s_)
    # khăn voan băng sau lưng
    for s_ in(1,-1):
        g=lambda u,v,s_=s_:np.stack([s_*(.055+.05*u+.30*v**1.2+.05*np.sin(v*5+u)),Lv['sh']+.02-.20*v-.78*v**1.7+.04*np.sin(u*math.pi),-.105-.12*np.sin(v*2.2)-.16*v+.018*np.sin(u*8+v*6)*v],-1);P.append(plate(g,'cape','gold',tw=.006,ht=.0014,th=.002,nu=12,nv=34,sides='lrb',out=A(s_*.3,.2,-1),back=True,backmat='silk',w='chest',sway=lambda u,v:v**1.2*1.6))
    h.obstacle([q for q in P if q.name in('pec','pauldron','pauld1')]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.98,w=.0190,grav=.52,d0=lambda az,r:A(math.sin(az*D2)*.9,.70-.3*r,-.55),wave=.006,wf=1.,boff=.035)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(86,40,.92),(96,32,.94),(108,18,.92),(120,4,.90),(134,-8,.86),(150,-14,.86),(168,-18,.86),(100,48,1.),(116,36,1.),(134,22,1.),(154,10,.98),(174,4,.96)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.35,-.3,-.5)),L,n=28,grav=.62,style=bk,off=.009+.006*(j>6),boff=.035,stiff=.5,wave=.006,wf=1.,ph=j*1.3,stick=1.1,sl=.3);HH+=h.clump(h.push(C,.012),.0205,2)
        for az,el,L,w in((56,52,.48,.015),(68,48,.62,.016),(80,42,.56,.014)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.016,-.02,.012),H+A(s_*.088,.03,.034),H+A(s_*.092,-.07,.052),H+A(s_*.086,-.18,.108),H+A(s_*.090,-.30,.122),H+A(s_*.084,-L,.124)],30);HH+=h.clump(h.push(C,.012),w,2)
    P+=HH+bangs(h,f,fringe(.080,.0135,9))
    P+=crown(b,f,n=11,h=.095,y=.142,a=92,r=.100,front=1.5,tilt=-12,kind='ice',mat='ice',band=.014)
    # ---- quạt băng
    W='@weapon'
    for i in range(9):a=(i-4)*13.5;R=Rm(0,0,a);d=R@A(0,1,0);P.append(spike([d*.03,d*.14,d*.265],.0052,.003,'gold',n=5,ref=A(0,0,1),prof=lambda t:.8+0*t,w=W));P.append(spike([d*.235,d*.30,d*(.37 if i%2==0 else .335)],.018,.007,'ice',n=6,ref=A(0,0,1),prof=lambda t:np.interp(t,[0,.4,1],[.6,1,0]),w=W))
    g=lambda u,v:np.stack([np.sin((u-.5)*112*D2)*(.10+.17*v),np.cos((u-.5)*112*D2)*(.10+.17*v),.004*np.sin(u*16*math.pi)],-1);P.append(plate(g,'aodai','gold',tw=.005,ht=.0014,th=.002,nu=66,nv=6,out=A(0,0,1),back=True,backmat='silk',w=W));P.append(lathe([(0,-.008),(.011,-.007),(.011,.007),(0,.008)],'gold',16,M=rotx(math.pi/2),w=W))
    for i in range(5):
        for (d,L,w) in((A(0,1,0),.13,.026),(A(0,-1,0),.10,.026),(A(.5,.8,.1),.075,.014),(A(-.5,-.7,.1),.065,.013)):P.append(spike([d*-.02,d*L*.45,d*L],w,w*.8,'ice',n=5,ref=A(0,0,1),prof=lambda t:np.interp(t,[0,.5,1],[.8,1,0]),w=f'@orb{i}'))
    return P,M,dict(**{f'orb{i}':dict(parent='root',anim='orbit',i=i,n=5,r=1.0,y=1.30,sp=-.4) for i in range(5)},weapon=wnode('R',False,rot=[1.25,0,0]))
