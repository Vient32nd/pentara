from sculpt import *
SEX='F';LIGHT=('#f4f0ff','#7aff4a','#c86aff');META=dict(c1='#8aff4a',c2='#c86aff',hh=2.02);BODY=dict(uni=1.0)
def gowntex(out,c1='#16101e',c2='#10301c',ln='#5ab04a',N=1024):
    """lụa đen loang xanh độc, dây gai và hoa kế chìm"""
    r=np.random.default_rng(4);y=np.linspace(0,1,N)[:,None,None];im=hexf(c1)*(1-y**1.7)+hexf(c2)*y**1.7;im=np.repeat(im,N,1).astype(np.float32);n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),30);im*=(1+.16*n/n.std())[...,None];G=np.zeros((N,N),np.uint8)
    for i in range(9):
        x0=(i+.5)/9*N;C=cr([(x0,N*1.02,0),(x0+40*math.sin(i*2),N*.80,0),(x0-36*math.cos(i),N*.58,0),(x0+24*math.sin(i*3),N*.36,0),(x0,N*.16,0)],60)[:,:2]
        cv2.polylines(G,[np.round(C*8).astype(np.int32)],False,200,3,cv2.LINE_AA,3)
        for j in range(4,58,5):
            d=C[j+1]-C[j];d/=np.linalg.norm(d);m=np.array([-d[1],d[0]])*(1 if j%2 else -1);p=C[j];cv2.line(G,tuple(np.round(p).astype(int).tolist()),tuple(np.round(p+m*15+d*6).astype(int).tolist()),210,3,cv2.LINE_AA)
        p=C[-1]
        for k in range(9):a=-math.pi/2+(k-4)*.24;cv2.line(G,tuple(np.round(p).astype(int).tolist()),tuple(np.round(p+np.array([math.cos(a),math.sin(a)])*30).astype(int).tolist()),255,3,cv2.LINE_AA)
        cv2.circle(G,tuple(np.round(p).astype(int).tolist()),9,255,-1,cv2.LINE_AA)
    k=(G/255.*.62)[...,None];im=im*(1-k)+hexf(ln)*k;cv2.imwrite(out,(np.clip(im,0,1)[::-1,:,::-1]*255).astype(np.uint8));return out
def thistle(c,d,s,w=None):
    """hoa kế: đài gai tròn, chùm tơ tím"""
    M=align(nrm(np.asarray(d,float)));c=np.asarray(c,float);P=[lathe([(0,-.5*s),(.34*s,-.36*s),(.46*s,0),(.38*s,.28*s),(.26*s,.40*s)],'thg',16,o=c,M=M,w=w)]
    for i in range(26):
        t=(i+.5)/26;y=-.36+.66*t;a=i*2.4;r=.46*math.sqrt(max(.05,1-(y/.62)**2));q=M@A(math.cos(a)*r,y,math.sin(a)*r)*s;o=M@nrm(A(math.cos(a),.75,math.sin(a)));P.append(spike([c+q,c+q+o*.13*s,c+q+o*.26*s],.050*s,.030*s,'thg',n=5,ref=M@A(-math.sin(a),0,math.cos(a)),w=w,prof=lambda t:1-t))
    for i in range(30):
        k=(i%3)/2;a=i*2.4;o=M@nrm(A(math.cos(a)*(.18+.50*k),1,math.sin(a)*(.18+.50*k)));q=c+M@A(math.cos(a)*.16*k,.30,math.sin(a)*.16*k)*s;L=(.86-.18*k)*s;P.append(spike([q,q+o*L*.5,q+o*L],.050*s,.024*s,'thp',n=6,ref=M@A(-math.sin(a),0,math.cos(a)),w=w,prof=lambda t:np.interp(t,[0,.6,1],[.5,1,0])))
    return P
def build(b,D):
    f=Face(b,ear=.020,eyeh=.88,browang=.42,tilt=.0060,low=1.07,smile=.34);SK='#f0dcd4';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#6aff3a',iris2='#eaffb0',brow='#7a2a14',line='#140a18',emit=1.6,pupil='slit',lips='#5a1040',shad=.9,shadow='#3a5a2a',blush=.10,contour=.55,lipk=.9)
    mats(M,b,D,SK,main='#2a2036',mainm=.92,mainr=.26,coat=.6,gold='#d8b05a',goldr=.20,suit='#120c18',cloth='#1a1224',lining='#4a8a2a',cape='#181020',gem='#6aff3a',glow='#9aff5a',boot='#120c16',glove='#141018',leather='#2a1a24',thg=dict(c='#5a7a4a',rough=.55,sheen=.2),thp=dict(c='#b04aff',rough=.40,emit=.45,ec='#9a2aff',sheen=.4),lace=dict(c='#241a30',rough=.6,sheen=.4),wood=dict(c='#3a2418',rough=.62,bump=.5,bscale=60),straw=dict(c='#a8843a',rough=.7),hat=dict(c='#171020',rough=.55,sheen=.45),glass=dict(c='#4aff5a',rough=.05,emit=1.4,ec='#4aff2a',coat=1),bone=dict(c='#e0d8c4',rough=.45,coat=.2),eyeg=dict(c='#d0ff9a',rough=.3,emit=3.4,ec='#6aff2a'),tooth=dict(c='#f0e8d8',rough=.35,coat=.3))
    M['gown']=pmat('gown','#ffffff',0,.40,tex=gowntex(D+'/gown.png'),sheen=.45)
    P.append(nothigh(under(b,glove=True,extra=lambda y,x,z,k:'bodyskin' if (y>cy+.012 and k in('chest','neck','shL','shR')) or (x>.120 and k[:2]=='sh') else None),b,.05,.05))
    # ---- áo nịt ren, cổ trễ, choker, hoa kế cài ngực
    q,yb,U=bodice(b,'gown','gold',mid='lace',top=.050,vneck=.034,gemm='gem');P+=q;P+=neckguard(b,'lace','gold',h=.026,off=.004,fl=.003,gemm='gem')
    p=T(np.array([26.]),np.array([U+.014]),.018)[0];P+=thistle(p,nrm(A(.6,.7,.7)),.036,'chest');p=T(np.array([38.]),np.array([U+.034]),.014)[0];P+=thistle(p,nrm(A(.9,.6,.5)),.026,'chest')
    # ---- tay áo loe trễ vai, găng
    for S in 'LR':
        k=1 if S=='L' else -1;P+=bagsleeve(b,S,t0=.36,L=.155,cut=1.0,D=.32,wd=.062,mat='gown',lin='lining',seed=2+(S=='L'),pw=1.7,r0=.012)[0];P+=cuffs(b,S,'ua',((.30,.04),),'lace','gold',.010,gemm='gem');P+=arm(b,S,claw=.030,spk=0,mat='lace',gemm='gem',flare=.004,rere=False,elbow=False);P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=0,heel=.070,point=1.1,flare=.006,gemm='gem')
    # ---- váy xẻ, nhiều lớp rách mép
    y=hy+.052;P+=belt(b,'leather','gold',gemm='gem',h=.036,y=y,off=.014,size=(.026,.030),shape='drop')
    for a0,a1,y1,o,sd in((112,248,.05,.014,6),(-170,-58,.06,.016,3),(64,172,.10,.018,4)):P+=tatter(b,a0,a1,y,y1,mat='gown',lin='lining',trim='gold',seed=sd,off=o,flare=.44,nu=40,nf=3,full=1.5,wid=1.2,amp=.020,tip=.12,back=.16 if a0>100 else 0)
    P+=tatter(b,-62,20,y+.002,.20,mat='gown',lin='lining',trim='gold',seed=11,off=.022,flare=.26,nu=30,nf=2,full=1.4,wid=1.10,amp=.016,tip=.16);P+=tatter(b,-30,64,y+.004,.52,mat='lace',lin='lining',trim='gold',seed=12,off=.028,flare=.20,nu=26,nf=2,full=1.35,wid=1.05,amp=.014,tip=.18)
    # lọ độc dược và đầu lâu nhỏ lủng lẳng ở hông
    for a_,L,m_ in((-46,.10,'glass'),(-62,.15,'gem'),(-78,.08,'glass')):
        p=T(np.array([a_*1.]),np.array([y-.012]),.030)[0];n=nrm(p*[1,0,1]);e=p-A(0,L,0)+n*.030;P.append(tube(np.array([p,(p+e)/2+n*.010,e+A(0,.045,0)]),.0022,'gold',n=6,k=5,w='hips'));P.append(lathe([(0,-.030),(.018,-.026),(.022,-.006),(.016,.012),(.0085,.020),(.0085,.036),(.0110,.040),(0,.042)],m_,18,o=e,w='hips'));P.append(lathe([(.0085,.036),(.0085,.050),(0,.051)],'wood',12,o=e,w='hips'))
    p=T(np.array([52.]),np.array([y-.030]),.050)[0];P+=skull(p,.40,'bone','eyeg','hips',tooth='tooth',res=.0052)
    # ---- áo choàng lông quạ ngắn, cổ áo dựng
    m,_=mantle(b,L=.15,n=9,tip=.07,mat='cape',lin='lining',off=.028,flare=.05,a0=62,tw=.005,y0=sy+.030);P+=m;P+=collar(b,h=.150,a0=74,fl=.075,mat='cape',lin='lining',y=sy+.040,off=.032,pt=.07,back=.03,tw=.007);cp,_=cape(b,a0=112,y0=sy-.02,y1=.10,tip=.14,n=7,flare=.30,nf=5,amp=.020,shape='bat',off=.045);P+=cp
    # ---- tóc đỏ đồng gợn sóng
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#3a0c08','#b03a18','#ffb060',streak=.28));bk=lambda p,t:A(0,0,-.16*(1-t)**2);h.obstacle([q for q in P if q.name in('cup',)]);P.append(h.cap(L_));HH=flows(h,L_,[(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],bk,L=.72,w=.0195,grav=.42,d0=lambda az,r:A(math.sin(az*D2)*.85,.55-.3*r,-.45),wave=.026,wf=2.0,boff=.030);P+=HH
    for s_ in(1,-1):
        for j,(x0,L,w) in enumerate(((.044,.50,.0165),(.056,.58,.0180),(.066,.62,.0185))):
            p=H+A(s_*x0,.094-.012*j,.074-.016*j);C=cr([p,H+A(s_*(.082+.006*j),.02,.074-.010*j),H+A(s_*(.094+.010*j),-.10,.070-.006*j),H+A(s_*(.104+.012*j+.016*math.sin(j)),-.10-L*.35,.094),H+A(s_*(.092+.020*j),-.10-L*.70,.108),H+A(s_*(.112+.014*j),-.10-L,.092)],26);P+=h.clump(C,w,2)
    # ---- mũ phù thủy: vành rộng lượn, chóp cong gãy
    hc=H+A(0,.106,-.010);Mh=rotx(-.10)@rotz(-.09);HP=[]
    def brim(u,v):a=u*2*math.pi;R=.092+.205*v*(1+.10*np.cos(a*2+.6));yy=.018*np.sin(a*3+.8)*v**1.4-.046*v**2*(abs(np.sin(a)))**1.5+.030*v**2*np.maximum(0,-np.cos(a))-.012*v**2*np.maximum(0,np.cos(a));return np.stack([np.sin(a)*R,yy,np.cos(a)*R*1.06],-1)
    HP.append(plate(brim,'hat','gold',tw=.0070,ht=.0020,th=.0040,gap=.004,gd=.0008,nu=84,nv=12,sides='b',out=A(0,1,0),back=True,backmat='lining',w='head',name='brim'))
    Cc=cr([(0,-.010,0),(0,.075,-.004),(.004,.150,-.016),(.018,.225,-.050),(.050,.285,-.105),(.105,.310,-.165),(.160,.285,-.205)],40);t_=np.linspace(0,1,40);HP.append(tube(Cc,1.,'hat',raw_=True,k=30,taper=lambda t:np.interp(t,[0,.06,.25,.5,.75,1],[.0985,.0960,.0760,.0480,.0260,.0030])*(1+.035*np.sin(t*46)*smooth(.15,.4,t)),w='head'))
    HP.append(lathe([(.0985,.004),(.1030,.008),(.1010,.034),(.0955,.038)],'leather',46,w='head',sc=(1,1.03)));HP.append(ring3(.1015,.0032,'gold',48,w='head',o=(0,.006,0)));HP.append(ring3(.0965,.0030,'gold',48,w='head',o=(0,.037,0)))
    HP+=gem(A(0,.021,.104),A(0,.1,1),A(0,1,0),.0140,.0155,'gem','gold','oval',w='head');e=Cc[-1];HP.append(tube(cr([e,e+A(.018,-.030,-.004),e+A(.022,-.070,0)],8),.0016,'gold',raw_=True,k=5,w='head'));HP.append(star(.0165,.0072,5,.006,'gold',w='head',o=e+A(.022,-.084,0)))
    for (x,y_,z,dd,s_) in((.074,.040,.076,(.7,.7,.7),.044),(.094,.046,.044,(1.,.6,.25),.036),(.050,.050,.096,(.3,.9,.8),.030)):HP+=thistle(A(x,y_,z),A(*dd),s_,'head')
    P+=xf(HP,Mh,hc)
    # ---- chổi gỗ xoắn: đầu chạc giữ pha lê, đuôi rơm
    W='@weapon';C=cr([(0,-.60,0),(.006,-.30,.004),(0,0,0),(-.004,.30,.004),(.006,.62,-.004),(0,.90,0)],40);P.append(tube(C,.0135,'wood',raw_=True,k=9,taper=lambda t:1+.16*np.sin(t*34)+.10*np.sin(t*71),w=W));P+=grip(.26,.0165,'leather','gold',pommel=None)
    for i in range(4):
        a=i/4*2*math.pi+.4;d=A(math.cos(a),0,math.sin(a));P.append(tube(cr([A(0,.86,0),A(0,.93,0)+d*.030,A(0,1.02,0)+d*.048,A(0,1.10,0)+d*.030,A(0,1.15,0)+d*.004],14),.0085,'wood',raw_=True,k=7,taper=lambda t:1-.62*t,w=W))
    P.append(spike([[0,.94,0],[0,1.02,0],[0,1.11,0]],.026,.026,'gem',edge='gem',n=8,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.45,1],[.3,1,0])));P.append(spike([[0,.94,0],[0,1.02,0],[0,1.11,0]],.026,.026,'gem',edge='gem',n=8,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.45,1],[.3,1,0])))
    P+=thistle(A(.024,.86,.012),A(.8,.3,.5),.040,W);r=np.random.default_rng(3)
    for i in range(64):
        a=i*2.4;k=math.sqrt((i+.5)/64);d=A(math.cos(a),0,math.sin(a));L=.36*r.uniform(.85,1.1);P.append(spike(cr([A(0,-.55,0)+d*.012*k,A(0,-.64,0)+d*.052*k,A(0,-.64-L*.45,0)+d*.080*k,A(0,-.64-L,0)+d*(.062+.03*r.random())*k],10),.0068,.0040,'straw',n=10,ref=d,w=W,prof=lambda t:np.interp(t,[0,.3,.85,1],[.7,1,.7,0])))
    for yy,rr in((-.575,.030),(-.600,.040),(-.625,.047)):P.append(ring3(rr,.0060,'gold' if yy!=-.600 else 'leather',26,w=W,o=(0,yy,0)))
    ND['weapon']=wnode('R',True);return P,M,ND
