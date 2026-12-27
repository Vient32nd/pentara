from more import *
SEX='M';LIGHT=('#fff0e8','#ff7aa8','#ffd08a');META=dict(c1='#ff6a96',c2='#ffd9a0');BODY=dict(uni=1.055,shoulder=1.28,armT=1.16,chestx=1.14,curlR=30,curlL=52)
def build(b,D):
    f=Face(b,eyeh=.84,browang=.18,low=1.10,tilt=.003,jaw=.002,smile=.25);SK='#efc6a8';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris='#ff5a86',iris2='#ffe0c0',brow='#a8603a',line='#2a1210',emit=1.0,lips='#c86a62',blush=.24,contour=.52,shadow='#b8705a',shad=.3)
    mats(M,b,D,SK,main='#f4bfa8',mainm=.86,mainr=.30,coat=.5,gold='#ffcf7a',goldr=.17,suit='#4a1426',cloth='#f2e6da',lining='#c8234e',cape='#b81c44',gem='#ff2a5c',glow='#ff7aa0',boot='#6a2030',glove='#efc6a8',leather='#5a1a28',plume=dict(c='#f6ece8',rough=.55,sheen=.35),plume2=dict(c='#f0a8b4',rough=.55,sheen=.35),white=dict(c='#f4ece2',rough=.5,sheen=.3),silk=dict(c='#c8204a',rough=.42,sheen=.4),ivory=dict(c='#fbeee6',metal=.0,rough=.22,coat=.8))
    P.append(vhair(b,f,D,('#6a2c18','#d8824a','#ffe0a8'),grow=1.03));M['hair']=hair_mat('hair',D+'/hair.png')
    P.append(muscles(nothigh(under(b,glove=False,cuts=[lambda v:v[:,1]-(Lv['hip']+.045)],extra=lambda y,x,z,k:'bodyskin' if y>Lv['hip']+.045 else None),b,.05,.1),b,.85,2));F=lambda a,y,o=.012:T(np.array([float(a)]),np.array([float(y)]),o)[0];cy=Lv['chest']
    # đai chéo ngực và tim đỏ ở giữa
    for a0,y0,a1,y1 in((-46,Lv['sh']+.045,56,Lv['waist']+.02),(46,Lv['sh']+.045,-56,Lv['waist']+.02)):
        g=lambda u,v,a0=a0,y0=y0,a1=a1,y1=y1:T(lerp(a0,a1,u)+(v-.5)*9*np.sign(a1),lerp(y0,y1,u)+(v-.5)*.030,.011);P.append(plate(g,'leather','gold',tw=.0055,ht=.0026,nu=26,nv=3,sides='tb',out='y',w='body',name='strap'))
    for a0,y0,a1,y1 in((134,Lv['sh']+.035,236,Lv['waist']+.03),(226,Lv['sh']+.035,124,Lv['waist']+.03)):
        g=lambda u,v,a0=a0,y0=y0,a1=a1,y1=y1:T(lerp(a0,a1,u)+(v-.5)*9*np.sign(a1-a0),lerp(y0,y1,u)+(v-.5)*.030,.011);P.append(plate(g,'leather','gold',tw=.0055,ht=.0026,nu=26,nv=3,sides='tb',out='y',w='body',name='strap'))
    c=F(2,cy+.004,.030);P.append(lathe([(0,.006),(.040,.004),(.046,-.003),(0,-.005)],'metal',32,o=c-A(0,0,.004),M=rotx(math.pi/2),w='chest'));P.append(ring3(.046,.0042,'gold',36,w='chest',o=c));P+=heart(c+A(0,.002,.004),A(0,.05,1),A(0,1,0),.028,'gem','gold',w='chest')
    P+=neckguard(b,'metal','gold',h=.026,off=.006,fl=.004,gemm=None)
    # vai: một bên giáp lớn, một bên khoác lụa đỏ
    for S in 'LR':
        k=1 if S=='L' else -1
        q,Sh=pauldron(b,[dict(r=(.110,.094,.102),el0=.46,el1=1.05,az=80,pt=.16,flare=.03,nv=7),dict(r=(.106,.106,.114),el0=-.02,el1=.66,az=88,pt=.22,flare=.06,up=.020,nv=10,tw=.009,fil=baroque(.5,.50,.40,asp=2.0),fr=.0024)],side=S,tilt=10,off=(0,.002,0));P+=q;w={'chest':.5,'sh'+S:.5}
        p=Sh(np.array([0.]),np.array([.36]),(.106,.106,.114))[0]+Sh.X*.010+Sh.Y*.010;P+=heart(p,nrm(Sh.X*.8+Sh.Y*.7),Sh.Y,.019,'gem','gold',w=w)
        P+=cuffs(b,S,'ua',((.66,.05),),'metal','gold',.006,gemm=None);P+=arm(b,S,claw=0,spk=0,gemm=None,flare=.014,rere=False,fmat='leather',glove='leather');Fa=b.limbs['fa'+S];p=Fa(np.array([90.]),np.array([.36]),.022)[0];n=Fa(np.array([90.]),np.array([.36]),.06)[0]-p;P+=heart(p,n,-Fa.x,.013,'gem','gold',w={'el'+S:1.})
        P+=leg(b,S,mat='metal',knee=True,kspike=.0,heel=.030,point=.8,gemm='gem',flare=.014)
    P+=belt(b,'metal','gold',gemm=None,h=.044,y=Lv['hip']+.040);y=Lv['hip']+.036;c=T(np.array([0.]),np.array([y+.004]),.026)[0];P+=heart(c,A(0,0,1),A(0,1,0),.026,'gem','gold',w='hips')
    P+=panel(b,-20,20,y,.40,wid=1.05,tip=.14,flare=.16,nf=1.5,amp=.011,seed=3,off=.022,nu=18,mat='white',lin='silk',fil=baroque(.5,.36,.20,asp=.5))
    for s_ in(1,-1):
        P+=panel(b,min(s_*18,s_*78),max(s_*18,s_*78),y+.002,.46,wid=1.08,tip=.16,flare=.26,nf=2,amp=.014,seed=4,off=.018,nu=22,mat='white',lin='silk',shape='slant',side=s_);P+=panel(b,min(s_*72,s_*182),max(s_*72,s_*182),y,.30,wid=1.15,tip=.18,flare=.36,back=.14,nf=2.6,amp=.018,seed=9,off=.016,nu=28,mat='silk',lin='white',shape='slant',side=s_)
        P+=tasset(b,s_*38,y+.018,L=.19,wd=15,off=.030);P+=tasset(b,s_*72,y+.018,L=.17,wd=15,off=.030,flare=.22)
    # khăn lụa đỏ vắt vai trái buông ra sau
    P+=panel(b,150,214,Lv['sh']+.03,.52,wid=1.2,tip=.24,flare=.22,back=.30,nf=2,amp=.018,seed=12,off=.030,nu=22,mat='silk',lin='silk',shape='slant',side=1,w=lambda v:np.stack([np.where(np.array(JN)=='chest',1-0*0,0)]*len(v)) if 0 else _bk(v,Lv))
    # vòng đầu vàng cánh nhỏ
    at=facefn(f);h=Hair(b,f);a=np.linspace(-1,1,41);R=[]
    for q in a:p,d=h.scalp(q*178,38-6*abs(q));R.append(p+d*.022)
    P.append(tube(np.array(R),.0052,'gold',raw_=True,k=7,w='head'));c=at(np.array([0.]),np.array([.108]),.020)[0];P+=heart(c,A(0,.2,1),A(0,1,0),.013,'gem','gold',w='head')
    for s_ in(1,-1):
        for i in range(6):p,d=h.scalp(s_*(24+i*12),44-1.2*i);u=nrm(A(s_*.35,.75,-.45)+d*.45);P.append(spike([p+d*.018,p+d*.030+u*.022,p+d*.026+u*(.052-.003*i)],.0095,.004,'gold',n=8,ref=d,w='head',prof=lambda t:np.interp(t,[0,.3,.6,1],[.35,1,.85,0])))
    # cánh
    o=lambda k:A(k*.045,Lv['chest']+.045,-.105);ND={}
    for k in(1,-1):s_='L' if k>0 else 'R';P+=birdwing(o(k),k,'@wing'+s_,1.0,L=1.0);ND['wing'+s_]=dict(parent='chest',pivot=o(k).tolist(),anim='flap',side=k)
    # ống tên và mũi tên đầu tim
    q0=A(-.10,Lv['chest']-.10,-.165);Mx=rotz(-.38)@rotx(-.10);P.append(lathe([(0,-.22),(.034,-.22),(.040,-.20),(.044,.0),(.050,.16),(.056,.20),(.046,.20),(0,.16)],'leather',24,o=q0,M=Mx,w='chest',trimrows=(2,4,5)))
    for i in range(6):a=i/6*2*math.pi;o_=q0+Mx@A(math.sin(a)*.026,.20,math.cos(a)*.026);d=Mx@A(math.sin(a)*.10,1,math.cos(a)*.10);P.append(tube(np.array([o_,o_+d*.12]),.0032,'gold',n=2,k=5,w='chest'));P+=heart(o_+d*.135,nrm(A(math.sin(a),0,math.cos(a))),d,.012,'gem','gold',w='chest')
    # cung vàng
    P+=bowp(.82,'ivory','gold','glow','leather',wd=.025)
    for z in(1,-1):P+=heart(A(z*.012,0,.040),A(z,0,0),A(0,1,0),.026,'gem','gold',w='@weapon')
    for i in range(5):P+=heart(A(0,0,0),A(0,0,1),A(0,1,0),.040+.008*(i%3),'gem','gold',w=f'@orb{i}',dep=.5)
    ND.update({f'orb{i}':dict(parent='root',anim='orbit',i=i,n=5,r=.98,y=1.30,sp=.5) for i in range(5)});ND['weapon']=wnode('L',rot=[math.pi/2+.05,0,0]);return P,M,ND
def _bk(v,Lv):
    W=np.zeros((len(v),len(JN)));k=smooth(Lv['sh'],Lv['waist'],v[:,1]);W[:,JN.index('chest')]=1-k;W[:,JN.index('spine')]=k*.6;W[:,0]=k*.4;return W
