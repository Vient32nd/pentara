from more import *
SEX='F';LIGHT=('#eaf4ff','#6fb8ff','#ff4a6a');META=dict(c1='#a8e0ff',c2='#ff3a5a');BODY=dict(uni=1.03)
def build(b,D):
    f=Face(b,eyeh=.92,browang=-.10,tilt=.004,low=1.04);SK='#dfe6ee';Lv=levels(b);T=b.torso;H=f.H
    def tears(col,x,y,z,ax,fr,mix,mul):
        k=0*x
        for dx,w,l in((.000,.0016,-.052),(.010,.0012,-.036),(-.008,.0010,-.028)):k=np.maximum(k,np.exp(-((ax-(f.ex+dx)-.0025*np.sin(y*160))/w)**2)*smooth(l-.012,l,y-f.ey)*smooth(.000,-.010,y-f.ey))
        c=np.array([.10,.02,.05]);return col*(1-.85*k[...,None])+c*.85*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#7fe0ff',iris2='#ffffff',brow='#8a92a0',line='#0c0a12',emit=2.2,lips='#7a1430',shad=.85,shadow='#4a4a68',blush=.05,contour=.55,lipk=.95,fn=tears)
    def lace(out,base,line,N=1024,a0=.0):
        im=np.ones((N,N,3),np.float32)*hexf(base);G=np.zeros((N,N),np.uint8);r=np.random.default_rng(5)
        for gy in range(0,N,128):
            for gx in range(0,N,128):
                cx,cy=gx+64+(64 if (gy//128)%2 else 0),gy+64
                for q in range(6):
                    a=q*math.pi/3;e=(int(cx%N+math.cos(a)*26),int(cy+math.sin(a)*26));cv2.ellipse(G,e,(20,10),math.degrees(a),0,360,255,3,cv2.LINE_AA)
                cv2.circle(G,(int(cx%N),int(cy)),8,255,-1,cv2.LINE_AA);cv2.circle(G,(int(cx%N),int(cy)),50,170,2,cv2.LINE_AA)
        for i in range(-N,2*N,18):cv2.line(G,(i,0),(i+N,N),46,1,cv2.LINE_AA);cv2.line(G,(i,0),(i-N,N),46,1,cv2.LINE_AA)
        k=(G/255.)[...,None];im=im*(1-k)+hexf(line)*k;cv2.imwrite(out,(im[:,:,::-1]*255).astype(np.uint8));return out
    mats(M,b,D,SK,main='#aeb8c8',mainm=.9,mainr=.30,coat=.3,gold='#cfd6e2',goldr=.22,suit='#d8dce6',cloth='#eef0f4',lining='#8fa4c0',cape='#e6eaf2',gem='#ff2348',glow='#9fe8ff',boot='#c8ccd8',glove='#dfe6ee',leather='#8a92a4',petal=dict(c='#5e0418',rough=.5,sheen=.4),petal2=dict(c='#94082a',rough=.45,sheen=.4),thorn=dict(c='#1a2018',rough=.6),black=dict(c='#120c14',rough=.45,sheen=.3),white=dict(c='#f2f4f8',rough=.5,sheen=.35))
    M['lace']=pmat('lace','#ffffff',0,.55,tex=lace(D+'/lace.png','#dfe4ee','#ffffff'),sheen=.3);M['veil']=pmat('veil','#ffffff',0,.5,tex=lace(D+'/veil.png','#c4d2e4','#f6faff'),sheen=.4)
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#2a2c38','#8a92a8','#e8eef8',streak=.26));bk=lambda p,t:A(0,0,-.26*(1-t)**2)
    P.append(nothigh(under(b,glove=False,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.12,abs(v[:,0])-.122,-1.),lambda v:Lv['chest']+.028-v[:,1]],extra=lambda y,x,z,k:'bodyskin' if (x>.122 and k[:2] in('sh','ch')) or (y>Lv['chest']+.028 and k in('chest','neck','shL','shR')) else ('lace' if k[:2] in('el','ha') else None)),b))
    q,yb,U=bodice(b,'lace','white',mid='white',top=.052,vneck=.020,gemm=None,fil=False);P+=q
    c=T(np.array([0.]),np.array([U+.030]),.030)[0];P+=rose(c,A(0,.15,1),.030,'petal2','petal',w='chest',leaf='thorn')
    # cổ ren và dây đỏ rỉ xuống
    P+=ruff(b,Lv['neck']-.004,n=18,r1=.060,amp=.010,mat='lace',trim='white',drop=.012)
    P+=neckguard(b,'black','gold',h=.018,off=.004,fl=.001,gemm='gem')
    for a in(-9,0,9):p=T(np.array([a*1.]),np.array([Lv['neck']-.030]),.010)[0];P.append(spike([p,p+A(0,-.02,.004),p+A(0,-.052-.018*(a==0),.006)],.0040,.0030,'gem',n=7,ref=A(0,0,1),w='chest',prof=lambda t:np.interp(t,[0,.5,.8,1],[.35,.6,1,0])))
    for S in 'LR':
        k=1 if S=='L' else -1
        # tay bồng rách
        P+=[q for q in sleeve(b,S,t0=.02,L=.17,r1=.105,mat='lace',lin='lining',trim='white',tip=.10,nf=6,seed=3+k,up=True,bone='sh'+S)] if 0 else []
        P+=bagsleeve(b,S,t0=.36,L=.155,cut=.95,D=.36,wd=.052,mat='veil',lin='lining',trim='white',seed=2+k)[0]
        P+=cuffs(b,S,'ua',((.30,.05),),'lace','white',.010,gemm=None);Sh=Shoulder(b,S,16,(.0,.006,0));p=Sh(np.array([0.]),np.array([.55]),(.080,.070,.076))[0];P+=rose(p,nrm(Sh.X*.8+Sh.Y*.8),.030,'petal2','petal',w={'chest':.5,'sh'+S:.5},seed=3+k,leaf='thorn')
        P+=leg(b,S,mat='white',knee=False,kspike=.0,heel=.055,point=1.,thigh=False,flare=.006,sab=False,fil=False)
    y=Lv['hip']+.055;P+=belt(b,'black','gold',gemm=None,h=.026,y=y+.002);c=T(np.array([0.]),np.array([y+.002]),.024)[0];P+=rose(c+A(0,0,.004),A(0,0,1),.026,'petal2','petal',w='hips',seed=8,leaf='thorn')
    # váy cưới nhiều tầng rách gấu
    for a0,a1,y1,off,s_,fl in((-60,60,.06,.012,3,.36),(55,130,.05,.012,4,.46),(-130,-55,.05,.012,5,.46),(125,235,.03,.012,6,.62)):P+=tatter(b,a0,a1,y,y1,mat='white',lin='lining',trim='white',seed=s_,off=off,flare=fl,nu=34,nf=3,full=1.5,wid=1.2,amp=.022,tip=.10,back=.20 if a0>100 else 0)
    for a0,a1,y1,s_ in((-34,34,.44,11),(28,100,.36,12),(-100,-28,.36,13),(95,180,.28,14),(180,265,.28,15)):P+=tatter(b,a0,a1,y+.004,y1,mat='lace',lin='lace',trim='white',seed=s_,off=.024,flare=.44 if abs(a0)>30 else .34,nu=24,nf=2,full=1.35,wid=1.15,amp=.020,tip=.20)
    # đuôi váy kéo dài
    P+=panel(b,140,220,y+.002,-.02,wid=1.3,tip=.02,flare=.85,back=.55,nf=3,amp=.026,seed=21,off=.030,nu=34,mat='lace',lin='lining',trim='white',shape='round',full=1.5)
    for i in range(5):
        a=(i-2)*22+(0);y_=.62-.05*(i%2);p=T(np.array([a*1.]),np.array([y]),.05)[0]*[1,0,1]*1.75+A(0,y_,0);P+=rose(p,nrm(p*[1,0,1]+A(0,.35,0)),.026,'petal2','petal',w='hips',seed=20+i,leaf='thorn') if i%2==0 else []
    # tóc
    h.obstacle([q for q in P if q.name in('cup',)]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.74,w=.0185,grav=.44,d0=lambda az,r:A(math.sin(az*D2)*.8,.65-.3*r,-.6),wave=.020,wf=1.5,boff=.030)
    for s_ in(1,-1):
        for az,el,L,w in((58,52,.46,.014),(70,46,.56,.015),(82,42,.50,.013)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.016,-.02,.010),H+A(s_*.086,.02,.034),H+A(s_*.094,-.08,.060),H+A(s_*.084,-.18,.104),H+A(s_*.096,-L*.72,.118),H+A(s_*.080,-L,.112)],28);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,curtain(1.0,.0135,.022));P+=HH
    # khăn voan và vòng hoa hồng đen
    R=[]
    for i in range(13):
        az=(i-6)*17.;p,d=h.scalp(az,50-abs(i-6)*1.6);s_=.030-.0012*abs(i-6);P+=rose(p+d*.018,nrm(d+A(0,.15,.25)),s_,'petal2' if i%2 else 'petal','petal',w='head',seed=30+i,leaf='thorn' if i%2 else None)
    def veil(u,v):
        a=(u-.5)*2;az=a*118;top=np.stack([np.sin(az*D2)*.112,.150-.020*abs(a)**2+0*a,np.cos(az*D2)*.112*0-.045+.030*np.cos(az*D2)],-1);k=v[...,None];w=.12+.34*v**.8;y_=-1.02*v**1.05;f_=np.sin(a*15+v*2.2)*.022*v**.8+np.sin(a*27+1.3)*.009*v;x=np.sin(az*D2)*w*(1.)+f_*np.cos(az*D2);z=-.055-.085*np.sin(np.clip(v*1.6,0,1)*math.pi/2)-(.30*v**1.7)*np.cos(a*1.2)+np.cos(az*D2)*0+f_*.9+.10*abs(a)**2*(v>.0)*np.clip(v*4,0,1)
        q=np.stack([x,.150-.030*abs(a)**2+y_-.10*np.sin(v*math.pi)*0,z],-1);m=smooth(0,.10,v)[...,None];r_=np.stack([np.sin(az*D2)*.114,.158-.035*abs(a)**2+0*a,-.020-.075*np.cos(a*1.3)],-1);hem=(.05*np.sin(a*21)+.03*np.sin(a*37+1))*v**6;q[...,1]+=hem;return H+r_*(1-m)+q*m
    P.append(plate(veil,'veil','white',tw=.004,ht=.0015,th=.002,nu=66,nv=40,sides='blr',out=A(0,0,-1),back=True,backmat='veil',w=lambda v:_vw(v,H,Lv),sway=lambda u,v:np.clip(v*1.2,0,1)**1.2*.9,name='veil',tone=lambda u,v:.80+.18*np.sin((u-.5)*30+v*2.2)))
    # bó hoa hồng đen có xích bạc: vũ khí
    W='@weapon';P.append(tube(np.array([[0,-.15,0],[0,-.02,.0],[0,.07,0]]),.017,'black',n=8,k=9,w=W))
    for i in range(3):P.append(ring3(.021,.0036,'gold',20,w=W,o=(0,-.09+i*.05,0),M=Rm(90)))
    rr=np.random.default_rng(4)
    for i in range(16):
        g=2.39996*i;e=math.sqrt((i+.5)/16)*1.15;d=nrm(A(math.sin(g)*math.sin(e),math.cos(e),math.cos(g)*math.sin(e)));P+=rose(A(0,.075,0)+d*.085,d,.036,'petal2' if i%3 else 'petal','petal',w=W,seed=50+i,leaf='thorn' if i>9 else None)
    for i in range(9):g=i/9*2*math.pi;d=nrm(A(math.sin(g),-.15,math.cos(g)));P.append(plate(lambda u,v,d=d,g=g:A(0,.05,0)+d*(.06+.10*v[...,None])+np.cross(d,A(0,1,0))*((u-.5)[...,None]*(.05+.05*v[...,None]))+A(0,1,0)*((.012*np.sin(u*9+g)-.05*v**2)[...,None]),'lace','white',tw=.002,ht=.001,th=.0015,nu=8,nv=6,sides='b',out=A(0,-1,0),back=True,backmat='lace',w=W,name='doily'))
    for i,(a,L) in enumerate(((.4,.30),(2.2,.36),(4.1,.26))):d=A(math.sin(a),0,math.cos(a));C=cr([A(0,-.10,0),d*.05+A(0,-.16,0),d*.06+A(0,-.16-L*.5,0),d*.03+A(0,-.16-L,0)],18);P.append(plate(lambda u,v,C=C,d=d:Curve(C)(v)+np.cross(d,A(0,1,0))*((u-.5)*.022*(1-.2*v))[...,None],'black','black',tw=0,nu=3,nv=16,out=d,back=True,backmat='black',w=W,name='rib',wall=False,sway=lambda u,v:v))
    # đốm hồn
    ND={'weapon':wnode('R',rot=[math.pi/2-.10,0,0])}
    for i in range(4):
        W=f'@orb{i}';P.append(lathe([(0,.052),(.012,.040),(.020,.018),(.022,.0),(.016,-.016),(0,-.024)],'glow',14,w=W));P.append(ring3(.036,.0022,'gold',26,w=W));ND[f'orb{i}']=dict(parent='root',anim='orbit',i=i,n=4,r=.86,y=1.05,sp=.38,tilt=.25)
    return P,M,ND
def _vw(v,H,Lv):
    W=np.zeros((len(v),len(JN)));k=smooth(H[1]+.05,Lv['sh']-.02,v[:,1]);c=smooth(Lv['sh'],Lv['waist'],v[:,1]);W[:,JN.index('head')]=1-k;W[:,JN.index('chest')]=k*(1-c*.7);W[:,JN.index('spine')]=k*c*.4;W[:,0]=k*c*.3;return W
