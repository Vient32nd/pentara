from modern import *
SEX='M';LIGHT=('#fff0ff','#b04aff','#ffcf6a');META=dict(c1='#c84aff',c2='#ffe08a');BODY=dict(uni=1.05,shoulder=1.28,armT=1.08,chestx=1.08,curlR=60,curlL=20)
def spiral(R,turns,r,mat,W,z=0,arms=2,o=(0,0,0),t0=.05,flat=.5):
    """xoắn ốc thôi miên: nhiều nhánh"""
    P=[]
    for j in range(arms):t=np.linspace(t0,1,110);a=t*turns*2*math.pi+j*2*math.pi/arms;P.append(tube(np.stack([np.cos(a)*R*t,np.sin(a)*R*t,0*t+z],1)+np.asarray(o,float),r,mat,raw_=True,k=6,flat=flat,taper=lambda t:.30+1.0*t,w=W))
    return P
def brocade(out,base='#1c0c2c',line='#7a3aa8',gold='#c89a4a',N=768):
    """gấm dệt hoa văn xoắn"""
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(N,N),tuple(int(c*255) for c in hexf(base)));d=ImageDraw.Draw(im);L=tuple(int(c*255) for c in hexf(line));G=tuple(int(c*255) for c in hexf(gold));n=6;s=N//n
    for j in range(-1,n+1):
        for i in range(-1,n+1):
            cx,cy=(i+.5+(j%2)*.5)*s,(j+.5)*s;t=np.linspace(.08,1,60)
            for k in(0,1):a=t*2*math.pi*1.7+k*math.pi;d.line([(cx+math.cos(q)*u*s*.36,cy+math.sin(q)*u*s*.36) for q,u in zip(a,t)],fill=L,width=5)
            d.polygon([(cx,cy-s*.50),(cx+7,cy-s*.44),(cx,cy-s*.38),(cx-7,cy-s*.44)],fill=G)
    a=np.asarray(im).astype(np.float32)/255;r=np.random.default_rng(3);w=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),sigmaX=.6,sigmaY=4);a=a*(1+.25*w[...,None]);cv2.imwrite(out,(np.clip(a,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def watch(W,o,s=1.):
    """đồng hồ quả quýt hai mặt"""
    P=[lathe([(0,-.013),(.052,-.012),(.060,-.006),(.062,0),(.060,.006),(.052,.012),(0,.013)],'gold',40,w=W,M=rotx(math.pi/2)),lathe([(0,-.0136),(.047,-.0136),(.047,.0136),(0,.0136)],'white',36,w=W,M=rotx(math.pi/2))]
    for z in(.0142,-.0142):
        P+=spiral(.042,2.6,.0026,'glow',W,z,2);P.append(ring3(.0475,.0030,'gold',40,w=W,o=(0,0,z)))
        for i in range(12):a=i/12*2*math.pi;d=A(math.sin(a),math.cos(a),0);P.append(tube(np.array([d*.039+A(0,0,z),d*.0445+A(0,0,z)]),.0014,'black',n=2,k=4,w=W))
    P.append(lathe([(0,.062),(.007,.062),(.009,.070),(.007,.078),(0,.079)],'gold',16,w=W));P.append(ring3(.013,.0028,'gold',20,w=W,o=(0,.092,0)));return xf(P,np.eye(3)*s,o)
def build(b,D):
    f=Face(b,eyeh=.70,browang=.34,low=1.10,tilt=.006,smile=.16,jaw=.0010,browth=1.5);SK='#ecccb4';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={};at=facefn(f)
    P,M=face_parts(f,D,skin=SK,iris='#d06aff',iris2='#ffe6ff',brow='#160c1c',line='#120816',emit=2.0,lips='#a86a64',shad=.30,shadow='#5a2a7a',blush=.05,contour=.34)
    mats(M,b,D,SK,main='#4a1a7a',mainm=.9,mainr=.24,coat=.7,gold='#f0c25a',goldr=.17,suit='#17101f',cloth='#f6f0ea',lining='#d88aff',cape='#241038',gem='#d84aff',glow='#e08aff',boot='#140c1a',glove='#f4eef4',leather='#24122a',white=dict(c='#fdf8f0',rough=.5,sheen=.3),black=dict(c='#120a18',rough=.4),lens_=dict(c='#f0c0ff',rough=.06,emit=1.6,ec='#d06aff',coat=1),disc=dict(c='#180a26',metal=.4,rough=.25,coat=.8))
    M['vest']=pmat('vest','#ffffff',.05,.40,tex=brocade(D+'/vest.png','#5a1a7a','#c07ae8','#ffd880'),sheen=.4);M['coat']=pmat('coat','#ffffff',0,.52,tex=brocade(D+'/coat.png'),sheen=.4)
    P.append(under(b))
    # ---- sơ mi, gi lê gấm, áo đuôi tôm
    P+=jacket(b,'cloth','cloth',a0=2,off=.009,open_=1.0,lapm='cloth',ytop=sy+.045,ybot=hy,tw=.002);P+=jacket(b,'vest','gold',a0=4,off=.017,open_=3.2,lapm='vest',tw=.006,ytop=cy+.075,ybot=hy-.020)
    for i in range(5):p=T(np.array([0.]),np.array([lerp(cy+.030,wy-.030,i/4)]),.024)[0];P.append(lathe([(0,.004),(.0075,.003),(.0085,0),(0,-.002)],'gold',16,o=p,M=rotx(math.pi/2),w='body'))
    P+=jacket(b,'coat','gold',a0=24,off=.029,open_=9,lapm='metal',tw=.009,ytop=sy+.054,ybot=wy-.010,wide=.004);P+=collar(b,h=.145,a0=46,fl=.055,mat='coat',lin='lining',y=sy+.038,off=.034,pt=.05,back=.02,tw=.009)
    for s_ in(1,-1):P+=panel(b,min(s_*66,s_*176),max(s_*66,s_*176),wy+.004,.30 if s_>0 else .30,wid=1.06,tip=.16,flare=.18,back=.12,nf=2,amp=.014,seed=6+s_,off=.030,nu=34,mat='coat',lin='lining',tw=.009,shape='slant',side=-s_,full=1.36,lam=.09)
    # ---- khăn cổ diềm trắng, trâm tím
    for i in range(4):
        y=sy+.022-.036*i;w_=.030+.010*i;p0=T(np.array([0.]),np.array([y]),.024+.004*i)[0]
        P.append(plate(lambda u,v,p0=p0,w_=w_,i=i:np.stack([(u*2-1)*w_*(.55+.75*v),-.052*v-.010*np.cos((u*2-1)*9)*v,.006+.014*v*np.sin(np.clip(v,0,1)*2.2)+.007*np.sin((u*2-1)*13+i)*v],-1)+p0,'white','white',tw=0,th=.002,nu=30,nv=8,out=A(0,.1,1),back=True,backmat='white',w='chest',name='jabot',tone=lambda u,v:.80+.22*v))
    P+=gem(T(np.array([0.]),np.array([sy+.030]),.034)[0],A(0,.2,1),A(0,1,0),.015,.019,'gem','gold','oval',w='chest')
    for S in 'LR':
        P.append(limbcloth(b,S,'ua',-.10,1.04,.0165,'coat',seed=2+(S=='L'),amp=.0030,nu=34,nv=26,taper=lambda v:.55+.6*smooth(0,.3,v)))
        q=sleeve(b,S,t0=-.04,L=.292,r1=.070,mat='coat',lin='lining',trim='gold',tip=.02,nf=3,seed=3);P+=q[0] if isinstance(q,tuple) else q;P+=cuffs(b,S,'fa',((.66,.13),),'vest','gold',.020,gemm='gem');P+=cuffs(b,S,'fa',((.90,.05),),'white','white',.012,gemm=None);P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=0,heel=.026,point=.8,flare=.010,gemm='gem')
        q,Sh=pauldron(b,[dict(r=(.104,.084,.098),el0=.30,el1=1.00,az=74,pt=.20,flare=.05,nv=9,mat='metal',tw=.007,fil=baroque(.5,.50,.38,asp=2.0),fr=.0022)],side=S,tilt=12,off=(-.004,.008,0));P+=q
        for i in range(9):az=(i-4)*19;p=Sh(np.array([az*1.]),np.array([.31]),(.104,.084,.098))[0];P.append(spike(cr([p,p+A(0,-.030,0)+Sh.Y*0,p+A(0,-.066,0)],7),.0052,.0050,'gold',n=7,ref=A(0,0,1),w={'chest':.35,'sh'+S:.65},prof=lambda t:np.interp(t,[0,.2,.9,1],[1.3,.7,.9,.4]),sway=.3))
    y=hy+.030;P+=belt(b,'leather','gold',gemm='gem',h=.036,y=y,off=.026,size=(.022,.020),shape='oval');P+=chainon(np.array([T(np.array([lerp(10,58,t)]),np.array([wy+.020-.046*math.sin(t*math.pi)]),.040)[0] for t in np.linspace(0,1,10)]),.018,.0028,.012,'gold',w='body')
    # ---- tóc vuốt ngược, một lọn bạc; ria và chòm râu; kính một mắt xoắn
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#0c0612','#241232','#7a4ab0',streak=.24));M['hairw']=hair_mat('hairw',hair_tex(D+'/hairw.png','#8a7aa0','#e0d4f0','#ffffff',streak=.2));bk=lambda p,t:A(0,0,-.40*(1-t)**2);P.append(h.cap(L_));P+=flows(h,L_,[(19,1.,.95,68),(17,1.04,1.05,86),(13,1.05,1.15,104)],bk,L=.30,w=.0195,grav=.26,d0=lambda az,r_:A(math.sin(az*D2)*.30,.80-.18*r_,-1.0),wave=.008,wf=1.4,boff=.030)
    for i,az in enumerate((26,33,40)):p,d=h.scalp(az,46-3*i);u=nrm(A(.25,.75,-.8));q1=h.scalp(az+10,68)[0];q2=h.scalp(az+70,70)[0];q3=h.scalp(150,52-6*i)[0];q4=h.scalp(158,22-6*i)[0];C=cr([p-d*.003,p+d*.030+A(0,.012,-.006),q1+A(.004,.034,0),q2+A(.004,.036,-.004),q3+A(.006,.010,-.030),q4+A(.010,0,-.030)],22);P+=h.clump(C,.0150,2,mat='hairw')
    for s_ in(1,-1):
        Q=[at(np.array([s_*x]),np.array([yy]),o)[0] for x,yy,o in((.002,.0045,.006),(.012,.0035,.008),(.024,-.001,.008),(.036,-.001,.009),(.043,.009,.011),(.040,.016,.012))];P.append(spike(cr(Q,16),.0042,.0036,'hair',n=16,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.25,.7,1],[.8,1.,.55,.12])))
    Q=at(np.array([0.,0.,0.]),np.array([-.034,-.046,-.052]),.004);P.append(spike(cr([Q[0],Q[1]+A(0,0,.004),Q[2]+A(0,-.014,.006),Q[2]+A(0,-.036,.004)],12),.0085,.0060,'hair',n=12,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.3,1],[.6,1,0])))
    e=at(np.array([-f.ex]),np.array([f.ey]),.0)[0]+A(0,0,.016);n=nrm(A(-.16,0,1));Me=align(n,(0,1,0));q=[ring3(.0262,.0026,'gold',40,w='head')]+spiral(.0225,2.4,.0013,'lens_','head',0,2);xf(q,np.stack([nrm(np.cross(A(0,1,0),n)),A(0,1,0),n],1),e);P+=q;P.append(tube(cr([e+A(-.026,-.004,0),H+A(-.076,.02,.05),H+A(-.086,-.04,.02),H+A(-.070,-.10,.030),T(np.array([-26.]),np.array([sy+.02]),.040)[0]],22),.0013,'gold',raw_=True,k=5,w='head'))
    # ---- đĩa xoắn ốc quay sau lưng
    W='@halo';P.append(lathe([(0,-.006),(.40,-.006),(.41,0),(.40,.006),(0,.006)],'disc',64,w=W,M=rotx(math.pi/2)));P+=spiral(.385,3.2,.0150,'glow',W,.010,2);P+=spiral(.385,3.2,.0150,'glow',W,-.010,2);P.append(ring3(.41,.0130,'gold',72,w=W));P.append(ring3(.455,.0050,'gold',72,w=W))
    for i in range(12):
        a=i/12*2*math.pi;d=A(math.cos(a),math.sin(a),0);P.append(tube(np.array([d*.41,d*.455]),.0045,'gold',n=2,k=5,w=W));P.append(spike([d*.458,d*.490,d*(.56 if i%3==0 else .52)],.016 if i%3==0 else .010,.005,'gold',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.5,1,0])))
        if i%3==0:P+=gem(d*.432+A(0,0,.008),A(0,0,1),d,.013,.016,'gem','gold','drop',w=W)
    ND['halo']=dict(parent='chest',at=[0,cy+.33,-.30],anim='spin',sp=.9)
    # ---- đồng hồ quả quýt treo dây xích
    W='@weapon';P+=chainon(np.array([[0,.05-.052*i,0] for i in range(10)],float),.026,.0036,.016,'gold',w=W);P.append(ball((0,.060,0),.012,'gold',W,14));P+=watch(W,(0,-.535,0),1.15);ND['weapon']=wnode('R',False,anim='pend',am=.34);return P,M,ND
