from common import *
SEX='M';LIGHT=('#fff0e0','#a94bff','#ffc860');META=dict(c1='#a94bff',c2='#ffc860');BODY=dict(curlR=58)
def build(b,D):
    f=Face(b,eyeh=.76,browang=.32,smile=.75,tilt=.0055,low=1.15);SK='#f2d6c8';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris='#8a2be2',iris2='#e8a8ff',brow='#2a1440',line='#170820',emit=.7,lips='#b0586a',shad=.35,shadow='#5a2a7a',blush=.06,contour=.6)
    mats(M,b,D,SK,main='#5a1eb8',mainr=.30,coat=.5,gold='#f4bc50',suit='#170f24',cloth='#4a16a0',lining='#1b0b3a',cape='#2a0c5a',gem='#c040ff',glow='#d070ff',boot='#120c1c',glove='#f4f0f6',leather='#241436',white=dict(c='#f6f2f4',rough=.62),brocade=dict(c='#c99a3a',metal=.75,rough=.38,noise=.1),satin=dict(c='#24104a',rough=.28,coat=.4,sheen=.1),crystal=dict(c='#d9a8ff',rough=.05,emit=1.6,ec='#b45aff',coat=1))
    M['cards']=pmat('cards','#ffffff',0,.5,tex=cardtex(D+'/cards.png'),emit=0)
    q=vhair(b,f,D,('#0e0618','#3a1a68','#a070e0'),grow=1.03);r0=.086;v=q.v-H;hatM=Rm(-9,0,-7);loc=(v-A(.004,.150,.0))@hatM;up=smooth(-.012,.006,loc[:,1]);rr=np.hypot(loc[:,0],loc[:,2]/1.12);k=np.minimum(1,r0/np.maximum(rr,1e-6));loc[:,0]*=1-(1-k)*up;loc[:,2]*=1-(1-k)*up;loc[:,1]=np.where(loc[:,1]>.02,.02+(loc[:,1]-.02)*.4,loc[:,1]);q.v=loc@hatM.T+A(.004,.150,0)+H;P.append(q);M['hair']=hair_mat('hair',D+'/hair.png')
    # tóc mai dài hai bên
    h=Hair(b,f)
    for s_ in(1,-1):
        for az,L,w,x in((74,.15,.011,.012),(88,.17,.013,.02),(62,.11,.008,.004),(112,.17,.015,.02),(134,.17,.016,.01),(160,.17,.016,.0)):
            p,d=h.scalp(az*s_,28 if az<100 else 12);C=h.flow(p,nrm(A(s_*.4,-.4,.1 if az<90 else -.3)),L,n=18,grav=.7,off=.012,boff=.03,stiff=.6,wave=.008,wf=1.3,ph=az);P+=h.clump(C,w,2)
    P.append(bodyparts(b,lambda y,x,z,k:'bodyskin' if (k in('neck','head') or y>Lv['neck']-.004) and x<.12 else 'glove' if k[:2]=='ha' else 'satin2' if k[:2] in('sh','el') or (x>.118 and y>Lv['chest']-.10) else 'white' if k in('chest','spine','neck') else 'suit'));M['satin2']=pmat('satin2','#4a16a0',0,.36,coat=.25,sheen=.1)
    # ---- mũ chóp cao
    o=H+A(.004,.150,0);S_=(1,1.12);P+=[lathe([(.080,-.004),(.128,-.010),(.156,-.002),(.170,.014),(.1735,.020),(.170,.023),(.155,.009),(.128,.001),(.094,.003)],'satin','satin' and 48,o=o,M=hatM,w='head',trimrows=(3,4),sc=S_),lathe([(.0905,.0),(.0885,.05),(.090,.12),(.098,.185),(.103,.200),(.101,.205),(.090,.206),(.0,.202)],'satin',48,o=o,M=hatM,w='head',trimrows=(4,),sc=S_),lathe([(.0925,.002),(.0965,.006),(.0958,.018),(.0945,.030),(.0945,.036),(.0915,.040)],'metal',48,o=o,M=hatM,w='head',trimrows=(0,1,3,4),sc=S_)]
    P+=gem(o+hatM@A(.0,.020,.107),hatM@A(0,0,1),hatM@A(0,1,0),.013,.015,'gem','gold','rhomb',w='head');P.append(card(0,.05,.075,'head',hatM@Rm(-6,62,16),o+hatM@A(.088,.065,.052)));P.append(card(1,.046,.07,'head',hatM@Rm(-6,72,-14),o+hatM@A(.096,.060,.030)))
    for i,(L,a) in enumerate(((.24,20),(.19,38),(.15,2))):
        p=o+hatM@A(-.092,.030,.02);d=hatM@nrm(A(-math.sin(a*D2)*.8,math.cos(a*D2),-.55));P.append(spike([p,p+d*L*.5+A(-.02,0,-.02),p+d*L*.85+A(-.05,-.01,-.06),p+d*L+A(-.08,-.05,-.10)],.024,.003,'metal' if i%2==0 else 'gold',n=16,ref=A(-1,0,.4),prof=lambda t:np.interp(t,[0,.15,.6,1],[.25,.8,1,.05]),w='head'))
    P+=eyemask(f,-1)
    at=facefn(f)
    for c in motif('s'):q=c*.016+[-.062,.092];X=at(q[::3,0],q[::3,1],.0085);P.append(tube(X,.0009,'metal',raw_=True,k=4,w='head'))
    P+=gem(at(np.array([-.012]),np.array([.092]),.006)[0],A(-.1,.1,1),A(0,1,0),.0052,.0075,'gem','gold','rhomb',w='head',claws=0)
    # ---- áo gile vàng + sơ mi + nơ + áo đuôi tôm
    g=T.patch([(-46,Lv['chest']+.045),(-14,Lv['chest']-.03),(0,Lv['chest']-.065),(14,Lv['chest']-.03),(46,Lv['chest']+.045)],[(-50,Lv['hip']+.03),(-20,Lv['hip']+.01),(0,Lv['hip']-.03),(20,Lv['hip']+.01),(50,Lv['hip']+.03)],off=.007,sharp_t=(2,),sharp_b=(2,));P.append(plate(g,'brocade','gold',tw=.005,nu=20,nv=16,ku=(.5,),out='y',w='body'));P+=filig(g,baroque(.24,.50,.24,asp=.9)+baroque(.76,.50,.24,asp=.9),r=.0017,h=.0102,out='y',w='body')
    for i in range(4):y=Lv['chest']-.10-.052*i;P+=gem(T(np.array([0.]),np.array([y]),.014)[0],A(0,0,1),A(0,1,0),.0075,.0075,'gem','gold','oval',claws=0,w='body')
    P+=jacket(b,'cloth','gold',a0=20,open_=10,lapm='metal',ybot=Lv['hip']+.0);y=Lv['neck']-.010;c=T(np.array([0.]),np.array([y]),.022)[0]
    for s_ in(1,-1):
        g=lambda u,v,s_=s_:c+np.stack([s_*(.010+.056*u),(.5-v)*(.018+.040*u**1.2)+.004*np.sin(u*3),-.012*u**2+.006*np.sin(v*math.pi)+.003*np.sin(v*9)*u],-1);P.append(plate(g,'metal','gold',tw=.0035,ht=.0015,th=.004,nu=10,nv=8,out=A(0,0,1),back=True,backmat='metal',w='chest'))
    P+=gem(c+A(0,0,.008),A(0,0,1),A(0,1,0),.011,.013,'gem','gold','oval',w='chest')
    g=lambda u,v:T((u-.5)*330,Lv['neck']+.006+.040*(1-v)-.018*np.cos((u-.5)*330*D2),.007+.010*(1-v));P.append(plate(g,'white','white',tw=.002,ht=.0005,nu=32,nv=5,out='y',back=True,backmat='white',w={'neck':.5,'chest':.5}));P+=collar(b,h=.120,a0=60,fl=.060,pt=.05,mat='cape',lin='gold2',back=.02);M['gold2']=pmat('gold2','#d9a03c',.6,.42,noise=.1)
    # dây xích đồng hồ
    X=T(np.linspace(6,40,10),Lv['waist']-.0+.028*np.cos(np.linspace(0,math.pi,10)*1)**2-.02,.018);P.append(tube(X,.0022,'gold',raw_=True,k=5,w='body'))
    P+=belt(b,'satin','gold',gemm='gem',size=(.022,.020),shape='rhomb',h=.034)
    for S in 'LR':
        k=1 if S=='L' else -1;q,Sh=pauldron(b,[dict(r=(.116,.098,.102),el0=.30,el1=.86,az=84,pt=.10,flare=.05,nv=6,mat='metal'),dict(r=(.112,.110,.116),el0=-.10,el1=.52,az=88,pt=.14,flare=.05,up=.012,nv=10,tw=.010,mat='gold2',fil=baroque(.5,.52,.36,asp=2.1),fr=.0022,fmat='metal')],side=S,tilt=14);P+=q;w={'chest':.4,'sh'+S:.6}
        for i in range(15):a=(i-7)/7*66;p=Sh(np.array([a]),np.array([.80]),(.116,.098,.102),.05)[0];P.append(tube([p,p+A(k*.006,-.025,0),p+A(k*.004,-.055,0)],.0036,'gold',n=5,k=5,w=w))
        P+=cuffs(b,S,'fa',((.86,.16),),'metal','gold',.012);P+=cuffs(b,S,'fa',((.985,.05),),'white','white',.008);F=b.limbs['fa'+S]
        for t in(.80,.86,.92):P+=gem(F(np.array([110.]),np.array([t]),.020)[0],F(np.array([110.]),np.array([t]),.1)[0]-F(np.array([110.]),np.array([t]),0)[0],F.x,.005,.005,'gold','gold','oval',claws=0,w={'el'+S:1.})
        P+=leg(b,S,mat='metal',kspike=0,sab=False,thigh=False,knee=False,heel=.036,point=1.,shin=(.16,.92),flare=.012);P+=cuffs(b,S,'sn',((.10,.10),),'gold2','gold',.018)
        Hh=b.limbs['th'+S];P.append(tube(Hh(np.full(8,92.),np.linspace(.0,.95,8),.004),.0035,'gold',raw_=True,k=4,w={'th'+S:1.}))
    y=Lv['hip']+.012
    for s_ in(1,-1):P+=panel(b,min(s_*34,s_*96),max(s_*34,s_*96),y,.62,wid=1.05,tip=.16,flare=.18,nf=1.6,amp=.008,seed=2,off=.016,shape='slant',side=s_,nu=16,mat='cloth',lin='lining',fil=None)
    for s_ in(1,-1):P+=panel(b,min(180+s_*4,180+s_*84),max(180+s_*4,180+s_*84),y,.30,wid=1.0,tip=.24,flare=.30,back=.12,nf=1.8,amp=.012,seed=5+s_,off=.018,nu=20,shape='point',mat='cloth',lin='lining',tipx=-.3*s_)
    cp,_=cape(b,tip=.09,n=7,y1=.14,shape='bat',lin='lining',flare=.38);P+=cp
    # đốm sao lấp lánh trong lòng áo choàng
    # ---- gậy phép + quạt bài
    st,y1=staff(1.02,.0095,'satin','gold',base=.16,rings=3,w='@weapon');P+=st;P+=[lathe([(.010,-.01),(.022,.002),(.018,.012),(.012,.016)],'gold',24,o=(0,y1,0),w='@weapon')]
    P+=gem(A(0,y1+.034,0),A(0,1,0),A(0,0,1),.026,.026,'crystal','gold','hex',dep=1.2,w='@weapon')
    for i in range(5):a=(i-2)*17;P.append(card(i%4,.066,.100,'@cards',Rm(0,0,a)@np.eye(3),Rm(0,0,a)@A(0,.075,0)+A(0,0,.0016*i)))
    for i in range(6):P.append(card(i%4,.105,.158,f'@orb{i}',Rm(0,0,(i%2)*16-8)))
    ND=dict(weapon=wnode('R',False),cards=dict(parent='haL',local=1,pos=[-.012,-.120,.02],rot=[1.25,.0,.0]),**{f'orb{i}':dict(parent='root',anim='orbit',i=i,n=6,r=.98,y=1.22,sp=.55) for i in range(6)});return P,M,ND
