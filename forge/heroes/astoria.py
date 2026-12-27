from modern import *
from scarlett import braid
SEX='F';LIGHT=('#fff4e0','#6ab0ff','#ffd08a');META=dict(c1='#ffd98a',c2='#8ad0ff');BODY=dict(uni=1.08,shoulder=1.06)
def pan(W,o,s=1.):
    """đĩa cân treo ba dây xích, lòng đĩa sáng"""
    P=[lathe([(0,-.030),(.020,-.029),(.056,-.018),(.078,.0),(.081,.004),(.076,.005),(.052,-.011),(0,-.022)],'gold',40,w=W,trimrows=(3,)),lathe([(0,-.018),(.050,-.009)],'glow',30,w=W),ring3(.079,.0040,'gold',40,w=W,M=rotx(math.pi/2),o=(0,.004,0))]
    for i in range(3):a=i*2*math.pi/3+.5;P.append(tube(np.array([[math.sin(a)*.077,.004,math.cos(a)*.077],[math.sin(a)*.038,.085,math.cos(a)*.038],[0,.165,0]]),.0024,'gold',n=8,k=5,w=W));P.append(ball((math.sin(a)*.077,.004,math.cos(a)*.077),.0065,'gold',W,10))
    P.append(ring3(.010,.0030,'gold',18,w=W,o=(0,.172,0)));return xf(P,np.eye(3)*s,o)
def build(b,D):
    f=Face(b,ear=.0,eyeh=.80,browang=.10,low=1.04,smile=.04);SK='#d9a47c';Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#ffe08a',iris2='#ffffff',brow='#8a6a3a',line='#3a2010',emit=1.2,lips='#b85a48',shad=.3,shadow='#a0603a',blush=.18,contour=.5,lipk=.75)
    mats(M,b,D,SK,main='#f2ede2',mainm=.35,mainr=.20,coat=.9,gold='#ffcc66',goldr=.15,suit='#1a2648',cloth='#f0ece4',lining='#1c3a7a',cape='#16285a',gem='#5ab8ff',glow='#fff0c0',boot='#efe6d4',glove='#f0ece4',leather='#c8a050',silk=dict(c='#f6f4f0',rough=.42,sheen=.6,coat=.15),bl=dict(c='#eef4ff',metal=1,rough=.10),blg=dict(c='#ffe9b0',rough=.3,emit=1.7,ec='#ffc85a'),navy=dict(c='#16285a',rough=.45,sheen=.5))
    P.append(nothigh(under(b,glove=False,cuts=[lambda v:np.where(v[:,1]>cy-.12,abs(v[:,0])-.122,-1.),lambda v:cy+.034-v[:,1]],extra=lambda y,x,z,k:'bodyskin' if (x>.122 and k[:2] in('sh','ch','el','ha')) or (y>cy+.034 and k in('chest','neck','shL','shR')) else None),b,.05,.05))
    P=[p for p in P if not any(str(m) in('f_lash','f_line') for m in set(p.m))]
    # ---- giáp ngực trắng sứ viền vàng
    q,yb,U=bodice(b,'metal','gold',mid='navy',top=.056,vneck=.022,gemm='gem');P+=q;P+=neckguard(b,'metal','gold',h=.030,off=.006,fl=.004,gemm='gem')
    a=np.linspace(-62,62,33);P.append(tube(T(a,Lv['neck']-.024-.050*np.cos(a*D2*1.4),.016),.0070,'gold',raw_=True,k=8,w='chest'))
    c=T(np.array([0.]),np.array([U+.020]),.026)[0]
    P.append(tube(cr([c+A(-.062,.004,-.012),c+A(-.03,.014,0),c+A(0,.012,.004),c+A(.03,.014,0),c+A(.062,.004,-.012)],20),.0042,'gold',raw_=True,k=6,w='chest'))
    for s_ in(1,-1):e=c+A(s_*.062,.004,-.012);P.append(tube(np.array([e,e-A(0,.026,0)]),.0014,'gold',n=4,k=5,w='chest'));P.append(lathe([(0,-.007),(.015,-.001),(.0165,.002),(.012,.0)],'gold',22,o=e-A(0,.030,0),w='chest'))
    # ---- vai trái đại giáp, vai phải lụa vắt
    for S in 'LR':
        k=1 if S=='L' else -1
        if S=='L':q,Sh=pauldron(b,[dict(r=(.104,.088,.096),el0=.44,el1=1.06,az=76,pt=.22,flare=.05,nv=8,mat='metal'),dict(r=(.106,.098,.106),el0=.14,el1=.76,az=84,pt=.24,flare=.07,up=.012,nv=9,mat='metal',fil=baroque(.5,.5,.36,asp=1.9),fr=.0022),dict(r=(.102,.104,.110),el0=-.12,el1=.44,az=82,pt=.22,flare=.09,up=.014,nv=9,mat='gold')],side=S,tilt=12,off=(-.004,.004,0));P+=q
        else:q,Sh=pauldron(b,[dict(r=(.092,.080,.086),el0=.10,el1=.82,az=78,pt=.16,flare=.04,nv=8,mat='metal')],side=S,tilt=16,off=(0,.006,0));P+=q
        P+=cuffs(b,S,'ua',((.50,.04),(.62,.018)),'gold','gold',.006,gemm=None);P+=arm(b,S,claw=0,spk=0,mat='metal',gemm='gem',flare=.018,rere=False,glove='bodyskin' if 0 else 'glove');P+=leg(b,S,mat='metal',knee=True,thigh=False,kspike=0,heel=.055,point=.9,flare=.012,gemm='gem')
    P+=bagsleeve(b,'R',t0=.30,L=.165,cut=.95,D=.36,wd=.056,mat='silk',lin='silk',trim='gold',seed=3,r0=.014)[0]
    # ---- đai và váy peplos xếp ly, xẻ tà bên phải
    y=hy+.052;P+=belt(b,'gold','gold',gemm='gem',h=.034,y=y,off=.014,size=(.026,.026),shape='oval');P+=belt(b,'navy','gold',gemm=None,h=.030,y=y+.046,off=.010)
    for a0,a1,y1,o,sd,m_,fl in((112,250,.03,.013,6,'silk',.46),(-112,-6,.08,.016,3,'silk',.30),(30,118,.06,.016,4,'silk',.36),(-30,40,.10,.022,9,'silk',.24),(128,232,.06,.028,12,'navy',.52)):P+=panel(b,a0,a1,y,y1,wid=1.16,tip=.05,flare=fl,nf=4.6,amp=.017,seed=sd,off=o,nu=46,mat=m_,lin='lining',tw=.008,full=1.52,lam=.060,back=.20 if a0>100 else 0,shape='round')
    P+=panel(b,-15,15,y+.004,.36,wid=.98,tip=.13,flare=.14,nf=1.2,amp=.008,seed=11,off=.032,nu=18,mat='navy',lin='lining',tw=.009,shape='point',fil=baroque(.5,.40,.30,asp=.62))
    for s_ in(1,-1):P+=tasset(b,s_*46,y+.010,L=.21,wd=17,off=.036,flare=.22,gemm='gem')
    cp,_=cape(b,a0=104,y0=sy+.0,y1=.05,tip=.04,n=5,flare=.34,nf=5,amp=.022,shape='round' if 0 else 'bat',off=.050,mat='cape',lin='lining' if 0 else 'silk',tw=.009);P+=cp
    # ---- tóc vàng bạch kim: vòng bím quanh đầu, búi thấp, hai lọn dài
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#8a6a3a','#e8d09a','#fffaea',streak=.22));P.append(h.cap(L_));kn=H+A(0,-.012,-.118);HH=[]
    for ring,(nn,wd,azm) in enumerate([(19,.0175,98),(17,.0185,130),(13,.0195,160)]):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm;yl=L_(abs(az));best=None
            for el in np.arange(-30,88,2):
                p,d=h.scalp(az,el)
                if p[1]-H[1]>yl+ring*.030+.003:best=(p,d);break
            if best is None:continue
            p,d=best;m=(p+kn)/2+nrm((p+kn)/2-(H+A(0,.05,-.01)))*.050;HH+=h.clump(h.push(cr([p-d*.003,p+(m-p)*.55+d*.012,m,kn+(p-kn)*.12],14),.009),wd,1,sway=False)
    HH+=[ball(kn+A(0,0,-.012),.040,'hair','head',20)];a=np.linspace(0,2*math.pi,60);HH+=braid(np.stack([np.cos(a)*.040,np.sin(a)*.040,0*a-.030],1)+kn,.0135,'hair','head',tw=9);az=np.linspace(-150,150,80);C=np.array([h.scalp(q,33+9*math.cos(q*D2))[0]+h.scalp(q,33+9*math.cos(q*D2))[1]*.012 for q in az]);HH+=braid(C,.0125,'hair','head',tw=13)
    for s_ in(1,-1):
        for az_,el,L,w in((60,50,.34,.0140),(72,46,.44,.0135)):p,d=h.scalp(az_*s_,el);C=cr([p,p+A(s_*.014,-.01,.012),H+A(s_*.086,.03,.040),H+A(s_*.092,-.07,.058),H+A(s_*.084,-L*.6,.094),H+A(s_*.096,-L,.104)],22);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,curtain(.95,.0130,.030));P+=HH
    # ---- dải lụa bịt mắt viền vàng, đuôi lụa bay sau gáy
    cc=H+A(0,.050,-.006);bandf=lambda u,v:np.stack([cc[0]+np.sin((u-.5)*2*math.pi)*.0905,cc[1]+(v-.5)*(.050-.012*np.abs(np.sin((u-.5)*2*math.pi)))+.004*np.cos((u-.5)*4*math.pi),cc[2]+np.cos((u-.5)*2*math.pi)*np.where(np.cos((u-.5)*2*math.pi)>0,.1150,.1160)],-1)+0
    P.append(plate(bandf,'silk','gold',tw=.0052,ht=.0018,th=.0030,nu=96,nv=8,sides='tb',out=('c',*cc),back=True,backmat='silk',w='head',name='blindfold'));P+=gem(cc+A(0,.001,.1175),A(0,0,1),A(0,1,0),.0095,.0140,'gem','gold','rhomb',w='head')
    for s_ in(1,-1):P.append(tube(cr([cc+A(s_*.058,0,.094),cc+A(s_*.040,.004,.105),cc+A(s_*.018,-.001,.112)],10),.0022,'gold',raw_=True,k=5,w='head'))
    kn2=cc+A(0,0,-.120);P.append(ball(kn2,.016,'silk','head',16))
    for s_ in(1,-1):P.append(tube(cr([kn2,kn2+A(s_*.03,-.06,-.05),kn2+A(s_*.05,-.22,-.10),kn2+A(s_*.10,-.40,-.12),kn2+A(s_*.09,-.58,-.18)],34),.030,'silk',raw_=True,k=8,flat=.12,taper=lambda t:np.interp(t,[0,.2,.8,1],[.4,.8,1.1,1.2]),w='head',sway=np.linspace(0,.9,34).repeat(8) if 0 else 0))
    # ---- vầng tròn khắc vạch sau vai
    W='@halo';P+=[ring3(.330,.0085,'gold',90,w=W),ring3(.300,.0036,'glow',90,w=W),ring3(.360,.0036,'gold',90,w=W)]
    for i in range(36):a=i/36*2*math.pi;d=A(math.sin(a),math.cos(a),0);l=.038 if i%9==0 else .022 if i%3==0 else .012;P.append(tube(np.array([d*.302,d*(.302-l)]),.0040 if i%3==0 else .0026,'gold',n=3,k=5,w=W))
    for i in range(4):a=i/4*2*math.pi;d=A(math.sin(a),math.cos(a),0);P+=gem(d*.345,A(0,0,1),d,.013,.022,'gem','gold','rhomb',w=W)
    ND['halo']=dict(parent='chest',at=[0,cy+.27,-.22],anim='spin',sp=.12)
    # ---- cán cân treo ở tay trái
    W='@scale';P.append(tube(np.array([[0,.02,0],[0,-.05,0],[0,-.105,0]]),.0060,'gold',n=6,k=8,w=W));P.append(ring3(.020,.0045,'gold',22,w=W,o=(0,.032,0)));P.append(spike([[0,-.09,0],[0,-.135,0],[0,-.21,0]],.017,.010,'gold',edge='gold',n=10,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])));P+=gem(A(0,-.105,.012),A(0,0,1),A(0,1,0),.016,.020,'gem','gold','rhomb',w=W)
    for s_ in(1,-1):P.append(tube(cr([(0,-.100,0),(s_*.07,-.078,0),(s_*.15,-.084,0),(s_*.215,-.110,0)],20),.0085,'gold',raw_=True,k=8,taper=lambda t:np.interp(t,[0,.5,1],[1.2,.9,.55]),w=W));P.append(ball((s_*.217,-.112,0),.0105,'gold',W,12));P+=pan(W,(s_*.217,-.112-.190,0),1.05)
    ND['scale']=wnode('L',False,anim='pend',am=.13,sp=1.5)
    # ---- gươm công lý: chắn tay hình đòn cân
    W='@weapon';P+=grip(.26,.0150,'navy','gold',pommel='gem');P.append(spike([[0,.155,0],[0,.50,0],[0,1.00,0],[0,1.24,0]],.038,.0075,'bl',edge='bl',n=24,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.05,.80,.90,1],[.80,1.,.80,.66,0])));P.append(spike([[0,.17,0],[0,.55,0],[0,.92,0]],.0085,.0095,'blg',n=16,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.1,.8,1],[.6,1,.8,0])))
    for s_ in(1,-1):
        P.append(tube(cr([(0,.150,0),(s_*.055,.168,0),(s_*.110,.158,0),(s_*.140,.128,0)],16),.0105,'gold',raw_=True,k=8,taper=lambda t:np.interp(t,[0,.6,1],[1.25,.9,.6]),w=W));P.append(lathe([(0,-.010),(.022,-.002),(.024,.003),(.018,.0)],'gold',22,o=(s_*.140,.096,0),w=W));P.append(tube(np.array([[s_*.140,.126,0],[s_*.140,.100,0]]),.0018,'gold',n=3,k=5,w=W))
        P.append(spike(cr([(s_*.016,.18,0),(s_*.034,.24,0),(s_*.030,.33,0)],10),.012,.008,'gold',edge='gold',n=10,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.8,1,0])))
    for z in(1,-1):P+=gem(A(0,.152,z*.012),A(0,0,z),A(0,1,0),.017,.021,'gem','gold','rhomb',w=W)
    ND['weapon']=wnode('R',False);return P,M,ND
