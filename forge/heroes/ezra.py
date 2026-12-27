from more import *
from PIL import Image,ImageDraw,ImageFont
SEX='M';LIGHT=('#fff2e0','#ff9a6a','#ffd08a');META=dict(c1='#ff9a4a',c2='#ffd9e4');BODY=dict(uni=1.05,shoulder=1.32,armT=1.24,chestx=1.16,curlR=30,curlL=30)
def kasaya(out,N=1024,base='#a8361a',line='#f0c060',alt='#8a2614'):
    """cà sa: ô ruộng xếp gạch, viền chỉ vàng, hoa sen chìm"""
    r=np.random.default_rng(2);im=np.ones((N,N,3),np.float32)*hexf(base);n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),30);im*=(1+.09*n/n.std())[...,None];G=np.zeros((N,N),np.uint8);w,h=N//5,N//4
    for c in range(6):
        o=(c%2)*h//2
        for q in range(-1,5):
            x,y=c*w,q*h+o
            if (c+q)%2:cv2.rectangle(im,(x,y),(x+w,y+h),tuple(float(v) for v in hexf(alt)),-1)
            cv2.rectangle(G,(x,y),(x+w,y+h),255,7,cv2.LINE_AA);cv2.rectangle(G,(x+14,y+14),(x+w-14,y+h-14),120,2,cv2.LINE_AA)
            for k in range(8):a=k*math.pi/4;p=(int(x+w/2+math.cos(a)*30),int(y+h/2+math.sin(a)*30));cv2.ellipse(G,p,(24,10),math.degrees(a),0,360,95,2,cv2.LINE_AA)
    k=(G/255.)[...,None];im=im*(1-k)+hexf(line)*k;cv2.imwrite(out,(np.clip(im,0,1)[::-1,:,::-1]*255).astype(np.uint8));return out
def petaltex(out,c0,c1,c2,N=256):
    """cánh sen: gốc kem, thân hồng, ngọn đậm, gân mảnh chụm về ngọn"""
    v=np.linspace(0,1,N)[:,None,None];im=hexf(c0)*(1-smooth(.05,.50,v))+hexf(c1)*smooth(.05,.50,v);im=im*(1-smooth(.55,1.,v))+hexf(c2)*smooth(.55,1.,v);im=np.repeat(im,N,1).astype(np.float32);x=np.linspace(-1,1,N)[None,:]
    g=np.exp(-((np.mod(x*7*(1+.25*np.linspace(0,1,N)[:,None]),1)-.5)/.10)**2)*.16*(1-abs(x))**.5;im*=(1-g)[...,None];im*=(1-.22*np.clip((abs(x)-.62)/.38,0,1)**1.5)[...,None];mid=np.exp(-(x/.030)**2)*.28;im=im+(1-im)*mid[...,None];cv2.imwrite(out,(np.clip(im,0,1)[::-1,:,::-1]*255).astype(np.uint8));return out
def lotusring(W,o,R,n,L,wd,tilt,mat='lotus',seed=0,M=None,up=A(0,1,0)):
    """một vòng cánh sen: R bán kính gốc, tilt 0 dựng đứng .. 1.57 nằm ngang"""
    P=[]
    for i in range(n):
        a=i/n*2*math.pi+seed;d=A(math.sin(a),0,math.cos(a));s=A(math.cos(a),0,-math.sin(a));ax=lambda t:(up*math.cos(t)+d*math.sin(t))
        def fn(u,v,d=d,s=s):
            x=(u*2-1);w=wd*np.sin(np.clip(v*.90+.07,0,1)*math.pi)**.62*(1-.26*v)*(1-v**7*.98);t0=tilt*(.55+.45*v)-.35*v**3;p=d*R+ (up*np.cos(tilt*.8)[...,None] if 0 else 0)
            c=np.cumsum(0*v)*0;y=L*(np.sin(v*1.35)/np.sin(1.35))*math.cos(tilt);r_=L*v*math.sin(tilt)+L*.10*np.sin(v*math.pi)-L*.12*v**4*math.cos(tilt);cup=-.34*(x**2)*w*1.1
            return d*(R+r_+cup*math.cos(tilt))[...,None]+up*(y-cup*math.sin(tilt))[...,None]+s*(x*w)[...,None]
        P.append(plate(fn,mat,'trimc',tw=.0028,ht=.0008,th=.0022,nu=9,nv=11,sides='tlr' if 0 else 'blr',out=up*math.sin(tilt)-d*math.cos(tilt)*.9+up*.2,back=True,backmat=mat,w=W,name='petal',tone=lambda u,v:.62+.44*v))
    return [q for q in xf(P,M,o)]
def build(b,D):
    f=Face(b,eyeh=.66,browang=.46,low=1.12,tilt=.004,jaw=.0030,smile=.12,browth=1.8);SK='#e4b48c';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    def urna(col,x,y,z,ax,fr,mix,mul):k=smooth(1.1,.9,np.hypot(x/.0046,(y-.098)/.0056))*(z>0);return col*(1-k[...,None])+np.array([.72,.06,.05])*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#c87a2a',iris2='#ffd890',brow='#2a1a12',line='#1c100a',emit=.5,lips='#a8604a',blush=.10,contour=.26,shad=.15,shadow='#8a5a3a',fn=urna)
    mats(M,b,D,SK,main='#c8872a',mainm=.95,mainr=.26,coat=.4,gold='#ffcf6a',goldr=.18,suit='#c89a5a',cloth='#e0a040',lining='#7a2010',cape='#a8361a',gem='#ff8ab0',glow='#ffd8a0',boot='#6a3a1c',glove=SK,leather='#5a3018',scalp=dict(c='#c79c7c',rough=.42),bead=dict(c='#5a2412',metal=.05,rough=.20,coat=.9),white=dict(c='#f2e8d8',rough=.6,sheen=.2),lotus=dict(c='#ffb4cc',rough=.32,sheen=.4,emit=.10,ec='#ff7aa8'),lotus2=dict(c='#fff0e0',rough=.30,sheen=.4,emit=.10,ec='#ffc89a'),trimc=dict(c='#ffd98a',metal=.6,rough=.35),ink=dict(c='#1a100c',rough=.6))
    M['gown']=pmat('gown','#ffffff',0,.55,tex=kasaya(D+'/gown.png'),sheen=.3)
    M['lotus']=pmat('lotus','#ffffff',0,.34,tex=petaltex(D+'/lotus.png','#fff2e6','#ff9cbe','#f0407c'),sheen=.4);M['lotus2']=pmat('lotus2','#ffffff',0,.32,tex=petaltex(D+'/lotus2.png','#fffaf0','#ffe6d4','#ff9cb8'),sheen=.4)
    h=Hair(b,f);c_=h.cap(lambda a:LINE['short'](a),off=.0016,mat='scalp');c_.tone=np.ones(len(c_.v));P.append(c_)
    for x in(-.022,.022):
        for q in range(3):p,d=h.scalp(math.degrees(math.atan2(x,.09)),58+q*13);P.append(lathe([(0,.0012),(.0046,.0010),(.0052,0)],'ink',12,o=p+d*.0014,M=align(d),w='head'))
    P.append(muscles(nothigh(under(b,glove=False,extra=lambda y,x,z,k:'bodyskin' if y>hy-.02 or k[:2] in('ha','el') else 'suit'),b,.05,.05),b,1.0,2));hb=hy+.012;tw_=lambda v:_tw(v,b)
    # ---- áo lót vàng nghệ và cà sa vắt vai trái
    q,_=togapatch(b,[(120,sy-.040),(96,sy-.034),(66,sy+.022),(38,sy+.050),(16,cy+.070),(-12,cy+.000),(-42,wy+.070),(-78,wy+.020),(-114,wy)],[(120,hb),(80,hb),(40,hb),(0,hb),(-40,hb),(-80,hb),(-114,hb)],(48,sy+.07),off=.011,n=15,amp=.008,seed=5,mat='cloth',lin='lining',w=tw_);P+=q
    q,_=togapatch(b,[(120,sy-.038),(96,sy-.030),(66,sy+.026),(40,sy+.054),(20,cy+.050),(-6,cy-.045),(-36,wy+.030),(-74,wy-.012),(-114,wy-.030)],[(120,hb),(80,hb),(40,hb),(0,hb),(-40,hb),(-80,hb),(-114,hb)],(48,sy+.07),off=.022,n=17,amp=.013,seed=1,mat='gown',lin='lining',w=tw_,tw=.008);P+=q
    q,_=togapatch(b,[(116,sy-.038),(132,sy-.004),(154,sy+.048),(186,cy+.055),(216,cy-.030),(250,wy-.026)],[(116,hb),(145,hb),(180,hb),(215,hb),(250,hb)],(146,sy+.07),off=.022,n=17,amp=.012,seed=4,mat='gown',lin='lining',w=tw_,tw=.008);P+=q
    def strap(u,v):a=T(lerp(22.,70.,u),sy+.050-.016*u,.026);c=T(lerp(164.,112.,u),sy+.048-.020*u,.026);k=(.080-.006*u)*np.sin(v*math.pi)**.7;q=a+(c-a)*v[...,None];q=q.copy();q[...,1]+=k+.0045*np.sin(u*26);q[...,0]+=.010*np.sin(v*math.pi)*u;return q
    P.append(plate(strap,'gown','gold',tw=.006,ht=.0014,th=.0026,gap=.003,gd=.0006,nu=22,nv=14,sides='lr',out=A(0,1,0),back=True,backmat='lining',w=lambda v:_sw(v,b),name='strap'))
    c=T(np.array([42.]),np.array([sy+.036]),.044)[0];n=nrm(A(.4,.2,1));P.append(ring3(.036,.0060,'gold',34,w='chest',o=c,M=align(n)@rotx(math.pi/2)))
    # ---- tay áo trái dài, tay phải trần quấn băng, chuỗi hạt cổ tay
    P+=bagsleeve(b,'L',t0=-.02,L=.24,D=.30,wd=.060,mat='cloth',lin='lining',seed=2,pw=1.6,r0=.014)[0]
    for S in 'LR':
        F_=b.limbs['fa'+S]
        for i in range(7 if S=='R' else 0):t=.30+.085*i;C=F_.ring(t,.0045,wob=lambda a,i=i:.030*np.sin(a*D2+i*2.6));P.append(tube(np.vstack([C,C[:1]]),.0088,'white',raw_=True,k=6,flat=.45,w={'el'+S:1.}))
        a=np.linspace(0,2*math.pi,15)[:-1];o=F_(np.array([0.,180.]),np.array([.97,.97]),0).mean(0);q=align(F_.x);P+=[ball(o+q@A(math.cos(x)*.040,0,math.sin(x)*.040),.0098,'bead' if i%7 else 'gold',{'el'+S:1.},12) for i,x in enumerate(a)]
        P+=leg(b,S,mat='cloth',knee=False,thigh=False,kspike=0,heel=.010,point=.35,flare=.004,fil=False,gemm=None);Fs=b.limbs['sn'+S]
        for i in range(8):t=.18+.090*i;C=Fs.ring(t,.012,wob=lambda a,i=i:.028*np.sin(a*D2+i*2.2));P.append(tube(np.vstack([C,C[:1]]),.0100,'white',raw_=True,k=6,flat=.45,w={'kn'+S:1.}))
    # ---- tràng hạt lớn: 27 hạt gỗ, hạt chủ vàng, tua đỏ
    P+=beads(b,33,.0215,170,sy+.064,.205,5,.050,every=11,big=1);p=T(np.array([0.]),np.array([sy+.064-.205]),.050)[0];P.append(spike([p-A(0,.02,0),p-A(0,.10,-.004),p-A(0,.20,0)],.014,.012,'cape',n=10,ref=A(0,0,1),w='chest',prof=lambda t:np.interp(t,[0,.12,.9,1],[.4,1,.9,.6]),sway=.15))
    # ---- khăn thắt lưng, quần và vạt áo
    y=hy+.034;P+=belt(b,'cape','gold',gemm=None,h=.070,y=y,off=.030);P+=belt(b,'bead','gold',gemm='gem',h=.018,y=y,off=.038,size=(.020,.020),shape='oval')
    P+=panel(b,112,248,y-.018,.20,wid=1.10,tip=.06,flare=.14,back=.08,nf=3,amp=.016,seed=6,off=.020,nu=38,mat='gown',lin='lining',tw=.008,shape='round',full=1.46,lam=.088)
    P+=panel(b,-54,54,y-.018,.30,wid=1.04,tip=.08,flare=.09,nf=2.4,amp=.014,seed=3,off=.020,nu=34,mat='cloth',lin='lining',tw=.007,shape='round',full=1.44,lam=.088)
    for s_ in(1,-1):P+=panel(b,min(s_*44,s_*120),max(s_*44,s_*120),y-.016,.24,wid=1.06,tip=.06,flare=.13,nf=2.2,amp=.014,seed=8+s_,off=.026,nu=28,mat='gown' if s_>0 else 'cloth',lin='lining',tw=.007,shape='slant',side=s_,full=1.42,lam=.088)
    P+=panel(b,128,176,sy+.036,.46,wid=1.2,tip=.16,flare=.12,back=.14,nf=2,amp=.016,seed=12,off=.036,nu=24,mat='gown',lin='lining',shape='slant',side=1,w=lambda v:_bk(v,Lv),full=1.4,lam=.085)
    # ---- đài sen dưới chân và vầng sen sau lưng
    W='@seat';P+=lotusring(W,(0,-.010,0),.115,12,.25,.082,1.18,'lotus');P+=lotusring(W,(0,.002,0),.100,11,.21,.076,.92,'lotus2',.26);P+=lotusring(W,(0,.012,0),.085,10,.15,.066,.70,'lotus',.1);P.append(lathe([(0,.018),(.090,.016),(.112,.0),(.095,-.030),(0,-.040)],'gold',36,w=W));ND['seat']=dict(parent='root',at=[0,.0,0],anim='seat')
    W='@halo';Mz=rotx(math.pi/2);P+=lotusring(W,(0,0,-.02),.255,16,.20,.058,1.44,'lotus',M=Mz);P+=lotusring(W,(0,0,.0),.235,16,.145,.050,1.34,'lotus2',.196,M=Mz);P.append(ring3(.262,.0085,'gold',72,w=W));P.append(ring3(.225,.0050,'gold',64,w=W))
    for i in range(12):a=i/12*2*math.pi;d=A(math.cos(a),math.sin(a),0);P+=gem(d*.244+A(0,0,.004),A(0,0,1),d,.0075,.011,'gem' if i%2 else 'gold','gold','oval',w=W)
    ND['halo']=dict(parent='chest',at=[0,cy+.24,-.20],rot=[-.08,0,0],anim='spin',sp=.14);return P,M,ND
def _sw(v,b):
    W=np.zeros((len(v),len(JN)));k=smooth(b.j['shL'][0]-.07,b.j['shL'][0]+.03,v[:,0])*.45;W[:,JN.index('chest')]=1-k;W[:,JN.index('shL')]=k;return W
def _bk(v,Lv):
    W=np.zeros((len(v),len(JN)));k=smooth(Lv['sh'],Lv['waist'],v[:,1]);W[:,JN.index('chest')]=1-k;W[:,JN.index('spine')]=k*.6;W[:,0]=k*.4;return W
def _tw(v,b):
    W=b.near(v);j=[JN.index(q+S) for q in('sh','el','ha') for S in 'LR'];a=W[:,j].sum(1);W[:,j]*=.22;W[:,JN.index('chest')]+=a*.78;return W
