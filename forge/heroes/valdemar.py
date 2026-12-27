from kit2 import *
SEX='M';META=dict(c1='#a94bff',c2='#ff3a5a');BODY=dict(curlR=60)
def build(b,D):
    f=Face(b,ear=.016,eyeh=.74,tilt=.006,browang=.5,smile=.15);SK='#efe0e2';Lv=levels(b)
    P,M=face_parts(f,D,skin=SK,iris='#e0203c',iris2='#ffb0a0',brow='#6a6078',line='#1c0a18',pupil='slit',emit=.6,lips='#a04058',shad=.75,shadow='#7a3a6a',blush=.06,contour=.62,warm=[.74,.50,.60])
    # ---- vật liệu
    M.update(metal=pmat('metal','#3a1266',.92,.27,noise=.08,bscale=35,coat=.6),gold=pmat('gold','#f0b450',1,.24,noise=.07,bscale=50),dark2=pmat('dark2','#1a0c2c',.85,.34,coat=.4),dark=pmat('dark','#120a1c',.3,.5),suit=pmat('suit','#1c1128',0,.48,spec=.5,bump=.35,bscale=420),glove=pmat('glove','#171020',0,.42,bump=.3,bscale=420),boot=pmat('boot','#160e20',0,.36,spec=.6,bump=.2,bscale=350),gem=pmat('gem','#ff1034',0,.05,emit=2.2,ec='#ff0a2c',coat=1),cape=pmat('cape','#2c0f4a',0,.62,sheen=.15),lining=pmat('lining','#b0102e',0,.45,sheen=.3),cloth=pmat('cloth','#3a1068',0,.55,sheen=.12),lace=pmat('lace','#f3ecf4',0,.7,sheen=.4),leather=pmat('leather','#24142e',0,.42,bump=.3,bscale=300),bodyskin=pmat('bodyskin','#fff',0,.45,tex=skin_tex(b,D+'/body.png',SK),vcol=False),wing=pmat('wing','#3a1458',0,.45,spec=.5),bone=pmat('bone','#1a0f26',.6,.35),glow=pmat('glow','#ff2a4a',0,.3,emit=3,ec='#ff1840'),steel=pmat('steel','#c8d0dc',1,.18,noise=.05),edge=pmat('edge','#eef4ff',1,.10),vein=pmat('vein','#ff2a5a',0,.4,emit=2.5,ec='#ff1c50'))
    P.append(bodyparts(b,lambda y,x,z,k:'bodyskin' if (k in('neck','head') or y>Lv['neck']-.012) and x<.12 else 'glove' if k[:2]=='ha' else 'suit'))
    # ---- giáp thân
    P+=chest(b,ribs=4,ab=3,abmat='dark2',gemm='gem',gshape='rhomb',gsize=(.019,.033));P+=neckguard(b,'metal','gold',h=.040)
    # nơ ren trắng + ghim ngọc
    T=b.torso
    P+=gem(T(np.array([0.]),np.array([Lv['neck']+.006]),.030)[0],A(0,.25,1),A(0,1,0),.014,.018,'gem','gold','oval',w='chest')
    # cánh dơi vàng xoè quanh ngọc ngực
    c0=T(np.array([0.]),np.array([(Lv['sh']+.05+Lv['chest']-.045)/2+.012]),.030)[0]
    for s_ in(1,-1):
        for L,an,cv in((.105,28,.03),(.088,4,.018),(.066,-22,.006),(.075,58,.03)):
            d=A(s_*math.cos(an*D2),math.sin(an*D2),0);q=[c0+d*.022,c0+d*L*.55+A(0,cv,.0),c0+d*L+A(0,cv*.3,0)];q=[A(x[0],x[1],T(np.array([math.degrees(math.atan2(x[0],.10))]),np.array([x[1]]),.030)[0][2]) for x in q];P.append(spike(q,.0085,.0055,'gold',n=12,ref=A(0,0,1),w='chest'))
    P+=belt(b,'leather','gold',gemm='gem',size=(.032,.027),shape='rhomb')
    # ---- vai ba lớp + gai cánh dơi
    for S in 'LR':
        fl=dict(fil=baroque(.5,.50,.40,asp=2.1),fr=.0027)
        q,Sh=pauldron(b,[dict(r=(.134,.106,.112),el0=.62,el1=1.10,az=74,pt=.16,flare=.05,nv=7,mat='metal'),dict(r=(.130,.116,.122),el0=.40,el1=.86,az=80,pt=.20,flare=.07,up=.018,nv=7),dict(r=(.122,.130,.136),el0=-.12,el1=.56,az=88,pt=.24,flare=.10,up=.040,nv=11,tw=.011,**fl)],side=S,tilt=12);P+=q;k=Sh.k;w={'chest':.5,'sh'+S:.5}
        for i,(az,L,cu) in enumerate(((-34,.20,.10),(0,.27,.12),(34,.17,.08))):
            p=Sh(np.array([az*1.]),np.array([.30]),(.122,.130,.136))[0]+Sh.Y*.010;d=nrm(Sh.X*.62+Sh.Y*.78+Sh.Z*math.sin(az*D2)*.35);P.append(spike([p-d*.012,p+d*L*.35+Sh.X*cu*.18,p+d*L*.72+Sh.Y*cu*.30,p+d*L*.92+Sh.Y*cu*1.1-Sh.X*cu*.25],.017,.0115,'metal',edge='gold',n=18,ref=nrm(np.cross(d,Sh.Z)+Sh.Z*.1),w=w))
        p=Sh(np.array([0.]),np.array([.62]),(.122,.130,.136),.10)[0]+Sh.Y*.030+Sh.X*.012;P+=gem(p,nrm(Sh.X+Sh.Y*.8),Sh.Y,.012,.017,'gem','gold','drop',w=w)
        P+=arm(b,S,claw=.022,spk=3,sp=.065);P+=leg(b,S,gemm='gem')
    P+=sword(.98,.019,'rapier',mat='steel',edge='edge',glow='glow',guard='swept',g=.2)
    # ---- tà áo + áo choàng
    y=Lv['hip']+.020
    for s_ in(1,-1):
        P+=panel(b,s_*14 if s_>0 else -58,58 if s_>0 else -14,y,.40,wid=1.05,tip=.16,flare=.34,nf=1.6,amp=.012,seed=2,tipx=.35*s_,off=.024,nu=18)
        P+=panel(b,min(s_*50,s_*112),max(s_*50,s_*112),y+.004,.30,wid=1.15,tip=.20,flare=.42,back=.10,nf=2.2,amp=.016,seed=5,off=.020,nu=22)
        P+=tasset(b,s_*46,y+.030,L=.25,wd=17,off=.034,gemm='gem');P+=tasset(b,s_*82,y+.026,L=.21,wd=17,off=.034,flare=.24)
    P+=panel(b,112,248,y,.24,wid=1.2,tip=.22,flare=.40,back=.16,nf=3,amp=.018,seed=7,off=.018,shape='swallow',nu=34)
    cp,_=cape(b,tip=.13,n=5,y1=.13);P+=cp;P+=collar(b,h=.175,pt=.055)
    # ---- cánh dơi
    for k in(1,-1):
        o=A(k*.045,Lv['chest']+.045,-.115);X=lambda x,y,z:A(o[0]+k*x,o[1]+y,o[2]-z);W='@wing'+('L' if k>0 else 'R')
        el=X(.20,.30,.13);wr=X(.42,.50,.10);tips=[X(.98,.40,.02),X(.92,.10,.06),X(.72,-.16,.10),X(.44,-.30,.12)]
        P.append(tube([o,X(.10,.12,.09),el],.018,'bone',n=10,k=8,taper=lambda t:1-.35*t,w=W));P.append(tube([el,X(.30,.44,.13),wr],.0125,'bone',n=10,k=8,w=W));P.append(spike([wr,wr+A(k*.02,.06,.01),wr+A(k*.055,.115,.05)],.012,.010,'gold',n=8,w=W,ref=A(0,0,1)))
        F=[]
        for i,tp in enumerate(tips):
            m=(wr+tp)/2+A(k*[.05,.07,.06,.03][i],[.10,.05,.02,-.01][i],-.03);C=cr([wr,m,tp],16);F.append(C);P.append(tube(C,.0085,'bone',raw_=True,k=6,taper=lambda t:1-.75*t,w=W));P.append(spike([C[-2],C[-1],C[-1]+nrm(C[-1]-C[-3])*.05],.006,.005,'gold',n=6,w=W))
        root=[wr+(el-wr)*t for t in np.linspace(0,1,8)]+[el+(o-el)*t for t in np.linspace(.12,1,8)];F.append(np.array(root))
        for i in range(4):
            c1,c2=Curve(F[i]),Curve(F[i+1])
            def g(u,v,c1=c1,c2=c2,i=i):
                a,b_=c1(v),c2(v);s=np.sin(u*math.pi)[...,None];hem=(.16 if i<3 else .12)*(v**6)[...,None]*s;m=a*(1-u[...,None])+b_*u[...,None];return m-(m-wr)*hem+A(0,0,-.030)*s*v[...,None]
            P.append(plate(g,'wing','vein' if 0 else 'bone',tw=.004,ht=.0015,th=.002,nu=14,nv=16,out=A(0,0,1),back=True,backmat='wing',w=W,sides='b',name='wingm'))
            rr=np.random.default_rng(i+3)
            for q in range(3):
                x=rr.uniform(.2,.8);u=x+np.cumsum(rr.normal(0,.035,12));v=np.linspace(.12,rr.uniform(.6,.9),12);P+=filig(g,[np.stack([np.clip(u,.03,.97),v],1)],r=.0022,h=.0035,mat='vein',out=A(0,0,1),w=W)
    # ---- tóc bạc vuốt ngược
    h=Hair(b,f);h.obstacle([q for q in P if q.name in('pec','gorget','lace')]);line=lambda a:np.interp(a,[0,12,28,45,62,74,84,104,116,150,180],[.112,.126,.130,.122,.096,.085,.112,.112,.03,-.02,-.035]);H=[h.cap(line)];r=h.rg;back=lambda p,t:A(0,0,-.42*(1-t)**2)
    for ring,(nn,L,w) in enumerate([(17,.50,.0165),(14,.54,.019),(10,.52,.020)]):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*[66,80,100][ring];yl=line(abs(az));best=None
            for el in np.arange(6,88,2):
                p,d=h.scalp(az,el)
                if p[1]-h.H[1]>yl+ring*.022+.003:best=(p,d);break
            if best is None:continue
            p,d=best;dr=nrm(A(math.sin(az*D2)*.35,.75-.3*ring,-.8));C=h.flow(p-d*.003,dr,L*r.uniform(.85,1.12),n=26,grav=.42,style=back,off=.008+.0055*(2-ring)*(1 if abs(az)<60 else .7),boff=.045,stiff=.5,wave=.007,wf=1.1,ph=r.uniform(0,6),stick=1.1,sl=.42);H+=h.clump(C,w*r.uniform(.95,1.2),2)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(86,40,.46),(96,32,.46),(108,18,.44),(120,4,.42),(132,-8,.42),(146,-14,.42),(160,-18,.42),(174,-20,.42),(100,48,.50),(114,38,.50),(130,26,.50),(148,16,.48),(168,8,.48)]):
            p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.12,.0,-.95)),L*r.uniform(.9,1.1),n=24,grav=.6,style=back,off=.008+.006*(j>7),boff=.045,stiff=.5,wave=.007,wf=1.1,ph=r.uniform(0,6),stick=1.1,sl=.4);H+=h.clump(C,.0185,2)
    for (az,el,L,w,x) in[(8,58,.26,.0095,.95),(-11,58,.23,.0085,-1.05),(16,60,.18,.0062,1.35),(-20,60,.16,.0055,-1.45),(4,58,.11,.0045,.6)]:
        p,d=h.scalp(az,el);C=h.flow(p,nrm(A(x*.45,.55,1)),L,n=26,grav=.55,off=.012,stiff=.62,style=lambda p,t,x=x:A(x*.10*(1-t),0,.10*(1-t)));H.append(h.lock(C,w,sway=False))
    for s_ in(1,-1):
        for az,el,L,w in((78,46,.37,.0115),(70,52,.31,.0090),(84,36,.27,.0100)):
            p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.018,-.02,.004),h.H+A(s_*.094,.02,.018),h.H+A(s_*.108,-.08,.045),h.H+A(s_*(.122-.02*(az>80)),-.17,.118),h.H+A(s_*.112,-L+.03,.158),h.H+A(s_*.124,-L-.03,.166)],26);C=h.push(C,.010);H+=h.clump(C,w,2)
    P+=H;M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#b4aecb','#eeeaf6','#ffffff'))
    from common import wnode
    return P,M,dict(weapon=wnode('R',False),wingL=dict(parent='chest',pivot=(b.torso(0,0)*0+A(.045,Lv['chest']+.045,-.115)).tolist(),anim='flap',side=1),wingR=dict(parent='chest',pivot=(A(-.045,Lv['chest']+.045,-.115)).tolist(),anim='flap',side=-1))
