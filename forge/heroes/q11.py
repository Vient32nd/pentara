"""q11.py: mười một tướng đợt 11, dùng chung bộ đồ nghề; mỗi tướng chỉ khai những món riêng"""
from masks import *
from more import rose,ball
from modern import shirt,limbcloth,rbox
from rig import Rig
HERO={}
def hero(sex,light,meta,**body):
    def fl(L,o):
        for x in L:
            if isinstance(x,(list,tuple)):fl(x,o)
            elif hasattr(x,'v'):o.append(x)
        return o
    def f(fn):
        def go(b,D):P,M,ND=fn(b,D);return fl(P,[]),M,ND
        HERO[fn.__name__]=(sex,light,meta,body,go);return fn
    return f
g_=lambda x,s:np.exp(-(x/s)**2)
def pat(out,c,line=None,kind=None,n=(5,8),N=1024,lw=.05,k=1.,seed=1,grain=.05):
    """vải dệt hoa văn: c dải màu dọc trên xuống, line màu chỉ"""
    y,x=np.mgrid[0:N,0:N].astype(np.float32)/N;C=np.array([hexf(q) for q in c]);t=y*(len(c)-1);i=np.clip(t.astype(int),0,max(0,len(c)-2));f=(t-i)[...,None];im=C[i]*(1-f)+C[np.minimum(i+1,len(c)-1)]*f
    r=np.random.default_rng(seed);g=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),sigmaX=1.,sigmaY=9);im=im*(1+grain*g/g.std())[...,None];nx,ny=n;X,Y=x*nx,y*ny
    if kind=='glass':
        from scipy.spatial import cKDTree as KD
        pts=r.random((n[0]*n[1],2));pts=np.vstack([pts+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);d,j=KD(pts).query(np.stack([x.ravel(),y.ravel()],1),k=2);e=(d[:,1]-d[:,0]).reshape(N,N);j=(j[:,0]%(n[0]*n[1])).reshape(N,N);pal=np.array([hexf(q) for q in line[1:]]);cc=pal[r.integers(0,len(pal),n[0]*n[1])]*(.82+.30*r.random((n[0]*n[1],1)));im=cc[j]*(.80+.35*np.clip(e*14,0,1))[...,None]*(.75+.45*(C[i]*(1-f)+C[np.minimum(i+1,len(c)-1)]*f));l=np.clip(1.6-e/.0060,0,1)[...,None];im=im*(1-l)+hexf(line[0])*l;cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
    if kind=='star':
        L=np.zeros((N,N),np.float32)
        for _ in range(420):a,b=r.integers(0,N,2);L[a,b]=r.random()**3*14+1
        K=np.clip(cv2.GaussianBlur(L,(0,0),1.1)*2.6+cv2.GaussianBlur(L,(0,0),4)*4,0,1);q=np.zeros((N,N),np.uint8)
        for _ in range(9):
            p=r.uniform(.08,.92,2)*N;P_=[p]
            for _ in range(r.integers(3,6)):p=p+r.normal(0,.085,2)*N;P_.append(p)
            cv2.polylines(q,[np.array(P_,np.int32)],False,190,2,cv2.LINE_AA)
            for a in P_:cv2.circle(q,tuple(int(v) for v in a),5,255,-1,cv2.LINE_AA)
        K=np.maximum(K,q/255.*.85)
    elif kind:
        ro=np.floor(Y);X2=X+.5*(ro%2);u=(X2%1)*2-1;v=(Y%1)*2-1;R=np.hypot(u,v);A_=np.arctan2(u,-v);ln=lambda d,w=lw:np.clip(1.5-np.abs(d)/w,0,1)
        if kind=='sun':K=np.maximum.reduce([ln(R-.26),ln(R-.34,.025),((R>.42)&(R<.46+.34*np.abs(np.cos(6*A_))**3))*1.,np.clip(1.4-R/.12,0,1)])
        elif kind=='rose':K=np.maximum.reduce([ln(((R*3.4+A_/(2*math.pi))%1)-.5,.17)*(R<.62),ln(R-.72-.09*np.cos(5*A_)),ln(R-.60-.08*np.cos(5*A_+3.1),.035)])
        elif kind=='wave':r1=np.hypot((X%1)*2-1,(Y%1)-1);K=ln(((r1*4)%1)-.5,.15)*(r1<1.)
        elif kind=='check':K=((np.floor(X)+np.floor(Y))%2)
        elif kind=='dia':d=np.abs(u)+np.abs(v);K=np.maximum.reduce([ln(d-1.),ln(d-.62,.03),np.clip(1.5-R/.10,0,1)])
        elif kind=='cross':a=np.maximum(np.abs(u),np.abs(v+.12)*.72);K=np.maximum(((np.abs(u)<.09)&(np.abs(v+.05)<.62)),((np.abs(v+.20)<.075)&(np.abs(u)<.42)))*1.
        elif kind=='stripe':K=ln(((X%1)*2-1),lw*3)
        elif kind=='feath':w=np.abs(((X+.5*(ro%2))%1)*2-1);vv=Y%1;K=np.maximum(ln(vv-(.95-.75*w**2),.06),ln(w,.05)*(vv<.9)*.7)
        elif kind=='inlay':K=np.maximum(ln(((X%1)*2-1),.10),ln((Y%1)-.02,.05))
    else:K=np.zeros((N,N))
    if line:K=(np.clip(K,0,1)*k)[...,None];im=im*(1-K)+hexf(line)*K*(.86+.20*np.clip(g/g.std(),-1,1)[...,None])
    cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def pre(b,D,face={},fp={},sk='#f3d9cc',**mk):
    f=Face(b,**face);P,M=face_parts(f,D,skin=sk,**fp);mats(M,b,D,sk,**mk);return f,P,M,levels(b),b.torso,f.H,{}
def tx(M,D,nm,c,line=None,kind=None,n=(5,8),metal=0,rough=.5,sheen=.35,emit=0,ec=None,coat=0,**q):M[nm]=pmat(nm,'#ffffff',metal,rough,tex=pat(D+f'/{nm}.png',c,line,kind,n,**q),sheen=sheen,**({'emit':emit,'ec':ec} if emit else {}),**({'coat':coat} if coat else {}))
def bare(b,Lv,arms=True,low=.030,hide=True,glove=False,mid=False):
    cy=Lv['chest'];wy=Lv['waist'];q=under(b,glove=glove,cuts=[lambda v:np.where(v[:,1]>cy-.12,abs(v[:,0])-.122,-1.),lambda v:cy+low-v[:,1]],extra=lambda y,x,z,k:'bodyskin' if (arms and x>.122 and k[:2] in('sh','ch','el')) or (y>cy+low and k in('chest','neck','shL','shR')) or (mid and wy-.035<y<wy+.050 and k in('spine','hips','chest')) else None);return nothigh(q,b,.05,.08) if hide else q
def hairF(b,f,D,M,P,cols,L=.9,w=.0195,grav=.42,wave=.03,wf=1.8,side=((.060,.50,.0150),(.068,.62,.0170),(.074,.72,.0180)),bang='curtain',line='fem',rings=None,up=.60,back=-.55,streak=.26,emit=0,ec=None,obst=None,sub=2,bk=-.22):
    h=Hair(b,f);L_=LINE[line];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png',*cols,streak=streak),**({'emit':emit,'ec':ec} if emit else {}));H=f.H
    if obst:h.obstacle(obst)
    P.append(h.cap(L_));q=lambda p,t:A(0,0,bk*(1-t)**2);HH=flows(h,L_,rings or [(17,1.,.95,72),(15,1.05,1.1,88),(11,1.05,1.15,106)],q,L=L,w=w,grav=grav,d0=lambda az,r:A(math.sin(az*D2)*.7,up-.3*r,back),wave=wave,wf=wf,boff=.030,sub=sub)
    for s_ in(1,-1):
        for j,(x0,l,w_) in enumerate(side):p=H+A(s_*x0,.070-.014*j,.052-.018*j);C=cr([p,H+A(s_*(.092+.006*j),.0,.058-.010*j),H+A(s_*(.102+.010*j),-.12,.060-.006*j),H+A(s_*(.116+.014*j),-.12-l*.36,.096),H+A(s_*(.096+.020*j),-.12-l*.70,.112),H+A(s_*(.122+.016*j),-.12-l,.092)],26);HH+=h.clump(h.push(C,.012),w_,2)
    if bang=='curtain':HH+=bangs(h,f,curtain(1.0,.0135,.026))
    elif bang=='fringe':HH+=bangs(h,f,fringe(.080,.0135,9,.064))
    elif bang=='blunt':HH+=bangs(h,f,fringe(.062,.0150,11,.068,j=.0015))
    elif bang:HH+=bangs(h,f,bang)
    P+=HH;return h
SIDE=[(-46,-.070,-.098,-.026,.0130),(-32,-.052,-.084,.012,.0140),(-18,-.030,-.062,.040,.0135),(-5,-.010,-.036,.058,.0120),(9,.012,.024,.064,.0115),(22,.034,.058,.042,.0130),(36,.054,.082,.008,.0140),(49,.070,.098,-.034,.0130)]
def hairM(b,f,D,M,P,cols,L=.30,w=.0190,grav=.26,wave=.010,line='peak',bang=SIDE,streak=.26,up=.80,back=-1.0,bk=-.40,sp=.30,rings=None,obst=None,name='hair'):
    h=Hair(b,f);L_=LINE[line];M[name]=hair_mat(name,hair_tex(D+f'/{name}.png',*cols,streak=streak))
    if obst:h.obstacle(obst)
    P.append(h.cap(L_));P+=flows(h,L_,rings or [(19,1.,.95,68),(17,1.04,1.05,86),(13,1.05,1.15,104)],lambda p,t:A(0,0,bk*(1-t)**2),L=L,w=w,grav=grav,d0=lambda az,r_:A(math.sin(az*D2)*sp,up-.18*r_,back),wave=wave,wf=1.4,boff=.030)
    if bang:P+=bangs(h,f,bang)
    return h
def skirt(b,P,y,mat='cloth',lin='lining',trim='gold',y1=-.02,ys=.10,full=False,tw=.0075,nf=3.2,back=.26,fl=.46,flS=.34,o=.014,amp=.020,seed=6,tip=.12,ov=1.50,fmat=None,fw=0,fy=.38,shape='point',sides=True):
    P+=panel(b,112,248,y-.012,max(.02,y1),wid=1.24,tip=tip,flare=fl,nf=nf,amp=amp,seed=seed,off=o,nu=42,mat=mat,lin=lin,trim=trim,tw=tw,full=ov,lam=.085,back=back,shape=shape)
    if full:P+=panel(b,-62,62,y-.012,max(.02,ys-.06),wid=1.10,tip=tip*.4,flare=fl*.72,nf=nf*.8,amp=amp*.8,seed=seed+1,off=o+.002,nu=36,mat=mat,lin=lin,trim=trim,tw=tw,full=ov*.94,lam=.085,shape=shape)
    if sides:
        for a0,a1,sd in((-126,-46,3),(46,126,4)):P+=panel(b,a0,a1,y-.012,max(.02,ys),wid=1.14,tip=tip,flare=flS,nf=nf*.8,amp=amp*.9,seed=seed+sd,off=o+.004,nu=30,mat=mat,lin=lin,trim=trim,tw=tw,full=ov*.96,lam=.085,back=.02,shape=shape)
    if fw:P+=panel(b,-fw,fw,y-.006,fy,wid=.90,tip=.14,flare=.12,nf=1.1,amp=.008,seed=11,off=o+.012,nu=18,mat=fmat or mat,lin=lin,trim=trim,tw=tw,shape='point')
def coat(b,P,mat='coat',lin='lining',trim='gold',y1=.30,a0=13,open_=7,lapm=None,sleeves=True,y=None,fl=.34,nf=2.6,tw=.007,flare=.02,cuffm=None):
    Lv=levels(b);y=y or Lv['hip']+.045;P+=jacket(b,mat,trim,a0=a0,open_=open_,off=.017,tw=tw,lap=lapm is not None,lapm=lapm or mat,wide=.004)
    for p0,p1,s in((92,176,3),(184,268,4)):P+=panel(b,p0,p1,y,y1,wid=1.16,tip=.06,flare=fl,nf=nf,amp=.016,seed=s,off=.022,nu=32,mat=mat,lin=lin,trim=trim,tw=tw,full=1.40,lam=.090,back=.16,shape='flat')
    for p0,p1,s in((24,90,5),(-90,-24,6)):P+=panel(b,p0,p1,y,y1+.05,wid=1.10,tip=.05,flare=fl*.8,nf=nf*.8,amp=.014,seed=s,off=.020,nu=26,mat=mat,lin=lin,trim=trim,tw=tw,full=1.34,lam=.090,back=.04,shape='flat')
    if sleeves:
        for S in 'LR':P+=[limbcloth(b,S,'ua',-.06,1.02,.016,mat,1 if S=='L' else 3),limbcloth(b,S,'fa',-.04,.86,.014+flare*.3,mat,2 if S=='L' else 4)];P+=cuffs(b,S,'fa',((.80,.060),),cuffm or mat,trim,.022+flare*.4)
def orb(P,ND,i,n,W,parts,r=.86,y=1.15,sp=.38,tilt=.2):P+=parts;ND[W[1:]]=dict(parent='root',at=[0,0,0],anim='orbit',i=i,n=n,r=r,y=y,sp=sp,tilt=tilt)
def bottle(W,o,s=1.,liq='glow',M=None,kind=0):
    pr=[(0,0),(.020,.001),(.030,.012),(.031,.026),(.022,.042),(.010,.052),(.0095,.074),(.013,.077),(.013,.081),(.008,.082)] if kind==0 else [(0,0),(.015,.0),(.017,.004),(.017,.050),(.010,.060),(.009,.072),(.012,.075),(.012,.079),(.007,.080)];pr=[(a*s,q*s) for a,q in pr];return [lathe(pr[:5]+[(0,pr[4][1])],liq,20,o=o,M=M,w=W),lathe([(a*1.06+.0008,q) for a,q in pr],'glassy',22,o=o,M=M,w=W),lathe([(0,.094*s),(.0080*s,.093*s),(.0090*s,.079*s)] if kind==0 else [(0,.090*s),(.0070*s,.089*s),(.0078*s,.076*s)],'cork',12,o=o,M=M,w=W)]
def LS(x):return x[0] if isinstance(x,tuple) else x if isinstance(x,list) else [x]
def gltex(out,c='#e8f4ff',a=.24):im=np.zeros((8,8,4),np.uint8);im[...,:3]=(hexf(c)*255).astype(np.uint8)[::-1];im[...,3]=int(a*255);cv2.imwrite(out,im);return out
def glassy(M,D,c='#e8f4ff',a=.24):M['glassy']=pmat('glassy','#ffffff',0,.05,tex=gltex(D+'/gls.png',c,a),alpha=1,coat=1.,vcol=False)
PR=lambda *k:(lambda t:np.interp(t,k[0],k[1]))
SP=PR([0,.2,.6,1],[.7,1,.8,0])
def scarf(b,P,T,Lv,mat,r=.022,n=3,tails=((-1,.62,.052),(1,.44,.048)),y=0.,back=False):
    for i in range(n):a=np.linspace(-180,180,60);P.append(tube(T(a,np.full(60,Lv['neck']-.030+y+.020*i)+.010*np.sin(a*D2*2+i*1.4),.040-.004*i),r,mat,raw_=True,k=9,flat=.72,w='chest'))
    for s_,L,wd in tails:
        a0=s_*(156. if back else 18.);p=T(np.array([a0]),np.array([Lv['neck']-.020+y]),.050)[0];z=-1 if back else 1;C=cr([p,p+A(s_*.03,-.03,z*.045),p+A(s_*.05,-L*.30,z*(.075 if not back else .20)),p+A(s_*.06,-L*.65,z*(.085 if not back else .28)),p+A(s_*.10,-L,z*(.075 if not back else .36))],34);P.append(tube(C,wd,mat,raw_=True,k=9,flat=.10,taper=lambda t:np.interp(t,[0,.10,.85,1],[.35,.90,1.05,1.15])*(1+.05*np.sin(t*17)),w='chest',sway=.6))
def crossp(o,s,mat='silver',trim='gold',W='chest',M=None,gemm='gem',th=.12):
    """thánh giá đầu loe"""
    M=np.eye(3) if M is None else M;Q=[];
    for a,L in((0,.62),(90,.46),(180,1.),(270,.46)):d=M@A(math.sin(a*D2),math.cos(a*D2),0);Q.append(spike([o,o+d*s*L*.5,o+d*s*L],s*.20,s*th,mat,edge=trim,n=10,ref=M@A(0,0,1),w=W,prof=PR([0,.3,.72,.97,1],[.52,.50,.72,1.05,.9])))
    if gemm:Q+=gem(o+M@A(0,0,s*th*.8),M@A(0,0,1),M@A(0,1,0),s*.12,s*.15,gemm,trim,'rhomb',w=W)
    return Q
# ------------------------------------------------------------------ R: Tobias Finch, người giữ đèn
@hero('M',('#fff0d8','#ffb040','#6a86c0'),dict(c1='#ffb450',c2='#fff0c0'),uni=1.03,shoulder=1.13,curlR=60,curlL=30)
def tobias(b,D):
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.86,browang=.12,tilt=.004),dict(iris='#e8a83a',iris2='#fff4c8',brow='#3a2414',line='#140c0a',lips='#b87868',shad=.35,blush=.08,contour=.6,emit=.7),'#efcdb4',main='#5a4a3a',mainm=.92,mainr=.30,gold='#d0a45a',goldr=.26,suit='#1c2028',cloth='#33261c',lining='#a8641c',gem='#ffb030',glow='#ffcf70',boot='#2a1a11',glove='#38261a',leather='#4a2d18',iron=dict(c='#3a3630',metal=1,rough=.34),eyeg=dict(c='#fff0c0',rough=.3,emit=5.,ec='#ffb040'),fire1=dict(c='#ffb040',rough=.4,emit=2.6,ec='#ff8a1a'),fire2=dict(c='#fff0b0',rough=.4,emit=3.4,ec='#ffc850'),wool=dict(c='#b8742a',rough=.8,sheen=.6))
    tx(M,D,'coat',('#2c3444','#222a3a','#1a2130'),'#46506a','dia',(16,22),lw=.04,k=.35,sheen=.5,rough=.62);tx(M,D,'vest',('#7a3a1c','#5a2814'),'#d09a48','dia',(18,24),lw=.05,k=.6)
    P.append(under(b));q,_=shirt(b,'white' if 0 else 'cloth',off=.013,seed=2,blouse=.008);P+=q;P+=jacket(b,'vest','gold',a0=3,open_=2,off=.0155,tw=.004,lap=False,ybot=Lv['hip']+.03,name='vest');coat(b,P,'coat','lining','gold',.26,a0=24,open_=8,lapm='coat',tw=.0055,cuffm='leather')
    scarf(b,P,T,Lv,'wool',.026,3,((1,.56,.050),(-1,.36,.046)));y=Lv['hip']+.044;P+=belt(b,'leather','gold',gemm=None,h=.040,y=y,off=.032)
    t=np.linspace(0,1,24);P.append(tube(T(lerp(48,-64,t),lerp(Lv['sh']-.01,y+.01,t),.046),.0150,'leather',raw_=True,k=8,flat=.35,w='body'));P.append(tube(T(lerp(48,170,t),lerp(Lv['sh']-.01,Lv['chest'],t),.046),.0150,'leather',raw_=True,k=8,flat=.35,w='body'))
    for S in 'LR':P+=leg(b,S,mat='metal',knee=S=='L',thigh=False,sab=False,kspike=.012,heel=.026,flare=.010,gemm=None,shin=(.20,.70));P+=arm(b,S,mat='metal',claw=0,spk=0,cuff=False,elbow=False,fil=False,gemm=None,rere=False)
    hairM(b,f,D,M,P,('#1a0e08','#4a2a14','#b8783a'),L=.21,w=.0185,grav=.10,wave=.018,up=.95,back=-.55,sp=.75,bk=-.22)
    from ambrose import lantern
    p=T(np.array([-74.]),np.array([y-.01]),.055)[0];P+=setw(xf(lantern('hips',.42),None,p),'hips')
    W='@weapon';P+=staff(L=1.92,r=.0135,mat='leather',trim='gold',base=.5833,rings=5,wood=True);top=1.92-1.12;C=cr([(0,top-.04,0),(0,top+.10,0),(.06,top+.24,0),(.19,top+.27,0),(.27,top+.17,0),(.262,top+.09,0)],40);P.append(tube(C,.0125,'iron',raw_=True,k=9,w=W,taper=lambda t:1-.35*t));P.append(tube(cr([(.0,top+.02,0),(.09,top+.07,0),(.13,top+.16,0),(.10,top+.21,0),(.075,top+.17,0)],24),.0080,'gold',raw_=True,k=7,w=W,taper=lambda t:1-.5*t));P+=xf(lantern(W,1.12),None,A(.262,top+.055,0))
    ND['weapon']=wnode('R',True);return P,M,ND
# ------------------------------------------------------------------ R: Odette Marsh, nữ dược sư
@hero('F',('#f2fff4','#5af0a0','#c08aff'),dict(c1='#5af0a0',c2='#e8ffd8'),uni=1.03,curlR=54,curlL=26)
def odette(b,D):
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.90,browang=.16,tilt=.008,smile=.05),dict(iris='#3ad08a',iris2='#e0ffe0',brow='#10241a',line='#0a1410',lips='#a8485a',shad=.5,shadow='#3a6a4a',blush=.14,contour=.5,emit=.9),'#f4dccb',main='#4a5a50',mainm=.9,gold='#d8a860',goldr=.24,suit='#18201c',cloth='#1c3a2c',lining='#7a4aa8',gem='#4affa0',glow='#8affc0',boot='#20140e',glove='#2c1c14',leather='#3a2216',cork=dict(c='#a87a4a',rough=.8),liq1=dict(c='#4affa0',rough=.2,emit=2.2,ec='#2aff8a'),liq2=dict(c='#c07aff',rough=.2,emit=2.2,ec='#a04aff'),liq3=dict(c='#ffb04a',rough=.2,emit=2.,ec='#ff8a1a'),white=dict(c='#e8e2d4',rough=.7,sheen=.4));glassy(M,D,'#e8fff4',.26)
    tx(M,D,'dress',('#20402f','#18342a','#0e221c'),'#5a9a70','feath',(12,18),lw=.05,k=.45,sheen=.6);tx(M,D,'apr',('#e8e0cc','#d8ccb0','#b8a884'),'#8a7a5a','stripe',(9,1),k=.25)
    P.append(bare(b,Lv,False,low=.045));q,_=shirt(b,'white',off=.0125,seed=3,blouse=.010,low=.04);P+=q;P+=LS(bodice(b,'leather','gold',lac=True,off=.017,top=.0,gemm=None,mid='dress',vneck=.02,fil=False,tw=.006))
    y=Lv['hip']+.050;skirt(b,P,y,'dress','lining','gold',y1=.20,ys=.30,back=.12,fl=.34,flS=.26,tw=.006,fw=19,fmat='apr',fy=.26)
    for S in 'LR':
        P.append(limbcloth(b,S,'ua',-.06,.96,.024,'white',2,.007,taper=lambda v:.55+.75*np.sin(np.clip(v,0,1)*math.pi)));P+=arm(b,S,mat='leather',claw=0,spk=0,elbow=False,fil=False,gemm='gem',flare=.016,rere=False);P+=leg(b,S,mat='leather',trim='gold',knee=False,thigh=False,sab=False,heel=.050,point=1.,flare=.010,fil=False)
    P+=belt(b,'leather','gold',gemm='gem',h=.040,y=y+.004,off=.034,size=(.024,.024),shape='oval');P+=belt(b,'leather','gold',gemm=None,h=.026,y=y-.052,off=.052,tilt=.03)
    for i,(a_,l,k) in enumerate(((-86,'liq1',1),(-66,'liq2',0),(-46,'liq3',1),(48,'liq2',1),(68,'liq1',0),(88,'liq3',1))):p=T(np.array([a_*1.]),np.array([y-.135]),.074)[0];P+=setw(bottle('hips',p,1.15,l,None,k),'hips')
    t=np.linspace(0,1,26);S_=T(lerp(-52,62,t),lerp(Lv['sh']-.015,y+.02,t),.036);P.append(tube(S_,.0150,'leather',raw_=True,k=8,flat=.35,w='body'));P.append(tube(T(lerp(-52,-170,t),lerp(Lv['sh']-.015,Lv['chest']-.02,t),.036),.0150,'leather',raw_=True,k=8,flat=.35,w='body'))
    for i in(6,10,14,18):P+=setw(bottle('body',S_[i]+A(0,-.030,.014),.72,('liq1','liq2','liq3','liq1')[i//4-1],None,1),'body')
    h=hairF(b,f,D,M,P,('#07120e','#173a2c','#58c898'),L=.34,w=.0190,grav=.36,wave=.012,side=((.062,.22,.0150),(.070,.25,.0165)),bang='fringe')
    for s_ in(1,-1):o=H+A(s_*.040,.158,.088);Mx=align(nrm(A(s_*.18,.62,.78)));P.append(lathe([(.034,-.006),(.036,.010),(.032,.018),(.026,.018)],'gold',28,o=o,M=Mx,w='head'));P.append(lathe([(0,.013),(.018,.0125),(.027,.010)],'liq1' if 0 else 'gem',24,o=o,M=Mx,w='head'))
    a=np.linspace(-150,150,50);C=np.array([h.scalp(x,52-20*abs(x)/150,.012)[0] for x in a]);P.append(tube(C,.0105,'leather',raw_=True,k=8,flat=.35,w='head'))
    W='@weapon';P+=xf(bottle(W,A(0,-.03,0),2.6,'liq1',None,0),None,A(0,-.02,0));P.append(ring3(.0300,.0032,'gold',26,w=W,o=(0,.120,0),M=rotx(math.pi/2)));P.append(ring3(.0800,.0036,'gold',34,w=W,o=(0,.012,0),M=rotx(math.pi/2)))
    ND['weapon']=wnode('R',False);return P,M,ND
# ------------------------------------------------------------------ SR: Julian Rosemont, kiếm sĩ hoa hồng
@hero('M',('#fff0ee','#ff4a6a','#ffd08a'),dict(c1='#ff4a6a',c2='#ffe0d8'),uni=1.05,shoulder=1.18,curlR=66,curlL=26)
def julian(b,D):
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.80,browang=.26,tilt=.007,smile=.04),dict(iris='#3ab070',iris2='#d8ffd8',brow='#8a5a24',line='#1a0c08',lips='#c07068',shad=.4,shadow='#a05a4a',blush=.08,contour=.6,emit=.7),'#f6dccb',main='#8a1a30',mainm=.75,mainr=.28,gold='#f0c068',goldr=.20,suit='#ece4d6',cloth='#6a0f26',lining='#f0d8b0',cape='#5a0c20',gem='#ff2a4a',glow='#ff8a9a',boot='#1c1012',glove='#f0e8dc',leather='#2a1414',white=dict(c='#f4eee4',rough=.62,sheen=.5),petal=dict(c='#c8102e',rough=.42,sheen=.8),petal2=dict(c='#8a0a20',rough=.42,sheen=.8),leaf=dict(c='#1c5a2a',rough=.5))
    tx(M,D,'velv',('#7a1430','#5e0e26','#44081a'),'#d8a04a','rose',(7,10),lw=.06,k=.55,sheen=1.,rough=.55);P.append(under(b))
    q,_=shirt(b,'white',off=.012,seed=4,blouse=.006);P+=q;coat(b,P,'velv','lining','gold',.40,a0=7,open_=12,lapm='metal',tw=.0085,cuffm='white')
    for i,(yy,wd,L) in enumerate(((0,.030,.17),(.020,.036,.13),(.036,.030,.085))):
        for s_ in(-1,0,1):p=T(np.array([s_*7.]),np.array([Lv['neck']-.018+yy*.4]),.030+.007*i)[0];C=cr([p,p+A(s_*.010,-L*.35,.022),p+A(s_*.022,-L*.75,.020),p+A(s_*.026,-L,.010)],14);P.append(tube(C,wd,'white',raw_=True,k=9,flat=.14,w='chest',taper=lambda t:np.interp(t,[0,.3,1],[.35,.8,1.15])*(1+.08*np.sin(t*16+i))))
    P+=ruff(b,Lv['neck']-.004,r1=.060,n=20,amp=.010,drop=.008,mat='white',trim='gold');P+=rose(T(np.array([24.]),np.array([Lv['chest']+.055]),.050)[0],A(.35,.25,1),.036,'petal','petal2',w='chest',leaf='leaf')
    P+=LS(mantle(b,L=.40,off=.046,mat='velv',lin='lining',trim='gold',n=1,tip=.02,a0=0,shape='flat')) if 0 else panel(b,38,206,Lv['sh']+.030,.62,wid=1.30,tip=.10,flare=.40,nf=4,amp=.022,seed=5,off=.062,nu=44,mat='velv',lin='lining',tw=.0090,full=1.5,lam=.10,back=.20,w={'chest':.8,'shL':.2},shape='point')
    P.append(tube(T(np.linspace(40,-150,40),np.interp(np.linspace(0,1,40),[0,.5,1],[Lv['sh']+.02,Lv['chest']+.02,Lv['sh']-.02]),.056),.0060,'gold',raw_=True,k=7,w='chest'));y=Lv['hip']+.046;P+=belt(b,'leather','gold',gemm='gem',h=.036,y=y,off=.034,size=(.026,.024),shape='oval')
    q,Sh=pauldron(b,[dict(r=(.100,.082,.090),el0=.30,el1=1.0,az=74,pt=.22,flare=.05,nv=8,mat='metal')],side='R',tilt=13,off=(-.004,.004,0));P+=q
    for S in 'LR':P+=arm(b,S,mat='metal',claw=0,spk=0,elbow=False,gemm='gem',flare=.016,rere=False,fil=True);P+=leg(b,S,mat='metal',knee=True,thigh=False,sab=True,kspike=.02,heel=.034,point=1.,flare=.016,gemm='gem')
    h=hairM(b,f,D,M,P,('#6a3c10','#c88a3a','#ffe6a0'),L=.24,w=.0185,grav=.24,wave=.014,line='fem');p=H+A(0,-.010,-.118);HH=[]
    for i in range(9):a=(i-4)/4;C=cr([H+A(a*.05,.045,-.100),p+A(a*.010,0,-.006),p+A(a*.026,-.14,-.050),p+A(a*.040+.02,-.34,-.070),p+A(a*.050+.05,-.52-.03*abs(a),-.050)],24);HH+=h.clump(C,.0170,2)
    P+=HH;P+=rose(p+A(0,.006,-.018),A(0,.2,-1),.022,'petal','petal2',w='head');P.append(ring3(.020,.006,'velv',18,w='head',o=p,M=np.eye(3)@rotx(math.pi/2)))
    W='@weapon';P+=[q_ for q_ in sword(L=1.12,wd=.0135,kind='rapier',mat='steel',edge='edge',trim='gold',gemm=None,g=.17,guard='swept',handle='leather')];P.append(lathe([(.010,.150),(.034,.152),(.058,.140),(.066,.122),(.060,.120),(.050,.134),(.012,.142)],'gold',34,w=W));P+=rose(A(0,.150,.052),A(0,.25,1),.030,'petal','petal2',w=W,leaf='leaf')
    C=np.array([[math.sin(t*9)*.020,.17+t*.42,math.cos(t*9)*.014] for t in np.linspace(0,1,60)]);P.append(tube(C,.0034,'leaf',raw_=True,k=6,w=W,taper=lambda t:1-.75*t));ND['weapon']=wnode('R',False);return P,M,ND
# ------------------------------------------------------------------ SR: Maren Blackwater, nữ thuyền trưởng
@hero('F',('#eefaff','#3ad8d0','#ffb060'),dict(c1='#3ad8d0',c2='#fff0c8'),uni=1.06,shoulder=1.05,curlR=66,curlL=40)
def maren(b,D):
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.88,browang=.30,tilt=.010,smile=.06),dict(iris='#2ac8b8',iris2='#d8fff4',brow='#141a1e',line='#0c0a0c',lips='#b03a3a',shad=.8,shadow='#4a2a24',blush=.08,contour=.65,emit=.9),'#d9a27c',main='#1c3040',mainm=.9,mainr=.26,gold='#e8b45c',goldr=.20,suit='#1a1418',cloth='#13283a',lining='#a81c2c',gem='#2af0e0',glow='#8afff0',boot='#1c1210',glove='#221612',leather='#40241a',white=dict(c='#efe8da',rough=.66,sheen=.4),sash=dict(c='#a81c2c',rough=.5,sheen=.6),wood=dict(c='#5a2c14',rough=.4,coat=.5),felt=dict(c='#0f1c28',rough=.8,sheen=.4))
    tx(M,D,'coat',('#173248','#112638','#0b1a28'),'#c89a48','wave',(9,14),k=.40,sheen=.5,rough=.6);P.append(bare(b,Lv,False,low=.030,hide=False));q,_=shirt(b,'white',off=.0125,seed=5,blouse=.010,low=.055);P+=q
    P+=LS(bodice(b,'leather','gold',lac=True,off=.018,top=-.005,gemm='gem',mid='cloth',vneck=.03,fil=True,tw=.0065));coat(b,P,'coat','lining','gold',.12,a0=40,open_=4,lapm='coat',tw=.0085,fl=.42,nf=3.2,flare=.03);y=Lv['hip']+.050
    P+=[tube(T(np.linspace(-180,180,70),np.full(70,y+.014*i-.014)+.006*np.sin(np.linspace(-8,8,70)+i*1.3),.030),.0130,'sash',raw_=True,k=8,flat=.65,w='hips') for i in range(3)];P+=belt(b,'leather','gold',gemm='gem',h=.036,y=y-.030,off=.046,size=(.030,.028),shape='oval',tilt=.02)
    for j,(L,dx) in enumerate(((.56,.05),(.44,.10))):p=T(np.array([62.]),np.array([y]),.046)[0];C=cr([p,p+A(dx*.4,-.03,.04),p+A(dx*.8,-L*.5,.05),p+A(dx,-L,.03)],24);P.append(tube(C,.044,'sash',raw_=True,k=9,flat=.10,taper=lambda t:np.interp(t,[0,.12,.9,1],[.3,.9,1.05,1.1]),w='hips',sway=.6))
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.4,'sh'+S:.6};q,Sh=pauldron(b,[dict(r=(.098,.070,.086),el0=.24,el1=.90,az=72,pt=.12,flare=.03,nv=7,mat='gold')],side=S,tilt=15,off=(-.004,.006,0));P+=q
        for az in np.linspace(-66,66,15):p=Sh(np.array([az]),np.array([.94]),(.098,.070,.086))[0];P.append(tube(cr([p,p+Sh.X*.012-A(0,.022,0),p+Sh.X*.008-A(0,.058,0)],8),.0052,'gold',raw_=True,k=6,w=w,sway=.3))
        P+=arm(b,S,mat='metal',claw=0,spk=0,elbow=False,cuff=False,fil=False,gemm=None,rere=False);P+=leg(b,S,mat='leather',trim='gold',knee=True,thigh=True,sab=True,kspike=.012,heel=.056,point=1.,flare=.012,gemm='gem')
    hairF(b,f,D,M,P,('#081216','#12303a','#48b8b0'),L=.80,w=.0205,grav=.40,wave=.045,wf=2.4,bang=[(-30,-.050,-.082,.030,.0135),(-14,-.026,-.060,.052,.0130),(4,.004,.020,.074,.0115),(20,.032,.062,.050,.0135),(36,.056,.086,.014,.0140)])
    def rim(u,v):a=u*360*D2;c=((1+np.cos(3*a))/2)**1.3;R=.098+.118*v*(.42+.58*c);up=(.098*v)*(1-c)**.8+.012*v*c;return H+np.stack([np.sin(a)*R*1.0,.128+up+0*a,np.cos(a)*R*1.12-.012],-1)
    P.append(plate(rim,'felt','gold',tw=.0075,ht=.0024,th=.0060,nu=90,nv=10,sides='b',out='y',back=True,backmat='felt',w='head',name='hat'));P.append(plate(lambda u,v:H+np.stack([np.sin(u*2*math.pi)*.100*np.cos(v*1.45)**.45,.126+.094*np.sin(v*1.5708)**.9+0*u,np.cos(u*2*math.pi)*.112*np.cos(v*1.45)**.45-.012],-1),'felt','gold',tw=.0,th=.004,nu=44,nv=12,out='y',back=True,backmat='felt',w='head',name='crown'))
    a=np.linspace(0,2*math.pi,60);P.append(tube(np.stack([np.sin(a)*.102,np.full(60,.142),np.cos(a)*.114-.012],1)+H,.0085,'sash',raw_=True,k=7,flat=.5,w='head'));P+=gem(H+A(.052,.182,.100),A(.45,.10,1),A(0,1,0),.016,.022,'gem','gold','oval',w='head')
    P+=sword(L=.82,wd=.040,kind='long',mat='steel',edge='edge',trim='gold',gemm='gem',g=.16,guard='swept',handle='leather');W='@weapon2'
    P+=[tube(cr([(0,-.06,.0),(0,.02,.012),(0,.075,.045),(0,.095,.09)],16),.019,'wood',raw_=True,k=9,w=W),lathe([(0,0),(.014,0),(.0135,.24),(.020,.262),(.021,.272),(.011,.272),(.010,.20),(0,.20)],'gold',20,o=(0,.110,.075),M=rotx(math.pi/2),w=W),lathe([(.0165,0),(.0165,.11),(.0,.11)],'metal',18,o=(0,.110,.075),M=rotx(math.pi/2),w=W),ball((0,-.072,-.004),.024,'gold',W,12)];ND['weapon']=wnode('R',False);ND['weapon2']=wnode('L',False);return P,M,ND
# ------------------------------------------------------------------ SSR: Celestine Vale, danh ca pha lê
PANE=('#e8c890','#f6c9dc','#cfe4fb','#d9cdf6','#c9f0e2','#fbe6c0','#f4d6ec')
@hero('F',('#fff6fb','#8ad8ff','#ffb0e0'),dict(c1='#a8e0ff',c2='#ffd8f0',hh=1.80),uni=1.07,shoulder=1.0,curlR=66,curlL=22)
def celestine(b,D):
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.96,browang=.10,tilt=.006,smile=.08),dict(iris='#6ac0ff',iris2='#ffffff',brow='#b08a90',line='#2a1420',lips='#d8607a',shad=.55,shadow='#d890b8',blush=.20,contour=.45,emit=1.2),'#fbe4da',main='#e8dcec',mainm=.55,mainr=.18,coat=1.,gold='#e8c890',goldr=.17,suit='#efe2ea',cloth='#f0dcec',lining='#cfe0f8',gem='#9ae4ff',glow='#e0f6ff',boot='#e6d6e4',glove='#f4e6ee',leather='#c8a8c0',silver=dict(c='#eef2ff',metal=1,rough=.12));glassy(M,D,'#d8f0ff',.34)
    tx(M,D,'pane',('#ffffff','#e8dcf4','#c8d8f4'),PANE,'glass',(9,12),rough=.10,sheen=0,coat=1.,emit=.22,ec='#bcd8ff');tx(M,D,'satin',('#fff4fa','#f6d8ea','#d8c8f0'),'#e8c890','dia',(12,16),lw=.03,k=.30,sheen=.8,rough=.42)
    P.append(bare(b,Lv,True,low=.022));P+=LS(bodice(b,'satin','gold',lac=False,off=.010,top=.040,gemm='gem',mid='pane',vneck=.028,fil=True,tw=.006));y=Lv['hip']+.052
    skirt(b,P,y,'pane','satin','gold',y1=-.02,ys=.02,full=True,back=.30,fl=.56,flS=.42,tw=.0085,nf=3.6);skirt(b,P,y+.004,'satin','lining','gold',y1=.42,ys=.52,back=.12,fl=.40,flS=.34,o=.028,tw=.0070,seed=21,tip=.18,fw=0)
    P+=belt(b,'satin','gold',gemm='gem',h=.034,y=y+.006,off=.040,size=(.024,.030),shape='drop');P+=neckguard(b,'gold','gold',h=.014,off=.004,fl=.002,gemm=None);p=T(np.array([0.]),np.array([Lv['neck']-.036]),.012)[0];P+=gem(p,A(0,.1,1),A(0,1,0),.011,.017,'gem','gold','drop',w='chest')
    P+=LS(collar(b,h=.23,a0=58,fl=.13,mat='pane',lin='pane',trim='gold',off=.024,pt=.09,tw=.0070,back=.05))
    for S in 'LR':
        P+=LS(bagsleeve(b,S,t0=.30,L=.44,D=.40,wd=.060,mat='satin',lin='lining',trim='gold',tw=.0055));P+=cuffs(b,S,'ua',((.24,.030),),'gold','gold',.005,gemm='gem');P+=arm(b,S,mat='gold',claw=0,spk=0,elbow=False,fil=True,gemm='gem',flare=.010,rere=False);P+=leg(b,S,mat='metal',trim='gold',knee=False,thigh=False,sab=True,heel=.062,point=1.2,flare=.012,gemm='gem')
        k=1 if S=='L' else -1;q,Sh=pauldron(b,[dict(r=(.082,.050,.066),el0=.30,el1=.92,az=70,pt=.26,flare=.04,nv=8,mat='pane',tw=.0055)],side=S,tilt=14,off=(-.006,.004,0));P+=q
    h=hairF(b,f,D,M,P,('#a05a5a','#e8a890','#fff0d8'),L=1.02,w=.0205,grav=.42,wave=.042,wf=2.6,streak=.22)
    P+=LS(crown(b,f,n=9,h=.062,r=.092,y=.128,mat='gold',trim='gold',gemm='gem',front=1.7,a=120,kind='spike',tilt=-14,band=.012,wid=.0070))
    for s_ in(1,-1):p=H+A(s_*.092,-.040,.018);P+=gem(p,A(s_*.3,0,1),A(0,1,0),.0085,.0200,'gem','gold','drop',w='head')
    W='@weapon';P+=staff(L=1.50,r=.0115,mat='gold',trim='gold',base=.68,rings=4);t0=.48
    for s_ in(1,-1):C=cr([(0,t0-.03,0),(s_*.055,t0+.02,0),(s_*.078,t0+.10,0),(s_*.074,t0+.26,0),(s_*.066,t0+.46,0)],40);P.append(tube(C,.0125,'silver',raw_=True,k=10,w=W,taper=lambda t:np.interp(t,[0,.1,.9,1],[.7,1,.92,.6])));P.append(spike(C[10:36]+A(s_*.014,0,0),.030,.010,'pane',edge='gold',n=26,ref=A(0,0,1),w=W,prof=PR([0,.2,.8,1],[.2,1,.8,0])))
    P+=gem(A(0,t0+.155,0),A(0,0,1),A(0,1,0),.026,.050,'gem','gold','drop',w=W);P+=gem(A(0,t0+.155,0),A(0,0,-1),A(0,1,0),.026,.050,'gem','gold','drop',w=W)
    for j in range(3):P.append(ring3(.044+.022*j,.0022,'glow',44,w=W,o=(0,t0+.155,0),M=rotx((j-1)*.5)))
    for i in range(6):
        W=f'@orb{i}';q=[];s=.92+.22*(i%3);q.append(spike([[0,-.110*s,0],[0,.0,0],[0,.125*s,0]],.046*s,.010,'pane',edge='gold',n=12,ref=A(0,0,1),w=W,prof=PR([0,.5,1],[0,1,0])));orb(P,ND,i,6,W,q,r=1.02,y=1.02,sp=.26,tilt=.14)
    ND['weapon']=wnode('R',True);return P,M,ND
# ------------------------------------------------------------------ SSR: Gideon Cross, người trừ tà
@hero('M',('#eef2ff','#ff3a3a','#8aa8ff'),dict(c1='#ff4a3a',c2='#e8eeff',hh=1.92),uni=1.09,shoulder=1.24,armT=1.06,curlR=70,curlL=30)
def gideon(b,D):
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.72,browang=.42,tilt=.004,browth=1.25),dict(iris='#7ab0ff',iris2='#f0f6ff',brow='#1c1816',line='#0a0808',lips='#a87064',shad=.5,shadow='#5a4444',blush=.03,contour=.8,emit=1.,beard=.55),'#e2c2aa',main='#2a2c36',mainm=.95,mainr=.28,gold='#c8ccd8',goldr=.20,suit='#101114',cloth='#121318',lining='#7a0f16',cape='#0e0f13',gem='#ff2a20',glow='#ff7a5a',boot='#0e0d0e',glove='#141214',leather='#1e1512',silver=dict(c='#d8dce8',metal=1,rough=.16),felt=dict(c='#0c0c10',rough=.75,sheen=.5),white=dict(c='#eeeae0',rough=.6),iron=dict(c='#4a4c58',metal=1,rough=.32),wood=dict(c='#2c140c',rough=.45,coat=.4),brass=dict(c='#d8a850',metal=1,rough=.22))
    tx(M,D,'coat',('#1a1b22','#121319','#0a0a0e'),'#3a3c48','cross',(14,18),k=.40,sheen=.35,rough=.40);tx(M,D,'stole',('#9a121c','#7a0c16','#5a0810'),'#e8c070','cross',(1.5,9),k=.95,sheen=.6,rough=.5);P.append(under(b))
    coat(b,P,'coat','lining','silver',.06,a0=7,open_=10,lapm='coat',tw=.0075,fl=.46,nf=3.4,flare=.02,cuffm='leather');P+=LS(collar(b,h=.115,a0=26,fl=.045,mat='coat',lin='lining',trim='silver',off=.030,pt=.03,tw=.006,back=.01));P+=neckguard(b,'coat','silver',h=.044,off=.012,fl=.002,gemm=None);P.append(plate(T.patch([(-8,Lv['neck']+.016),(0,Lv['neck']+.018),(8,Lv['neck']+.016)],[(-8,Lv['neck']-.012),(0,Lv['neck']-.014),(8,Lv['neck']-.012)],off=lambda u,v:.026),'white','white',tw=0,nu=8,nv=4,out=A(0,0,1),w='neck',name='tab'))
    P+=LS(mantle(b,L=.24,off=.044,mat='coat',lin='lining',trim='silver',n=1,tip=.02,flare=.10,a0=16,shape='flat',tw=.0070));y=Lv['hip']+.044
    for s_ in(1,-1):P+=panel(b,s_*6 if s_>0 else -24,24 if s_>0 else -6,Lv['sh']-.030,.46,wid=.72,tip=.05,flare=.14,nf=.8,amp=.006,seed=30+s_,off=.058,nu=14,nv=34,mat='stole',lin='lining',trim='brass',tw=.0060,w='body',shape='flat',uvs=(1,1))
    P+=belt(b,'leather','silver',gemm=None,h=.046,y=y,off=.046,studs=0);P+=crossp(T(np.array([0.]),np.array([y+.004]),.070)[0],.062,'silver','silver','hips');P+=crossp(T(np.array([0.]),np.array([Lv['chest']-.030]),.076)[0],.082,'silver','brass','chest')
    t=np.linspace(0,1,24)
    for a0,a1 in((-34,-10),(34,10)):P+=chainon(T(lerp(a0,a1*.1,t),lerp(Lv['sh']+.020,Lv['chest']+.020,t)-.010*np.sin(t*math.pi),.070),.018,.0032,.012,'silver',w='chest')
    for i in range(7):p=T(np.array([-78.+7.5*i]),np.array([y-.004]),.064)[0];P.append(lathe([(0,0),(.0082,0),(.0082,.034),(.0050,.044),(0,.046)],'brass',12,o=p-A(0,.018,0),w='hips'))
    for S in 'LR':P+=arm(b,S,mat='metal',claw=.006,spk=0,elbow=False,gemm='gem',flare=.014,rere=False,fil=True);P+=leg(b,S,mat='metal',trim='silver',knee=True,thigh=False,sab=True,kspike=.022,heel=.032,point=1.,flare=.014,gemm=None)
    hairM(b,f,D,M,P,('#0c0a0a','#2c2624','#9a9088'),L=.36,w=.0185,grav=.34,wave=.024,streak=.34,up=.30,back=-.75)
    P.append(plate(lambda u,v:H+np.stack([np.sin(u*2*math.pi)*(.096+.122*v)*(1+.02*np.cos(u*4*math.pi)),.122+.016*v**2*(1+1.6*np.abs(np.sin(u*2*math.pi))**3)-.012*v*np.cos(u*2*math.pi),np.cos(u*2*math.pi)*(.110+.122*v)-.012],-1),'felt','silver',tw=.0050,ht=.002,th=.0060,nu=84,nv=9,sides='b',out='y',back=True,backmat='felt',w='head',name='hat'))
    P.append(plate(lambda u,v:H+np.stack([np.sin(u*2*math.pi)*np.interp(v,[0,.55,.80,.92,1],[.099,.092,.080,.050,.0]),.120+np.interp(v,[0,.55,.80,.92,1],[0,.078,.098,.100,.092])-.012*np.interp(v,[.5,1],[0,1])*g_(np.sin(u*2*math.pi)*.08,.03),np.cos(u*2*math.pi)*np.interp(v,[0,.55,.80,.92,1],[.112,.104,.092,.060,.0])-.012],-1),'felt','silver',tw=0,th=.004,nu=48,nv=16,out='y',back=True,backmat='felt',w='head',name='crown'))
    a=np.linspace(0,2*math.pi,60);P.append(tube(np.stack([np.sin(a)*.101,np.full(60,.140),np.cos(a)*.114-.012],1)+H,.0110,'stole' if 0 else 'lining',raw_=True,k=7,flat=.4,w='head'));P+=crossp(H+A(0,.150,.106),.030,'silver','silver','head',gemm=None)
    W='@weapon';P+=[tube(cr([(0,-.075,0),(0,.0,.006),(0,.062,.034),(0,.080,.060)],16),.0195,'wood',raw_=True,k=10,w=W)]
    G=lambda y_,z_:A(0,y_,z_);P+=[lathe([(0,0),(.030,0),(.034,.008),(.034,.072),(.028,.084),(0,.084)],'iron',26,o=G(.112,.050),M=rotx(math.pi/2),w=W),lathe([(0,0),(.0185,0),(.0170,.02),(.0165,.40),(.0215,.420),(.0220,.440),(.011,.440),(.010,.36),(0,.36)],'metal',22,o=G(.128,.120),M=rotx(math.pi/2),w=W),lathe([(0,0),(.0120,0),(.0115,.36),(0,.36)],'silver',16,o=G(.094,.120),M=rotx(math.pi/2),w=W)]
    P+=crossp(G(.111,.36),.150,'silver','brass',W,M=np.array([[1,0,0],[0,0,1],[0,1,0]],float)@roty(0) if 0 else np.stack([A(1,0,0),A(0,0,1),A(0,1,0)],1)@np.eye(3),gemm='gem',th=.10)
    for i in range(6):a=i/6*2*math.pi;P.append(lathe([(0,0),(.0080,0),(.0080,.010),(0,.010)],'brass',10,o=G(.112+math.sin(a)*.021,.042) + A(math.cos(a)*.021,0,0),M=rotx(math.pi/2),w=W))
    # quan tài hình thánh giá đeo sau lưng, quấn xích
    W='@cross';o=A(0,Lv['chest']+.06,-.215);R_=rotz(.42);bx=lambda c,sx,sy,sz,m:P.append(xf(rbox_(sx,sy,sz,m,W),R_,o+R_@A(*c)))
    bx((0,-.06,0),.150,.98,.090,'wood');bx((0,.20,0),.56,.150,.088,'wood')
    for c,sx,sy in(((0,.425,0),.166,.022),((0,-.545,0),.166,.022),((.278,.20,0),.022,.166),((-.278,.20,0),.022,.166)):bx(c,sx,sy,.104,'silver')
    P+=crossp(o+R_@A(0,.20,-.052),.120,'silver','brass',W,M=R_@roty(math.pi))
    for y0,y1 in((-.40,-.16),(-.18,.06),(.34,.12)):t=np.linspace(0,1,15);C=np.stack([lerp(-.094,.094,t),lerp(y0,y1,t),-.058+.012*np.cos((t-.5)*math.pi)*-1],1);P+=chainon(C@R_.T+o,.030,.0055,.021,'iron',w=W)
    ND['cross']=dict(parent='chest',pivot=o.tolist());ND['weapon']=wnode('R',False);return P,M,ND
def rbox_(x,y,z,m,w,r=.012):
    """khối hộp bo cạnh"""
    from modern import rbox
    q=rbox(x,y,z,.0,r) if 0 else None;hx,hy,hz=x/2,y/2,z/2;n=9;u=np.linspace(0,2*math.pi,33)[:-1];se=lambda a,p:np.sign(np.cos(a))*abs(np.cos(a))**p;V=[]
    ys=[-hy,-hy+r*.3,-hy+r,hy-r,hy-r*.3,hy];ss_=[.0,1-r*.6/hx,1.,1.,1-r*.6/hx,.0];k=32;pts=np.stack([np.clip(np.cos(u)*2.2,-1,1),np.clip(np.sin(u)*2.2,-1,1)],1)
    rows=[]
    for yy,s_ in zip([-hy]+ys[1:5]+[hy],[.001]+[1-r*.5/hx,1.,1.,1-r*.5/hx]+[.001]):rows.append(np.stack([pts[:,0]*hx*s_,np.full(k,yy),pts[:,1]*hz*s_],1))
    V=np.vstack(rows);I=np.arange(len(rows)*k).reshape(len(rows),k);a_,b_=I[:-1],np.roll(I,-1,1)[:-1];c_,d_=np.roll(I,-1,1)[1:],I[1:];t=np.concatenate([np.stack([a_,c_,b_],-1).reshape(-1,3),np.stack([a_,d_,c_],-1).reshape(-1,3)]);nn=np.cross(V[t[:,1]]-V[t[:,0]],V[t[:,2]]-V[t[:,0]])
    if (nn*V[t[:,0]]).sum()<0:t=t[:,::-1]
    return Part(V,t,m,np.stack([V[:,0]*3,V[:,1]*3],1),w,name='box')
# ------------------------------------------------------------------ UR: Sabine Goldsands, nữ pharaoh
@hero('F',('#fff2d0','#ffc040','#2ab8d8'),dict(c1='#ffcc4a',c2='#5ae0f0',hh=1.80),uni=1.08,shoulder=1.05,curlR=54,curlL=20)
def sabine(b,D):
    def kohl(col,x,y,z,ax,fr,mix,mul):
        k=np.exp(-((y-.004-.10*(ax-.050))/.0022)**2)*smooth(.046,.052,ax)*smooth(.082,.070,ax);k=np.maximum(k,np.exp(-((ax-(.038+.55*(-.012-y)))/.0018)**2)*smooth(-.034,-.026,y)*smooth(-.008,-.014,y));k=(k*(z>-.03))[...,None];return col*(1-k)+np.array([.03,.10,.13])*k
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.86,browang=.28,tilt=.012,smile=.05),dict(iris='#2ad0d8',iris2='#fff0a0',brow='#0c0a0c',line='#050406',lips='#a84a34',shad=.95,shadow='#1a6a7a',blush=.06,contour=.6,emit=1.6,fn=kohl),'#b87a4c',main='#d8a840',mainm=1,mainr=.20,gold='#ffd068',goldr=.15,suit='#e6d8b8',cloth='#f2e8d0',lining='#d8a848',gem='#1ac8d8',glow='#ffe08a',boot='#c89838',glove='#b87a4c',leather='#1a4a7a',lapis=dict(c='#12348a',metal=.2,rough=.22,coat=1.),carn=dict(c='#b8361a',metal=.1,rough=.25,coat=1.),sun=dict(c='#ffb020',metal=.6,rough=.2,emit=1.2,ec='#ff8a10'))
    tx(M,D,'linen',('#fffaf0','#f2e4c6','#e0c88e'),'#d8a848','stripe',(26,1),lw=.05,k=.45,sheen=.5,rough=.55);tx(M,D,'inl',('#164a9a','#1aa0a8','#c8481c','#164a9a'),'#ffd070','inlay',(22,4),k=1.,metal=.35,rough=.22,coat=1.);tx(M,D,'isis',('#1a56a8','#1fa8b0','#ffd068','#b8401c'),'#ffe0a0','feath',(9,7),lw=.07,k=.95,sheen=.6,rough=.4)
    P.append(bare(b,Lv,True,low=.034,mid=False));P+=LS(bodice(b,'linen','gold',lac=False,off=.010,top=.036,gemm='gem',mid='inl',vneck=.034,fil=True,tw=.0065))
    for j,(L,o,m) in enumerate(((.175,.030,'inl'),(.115,.040,'metal'),(.070,.048,'inl'))):P+=LS(mantle(b,L=L,off=o,mat=m,lin='gold',trim='gold',n=1,tip=.0,flare=.03,a0=0,shape='flat',tw=.0060))
    p=T(np.array([0.]),np.array([Lv['chest']+.030]),.052)[0];P+=gem(p,A(0,.1,1),A(0,1,0),.024,.030,'gem','gold','oval',w='chest')
    for s_ in(1,-1):
        for i in range(6):a_=(18-14*i)*D2;d=A(s_*math.cos(a_),math.sin(a_),0);L=.115-.011*i;q=[p+d*t+A(0,0,-.35*t*t/.1*.6) for t in(.026,L*.55,L)];P.append(spike(q,.0105,.0040,('lapis','sun','carn')[i%3],edge='gold',n=9,ref=A(0,0,1),w='chest',prof=PR([0,.3,.8,1],[.5,.9,1,0])))
    y=Lv['hip']+.050;skirt(b,P,y,'linen','linen','gold',y1=-.02,ys=.04,back=.22,fl=.40,flS=.24,tw=.0070,nf=4.5,tip=.06,fw=17,fmat='inl',fy=.18,shape='flat');P+=belt(b,'metal','gold',gemm='gem',h=.046,y=y+.004,off=.034,size=(.034,.028),shape='oval')
    for s_ in(1,-1):P+=tasset(b,s_*40,y-.004,L=.30,wd=15,mat='inl',trim='gold',off=.040,flare=.20,fil=False,tw=.0060)
    for S in 'LR':
        P+=cuffs(b,S,'ua',((.46,.070),),'inl','gold',.006,gemm='gem');P+=arm(b,S,mat='inl',trim='gold',claw=.022,spk=0,elbow=False,fil=False,gemm='gem',flare=.012,rere=False,glove='gold');P+=leg(b,S,mat='metal',trim='gold',knee=True,thigh=False,sab=True,kspike=.014,heel=.052,point=1.,flare=.010,gemm='gem');P+=LS(bagsleeve(b,S,t0=.34,L=.62,D=.46,wd=.050,mat='isis',lin='isis',trim='gold',tw=.0065))
    h=hairF(b,f,D,M,P,('#030305','#0c0c12','#1e2a3a'),L=.42,w=.0185,grav=.50,wave=.0,side=((.060,.26,.0165),(.068,.28,.0175),(.076,.30,.0175)),bang='blunt',up=.30,back=-.25,streak=.14)
    a=np.linspace(-180,180,90);C=np.array([h.scalp(x,43-24*(abs(x)/180)**1.2,.016)[0] for x in a]);P.append(tube(C,.0135,'gold',raw_=True,k=8,flat=.40,w='head'));P.append(tube(C+A(0,.0,0)+nrm(C-H-A(0,.06,0))*.004,.0050,'lapis',raw_=True,k=6,w='head'))
    for s_ in(1,-1):
        for j in range(4):
            for q_ in range(5):P.append(lathe([(0,0),(.0088,.002),(.0088,.012),(0,.014)],'gold' if q_%2==0 else 'lapis',10,o=H+A(s_*(.103+.004*j),.030-.060*q_,.060-.034*j),w='head'))
        C=cr([H+A(s_*.018,.176,.076),H+A(s_*.075,.215,.070),H+A(s_*.112,.290,.060),H+A(s_*.092,.375,.052),H+A(s_*.060,.418,.048)],36);P.append(spike(C,.0170,.0150,'gold',edge='gold',n=36,ref=A(0,0,1),w='head',prof=PR([0,.1,.5,1],[.9,1,.72,0])))
    P.append(lathe([(0,.012),(.040,.011),(.058,.006),(.060,0),(.058,-.006),(.040,-.011),(0,-.012)],'sun',40,o=H+A(0,.300,.064),M=rotx(math.pi/2),w='head'));P.append(ring3(.062,.0045,'gold',50,w='head',o=H+A(0,.300,.064)));P+=gem(H+A(0,.196,.098),A(0,.2,1),A(0,1,0),.0120,.0170,'gem','gold','drop',w='head')
    W='@weapon';P+=staff(L=1.66,r=.0125,mat='gold',trim='gold',base=.6145,rings=6);t0=.64
    P.append(lathe([(0,.018),(.075,.016),(.098,.008),(.100,0),(.098,-.008),(.075,-.016),(0,-.018)],'sun',44,o=A(0,t0+.150,0),M=rotx(math.pi/2),w=W));P.append(ring3(.104,.0075,'gold',60,w=W,o=(0,t0+.150,0)))
    for s_ in(1,-1):
        C=cr([(s_*.012,t0-.02,0),(s_*.095,t0+.015,0),(s_*.158,t0+.120,0),(s_*.140,t0+.240,0),(s_*.088,t0+.315,0)],36);P.append(spike(C,.0210,.0135,'gold',edge='gold',n=36,ref=A(0,0,1),w=W,prof=PR([0,.15,.6,1],[.8,1,.7,0])))
        for i in range(5):a_=(-6-24*i)*D2;d=A(s_*math.cos(a_),math.sin(a_),0);P.append(spike([A(0,t0-.03,0)+d*.02,A(0,t0-.03,0)+d*(.10-.008*i),A(0,t0-.03,0)+d*(.190-.020*i)],.0165,.0060,('lapis','sun','carn')[i%3],edge='gold',n=10,ref=A(0,0,1),w=W,prof=PR([0,.35,.85,1],[.4,.9,1,0])))
    ND['weapon']=wnode('R',True);return P,M,ND
# ------------------------------------------------------------------ UR: Cyrus Blackmore, đại kiện tướng cờ
def split(P,mp,m0=0.):
    """đổi chất liệu nửa thân bên trái"""
    for p in P:
        if isinstance(p,(list,tuple)):split(p,mp);continue
        c=p.v[p.t].mean(1)[:,0]>m0;q=np.asarray(p.m,object) if not isinstance(p.m,str) else np.array([p.m]*len(p.t),object);p.m=np.array([mp.get(a,a) if k else a for a,k in zip(q,c)],object)
def piece(W,kind,o=(0,0,0),s=1.,m='ebony',t='gold'):
    base=[(0,0),(.100,.0),(.104,.012),(.100,.030),(.082,.040),(.084,.052),(.066,.066),(.046,.110)];o=A(*o);L=lambda pr,mt=m:lathe([(a*s,y*s) for a,y in pr],mt,32,o=o,w=W);R=lambda r,y,q=.006:ring3(r*s,q*s,t,36,w=W,o=o+A(0,y*s,0),M=rotx(math.pi/2));P=[R(.100,.022),R(.070,.060,.005)]
    if kind=='rook':P+=[L(base+[(.042,.210),(.050,.240),(.070,.252),(.074,.268),(.074,.330),(.056,.330),(.054,.292),(0,.290)]),R(.062,.248)]+[xf(rbox_(.030*s,.040*s,.022*s,m,W),roty(a),o+A(math.sin(a)*.064*s,.345*s,math.cos(a)*.064*s)) for a in np.arange(6)/6*2*math.pi]
    if kind=='bishop':P+=[L(base+[(.038,.230),(.034,.262),(.058,.274),(.044,.290),(.056,.330),(.050,.372),(.024,.414),(0,.424)]),ball(o+A(0,.436*s,0),.016*s,t,W,14),R(.050,.276),spike([o+A(-.020*s,.330*s,.050*s),o+A(.004*s,.356*s,.050*s),o+A(.026*s,.384*s,.040*s)],.006*s,.012*s,t,n=8,ref=A(0,0,1),w=W,prof=PR([0,.5,1],[.4,1,.4]))]
    if kind=='queen':P+=[L(base+[(.040,.270),(.034,.330),(.062,.344),(.048,.358),(.044,.380),(.074,.440),(.060,.440),(.040,.424),(0,.432)]),R(.054,.346),ball(o+A(0,.456*s,0),.020*s,t,W,14)]+[ball(o+A(math.sin(a)*.068*s,.448*s,math.cos(a)*.068*s),.0095*s,t,W,10) for a in np.arange(8)/8*2*math.pi]
    if kind=='king':P+=[L(base+[(.042,.280),(.036,.340),(.066,.354),(.050,.370),(.046,.390),(.066,.446),(.052,.462),(.020,.474),(0,.478)]),R(.058,.356),R(.064,.446,.005)]+crossp(o+A(0,.545*s,0),.062*s,t,t,W,gemm=None,th=.20)
    if kind=='knight':
        P+=[L(base+[(.056,.128),(.050,.140),(0,.142)]),R(.056,.128)];S=[((0,.130,-.020),.052,.040),((0,.200,-.034),.050,.036),((0,.270,-.026),.046,.032),((0,.330,.004),.044,.030),((0,.350,.044),.036,.027),((0,.322,.086),.026,.022),((0,.296,.112),.020,.018)]
        C=cr([a for a,_,_ in S],40);q=np.linspace(0,1,len(S));r1=[a for _,a,_ in S];r2=[a for *_,a in S];P.append(tube(np.asarray(C)*s+o,.046*s,m,raw_=True,k=14,w=W,taper=lambda u:np.interp(u,q,r1)/.046))
        for sg in(1,-1):P+=[spike([o+A(sg*.018,.352,.010)*s,o+A(sg*.026,.392,-.002)*s,o+A(sg*.022,.428,-.004)*s],.013*s,.009*s,m,edge=t,n=8,ref=A(0,0,1),w=W,prof=PR([0,.3,1],[1,.9,0])),ball(o+A(sg*.032,.336,.052)*s,.0075*s,t,W,8)]
        for i in range(7):y=.170+.030*i;P.append(spike([o+A(0,y,-.066+.010*(i>3))*s,o+A(0,y+.018,-.092+.012*(i>4)*2)*s,o+A(0,y+.006,-.106+.016*(i>4)*2)*s],.020*s,.010*s,t if i%2 else m,n=8,ref=A(1,0,0),w=W,prof=PR([0,.4,1],[1,.8,0])))
    return P
@hero('M',('#ffffff','#ffd98a','#9ab0ff'),dict(c1='#f4e6c0',c2='#ffffff',hh=1.86),uni=1.06,shoulder=1.20,curlR=62,curlL=26)
def cyrus(b,D):
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.76,browang=.36,tilt=.008,smile=.04),dict(iris='#e8c060',iris2='#ffffff',brow='#1a1614',line='#0c0a0a',lips='#a8706a',shad=.55,shadow='#6a5a6a',blush=.02,contour=.7,emit=1.4),'#f2e0d6',main='#14141a',mainm=.6,mainr=.18,coat=1.,gold='#ffd27a',goldr=.17,suit='#121216',cloth='#15151b',lining='#e8e0d0',gem='#fff0c0',glow='#ffe6a8',boot='#0e0e12',glove='#f0ece4',leather='#18161a',ebony=dict(c='#0c0c12',metal=.1,rough=.14,coat=1.),ivory=dict(c='#efe6d4',metal=.05,rough=.20,coat=1.),metal2=dict(c='#ece4d4',metal=.35,rough=.18,coat=1.),boot2=dict(c='#e6dece',rough=.3,coat=.5),suit2=dict(c='#e8e2d6',rough=.5),white=dict(c='#f4f0e8',rough=.6,sheen=.4),glove2=dict(c='#16161c',rough=.4))
    tx(M,D,'coat',('#1c1c24','#13131a','#0b0b10'),'#caa050','cross',(12,16),k=.30,sheen=.5,rough=.48);tx(M,D,'coat2',('#fbf6ec','#efe7d8','#d6cab4'),'#c89a48','cross',(12,16),k=.35,sheen=.5,rough=.48);tx(M,D,'chk',('#f0e8da','#e6dccb'),'#15151b','check',(14,14),k=1.,rough=.35,coat=.4,sheen=.2)
    B=[under(b)];q,_=shirt(b,'white',off=.012,seed=6,blouse=.004);P+=q;P+=jacket(b,'chk','gold',a0=3,open_=2,off=.0155,tw=.005,lap=False,ybot=Lv['hip']+.03,name='vest');coat(b,B,'coat','chk','gold',.10,a0=26,open_=10,lapm='coat',tw=.0085,fl=.46,nf=3.2,flare=.02,cuffm='metal')
    for i,(L,wd) in enumerate(((.15,.030),(.11,.036))):p=T(np.array([0.]),np.array([Lv['neck']-.012]),.032+.008*i)[0];C=cr([p,p+A(0,-L*.4,.024),p+A(0,-L,.010)],14);P.append(tube(C,wd,'white',raw_=True,k=9,flat=.18,w='chest',taper=lambda t:np.interp(t,[0,.3,1],[.4,.85,1.1])))
    P+=neckguard(b,'white','gold',h=.040,off=.012,fl=.002,gemm=None);p=T(np.array([0.]),np.array([Lv['neck']-.018]),.052)[0];P+=gem(p,A(0,.1,1),A(0,1,0),.014,.016,'gem','gold','rhomb',w='chest');P+=LS(collar(b,h=.13,a0=40,fl=.055,mat='coat',lin='chk',trim='gold',off=.032,pt=.05,tw=.0065,back=.01)) if 0 else [];B+=LS(collar(b,h=.13,a0=40,fl=.055,mat='coat',lin='chk',trim='gold',off=.032,pt=.05,tw=.0065,back=.01))
    y=Lv['hip']+.044;P+=belt(b,'leather','gold',gemm='gem',h=.034,y=y,off=.030,size=(.024,.024),shape='rhomb')
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.4,'sh'+S:.6};q,Sh=pauldron(b,[dict(r=(.104,.086,.094),el0=.44,el1=1.05,az=74,pt=.20,flare=.05,nv=8),dict(r=(.106,.096,.104),el0=.10,el1=.72,az=80,pt=.26,flare=.08,up=.018,nv=9,tw=.009)],side=S,tilt=12,off=(-.004,.004,0));B+=q
        p=Sh(np.array([0.]),np.array([.30]),(.106,.096,.104),.016)[0];B+=xf(piece('chest','rook' if k>0 else 'rook',(0,0,0),.24),align(nrm(Sh.X*.35+Sh.Y)),p);[setattr(q_,'w',w) for q_ in B[-1:]]
        B+=arm(b,S,mat='metal',claw=.004,spk=0,elbow=True,gemm='gem',flare=.014,rere=False,sp=.02);B+=leg(b,S,mat='metal',trim='gold',knee=True,thigh=True,sab=True,kspike=.016,heel=.030,point=1.,flare=.012,gemm='gem')
    split(B,{'coat':'coat2','metal':'metal2','boot':'boot2','suit':'suit2','glove':'glove2','ebony':'ivory'});P+=B
    HP=[];M2={};hairM(b,f,D,M,HP,('#060608','#17171f','#5a5a70'),L=.34,w=.0185,grav=.30,wave=.010,up=.62,back=-.95,streak=.22);M['hairw']=hair_mat('hairw',hair_tex(D+'/hairw.png','#a8a0a0','#ece6e0','#ffffff',streak=.22));split(HP,{'hair':'hairw'},.004);P+=HP
    P+=LS(crown(b,f,n=7,h=.050,r=.088,y=.142,mat='gold',trim='gold',gemm='gem',front=1.35,a=178,kind='spike',tilt=-6,band=.018,wid=.0095));P+=crossp(H+A(0,.262,.086),.030,'gold','gold','head',gemm=None,th=.2)
    W='@weapon';P+=[lathe([(0,-1.06),(.0085,-1.06),(.0110,-1.03),(.0125,.06),(0,.06)],'ebony',16,w=W),lathe([(0,-1.080),(.013,-1.076),(.014,-1.03),(0,-1.03)],'gold',14,w=W)];P+=piece(W,'king',(0,.045,0),.40,'ivory','gold');P.append(ring3(.0150,.0045,'gold',22,w=W,o=(0,-.02,0),M=rotx(math.pi/2)))
    for i,(k,m) in enumerate((('knight','ebony'),('bishop','ivory'),('queen','ebony'),('rook','ivory'))):W=f'@orb{i}';orb(P,ND,i,4,W,piece(W,k,(0,-.16,0),.70,m,'gold'),r=1.02,y=1.12,sp=.30,tilt=.12)
    ND['weapon']=wnode('R',True);return P,M,ND
# ------------------------------------------------------------------ EX: Evangeline Marrow, nữ hoàng con rối
def bighand(W,k,s=1.):
    """bàn tay rối khổng lồ: lòng bàn tay sứ, đốt ngón cầu vàng, dây tơ đỏ"""
    P=[];o=A(0,0,0);pl=lathe([(0,-.030),(.055,-.028),(.082,-.012),(.086,.004),(.070,.020),(0,.026)],'porc',34,w=W);pl.v=pl.v*A(1.05,1.,1.25);P.append(pl);P.append(ring3(.072,.0045,'gold',40,w=W,o=(0,.012,0),M=rotx(math.pi/2)@np.diag([1.05,1.25,1.])));P+=[lathe([(0,0),(.034,0),(.040,.012),(.038,.050),(.046,.070),(.040,.078),(0,.080)],'gold',26,o=A(0,.004,-.092),M=rotx(-1.35),w=W),ball(A(0,.012,-.085),.034,'porc',W,18)]
    F=[(-.066,.070,.86,-.30),(-.024,.098,1.0,-.10),(.022,.100,.98,.08),(.064,.078,.80,.26)]
    for i,(x,z,L,sp_) in enumerate(F+[(.088*1,-.010,.78,1.15)]):
        x*=k;sp_*=k;p=A(x,-.004,z);d=nrm(A(math.sin(sp_)*.9,-.05,math.cos(sp_)));P.append(ball(p,.0185,'gold',W,14))
        for j,(l,r,dr) in enumerate(((.082,.0185,.42),(.062,.0165,.62),(.050,.0140,.55))):
            q=p+d*l*L;c=np.linspace(0,1,9)[:,None]*(q-p)+p;P.append(tube(c,r,'porc',raw_=True,k=12,w=W,taper=lambda t:np.interp(t,[0,.12,.5,.9,1],[.55,.95,.86,.95,.50])));P.append(ball(q,r*.92,'gold' if j<2 else 'porc',W,12));p=q;d=nrm(d+A(0,-dr,0))
        t=np.linspace(0,1,16);C=np.stack([p[0]+.02*np.sin(t*4+i)*t,p[1]-t*(.62+.05*i),p[2]+.02*np.cos(t*5+i*2)*t],1);P.append(tube(C,.0030,'thread',raw_=True,k=5,w=W,taper=lambda t:1-.4*t))
    P+=gem(A(0,.026,.004),A(0,1,0),A(0,0,1),.026,.032,'gem','gold','oval',w=W)
    for q in P if 0 else []:pass
    return xf([x for y in P for x in(y if isinstance(y,list) else [y])],None,(0,0,0),s)
@hero('F',('#fff2f4','#ff2a5a','#b07aff'),dict(c1='#ff3a62',c2='#ffd0da',hh=1.82),uni=1.07,shoulder=.98,curlR=40,curlL=30)
def evangeline(b,D):
    def seam(col,x,y,z,ax,fr,mix,mul):
        k=np.exp(-((ax-.0215-.05*np.maximum(0,-.070-y))/.0008)**2)*smooth(-.118,-.110,y)*smooth(-.046,-.056,y)*.85;k=np.maximum(k,smooth(1.08,.92,np.abs(ax-.052)/.0046+np.abs(y+.034)/.0105));k=np.maximum(k,.8*np.exp(-((ax-.052)/.0007)**2)*smooth(-.070,-.062,y)*smooth(-.040,-.046,y));k=(k*(z>-.02))[...,None];return col*(1-k)+np.array([.55,.03,.10])*k
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=1.02,browang=.14,tilt=.004,smile=.10),dict(iris='#ff3a62',iris2='#ffe0ea',brow='#7a5a3a',line='#1a060c',lips='#c0102e',shad=.75,shadow='#b0607a',blush=.30,contour=.35,emit=1.8,fn=seam),'#fbeeea',main='#1a0a12',mainm=.7,mainr=.18,coat=1.,gold='#f0c070',goldr=.17,suit='#14080e',cloth='#1a0a12',lining='#a80e2c',gem='#ff1a44',glow='#ff5a7a',boot='#1a080e',glove='#fbeeea',leather='#240a12',porc=dict(c='#fbf0ea',rough=.16,coat=1.,spec=.6),thread=dict(c='#ff2a4a',rough=.4,emit=3.2,ec='#ff1a3a'),white=dict(c='#f6f0ee',rough=.62,sheen=.5))
    tx(M,D,'velv',('#2a0c18','#1c0810','#10040a'),'#c01a3a','dia',(10,13),lw=.05,k=.55,sheen=1.,rough=.52);tx(M,D,'cri',('#b0122e','#8a0c22','#5a0616'),'#f0c070','rose',(7,8),lw=.06,k=.55,sheen=.9,rough=.45)
    P.append(bare(b,Lv,True,low=.026));P+=LS(bodice(b,'velv','gold',lac=True,off=.011,top=.044,gemm='gem',mid='cri',vneck=.024,fil=True,tw=.0065));y=Lv['hip']+.056
    skirt(b,P,y,'cri','lining','gold',y1=-.02,ys=.0,full=True,back=.28,fl=.66,flS=.56,tw=.0085,nf=4.2,amp=.026);skirt(b,P,y+.002,'velv','cri','gold',y1=.24,ys=.34,back=.18,fl=.56,flS=.50,o=.030,tw=.0085,seed=31,tip=.16,nf=3.4)
    P+=LS(mantle(b,y0=y+.004,L=.17,off=.052,mat='white',lin='white',trim='gold',n=14,tip=.02,flare=.16,a0=0,shape='point',w='hips',tw=.005)) if 0 else [];P+=belt(b,'velv','gold',gemm='gem',h=.036,y=y+.008,off=.046,size=(.030,.034),shape='drop');P+=ruff(b,Lv['neck']+.004,r1=.074,n=24,amp=.012,drop=.010,mat='white',trim='gold');P+=neckguard(b,'velv','gold',h=.020,off=.006,fl=.0,gemm='gem')
    for S in 'LR':
        k=1 if S=='L' else -1;L=b.limbs['ua'+S];F=b.limbs['fa'+S];sh=b.j['sh'+S];el=b.j['el'+S];d=nrm(el-sh)
        P+=[ball(sh+d*.030,.047,'porc','sh'+S,22),ring3(.047,.0040,'gold',34,w='sh'+S,o=sh+d*.052,M=align(d)@rotx(math.pi/2)),ball(el,.0375,'porc','el'+S,20),ring3(.0375,.0036,'gold',30,w='sh'+S,o=el-d*.016,M=align(d)@rotx(math.pi/2)),ring3(.0375,.0036,'gold',30,w='el'+S,o=el+d*.018,M=align(d)@rotx(math.pi/2))]
        P+=LS(bagsleeve(b,S,t0=.42,L=.34,D=.36,wd=.058,mat='velv',lin='cri',trim='gold',tw=.0060));P+=cuffs(b,S,'ua',((.40,.030),),'velv','gold',.007,gemm='gem');P+=arm(b,S,mat='gold',claw=.012,spk=0,elbow=False,cuff=False,fil=False,gemm='gem',rere=False,glove='porc');P+=leg(b,S,mat='metal',trim='gold',knee=False,thigh=False,sab=True,heel=.062,point=1.2,flare=.010,gemm='gem')
    from types import SimpleNamespace as NS_;from cut import cut
    h=cut(NS_(b=b,f=f,M=M,D=D,P=P),('#7a4c1c','#dca858','#fff0c0'),[
        dict(n=19,az=(70,290),e0=40,e1=-14,w=.0205,out=.018,L=.66,g=.46,lift=.10,wave=.040,bk=-.40),
        dict(n=17,az=(60,300),e0=62,e1=2,w=.0210,out=.026,L=.50,g=.44,lift=.16,wave=.040,bk=-.36),
        dict(n=15,az=(52,308),e0=88,e1=12,w=.0215,out=.032,L=.34,g=.44,lift=.16,wave=.034,bk=-.30)],
        [(k*a,k*x,k*x2,y_,w_) for k in(1,-1) for a,x,x2,y_,w_ in((60,.082,.104,-.190,.0170),(48,.073,.092,-.110,.0165),(35,.054,.068,.046,.0150),(22,.035,.045,.056,.0150),(9,.013,.018,.062,.0145))],line='fem',seed=6,streak=.24)
    P+=[setattr(q,'w','head') or q for q in xf(LS(crown(b,f,n=7,h=.062,r=.052,y=.0,mat='gold',trim='gold',gemm='gem',front=1.2,a=180,kind='spike',tilt=0,band=.014,wid=.0085)),None,(0,0,0))] if 0 else []
    o=H+A(.046,.170,.030);R_=rotz(-.30)@rotx(-.10)
    P.append(xf(lathe([(0,.0),(.088,.0),(.094,.004),(.088,.010),(.052,.012),(.050,.070),(.054,.076),(.048,.080),(0,.078)],'velv',36,w='head'),R_,o));P.append(xf(ring3(.0525,.0055,'gold',36,w='head',o=(0,.018,0),M=rotx(math.pi/2)),R_,o));P.append(xf(ring3(.092,.0038,'gold',44,w='head',o=(0,.004,0),M=rotx(math.pi/2)),R_,o))
    for i in range(6):a=i/6*2*math.pi;d=A(math.sin(a),0,math.cos(a));P.append(xf(spike([d*.050+A(0,.074,0),d*.052+A(0,.092,0),d*.054+A(0,.112,0)],.0085,.0050,'gold',n=8,ref=d,w='head',prof=PR([0,.3,1],[1,.9,0])),R_,o))
    P+=xf(rose(A(-.044,.030,.034),A(-.5,.5,.8),.030,'rosep','rosep',w='head'),R_,o);M['rosep']=pmat('rosep','#c0102e',0,.42,sheen=.8)
    W='@weapon';bar=lambda a,L:P.extend([xf(rbox_(L,.020,.026,'ebon',W),roty(a),A(0,.02,0))]+[xf(q,roty(a),A(0,.02,0)) for s_ in(1,-1) for q in(ball(A(s_*L/2,0,0),.0165,'gold',W,12),ring3(.0165,.0030,'gold',18,w=W,o=A(s_*(L/2-.03),0,0),M=roty(math.pi/2)))]);M['ebon']=pmat('ebon','#1c0a10',.1,.18,coat=1.)
    bar(0.,.40);bar(math.pi/2,.28);bar(math.pi/4,.20);P+=grip(.12,.0140,'leather','gold',pommel='gem');P+=gem(A(0,.036,0),A(0,1,0),A(0,0,1),.018,.022,'gem','gold','oval',w=W)
    for i,(x,z) in enumerate(((.19,0),(-.19,0),(0,.13),(0,-.13),(.07,.07))):t=np.linspace(0,1,18);P.append(tube(np.stack([x+.03*np.sin(t*3.5+i),.012-t*(.52+.06*i),z+.03*np.cos(t*3.1+i)-.03],1),.0026,'thread',raw_=True,k=5,w=W))
    for k in(1,-1):
        W='@hand'+('L' if k>0 else 'R');o=A(k*.66,Lv['chest']+.42,-.06);P+=xf(bighand(W,k,2.35),rotz(k*-.16)@rotx(.30)@roty(k*.18),o);ND[W[1:]]=dict(parent='root',at=[0,0,0],pivot=o.tolist(),anim='orbit',i=0,n=1,r=0,y=0,sp=0) if 0 else dict(parent='chest',pivot=(o+A(0,.10,-.2)).tolist(),anim='limb',side=k,i=k+2,ax=.30,sp=.16)
    ND['weapon']=wnode('R',False);return P,M,ND
# ------------------------------------------------------------------ SX: Helianthe Everdawn, nữ đế ngàn mặt trời
def corona(W,r0,r1,n,mat,o=(0,0,0),seed=1,wd=.13,amp=.30,z=0.,sw=1.):
    """vành lửa mặt trời: từng lưỡi cong mềm, dài ngắn xen kẽ"""
    r=np.random.default_rng(seed);P=[];o=A(*o)
    for i in range(n):
        a=i/n*2*math.pi+r.uniform(-.04,.04);L=(r1-r0)*(1. if i%3==0 else .72 if i%3==1 else .52)*r.uniform(.88,1.1);pt=lambda q,b:o+A(math.sin(a+b)*(r0+L*q),math.cos(a+b)*(r0+L*q),z);C=cr([pt(-.06,0),pt(.30,amp*.35*sw),pt(.66,amp*.30*sw),pt(1.,amp*1.05*sw)],14);P.append(spike(C,wd*(.9 if i%3==0 else .7),.010,mat,n=14,ref=A(0,0,1),w=W,prof=PR([0,.22,.6,1],[.85,1,.62,0])))
    return P
@hero('F',('#fff4dc','#ffb02a','#ff4a1a'),dict(c1='#ffc040',c2='#fff4c8',hh=1.86),uni=1.10,shoulder=1.04,curlR=50,curlL=18)
def helianthe(b,D):
    def suns(col,x,y,z,ax,fr,mix,mul):
        k=smooth(1.10,.90,np.hypot(x/.0062,(y-.086)/.0062));a_=np.arctan2(x,y-.086);R=np.hypot(x,y-.086);k=np.maximum(k,smooth(.0009,.0,np.abs(R-.0088)))
        for i in range(8):q=i*math.pi/4;d=np.abs(np.sin(a_-q))*R;k=np.maximum(k,smooth(.0010,.0003,d)*(np.cos(a_-q)>0)*smooth(.0105,.0115,R)*smooth(.0200 if i%2==0 else .0155,.0170 if i%2==0 else .0135,R))
        k=np.maximum(k,.9*np.exp(-((y+.030-.20*(ax-.055))/.0016)**2)*smooth(.034,.042,ax)*smooth(.078,.066,ax));k=(k*(z>-.02))[...,None];return col*(1-k)+np.array([1.,.62,.14])*k
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.88,browang=.24,tilt=.011,smile=.05),dict(iris='#ff9a1a',iris2='#fffbd0',brow='#8a3a10',line='#2a0c04',lips='#c8402a',shad=.85,shadow='#ff8a3a',blush=.14,contour=.5,emit=3.0,fn=suns),'#f2c69c',main='#f4ead8',mainm=.45,mainr=.16,coat=1.,gold='#ffc84a',goldr=.13,suit='#f0e4cc',cloth='#fff2dc',lining='#ff8a1a',cape='#c83a10',gem='#ff6a10',gemk=2.6,glow='#ffd060',boot='#e8d8b8',glove='#f2c69c',leather='#d8a050',flA=dict(c='#ff8a1a',rough=.4,emit=2.4,ec='#ff5a08'),flB=dict(c='#ffd86a',rough=.4,emit=3.2,ec='#ffb020'),sunm=dict(c='#fff2b0',rough=.4,emit=5.5,ec='#ffc040'))
    tx(M,D,'ivry',('#fffdf6','#fff0d4','#ffd89a'),'#ffb83a','sun',(7,10),lw=.05,k=.75,sheen=.8,rough=.40);tx(M,D,'dawn',('#ffcf6a','#ff8a2a','#d8380e','#8a1408'),'#ffe6a0','sun',(6,9),lw=.05,k=.70,sheen=.9,rough=.42,emit=.10,ec='#ff5a10')
    P.append(bare(b,Lv,True,low=.026));P+=LS(bodice(b,'metal','gold',lac=False,off=.011,top=.046,gemm=None,mid='dawn',vneck=.026,fil=True,tw=.0072));y=Lv['hip']+.054
    p=T(np.array([0.]),np.array([Lv['chest']+.012]),.030)[0];P+=corona('chest',.022,.060,16,'gold',p,2,.0075,.10);P+=gem(p,A(0,.05,1),A(0,1,0),.021,.021,'gem','gold','oval',w='chest')
    skirt(b,P,y,'dawn','ivry','gold',y1=-.03,ys=.02,back=.40,fl=.62,flS=.46,tw=.0095,nf=3.8,amp=.024,tip=.16);skirt(b,P,y+.003,'ivry','lining','gold',y1=.26,ys=.40,back=.18,fl=.50,flS=.40,o=.030,tw=.0085,seed=41,tip=.18,fw=16,fmat='dawn',fy=.22)
    P+=belt(b,'metal','gold',gemm='gem',h=.044,y=y+.006,off=.046,size=(.032,.034),shape='oval')
    for s_ in(1,-1):
        for a_,L in((34,.22),(64,.28)):P+=tasset(b,s_*a_,y-.002,L=L,wd=16,off=.050,flare=.24,mat='metal',tw=.0065,gemm='gem')
    P+=LS(collar(b,h=.20,a0=66,fl=.15,mat='ivry',lin='dawn',trim='gold',off=.026,pt=.10,tw=.0080,back=.05))
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.4,'sh'+S:.6};q,Sh=pauldron(b,[dict(r=(.104,.082,.092),el0=.46,el1=1.05,az=74,pt=.28,flare=.06,nv=8),dict(r=(.106,.094,.102),el0=.10,el1=.76,az=80,pt=.38,flare=.12,up=.040,nv=10,tw=.0085,fil=baroque(.5,.55,.36,asp=1.8),fr=.0020)],side=S,tilt=14,off=(-.006,.006,0));P+=q
        p=Sh(np.array([0.]),np.array([.42]),(.106,.094,.102),.014)[0];P+=gem(p,nrm(Sh.X*.4+Sh.Y),Sh.X,.015,.022,'gem','gold','drop',w=w)
        for i,az in enumerate((-44,-22,0,22,44)):p=Sh(np.array([az*1.]),np.array([.70]),(.106,.094,.102))[0];L=.12-.022*abs(i-2);d=nrm(Sh.X*.9+Sh.Y*.75+Sh.Z*math.sin(az*D2)*.8);P.append(spike(cr([p-d*.01,p+d*L*.5+Sh.Y*.012,p+d*L+Sh.Y*.030],12),.0165,.0070,'flB' if i%2 else 'gold',edge='gold',n=12,ref=Sh.Z,w=w,prof=SP))
        P+=LS(bagsleeve(b,S,t0=.40,L=.60,D=.46,wd=.060,mat='dawn',lin='ivry',trim='gold',tw=.0068));P+=cuffs(b,S,'ua',((.36,.036),),'gold','gold',.006,gemm='gem');P+=arm(b,S,mat='metal',claw=.018,spk=0,elbow=False,gemm='gem',flare=.018,rere=False);P+=leg(b,S,mat='metal',knee=True,thigh=True,sab=True,kspike=.02,heel=.060,point=1.2,flare=.012,gemm='gem')
    h=hairF(b,f,D,M,P,('#8a1408','#ff6a14','#ffe68a'),L=1.12,w=.0220,grav=.36,wave=.050,wf=2.8,streak=.40,emit=.55,ec='#ff7a18')
    at=facefn(f);a=np.linspace(-86,86,60);C=np.array([h.scalp(x,40-10*(abs(x)/86)**2,.014)[0] for x in a]);P.append(tube(C,.0075,'gold',raw_=True,k=8,flat=.6,w='head'))
    for i in range(9):
        x=(i-4)*17.;p,d=h.scalp(x,42-10*(abs(x)/86)**2,.010);L=(.150,.092,.128,.080,.104)[abs(i-4)];u=nrm(d*.42+A(0,1,-.05));P.append(spike(cr([p,p+u*L*.5+d*.006,p+u*L],12),.0135 if i%2==0 else .0095,.0060,'gold' if i%2==0 else 'flB',edge='gold',n=12,ref=d,w='head',prof=PR([0,.18,.5,1],[.55,1,.62,0])))
        if i%2==0:P+=gem(p+u*.018+d*.007,d,u,.0070,.0100,'gem','gold','drop',w='head')
    for s_ in(1,-1):p=H+A(s_*.093,-.040,.018);P+=corona('head',.010,.026,10,'gold',p,3,.0042,.05);P+=gem(p,A(s_*.3,0,1),A(0,1,0),.0085,.0085,'gem','gold','oval',w='head')
    # vầng nhật sau lưng: ba vòng vàng, vành lửa cong mềm xoay ngược nhau
    o=A(0,Lv['chest']+.30,-.30);W='@halo';P+=[ring3(.42,.0135,'gold',110,w=W,o=o),ring3(.385,.0050,'glow',100,w=W,o=o),ring3(.300,.0080,'gold',90,w=W,o=o)]
    for i in range(24):a=i/24*2*math.pi;d=A(math.sin(a),math.cos(a),0);P.append(spike([o+d*.306,o+d*.345,o+d*.382],.0125,.0060,'gold' if i%2 else 'gem',edge='gold',n=8,ref=A(0,0,1),w=W,prof=PR([0,.4,1],[.3,1,.2])))
    ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.12);W='@halob';P+=corona(W,.435,.72,30,'flA',o,5,.052,.30,-.012);P+=corona(W,.435,.62,30,'flB',o,8,.040,.30,.004);ND['halob']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=-.20)
    for i in range(3):W=f'@orb{i}';orb(P,ND,i,3,W,[ball((0,0,0),.062,'sunm',W,24),ring3(.088,.0045,'gold',44,w=W,M=rotx(.5)),ring3(.104,.0030,'glow',44,w=W,M=rotx(1.2)@roty(.4))]+corona(W,.060,.110,14,'flB',(0,0,0),i+11,.022,.5),r=.92,y=1.22,sp=.42,tilt=.26)
    W='@weapon';P+=staff(L=1.62,r=.0120,mat='gold',trim='gold',base=.6173,rings=5);o=A(0,.62+.135,0);P+=[ball(o,.070,'sunm',W,26),ring3(.098,.0070,'gold',56,w=W,o=o),ring3(.112,.0035,'gem',56,w=W,o=o)]+corona(W,.100,.205,16,'gold',o,4,.026,.22)+corona(W,.100,.165,16,'flB',o,6,.020,.22,.004)
    for s_ in(1,-1):C=cr([(s_*.012,.60,0),(s_*.060,.620,0),(s_*.096,.680,0)],16);P.append(tube(C,.0085,'gold',raw_=True,k=8,w=W))
    ND['weapon']=wnode('R',True);return P,M,ND
# ------------------------------------------------------------------ GX: Theron Pentarch, thần năm ấn
EL=(('fir','#ff4a1a','#ffb05a'),('wat','#1a8aff','#a0e0ff'),('win','#1ad08a','#c8ffe0'),('thu','#a05aff','#e6d0ff'),('ear','#ffb81a','#fff0b0'))
def penta(W,o,r,rt,mat,w0=.0,M=None):
    p=[A(math.sin(i*2*math.pi/5)*r,math.cos(i*2*math.pi/5)*r,0) for i in range(5)];M=np.eye(3) if M is None else M;return [tube(np.array([M@p[i]+o,M@p[(i+2)%5]+o]),rt,mat,n=3,k=8,w=W) for i in range(5)]
def seald(W,o,r,i,M=None):
    """ấn nguyên tố: đĩa ngà viền vàng, ngôi sao năm cánh, lõi đá sáng"""
    n,_,_=EL[i];M=np.eye(3) if M is None else M;Rx=M@rotx(math.pi/2);z=lambda q:o+M@A(0,0,q);P=[lathe([(0,.010*r),(.60*r,.012*r),(.80*r,.030*r),(.92*r,.034*r),(1.*r,.016*r),(1.*r,-.016*r),(.92*r,-.034*r),(0,-.012*r)],'ivo',52,o=o,M=Rx,w=W),ring3(1.0*r,.045*r,'gold',60,w=W,o=o,M=M),ring3(.80*r,.024*r,'gold',52,w=W,o=z(.036*r),M=M),ring3(.70*r,.014*r,'e_'+n,48,w=W,o=z(.034*r),M=M)]
    for s_ in(1,-1):P+=penta(W,z(s_*.036*r),.70*r,.021*r,'e_'+n,M=M);P+=gem(z(s_*.044*r),M@A(0,0,s_),M@A(0,1,0),.20*r,.20*r,'g_'+n,'gold','oval',w=W)
    for j in range(5):a=j*2*math.pi/5+math.pi/5;d=M@A(math.sin(a),math.cos(a),0);P.append(spike([o+d*r*.98,o+d*r*1.16,o+d*r*1.42],.11*r,.050*r,'gold',edge='gold',n=9,ref=M@A(0,0,1),w=W,prof=PR([0,.35,1],[.7,1,0])))
    return P
@hero('M',('#ffffff','#ffe0a0','#8ab8ff'),dict(c1='#ffe6a8',c2='#ffffff',hh=2.02),uni=1.18,shoulder=1.30,armT=1.10,chestx=1.10,waistx=.96,curlR=66,curlL=20)
def theron(b,D):
    def mark(col,x,y,z,ax,fr,mix,mul):
        k=np.zeros_like(x);c=.088;r=.0165;p=[(math.sin(i*2*math.pi/5)*r,c+math.cos(i*2*math.pi/5)*r) for i in range(5)]
        for i in range(5):
            a,e=np.array(p[i]),np.array(p[(i+2)%5]);d=e-a;t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d),0,1);k=np.maximum(k,smooth(.0013,.0005,np.hypot(x-a[0]-t*d[0],y-a[1]-t*d[1])))
        k=np.maximum(k,.9*np.exp(-((ax-(.050+.10*(-.030-y)))/.0012)**2)*smooth(-.090,-.078,y)*smooth(-.026,-.036,y));k=(k*(z>-.02))[...,None];return col*(1-k)+np.array([1.,.80,.36])*k
    f,P,M,Lv,T,H,ND=pre(b,D,dict(eyeh=.78,browang=.30,tilt=.008,low=1.05,browth=1.1),dict(iris='#ffd24a',iris2='#ffffff',brow='#e8d8b0',line='#3a2410',lips='#c89080',shad=.45,shadow='#d8b070',blush=.03,contour=.6,emit=4.2,fn=mark),'#f4e6da',main='#f2eee6',mainm=.40,mainr=.15,coat=1.,gold='#ffd066',goldr=.13,suit='#10142e',cloth='#121a44',lining='#ffd890',cape='#0e1438',gem='#fff2c0',gemk=2.8,glow='#fff0b0',boot='#e8e2d6',glove='#141a3a',leather='#1a2048',ivo=dict(c='#f6f1e6',metal=.25,rough=.16,coat=1.),blade=dict(c='#f4f2ff',metal=.38,rough=.14,coat=1.),core=dict(c='#ffffff',rough=.3,emit=6.,ec='#ffe9a8'))
    for n,c1,c2 in EL:M['e_'+n]=pmat('e_'+n,c1,0,.3,emit=3.2,ec=c1);M['g_'+n]=pmat('g_'+n,c1,0,.05,emit=1.9,ec=c1,coat=1)
    tx(M,D,'night',('#0a0e2e','#141c58','#2a2a86','#4a3a9a'),'#ffe6b0','star',(1,1),k=1.,sheen=.6,rough=.45,emit=.16,ec='#5a6aff');tx(M,D,'holy',('#fffdf8','#f4ecdc','#e0cfa8'),'#ffc850','dia',(12,16),lw=.045,k=.55,sheen=.7,rough=.42)
    P.append(nothigh(under(b),b));P+=chest(b,ab=4,gemm='gem',fil=True,pk='s',gsize=(.024,.030));P+=neckguard(b,'metal','gold',h=.036,off=.003,fl=.0,gemm=None);p=T(np.array([0.]),np.array([Lv['chest']+.010]),.044)[0]
    P+=penta('chest',p+A(0,0,.004),.062,.0036,'glow');P.append(ring3(.066,.0052,'gold',56,w='chest',o=p+A(0,0,.002)));P+=gem(p+A(0,0,.006),A(0,.05,1),A(0,1,0),.017,.017,'gem','gold','oval',w='chest')
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.4,'sh'+S:.6};fil_=baroque(.5,.55,.36,asp=1.8);q,Sh=pauldron(b,[dict(r=(.166,.126,.134),el0=.56,el1=1.10,az=72,pt=.26,flare=.05,nv=7,wc=.30),dict(r=(.168,.142,.150),el0=.30,el1=.90,az=78,pt=.34,flare=.09,up=.018,nv=8,wc=.38),dict(r=(.168,.156,.164),el0=.02,el1=.66,az=84,pt=.42,flare=.13,up=.050,nv=10,tw=.0115,fil=fil_,fr=.0026,wc=.45)],side=S,tilt=8,off=(-.006,.014,0));P+=q
        p=Sh(np.array([0.]),np.array([.34]),(.168,.156,.164),.016)[0];P+=gem(p,nrm(Sh.X*.35+Sh.Y),Sh.X,.026,.038,'gem','gold','rhomb',w=w)
        for az,L in((-40,.17),(-14,.25),(14,.25),(40,.17)):p=Sh(np.array([az*1.]),np.array([.60]),(.168,.156,.164))[0];d=nrm(Sh.X*.70+Sh.Y*.95+Sh.Z*math.sin(az*D2)*.7);P.append(spike(cr([p-d*.012,p+d*L*.5+Sh.X*.014,p+d*L-Sh.X*.010],14),.0215,.0100,'metal',edge='gold',n=14,ref=Sh.Z,w=w,prof=SP))
        P+=cuffs(b,S,'ua',((.56,.050),),'metal','gold',.007,gemm='gem');P+=arm(b,S,claw=.012,spk=2,sp=.05,gemm='gem',flare=.018,rere=True);P+=leg(b,S,knee=True,thigh=True,sab=True,kspike=.036,heel=.036,point=1.,flare=.016,gemm='gem')
    y=Lv['hip']+.048;P+=belt(b,'metal','gold',gemm='gem',h=.050,y=y,off=.020,size=(.034,.036),shape='rhomb')
    skirt(b,P,y,'night','lining','gold',y1=-.03,ys=.06,back=.34,fl=.52,flS=.36,tw=.0100,nf=3.4,amp=.022,o=.022,tip=.14);skirt(b,P,y+.003,'holy','lining','gold',y1=.40,ys=.46,back=.10,fl=.34,flS=.28,o=.036,tw=.0090,seed=51,tip=.20,fw=17,fmat='night',fy=.20)
    for s_ in(1,-1):
        for a_,L in((28,.24),(56,.30),(86,.27)):P+=tasset(b,s_*a_,y-.002,L=L,wd=16,off=.054,flare=.22,tw=.0075,gemm='gem' if a_==56 else None)
    P+=LS(cape(b,a0=66,y0=Lv['sh']+.030,y1=.0,mat='night',lin='lining',trim='gold',off=.050,flare=.62,nf=6,amp=.030,tip=.12,shape='flat' if 0 else 'point',n=5,tw=.0110,back=.30,spread=1.55,w=None,full=1.6));P+=LS(collar(b,h=.15,a0=56,fl=.11,mat='holy',lin='night',trim='gold',off=.040,pt=.08,tw=.0085,back=.04))
    h=hairM(b,f,D,M,P,('#c8a860','#f6ecd0','#ffffff'),L=.98,w=.0215,grav=.42,wave=.026,line='fem',up=.70,back=-.80,streak=.22,bk=-.26,rings=[(17,1.,.95,74),(15,1.05,1.1,90),(11,1.05,1.15,108)],bang=curtain(1.0,.0135,.020))
    a=np.linspace(-88,88,60);C=np.array([h.scalp(x,40-9*(abs(x)/88)**2,.014)[0] for x in a]);P.append(tube(C,.0085,'gold',raw_=True,k=8,flat=.6,w='head'))
    for i in range(5):
        x=(i-2)*31.;p,d=h.scalp(x,42-9*(abs(x)/88)**2,.010);L=(.190,.135,.110)[abs(i-2)];u=nrm(d*.30+A(0,1,-.02));P.append(spike(cr([p,p+u*L*.45+d*.006,p+u*L],14),.0190,.0085,'metal',edge='gold',n=14,ref=d,w='head',prof=PR([0,.20,.55,1],[.50,1,.66,0])));P+=gem(p+u*.026+d*.008,d,u,.0100,.0145,'g_'+EL[i][0],'gold','drop',w='head')
    # đại ấn sau lưng: vòng sao năm cánh, năm ấn nguyên tố ở năm đỉnh
    o=A(0,Lv['chest']+.34,-.36);W='@halo';R=.62;P+=[ring3(R,.0170,'gold',140,w=W,o=o),ring3(R-.050,.0060,'glow',120,w=W,o=o),ring3(R*.42,.0090,'gold',90,w=W,o=o)]+penta(W,o,R,.0095,'gold')+penta(W,o+A(0,0,.012),R*.985,.0036,'core')
    for i in range(40):a=i/40*2*math.pi;d=A(math.sin(a),math.cos(a),0);P.append(spike([o+d*(R-.044),o+d*(R-.026),o+d*(R-.010)],.0080,.0050,'gold',edge='gold',n=6,ref=A(0,0,1),w=W,prof=PR([0,.5,1],[.2,1,.2])))
    ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=0.)
    for i in range(5):a=i*2*math.pi/5;W=f'@seal{i}';c=o+A(math.sin(a)*R,math.cos(a)*R,.020);P+=seald(W,c,.150,i);ND[W[1:]]=dict(parent='chest',pivot=c.tolist(),anim='spin',sp=.45 if i%2 else -.45)
    for k in(1,-1):
        for j,(an,L,z) in enumerate(((58,1.02,-.05),(30,1.16,-.03),(2,1.02,-.01))):
            W='@wing'+('L' if k>0 else 'R')+(str(j) if j else '');d=A(k*math.cos(an*D2),math.sin(an*D2),0);c=A(k*.16,Lv['chest']+.16-.05*j,-.24+z);C=cr([c,c+d*L*.35+A(0,.05,-.02),c+d*L*.72+A(0,.06,-.05),c+d*L+A(0,.0,-.10)],26);P.append(spike(C,.066,.0120,'metal',edge='gold',n=26,ref=A(0,0,1),w=W,prof=PR([0,.12,.50,1],[.30,.75,1,0])));P.append(spike(C[3:23]+A(0,0,.008),.0150,.0070,'core',n=20,ref=A(0,0,1),w=W,prof=PR([0,.2,.7,1],[.2,1,.8,0])));ND[W[1:]]=dict(parent='chest',pivot=c.tolist(),anim='flap',side=k,ph=.5*j)
    # Genesis: đại kiếm ngà, sống gươm năm viên đá nguyên tố
    W='@weapon';P+=grip(.30,.0165,'leather','gold',pommel='gem');y0=.185
    P.append(spike([[0,y0,0],[0,y0+.62,0],[0,y0+1.24,0]],.074,.0165,'blade',edge='gold',n=34,ref=A(0,0,1),w=W,prof=PR([0,.05,.12,.24,.78,.90,1],[.62,1.02,.80,.72,.96,.78,0])))
    for z in(1,-1):P.append(spike([[0,y0+.05,z*.0105],[0,y0+.50,z*.0110],[0,y0+1.02,z*.0085]],.0135,.0060,'core',n=24,ref=A(0,0,1),w=W,prof=PR([0,.1,.85,1],[.4,1,.8,0])));P+=[x for i in range(5) for x in gem(A(0,y0+.12+.155*i,z*.0185),A(0,0,z),A(0,1,0),.0150,.0220,'g_'+EL[i][0],'gold','rhomb',w=W)]
    for s_ in(1,-1):
        C=cr([(s_*.012,y0-.010,0),(s_*.085,y0-.004,0),(s_*.160,y0+.045,0),(s_*.178,y0+.150,0)],22);P.append(spike(C,.0270,.0150,'ivo',edge='gold',n=22,ref=A(0,0,1),w=W,prof=PR([0,.2,.6,1],[.8,1,.7,0])));C=cr([(s_*.016,y0-.020,0),(s_*.070,y0-.040,0),(s_*.120,y0-.030,0)],14);P.append(spike(C,.0170,.0100,'gold',edge='gold',n=14,ref=A(0,0,1),w=W,prof=SP))
    P+=seald(W,A(0,y0+.012,0),.044,4);ND['weapon']=wnode('R',False);return P,M,ND
