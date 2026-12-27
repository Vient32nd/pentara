from common import *
SEX='M';LIGHT=('#f4f8ff','#5a8aff','#cfe0ff');META=dict(c1='#7fa8ff',c2='#dfeaff');BODY=dict(curlR=62,uni=1.05,shoulder=1.30,armT=1.14,chestx=1.14)
def furcollar(b,h,rows,mat='hairf',L=.085,w=.016,seed=4):
    """khăn lông quanh vai"""
    T=b.torso;r=np.random.default_rng(seed);out=[]
    for (y,off,n,k) in rows:
        for i in range(n):
            a=(i+r.uniform(-.3,.3))/n*360;p=T(np.array([a]),np.array([y+r.uniform(-.008,.008)]),off)[0];d=nrm(p*[1,0,1]-A(0,0,-.02));u=nrm(d*.75+A(r.uniform(-.25,.25),r.uniform(-.75,-.15),r.uniform(-.25,.25)));l=L*k*r.uniform(.75,1.25);C=cr([p-d*.012,p+u*l*.4+A(0,.012,0),p+u*l*.8,p+u*l+A(0,-.022,0)],8);out+=h.clump(C,w*r.uniform(.85,1.25),1,mat=mat,sway=False)
    return out
def build(b,D):
    f=Face(b,eyeh=.78,browang=.42,low=1.10,tilt=.0045,jaw=.001);SK='#f2d9cc';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris='#3f8cff',iris2='#d0ecff',brow='#b8c0d8',line='#1a1a2c',emit=1.1,pupil='slit',lips='#b8706c',blush=.12,contour=.52,shadow='#6a74b0',shad=.35)
    mats(M,b,D,SK,main='#e4ebf8',mainm=.96,mainr=.22,coat=.5,gold='#ecc67a',goldr=.2,suit='#1b2445',cloth='#ccd6ee',lining='#2c52d0',cape='#c4cfea',gem='#3fa4ff',glow='#9fd8ff',boot='#dfe6f4',glove='#1c2444',leather='#24305e',navy=dict(c='#22418e',metal=.95,rough=.26,coat=.6,noise=.08),white=dict(c='#ffffff',rough=.5,sheen=.3))
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#98a4c8','#e6ecfa','#ffffff'));M['hairf']=hair_mat('hairf',hair_tex(D+'/fur.png','#b8c2dc','#f0f4ff','#ffffff',seed=5));bk=lambda p,t:A(0,0,-.34*(1-t)**2);r=h.rg
    ua,fa=armt(b,'ua'),armt(b,'fa');P.append(nothigh(under(b),b,.05,.1))
    P+=chest(b,mat='metal',ab=4,abmat='navy',gemm='gem',gshape='rhomb',gsize=(.020,.034),pk='s');P+=neckguard(b,'navy','gold',h=.050,gemm=None)
    # vảy rồng xếp ngói hai bên sườn
    for s_ in(1,-1):
        for j in range(5):
            y=Lv['chest']-.080-j*.034
            for i in range(3):
                a=(62+i*15+(j%2)*7)*s_;c=T(np.array([a]),np.array([y]),.012)[0];n=nrm(c*[1,0,1]);sd=nrm(np.cross(A(0,1,0),n));g=lambda u,v,c=c,n=n,sd=sd:c+sd*((u-.5)*.042*(1-.75*np.clip(v-.45,0,1)**1.6*3.0)[...,None] if 0 else ((u-.5)*.042*np.sqrt(np.clip(1-(np.clip(v,0,1)*.96)**3,0,1)))[...,None])+A(0,-1,0)*((v-.3)*.050)[...,None]+n*(.003+.006*np.sin(np.clip(u,0,1)*math.pi)+.008*v)[...,None];P.append(plate(g,'metal','gold',tw=.0030,ht=.0014,th=.0025,nu=8,nv=6,sides='blr',out=n,w='body',name='scale'))
    P+=belt(b,'leather','gold',gemm='gem',size=(.036,.030),shape='rhomb',h=.050,studs=10)
    # ---- vai phải đầu rồng, vai trái giáp lá
    for S in 'LR':
        big=S=='R'
        q,Sh=pauldron(b,[dict(r=(.146,.112,.120),el0=.58,el1=1.08,az=76,pt=.14,flare=.05,nv=7,mat='navy'),dict(r=(.144,.126,.134),el0=.32,el1=.84,az=84,pt=.20,flare=.07,up=.018,nv=7),dict(r=(.136,.144,.150),el0=-.14,el1=.54,az=90,pt=.28,flare=.10,up=.045,nv=12,tw=.011,fil=baroque(.5,.50,.40,asp=2.1),fr=.0028)],side=S,tilt=12);P+=q;w={'chest':.5,'sh'+S:.5};R3=(.136,.144,.150)
        for i,(az,L,k) in enumerate(((-52,.13,1),(-26,.20,1),(0,.26,1),(26,.21,1),(52,.14,1)) if big else ((-30,.12,1),(0,.17,1),(30,.13,1))):
            p=Sh(np.array([az*1.]),np.array([.34]),R3)[0]+Sh.Y*.012;d=nrm(Sh.X*.62+Sh.Y*.70+Sh.Z*math.sin(az*D2)*.55-A(0,0,.22));P.append(spike([p-d*.012,p+d*L*.35+Sh.Y*.014,p+d*L*.70-A(0,0,.018),p+d*L+Sh.Y*.030-A(0,0,.05)],.0165,.0125,'metal',edge='gold',n=16,ref=nrm(np.cross(d,Sh.Z)+Sh.Z*.1),w=w))
        if big: # mắt và nanh đầu rồng
            for az in(-34,34):p=Sh(np.array([az*1.]),np.array([.16]),R3,.10)[0]+Sh.X*.008;P+=gem(p,nrm(Sh.X+Sh.Z*math.sin(az*D2)),Sh.Y,.013,.008,'glow','gold','oval',w=w)
            for az in(-40,-24,-8,8,24,40):p=Sh(np.array([az*1.]),np.array([-.12]),R3,.10)[0];d=nrm(Sh.X*.45-Sh.Y);P.append(spike([p,p+d*.026,p+d*.052],.0075,.006,'edge',edge='edge',n=7,ref=Sh.Z,w=w))
        else:p=Sh(np.array([0.]),np.array([.60]),R3,.10)[0]+Sh.Y*.030;P+=gem(p,nrm(Sh.X+Sh.Y*.8),Sh.Y,.013,.018,'gem','gold','drop',w=w)
        P+=arm(b,S,claw=.012 if big else 0,spk=3,sp=.060,mat='metal',gemm='gem',flare=.020);P+=leg(b,S,mat='metal',gemm='gem',kspike=.055,flare=.020,cuffmat='navy');P+=cuffs(b,S,'fa',((.03,.06),),'navy','gold',.012,gemm=None)
    # ---- tà áo trắng lót lam, giáp hông
    y=Lv['hip']+.024;P+=panel(b,-19,19,y,.26,wid=1.05,tip=.14,flare=.14,nf=1.2,amp=.008,off=.034,seed=3,mat='cloth',lin='lining',nu=16,fil=baroque(.5,.42,.16,asp=.40))
    for s_ in(1,-1):
        P+=panel(b,min(s_*28,s_*96),max(s_*28,s_*96),y,.16,wid=1.10,tip=.20,flare=.34,back=.06,nf=2.2,amp=.015,seed=4,off=.022,nu=26,mat='cloth',lin='lining',shape='slant',side=s_)
        P+=tasset(b,s_*42,y+.030,L=.25,wd=18,off=.038,mat='metal',gemm='gem');P+=tasset(b,s_*78,y+.030,L=.23,wd=18,off=.036,mat='navy',flare=.22);P+=tasset(b,s_*112,y+.026,L=.19,wd=17,off=.034,mat='metal',flare=.26)
    P+=panel(b,100,260,y,.13,wid=1.2,tip=.18,flare=.40,back=.16,nf=3,amp=.018,seed=7,off=.018,nu=34,mat='cloth',lin='lining',shape='swallow')
    cp,_=cape(b,tip=.16,n=3,y1=.07,flare=.44,shape='swallow',mat='cape',lin='lining',spread=1.42,back=.16);P+=cp
    P+=furcollar(b,h,((Lv['sh']+.058,.020,30,1.0),(Lv['sh']+.040,.040,34,1.15),(Lv['sh']+.018,.058,34,1.2)))
    # ---- tóc trắng dài
    h.obstacle([q for q in P if q.name in('pec','gorget','backplate')]);P.append(h.cap(L_));HH=flows(h,L_,[(17,.98,.92,66),(15,1.04,1.05,84),(11,1.05,1.15,102)],bk,L=1.0,w=.0195,grav=.55,d0=lambda az,r_:A(math.sin(az*D2)*.30,.50-.18*r_,-1.0),wave=.010,wf=1.2,boff=.026)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(84,42,.96),(94,34,1.0),(106,20,1.0),(118,6,.98),(132,-6,.96),(148,-12,.96),(166,-16,.96),(100,50,1.04),(116,38,1.04),(134,24,1.04),(154,12,1.02),(174,6,1.0)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.22,-.2,-.7)),L,n=30,grav=.62,style=bk,off=.009+.006*(j>6),boff=.026,stiff=.45,wave=.010,wf=1.2,ph=j*1.3,stick=1.1,sl=.3);HH+=h.clump(h.push(C,.012),.0235,2)
        for az,el,L,w,x in((52,54,.44,.0135,.086),(64,50,.60,.0145,.094),(76,44,.50,.0125,.099)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.016,-.018,.014),H+A(s_*x,.030,.040),H+A(s_*(x+.006),-.070,.066),H+A(s_*(x-.004),-.18,.112),H+A(s_*(x+.010),-.30,.128),H+A(s_*(x+.002),-L-.02,.120)],28);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,[(-44,-.066,-.090,-.004,.0135),(-30,-.046,-.074,.036,.0135),(-16,-.026,-.050,.062,.0125),(-4,-.006,-.026,.074,.0115),(7,.012,.006,.080,.011),(20,.030,.044,.066,.0125),(33,.050,.074,.036,.0135),(46,.068,.090,-.006,.0135)]);P+=HH
    # sừng rồng bạc hai bên thái dương
    for s_ in(1,-1):
        p,d=h.scalp(s_*74,34);q=[p-d*.008,p+A(s_*.040,.026,-.030),p+A(s_*.074,.070,-.100),p+A(s_*.080,.090,-.180),p+A(s_*.066,.135,-.255)];P.append(spike(q,.0165,.0150,'edge',edge='gold',n=22,ref=A(0,1,0),w='head'))
        for t in(.10,.22,.34,.46,.58):C=cr(q,30);i=int(t*29);P.append(ring3(.0150*(1-t*.75),.0022,'gold',18,w='head',o=C[i],M=align(nrm(C[min(i+1,29)]-C[i]))))
        q2=[p+A(s_*.004,-.030,-.006),p+A(s_*.038,-.022,-.040),p+A(s_*.052,.0,-.100),p+A(s_*.044,.020,-.150)];P.append(spike(q2,.009,.008,'metal',edge='gold',n=14,ref=A(0,1,0),w='head'))
    c=facefn(f)(np.array([0.]),np.array([.098]),.010)[0];P+=gem(c,A(0,.25,1),A(0,1,0),.009,.015,'gem','gold','rhomb',w='head')
    for s_ in(1,-1):P.append(tube(facefn(f)(np.linspace(0,.066,14)*s_,.098-.020*np.linspace(0,1,14)**1.4,.009),.0026,'gold',raw_=True,k=6,w='head'))
    # ---- trường kiếm Nanh Rồng
    P+=sword(1.18,.036,'long',mat='steel',edge='edge',glow='glow',guard='wing',g=.21,gemm='gem');W='@weapon'
    for s_ in(1,-1):
        for i,(L,a) in enumerate(((.15,62),(.115,36),(.085,10))):d=A(s_*math.cos(a*D2),math.sin(a*D2),0);o=A(s_*.030,.115,0);P.append(spike([o,o+d*L*.5+A(0,.012,0),o+d*L+A(0,.032,0)],.0125,.006,'metal',edge='gold',n=12,ref=A(0,0,1),w=W))
    return P,M,dict(weapon=wnode('R'))
