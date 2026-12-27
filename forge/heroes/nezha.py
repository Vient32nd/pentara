from more import *
SEX='M';LIGHT=('#fff0e0','#ff7a3a','#ff4a7a');META=dict(c1='#ff5a2a',c2='#ffd05a');BODY=dict(uni=1.02,shoulder=1.20,armT=1.08,chestx=1.08,curlR=66,curlL=40)
def flamep(p,d,L,w,W,mat='fire1',mat2='fire2',ref=A(0,0,1),k=1):
    """ngọn lửa hai lớp"""
    p=np.asarray(p,float);d=nrm(np.asarray(d,float));s=nrm(np.cross(d,ref))*k;C=lambda l:cr([p-d*.01,p+d*l*.35+s*l*.10,p+d*l*.70-s*l*.05,p+d*l+s*l*.16],14);pr=lambda t:np.interp(t,[0,.25,.6,1],[.55,1.,.62,0]);return [spike(C(L),w,.007,mat,n=14,ref=ref,w=W,prof=pr),spike(C(L*.66),w*.60,.012,mat2,n=12,ref=ref,w=W,prof=pr)]
def firewheel(W,r=.135):
    """phong hỏa luân: bánh vàng có nan xoắn, lửa liếm quanh; trục quay là x"""
    P=[ring3(r,.0135,'gold',44,w=W),ring3(r*.70,.0060,'gold',36,w=W),ring3(r*1.0,.0062,'metal',44,w=W,flat=2.6)]
    for i in range(8):a=i/8*2*math.pi;q=lambda t:A(math.cos(a+.75*t)*r*lerp(.16,.98,t),math.sin(a+.75*t)*r*lerp(.16,.98,t),0);P.append(spike([q(0),q(.33),q(.66),q(1.)],.011,.007,'gold',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.5,1],[.6,1,.7])))
    P.append(lathe([(0,-.020),(.022,-.016),(.028,0),(.022,.016),(0,.020)],'gold',20,M=rotx(math.pi/2),w=W));P+=gem(A(0,0,.018),A(0,0,1),A(0,1,0),.012,.012,'gem','gold','oval',w=W);P+=gem(A(0,0,-.018),A(0,0,-1),A(0,1,0),.012,.012,'gem','gold','oval',w=W)
    for i in range(13):a=i/13*2*math.pi;d=A(math.cos(a),math.sin(a),0);t=A(-math.sin(a),math.cos(a),0);P+=flamep(d*(r+.004),d*.55+t*.85,.085+.035*(i%3)/2,.022,W)
    return xf(P,roty(math.pi/2))
def build(b,D):
    f=Face(b,eyeh=.86,browang=.34,low=1.08,tilt=.005,jaw=-.001,smile=.18);SK='#f4d4bc';Lv=levels(b);T=b.torso;H=f.H;cy=Lv['chest']
    def marks(col,x,y,z,ax,fr,mix,mul):
        # hoa sen đỏ giữa trán, vệt đỏ đuôi mắt
        k=0*x;u=x;v=y-.096
        for q in(-.55,0,.55):c_,s_=math.cos(q),math.sin(q);a=u*c_-v*s_;b_=u*s_+v*c_;k=np.maximum(k,smooth(1.06,.94,np.hypot(a/.0036,(b_-.0055)/.0092)))
        e=np.exp(-((y-f.ey-.0035-.28*(ax-f.ex-.018))/.0028)**2)*smooth(.014,.022,ax-f.ex)*smooth(.040,.030,ax-f.ex);k=np.maximum(k,.9*e);k=k*(z>-.02);c=np.array([.80,.04,.05]);return col*(1-k[...,None])+c*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#ff7a1a',iris2='#ffe27a',brow='#2a1210',line='#1c0a0a',emit=1.5,lips='#cc6a5a',blush=.22,contour=.5,shad=.45,shadow='#b84a3a',fn=marks)
    mats(M,b,D,SK,main='#b8162a',mainm=.88,mainr=.24,coat=.7,gold='#ffc95a',goldr=.17,suit='#3a0c18',cloth='#c4142a',lining='#ffb02a',cape='#d0182c',gem='#ff8a1a',glow='#ffb04a',boot='#8a1020',glove='#f4d4bc',leather='#4a1018',lotus=dict(c='#ffd9a0',metal=.25,rough=.34,coat=.4),lotus2=dict(c='#d8341c',metal=.45,rough=.28,coat=.6),leafm=dict(c='#2f7a5a',rough=.45,sheen=.2),white=dict(c='#f8ece0',rough=.5,sheen=.3),sash=dict(c='#e01228',rough=.36,sheen=.5),fire1=dict(c='#ff6a14',rough=.4,emit=1.0,ec='#ff4a08'),fire2=dict(c='#ffd86a',rough=.4,emit=1.3,ec='#ffb030'))
    P.append(muscles(nothigh(under(b,glove=False,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.16,abs(v[:,0])-.150,-1.)],extra=lambda y,x,z,k:'bodyskin' if (x>.150 and k[:2] in('sh','ch','el','ha')) else None),b,.05,.1),b,.62,2))
    # áo giáp ngắn hở eo, hình cánh sen
    P+=chest(b,'metal','gold',off=.012,style='pec',fil=True,gemm=None,ab=4,abmat='metal',back=True,)
    c=T(np.array([0.]),np.array([cy-.004]),.030)[0]
    for i in range(9):
        a=(i-4)*.36;d=A(math.sin(a),math.cos(a)*.9+.0,.10);L=.060 if abs(i-4)%2==0 else .048;P.append(spike([c+d*.012,c+d*L*.55+A(0,0,.012),c+d*L+A(0,0,.004)],.0150,.0045,'lotus' if i%2 else 'lotus2',edge='gold' if 0 else None,n=10,ref=A(0,0,1),w='chest',prof=lambda t:np.interp(t,[0,.55,.85,1],[.35,1,.7,0])))
    P+=gem(c+A(0,-.004,.012),A(0,.05,1),A(0,1,0),.016,.020,'gem','gold','drop',w='chest');P+=neckguard(b,'metal','gold',h=.024,off=.006,fl=.004,gemm=None)
    # vòng cổ khóa vàng
    a=np.linspace(-60,60,31);y=Lv['neck']-.020-.052*np.cos(a*D2*1.4);P.append(tube(T(a,y,.020),.0062,'gold',raw_=True,k=8,w='chest'))
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.5,'sh'+S:.5};Sh=Shoulder(b,S,12,(-.004,.0,0))
        # giáp vai cánh sen ba lớp
        q,_=pauldron(b,[dict(r=(.100,.086,.092),el0=.42,el1=1.06,az=78,pt=.20,flare=.05,nv=7,mat='lotus',trim='gold'),dict(r=(.098,.096,.102),el0=.05,el1=.76,az=82,pt=.30,flare=.08,up=.014,nv=9,mat='lotus2',trim='gold'),dict(r=(.096,.100,.106),el0=-.10,el1=.44,az=76,pt=.26,flare=.07,up=.012,nv=8,mat='metal',trim='gold',fil=baroque(.5,.5,.34,asp=1.8),fr=.0020)],side=S,tilt=10,off=(-.006,.002,0));P+=q
        P+=cuffs(b,S,'ua',((.70,.035),),'gold','gold',.006,gemm=None);P+=arm(b,S,claw=0,spk=0,mat='metal',gemm='gem',flare=.018,rere=False,glove='bodyskin' if 0 else 'leather')
        P+=leg(b,S,mat='metal',knee=True,kspike=.0,heel=.022,point=.7,gemm='gem',flare=.014)
    y=Lv['hip']+.044;P+=belt(b,'leather','gold',gemm='gem',size=(.034,.028),shape='oval',h=.046,y=y)
    # váy cánh sen
    for lay,(n_,L,wd,off,m_,z0) in enumerate(((9,.30,.36,.018,'lotus',20),(9,.235,.33,.028,'lotus2',0),(9,.16,.27,.038,'lotus',20))):
        for i in range(n_):
            a=i/n_*360+z0;
            if lay==0 and (abs((a+180)%360-180)<24):continue
            P+=tasset(b,(a+180)%360-180,y+.004-lay*.001,L=L,wd=wd*52,off=off,mat=m_,trim='gold',flare=.42+.06*lay,tip=.10,fil=False,tw=.0045,back=0)
    P+=panel(b,-17,17,y,.38,wid=1.05,tip=.16,flare=.18,nf=1.5,amp=.010,seed=3,off=.034,nu=16,mat='cloth',lin='lining',fil=baroque(.5,.36,.20,asp=.5))
    for s_ in(1,-1):P+=panel(b,min(s_*118,s_*178),max(s_*118,s_*178),y,.30,wid=1.1,tip=.20,flare=.42,back=.14,nf=2,amp=.016,seed=6,off=.030,nu=22,mat='cloth',lin='lining',shape='slant',side=s_)
    # Hỗn Thiên Lăng: dải lụa đỏ vòng qua vai rồi bay ngược lên sau lưng
    def ribbon(C,w0,seed,mat='sash',wt='body',sw=1.):
        C=Curve(np.array(C,float));r=np.random.default_rng(seed);ph=r.uniform(0,6)
        def fn(u,v):
            p=C(v);e=1e-3;t=nrm(C(np.clip(v+e,0,1))-C(np.clip(v-e,0,1)));n=np.stack([p[...,0]*1.,0*p[...,0]+.10,p[...,2]+.02],-1);n=n/np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-6);s=np.cross(t,n);s=s/np.maximum(np.linalg.norm(s,axis=-1,keepdims=True),1e-6);tw=(.75*np.sin(v*9+ph))[...,None];s=s*np.cos(tw)+n*np.sin(tw);wd=w0*np.interp(v,[0,.08,.9,1],[.55,1,.9,.35]);return p+s*((u-.5)*wd)[...,None]+n*(.010*np.sin((u-.5)*7+v*16+ph)*np.clip(v*3,0,1))[...,None]
        return plate(fn,mat,'trimc',tw=.004,ht=.001,th=.002,nu=9,nv=70,sides='lrb',out=A(0,1,.2),back=True,backmat='lining' if 0 else mat,w=wt,sway=lambda u,v:np.clip((v-.30)*1.3,0,1)*sw,name='sash')
    for s_,sd in((1,2),(-1,5)):
        P.append(ribbon([A(s_*.03,cy+.05,-.135),A(s_*.12,Lv['sh']+.02,-.17),A(s_*.26,Lv['sh']+.12,-.20),A(s_*.38,Lv['sh']+.30,-.26),A(s_*.56,Lv['sh']+.40,-.30),A(s_*.78,Lv['sh']+.26,-.34),A(s_*.88,Lv['sh']-.04,-.40),A(s_*.80,Lv['sh']-.34,-.46),A(s_*1.00,Lv['sh']-.66,-.52)],.105,sd,wt='chest'))
    P.append(ribbon([T(np.array([-60.]),np.array([y+.01]),.040)[0],T(np.array([-95.]),np.array([y+.0]),.050)[0],A(-.24,y-.10,-.06),A(-.30,y-.30,-.10),A(-.40,y-.52,-.14)],.075,11,wt='hips',sw=1.))
    # tóc: đuôi ngựa cao buộc lụa đỏ, hai búi nhỏ
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#0e0606','#2e1010','#8a2a18',streak=.26));CAP=h.cap(L_);P.append(CAP);kn=H+A(0,.150,-.100);HH=[]
    for ring,(nn,wd,azm) in enumerate([(19,.0185,96),(17,.020,130),(15,.021,160)]):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm;yl=L_(abs(az));best=None
            for el in np.arange(-30,88,2):
                p,d=h.scalp(az,el)
                if p[1]-H[1]>yl+ring*.028+.003:best=(p,d);break
            if best is None:continue
            p,d=best;q_=nrm(p-(H+A(0,.06,0)));m=(p+kn)/2+q_*.045*(1-ring*.2);HH+=h.clump(h.push(cr([p-d*.003,p+(m-p)*.55+d*.014,m,kn+(p-kn)*.10],14),.010),wd,1,sway=False)
    P.append(ring3(.036,.014,'gold',30,w='head',o=kn+A(0,.012,-.012),M=rotx(-.80)));P+=gem(kn+A(0,.050,.012),A(0,.8,.6),A(0,1,0),.013,.017,'gem','gold','drop',w='head')
    r=np.random.default_rng(6)
    for i in range(26):
        a=i/26*2*math.pi;d=A(math.sin(a),0,math.cos(a));l=r.uniform(.78,1.05);s0=A(d[0]*.018,.028+.010*d[2],-.02);C=cr([kn+s0,kn+A(d[0]*.042,.100,-.062+.03*d[2]),kn+A(d[0]*.090,.085,-.160+.04*d[2]),kn+A(d[0]*.118,-.05,-.255+.035*d[2]),kn+A(d[0]*.125,-.02-l*.36,-.300+.03*d[2]),kn+A(d[0]*.14,-.02-l*.68,-.360+.05*d[2])],28);HH+=h.clump(C,.0225,2)
    BG=bangs(h,f,[(-44,-.066,-.092,-.012,.013),(-30,-.048,-.076,.024,.0140),(-17,-.028,-.054,.050,.0130),(-4,-.008,-.026,.066,.0115),(9,.014,.010,.074,.0110),(20,.032,.040,.058,.0125),(33,.050,.072,.026,.0140),(46,.068,.092,-.010,.013)]);HH+=BG;SH=BG+[CAP]
    for s_ in(1,-1):
        for az,el,L,w,x in((62,46,.26,.0130,.088),(76,40,.32,.0125,.094)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.014,-.018,.012),H+A(s_*x,.02,.034),H+A(s_*(x+.006),-.08,.050),H+A(s_*(x-.006),-L*.72,.080),H+A(s_*(x+.012),-L,.092)],20);HH+=h.clump(h.push(C,.010),w,2)
    P+=HH
    for s_ in(1,-1):P.append(ribbon([kn+A(s_*.02,.01,-.02),kn+A(s_*.12,.06,-.10),kn+A(s_*.24,-.04,-.20),kn+A(s_*.26,-.24,-.26),kn+A(s_*.36,-.46,-.30)],.050,8+s_,wt='head',sw=.8))
    # đai trán vàng
    at=facefn(f);
    for s_ in(1,-1):x=np.linspace(0,.080,16);P.append(tube(at(x*s_,.114-.022*np.linspace(0,1,16)**1.6,.011),.0032,'gold',raw_=True,k=6,w='head'))
    P+=gem(at(np.array([0.]),np.array([.118]),.014)[0],A(0,.3,1),A(0,1,0),.009,.013,'gem','gold','drop',w='head')
    # ================= vòng Càn Khôn vắt chéo người =================
    W='@qkring';P.append(ring3(.300,.0160,'gold',72,w=W));P.append(ring3(.300,.0095,'metal',72,w=W,flat=2.4))
    for i in range(12):a=i/12*2*math.pi;d=A(math.cos(a),math.sin(a),0);P+=gem(d*.319,d,A(0,0,1),.009,.014,'gem' if i%3==0 else 'gold','gold','oval',w=W,claws=0)
    o=A(0,Lv['waist']+.10,-.02)
    # ================= Hỏa Tiêm Thương =================
    st,y1=staff(1.86,.0125,'leather','gold',base=.46,rings=5);P+=st;W='@weapon'
    P.append(lathe([(.012,-.05),(.022,-.03),(.030,0),(.022,.02),(.012,.05)],'gold',22,o=(0,y1,0),w=W));P.append(spike([[0,y1+.02,0],[0,y1+.16,0],[0,y1+.36,0]],.034,.011,'steel',edge='edge',n=20,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.10,.30,.70,1],[.35,.8,1.05,.72,0])));P.append(spike([[0,y1+.05,0],[0,y1+.16,0],[0,y1+.27,0]],.007,.0135,'glow',n=10,ref=A(0,0,1),w=W))
    for s_ in(1,-1):
        P.append(spike([[s_*.008,y1+.02,0],[s_*.060,y1+.055,0],[s_*.080,y1+.13,0]],.013,.007,'gold',n=12,ref=A(0,0,1),w=W))
        for i in range(3):P+=flamep([s_*.018,y1+.05+.075*i,0],[s_*.75,1.,0],.12-.015*i,.020,W,k=-s_)
    for i in range(14):g=i*2.4;d=A(math.sin(g),0,math.cos(g));l=.17+.03*(i%3);P.append(spike([A(0,y1-.035,0)+d*.014,A(0,y1-.06,0)+d*.050,A(0,y1-.05-l*.6,0)+d*.055,A(0,y1-.05-l,0)+d*.030],.0085,.005,'sash',n=10,ref=d,w=W))
    ND={'weapon':wnode('R',staff=True),'qkring':dict(parent='chest',at=[0,float(Lv['sh'])+.02,-.235],rot=[-.10,0,0],anim='spin',sp=.55)}
    # phong hỏa luân dưới chân
    for S in 'LR':
        W='@fw'+S;P+=firewheel(W);j=b.j['fo'+S];ND['fw'+S]=dict(parent='fo'+S,at=[float(j[0]),float(j[1])-.262,float(j[2])+.055],anim='wheel',a=0,sp=9.,i=0. if S=='L' else .4)
    # ================= ba đầu sáu tay (chỉ hiện khi tung tuyệt kỹ) =================
    base=[p for p in P if not(isinstance(p.w,str) and p.w.startswith('@'))]
    hd=[p for p in base if p.name.startswith('face_') and p.name!='face_mouth']
    for j,(rz,S) in enumerate(((62,'L'),(-62,'R'))):
        k=1 if S=='L' else -1;W=f'@xh{S}';R_=roty(rz*D2)
        for p in hd:q=p.copy();q.v=(q.v-H)@R_.T*.94+H+A(k*.050,.012,-.052);q.w=W;q.mo=None;P.append(q)
        for p in SH:q=p.copy();q.v=(q.v-H)@R_.T*.94+H+A(k*.050,.012,-.052);q.w=W;q.sway=np.zeros(len(q.v));P.append(q)
        ND[f'xh{S}']=dict(parent='head',at=[0,0,0],anim='pulse',am=0,hide=1,i=j)
    ap=[p for p in base if p.name not in('hair','sash')]
    for S in 'LR':
        k=1 if S=='L' else -1
        for j,(dy,dz,pose) in enumerate(((.035,-.070,{'sh':(-.35,0,k*2.05),'el':(-.75,-k*.4,0),'ha':(-.2,0,0)}),(-.085,-.075,{'sh':(-.20,0,k*1.10),'el':(-1.0,-k*.5,0),'ha':(-.25,0,0)}))):
            n_=f'xa{j}{S}';o_=b.j['sh'+S]+A(-k*.020,dy,dz);P+=armcopy(b,[p for p in ap if p.name not in('pauldron','pauld0','pauld1','pauld2')],S,{q+S:v for q,v in pose.items()},'@'+n_,o_,.95);ND[n_]=dict(parent='chest',pivot=o_.tolist(),anim='limb',side=k,i=j*2+(k<0),ax=.35,sp=.25,hide=1)
    return P,M,ND
def _rw(v,Lv):
    W=np.zeros((len(v),len(JN)));k=smooth(Lv['waist'],Lv['chest'],v[:,1]);W[:,JN.index('chest')]=k;W[:,JN.index('spine')]=1-k;return W
