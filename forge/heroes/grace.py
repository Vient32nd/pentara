from common import *
SEX='F';LIGHT=('#fff6e4','#8fb8ff','#ffd88a');META=dict(c1='#9fc4ff',c2='#ffdf9a');BODY=dict(uni=1.03)
def build(b,D):
    f=Face(b,eyeh=.92,browang=-.05,tilt=.002,low=1.06,smile=.28);SK='#f8e2d4';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris='#4a90e8',iris2='#ffe8a0',brow='#c8a870',line='#3a2a2a',emit=.9,lips='#d8787c',shad=.35,shadow='#c89a80',blush=.34,contour=.34,lipk=.7)
    mats(M,b,D,SK,main='#f3e2b4',mainm=1,mainr=.2,coat=.4,gold='#ffcf66',goldr=.17,suit='#e8ecfa',cloth='#d4dcf2',lining='#ffe2a0',cape='#dfe6f8',gem='#6ac0ff',glow='#fff0b8',boot='#e8d8b0',glove='#f8e2d4',leather='#e8dcc0',plume=dict(c='#e2e8f8',rough=.55,sheen=.35),plume2=dict(c='#f6f2ea',rough=.55,sheen=.35),silk=dict(c='#cfdcf6',rough=.40,sheen=.5,coat=.12),white=dict(c='#e8edfb',rough=.5,sheen=.4))
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#c4b08c','#f2ead8','#ffffff',streak=.20));bk=lambda p,t:A(0,0,-.30*(1-t)**2)
    P.append(nothigh(under(b,glove=False,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.12,abs(v[:,0])-.122,-1.),lambda v:Lv['chest']+.030-v[:,1]],extra=lambda y,x,z,k:'bodyskin' if (x>.122 and k[:2] in('sh','ch','el','ha')) or (y>Lv['chest']+.030 and k in('chest','neck','shL','shR')) else None),b))
    q,yb,U=bodice(b,'metal','gold',mid='white',top=.052,vneck=.026,gemm=None);P+=q
    c=T(np.array([0.]),np.array([U+.026]),.026)[0];P+=gem(c+A(0,0,.004),A(0,.1,1),A(0,1,0),.017,.022,'gem','gold','oval',w='chest')
    for s_ in(1,-1):
        for i,(L,a) in enumerate(((.105,34),(.088,12),(.066,-10))):
            d=A(s_*math.cos(a*D2),math.sin(a*D2),0);q=[c+d*.018,c+d*L*.55+A(0,.010,0),c+d*L+A(0,.016,0)];q=[A(x[0],x[1],T(np.array([math.degrees(math.atan2(x[0],.10))]),np.array([x[1]]),.022)[0][2]) for x in q];P.append(spike(q,.0105,.0045,'gold',n=10,ref=A(0,0,1),w='chest',prof=lambda t:np.interp(t,[0,.2,.6,1],[.4,.8,1,0])))
    P+=neckguard(b,'metal','gold',h=.026,off=.005,fl=.003,gemm='gem')
    for S in 'LR':
        k=1 if S=='L' else -1;Sh=Shoulder(b,S,16,(.0,.006,0));w={'chest':.5,'sh'+S:.5}
        q,_=pauldron(b,[dict(r=(.094,.080,.086),el0=.05,el1=.80,az=80,pt=.18,flare=.04,nv=8,fil=baroque(.5,.55,.34,asp=1.8),fr=.0020)],side=S,tilt=16,off=(.0,.006,0));P+=q
        for row,(n,L0,L1,a0,a1) in enumerate(((7,.17,.12,-46,46),(5,.12,.09,-32,32))):
            for i in range(n):
                az=lerp(a0,a1,i/(n-1));p=Sh(np.array([az*1.]),np.array([.18+.22*row]),(.094,.080,.086),.004+.006*row)[0];d=nrm(Sh.X*.95+Sh.Y*(.10+.35*row)+Sh.Z*math.sin(az*D2)*.7);P.append(feather(p-d*.01,d,lerp(L0,L1,abs(i-(n-1)/2)/((n-1)/2)),.017,nrm(Sh.Y+Sh.X*.3),'plume','gold',bend=.12,W=w,n=8))
        P+=cuffs(b,S,'ua',((.50,.05),),'metal','gold',.005,gemm='gem');P+=cuffs(b,S,'fa',((.88,.14),(.64,.03)),'metal','gold',.006,gemm=None);P+=bagsleeve(b,S,t0=.36,L=.155,cut=1.05,D=.40,wd=.064,mat="silk",lin="white",seed=2,r0=.016)[0]
        P+=leg(b,S,mat='metal',knee=True,kspike=.0,heel=.060,point=1.,thigh=False,flare=.012,sab=True,gemm='gem')
    P+=belt(b,'metal','gold',gemm='gem',size=(.030,.028),shape='oval',h=.034,y=Lv['hip']+.055,tilt=.018);y=Lv['hip']+.050
    P+=panel(b,-24,24,y,.09,wid=1.2,tip=.08,flare=.22,nf=2,amp=.013,seed=3,off=.014,nu=22,mat='white',lin='white',fil=baroque(.5,.34,.18,asp=.42))
    for s_ in(1,-1):
        P+=panel(b,min(s_*18,s_*100),max(s_*18,s_*100),y+.002,.06,wid=1.25,tip=.12,flare=.46,nf=3.2,amp=.022,seed=4,off=.018,nu=34,mat='silk',lin='lining',shape='slant',side=s_);P+=panel(b,min(s_*96,s_*182),max(s_*96,s_*182),y,.03,wid=1.3,tip=.06,flare=.60,back=.26,nf=3,amp=.024,seed=9,off=.016,nu=32,mat='cloth',lin='lining',shape='slant',side=s_)
        P+=tasset(b,s_*38,y+.018,L=.26,wd=15,off=.030,gemm='gem');P+=tasset(b,s_*72,y+.018,L=.20,wd=15,off=.030,flare=.26)
        # dải lụa rủ sau hông
        P+=panel(b,min(s_*120,s_*150),max(s_*120,s_*150),y+.02,.10,wid=1.1,tip=.20,flare=.34,back=.42,nf=1.5,amp=.018,seed=12,off=.030,nu=14,mat='white',lin='lining')
    # ---- tóc vàng bạch kim gợn sóng
    h.obstacle([q for q in P if q.name in('cup','pauldron')]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.90,w=.0195,grav=.42,d0=lambda az,r:A(math.sin(az*D2)*.32,.55-.2*r,-.95),wave=.026,wf=2.0,boff=.030)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(86,40,.86),(96,32,.88),(108,18,.86),(120,4,.84),(134,-8,.80),(150,-14,.80),(168,-18,.80),(100,48,.94),(116,36,.94),(134,22,.94),(154,10,.92),(174,4,.90)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.35,-.1,-.6)),L,n=28,grav=.52,style=bk,off=.009+.006*(j>6),boff=.032,stiff=.50,wave=.026,wf=2.0,ph=j*1.3,stick=1.1,sl=.3);HH+=h.clump(h.push(C,.012),.022,2)
        for az,el,L,w in((60,50,.60,.015),(72,46,.68,.016),(82,42,.56,.013)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.018,-.02,.010),H+A(s_*.090,.02,.030),H+A(s_*.102,-.08,.055),H+A(s_*.092,-.19,.110),H+A(s_*.112,-.32,.126),H+A(s_*.088,-L+.05,.120),H+A(s_*.120,-L-.02,.128)],30);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,[(k*a,k*x0,k*x1,y_,w) for k in(1,-1) for a,x0,x1,y_,w in((4,.006,.022,.080,.0115),(15,.026,.048,.062,.013),(28,.046,.072,.034,.0135),(42,.064,.088,-.008,.013))]);P+=HH
    # vòng nguyệt quế vàng
    at=facefn(f)
    for s_ in(1,-1):
        for i in range(9):
            az=(16+i*15)*s_;p,d=h.scalp(az,52-1.6*i);u=nrm(A(s_*math.cos(az*s_*D2)*.35,.55,-.55)+d*.55);P.append(spike([p+d*.012,p+d*.022+u*.026,p+d*.020+u*.056],.0105,.0042,'gold',n=8,ref=d,w='head',prof=lambda t:np.interp(t,[0,.3,.6,1],[.35,1,.85,0])))
    c=at(np.array([0.]),np.array([.106]),.014)[0];P+=gem(c,A(0,.3,1),A(0,1,0),.0095,.014,'gem','gold','drop',w='head')
    # ---- hai đôi cánh và quầng sáng
    o1=lambda k:A(k*.045,Lv['chest']+.055,-.105);o2=lambda k:A(k*.050,Lv['chest']-.070,-.100)
    for k in(1,-1):
        s_='L' if k>0 else 'R';P+=birdwing(o1(k),k,'@wing'+s_,1.02,L=.98);P+=birdwing(o2(k),k,'@wingb'+s_,.62,pts=((.0,.0,.0),(.24,.06,.08),(.52,.06,.08),(.80,-.08,.04)),L=.86,np_=9,ns=7,seed=5,drop=26)
    W='@halo';P+=[ring3(.168,.0075,'glow',72,w=W),ring3(.196,.0035,'gold',72,w=W)]
    for i in range(12):a=i*30*D2;d=A(math.sin(a),math.cos(a),0);P.append(spike([d*.196,d*.215,d*(.250 if i%3==0 else .228)],.0085,.005,'gold',n=6,ref=A(0,0,1),w=W))
    # ---- thương ánh sáng
    st,y1=staff(1.86,.0125,'metal','gold',base=.42,rings=4);P+=st;W='@weapon';P.append(spike([[0,y1,0],[0,y1+.18,0],[0,y1+.46,0]],.034,.012,'edge',edge='gold',n=18,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.42,1],[.45,.7,1.,0])))
    for s_ in(1,-1):
        for i,(L,a) in enumerate(((.20,58),(.165,34),(.125,10),(.09,-14))):d=A(s_*math.cos(a*D2),math.sin(a*D2),0);P.append(feather([s_*.012,y1-.01,0],d,L,.017,A(0,0,1),'plume','gold',bend=.14,W=W,n=8))
    for z in(1,-1):P+=gem(A(0,y1+.015,z*.013),A(0,0,z),A(0,1,0),.018,.024,'gem','gold','oval',w=W)
    P.append(ring3(.060,.005,'gold',40,w=W,o=A(0,y1+.015,0)));P.append(spike([[0,y1+.06,0],[.002,y1+.18,0],[0,y1+.34,0]],.006,.015,'glow',n=8,ref=A(0,0,1),w=W))
    N={}
    for k,s_ in((1,'L'),(-1,'R')):N['wing'+s_]=dict(parent='chest',pivot=o1(k).tolist(),anim='flap',side=k);N['wingb'+s_]=dict(parent='chest',pivot=o2(k).tolist(),anim='flap',side=k,ph=.9)
    return P,M,dict(**N,halo=dict(parent='head',pivot=[0,0,0],at=(H+A(0,.150,-.135)).tolist(),rot=[-.30,0,0],anim='spin',sp=.3),weapon=wnode('R',True))
