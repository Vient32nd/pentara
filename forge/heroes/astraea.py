from common import *
SEX='F';LIGHT=('#fff4e0','#7a8bff','#ffc86a');META=dict(c1='#8f9aff',c2='#ffd76a');BODY=dict(uni=1.04)
def build(b,D):
    f=Face(b,eyeh=.88,browang=.10,tilt=.0055,low=1.08,smile=.2);SK='#f4dccf';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris='#e8a818',iris2='#fff4b0',brow='#4a3a8a',line='#140c2a',emit=1.0,lips='#d0606e',shad=.5,shadow='#6a4aa8',blush=.28,contour=.42,lipk=.72)
    def startex(out,top,bot,n,seed=1,N=1024):
        r=np.random.default_rng(seed);v=np.linspace(0,1,N)[:,None,None];im=hexf(bot)*(1-v)+hexf(top)*v;im=np.repeat(im,N,1);neb=np.zeros((N,N),np.float32)
        for q,a in((5,1.),(11,.6),(24,.3)):neb+=cv2.resize(r.normal(size=(q,q)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)*a
        k=np.clip(neb*.22+.08,0,.6)[...,None];im=im*(1-k)+np.array([.52,.34,.95])*k;im=(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1].copy();G=np.zeros((N,N,3),np.uint8)
        for i in range(n):
            x,y=r.integers(0,N,2);s=r.random()**4;c=[(255,255,255),(190,230,255),(255,220,190)][r.integers(0,3)];cv2.circle(G,(int(x),int(y)),int(1+s*4),c,-1,cv2.LINE_AA)
            if s>.35:L=int(7+s*22);cv2.line(G,(x-L,y),(x+L,y),c,1,cv2.LINE_AA);cv2.line(G,(x,y-L),(x,y+L),c,1,cv2.LINE_AA)
        im=cv2.add(im,G);im=cv2.add(im,cv2.GaussianBlur(G,(0,0),4));cv2.imwrite(out,im);return out
    mats(M,b,D,SK,main='#f6cf6a',mainm=1,mainr=.22,coat=.2,gold='#ffdc84',goldr=.18,suit='#1c1c5a',cloth='#2c2f9a',lining='#6a5ae0',cape='#1a1a60',gem='#8ab8ff',glow='#fff0a8',boot='#e9c268',glove='#f4dccf',leather='#2a2468')
    st=startex(D+'/cape.png','#1a1450','#5a4ae0',520);M['gown']=pmat('gown','#ffffff',0,.42,tex=st,sheen=.2,coat=.15);M['veil']=pmat('veil','#ffffff',0,.35,tex=st,sheen=.2);M['white']=pmat('white','#f0ecff',0,.5,sheen=.3)
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#1c1c78','#4a48e8','#d08cff',streak=.24));bk=lambda p,t:A(0,0,-.30*(1-t)**2)
    P.append(nothigh(under(b,glove=False,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.12,abs(v[:,0])-.122,-1.),lambda v:Lv['chest']+.030-v[:,1]],extra=lambda y,x,z,k:'bodyskin' if (x>.122 and k[:2] in('sh','ch','el','ha')) or (y>Lv['chest']+.030 and k in('chest','neck','shL','shR')) else None),b))
    q,yb,U=bodice(b,'metal','gold',mid='gown',top=.052,vneck=.028,gemm=None);P+=q
    c=T(np.array([0.]),np.array([U+.026]),.026)[0];P+=[star(.040,.015,8,.010,'gold','chest',c,rotx(-.1))];P+=gem(c+A(0,0,.008),A(0,.1,1),A(0,1,0),.0135,.0135,'gem','gold','oval',w='chest')
    # vòng cổ mặt trời
    P+=neckguard(b,'metal','gold',h=.022,off=.005,fl=.003,gemm='gem')
    for i in range(7):a=(i-3)*13.;y=Lv['neck']-.030-.022*(1-abs(i-3)/3);p=T(np.array([a]),np.array([y]),.006)[0];n=nrm(p*[1,0,1]+A(0,.05,0));P.append(spike([p+A(0,.022,0),p+n*.003,p-A(0,.030+.02*(1-abs(i-3)/3),0)],.0075,.0035,'gold',n=8,ref=n,w='chest'))
    for S in 'LR':
        k=1 if S=='L' else -1;Sh=Shoulder(b,S,16,(.0,.006,0));w={'chest':.5,'sh'+S:.5}
        q,_=pauldron(b,[dict(r=(.092,.078,.084),el0=.05,el1=.80,az=80,pt=.18,flare=.04,nv=8,fil=baroque(.5,.55,.34,asp=1.8),fr=.0020)],side=S,tilt=16,off=(.0,.006,0));P+=q
        for i in range(6):
            t=i/5;d=nrm(Sh.X*lerp(.35,1.0,t)+Sh.Y*lerp(1.0,.25,t)-Sh.Z*.35);p=Sh(np.array([-12.]),np.array([.25+.35*t]),(.092,.078,.084))[0];L=lerp(.25,.13,t);P.append(spike([p,p+d*L*.45+Sh.Y*.015,p+d*L+Sh.Y*.03],.017,.0055,'metal',edge='gold',n=12,ref=nrm(Sh.Z+Sh.X*.2),w=w,prof=lambda t:np.interp(t,[0,.2,.55,1],[.45,.85,1,0])))
        P+=cuffs(b,S,'ua',((.52,.05),),'metal','gold',.005,gemm='gem');P+=cuffs(b,S,'fa',((.86,.16),(.66,.04)),'metal','gold',.006,gemm=None);P+=sleeve(b,S,t0=.44,L=.52,r1=.105,mat='veil',lin='lining',tip=.22,seed=2,up=True,bone='el'+S)[0] if 0 else []
        P+=leg(b,S,mat='metal',knee=False,kspike=.0,heel=.060,point=1.,thigh=False,flare=.010,sab=True)
    P+=belt(b,'metal','gold',gemm='gem',size=(.026,.026),shape='oval',h=.030,y=Lv['hip']+.055,tilt=.018)
    y=Lv['hip']+.050
    # váy đêm sao nhiều lớp
    P+=panel(b,-26,26,y,.10,wid=1.2,tip=.06,flare=.24,nf=2,amp=.014,seed=3,off=.012,nu=24,mat='white',lin='white',shape='round',tw=.006)
    for s_ in(1,-1):
        P+=panel(b,min(s_*16,s_*104),max(s_*16,s_*104),y+.002,.05,wid=1.25,tip=.14,flare=.46,nf=3,amp=.022,seed=4,off=.018,nu=34,full=1.5,mat='gown',lin='lining',shape='slant',side=s_);P+=panel(b,min(s_*98,s_*182),max(s_*98,s_*182),y,.03,wid=1.3,tip=.05,flare=.60,back=.26,nf=3,amp=.024,seed=9,off=.016,nu=32,full=1.5,mat='gown',lin='lining',shape='slant',side=s_)
        P+=tasset(b,s_*40,y+.018,L=.24,wd=15,off=.030,gemm='gem');P+=tasset(b,s_*74,y+.018,L=.19,wd=15,off=.030,flare=.26)
    h.obstacle([q for q in P if q.name in('cup','pauldron')]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.92,w=.0195,grav=.40,d0=lambda az,r:A(math.sin(az*D2)*.9,.75-.3*r,-.55),wave=.022,wf=1.7,boff=.035)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(86,40,.86),(96,32,.88),(108,18,.86),(120,4,.84),(134,-8,.80),(150,-14,.80),(168,-18,.80),(100,48,.94),(116,36,.94),(134,22,.94),(154,10,.92),(174,4,.90)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.4,-.1,-.6)),L,n=28,grav=.50,style=bk,off=.009+.006*(j>6),boff=.035,stiff=.52,wave=.022,wf=1.7,ph=j*1.3,stick=1.1,sl=.3);HH+=h.clump(h.push(C,.012),.021,2)
        for az,el,L,w in((60,50,.62,.015),(72,46,.70,.016),(82,42,.60,.013)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.018,-.02,.010),H+A(s_*.090,.02,.030),H+A(s_*.100,-.08,.055),H+A(s_*.096,-.19,.110),H+A(s_*.104,-.32,.128),H+A(s_*.090,-L+.05,.120),H+A(s_*.115,-L-.02,.130)],30);HH+=h.clump(h.push(C,.012),w,2)
    P+=HH+bangs(h,f,curtain(1.,.0145))
    P+=crown(b,f,n=9,h=.085,y=.140,a=80,r=.100,front=1.6,tilt=-14,wid=.0075,band=.016)
    # ---- quầng sao sau đầu
    W='@halo';P+=[ring3(.235,.0065,'gold',80,w=W),ring3(.262,.0028,'glow',80,w=W),ring3(.205,.0028,'gold',80,w=W)]
    for i in range(16):
        a=i/16*2*math.pi;d=A(math.sin(a),math.cos(a),0);big=i%2==0;P.append(spike([d*.236,d*(.30 if big else .275),d*(.42 if big else .325)],.0125 if big else .008,.0055,'gold',n=10,ref=A(0,0,1),w=W))
        if big:P.append(star(.024,.009,4,.007,'glow',W,d*.262+A(0,0,.006),rotz(-a)))
    for i,(c0,c1,rr) in enumerate((('#ff8a5a','#ffd0a0',.060),('#5ab8ff','#d8f4ff',.050),('#c078ff','#f0d0ff',.056),('#ffd86a','#fff4c8',.064))):
        X=np.linspace(0,1,512)[:,None]*np.ones((1,1024));q=np.random.default_rng(i);w=sum(np.sin(X*q.uniform(14,70)+np.sin(np.linspace(0,2*math.pi,1024)[None]*q.integers(1,4)+k)*q.uniform(.2,.9)+k)*a for k,a in((0,1.),(1,.7),(2,.5)));w=(w-w.min())/(w.max()-w.min());im=hexf(c0)*(1-w[...,None])+hexf(c1)*w[...,None];cv2.imwrite(D+f'/planet{i}.png',(im[:,:,::-1]*255).astype(np.uint8));M[f'planet{i}']=pmat(f'planet{i}','#ffffff',0,.55,tex=D+f'/planet{i}.png',emit=0);t=np.linspace(0,math.pi,14);P.append(lathe(np.stack([np.sin(t)*rr+1e-5,-np.cos(t)*rr],1),f'planet{i}',26,w=f'@orb{i}',M=Rm(0,0,18)))
        if i in(0,3):P.append(ringplate(rr*1.45,rr*2.05,mat='gold',trim='gold',th=.002,tw=.003,n=48,w=f'@orb{i}',M=Rm(72,0,16)))
        else:P.append(ring3(rr*1.35,.0022,'glow',40,w=f'@orb{i}',M=Rm(80,0,-12)))
    ND=dict(**{f'orb{i}':dict(parent='root',anim='orbit',i=i,n=4,r=1.12,y=1.20,sp=.45,tilt=.22) for i in range(4)},halo=dict(parent='chest',pivot=[0,0,0],at=[0,Lv['head']+.09,-.155],anim='spin',sp=.12));return P,M,ND
