from more import *
from nezha import flamep
SEX='M';LIGHT=('#ffeadc','#ff5a1a','#ff2a2a');META=dict(c1='#ff6a1a',c2='#ffc04a');BODY=dict(curlR=62,curlL=30,uni=1.07,shoulder=1.36,armT=1.20,chestx=1.18)
def build(b,D):
    f=Face(b,eyeh=.74,browang=.50,low=1.10,tilt=.0050,jaw=.003);SK='#e8b896';Lv=levels(b);T=b.torso;H=f.H
    def marks(col,x,y,z,ax,fr,mix,mul):
        # vết sẹo dung nham bên má trái
        k=0*x
        for x0,y0,x1,y1,w in((.030,.052,.046,-.006,.0020),(.046,-.006,.040,-.040,.0016),(.040,.020,.056,.012,.0013)):
            t=np.clip(((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1);d=np.hypot(x-(x0+t*(x1-x0))-.0018*np.sin(y*420),y-(y0+t*(y1-y0)));k=np.maximum(k,np.exp(-(d/(w*(1.15-.6*t)))**2))
        k=k*(z>-.03);c=np.array([1.,.42,.08]);return col*(1-k[...,None])+c*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#ff8a10',iris2='#ffe070',brow='#3a0c0a',line='#180606',emit=1.9,pupil='slit',lips='#a85a48',blush=.10,contour=.62,shadow='#8a3420',shad=.42,fn=marks)
    mats(M,b,D,SK,main='#1c1012',mainm=.95,mainr=.24,coat=.7,gold='#e8923a',goldr=.2,suit='#140a0c',cloth='#5a0a10',lining='#ff6a1a',cape='#2a080c',gem='#ff5a10',glow='#ff7a1e',boot='#180c0e',glove='#1a0c0e',leather='#2a1210',crim=dict(c='#8a0e14',metal=.92,rough=.24,coat=.7,noise=.08),lava=dict(c='#ff5a10',rough=.4,emit=2.3,ec='#ff3a06'),fire1=dict(c='#ff6a14',rough=.4,emit=1.0,ec='#ff4a08'),fire2=dict(c='#ffd86a',rough=.4,emit=1.3,ec='#ffb030'),horn=dict(c='#1a0e0c',metal=.5,rough=.3,coat=.5))
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#1c0406','#8c1410','#ff6a1c',streak=.30));bk=lambda p,t:A(0,0,-.40*(1-t)**2);r=h.rg
    P.append(nothigh(under(b),b,.05,.1));P+=chest(b,mat='metal',ab=4,abmat='crim',gemm='gem',gshape='rhomb',gsize=(.022,.038),pk='s');P+=neckguard(b,'crim','gold',h=.056,gemm=None)
    # khe nứt dung nham trên giáp ngực
    rr=np.random.default_rng(5)
    for s_ in(1,-1):
        for i in range(5):
            a0,y0=12+13*i,Lv['chest']+.045-.012*i;pts=[(a0,y0)]
            for q in range(7):pts.append((pts[-1][0]+rr.uniform(-5,7),pts[-1][1]-rr.uniform(.008,.017)))
            p=np.array(pts);P.append(tube(T(p[:,0]*s_,p[:,1],.0245-.0008*i),.0021,'lava',raw_=True,k=5,taper=lambda t:np.interp(t,[0,.3,1],[.4,1,.2]),w='body'))
    # vảy rồng sườn
    for s_ in(1,-1):
        for j in range(5):
            y=Lv['chest']-.080-j*.034
            for i in range(3):
                a=(62+i*15+(j%2)*7)*s_;c=T(np.array([a]),np.array([y]),.012)[0];n=nrm(c*[1,0,1]);sd=nrm(np.cross(A(0,1,0),n));g=lambda u,v,c=c,n=n,sd=sd:c+sd*((u-.5)*.042*np.sqrt(np.clip(1-(np.clip(v,0,1)*.96)**3,0,1)))[...,None]+A(0,-1,0)*((v-.3)*.050)[...,None]+n*(.003+.006*np.sin(np.clip(u,0,1)*math.pi)+.008*v)[...,None];P.append(plate(g,'crim' if (i+j)%2 else 'metal','gold',tw=.0030,ht=.0014,th=.0025,nu=8,nv=6,sides='blr',out=n,w='body',name='scale'))
    P+=belt(b,'leather','gold',gemm='gem',size=(.040,.034),shape='rhomb',h=.054,studs=10)
    for S in 'LR':
        big=S=='L'
        q,Sh=pauldron(b,[dict(r=(.150,.116,.124),el0=.58,el1=1.08,az=76,pt=.16,flare=.05,nv=7,mat='crim'),dict(r=(.148,.130,.138),el0=.30,el1=.84,az=84,pt=.22,flare=.08,up=.020,nv=7),dict(r=(.140,.148,.154),el0=-.16,el1=.54,az=90,pt=.32,flare=.12,up=.055,nv=12,tw=.011,fil=baroque(.5,.50,.40,asp=2.1),fr=.0030,fmat='lava')],side=S,tilt=12);P+=q;w={'chest':.5,'sh'+S:.5};R3=(.140,.148,.154)
        for i,(az,L) in enumerate(((-54,.14),(-28,.22),(0,.30),(28,.23),(54,.15)) if big else ((-34,.14),(0,.20),(34,.15))):
            p=Sh(np.array([az*1.]),np.array([.34]),R3)[0]+Sh.Y*.012;d=nrm(Sh.X*.62+Sh.Y*.80+Sh.Z*math.sin(az*D2)*.55-A(0,0,.18));P.append(spike([p-d*.012,p+d*L*.35+Sh.X*.016,p+d*L*.70+Sh.X*.010,p+d*L-Sh.X*.030+Sh.Y*.02],.0190,.0150,'horn',edge='lava',n=16,ref=nrm(np.cross(d,Sh.Z)+Sh.Z*.1),w=w))
        if big:
            for az in(-34,34):p=Sh(np.array([az*1.]),np.array([.16]),R3,.12)[0]+Sh.X*.008;P+=gem(p,nrm(Sh.X+Sh.Z*math.sin(az*D2)),Sh.Y,.016,.009,'glow','gold','oval',w=w)
            for az in(-44,-30,-15,0,15,30,44):p=Sh(np.array([az*1.]),np.array([-.13]),R3,.12)[0];d=nrm(Sh.X*.45-Sh.Y);P.append(spike([p,p+d*.032,p+d*.062],.0085,.0070,'edge',edge='edge',n=7,ref=Sh.Z,w=w))
        else:p=Sh(np.array([0.]),np.array([.60]),R3,.10)[0]+Sh.Y*.030;P+=gem(p,nrm(Sh.X+Sh.Y*.8),Sh.Y,.014,.020,'gem','gold','drop',w=w)
        P+=arm(b,S,claw=.026,spk=3,sp=.075,mat='metal',gemm='gem',flare=.024);P+=leg(b,S,mat='metal',gemm='gem',kspike=.070,flare=.022,cuffmat='crim');P+=cuffs(b,S,'fa',((.03,.06),),'crim','gold',.012,gemm=None);P+=cuffs(b,S,'ua',((.70,.045),),'crim','gold',.008,gemm=None)
        Fa=b.limbs['fa'+S]
        for q in range(3):a=np.linspace(30,150,12)+q*3;t=.18+.20*q+.045*np.sin(np.linspace(0,9,12)+q);P.append(tube(Fa(a,t,.0225),.0019,'lava',raw_=True,k=5,w={'el'+S:1.}))
    y=Lv['hip']+.024;P+=panel(b,-19,19,y,.24,wid=1.05,tip=.18,flare=.14,nf=1.2,amp=.008,off=.034,seed=3,mat='cloth',lin='lining',nu=16,fil=baroque(.5,.42,.16,asp=.40))
    for s_ in(1,-1):
        P+=tatter(b,min(s_*28,s_*98),max(s_*28,s_*98),y,.16,wid=1.10,tip=.20,flare=.34,back=.06,nf=2.2,amp=.015,seed=4,off=.022,nu=26,mat='cloth',lin='lining',trim='gold')
        P+=tasset(b,s_*42,y+.030,L=.27,wd=18,off=.038,mat='metal',gemm='gem');P+=tasset(b,s_*78,y+.030,L=.25,wd=18,off=.036,mat='crim',flare=.22);P+=tasset(b,s_*112,y+.026,L=.20,wd=17,off=.034,mat='metal',flare=.26)
    P+=tatter(b,100,260,y,.12,wid=1.2,tip=.20,flare=.40,back=.16,nf=3,amp=.018,seed=7,off=.018,nu=34,mat='cloth',lin='lining',trim='gold')
    cp,_=cape(b,tip=.20,n=6,y1=.06,flare=.46,shape='bat',mat='cape',lin='lining',spread=1.46,back=.18);P+=cp;P+=collar(b,h=.13,a0=58,fl=.05,mat='cape',lin='lining')
    # ---- tóc lửa chải ngược
    h.obstacle([q for q in P if q.name in('pec','gorget','backplate','collar')]);P.append(h.cap(L_));HH=flows(h,L_,[(17,.98,.92,66),(15,1.04,1.05,84),(11,1.05,1.15,102)],bk,L=.46,w=.0200,grav=.24,d0=lambda az,r_:A(math.sin(az*D2)*.35,.85-.18*r_,-1.0),wave=.012,wf=1.4,boff=.040)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(84,42,.40),(96,30,.44),(110,14,.42),(124,0,.40),(140,-10,.38),(158,-16,.36),(100,50,.48),(118,36,.48),(136,22,.46),(156,8,.44),(176,2,.42)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.40,.10,-.8)),L,n=24,grav=.34,style=bk,off=.012+.006*(j>5),boff=.040,stiff=.5,wave=.014,wf=1.4,ph=j*1.3,stick=.8,sl=.3);HH+=h.clump(h.push(C,.012),.0215,2)
        for az,el,L,w,x in((56,52,.17,.0125,.088),(70,46,.21,.0130,.096)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.018,-.012,.016),H+A(s_*x,.035,.044),H+A(s_*(x+.010),-.045,.060),H+A(s_*(x-.002),-L*.8,.092),H+A(s_*(x+.022),-L,.100)],20);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,[(-40,-.064,-.096,.010,.0135),(-24,-.044,-.080,.042,.0130),(-10,-.020,-.052,.064,.0120),(18,.034,.056,.070,.0120),(34,.054,.086,.040,.0135)]);P+=HH
    # sừng đen cong, ngọn cháy
    for s_ in(1,-1):
        p,d=h.scalp(s_*62,44);q=[p-d*.008,p+A(s_*.050,.050,-.004),p+A(s_*.090,.125,-.040),p+A(s_*.076,.210,-.070),p+A(s_*.030,.275,-.060)];C=cr(q,30);P.append(spike(q,.0205,.0190,'horn',edge='horn',n=26,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.3,.7,1],[1,.86,.5,0])))
        P.append(spike(C[17:],.0100,.0095,'lava',edge='lava',n=14,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.3,1],[1.15,.8,0])))
        for t in(.08,.20,.32,.44):i=int(t*29);P.append(ring3(.0205*(1-t*.55),.0026,'gold',18,w='head',o=C[i],M=align(nrm(C[min(i+1,29)]-C[i]))))
        q2=[p+A(s_*.012,-.034,-.010),p+A(s_*.050,-.018,-.030),p+A(s_*.070,.016,-.078),p+A(s_*.062,.050,-.120)];P.append(spike(q2,.010,.009,'horn',edge='lava',n=14,ref=A(0,1,0),w='head'))
    c=facefn(f)(np.array([0.]),np.array([.104]),.011)[0];P+=gem(c,A(0,.25,1),A(0,1,0),.010,.017,'gem','gold','rhomb',w='head')
    for s_ in(1,-1):P.append(tube(facefn(f)(np.linspace(0,.070,14)*s_,.104-.020*np.linspace(0,1,14)**1.4,.009),.0030,'gold',raw_=True,k=6,w='head'))
    # ---- đại đao Viêm Long
    st,y1=staff(1.86,.0145,'leather','gold',base=.44,rings=6);P+=st;W='@weapon'
    P.append(lathe([(.014,-.06),(.028,-.035),(.036,0),(.026,.025),(.014,.05)],'gold',22,o=(0,y1,0),w=W));C=[[0,y1+.01,0],[.0,y1+.16,-.012],[0,y1+.34,.010],[0,y1+.50,.072],[0,y1+.585,.150]]
    P.append(spike(C,.066,.0120,'metal',edge='edge',n=30,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.08,.22,.45,.75,1],[.32,.62,.92,1.10,.74,0])));CC=cr(C,30)
    P.append(tube(CC[2:25]+A(0,0,.004),.0060,'lava',raw_=True,k=6,taper=lambda t:np.interp(t,[0,.2,1],[.6,1,.3]),w=W))
    for i,(t,L) in enumerate(((.18,.10),(.34,.13),(.50,.12))):p=CC[int(t*29)]-A(0,0,.052);P.append(spike([p+A(0,0,.02),p+A(0,.03,-.05),p+A(0,.09,-L)],.022,.008,'crim',edge='lava',n=10,ref=A(1,0,0),w=W))
    for i in range(3):p=CC[8+i*6]-A(0,0,.058);P+=flamep(p,[0,.75,-1.],.15-.02*i,.022,W,ref=A(1,0,0))
    for s_ in(1,-1):P+=gem(A(s_*.030,y1+.0,0),A(s_,0,0),A(0,1,0),.013,.020,'gem','gold','rhomb',w=W)
    return P,M,dict(weapon=wnode('R',staff=True))
