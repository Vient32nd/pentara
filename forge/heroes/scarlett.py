from modern import *
from cerberus import wolf,furtex
from nezha import flamep
SEX='F';LIGHT=('#fff0e6','#ff2a3a','#8ab0ff');META=dict(c1='#ff2a3a',c2='#ffd08a');BODY=dict(uni=1.03,shoulder=1.04)
def braid(C,r,mat,W,tw=8.,sway=0.):
    """bím tóc ba lọn"""
    C=np.asarray(C,float);t=np.linspace(0,1,len(C));g=np.gradient(C,axis=0);g/=np.linalg.norm(g,axis=1,keepdims=True);u=np.cross(g,A(.1,.05,1.));u/=np.linalg.norm(u,axis=1,keepdims=True);v=np.cross(g,u);P=[];tp=np.interp(t,[0,.1,.85,1],[.9,1.05,.85,.35])
    for k in range(3):
        ph=t*tw*2*math.pi+k*2*math.pi/3;q=tube(C+(u*np.sin(ph)[:,None]*r*.95+v*(np.sin(2*ph)*.55)[:,None]*r)*tp[:,None],r*.70,mat,raw_=True,k=8,taper=lambda x:np.interp(x,[0,.1,.85,1],[.9,1.05,.85,.35]),w=W)
        q.uv=np.stack([q.uv[:,0],(q.uv[:,1]/max(q.uv[:,1].max(),1e-6))],1);q.sway=np.repeat(t,len(q.v)//len(t))[:len(q.v)]*sway if len(q.v)%len(t)==0 else q.sway;P.append(q)
    return P
def plaid(out,N=768):
    """vải len đỏ sẫm dệt chéo, viền ren đen"""
    r=np.random.default_rng(4);y,x=np.mgrid[0:N,0:N];im=np.ones((N,N,3),np.float32)*hexf('#a80f1c');tw=.5+.5*np.sin((x+y)*2*math.pi/5);n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),sigmaX=2,sigmaY=14);L=cv2.resize(r.normal(size=(8,8)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC);im=im*(.92+.14*tw+.9*n+.10*L)[...,None]
    for f_,a in((6,.10),(24,.05)):im=im*(1-a*(np.sin(x/N*2*math.pi*f_)>.96)[...,None])
    cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def crossbow(W):
    """nỏ săn: báng gỗ, cánh cung thép, bánh răng lên dây, mũi tên bạc"""
    P=[plate(lambda u,v:np.stack([(u*2-1)*np.interp(v,[0,.15,.45,.7,1],[.030,.034,.020,.022,.016]),lerp(-.30,.36,v),np.interp(v,[0,.2,.5,1],[-.050,-.020,.006,.012])+.012*np.cos((u*2-1)*1.4)],-1),'wood_','gold',tw=.006,ht=.002,th=.034,nu=10,nv=26,out=A(0,0,1),back=True,backmat='wood_',w=W,name='stock')]
    for s_ in(1,-1):
        C=cr([(0,.33,.020),(s_*.10,.345,.020),(s_*.22,.300,.020),(s_*.31,.215,.020),(s_*.345,.165,.022)],26);P.append(spike(C,.024,.013,'metal',edge='gold',n=26,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.15,.7,1],[.9,1.,.62,.30])));P.append(tube(np.array([C[-1],[0,.045,.034]]),.0022,'string',n=6,k=5,w=W));P.append(spike([C[16],C[16]+A(s_*.02,.03,0),C[16]+A(s_*.045,.080,0)],.012,.006,'gold',n=8,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.7,1,0])))
    q=gearp(.030,12,.012,.45,'gold',4,.18,w=W,o=(.030,.03,.0),M=roty(math.pi/2));P+=q if isinstance(q,list) else [q];P.append(tube(np.array([[0,.04,.036],[0,.25,.036],[0,.44,.036]]),.0052,'silver',n=5,k=7,w=W));P.append(spike([[0,.42,.036],[0,.47,.036],[0,.55,.036]],.020,.010,'silver',edge='silver',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.25,1],[.4,1,0])))
    P+=gem(A(0,.20,.040),A(0,0,1),A(0,1,0),.013,.018,'gem','gold','drop',w=W);P.append(tube(cr([(0,-.02,-.02),(.0,-.075,-.055),(0,-.10,-.020)],8),.0046,'gold',raw_=True,k=6,w=W));return P
def build(b,D):
    f=Face(b,ear=.0,eyeh=.80,browang=.24,tilt=.0050,low=1.06,smile=.08);SK='#f4d2bf';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#c8782a',iris2='#ffe0a0',brow='#3a1c14',line='#1a0a0a',emit=1.2,lips='#c02a34',shad=.45,shadow='#7a2a2a',blush=.24,contour=.40,lipk=.9)
    mats(M,b,D,SK,main='#5a1018',mainm=.85,mainr=.26,coat=.6,gold='#e8b85a',goldr=.20,suit='#1c1216',cloth='#f4ece0',lining='#5a0810',cape='#a80f1c',gem='#ff2a3a',glow='#ff5a5a',boot='#2a1610',glove='#2a1814',leather='#4a2616',wood_=dict(c='#5a3018',rough=.35,coat=.7),string=dict(c='#f0e4c8',rough=.5),silver=dict(c='#e4ecf4',metal=1,rough=.14),spir=dict(c='#8a0a1a',rough=.35,emit=.85,ec='#e00a24'),spir2=dict(c='#ff3a3a',rough=.4,emit=1.5,ec='#ff2a2a'),wh=dict(c='#fff6e0',rough=.3,emit=3.,ec='#ffe0b0'))
    M['wool']=pmat('wool','#ffffff',0,.70,tex=plaid(D+'/wool.png'),sheen=.5)
    P.append(under(b,glove=True,cuts=[lambda v:Lv['chest']+.062-v[:,1]]))
    # ---- áo trắng tay bồng, nịt da buộc dây
    q,sg_=shirt(b,'cloth',off=.007,seed=4,ybot=cy+.004,blouse=.0,low=.050);P+=q
    q,yb,U=bodice(b,'leather','gold',mid='metal',top=.030,vneck=.018,gemm='gem',waist=wy-.010);P+=q
    for S in 'LR':
        P+=bagsleeve(b,S,t0=.0,L=.26,D=.16,wd=.052,mat='cloth',lin='cloth',trim='gold',seed=2+(S=='L'),pw=1.3,r0=.016)[0];P+=cuffs(b,S,'ua',((.30,.03),(.86,.04)),'leather','gold',.012,gemm=None);P+=arm(b,S,claw=0,spk=0,mat='leather',gemm='gem',flare=.010,rere=False,elbow=False);P+=leg(b,S,mat='leather',boot='boot',knee=True,thigh=False,kspike=0,heel=.050,point=.8,flare=.010,gemm='gem')
        for t in(.30,.62):a=np.linspace(0,360,36);P.append(tube(b.limbs['th'+S](a,np.full(36,t),.0045),.0085,'leather',raw_=True,k=6,flat=.42,w={'th'+S:1.}));p=b.limbs['th'+S](np.array([30.]),np.array([t]),.012)[0];P.append(ring3(.0115,.0026,'gold',14,w={'th'+S:1.},o=p))
    # ---- đai đeo túi, rìu nhỏ, váy len đỏ xẻ trước
    y=hy+.040;P+=belt(b,'leather','gold',gemm='gem',h=.044,y=y,off=.016,size=(.026,.024),shape='rhomb');P+=belt(b,'leather','gold',gemm=None,h=.024,y=y-.040,off=.030,tilt=.018 if 0 else 0)
    for a0,a1,y1,o,sd in((108,252,.20,.016,6),(-168,-44,.30,.020,3),(44,168,.30,.020,4)):P+=panel(b,a0,a1,y-.006,y1,wid=1.10,tip=.08,flare=.34,nf=2.8,amp=.018,seed=sd,off=o,nu=36,mat='wool',lin='lining',tw=.008,full=1.46,lam=.088,back=.12 if a0>100 else 0,shape='round')
    for a_ in(-58,62):
        p=T(np.array([a_*1.]),np.array([y-.052]),.040)[0];n=nrm(p*A(1,0,1));Mx=np.stack([nrm(np.cross(A(0,1,0),n)),A(0,1,0),n],1);P.append(sculpt(lambda x,y,z:rbox(x,y,z,(.036,.042,.022),.014),(-.05,-.055,-.035),(.05,.055,.035),.0068,'leather','hips',p,Mx));P.append(xf([plate(lambda u,v:np.stack([(u*2-1)*.037,.040-.050*v-.010*(1-abs(u*2-1))*v,.0245+.002*np.sin(u*math.pi)],-1),'leather','gold',tw=.004,ht=.0012,th=.004,nu=8,nv=6,out=A(0,0,1),back=True,backmat='leather',w='hips')],Mx,p)[0]);P.append(ball(p+n*.028-A(0,.012,0),.0062,'gold','hips',12))
    p=T(np.array([104.]),np.array([y-.030]),.040)[0];P.append(tube(np.array([p+A(0,.06,0),p,p-A(0,.22,-.01)]),.0095,'wood_',n=6,k=8,w='hips'));P.append(spike(cr([p+A(.0,.045,-.010),p+A(.014,.050,.045),p+A(.016,.040,.085)],10),.052,.007,'silver',edge='silver',n=10,ref=A(1,0,0),w='hips',prof=lambda t:np.interp(t,[0,.3,1],[.35,.55,1.])))
    # ---- khăn choàng đỏ trùm đầu, áo choàng dài
    m,_=mantle(b,L=.15,n=9,tip=.05,mat='wool',lin='lining',off=.030,flare=.06,a0=40,tw=.008,shape='point');P+=m;cp,_=cape(b,a0=98,y0=sy+.0,y1=.10,tip=.12,n=7,flare=.40,nf=5,amp=.024,shape='bat',off=.050,tw=.009,mat='wool');P+=cp
    hd,_=hood(b,f,'wool','lining','gold',r=(.122,.156,.148),y=.082,z=-.012,open_=60,tail=.12,peak=.022,drop=.150,tw=.009);P+=hd
    c=T(np.array([0.]),np.array([sy+.004]),.052)[0];P+=gem(c,A(0,.15,1),A(0,1,0),.020,.022,'gem','gold','oval',w='chest')
    for s_ in(1,-1):P.append(tube(cr([c,c+A(s_*.022,.012,.006),c+A(s_*.044,.0,.002),c+A(s_*.024,-.014,.004),c],16),.0068,'cape',raw_=True,k=7,flat=.6,w='chest'));P.append(spike(cr([c,c+A(s_*.016,-.06,.010),c+A(s_*.022,-.14,.006)],10),.0125,.003,'cape',n=10,ref=A(0,0,1),w='chest',prof=lambda t:np.interp(t,[0,.3,.9,1],[.5,.9,1,.5]),sway=.4))
    # ---- tóc nâu hạt dẻ: mái và bím dài vắt vai
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#1c0c08','#6a2c16','#d88a4a',streak=.26));P.append(h.cap(L_));HH=bangs(h,f,curtain(1.0,.0135,.022))
    for s_ in(1,-1):
        for az,el,L,w in((56,50,.18,.0145),(66,46,.24,.0150)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.012,-.01,.012),H+A(s_*.080,.04,.050),H+A(s_*.084,-.05,.070),H+A(s_*.074,-L,.084)],22);HH+=h.clump(h.push(C,.012),w,2)
    P+=HH;P+=braid(cr([H+A(.060,.020,-.050),H+A(.092,-.050,.010),H+A(.104,-.130,.080),H+A(.100,-.230,.128),H+A(.092,-.360,.140),H+A(.086,-.500,.132)],90),.0230,'hair','chest',tw=7.5,sway=.35);e=H+A(.086,-.506,.132);P.append(ring3(.0135,.0050,'gold',18,w='chest',o=e,M=rotx(math.pi/2)));r=h.rg
    for i in range(7):a=i/7*2*math.pi;d=A(math.cos(a),0,math.sin(a));P+=h.clump(cr([e+d*.004,e+d*.016+A(0,-.035,0),e+d*.012+A(0,-.085,0)],9),.0090,1)
    # ---- hồn sói đỏ lơ lửng bên vai, thân tan thành lửa
    W='@wolf';q=wolf(W,np.eye(3),(0,0,0),1.05,.30,.8,False,5,eye='wh')
    for p in q:p.m=np.array([{'fur2':'spir','mane':'spir2','inner':'spir2','nose':'dark','ivory':'wh','tongue':'spir2','lava':'wh','slit':'dark'}.get(str(x),str(x)) for x in p.m],object)
    q=[p for p in q];C=cr([(0,-.02,-.08),(.0,-.07,-.22),(.015,-.12,-.38),(.04,-.10,-.56),(.08,-.02,-.72),(.10,.03,-.90)],40);q.append(tube(C,.092,'spir',raw_=True,k=14,taper=lambda t:np.interp(t,[0,.2,.5,.8,1],[.95,1.15,.80,.36,.03]),w=W));rr=np.random.default_rng(3)
    for i in range(40):
        t=rr.uniform(.04,.93);j=int(t*39);p=C[j];g=nrm(C[min(39,j+1)]-C[max(0,j-1)]);a=rr.uniform(0,2*math.pi);n1=nrm(np.cross(g,A(1,0,.1)));n2=np.cross(g,n1);o=n1*math.cos(a)+n2*math.sin(a);R=.092*np.interp(t,[0,.2,.5,.8,1],[.95,1.15,.80,.36,.03]);d=nrm(g*.95+o*.42);l=rr.uniform(.10,.20);q.append(spike(cr([p+o*R*.85,p+o*(R+.012)+d*l*.45,p+o*R+d*l],8),.0210,.0070,'spir2' if i%3==0 else 'spir',n=8,ref=o,w=W,prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
    P+=q;ND['wolf']=dict(parent='root',at=[.60,1.42,-.22],rot=[0,-.12,0],anim='head',side=1,i=2)
    P+=crossbow('@weapon');ND['weapon']=wnode('R',False);return P,M,ND
