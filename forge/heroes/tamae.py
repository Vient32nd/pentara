from common import *
SEX='F';LIGHT=('#fff0e0','#ff5a7a','#ffa24a');META=dict(c1='#ff6a8a',c2='#ffb04a');BODY=dict(uni=1.02)
def build(b,D):
    f=Face(b,eyeh=.80,browang=.12,tilt=.0085,smile=.7);SK='#f8dccb';Lv=levels(b);T=b.torso;H=f.H
    def mark(col,x,y,z,ax,fr,mix,mul):
        for yy,sl in((.028,.10),(.019,-.05),(.010,-.22)):k=smooth(.0021,.0008,abs(y-(yy+(ax-.058)*sl)))*smooth(.046,.050,ax)*smooth(.074,.070,ax);col=mix(np.array([.86,.12,.14]),.9*k)
        k=smooth(1.05,.9,np.hypot(ax/.0045,(y-.112)/.0085));return mix(np.array([.86,.12,.14]),.95*k)
    P,M=face_parts(f,D,skin=SK,iris='#ff7a1a',iris2='#ffe88a',brow='#c07850',line='#2a0c10',pupil='slit',emit=1.2,lips='#d8343c',shad=.95,shadow='#d83a3a',blush=.30,contour=.40,lipk=.92,fn=mark)
    mats(M,b,D,SK,main='#c81c28',mainr=.28,coat=.6,gold='#f6bc54',suit='#8a0f1c',cloth='#d02030',lining='#ffe6c8',cape='#f6efe6',gem='#ff8a2a',glow='#ffb050',boot='#2a0c12',glove='#f8dccb',leather='#5a1016',white=dict(c='#fbf4ec',rough=.5,sheen=.3))
    def kim(out,N=1024):
        r=np.random.default_rng(8);v=np.linspace(0,1,N)[:,None,None];im=np.repeat(hexf('#ff8a3a')*(1-v)**2+hexf('#b8101e')*(1-(1-v)**2),N,1).astype(np.float32);G=np.zeros((N,N),np.float32)
        for i in range(34):
            x,y,s=r.uniform(0,N),r.uniform(0,N),r.uniform(26,70)
            for k in range(5):
                a=k/5*2*math.pi+i;c=(int(x+math.cos(a)*s*.45),int(y+math.sin(a)*s*.45));cv2.ellipse(G,c,(int(s*.40),int(s*.28)),math.degrees(a),0,360,1.,2,cv2.LINE_AA)
            cv2.circle(G,(int(x),int(y)),int(s*.13),1.,-1,cv2.LINE_AA)
        for i in range(26):
            c,_=eul((r.uniform(0,N),r.uniform(0,N)),r.uniform(0,360),r.uniform(120,260),1.9,1 if i%2 else -1,n=40);cv2.polylines(G,[c.astype(np.int32).reshape(-1,1,2)],False,1.,3,cv2.LINE_AA)
        im=im+(hexf('#ffd27a')-im)*(G*.9)[...,None];cv2.imwrite(out,(np.clip(im,0,1)[:,:,::-1]*255).astype(np.uint8));return out
    M['kimono']=pmat('kimono','#ffffff',0,.42,tex=kim(D+'/cloth.png'),sheen=.3,coat=.1)
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#e8d8cc','#fff6ee','#ff9a4a',streak=.2));bk=lambda p,t:A(0,0,-.30*(1-t)**2)
    P.append(nothigh(under(b,glove=False,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.12,abs(v[:,0])-.122,-1.),lambda v:Lv['chest']+.034-v[:,1]],extra=lambda y,x,z,k:'bodyskin' if (x>.122 and k[:2] in('sh','ch','el','ha')) or (y>Lv['chest']+.034 and k in('chest','neck','shL','shR')) else None),b))
    q,yb,U=bodice(b,'metal','gold',mid='kimono',top=.054,vneck=.026,gemm='gem');P+=q
    # vạt kimono trễ vai
    for s_ in(1,-1):
        g=T.patch([(s_*6,yb+.010),(s_*40,yb+.062),(s_*86,yb+.066),(s_*130,yb+.075),(s_*182,yb+.070)],[(s_*3,U-.03),(s_*40,U-.005),(s_*86,U+.0),(s_*130,U-.02),(s_*182,U-.03)],off=lambda u,v:.020+.012*np.sin(v*math.pi));p=plate(g,'kimono','gold',tw=.008,nu=34,nv=10,out='y',back=True,backmat='white',w='body');P.append(p) if 0 else None
    P+=neckguard(b,'metal','gold',h=.020,off=.005,fl=.002,gemm='gem')
    a=np.linspace(0,2*math.pi,50)[:-1]
    for i in range(9):p=T(np.array([(i-4)*13.]),np.array([Lv['neck']-.040-.030*(1-(abs(i-4)/4)**2)]),.012)[0];P.append(lathe([(0,-.0095),(.008,-.005),(.0095,0),(.008,.005),(0,.0095)],'gem' if i==4 else 'white',14,o=p,w='chest'))
    for S in 'LR':
        k=1 if S=='L' else -1;Sh=Shoulder(b,S,16,(.0,.006,0));w={'chest':.5,'sh'+S:.5};q,_=pauldron(b,[dict(r=(.098,.080,.086),el0=.40,el1=.94,az=78,pt=.16,flare=.05,nv=6,mat='metal'),dict(r=(.094,.090,.096),el0=.02,el1=.60,az=84,pt=.20,flare=.06,up=.018,nv=9,fil=baroque(.5,.56,.34,asp=1.8),fr=.0020)],side=S,tilt=16,off=(0,.006,0));P+=q
        P+=sleeve(b,S,t0=.30,L=.62,r1=.140,mat='kimono',lin='lining',tip=.22,seed=2,up=True,bone='el'+S,r0=.012)[0] if 0 else bagsleeve(b,S,t0=-.04,L=.265,D=.40,wd=.054,mat='kimono',lin='white',seed=2,pw=.85,cut=.0)[0];P+=cuffs(b,S,'ua',((.62,.06),(.93,.08)),'metal','gold',.008,gemm='gem');P+=cuffs(b,S,'fa',((.93,.06),),'metal','gold',.005)
        P+=leg(b,S,mat='metal',kspike=0,knee=False,heel=.055,point=1.,thigh=False,flare=.008)
    # đai obi + nơ sau
    y=Lv['waist']+.0;g=lambda u,v:T(u*359.99,y+.050*(.5-v)*1.6-.006*np.cos(u*2*math.pi),.018);P.append(plate(g,'white','gold',tw=.008,nu=54,nv=5,sides='tb',out='y',w='body'));P.append(ringtube(T(np.linspace(0,360,48)[:-1],np.full(47,y),.027),.0052,'metal',7,w='body'))
    P+=gem(T(np.array([0.]),np.array([y]),.034)[0],A(0,0,1),A(0,1,0),.019,.019,'gem','gold','oval',w='body')
    y=Lv['hip']+.050;P+=panel(b,-24,24,y,.30,wid=1.1,tip=.14,flare=.14,nf=1.3,amp=.009,seed=3,off=.022,nu=18,mat='white',lin='white',fil=baroque(.5,.45,.14,asp=.40))
    for s_ in(1,-1):
        P+=panel(b,min(s_*18,s_*100),max(s_*18,s_*100),y+.002,.09,wid=1.18,tip=.20,flare=.36,nf=2.6,amp=.018,seed=4,off=.018,nu=30,mat='kimono',lin='white',shape='slant',side=s_);P+=panel(b,min(s_*94,s_*182),max(s_*94,s_*182),y,.06,wid=1.2,tip=.08,flare=.44,back=.16,nf=3,amp=.02,seed=9,off=.016,nu=28,mat='kimono',lin='white',shape='slant',side=s_);P+=tasset(b,s_*44,y+.020,L=.20,wd=15,off=.030,gemm='gem')
    # ---- tóc trắng dài + tai cáo
    h.obstacle([q for q in P if q.name in('cup','pauldron','pauld1')]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.84,w=.0195,grav=.48,d0=lambda az,r:A(math.sin(az*D2)*.9,.75-.3*r,-.55),wave=.012,wf=1.3,boff=.035)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(86,40,.78),(96,32,.80),(108,18,.78),(120,4,.76),(134,-8,.74),(150,-14,.74),(168,-18,.74),(100,48,.86),(116,36,.86),(134,22,.86),(154,10,.84),(174,4,.82)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.4,-.2,-.5)),L,n=28,grav=.58,style=bk,off=.009+.006*(j>6),boff=.035,stiff=.5,wave=.012,wf=1.3,ph=j*1.3,stick=1.1,sl=.3);HH+=h.clump(h.push(C,.012),.021,2)
        for az,el,L,w in((56,52,.40,.015),(68,48,.54,.016),(80,42,.48,.014)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.016,-.02,.012),H+A(s_*.090,.03,.036),H+A(s_*.098,-.07,.054),H+A(s_*.090,-.18,.112),H+A(s_*.098,-.30,.130),H+A(s_*.088,-L,.128)],30);HH+=h.clump(h.push(C,.012),w,2)
        # tai cáo
        p,d=h.scalp(38*s_,62);up=nrm(A(s_*.36,1,-.02));fr=nrm(A(s_*.30,-.05,1));sd=np.cross(up,fr);o=p-up*.018;hh=.125
        def ear(u,v,o=o,up=up,fr=fr,sd=sd,inn=0.):x=(u*2-1);w=.047*(1-v**1.35)*(1-inn);return o+up[None,None]*(v*hh*(1-inn*.6)+inn*.012)[...,None]+sd*(x*w+s_*.010*v**2*0)[...,None]-fr*(.030*(1-x*x)*(1-v)*(1.-inn*1.1)-.012*v)[...,None]
        P.append(plate(ear,'furw','furo',tw=.005,ht=.001,th=.005,nu=14,nv=12,sides='lr',out=-fr,back=True,backmat='furp',w='head'))
        for i in range(5):q=o+up*(.02+.012*i)+sd*(.030-.012*i)*-s_+fr*.004;P.append(spike([q,q+up*.03+fr*.012,q+up*.055+fr*.006+sd*s_*.012],.008,.003,'furw',n=6,ref=fr,w='head'))
    M['furw']=pmat('furw','#fff4ea',0,.75,sheen=.6);M['furo']=pmat('furo','#ff8a3a',0,.7,sheen=.5);M['furp']=pmat('furp','#ffb8a0',0,.7,sheen=.4)
    P+=HH+bangs(h,f,fringe(.082,.0130,7,wd=.050)+[(k*40,k*.066,k*.086,.020,.014) for k in(1,-1)]+[(k*52,k*.078,k*.090,-.010,.012) for k in(1,-1)])
    # trâm hoa
    p,d=h.scalp(-58,46);Mx=align(d,(0,1,0))@rotx(-math.pi/2);q=p+d*.030
    for i in range(6):a=i/6*2*math.pi;e=Mx@A(math.cos(a),math.sin(a),0);P.append(spike([q+e*.004,q+e*.018+d*.006,q+e*.032+d*.002],.0125,.004,'metal',n=7,ref=d,prof=lambda t:np.interp(t,[0,.5,1],[.4,1,.3]),w='head'))
    P+=gem(q+d*.006,d,A(0,1,0),.0085,.0085,'gem','gold','oval',claws=0,w='head')
    for i in range(3):e=q+Mx@A(-.012+.012*i,-.030,0);P.append(tube([e,e+A(0,-.04,.004),e+A(0,-.085-.012*i,.004)],.0018,'gold',n=5,k=4,w='head'));P.append(lathe([(0,-.008),(.0055,0),(0,.008)],'gem',8,o=e+A(0,-.092-.012*i,.004),w='head'))
    # ---- chín đuôi: mỗi đuôi một nút riêng
    ND={};M['tail']=hair_mat('tail',hair_tex(D+'/hair_tail.png','#ffe9d8','#fff6ee','#ff6a1e',streak=.22,seed=4),rough=.6,aniso=.3,spec=.3);base=A(0,Lv['hip']+.03,-.10);r=np.random.default_rng(3)
    for i in range(9):
        t=(i-4)/4;W=f'@tail{i}';sp=t*78*D2;lay=.0 if i%2==0 else -.05;L=.98-.10*abs(t)+(0 if i%2==0 else -.08);dr=A(math.sin(sp),math.cos(sp),0);sd=A(dr[1],-dr[0],0);o=A(0,0,lay*.6)
        C=cr([o,o+A(0,.02,-.12)+dr*.10,o+dr*L*.36+A(0,0,-.30),o+dr*L*.72+A(0,0,-.27)+sd*t*.05,o+dr*L*.98+A(0,.02,-.12)+sd*t*.10,o+dr*L*1.08+A(0,.02,.0)+sd*t*.14],24);pf=lambda q:np.interp(q,[0,.12,.35,.62,.84,1],[.18,.34,.78,1.,.70,.0]);R=.098
        k=22 if LOD_()>=1 else 12;c=circ(k);c=c*(1+.07*np.where(np.arange(k)%2==0,1,-1))[:,None];q=sweep(C,np.maximum(pf(np.linspace(0,1,24))*R,.0008),c,'tail',ref=A(0,.2,1),w=W,caps=False);q.uv=np.stack([np.mod(q.uv[:,0]*2,1),1-q.uv[:,1]],1);q.tone=q.tone*np.tile(np.r_[np.where(np.arange(k)%2==0,1.06,.72),1.06],24);P.append(q);Tn=nrm(np.gradient(C,axis=0))
        for ring in range(5):
            for j in range(7):
                q0=(.20+.155*ring+.02*(j%2));ii=int(q0*23);a=j/7*2*math.pi+ring*.45;N0=nrm(np.cross(Tn[ii],A(0,.2,1)));B0=np.cross(Tn[ii],N0);e=N0*math.cos(a)+B0*math.sin(a);rr=pf(q0)*R;L2=.17+.05*r.random();p=C[ii]+e*rr*.88;j2=min(23,ii+5);p2=C[j2]+e*pf(j2/23)*R*1.10;p3=C[min(23,ii+9)]+e*(pf(min(23,ii+9)/23)*R*1.28+.008);l=h.lock(cr([p,(p+p2)/2+e*.014,p2,p3],9),.026,ref=lambda c,e=e:np.broadcast_to(e,c.shape),mat='tail',sway=False,root=.55);l.uv[:,1]=1-(q0+(1-l.uv[:,1])*.42);l.w=W;P.append(l)
        ND[W[1:]]=dict(parent='hips',pivot=[0,0,0],at=base.tolist(),anim='tail',i=i)
    # ---- quạt lửa
    W='@weapon'
    for i in range(11):a=(i-5)*12.;R_=Rm(0,0,a);d=R_@A(0,1,0);P.append(spike([d*.02,d*.15,d*.275],.0045,.003,'gold',n=5,ref=A(0,0,1),prof=lambda t:.8+0*t,w=W))
    g=lambda u,v:np.stack([np.sin((u-.5)*124*D2)*(.10+.185*v),np.cos((u-.5)*124*D2)*(.10+.185*v),.005*np.sin(u*20*math.pi)],-1);P.append(plate(g,'kimono','gold',tw=.006,ht=.0014,th=.002,nu=80,nv=6,out=A(0,0,1),back=True,backmat='kimono',w=W,uvs=(1,.6)));P.append(lathe([(0,-.008),(.012,-.007),(.012,.007),(0,.008)],'gem',16,M=rotx(math.pi/2),w=W))
    for x in(-.010,.010):P.append(tube([[x,-.0,0],[x*1.5,-.07,.01],[x*2,-.16,0]],.0035,'metal',n=8,k=5,w=W))
    ND['weapon']=wnode('R',False,rot=[1.25,0,0]);return P,M,ND
