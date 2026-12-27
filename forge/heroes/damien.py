from common import *
SEX='M';LIGHT=('#ffe8d8','#ff4a2a','#ff9a4a');META=dict(c1='#ff3a22',c2='#ffa050');BODY=dict(curlR=58,curlL=40,uni=1.075,shoulder=1.44,armT=1.42,chestx=1.27)
def build(b,D):
    f=Face(b,ear=.022,eyeh=.62,browang=.85,low=1.14,browth=1.5,tilt=.005,jaw=.004,cheek=.002);SK='#c2392c';Lv=levels(b);T=b.torso;H=f.H
    def marks(col,x,y,z,ax,fr,mix,mul):
        col=mul([.30,.10,.12],.75*np.exp(-((ax-.030-.10*(y-.02))/.0042)**2)*smooth(-.052,-.03,y)*smooth(.030,.012,y));col=mul([.28,.08,.10],.7*np.exp(-((ax-.0)/.0040)**2)*smooth(.085,.10,y));return mul([.45,.2,.2],.5*smooth(.06,.085,ax))
    P,M=face_parts(f,D,skin=SK,iris='#ffb020',iris2='#fff0a0',brow='#f4f0ee',line='#140406',pupil='slit',emit=3.2,fang=1,lips='#6a1418',blush=.0,contour=.8,shadow='#4a0810',shad=.9,fn=marks)
    mats(M,b,D,SK,main='#2a1c20',mainm=.95,mainr=.38,coat=.1,gold='#b8692c',goldr=.32,suit='#1a0c10',cloth='#3a0c12',lining='#8a1a14',cape='#2a0a10',gem='#ff4a1a',glow='#ff5a20',boot='#1c1014',glove='#2a1418',leather='#2c1614',iron=dict(c='#5a4c4c',metal=1,rough=.36,noise=.14,bscale=40),bone=dict(c='#2a1a1c',metal=.3,rough=.5,noise=.12),wing=dict(c='#5a0c12',rough=.5,spec=.5),vein=dict(c='#ff5a1a',rough=.4,emit=3.4,ec='#ff4a10'),claw=dict(c='#1a0e10',metal=.5,rough=.28))
    M['f_white']=pmat('f_white','#2a0608',0,.3,vcol=False)
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#a8a4b0','#f0eef4','#ffffff'));r=h.rg
    # ---- thân trần, tay quỷ
    P.append(muscles(nothigh(under(b,cuts=[lambda v:v[:,1]-(Lv['hip']+.045)],extra=lambda y,x,z,k:'bodyskin' if y>Lv['hip']+.045 and k[:2]!='ha' else None),b,.05,.1),b,1.15,2))
    F=lambda a,y,o=.004:T(np.array([float(a)]),np.array([float(y)]),o)[0];cy=Lv['chest'];wy=Lv['waist']
    # vết nứt dung nham trên ngực và bụng
    def crack(pts,w=.0042,o=.0095):q=np.array([F(a,y,o) for a,y in pts]);P.append(tube(cr(q,14),w,'vein',raw_=True,k=5,taper=lambda t:np.interp(t,[0,.3,1],[.5,1,.12]),w='body'))
    for s_ in(1,-1):
        crack([(3*s_,cy-.004),(16*s_,cy+.020),(24*s_,cy+.056),(38*s_,cy+.072)]);crack([(16*s_,cy+.020),(30*s_,cy+.012),(44*s_,cy+.030)],.0032);crack([(2*s_,cy-.020),(13*s_,cy-.060),(9*s_,cy-.105),(20*s_,cy-.150)]);crack([(13*s_,cy-.060),(34*s_,cy-.075),(46*s_,cy-.050)],.0032);crack([(20*s_,cy-.150),(12*s_,cy-.185),(26*s_,cy-.225)],.003);crack([(150*s_,cy+.05),(165*s_,cy-.01),(150*s_,cy-.08),(168*s_,cy-.15)])
    P+=gem(F(0,cy+.002,.012),A(0,.1,1),A(0,1,0),.022,.032,'gem','iron','rhomb',w='chest')
    for S in 'LR':
        k=1 if S=='L' else -1;U_,Fa=b.limbs['ua'+S],b.limbs['fa'+S]
        for L__,w_,pts in((U_,{'sh'+S:1.},[(70,.10),(96,.26),(72,.42),(98,.62)]),(U_,{'sh'+S:1.},[(96,.26),(126,.36),(118,.52)]),(Fa,{'el'+S:1.},[(80,.10),(100,.24),(76,.38)])):q=np.array([L__(np.array([a*1.]),np.array([t]),.003)[0] for a,t in pts]);P.append(tube(cr(q,12),.0036,'vein',raw_=True,k=5,taper=lambda t:np.interp(t,[0,.3,1],[.5,1,.12]),w=w_))
        # vai gai xương
        Sh=Shoulder(b,S,12);w={'chest':.4,'sh'+S:.6}
        q,_=pauldron(b,[dict(r=(.128,.104,.112),el0=.30,el1=.98,az=72,pt=.20,flare=.05,nv=8,mat='metal'),dict(r=(.122,.118,.126),el0=-.10,el1=.56,az=82,pt=.30,flare=.09,up=.030,nv=10,tw=.010)],side=S,tilt=12);P+=q
        for i,(az,L) in enumerate(((-44,.13),(-15,.20),(15,.20),(44,.13))):p=Sh(np.array([az*1.]),np.array([.34]),(.122,.118,.126))[0]+Sh.Y*.012;d=nrm(Sh.X*.75+Sh.Y*.75+Sh.Z*math.sin(az*D2)*.6);P.append(spike([p-d*.014,p+d*L*.4-Sh.Y*.010,p+d*L*.8+Sh.Y*.016,p+d*L+Sh.Y*.040],.020,.018,'claw',edge='glow' if 0 else 'claw',n=14,ref=nrm(np.cross(d,Sh.Z)+Sh.Z*.1),w=w))
        P+=arm(b,S,claw=.034,spk=3,sp=.075,mat='metal',gemm=None,flare=.020,rere=False,fmat='claw',fil=False);P+=leg(b,S,mat='metal',gemm=None,kspike=.080,flare=.022,fil=False,point=1.)
        # cùm cổ tay và xích đứt rủ theo trọng lực
        P+=cuffs(b,S,'fa',((.94,.105),),'iron','iron',.024,gemm=None);ha=b.j['ha'+S];o=Fa(np.array([90.]),np.array([.94]),.030)[0]
        for a in(20,90,160):q=Fa(np.array([a*1.]),np.array([.94]),.026)[0];n=nrm(q-(Fa.a+Fa.d*.94));P.append(lathe([(0,.004),(.0075,.003),(.009,-.004),(0,-.004)],'gold',10,o=q+n*.002,M=align(n),w={'el'+S:1.}))
        q0=Fa(np.array([250.]),np.array([.95]),.034)[0];C=np.array([q0+Fa.f*-0+(-Fa.f)*t for t in np.linspace(0,.40 if S=='R' else .30,12)]);P+=chainon(C,.050,.0072,.032,'iron',w={'sl'+S:1.},ref=Fa.x)
        if S=='R':
            c=C[-1]-Fa.f*.055;P.append(lathe([(0,.046),(.026,.038),(.044,.014),(.044,-.014),(.026,-.038),(0,-.046)],'iron',14,o=c,w={'slR':1.}))
            for v in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),(.6,.6,.6),(-.6,.6,.6),(.6,-.6,.6),(.6,.6,-.6),(-.6,-.6,.6),(-.6,.6,-.6),(.6,-.6,-.6),(-.6,-.6,-.6)):v=nrm(A(*v));P.append(spike([c+v*.036,c+v*.062,c+v*.092],.013,.013,'claw',n=6,ref=A(.3,.9,.2),w={'slR':1.}))
        else:P+=chainon(np.array([C[-1],C[-1]-Fa.f*.03]),.050,.0072,.032,'glow',w={'slL':1.},ref=Fa.x)
        P+=cuffs(b,S,'ua',((.70,.045),),'iron','iron',.014,gemm=None)
        # xích quấn tay
        q=U_(np.linspace(-40,620,60),np.linspace(.40,.92,60),.016);P+=chainon(q,.044,.0062,.029,'iron',ref=lambda p,U_=U_:nrm((p-U_.a)-U_.x*((p-U_.a)@U_.x)),w={'sh'+S:1.},n=10)
        # cùm cổ chân
        N_=b.limbs['sn'+S];P.append(plate(lambda u,v,N_=N_:N_(u*359.9,.80+.10*(v-.5),.030),'iron','iron',tw=.006,ht=.003,nu=28,nv=2,sides='tb',out=limb_out(N_),w={'kn'+S:1.},back=True,backmat='dark'))
    # ---- vòng cổ sắt, xích chéo thân
    P+=[plate(lambda u,v:T((u*360),Lv['neck']+.028+.044*(.5-v)-.016*np.cos(u*2*math.pi),.016),'iron','iron',tw=.006,ht=.003,nu=40,nv=3,sides='tb',out='y',w={'neck':.6,'chest':.4},back=True,backmat='dark')]
    for i in range(8):a=i*45+22;q=T(np.array([a*1.]),np.array([Lv['neck']+.028-.016*math.cos(a*D2)]),.018)[0];n=nrm(q*[1,0,1]-A(0,0,T.zc.mean() if 0 else 0));P.append(spike([q,q+n*.020,q+n*.042],.010,.010,'iron',n=6,ref=A(0,1,0),w={'neck':.6,'chest':.4}))
    rf=lambda p:nrm(p*[1,0,1])
    ring_=lambda a0,y0,a1,y1,o=.016,n=40:np.array([F(lerp(a0,a1,t),lerp(y0,y1,t)+.012*math.sin(t*math.pi*2)*0,o) for t in np.linspace(0,1,n)])
    P+=chainon(np.vstack([ring_(-52,Lv['sh']+.030,40,wy+.030),ring_(44,wy+.022,128,Lv['hip']+.05)]),.052,.0075,.034,'iron',ref=rf);P+=chainon(np.vstack([ring_(52,Lv['sh']+.030,-40,wy+.030),ring_(-44,wy+.022,-128,Lv['hip']+.05)]),.052,.0075,.034,'iron',ref=rf);P+=chainon(np.vstack([ring_(128,Lv['sh']+.02,232,wy+.02)]),.052,.0075,.034,'iron',ref=rf);P+=chainon(np.vstack([ring_(232,Lv['sh']+.02,128,wy+.02)]),.052,.0075,.034,'iron',ref=rf)
    C=cr([T(np.array([0.]),np.array([Lv['neck']+.0]),.026)[0],T(np.array([0.]),np.array([Lv['sh']+.02]),.020)[0],F(0,cy+.050,.016)],12);P+=chainon(C,.046,.0068,.030,'iron',w='chest')
    # ---- đai mặt quỷ, váy rách
    P+=belt(b,'leather','iron',gemm=None,h=.066,studs=14);c=T(np.array([0.]),np.array([Lv['hip']+.030]),.030)[0]
    P.append(plate(lambda u,v:c+np.stack([(u-.5)*.118*(1-.55*np.clip(v,0,1)**2),(.5-v)*.112,-.040*(u*2-1)**2+.010*np.sin(np.clip(v,0,1)*math.pi)],-1),'iron','gold',tw=.005,ht=.003,nu=14,nv=10,out=A(0,0,1),ku=(.5,),crease=[('u',.5,.008,.2)],w='hips'))
    for s_ in(1,-1):P+=gem(c+A(s_*.026,.012,.012),A(s_*.2,.1,1),A(0,1,0),.013,.0075,'glow','iron','oval',w='hips');P.append(spike([c+A(s_*.040,.044,.0),c+A(s_*.078,.072,.010),c+A(s_*.092,.118,.012)],.013,.012,'claw',n=10,ref=A(0,0,1),w='hips'));P.append(spike([c+A(s_*.022,-.020,.012),c+A(s_*.024,-.044,.016),c+A(s_*.018,-.066,.012)],.007,.006,'bone',n=6,ref=A(0,0,1),w='hips'))
    y=Lv['hip']+.020;P+=panel(b,-17,17,y,.30,wid=1.05,tip=.18,flare=.12,nf=1.2,amp=.010,off=.030,seed=3,mat='cloth',lin='lining',nu=16,trim='gold')
    for s_ in(1,-1):
        for j,(a0,a1,y1,tp,sd) in enumerate(((22,52,.40,.22,1),(48,84,.30,.26,2),(80,120,.24,.24,5))):P+=panel(b,min(s_*a0,s_*a1),max(s_*a0,s_*a1),y,y1,wid=1.05,tip=tp,flare=.26+.05*j,back=.04*j,nf=1.6,amp=.016,seed=sd+j,off=.018+.004*(j%2),nu=16,mat='cloth',lin='lining',trim='gold',tw=.006)
        P+=tasset(b,s_*50,y+.030,L=.21,wd=17,off=.036,mat='metal',fil=False);P+=tasset(b,s_*88,y+.030,L=.18,wd=18,off=.034,mat='metal',flare=.22,fil=False)
    P+=panel(b,116,244,y,.22,wid=1.15,tip=.24,flare=.34,back=.12,nf=3,amp=.018,seed=7,off=.018,nu=32,mat='cloth',lin='lining',shape='bat')
    # ---- tóc trắng ngắn dựng
    P.append(h.cap(L_));HH=[]
    for ring,(nn,L,w,azm) in enumerate([(13,.075,.0165,66),(14,.095,.019,92),(12,.105,.021,118),(9,.105,.022,150)]):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm;yl=L_(abs(az));best=None
            for el in np.arange(-10,88,2):
                p,d=h.scalp(az,el)
                if p[1]-h.H[1]>yl+ring*.024+.003:best=(p,d);break
            if best is None:continue
            p,d=best;sw=A(.28 if ring<2 else .12,0,0);u=nrm(d*.65+A(0,.85,-.35)+sw+A(r.uniform(-.2,.2),0,0));L2=L*r.uniform(.8,1.25);C=cr([p-d*.004,p+u*L2*.40+d*.010,p+u*L2*.74-A(0,.004,.0)+d*.016,p+u*L2+d*.010-A(0,.010,.0)],12);HH+=h.clump(C,w,1,sway=False)
    for ring,(e0,nn,L,w) in enumerate(((58,9,.105,.022),(38,11,.105,.021),(18,11,.10,.020),(-2,9,.09,.018),(-18,7,.075,.016))):
        for i in range(nn):az=180+(i-(nn-1)/2)/((nn-1)/2)*(76-6*ring);p,d=h.scalp(az if az<180 else az-360,e0);u=nrm(d*.70+A(0,.45-.40*ring,-.30)+A(r.uniform(-.2,.2),0,0));L2=L*r.uniform(.85,1.2);C=cr([p-d*.004,p+u*L2*.4+d*.010,p+u*L2*.75+A(0,-.010*ring,0)+d*.012,p+u*L2+A(0,-.018*ring,0)],10);HH+=h.clump(C,w,1,sway=False)
    HH+=bangs(h,f,[(-40,-.060,-.080,.030,.0125),(-24,-.034,-.060,.056,.0125),(-8,-.010,-.034,.072,.012),(10,.016,.030,.086,.011),(28,.044,.062,.070,.012),(44,.066,.084,.040,.012)],off=.010);P+=HH
    # ---- sừng lớn
    for s_ in(1,-1):
        p,d=h.scalp(s_*50,48);q=[p-d*.016,p+A(s_*.040,.045,-.002),p+A(s_*.098,.075,-.012),p+A(s_*.140,.135,.004),p+A(s_*.128,.215,.050),p+A(s_*.092,.268,.082)];C=cr(q,40);P.append(spike(q,.0245,.0225,'claw',n=26,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.12,.6,1],[1.05,1.,.62,.02])))
        for t in np.linspace(.08,.72,10):i=int(t*39);P.append(ring3(.0245*np.interp(t,[0,.12,.6,1],[1.05,1.,.62,.02])*1.02,.0032,'claw',16,w='head',o=C[i],M=align(nrm(C[i+1]-C[i]))))
        P.append(tube(C[4:33]+A(0,0,.021)*np.linspace(1,.45,29)[:,None],.0028,'vein',raw_=True,k=5,taper=lambda t:np.interp(t,[0,.2,1],[.4,1,.1]),w='head'))
        P.append(plate(lambda u,v,i=9:C[i]+(align(nrm(C[i+1]-C[i]))@np.stack([np.cos(u*2*math.pi)*.0275,(v-.5)*.020,np.sin(u*2*math.pi)*.0275],-1)[...,None])[...,0] if 0 else np.stack([C[i][0]+0*u,C[i][1]+0*u,C[i][2]+0*u],-1)+(np.stack([np.cos(u*2*math.pi)*.0275,(v-.5)*.022,np.sin(u*2*math.pi)*.0275],-1)@align(nrm(C[i+1]-C[i])).T),'iron','gold',tw=.003,ht=.0016,nu=24,nv=2,sides='tb',out=('c',*C[9]),w='head'))
    # ---- đuôi quỷ, cánh giải phong (ẩn tới khi dùng tuyệt kỹ)
    tb=A(0,Lv['hip']+.02,-.11);C=cr([tb,tb+A(0,-.05,-.20),tb+A(.06,-.28,-.40),tb+A(.16,-.52,-.46),tb+A(.26,-.56,-.28)],30);W='@tail0';P.append(tube(C,.026,'claw',raw_=True,k=10,taper=lambda t:np.interp(t,[0,.1,1],[1.1,1,.28]),w=W))
    for i in range(3,27,3):P.append(spike([C[i],C[i]+A(0,.022,-.012)*(1-i/40),C[i]+A(0,.040,-.030)*(1-i/40)],.012*(1-i/40),.010,'claw',n=6,ref=nrm(C[i+1]-C[i]),w=W))
    e=C[-1];d=nrm(C[-1]-C[-3]);P.append(spike([e-d*.01,e+d*.07,e+d*.16],.046,.010,'claw',edge='vein',n=12,ref=A(0,1,0),w=W,prof=lambda t:np.interp(t,[0,.12,.35,1],[.25,.95,1,0])))
    for i,(R_,yy,tl) in enumerate(((.60,-.06,.30),(.70,.05,-.36))):
        W=f'@ring{i}';a=np.linspace(.0,2*math.pi*(.93 if i else .90),90);C=np.stack([np.cos(a)*R_,np.sin(a)*R_,.02*np.sin(a*5)],1);P+=chainon(C,.098,.0125,.058,'iron',ref=lambda p:nrm(p*[1,1,0]),w=W,n=10)
        for e_,e2 in((0,2),(-1,-3)):P+=chainon(np.array([C[e_],C[e_]+(C[e_]-C[e2])*.7]),.098,.0125,.058,'glow',ref=lambda p:nrm(p*[1,1,0]),w=W,n=10)
    ND=dict(ring0=dict(parent='hips',local=1,pos=[0,.10,0],rot=[math.pi/2+.30,0,.0],anim='spin',sp=.35),ring1=dict(parent='hips',local=1,pos=[0,.20,0],rot=[math.pi/2-.13,.12,0],anim='spin',sp=-.28),tail0=dict(parent='hips',pivot=tb.tolist(),anim='tail',i=0,n=1))
    for k in(1,-1):o=A(k*.050,Lv['chest']+.040,-.110);s_='L' if k>0 else 'R';P+=batwing(o,k,'@uwing'+s_,1.28,bone='bone',tipm='claw');ND['uwing'+s_]=dict(parent='chest',pivot=o.tolist(),anim='flap',side=k,hide=1)
    return P,M,ND
