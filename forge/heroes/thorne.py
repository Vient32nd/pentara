from common import *
SEX='M';LIGHT=('#fffbe0','#7aff5a','#ffd06a');META=dict(c1='#8dff5a',c2='#ffd98a');BODY=dict(curlR=60)
def build(b,D):
    f=Face(b,eyeh=.80,browang=.20,low=1.16,ear=.040,tilt=.0055);SK='#c9a07c';Lv=levels(b);T=b.torso;H=f.H
    def mark(col,x,y,z,ax,fr,mix,mul):
        G=np.array([.30,.62,.16]);c=motif('leaf')
        for i,(x0,sl) in enumerate(((.036,.25),(.052,.5),(.066,.8))):k=smooth(.0020,.0007,abs(ax-(x0+(y-.02)*-sl*.6+.003*np.sin(y*160))))*smooth(-.03,-.018,y)*smooth(.040-.006*i,.030-.006*i,y);col=mix(G,.85*k)
        k=smooth(.0018,.0006,abs(ax-.007*np.sin((y-.09)*90)*smooth(.09,.10,y)))*smooth(.092,.098,y)*smooth(.135,.128,y);return mix(G,.85*k)
    P,M=face_parts(f,D,skin=SK,iris='#e8b020',iris2='#d8ff70',brow='#2c4a16',line='#141a0a',emit=1.3,lips='#9a6248',shad=.35,shadow='#4a6a20',blush=.08,contour=.6,fn=mark)
    mats(M,b,D,SK,main='#6a4524',mainm=.0,mainr=.55,coat=.12,gold='#d8b04c',goldr=.30,suit='#2a3a1a',cloth='#3f7d24',lining='#24501a',cape='#2f6a22',gem='#8dff3a',glow='#a8ff5a',boot='#3a2614',glove='#33401e',leather='#4a3018',wood=dict(c='#7a4e28',rough=.6,noise=.1,bump=.9,bscale=70),bark=dict(c='#5a3a20',rough=.7,noise=.1,bump=1.,bscale=90),leafa=dict(c='#62b32e',rough=.45,sheen=.2),leafb=dict(c='#3b8a26',rough=.5,sheen=.2),leafc=dict(c='#a8d64a',rough=.45),flower=dict(c='#ffd0ea',rough=.5))
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#234a12','#5fa62c','#c8f06a',streak=.26));bk=lambda p,t:A(0,0,-.30*(1-t)**2);P.append(under(b,extra=lambda y,x,z,k:'bodyskin' if (k[:2]=='sh' and x>.19) else None,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.16,abs(v[:,0])-.19,-1.)]))
    def leaf(p,d,n,L,w,m,W,cur=.18,sway=0):
        d=nrm(np.asarray(d,float));n=nrm(np.asarray(n,float)-(np.asarray(n,float)@d)*d);s=np.cross(d,n);fn=lambda u,v:p+d*(v*L)[...,None]+s*((u-.5)*2*w*np.sin(np.clip(v,0,1)**.75*math.pi)**.9)[...,None]+n*(cur*L*(4*v*(1-v))*.5+.22*w*abs(u*2-1)-cur*L*v**2*.6)[...,None];return plate(fn,m,'gold' if 0 else m,tw=0,th=.0022,nu=4,nv=7,ku=(.5,),crease=[('u',.5,-.0018,.5)],out=n,back=True,backmat=m,w=W,sway=sway,tone=lambda u,v:.62+.5*v)
    LM=['leafa','leafb','leafa','leafb','leafc'];r=np.random.default_rng(6)
    P+=chest(b,mat='bark',ab=4,abmat='wood',gemm='gem',gshape='drop',gsize=(.018,.027),pk='s',fil=True)
    for s_ in(1,-1):
        for a0,a1,y0,y1 in((14,50,Lv['chest']-.02,Lv['chest']+.05),(20,70,Lv['chest']-.10,Lv['chest']-.04)):a=np.linspace(a0,a1,10);P.append(tube(T(a*s_,np.linspace(y0,y1,10)+.010*np.sin(a*.35),.030 if y0>Lv['chest']-.05 else .018),.0025,'glow',raw_=True,k=5,w='body'))
    P+=neckguard(b,'wood','gold',h=.030);P+=belt(b,'leather','gold',gemm='gem',size=(.026,.026),shape='oval')
    # ---- áo lá nhiều lớp trên vai
    for ring,(rr,yy,n,L,w,tilt) in enumerate(((.108,Lv['neck']+.0,18,.15,.030,.45),(.150,Lv['neck']-.030,24,.17,.034,.75),(.185,Lv['neck']-.070,26,.20,.036,1.15))):
        for i in range(n):
            a=(i+.5*(ring%2))/n*360+r.uniform(-4,4);s,c=math.sin(a*D2),math.cos(a*D2);x=s*rr*1.16;z=c*rr*.78-.012;p=A(x,yy-.02*abs(s)*ring+r.uniform(-.006,.006),z);
            if c>.80 and ring>0:continue
            d=nrm(A(s,-tilt,c*.85));n_=nrm(A(s*tilt,1.,c*tilt));sd=smooth(.10,.26,abs(x))*.4;P.append(leaf(p,d,n_,L*r.uniform(.85,1.2),w*r.uniform(.85,1.15),LM[r.integers(0,5)],{'chest':float(1-sd),('shL' if x>0 else 'shR'):float(sd)}))
    for S in 'LR':
        k=1 if S=='L' else -1;q,Sh=pauldron(b,[dict(r=(.140,.112,.118),el0=.50,el1=1.06,az=74,pt=.18,flare=.06,nv=7,mat='bark'),dict(r=(.136,.128,.134),el0=.0,el1=.70,az=86,pt=.22,flare=.09,up=.026,nv=10,mat='wood',fil=baroque(.5,.56,.36,asp=1.9),fr=.0025)],side=S,tilt=12);P+=q;w={'chest':.45,'sh'+S:.55}
        for i in range(9):az=r.uniform(-64,64);p=Sh(np.array([az]),np.array([r.uniform(.12,.5)]),(.136,.128,.134))[0]+Sh.Y*.012;d=nrm(Sh.X*.9+Sh.Y*r.uniform(-.1,.5)+Sh.Z*math.sin(az*D2)*1.2);P.append(leaf(p,d,Sh.Y+Sh.X*.3,r.uniform(.10,.16),r.uniform(.022,.032),LM[r.integers(0,5)],w))
        for az,L,cu in((-30,.20,.06),(16,.25,.08)):p=Sh(np.array([az*1.]),np.array([.30]),(.136,.128,.134))[0];d=nrm(Sh.X*.6+Sh.Y*.9+Sh.Z*math.sin(az*D2)*.5);e=[p-d*.01,p+d*L*.4+Sh.X*.02,p+d*L*.7-Sh.X*.005,p+d*L+Sh.X*cu*.5];P.append(tube(e,.014,'wood',n=12,k=7,taper=lambda t:1-.88*t,w=w));P.append(tube([e[1],e[1]+Sh.X*.05+Sh.Y*.03,e[1]+Sh.X*.07+Sh.Y*.08],.008,'wood',n=7,k=6,taper=lambda t:1-.88*t,w=w));P.append(leaf(e[3],Sh.Y+Sh.X*.4,Sh.X,.08,.02,'leafc',w))
        P+=arm(b,S,mat='wood',claw=0,spk=0,gemm='gem',rere=False,flare=.014,fk='leaf',fmat='bark');P+=cuffs(b,S,'ua',((.62,.05),),'wood','gold',.008);U=b.limbs['ua'+S];F=b.limbs['fa'+S]
        t=np.linspace(0,1,22);P.append(tube(U(t*620,.35+.60*t,.006),.0042,'leafb',raw_=True,k=5,w={'sh'+S:1.}))
        for i in range(6):q0=i/5;p=U(np.array([q0*620]),np.array([.35+.6*q0]),.008)[0];n_=nrm(p-(U.a+U.d*(.35+.6*q0)));P.append(leaf(p,n_*.8+U.x*.4+A(0,0,.2),n_*.2-U.x,.055,.014,LM[i%5],{'sh'+S:1.}))
        P+=leg(b,S,mat='wood',gemm='gem',kspike=.02,heel=.02,fk='leaf');N=b.limbs['sn'+S];P.append(tube(N(t*540-60,.14+.76*t,.026),.0036,'leafb',raw_=True,k=5,w={'kn'+S:1.}))
    # ---- váy lá dài
    y=Lv['hip']+.020;W=lambda v:b.skirt(v,y+.02)
    for ring,(n,L,w,fl,yo) in enumerate(((22,.34,.044,.30,.0),(22,.46,.050,.24,-.010),(18,.60,.052,.18,-.018))):
        for i in range(n):
            a=(i+.5*(ring%2))/n*360+r.uniform(-4,4)
            if min(a,360-a)<13 and ring<2:continue
            p=T(np.array([a]),np.array([y+yo]),.020-.004*ring)[0];o=A(math.sin(a*D2),0,math.cos(a*D2));d=nrm(o*fl-A(0,1,0)-A(0,0,.10)*(o[2]<0));P.append(leaf(p,d,o,L*r.uniform(.85,1.15),w*r.uniform(.85,1.1),LM[r.integers(0,5)],W,.10,lambda u,v,L=L:v*L*1.2))
    P+=panel(b,-15,15,y,.36,wid=1.,tip=.14,flare=.10,nf=1.1,amp=.007,seed=3,off=.026,nu=14,mat='cloth',lin='lining',fil=baroque(.5,.5,.20,asp=.40,kind='leaf'));cp,_=cape(b,tip=.12,n=7,y1=.22,shape='point',mat='cape',lin='lining',flare=.36,back=.10);P+=cp
    # ---- tóc dài xanh + sừng gạc + vòng lá
    h.obstacle([q for q in P if q.name in('pec','pauldron','pauld1')]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.62,w=.019,grav=.44,d0=lambda az,r:A(math.sin(az*D2)*.9,.72-.3*r,-.55),wave=.014,wf=1.5)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(96,32,.58),(108,18,.56),(120,4,.54),(134,-8,.52),(150,-14,.52),(168,-18,.52),(100,48,.62),(116,36,.62),(134,22,.62),(154,10,.60),(174,4,.58)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.3,-.2,-.6)),L,n=24,grav=.6,style=bk,off=.009+.006*(j>5),boff=.045,stiff=.5,wave=.014,wf=1.5,ph=j*1.3,stick=1.1,sl=.4);HH+=h.clump(h.push(C,.012),.019,2)
        for az,el,L,w in((56,52,.42,.013),(68,48,.50,.014)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.016,-.02,.012),H+A(s_*.094,.03,.036),H+A(s_*.104,-.07,.056),H+A(s_*.108,-.18,.125),H+A(s_*.112,-.30,.150),H+A(s_*.100,-L,.150)],30);HH+=h.clump(h.push(C,.012),w,2)
        p,d=h.scalp(34*s_,60);W1='head';b0=p-d*.012;up=A(s_*.55,1,-.25);tr=[b0,b0+A(s_*.045,.075,-.010),b0+A(s_*.120,.140,-.030),b0+A(s_*.155,.240,-.020),b0+A(s_*.140,.340,.015)];P.append(tube(tr,.0150,'wood',n=22,k=8,taper=lambda t:1.05-.92*t,w=W1));C=cr(tr,40)
        for q0,dx,dy,dz,L in((.22,.2,.8,.7,.10),(.42,1.,.45,.1,.13),(.58,-.35,1.,.35,.13),(.72,1.,.65,-.2,.12),(.86,-.6,.9,.1,.09)):p1=C[int(q0*39)];d1=nrm(A(s_*dx,dy,dz));P.append(tube([p1,p1+d1*L*.55+A(0,-.010,0),p1+d1*L+A(0,.012,0)],.0085*(1.2-q0*.6),'wood',n=9,k=6,taper=lambda t:1-.90*t,w=W1))
        for q0 in(.35,.55,.78,.97):p1=C[int(q0*39)];P.append(leaf(p1,A(s_*r.uniform(-.2,1),r.uniform(-.4,.6),r.uniform(-.2,.9)),A(0,.5,1),r.uniform(.05,.08),.016,LM[r.integers(0,5)],W1))
    P+=HH+bangs(h,f,curtain(1.,.0135,.010));at=facefn(f)
    for i in range(17):
        a=(i-8)/8*112;q=H+Rm(-12)@A(math.sin(a*D2)*.106,.130,math.cos(a*D2)*.122);o=Rm(-12)@A(math.sin(a*D2),.0,math.cos(a*D2));P.append(leaf(q-o*.004,Rm(-12)@A(math.cos(a*D2)*(1 if a<0 else -1)*-.8,.75,-math.sin(a*D2)*(1 if a<0 else -1)*-.8)+o*.35,o,.058,.0155,LM[i%5],'head',.1))
    a=np.linspace(-112,112,30);P.append(tube(np.stack([H+Rm(-12)@A(math.sin(q*D2)*.105,.128,math.cos(q*D2)*.121) for q in a]),.0045,'wood',raw_=True,k=6,w='head'));P+=gem(H+Rm(-12)@A(0,.134,.127),A(0,.2,1),A(0,1,0),.0095,.0135,'gem','gold','drop',w='head')
    # ---- trượng rễ cây
    st,y1=staff(1.82,.0155,'wood','gold',base=.44,rings=3,wood=True);P+=st;W='@weapon';o=A(0,y1+.13,0)
    for i in range(5):
        a=i/5*2*math.pi+.3;d=A(math.cos(a),0,math.sin(a));C=[A(0,y1-.03,0)+d*.008,o+d*.075-A(0,.09,0),o+d*.088+A(0,.01,0),o+d*.050+A(0,.105,0),o+d*(-.012)+A(0,.165+.02*(i%2),0)];P.append(tube(C,.0125,'wood',n=20,k=7,taper=lambda t:1.05-.85*t,w=W))
        if i%2==0:P.append(tube([C[2],C[2]+d*.05+A(0,.03,0),C[2]+d*.07+A(0,.09,0)],.0065,'wood',n=8,k=5,taper=lambda t:1-.9*t,w=W))
        for q in range(2):p=np.array(C[2+q]);P.append(leaf(p,d+A(0,.4*q-.3,0),A(0,1,0)+d*.2,.085,.021,LM[(i+q)%5],W))
    P.append(spike([o-A(0,.062,0),o,o+A(0,.080,0)],.036,.034,'gem',n=7,ref=A(0,0,1),prof=lambda t:np.interp(t,[0,.42,1],[.02,1,.02]),w=W))
    t=np.linspace(0,1,40);P.append(tube(np.stack([np.cos(t*19)*.019,lerp(-.62,y1-.02,t),np.sin(t*19)*.019],1),.0042,'leafb',raw_=True,k=5,w=W));return P,M,dict(weapon=wnode('R',True))
