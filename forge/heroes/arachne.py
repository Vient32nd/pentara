from more import *
from scipy.interpolate import PchipInterpolator
SEX='F';LIGHT=('#fff0f4','#ff2a5a','#9a5aff');BODY=dict(uni=1.04,lift=.22);UP=.16
HY=.98
LEGS=[]
for i,(az,rb,rf,l,g,up) in enumerate(((24,.20,1.18,(.24,.50,1.50),0,2),(60,.23,1.12,(.23,.47,1.44),1,0),(106,.24,1.16,(.23,.48,1.46),0,0),(148,.22,1.34,(.25,.56,1.62),1,0))):
    for k in(1,-1):
        a=math.radians(az);d=(k*math.sin(a),math.cos(a));LEGS.append(dict(b=[round(d[0]*rb,4),.86+.16,round(d[1]*rb*1.05-.10,4)],f=[round(d[0]*rf*1.02,4),.0,round(d[1]*rf*.98-.10,4)],l=list(l),g=(g+(k<0))%2,up=up,s=k))
META=dict(c1='#ff3a6a',c2='#b06bff',eye=1.86,hh=2.05,legs=LEGS)
def build(b,D):
    f=Face(b,eyeh=.82,browang=.34,tilt=.0065,low=1.08,smile=.12);SK='#e8d8e4';Lv=levels(b);T=b.torso;H=f.H;hip=b.j['hips']
    def marks(col,x,y,z,ax,fr,mix,mul):
        k=0*x
        for (u,v,r) in((.020,.092,.0050),(.036,.083,.0040),(.049,.070,.0032)):k=np.maximum(k,np.exp(-((ax-u)/r)**4-((y-v)/(r*1.25))**4))
        c=np.array([.55,.0,.10]);return col*(1-k[...,None])+c*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#ff2048',iris2='#ffb0c0',brow='#1a0a14',line='#0a0208',emit=1.8,lips='#8a0a28',shad=.95,shadow='#5a0a30',blush=.12,contour=.55,lipk=.95,fn=marks,pupil='slit' if 0 else 'round')
    mats(M,b,D,SK,main='#1a0c18',mainm=.85,mainr=.18,coat=.9,gold='#e6b45a',goldr=.2,suit='#14080f',cloth='#2a0a1c',lining='#b0103c',cape='#1a0814',gem='#ff1840',glow='#ff3a62',boot='#14080f',glove='#1a0a14',leather='#2a1018',shell=dict(c='#160a14',metal=.55,rough=.16,coat=1.),shell2=dict(c='#5a0a24',metal=.6,rough=.18,coat=1.),fur=dict(c='#2a1420',rough=.9,sheen=.6),silk=dict(c='#efe6f2',rough=.4,sheen=.5),web=dict(c='#f4ecff',rough=.35,emit=.35,ec='#e8d8ff'))
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#0c060c','#2c1020','#8a1a3c',streak=.26));bk=lambda p,t:A(0,0,-.30*(1-t)**2)
    u=under(b,glove=True,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.12,abs(v[:,0])-.122,-1.),lambda v:Lv['chest']+.030-v[:,1]],extra=lambda y,x,z,k:'bodyskin' if (x>.122 and k[:2] in('sh','ch')) or (y>Lv['chest']+.030 and k in('chest','neck','shL','shR')) else None);c=u.v[u.t].mean(1);kp=(c[:,1]>Lv['hip']-.04)|(abs(c[:,0])>.23);u.t=u.t[kp];u.m=np.asarray(u.m)[kp];P.append(u)
    q,yb,U=bodice(b,'shell','gold',mid='shell2',top=.050,vneck=.030,gemm=None);P+=q
    # đồng hồ cát đỏ giữa ngực
    c=T(np.array([0.]),np.array([U+.012]),.026)[0]
    for s_ in(1,-1):P.append(spike([c+A(0,s_*.002,0),c+A(0,s_*.022,.002),c+A(0,s_*.044,0)],.019,.008,'gem',n=8,ref=A(0,0,1),w='chest',prof=lambda t:np.interp(t,[0,.55,.85,1],[.12,.85,1,.0])))
    P.append(ring3(.050,.0034,'gold',36,w='chest',o=c,M=np.diag([.62,1,1.])))
    P+=neckguard(b,'shell','gold',h=.030,off=.005,fl=.004,gemm='gem')
    # mạng tơ giăng trên ngực và lưng trên
    for a in np.linspace(-62,62,9):y0,y1=Lv['neck']-.006,yb+.046;q=T(np.full(9,a)*np.linspace(.35,1,9),np.linspace(y0,y1,9),.004);P.append(tube(q,.0011,'web',raw_=True,k=4,w='body'))
    for t in(.25,.48,.70,.90):a=np.linspace(-62,62,41);y=lerp(Lv['neck']-.006,yb+.046,t)+.010*np.cos(a/15.5*math.pi)*t;P.append(tube(T(a*lerp(.35,1,t),y,.0045),.0010,'web',raw_=True,k=4,w='body'))
    XA=[]
    for S in 'LR':
        k=1 if S=='L' else -1;Sh=Shoulder(b,S,15,(.0,.002,0));w={'chest':.5,'sh'+S:.5}
        q,_=pauldron(b,[dict(r=(.098,.084,.090),el0=.30,el1=1.0,az=78,pt=.16,flare=.04,nv=7,mat='shell2'),dict(r=(.096,.094,.100),el0=-.05,el1=.62,az=84,pt=.30,flare=.07,up=.02,nv=9,mat='shell',fil=baroque(.5,.52,.36,asp=1.9),fr=.0021)],side=S,tilt=14,off=(-.006,.0,0));P+=q
        for az,L in((-26,.10),(2,.15),(30,.11)):p=Sh(np.array([az*1.]),np.array([.62]),(.096,.094,.100))[0];d=nrm(Sh.X*.55+Sh.Y*1.+Sh.Z*math.sin(az*D2)*.8);P.append(spike([p-d*.01,p+d*L*.55+Sh.X*.02,p+d*L],.012,.010,'shell',edge='gold',n=10,ref=Sh.Z,w=w))
        P+=cuffs(b,S,'ua',((.56,.04),),'shell','gold',.006,gemm='gem');n0=len(P);a_=arm(b,S,mat='shell',claw=.030,spk=2,sp=.045,gemm='gem',flare=.020,rere=False);P+=a_
        XA.append((S,[u]+a_))
    P+=belt(b,'shell','gold',gemm='gem',size=(.030,.034),shape='rhomb',h=.040,y=Lv['hip']+.055)
    # ---- hai tay phụ mỗi bên: chép cánh tay thật theo thế khác
    ND={}
    for S,ps in XA:
        k=1 if S=='L' else -1;sh=b.j['sh'+S]
        for j,(dy,dz,sc,pose) in enumerate(((-.115,-.030,.90,{'sh':(-.55,k*.10,k*.80),'el':(-1.35,-k*.30,0),'ha':(-.35,0,0)}),(-.215,-.045,.82,{'sh':(-.20,0,k*.62),'el':(-1.05,-k*.25,0),'ha':(-.3,0,0)}))):
            n_=f'xa{j}{S}';o=sh+A(-k*(.030+.012*j),dy,dz);P+=armcopy(b,ps,S,{q+S:v for q,v in pose.items()},'@'+n_,o,sc);P.append(lathe([(0,-.045),(.034,-.030),(.044,0),(.034,.030),(0,.045)],'shell2',18,o=o,w='@'+n_));P.append(ring3(.042,.004,'gold',24,w='@'+n_,o=o,M=roty(math.pi/2)))
            ND[n_]=dict(parent='chest',pivot=o.tolist(),anim='limb',side=k,i=j*2+(k<0),ax=.55-.2*j,sp=.30)
    # ================= THÂN NHỆN =================
    def shellpart(prof,z0,dz,mat,W,nu=40,nv=26,bump=None,trim=None):
        """thân bầu dọc trục z: prof (t, tâm y, rx, ry trên, ry dưới)"""
        Q_=np.array(prof,float);I=[PchipInterpolator(Q_[:,0],Q_[:,i]) for i in range(1,5)]
        def fn(u,v):
            a=u*2*math.pi;yc,rx,rt,rb=[g(np.clip(v,0,1)) for g in I];c,s_=np.cos(a),np.sin(a);m=bump(u,v) if bump else 0
            return np.stack([s_*(rx+m),yc+c*(np.where(c>0,rt,rb)+m),z0+dz*v+0*u],-1)
        u_=np.linspace(0,1,nu+1);v_=np.linspace(0,1,nv+1);UU,VV=np.meshgrid(u_,v_);V_=fn(UU,VV).reshape(-1,3);tr=[]
        for r_ in range(nv):
            for c_ in range(nu):i=r_*(nu+1)+c_;tr+=[[i,i+1,i+nu+2],[i,i+nu+2,i+nu+1]]
        tr=np.array(tr);nn=np.cross(V_[tr[:,1]]-V_[tr[:,0]],V_[tr[:,2]]-V_[tr[:,0]]);cc=V_[tr].mean(1);cc=cc-np.stack([0*cc[:,0],I[0](np.clip((cc[:,2]-z0)/dz,0,1)),cc[:,2]],1)
        if (nn*cc).sum()<0:tr=tr[:,::-1]
        return Part(V_,tr,mat,np.stack([UU.ravel(),VV.ravel()],1),W),fn
    # ngực đầu: gắn hông
    q,fc=shellpart([(t,y_+UP,rx,rt,rb) for t,y_,rx,rt,rb in((0,.90,.02,.02,.02),(.06,.90,.10,.09,.08),(.25,.91,.185,.15,.115),(.5,.90,.225,.145,.125),(.75,.90,.200,.120,.115),(.94,.91,.12,.085,.08),(1,.915,.05,.04,.04))],.20,-.62,'shell','hips',bump=lambda u,v:.008*np.cos(u*2*math.pi*8)**2*np.sin(v*math.pi));P.append(q)
    for t in(.18,.40,.62,.82):C=fc(np.linspace(-.24,.24,25),np.full(25,t))+A(0,.004,0);P.append(tube(C,.0052,'gold',raw_=True,k=6,w='hips'))
    # eo thon nối người với thân nhện
    hy=Lv['hip'];P.append(lathe([(.150,1.00),(.158,1.06),(.150,1.13),(.138,hy-.02),(.140,hy+.03)],'suit',36,o=(0,0,-.008),w='hips',sc=(1.,.80)))
    # giáp eo nối người với thân nhện
    y=Lv['hip']+.050
    for a_,L,wd,m_ in((0,.19,20,'shell2'),(34,.20,17,'shell'),(-34,.20,17,'shell'),(66,.18,17,'shell2'),(-66,.18,17,'shell2'),(98,.16,17,'shell'),(-98,.16,17,'shell'),(132,.15,18,'shell2'),(-132,.15,18,'shell2'),(180,.15,22,'shell')):
        q=tasset(b,a_,y,L=L,wd=wd,off=.026,mat=m_,flare=.55,gemm='gem' if a_ in(0,66,-66) else None)
        for z in q:z.w='hips'
        P+=q
    # bụng: nút riêng để lắc theo
    W='@abd';o=A(0,.93+UP,-.40);cx=lambda P_:xf(xf(P_,None,tuple(-o)),rotx(.44))
    ph=lambda u,v:.010*np.sin(v*math.pi*7)**2*np.sin(v*math.pi)
    q,fa=shellpart([(t,y_+UP,rx,rt,rb) for t,y_,rx,rt,rb in((0,.93,.03,.03,.03),(.05,.95,.10,.09,.09),(.18,1.00,.23,.20,.19),(.38,1.06,.325,.285,.25),(.58,1.09,.335,.30,.25),(.78,1.08,.255,.24,.20),(.92,1.05,.13,.13,.11),(.98,1.02,.05,.055,.05),(1,1.01,.015,.015,.015))],-.40,-1.02,'shell',W,48,36,bump=ph);P.append(cx(q))
    for t in(.20,.34,.48,.62,.76):C=fa(np.linspace(-.27,.27,29),np.full(29,t))+A(0,.006,0);P.append(cx(tube(C,.0050,'gold',raw_=True,k=6,taper=lambda t:.35+.65*np.sin(t*math.pi),w=W)))
    # hoa văn đồng hồ cát lớn trên lưng bụng
    for s_ in(1,-1):
        g=lambda u,v,s_=s_:fa((u-.5)*.20*(.10+.90*v**.8)*1.,.50+s_*(.015+.17*v))+A(0,.010,0);P.append(cx(plate(g,'gem','gold',tw=.006,ht=.003,th=.004,nu=12,nv=10,out=A(0,1,0),w=W,name='hour')))
    for i in range(6):
        t=.26+.10*i
        for k in(1,-1):p=fa(np.array([k*.165]),np.array([t]))[0];n=nrm(p-A(0,1.05+UP,p[2]));P.append(cx(spike([p-n*.01,p+n*.05,p+n*.095+A(0,0,-.03)],.013,.011,'shell2',edge='gold',n=8,ref=A(0,0,1),w=W)));P+=[cx(z) for z in gem(p+n*.004+A(0,-.035,0),n,A(0,1,0),.012,.016,'gem','gold','oval',w=W)]
    for k in(1,-1,0):p=A(k*.030,1.0+UP,-1.40);P.append(cx(spike([p,p+A(k*.02,-.03,-.05),p+A(k*.01,-.10,-.08)],.016,.014,'shell2',n=8,ref=A(0,1,0),w=W)))
    ND['abd']=dict(parent='hips',at=o.tolist(),anim='seg',i=0,am=.05,cu=-.18)
    # ================= CHÂN: ba đốt, trục +z =================
    for i,d in enumerate(LEGS):
        l1,l2,l3=d['l']
        a,b_,c_=f'@lg{i}a',f'@lg{i}b',f'@lg{i}c';sec=lambda L,r0,r1,W,mt:tube(np.array([[0,0,0],[0,0,L*.12],[0,0,L*.5],[0,0,L*.9],[0,0,L]]),1.,mt,n=12,k=10,taper=lambda t:np.interp(t,[0,.12,.45,.9,1],[r0*.7,r0,lerp(r0,r1,.35)*1.08,r1,r1*.8]),w=W)
        P.append(sec(l1,.044,.036,a,'shell2'));P.append(sec(l2,.036,.024,b_,'shell'));P.append(ring3(.036,.0045,'gold',18,w=b_,o=(0,0,l2*.10)));P.append(ring3(.029,.004,'gold',18,w=b_,o=(0,0,l2*.88)))
        P.append(lathe([(0,-.036),(.028,-.022),(.036,0),(.028,.022),(0,.036)],'shell2',14,w=b_,M=rotx(math.pi/2)));P.append(lathe([(0,-.030),(.022,-.018),(.029,0),(.022,.018),(0,.030)],'shell2',14,w=c_,M=rotx(math.pi/2)))
        P.append(spike([A(0,0,0),A(0,0,l3*.35),A(0,0,l3*.8),A(0,0,l3)],.033,.029,'shell',edge='gold',n=16,ref=A(0,1,0),w=c_,prof=lambda t:np.interp(t,[0,.1,.5,.85,1],[.8,1,.72,.34,0])))
        for q,(z,L) in enumerate(((.25,.09),(.50,.11),(.74,.08))):P.append(spike([A(0,.024,l2*z),A(0,.06,l2*z+.03),A(0,.024+L,l2*z+.085)],.0085,.007,'shell2',edge='gold',n=8,ref=A(1,0,0),w=b_))
        for z in(.22,.45):P.append(spike([A(0,.018,l3*z),A(0,.05,l3*z+.03),A(0,.075,l3*z+.07)],.007,.006,'shell2',n=7,ref=A(1,0,0),w=c_))
        P+=gem(A(0,.030,l2*.08),A(0,1,0),A(0,0,1),.012,.017,'gem','gold','rhomb',w=b_)
        pv=legrest(d)
        for q in range(3):ND[f'lg{i}'+'abc'[q]]=dict(parent='root',anim='leg',pv=pv[q])
    # ================= ĐẦU =================
    h.obstacle([q for q in P if q.name in('cup','pauldron')]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.86,w=.0190,grav=.40,d0=lambda az,r:A(math.sin(az*D2)*.9,.80-.3*r,-.55),wave=.012,wf=1.2,boff=.032)
    for s_ in(1,-1):
        for az,el,L,w in((58,52,.52,.014),(70,46,.62,.015),(82,42,.54,.013)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.016,-.02,.010),H+A(s_*.086,.02,.034),H+A(s_*.096,-.08,.060),H+A(s_*.088,-.19,.110),H+A(s_*.100,-L*.7,.128),H+A(s_*.086,-L,.122)],28);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,[(-46,-.066,-.090,-.006,.013),(-30,-.050,-.074,.024,.0135),(-16,-.030,-.050,.052,.0125),(16,.030,.050,.052,.0125),(30,.050,.074,.024,.0135),(46,.066,.090,-.006,.013)]);P+=HH
    P+=crown(b,f,n=7,h=.10,r=.094,y=.132,mat='gold',trim='gold',gemm='gem',front=1.7,a=120,kind='spike',tilt=-12,band=.014)
    # sáu mắt phụ trên trán và chân nhện vàng cài tóc
    at=facefn(f)
    for s_ in(1,-1):
        for x,y,r in((.018,.090,.0060),(.034,.082,.0048),(.047,.070,.0038)):p=at(np.array([s_*x]),np.array([y]),.003)[0];n=nrm(p-H-A(0,.05,-.02));P+=gem(p,n,A(0,1,0),r,r*1.25,'gem','shell','oval',w='head',claws=0)
        for j in range(3):p,d=h.scalp(s_*(58+j*16),46-j*8);q=p+d*.02;P.append(tube(np.array([q,q+d*.045+A(0,.03,0),q+d*.075+A(0,-.005,.02),q+d*.070+A(0,-.055,.035)]),.0042,'gold',n=14,k=6,taper=lambda t:1-.8*t,w='head'))
    return P,M,ND
