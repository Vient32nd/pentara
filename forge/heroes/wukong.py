from sculpt import *
from nezha import flamep
SEX='M';LIGHT=('#fff2dc','#ffb03a','#ff5a3a');META=dict(c1='#ffb53a',c2='#ff5a3a');BODY=dict(uni=1.03,shoulder=1.30,armT=1.20,chestx=1.16,curlR=66,curlL=50)
def furtex(out,c0,c1,c2,N=1024,seed=3,L=30,n=26000):
    """lông ngắn dày: hàng vạn nét mảnh cùng chiều rủ"""
    r=np.random.default_rng(seed);im=np.ones((N,N,3),np.float32)*hexf(c0);b=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),24);b/=b.std();im*=(1+.16*b)[...,None];im=(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1].copy();a,m,t=hexf(c0),hexf(c1),hexf(c2)
    for i in range(n):
        x,y=r.integers(0,N,2);d=r.normal(0,.28)+.25*math.sin(x*.012+y*.008);l=L*r.uniform(.5,1.1);k=r.random()**1.4;c=(a*(1-k)+m*k) if r.random()<.8 else t;c=np.clip(c*r.uniform(.75,1.15),0,1)*255;cv2.line(im,(int(x),int(y)),(int(x+math.sin(d)*l),int(y+math.cos(d)*l)),(float(c[2]),float(c[1]),float(c[0])),1,cv2.LINE_AA)
    cv2.imwrite(out,im);return out
def tigertex(out,N=1024):
    r=np.random.default_rng(7);furtex(out,'#c8741c','#f0a040','#ffe0a0',N,5,26,20000);im=cv2.imread(out).astype(np.float32)/255;G=np.zeros((N,N),np.float32)
    for i in range(15):
        y=int((i+.5)/15*N+r.uniform(-12,12))
        for s in(0,1):
            x0=0 if s==0 else N;L=N*r.uniform(.34,.52)*(1 if s==0 else -1);P=np.array([[x0,y],[x0+L*.35,y+r.uniform(-24,24)],[x0+L*.72,y+r.uniform(-30,30)],[x0+L,y+r.uniform(-36,36)]]);C=cr(np.c_[P,P[:,:1]*0],40)[:,:2]
            for j in range(39):w=(1-j/39)**.7*r.uniform(26,30);cv2.line(G,tuple(np.round(C[j]).astype(int).tolist()),tuple(np.round(C[j+1]).astype(int).tolist()),1.,max(1,int(w)),cv2.LINE_AA)
    n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),2.5);n/=n.std();k=np.clip((cv2.GaussianBlur(G,(0,0),4)+n*.10-.45)*5,0,1)[...,None];im=im*(1-k*.93)+np.array([.03,.035,.05])*k*.93;cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8));return out
def scaletex(out,N=1024,c0='#6a3a0a',c1='#e8a830',c2='#fff0b0',n=22):
    """giáp hoàng kim tỏa tử: vảy vàng xếp lớp"""
    Y,X=np.mgrid[0:N,0:N].astype(np.float32)/N*n;im=np.ones((N,N,3),np.float32)*hexf(c0)*.5;row=np.floor(Y*1.6)
    for k in(2,1,0):
        rw=row-k+1;xx=X+.5*np.mod(rw,2);cx=np.round(xx);dx=(xx-cx);dy=Y*1.6-rw;ins=(np.hypot(dx/.52,(dy-.2)/1.15)<1)&(dy>-.1);t=np.clip(dy/1.35,0,1)[...,None];c=hexf(c1)*(1-t)*.62+hexf(c1)*t;ed=smooth(.80,.96,np.hypot(dx/.52,(dy-.2)/1.15))[...,None];c=c*(1-ed)+hexf(c2)*ed;c=c*(1-.35*smooth(.10,.0,abs(dx))[...,None]*0);im=np.where(ins[...,None],c,im)
    cv2.imwrite(out,(np.clip(im,0,1)[:,:,::-1]*255).astype(np.uint8));return out
def build(b,D):
    f=Face(b,ear=.004,eyeh=.80,browang=.74,low=1.10,tilt=.0055,jaw=.0020,cheek=.0030,smile=.30,browth=1.5);FU='#a8641e';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    def mask(col,x,y,z,ax,fr,mix,mul):
        # mặt khỉ: vùng da hình trái đào quanh mắt và miệng, viền đỏ sẫm, quanh nữa là lông
        d=np.minimum(np.hypot((ax-.026)/.034,(y-.026)/.040),np.hypot(ax/.040,(y+.040)/.050))+.05*np.sin(np.arctan2(y-.0,x)*19)*.5;k=smooth(1.10,.90,d)*(z>.0);sk=np.array([.88,.60,.44]);e=np.exp(-((d-.94)/.10)**2)*(z>.0);r=np.random.default_rng(1);n=(np.sin(x*2600+y*900)*np.sin(y*3100-x*700))*.5+.5;fur=col*(.70+.55*n[...,None])
        out=fur*(1-k[...,None])+(sk*(.92+.08*n[...,None]))*k[...,None];out=out*(1-.62*e[...,None])+np.array([.50,.13,.07])*.62*e[...,None]
        for q,c in((np.exp(-((ax-.030)/.026)**2-((y-.046)/.010)**2),np.array([.80,.16,.08])),(np.exp(-(ax/.0085)**2-((y-.085)/.022)**2),np.array([.78,.12,.06]))):out=out*(1-.55*q[...,None])+c*.55*q[...,None]
        return out
    P,M=face_parts(f,D,skin=FU,iris='#ffc020',iris2='#ff3a1a',brow='#3a1808',line='#1a0806',emit=2.6,lips='#9a4a3a',blush=.0,contour=.6,fn=mask)
    mats(M,b,D,FU,main='#c8982a',mainm=1.,mainr=.24,coat=.6,gold='#ffd060',goldr=.16,suit='#5a1410',cloth='#c8201c',lining='#ffb030',cape='#b01420',gem='#ff3a1a',glow='#ffc040',boot='#2a1410',glove=FU,leather='#4a1c10',iron=dict(c='#1c0c10',metal=.85,rough=.26,coat=.8),plume=dict(c='#a01018',rough=.42,sheen=.4),plume2=dict(c='#ffc85a',rough=.40,sheen=.4),pants=dict(c='#d89a2a',rough=.6,sheen=.35),fire1=dict(c='#ff6a14',rough=.4,emit=1.0,ec='#ff4a08'),fire2=dict(c='#ffd86a',rough=.4,emit=1.3,ec='#ffb030'))
    M['bodyskin']=pmat('bodyskin','#ffffff',0,.72,tex=furtex(D+'/body.png','#8a4c14','#c8822e','#ffd890'),vcol=False,sheen=.5);M['tiger']=pmat('tiger','#ffffff',0,.70,tex=tigertex(D+'/tiger.png'),sheen=.5);M['scale']=pmat('scale','#ffffff',.92,.28,tex=scaletex(D+'/scale.png'),coat=.4);M['furh']=hair_mat('furh',hair_tex(D+'/fur.png','#5a2c0c','#b87024','#ffdc94',streak=.30),rough=.6,aniso=.3,spec=.3)
    P.append(muscles(under(b,glove=False,extra=lambda y,x,z,k:'bodyskin' if k[:2] in('ha','el') or x>.150 and k[:2]=='sh' else 'scale' if y>hy-.03 else 'pants'),b,.7,2))
    # ---- giáp vàng vảy, mặt hộ tâm, khăn lụa đỏ quấn cổ
    P+=chest(b,'scale','gold',off=.013,style='pec',fil=False,gemm='gem',gshape='drop',gsize=(.020,.028),ab=3,abmat='scale',back=True)
    for i,(dy,r_,o) in enumerate(((.030,.026,.030),(.062,.024,.018))):a=np.linspace(0,360,46)[:-1];C=T(a,np.full(45,sy+dy)+.012*np.cos(a*D2)*-1+.006*np.sin(a*D2*3+i),o);P.append(tube(np.vstack([C,C[:1]]),r_,'cape',raw_=True,k=9,flat=.75,w='chest',taper=lambda t,i=i:1+.18*np.sin(t*37+i*2)))
    for s_,L,sd in((1,.95,2),(-1,.80,5)):
        C0=[A(s_*.02,sy+.05,-.13),A(s_*.14,sy+.06,-.22),A(s_*.34,sy-.02,-.36),A(s_*.52,sy-.22,-.44),A(s_*(.62),sy-.52,-.52)];C=Curve(np.array(C0)*A(1,1,1)+0)
        def rb(u,v,C=C,sd=sd):p=C(v);t_=nrm(C(np.clip(v+.01,0,1))-C(np.clip(v-.01,0,1)));n=np.cross(t_,A(0,0,1));n=n/np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-6);wd=.150*np.interp(v,[0,.12,.85,1],[.45,1,1,.62]);return p+n*((u-.5)*wd)[...,None]+A(0,0,1)*(.018*np.sin(u*9+v*11+sd)*np.clip(v*3,0,1))[...,None]
        P.append(plate(rb,'cape','gold',tw=.006,ht=.001,th=.0022,nu=12,nv=34,sides='lrb',out=A(0,0,-1),back=True,backmat='lining',w='chest',sway=lambda u,v:np.clip(v*1.2-.1,0,1)*.9,name='scarf'))
    for S in 'LR':
        k=1 if S=='L' else -1;q,Sh=pauldron(b,[dict(r=(.118,.100,.108),el0=.44,el1=1.06,az=76,pt=.20,flare=.05,nv=7,mat='metal'),dict(r=(.118,.112,.120),el0=.10,el1=.74,az=86,pt=.26,flare=.07,up=.018,nv=9,mat='scale'),dict(r=(.114,.118,.126),el0=-.10,el1=.44,az=80,pt=.26,flare=.09,up=.018,nv=9,tw=.010,mat='metal',fil=baroque(.5,.5,.38,asp=2.),fr=.0024)],side=S,tilt=12,off=(-.004,.004,0));P+=q
        w={'chest':.45,'sh'+S:.55};p=Sh(np.array([0.]),np.array([.92]),(.122,.106,.114))[0];P+=flamep(p,nrm(Sh.Y+Sh.X*.4),.095,.024,w,'metal','gold')
        P+=cuffs(b,S,'ua',((.72,.05),),'metal','gold',.008,gemm=None);P+=arm(b,S,claw=0,spk=2,sp=.040,mat='metal',gemm='gem',flare=.018,rere=False,glove='leather');P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=.03,heel=.018,point=.75,flare=.014,gemm='gem')
    # ---- váy da hổ, thắt lưng, khố đỏ
    y=hy+.044;P+=belt(b,'cape','gold',gemm=None,h=.060,y=y,off=.020);P+=belt(b,'metal','gold',gemm='gem',h=.032,y=y,off=.030,size=(.034,.030),shape='oval')
    for a0,a1,y1,sd in((-128,-22,.46,3),(22,128,.44,5),(112,248,.42,7)):P+=panel(b,a0,a1,y-.016,y1,wid=1.08,tip=.10,flare=.12,back=.05 if a0>100 else 0,nf=2,amp=.012,seed=sd,off=.022,nu=34,mat='tiger',lin='lining',tw=.0055,shape='bat',full=1.26,lam=.10)
    P+=panel(b,-20,20,y-.014,.34,wid=1.05,tip=.16,flare=.12,nf=1.2,amp=.010,seed=30,off=.034,nu=18,mat='cloth',lin='lining',tw=.008,fil=baroque(.5,.40,.24,asp=.45),full=1.2)
    for s_ in(1,-1):P+=tasset(b,s_*50,y-.004,L=.19,wd=18,off=.040,flare=.22,mat='scale');P+=tasset(b,s_*84,y-.004,L=.17,wd=16,off=.040,flare=.24,mat='scale')
    # ---- lông má, bờm vuốt ngược, tai
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#4a220a','#b86c1e','#ffdc84',streak=.30));P.append(h.cap(L_));r=h.rg;at=facefn(f)
    for s_ in(1,-1):
        for ring,(n,L,w,dx) in enumerate(((11,.082,.0125,.0),(9,.066,.0115,-.012))):
            for i in range(n):
                t=i/(n-1);yy=lerp(.062,-.092,t);xx=np.interp(yy,[-.095,-.06,.0,.06],[.030,.056,.070,.072])+dx;p=at(np.array([s_*xx]),np.array([yy]),.000)[0];d=nrm(A(s_*(1.1-.35*t),-.25-.85*t,-.55+.35*t));l=L*r.uniform(.85,1.2)*(1.05-.25*t);P+=h.clump(cr([p-d*.004,p+d*l*.45+A(0,-.004,.004),p+d*l+A(0,-l*.28,-.004)],10),w,1,mat='furh',sway=False)
        e=A(s_*.086,.010,-.008);P.append(plate(lambda u,v,s_=s_,e=e:np.stack([e[0]+s_*(.004+.030*np.sin(u*math.pi)*(1-v*.55)),e[1]+(-.036+.078*u),e[2]-.010-.020*np.sin(u*math.pi)*(1-v)+.012*v],-1)+H,'bodyskin','gold',tw=0,ht=0,th=.003,nu=12,nv=5,sides='',out=A(s_*.4,0,1),back=True,backmat='bodyskin',w='head',name='ear'))
    for ring,(nn,L,w,azm,e0) in enumerate(((15,.13,.0165,72,26),(15,.17,.0175,84,40),(13,.20,.0185,96,54),(11,.21,.0185,110,68),(8,.20,.0185,130,80))):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm;p,d=h.scalp(az,e0+r.uniform(-2,2));u=nrm(A(d[0]*.55,.42-.02*ring,-1.));l=L*r.uniform(.85,1.2);P+=h.clump(cr([p-d*.004,p+u*l*.35+d*.020,p+u*l*.70+A(0,.004,0)+d*.014,p+u*l+A(0,.010+.02*r.random(),-.01)],14),w,2)
    for i in range(22):az=180+(i-10.5)*11;az=az if az<180 else az-360;p,d=h.scalp(az,40-22*(i%3));u=nrm(d*.6+A(0,-.35,-.6));l=.17*r.uniform(.85,1.2);P+=h.clump(cr([p-d*.004,p+u*l*.4+d*.012,p+u*l+A(0,-.03,-.01)],12),.019,2)
    # ---- kim cô và mũ cánh phượng, hai lông trĩ dài
    a=np.linspace(0,360,60)[:-1];hp=lambda az,el,o:np.array([h.scalp(z if z<=180 else z-360,el+0)[0]+h.scalp(z if z<=180 else z-360,el)[1]*o for z in az]);el=np.interp(np.abs((a+180)%360-180),[0,90,180],[34,30,22]);C=np.array([h.scalp(z if z<=180 else z-360,e)[0]+h.scalp(z if z<=180 else z-360,e)[1]*.012 for z,e in zip(a,el)]);P.append(tube(np.vstack([C,C[:1]]),.0068,'gold',raw_=True,k=9,w='head'))
    p0=h.scalp(0,36)[0]+h.scalp(0,36)[1]*.016
    for s_ in(1,-1):P.append(spike(cr([p0+A(s_*.004,-.008,.002),p0+A(s_*.020,.004,.004),p0+A(s_*.026,.022,.0),p0+A(s_*.012,.030,.0),p0+A(s_*.008,.020,.003)],20),.0060,.0055,'gold',n=20,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.6,1],[1,.9,.3])))
    P+=gem(p0+A(0,.004,.006),A(0,.2,1),A(0,1,0),.0095,.0120,'gem','gold','oval',w='head');P+=crown(b,f,n=9,h=.080,r=.090,y=.128,front=1.7,a=120,kind='spike',tilt=-14,band=.020)
    for s_ in(1,-1):
        C=cr([H+A(s_*.040,.150,-.030),H+A(s_*.090,.330,-.060),H+A(s_*.190,.560,-.180),H+A(s_*.330,.660,-.420),H+A(s_*.430,.560,-.680),H+A(s_*.470,.360,-.840)],46);P.append(spike(C,.0165,.0040,'plume',edge='plume2',n=46,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.06,.5,.9,1],[.3,1,.85,.5,0]),sway=np.linspace(0,1,46)**1.4*.8 if 0 else .4));P.append(ball(C[0],.0105,'gold','head',14))
    # ---- đuôi khỉ
    W='@tail0';b0=A(0,hy+.010,-.105);C=cr([(0,0,0),(.02,-.10,-.16),(.10,-.26,-.34),(.24,-.26,-.52),(.36,-.04,-.62),(.40,.22,-.60),(.32,.36,-.54),(.24,.30,-.50)],56);P.append(tube(C,.0215,'furh',raw_=True,k=10,taper=lambda t:np.interp(t,[0,.1,.85,1],[.7,1,.85,.25])*(1+.06*np.sin(t*120)),w=W))
    for i in range(46):
        t=.06+.92*i/45;j=min(54,int(t*55));d=nrm(C[j+1]-C[j]);n=nrm(np.cross(d,A(math.sin(i*2.4),math.cos(i*2.4),.3)));l=.050*(1.1-.35*t);p=C[j]+n*.014;P+=h.clump(cr([p,p+n*l*.4+d*l*.5,p+n*l*.45+d*l*1.2],7),.0095,1,mat='furh',sway=False,n=6) if 0 else [spike(cr([p,p+n*l*.40+d*l*.5,p+n*l*.42+d*l*1.2],7),.0085,.0035,'furh',n=7,ref=n,w=W,prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0]))]
    ND['tail0']=dict(parent='hips',pivot=[0,0,0],at=b0.tolist(),anim='tail',i=0)
    # ---- gậy Như Ý: thân sơn son, hai đầu bọc vàng, đốt chữ sáng
    W='@weapon';P+=grip(.30,.0175,'leather','gold',pommel=None);P.append(tube(np.array([[0,-.62,0],[0,.10,0],[0,.92,0]]),.0158,'iron',n=12,k=14,w=W))
    for s_,y0,y1 in((1,.92,1.20),(-1,-.62,-.90)):
        P.append(lathe([(.0165,y0-s_*.01),(.0240,y0),(.0225,y0+s_*.012),(.0205,y0+s_*.05),(.0205,y1-s_*.05),(.0235,y1-s_*.02),(.0245,y1-s_*.006),(.0,y1)],'gold',22,w=W))
        for q in(.075,.105,.135,.165,.195):P.append(ring3(.0212,.0026,'gold' if q!=.135 else 'gem',22,w=W,o=(0,y0+s_*q,0)))
        for i in range(6):a_=i/6*2*math.pi;d=A(math.cos(a_),0,math.sin(a_));P.append(spike([d*.0165+A(0,y0-s_*.002,0),d*.0195+A(0,y0-s_*.040,0),d*.0168+A(0,y0-s_*.085,0)],.0085,.004,'gold',n=8,ref=d,w=W,prof=lambda t:np.interp(t,[0,.4,1],[1,.8,0])))
    for i in range(5):P.append(ring3(.0166,.0020,'glow',20,w=W,o=(0,.36+.095*i,0)))
    ND['weapon']=wnode('R',True);return P,M,ND
