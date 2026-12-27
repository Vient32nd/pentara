from more import *
from PIL import Image,ImageDraw,ImageFont
SEX='M';LIGHT=('#f4f6ff','#8fd0ff','#ff4a4a');META=dict(c1='#e8f2ff',c2='#ff3a3a');BODY=dict(uni=1.075,shoulder=1.30,armT=1.12,chestx=1.12,curlR=50,curlL=26)
FNT='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
def rgb(h):return tuple(int(x*255) for x in hexf(h))
def inkroll(im,seed=1,k=3.2,cut=.5):
    """làm mép chữ sần như nét cọ"""
    a=np.asarray(im,np.float32)/255;r=np.random.default_rng(seed);n=cv2.GaussianBlur(r.normal(size=a.shape).astype(np.float32),(0,0),3.);n/=n.std();n2=cv2.GaussianBlur(r.normal(size=a.shape).astype(np.float32),(0,0),1.1);n2/=n2.std();b=cv2.GaussianBlur(a,(0,0),k);return np.clip((b+n*.050-cut)*7+.5,0,1)*np.clip(1.05-.14*np.maximum(0,n2),0,1)
def hattex(out,txt,fg,bg,edge,N=(256,1024)):
    W,Hh=N;im=np.ones((Hh,W,3),np.float32)*hexf(bg);L=Image.new('L',(W,Hh),0);d=ImageDraw.Draw(L);n=len(txt);s=int(W*.80);f=ImageFont.truetype(FNT,s,index=3)
    for i,c in enumerate(txt):d.text((W/2,Hh*(.085+.83*(i+.5)/n)),c,fill=255,font=f,anchor='mm',stroke_width=4,stroke_fill=255)
    k=inkroll(L)[...,None];im=im*(1-k)+hexf(fg)*k;Y,X=np.mgrid[0:Hh,0:W]
    for w,o in((7,14),(3,26)):m=((X>o)&(X<W-o)&(Y>o)&(Y<Hh-o))&~((X>o+w)&(X<W-o-w)&(Y>o+w)&(Y<Hh-o-w));im[m]=hexf(edge)
    cv2.imwrite(out,(im[::-1,:,::-1]*255).astype(np.uint8));return out
def talitex(out,paper='#e8c66a',ink='#b01018',N=(192,512)):
    """bùa giấy vàng, chữ đỏ"""
    W,Hh=N;r=np.random.default_rng(3);im=np.ones((Hh,W,3),np.float32)*hexf(paper);n=cv2.GaussianBlur(r.normal(size=(Hh,W)).astype(np.float32),(0,0),9);im*=(1+.10*n/n.std()*.5)[...,None];L=Image.new('L',(W,Hh),0);d=ImageDraw.Draw(L);f=ImageFont.truetype(FNT,104,index=3);d.text((W/2,74),'敕',fill=255,font=f,anchor='mm');d.text((W/2,182),'令',fill=255,font=f,anchor='mm')
    for i in range(5):
        y=258+i*34;d.line([(W/2+(-1)**i*52,y),(W/2-(-1)**i*52,y+17),(W/2+(-1)**i*46,y+34)],fill=255,width=11,joint='curve')
    d.ellipse((W/2-30,436,W/2+30,492),outline=255,width=11);d.line([(W/2,250),(W/2,470)],fill=255,width=9);d.rectangle((9,9,W-10,Hh-10),outline=255,width=6);k=inkroll(L,2,1.6)[...,None];im=im*(1-k)+hexf(ink)*k;cv2.imwrite(out,(np.clip(im,0,1)[::-1,:,::-1]*255).astype(np.uint8));return out
def robetex(out,base,hem,line,N=1024,seed=2,scr=None):
    """vải áo: thân phẳng, chân áo loang mực, vân mây uốn"""
    r=np.random.default_rng(seed);im=np.ones((N,N,3),np.float32)*hexf(base);Y,X=np.mgrid[0:N,0:N]/N;n=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),42);n/=n.std();n2=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),9);n2/=n2.std();k=smooth(.52,1.02,Y+.055*n+.012*n2)[...,None];im=im*(1-k)+hexf(hem)*k;L=np.zeros((N,N),np.uint8)
    def cloud(cx,cy,s,fl):
        for q,(dx,dy,q_) in enumerate(((0,0,1.),(-1.05,.28,.72),(1.0,.30,.66))):
            t=np.linspace(0,1,60);a=(math.pi*.5+t*5.4)*fl;R=s*q_*(1-.78*t);P=np.stack([cx+dx*s*fl+np.cos(a)*R,cy+dy*s-np.sin(a)*R*np.sign(1)],1);cv2.polylines(L,[np.round(P*8).astype(np.int32)],False,255,max(2,int(s*.085)),cv2.LINE_AA,3)
        P=np.array([[cx-1.9*s*fl,cy+.92*s],[cx-.6*s*fl,cy+1.05*s],[cx+.8*s*fl,cy+.98*s],[cx+2.7*s*fl,cy+.72*s]]);cv2.polylines(L,[np.round(cr(np.c_[P,P[:,:1]*0],24)[:,:2]*8).astype(np.int32)],False,255,max(2,int(s*.085)),cv2.LINE_AA,3)
    for x,y,s,f_ in((190,840,62,1),(520,905,74,-1),(860,830,58,1),(350,700,40,-1),(700,690,44,1)):cloud(x,y,s,f_)
    if scr:
        I=Image.new('L',(N,N),0);d=ImageDraw.Draw(I);f=ImageFont.truetype(FNT,46,index=3)
        for c in range(12):
            for q in range(11):d.text((44+c*85,34+q*54),scr[(c*5+q*3)%len(scr)],fill=255,font=f,anchor='mm')
        g=(np.asarray(I,np.float32)/255*.085*(1-smooth(.35,.62,Y)))[...,None];im=im*(1-g)+hexf(line)*g
    k=(L/255.*.85)[...,None];im=im*(1-k)+hexf(line)*k;cv2.imwrite(out,(np.clip(im,0,1)[::-1,:,::-1]*255).astype(np.uint8));return out
def lapel(b,pts,wd,off,mat,trim='gold',w='body',th=.0040,name='lapel'):
    """nẹp cổ chạy dọc theo đường (góc, cao)"""
    T=b.torso;C=Curve(np.array([(a,y,0) for a,y in pts],float))
    def g(u,v):
        q=C(u);q2=C(np.clip(u+.01,0,1));q1=C(np.clip(u-.01,0,1));dx=(q2[...,0]-q1[...,0])*D2*.15;dy=q2[...,1]-q1[...,1];l=np.maximum(np.hypot(dx,dy),1e-6);nx,ny=-dy/l,dx/l;s=(v-.5)*wd;return T(q[...,0]+nx*s/(D2*.15),q[...,1]+ny*s,off+.003*np.sin(v*math.pi))
    return [plate(g,mat,TRC.get(trim,trim),tw=.0045,ht=.0014,th=th,gap=.002,gd=.0006,nu=34,nv=4,sides='tb',out='y',back=True,backmat=mat,w=w,name=name)]
def strip(p,d,n,L,wd,mat,trim='gold',w=None,wave=.012,ph=0,sw=.9,tw=0.,nv=12,droop=0,name='rib',uvs=(1,1),taper=0.):
    """dải vải hoặc giấy buông: p gốc, d hướng rủ, n hướng mặt"""
    p=np.asarray(p,float);d=nrm(np.asarray(d,float));n=np.asarray(n,float);n=nrm(n-(n@d)*d);s=np.cross(d,n)
    def g(u,v):return p+d*(L*v)[...,None]+s*((u-.5)*wd*(1-taper*v))[...,None]+n*(wave*np.sin(v*7+ph)*v+.004*np.sin(u*math.pi))[...,None]+A(0,-1,0)*(droop*v**2)[...,None]
    return plate(g,mat,TRC.get(trim,trim) if tw else mat,tw=tw,ht=.0008,th=.0014,nu=4,nv=nv,out=n,back=True,backmat=mat,w=w,name=name,wall=False,sway=lambda u,v:np.clip(v,0,1)**1.2*sw,uvs=uvs)
def coin(c,n,up,r,mat='gold',w=None):
    """đồng tiền lỗ vuông"""
    M=align(n);o=np.asarray(c,float);P=[ring3(r,r*.16,mat,26,flat=.8,w=w,o=o,M=M@rotx(math.pi/2))];u=np.asarray(up,float);nn=nrm(np.asarray(n,float));u=nrm(u-(u@nn)*nn);s=np.cross(u,nn);h=r*.36;Q=[o+(s*a+u*b_)*h for a,b_ in((1,1),(-1,1),(-1,-1),(1,-1),(1,1))];P.append(tube(np.array(Q),r*.10,mat,raw_=True,k=5,w=w,sharp=(1,2,3)))
    for a,b_ in((1,0),(-1,0),(0,1),(0,-1)):m=s*a+u*b_;t=np.cross(nn,m);P.append(spike([o+m*r*.42,o+m*r*.66,o+m*r*.92],r*.26,r*.10,mat,n=4,ref=nn,w=w,prof=lambda t_:1+0*t_))
    return P
def make(b,D,k):
    """k=1: Bạch, k=0: Hắc"""
    wh=k==1;f=Face(b,eyeh=.74,browang=.24 if wh else .52,low=1.13,tilt=.0055,jaw=.0060,cheek=.0024,browth=1.25,smile=.70 if wh else -.05);Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];SK='#ece8ec' if wh else '#8f8791'
    P,M=face_parts(f,D,skin=SK,iris='#8fe0ff' if wh else '#ff2a1a',iris2='#ffffff' if wh else '#ffb08a',brow='#c8ccd8' if wh else '#0c0a10',line='#1a0a12',emit=2.0,pupil='slit',lips='#b01024' if wh else '#3a2028',blush=.0,contour=.66,shadow='#c02038' if wh else '#1a0c14',shad=.95,lipk=.62 if wh else .8)
    C_=dict(main='#dfe3ec',cloth='#f4f3f0',lining='#b01226',cape='#e9e8ea',suit='#2a2830',gold='#d8b46a') if wh else dict(main='#23222a',cloth='#17151b',lining='#a01020',cape='#201d26',suit='#0c0b0f',gold='#c79a4c')
    mats(M,b,D,SK,**C_,mainm=.9,mainr=.30,coat=.4,goldr=.24,gem='#ff2030',glow='#9fe8ff' if wh else '#ff5a3a',boot='#d8d6d8' if wh else '#141218',glove=SK,leather='#3a3038',white=dict(c='#f6f5f2',rough=.6,sheen=.25),black=dict(c='#131117',rough=.5,sheen=.3),red=dict(c='#9c0f1e',rough=.5,sheen=.35),iron=dict(c='#5a5660',metal=.95,rough=.38,noise=.12,bscale=60),paper=dict(c='#f4f1e8',rough=.75),jade=dict(c='#58c8a0',rough=.12,coat=.8,emit=.10,ec='#2aa070'))
    M['gown']=pmat('gown','#ffffff',0,.5,tex=robetex(D+'/gown.png','#f5f4f1' if wh else '#17151b','#1c2636' if wh else '#4a0c14','#8fa2bc' if wh else '#b8a070',scr='一見生財魂歸來兮' if wh else '天下太平正在捉你'),sheen=.3);M['hatm']=pmat('hatm','#ffffff',0,.6,tex=hattex(D+'/hat.png','一見生財' if wh else '天下太平','#b00e1c' if wh else '#f2eee4','#f7f5f0' if wh else '#141218','#b08a3a'));M['sign']=pmat('sign','#ffffff',.2,.42,tex=hattex(D+'/sign.png','鬼門關','#f0c860','#1c0a0a','#c79a4c',N=(256,768)));M['tali']=pmat('tali','#ffffff',0,.75,tex=talitex(D+'/tali.png'))
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png',*(('#a8b0c4','#eef2fa','#ffffff') if wh else ('#08070c','#24202c','#6a6478')),streak=.20));bk=lambda p,t:A(0,0,-.32*(1-t)**2)
    P.append(nothigh(under(b,glove=False),b,.05,.05));J=b.j;hb=hy+.010;cl,co=('gown','black') if wh else ('gown','white')
    # ---- áo giao lĩnh: vạt trong, vạt ngoài, nẹp cổ khác màu
    tw_=lambda v:_tw(v,b)
    for s_,o_ in((-1,.010),(1,.018)):
        top=[(s_*118,sy-.040),(s_*96,sy-.034),(s_*66,sy+.020),(s_*34,sy+.050),(s_*16,cy+.070),(s_*-6,cy-.010),(s_*-34,wy+.010)];bot=[(s_*118,hb),(s_*80,hb),(s_*40,hb),(s_*0,hb),(s_*-34,hb)]
        q,_=togapatch(b,top,bot,(s_*44,sy+.10),off=o_,amp=.0045,n=13,seed=3+s_,mat='cloth',lin='lining',w=tw_,lift_=.012,sides='');P+=q;P+=lapel(b,[(s_*32,sy+.062),(s_*20,sy+.020),(s_*7,cy+.018),(s_*-10,cy-.050),(s_*-35,wy+.002)] if s_>0 else [(s_*32,sy+.062),(s_*22,sy+.028),(s_*12,cy+.050),(s_*3,cy+.012)],.040,o_+.008,co,w=tw_)
    q,_=togapatch(b,[(116,sy-.040),(132,sy-.006),(154,sy+.046),(180,sy+.062),(206,sy+.046),(228,sy-.006),(244,sy-.040)],[(116,hb),(150,hb),(180,hb),(210,hb),(244,hb)],(180,sy+.16),off=.013,amp=.006,n=15,seed=6,mat='cloth',lin='lining',w=tw_,sides='');P+=q
    P+=collar(b,h=.075,a0=64,fl=.030,mat='black' if wh else 'white',lin='lining',y=Lv['neck']-.010,off=.016,pt=.0,back=.012)
    # ---- vai: trùm ngắn, giáp vai một bên (hai người đối xứng nhau)
    m,_=mantle(b,L=.185,n=6,tip=.055,mat='cape' if wh else 'cloth',lin='lining',off=.030,flare=.03,a0=40,tw=.007,fil=[c for i in range(6) for c in baroque((i+.5)/6,.60,.24,asp=8.,kind='pal')]);P+=m
    S='L' if wh else 'R';pw={'chest':.45,'sh'+S:.55};q,Sh=pauldron(b,[dict(r=(.134,.110,.124),el0=.46,el1=1.10,az=78,pt=.22,flare=.04,nv=7),dict(r=(.130,.120,.132),el0=.18,el1=.82,az=86,pt=.22,flare=.05,nv=8),dict(r=(.126,.130,.140),el0=-.06,el1=.58,az=92,pt=.26,flare=.07,up=.016,nv=10,tw=.009,fil=baroque(.5,.50,.40,asp=2.0),fr=.0024)],side=S,tilt=12,off=(-.006,.010,0));P+=q
    p=Sh(np.array([0.]),np.array([.30]),(.126,.130,.140))[0];n=nrm(Sh.X*.75+Sh.Y*.75);P+=coin(p+n*.020,n,A(0,0,1),.034,'gold',pw);P+=gem(p+n*.016,n,A(0,0,1),.010,.010,'gem','gold','oval',w=pw)
    for S in 'LR':
        P+=bagsleeve(b,S,t0=-.02,L=.265,D=.36,wd=.066,mat="gown",lin="lining",seed=2+(S=="L"),pw=1.6,r0=.016)[0];P+=cuffs(b,S,'ua',((.70,.07),),'metal','gold',.010,gemm=None);P+=cuffs(b,S,'fa',((.90,.09),),'metal' if wh else 'iron','gold' if wh else 'iron',.008,gemm='gem' if wh else None);P+=leg(b,S,mat='black' if wh else 'metal',knee=False,thigh=False,kspike=0,heel=.022,point=.8,flare=.008,fil=False)
        if not wh:
            F=b.limbs['fa'+S];o=F(np.array([0.,180.]),np.array([.90,.90]),0).mean(0)
            for q in(0,1):P.append(ring3(.050,.0075,'iron',30,w={'el'+S:1.},o=o+F.x*(q*.022-.011),M=align(F.x)@rotx(math.pi/2)))
            a=F(np.array([180.]),np.array([.92]),.018)[0];P+=chainon(cr([a,a+A(0,-.07,-.01),a+A(0,-.17,0),a+A(0,-.26,.01)],16),.040,.0052,.024,'iron',w={'sl'+S:1.})
    # ---- thắt lưng: khăn quấn, dây xâu tiền, ngọc, bùa
    P+=belt(b,'black' if wh else 'red','gold',gemm=None,h=.082,y=hy+.046,off=.026);P+=belt(b,'metal','gold',gemm='gem',h=.026,y=hy+.046,off=.034,size=(.020,.017),shape='oval')
    for a,ln in((-26,4),(22,3)):
        o=T(np.array([float(a)]),np.array([hy+.020]),.042)[0];d=nrm(A(math.sin(a*D2),0,math.cos(a*D2)));P.append(tube(np.array([o,o+A(0,-.05-.042*ln,0)+d*.012]),.0026,'red',n=5,k=5,w='hips'))
        for i in range(ln):P+=coin(o+A(0,-.032-.042*i,0)+d*(.006+.003*i),d,A(0,1,0),.0185,'gold','hips')
        e=o+A(0,-.040-.042*ln,0)+d*.014;P.append(spike([e,e+A(0,-.05,0),e+A(0,-.11,0)],.012,.010,'red',n=8,ref=d,w='hips',prof=lambda t:np.interp(t,[0,.12,.9,1],[.4,1,.9,.6]),sway=.12))
    for a,L,s_ in((-52,.20,1),(48,.22,2),(4,.17,3)):o=T(np.array([float(a)]),np.array([hy+.012]),.046)[0];d=nrm(A(math.sin(a*D2),0,math.cos(a*D2)));P.append(strip(o,A(0,-1,0)+d*.10,d,L,L*.36,'tali',w='hips',ph=s_*2.,sw=.35,wave=.006))
    o=T(np.array([-74.]),np.array([hy+.014]),.050)[0];d=nrm(A(math.sin(-74*D2),0,math.cos(-74*D2)));P.append(tube(np.array([o+A(0,.02,0),o+A(0,-.03,0)+d*.006]),.0026,'red',n=3,k=5,w='hips'));P.append(plate(lambda u,v,o=o,d=d:o+A(0,-.03,0)+d*.012+np.cross(A(0,-1,0),d)*((u-.5)*.050)[...,None]+A(0,-1,0)*(v*.15)[...,None],'sign','gold',tw=.004,ht=.002,th=.006,nu=4,nv=8,out=d,w='hips',uvs=(1,1),name='token'))
    # ---- thân áo dài bốn vạt, chân áo loang mực
    y=hy+.022
    P+=panel(b,118,242,y,.09,wid=1.14,tip=.07,flare=.20,back=.12,nf=3,amp=.016,seed=6,off=.016,nu=36,mat='gown',lin='lining',tw=.007,shape='round',full=1.44,lam=.09)
    P+=panel(b,-40,40,y,.13,wid=1.04,tip=.07,flare=.10,nf=1.8,amp=.012,seed=3,off=.016,nu=30,mat='gown',lin='lining',tw=.007,shape='round',full=1.38,lam=.09)
    for s_ in(1,-1):P+=panel(b,min(s_*32,s_*126),max(s_*32,s_*126),y+.003,.20,wid=1.08,tip=.10,flare=.17,nf=2.2,amp=.014,seed=8+s_,off=.024,nu=30,mat='gown',lin='lining',tw=.007,shape='slant',side=s_,full=1.42,lam=.09)
    P+=panel(b,-17,17,y+.010,.30,wid=1.0,tip=.10,flare=.12,nf=1,amp=.006,seed=30,off=.032,nu=18,mat='black' if wh else 'red',lin='lining',tw=.007,shape='point',fil=baroque(.5,.52,.26,asp=.42),full=1.10)
    # ---- mũ cao: thân mũ, bảng chữ, vành, dải lụa, bùa
    o=H+A(0,.122,-.022);Rx,Rz,HL=.104,.126,.315;bkt=lambda v:-.070*v**1.3
    def hat(u,v):
        a=(u-.5)*2*math.pi;e=np.where(v<.90,1-.24*v/.9,.76*np.sqrt(np.clip(1-((v-.90)/.10)**2,0,1)));y_=np.where(v<.90,HL*v/.9,HL+.030*np.sin(np.clip((v-.90)/.10,0,1)*math.pi/2));r_=np.sign(np.sin(a))*abs(np.sin(a))**.86;c=np.sign(np.cos(a))*abs(np.cos(a))**.86;return np.stack([o[0]+r_*Rx*e,o[1]+y_-.028*np.cos(a)*(v<.02)*0,o[2]+c*Rz*e+bkt(v)],-1)
    P.append(plate(lambda u,v:hat(u,1-v),'white' if wh else 'black','gold',tw=.006,ht=.0016,th=.004,nu=60,nv=22,sides='b',out=('c',o[0],o[1]+.15,o[2]-.03),back=True,backmat='lining',w='head',name='hat',ku=()))
    def tag(u,v):
        w_=1-v*.94-.02;q=hat(.5+(u-.5)*.250,w_*.90);q=q.copy();q[...,2]+=.0075;return q
    P.append(plate(tag,'hatm','gold',tw=.006,ht=.0022,th=.0035,nu=12,nv=26,out=A(0,0,1),w='head',uvs=(1,1),name='hattag'))
    R=[hat(np.array([i/48]),np.array([.012]))[0] for i in range(49)];P.append(tube(np.array([q+nrm((q-o)*[1,0,1])*.004 for q in R]),.0075,'gold',raw_=True,k=7,w='head'));P.append(tube(np.array([q+nrm((q-o)*[1,0,1])*.004+A(0,.020,0) for q in R]),.0036,'red',raw_=True,k=6,w='head'))
    c=hat(np.array([.5]),np.array([.012]))[0]+A(0,.006,.014);P+=coin(c,A(0,.05,1),A(0,1,0),.027,'gold','head');P+=gem(c-A(0,0,.004),A(0,.05,1),A(0,1,0),.0095,.0095,'gem','gold','oval',w='head')
    for s_ in(1,-1):
        q=hat(np.array([.5+s_*.235]),np.array([.03]))[0]+A(s_*.006,0,0);P+=gem(q+A(s_*.006,0,.0),A(s_,0,.2),A(0,1,0),.012,.012,'gem','gold','oval',w='head')
        P.append(strip(q+A(s_*.006,-.004,-.010),A(s_*.10,-1,-.02),A(s_*.35,0,1),.62,.044,'white' if wh else 'black',w='head',wave=.022,ph=s_+1.,sw=1.1,tw=.004,nv=22,name='rib'));P.append(strip(q+A(s_*.010,-.004,-.016),A(s_*.16,-1,-.10),A(s_*.5,0,1),.44,.030,'red',w='head',wave=.026,ph=s_*2.,sw=1.1,nv=18,name='rib'))
        e=q+A(s_*.004,-.03,.030);P.append(strip(e,A(s_*.02,-1,.02),A(s_*.3,0,1),.20,.050,'tali',w='head',wave=.006,ph=s_*1.,sw=.5,nv=10))
    # ---- tóc dài
    h.obstacle([q for q in P if q.name in('mantle','pauldron','pauld0','pauld1','pauld2','collar')]);P.append(h.cap(L_));HH=flows(h,L_,[(16,.98,.92,74),(12,1.04,1.10,100)],bk,L=.92,w=.0195,grav=.56,d0=lambda az,r_:A(math.sin(az*D2)*.40,.30-.18*r_,-.9),wave=.008,wf=1.2,boff=.028)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(84,34,.86),(96,24,.90),(110,10,.90),(124,-2,.88),(140,-10,.86),(158,-14,.84),(104,40,.94),(122,28,.94),(142,16,.92),(164,8,.90)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.24,-.2,-.7)),L,n=28,grav=.62,style=bk,off=.009+.006*(j>5),boff=.028,stiff=.45,wave=.009,wf=1.2,ph=j*1.3,stick=1.1,sl=.3);HH+=h.clump(h.push(C,.012),.0225,2)
        for az,el,L,w,x in((56,44,.30,.0140,.086),(70,40,.42,.0150,.095)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.014,-.018,.012),H+A(s_*x,.024,.040),H+A(s_*(x+.006),-.070,.066),H+A(s_*(x-.004),-.18,.112),H+A(s_*(x+.010),-L*.8,.128),H+A(s_*(x+.002),-L,.122)],26);HH+=h.clump(h.push(C,.012),w,2)
    P+=HH;return P,M,dict(h=h,f=f,H=H,Lv=Lv,T=T,o=o)
def _tw(v,b):
    W=b.near(v);j=[JN.index(q+S) for q in('sh','el','ha') for S in 'LR'];a=W[:,j].sum(1);W[:,j]*=.22;W[:,JN.index('chest')]+=a*.78;return W
def build(b,D):
    P,M,I=make(b,D,1);W='@weapon'
    # đèn dẫn hồn treo trên gậy móc, giấy tiền trắng buông dọc thân gậy
    st,y1=staff(1.86,.0135,'black','gold',base=.44,rings=5);P+=st
    C=cr([(0,y1-.02,0),(0,y1+.10,0),(0,y1+.21,.05),(0,y1+.245,.15),(0,y1+.20,.235),(0,y1+.135,.235),(0,y1+.125,.185)],36);P.append(tube(C,.0125,'gold',raw_=True,k=8,taper=lambda t:1-.55*t,w=W));P+=gem([0,y1+.10,0],A(1,0,0),A(0,1,0),.012,.016,'gem','gold','rhomb',w=W)
    a=A(0,y1+.235,.165);lc=a+A(0,-.235,0);P+=chainon(np.array([a,a+A(0,-.09,0)]),.030,.0034,.018,'gold',w=W)
    P.append(lathe([(0,.105),(.030,.102),(.074,.078),(.086,.070),(.080,.064),(.0,.060)],'black',28,o=lc,w=W,trimrows=(3,)));P.append(lathe([(0,-.070),(.050,-.074),(.064,-.080),(.058,-.092),(0,-.098)],'black',28,o=lc,w=W,trimrows=(2,)))
    P.append(lathe([(.052,-.070),(.076,-.040),(.082,.0),(.076,.040),(.060,.064)],'glow',30,o=lc,w=W))
    for i in range(8):g=i/8*2*math.pi;P.append(tube(np.array([lc+A(math.sin(g)*r_,y_,math.cos(g)*r_) for r_,y_ in((.054,-.070),(.080,-.040),(.086,0),(.080,.040),(.062,.064))]),.0030,'black',n=9,k=5,w=W))
    for i in range(5):g=i/5*2*math.pi;d=A(math.sin(g),0,math.cos(g));P.append(strip(lc+d*.050+A(0,-.090,0),A(0,-1,0)+d*.1,d,.16,.012,'red',w=W,wave=.006,ph=i,sw=.8,nv=8))
    for i in range(12):g=i*2.4;d=A(math.sin(g),0,math.cos(g));P.append(strip(A(0,y1-.10-.012*i,0)+d*.014,A(0,-1,0)+d*.42,d,.36-.012*i,.022,'paper',w=W,wave=.014,ph=i*1.3,sw=1.1,nv=12,droop=.02))
    ND={'weapon':wnode('R',staff=True)}
    for i in range(6):
        W=f'@orb{i}';P.append(strip(A(0,.11,0),A(0,-1,0),A(0,0,1),.22,.080,'tali',w=W,wave=.006,ph=i,sw=.25,nv=10));ND[f'orb{i}']=dict(parent='root',anim='orbit',i=i,n=6,r=.94,y=1.20,sp=.42,tilt=.20)
    return P,M,ND
