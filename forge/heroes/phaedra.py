from modern import *
from nezha import flamep
from cerberus import cracks
SEX='F';LIGHT=('#fff0d8','#ff5a1a','#ffb04a');META=dict(c1='#ff7a1a',c2='#ffe08a');BODY=dict(uni=1.07,shoulder=1.03)
def flametex(out,N=512,c=('#7a0a02','#e8380a','#ff8a1a','#ffd86a')):
    """gân lửa dọc thân lông vũ: gốc sẫm, ngọn sáng"""
    r=np.random.default_rng(3);n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),sigmaX=2.2,sigmaY=26);n/=n.std();y=np.linspace(0,1,N)[:,None];t=np.clip(y*.95+.13*n,0,1);C=np.array([hexf(x) for x in c]);k=t*(len(c)-1);i=np.clip(k.astype(int),0,len(c)-2);im=C[i]*(1-(k-i))[...,None]+C[i+1]*(k-i)[...,None];cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def build(b,D):
    f=Face(b,ear=.0,eyeh=.88,browang=.34,tilt=.0070,low=1.05,smile=.10);SK='#9a5a3a';Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    def marks(col,x,y,z,ax,fr,mix,mul):
        k=np.exp(-((y-f.ey+.006+.55*(ax-f.ex-.020))/.0026)**2)*smooth(.012,.020,ax-f.ex)*smooth(.050,.036,ax-f.ex);k=np.maximum(k,np.exp(-((ax-f.ex)/.0020)**2)*smooth(-.050,-.044,y-f.ey)*smooth(-.012,-.018,y-f.ey));k=np.maximum(k,smooth(1.05,.92,np.hypot(x/.0042,(y-.094)/.0110)))*(z>-.02);c=np.array([1.,.66,.20]);return col*(1-k[...,None])+c*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#ffb02a',iris2='#fff0a0',brow='#3a140a',line='#1c0806',emit=2.,lips='#a03a24',shad=.7,shadow='#c84a1a',blush=.10,contour=.5,lipk=.85,fn=marks)
    mats(M,b,D,SK,main='#8a1408',mainm=.92,mainr=.22,coat=.7,gold='#ffc650',goldr=.15,suit='#2a0a08',cloth='#a01c08',lining='#ffa02a',cape='#7a1006',gem='#ff7a1a',glow='#ffb84a',boot='#5a0e06',glove=SK,leather='#4a1208',fire1=dict(c='#ff5a12',rough=.4,emit=1.5,ec='#ff3a08'),fire2=dict(c='#ffd86a',rough=.4,emit=2.3,ec='#ffb030'),lava=dict(c='#ffb03a',rough=.4,emit=2.2,ec='#ff7a1a'),silk=dict(c='#ffb84a',rough=.4,sheen=.6))
    M['plume']=pmat('plume','#ffffff',0,.42,tex=flametex(D+'/fl.png'),sheen=.4,emit=.50,ec='#ff4a0a') if 0 else dict(M['fire1']) if 0 else pmat('plume','#ffffff',0,.42,tex=flametex(D+'/fl.png'),sheen=.4)
    M['plume2']=pmat('plume2','#ffffff',0,.38,tex=flametex(D+'/fl2.png',c=('#d8400a','#ff9a24','#ffd66a','#fff6c8')),sheen=.4)
    P.append(nothigh(under(b,glove=False,cuts=[lambda v:np.where(v[:,1]>cy-.12,abs(v[:,0])-.122,-1.),lambda v:cy+.030-v[:,1]],extra=lambda y,x,z,k:'bodyskin' if (x>.122 and k[:2] in('sh','ch','el','ha')) or (y>cy+.030 and k in('chest','neck','shL','shR')) or (wy-.035<y<wy+.050 and k in('spine','hips','chest')) else None),b,.05,.05))
    # ---- giáp đỏ vàng gọn, hình chim lửa giang cánh trước ngực
    q,yb,U=bodice(b,'metal','gold',mid='gold',top=.052,vneck=.030,gemm=None,waist=wy+.055);P+=q;P+=neckguard(b,'gold','gold',h=.034,off=.006,fl=.006,gemm='gem');c=T(np.array([0.]),np.array([U+.010]),.030)[0];P+=gem(c,A(0,.12,1),A(0,1,0),.018,.025,'gem','gold','drop',w='chest')
    for s_ in(1,-1):
        for i,(L,a_) in enumerate(((.150,40),(.135,22),(.115,4),(.090,-14))):
            d=A(s_*math.cos(a_*D2),math.sin(a_*D2),0);q=[c+d*t for t in(.016,L*.4,L*.75,L)];q=[A(x[0],x[1]+.012*math.sin(j),T(np.array([math.degrees(math.atan2(x[0],.10))]),np.array([x[1]]),.020)[0][2]) for j,x in enumerate(q)];P.append(spike(q,.0120,.0045,'plume2' if i%2 else 'gold',edge='gold',n=12,ref=A(0,0,1),w='chest',prof=lambda t:np.interp(t,[0,.25,.6,1],[.4,.9,1,0])))
    P+=cracks(lambda a,y,o:T(a,y,o),[(38,cy+.055),(-30,cy+.062),(20,wy+.030),(-24,wy+.020)],5,3,'lava',.0028)
    for S in 'LR':
        k=1 if S=='L' else -1;Sh=Shoulder(b,S,16,(.0,.006,0));w={'chest':.5,'sh'+S:.5};q,_=pauldron(b,[dict(r=(.096,.082,.088),el0=.05,el1=.86,az=80,pt=.20,flare=.05,nv=8,fil=baroque(.5,.55,.36,asp=1.8),fr=.0020)],side=S,tilt=16,off=(.0,.006,0));P+=q
        for row,(n,L0,L1,a0,a1) in enumerate(((7,.20,.13,-50,50),(5,.14,.10,-34,34))):
            for i in range(n):az=lerp(a0,a1,i/(n-1));p=Sh(np.array([az*1.]),np.array([.18+.22*row]),(.096,.082,.088),.004+.006*row)[0];d=nrm(Sh.X*.95+Sh.Y*(.15+.35*row)+Sh.Z*math.sin(az*D2)*.7);P.append(feather(p-d*.01,d,lerp(L0,L1,abs(i-(n-1)/2)/((n-1)/2)),.0185,nrm(Sh.Y+Sh.X*.3),'plume' if row==0 else 'plume2','gold',bend=.12,W=w,n=8))
        P+=cuffs(b,S,'ua',((.52,.05),),'gold','gold',.005,gemm='gem');P+=arm(b,S,claw=.034,spk=0,mat='metal',gemm='gem',flare=.020,rere=False,elbow=False,glove='gold' if 0 else 'glove');P+=leg(b,S,mat='metal',knee=True,thigh=False,kspike=.02,heel=.060,point=1.2,flare=.014,gemm='gem');P+=cracks(lambda a,t,o,S=S:b.limbs['ua'+S](a,t,o),[(70.,.70),(-40.,.62)],4,5+(S=='L'),'lava',.0024,w={'sh'+S:1.},sp=(9.,.09))
        for i in range(5):p=b.limbs['fa'+S](np.array([-60.+30*i]),np.array([.10]),.020)[0];d=nrm(p-b.j['el'+S]+A(0,.10,-.05));P+=flamep(p,nrm(-b.limbs['fa'+S].d if hasattr(b.limbs['fa'+S],'d') else d)*.8+d*.3,.085+.02*(i%2),.020,{'el'+S:1.})
    # ---- đai chim lửa, tà áo rực dần về gấu
    y=hy+.046;P+=belt(b,'gold','gold',gemm='gem',h=.044,y=y,off=.014,size=(.032,.030),shape='oval')
    for lay,(n_,L,wd,off,m_,z0) in enumerate(((11,.40,.34,.016,'plume',0),(10,.28,.32,.026,'plume2',16),(9,.17,.27,.036,'plume',0))):
        for i in range(n_):
            a_=i/n_*360+z0;
            if lay==0 and abs((a_+180)%360-180)<20:continue
            p=T(np.array([(a_+180)%360-180]),np.array([y-.006]),off)[0];n=nrm(p*A(1,0,1));d=nrm(A(0,-1,0)+n*(.34+.10*lay));P.append(feather(p,d,L*(1.25 if abs((a_+180)%360-180)>110 and lay==0 else 1.),wd*.115,n,m_,'gold',bend=.16,W='hips',n=12))
    P+=panel(b,-19,19,y,.30,wid=1.0,tip=.16,flare=.14,nf=1.4,amp=.010,seed=11,off=.022,nu=20,mat='cloth',lin='lining',tw=.0085,shape='point',fil=baroque(.5,.40,.32,asp=.58));P+=panel(b,150,210,y,.12,wid=1.1,tip=.14,flare=.30,nf=2,amp=.014,seed=12,off=.020,nu=24,mat='cloth',lin='lining',tw=.0085,shape='point',back=.16)
    # ---- mũ mỏ chim vàng, tóc là lửa
    at=facefn(f);HP=[plate(lambda u,v:at((u*2-1)*lerp(.030,.0030,v**.8),lerp(.128,.052,v)+.010*(1-(u*2-1)**2)*(1-v),.012)+(.030*np.sin(v*math.pi*.5)**2*(1-(u*2-1)**2*.7))[...,None]*A(0,.15,1),'gold','gold',tw=.0045,ht=.0020,th=.0045,nu=16,nv=16,out=A(0,.3,1),back=True,backmat='dark',w='head',name='beak')];HP+=gem(at(np.array([0.]),np.array([.108]),.026)[0],A(0,.45,1),A(0,1,0),.0095,.0145,'gem','gold','drop',w='head')
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#5a0a04','#ff5a14','#ffe07a',streak=.40));P.append(h.cap(L_))
    for s_ in(1,-1):
        for i,(az,el,L,a_) in enumerate(((22,50,.150,64),(34,44,.170,48),(48,38,.155,30),(62,32,.120,12))):p,d=h.scalp(s_*az,el);u=nrm(A(s_*math.cos(a_*D2)*.42,math.sin(a_*D2)*.75+.12,-.62));HP.append(spike(cr([p+d*.010,p+d*.022+u*L*.45,p+d*.012+u*L],12),.0165,.0050,'gold' if i%2==0 else 'plume2',edge='gold',n=12,ref=nrm(d+A(0,.2,.3)),w='head',prof=lambda t:np.interp(t,[0,.25,.6,1],[.55,1,.8,0])))
        for az,el,L,w in((58,50,.30,.0140),(70,46,.38,.0145),(82,42,.34,.0125)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.014,-.01,.012),H+A(s_*.086,.03,.042),H+A(s_*.094,-.07,.060),H+A(s_*.086,-L*.6,.098),H+A(s_*.108,-L,.104)],22);HP+=h.clump(h.push(C,.012),w,2)
    P+=HP;bk=lambda p,t:A(0,.05*(1-t),-.30*(1-t)**2);HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.62,w=.0200,grav=.18,d0=lambda az,r:A(math.sin(az*D2)*.55,1.05-.2*r,-.95),wave=.040,wf=2.4,boff=.030);HH+=bangs(h,f,curtain(1.0,.0135,.026));P+=HH;r=np.random.default_rng(4)
    for i in range(34):
        az=r.uniform(-150,150);el=r.uniform(34,86);p,d=h.scalp(az,el);P+=flamep(p+d*.004,nrm(d*.55+A(0,.85,-.62)),r.uniform(.13,.27),.026,'head',ref=nrm(np.cross(d,A(0,1,.2))+1e-6))
    # ---- hai đôi cánh lửa
    o1=lambda k:A(k*.045,cy+.055,-.105);o2=lambda k:A(k*.050,cy-.070,-.100)
    for k in(1,-1):
        s_='L' if k>0 else 'R';P+=birdwing(o1(k),k,'@wing'+s_,1.16,L=1.02,mat='plume',mat2='plume2');P+=birdwing(o2(k),k,'@wingb'+s_,.70,pts=((.0,.0,.0),(.24,.06,.08),(.52,.06,.08),(.80,-.08,.04)),L=.90,np_=9,ns=7,seed=5,drop=26,mat='plume',mat2='plume2')
        ND['wing'+s_]=dict(parent='chest',pivot=o1(k).tolist(),anim='flap',side=k);ND['wingb'+s_]=dict(parent='chest',pivot=o2(k).tolist(),anim='flap',side=k,ph=.9)
    # ---- đuôi ba dải lông dài đính mắt ngọc
    for j,x in enumerate((-1,0,1)):
        W=f'@tail{j}';o=A(x*.055,hy+.030,-.115);C=cr([o,o+A(x*.10,-.10,-.20),o+A(x*.26,-.42,-.40),o+A(x*.40,-.76,-.62),o+A(x*.46,-.90,-.92)],40);P.append(tube(C,.0105,'gold',raw_=True,k=7,taper=lambda t:1-.7*t,w=W));g=np.gradient(C,axis=0);g/=np.linalg.norm(g,axis=1,keepdims=True)
        for i in range(3,38,2):
            for s_ in(1,-1):sd=nrm(np.cross(g[i],A(0,1,.2)))*s_;P.append(feather(C[i],nrm(g[i]*.80+sd*.62),.150-.0014*i,.0175,nrm(np.cross(g[i],sd)),'plume' if i%4<2 else 'plume2',None,bend=.10,W=W,n=7))
        e=C[-1];P+=gem(e+g[-1]*.050,A(0,.75,-.65),g[-1],.030,.044,'gem','gold','drop',w=W)
        for i in range(9):a=(i-4)*.34;sd=nrm(np.cross(g[-1],A(0,1,.2)));d=nrm(g[-1]*math.cos(a)+sd*math.sin(a));P.append(feather(e+d*.02,d,.190,.026,nrm(np.cross(g[-1],sd)),'plume2' if i%2 else 'plume','gold',bend=.06,W=W,n=8))
        ND[f'tail{j}']=dict(parent='hips',pivot=o.tolist(),anim='tail',i=j)
    return P,M,ND
