from tattoo import *
from wuchang import robetex
SEX='M';LIGHT=('#fff0e0','#2ad8c8','#ff4a5a');META=dict(c1='#2ad8c8',c2='#ff4a5a');BODY=dict(uni=1.065,shoulder=1.38,armT=1.30,chestx=1.20,curlR=62,curlL=36)
def build(b,D):
    f=Face(b,eyeh=.70,browang=.52,low=1.12,tilt=.004,jaw=.0038,browth=2.1);SK='#e2ab86';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    def mark(col,x,y,z,ax,fr,mix,mul):
        # nét mực dưới mắt trái và vạch bên má
        for x0,y0,L,w in((.034,-.004,.030,.0016),(.041,-.002,.022,.0013)):k=np.exp(-((x-x0-.12*(y0-y))/w)**2)*smooth(y0,y0-.003,y)*smooth(y0-L,y0-L+.012,y)*(z>0);col=col*(1-k[...,None])+np.array([.05,.10,.14])*k[...,None]
        return col
    P,M=face_parts(f,D,skin=SK,iris='#22d8c8',iris2='#d8fff4',brow='#12161c',line='#0c0a0e',emit=1.5,lips='#b06a5a',blush=.05,contour=.30,fn=mark)
    mats(M,b,D,SK,main='#1a2230',mainm=.95,mainr=.26,coat=.6,gold='#e8b860',goldr=.20,suit='#14161e',cloth='#8a1424',lining='#a81c30',cape='#12161e',gem='#22e0cc',glow='#3affe8',boot='#14161c',glove=SK,leather='#241a18',white=dict(c='#efe8dc',rough=.65,sheen=.2),bam=dict(c='#6a4a24',rough=.35,coat=.7),ink=dict(c='#070b10',metal=.25,rough=.10,coat=1.),needle=dict(c='#dfe8f0',metal=1,rough=.14))
    M['bodyskin']=pmat('bodyskin','#ffffff',0,.42,tex=canvas(b,D+'/body.png',SK),vcol=False);M['gown']=pmat('gown','#ffffff',0,.5,tex=robetex(D+'/gown.png','#0e1118','#12363e','#d8a850',seed=9),sheen=.3)
    P.append(muscles(nothigh(under(b,glove=False,extra=lambda y,x,z,k:'bodyskin' if y>hy-.03 or k[:2] in('ha','el') else 'suit'),b,.05,.05),b,1.12,2))
    # ---- đai bụng quấn vải trắng, áo kimono tuột xuống ngang hông
    for i in range(9):y=hy+.058+.0128*i;a=np.linspace(0,360,48)[:-1];C=T(a,np.full(47,y)+.0040*np.sin(a*D2+i*2.4),.0012+.0010*(i%2));P.append(tube(np.vstack([C,C[:1]]),.0098,'white',raw_=True,k=7,flat=.78,w='body'))
    for i,(dy,r_,o) in enumerate(((.036,.026,.032),(.010,.030,.040))):a=np.linspace(0,360,60)[:-1];C=T(a,np.full(59,hy+dy)+.010*np.sin(a*D2*2+i*2)+.012*np.cos(a*D2+i),o);P.append(tube(np.vstack([C,C[:1]]),r_,'gown' if i else 'cloth',raw_=True,k=10,flat=.72,w='body',taper=lambda t,i=i:1+.16*np.sin(t*40+i)))
    P+=belt(b,'cloth','gold',gemm='gem',h=.026,y=hy+.022,off=.066,size=(.024,.020),shape='oval')
    y=hy+.004;P+=panel(b,108,252,y,.17,wid=1.12,tip=.08,flare=.18,back=.12,nf=3,amp=.017,seed=6,off=.036,nu=38,mat='gown',lin='lining',tw=.008,full=1.46,lam=.09)
    P+=panel(b,-34,112,y,.24,wid=1.05,tip=.10,flare=.16,nf=3,amp=.016,seed=8,off=.040,nu=40,mat='gown',lin='lining',tw=.008,shape='slant',side=1,full=1.44,lam=.09);P+=panel(b,-112,-40,y,.20,wid=1.08,tip=.10,flare=.18,nf=2,amp=.015,seed=9,off=.034,nu=30,mat='gown',lin='lining',tw=.008,shape='slant',side=-1,full=1.42,lam=.09)
    for s_ in(1,-1):P+=panel(b,min(s_*66,s_*104),max(s_*66,s_*104),hy+.034,.40,wid=1.45,tip=.04,flare=.13,nf=1.6,amp=.022,seed=14+s_,off=.078,nu=24,mat='gown',lin='lining',tw=.008,shape='round',full=1.5,lam=.08)
    # ---- dây chuyền, khuyên, nhẫn cổ tay, băng tay
    P+=beads(b,29,.0085,150,sy+.046,.105,4,.012,('ink','gold'),7,big=1)
    for S in 'LR':
        F_=b.limbs['fa'+S]
        for i in range(5):t=.80+.035*i;C=F_.ring(t,.0042,wob=lambda a,i=i:.022*np.sin(a*D2+i*2.6));P.append(tube(np.vstack([C,C[:1]]),.0078,'white',raw_=True,k=6,flat=.45,w={'el'+S:1.}))
        P+=cuffs(b,S,'ua',((.52,.05),),'metal','gold',.010,gemm='gem' if S=='R' else None);P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=.02,heel=.016,point=.6,flare=.010,gemm='gem')
        k=1 if S=='L' else -1;P.append(ring3(.0105,.0018,'gold',18,w='head',o=H+A(k*.0795,-.022,-.004),M=roty(math.pi/2)))
    # ---- tóc vuốt lệch, hai bên cạo sát
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#07090d','#10222a','#34d0c4',streak=.30));M['shave']=pmat('shave','#1a1c22',0,.7);P.append(h.cap(L_,mat='shave'));r=h.rg
    for ring,(nn,L,w,azm,e0) in enumerate(((13,.200,.0185,40,30),(13,.235,.0200,46,42),(12,.250,.0205,54,54),(11,.250,.0210,62,66),(9,.235,.0210,74,78))):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm+4;p,d=h.scalp(az,e0+r.uniform(-2,2));L2=L*r.uniform(.86,1.2);sd=.52+.25*r.random();u=nrm(d*.55+A(sd,.60-.05*ring,-.38-.12*ring));C=cr([p-d*.004,p+u*L2*.34+d*.016,p+u*L2*.68+A(.018,-.012,-.016)+d*.016,p+u*L2+A(.040,-.052-.02*r.random(),-.036)],16);P+=h.clump(C,w,2)
    for i in range(12):
        az=180+(i-5.5)*13;p,d=h.scalp(az if az<180 else az-360,58-8*(i%2));u=nrm(d*.5+A(.25,.30,-.7));L2=.20*r.uniform(.85,1.2);C=cr([p-d*.004,p+u*L2*.35+d*.012,p+u*L2*.7+A(.01,-.02,-.02),p+u*L2+A(.03,-.07,-.03)],14);P+=h.clump(C,.020,2)
    # ---- cần châm mực: thân tre, chùm kim, tua đỏ
    W='@weapon';P+=grip(.20,.0125,'leather','gold',pommel='gem');y0=.10
    P.append(lathe([(.0085,y0),(.0125,y0+.01),(.0110,y0+.03),(.0105,y0+.145),(.0135,y0+.155),(.0105,y0+.165),(.0100,y0+.300),(.0130,y0+.310),(.0100,y0+.320),(.0092,y0+.470),(.0150,y0+.480),(.0160,y0+.500),(.0085,y0+.520)],'bam',18,w=W,trimrows=(9,10)))
    for i in range(4):y=y0+.02+.155*i;P.append(ring3(.0128,.0030,'gold',18,w=W,o=(0,y,0)))
    for i in range(11):q=(i-5)/5;P.append(spike([[q*.006,y0+.505,0],[q*.030,y0+.575,0],[q*.040,y0+.700+.045*(1-q*q),0]],.0036,.0036,'needle',n=7,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.7,1],[1,.9,0])))
    P.append(plate(lambda u,v:np.stack([(u*2-1)*(.012+.026*v),y0+.512+.052*v+.012*np.sin(v*3)*(1-(u*2-1)**2),.007*np.cos((u*2-1)*1.5)*0+.0075],-1),'metal','gold',tw=.003,ht=.001,th=.015,nu=8,nv=6,out=A(0,0,1),back=True,backmat='metal',w=W,name='comb'))
    for i in range(7):a=i/7*2*math.pi;d=A(math.cos(a),0,math.sin(a))*.006;P.append(spike(cr([A(.0,y0+.500,0)+d,A(.030,y0+.44,.0)+d*2,A(.052,y0+.33,.0)+d*2.4,A(.050,y0+.22,0)+d*2],12),.0050,.0050,'cloth',n=10,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.9,1],[.7,1,.6]),sway=.35))
    P.append(ball((0,y0+.735,0),.0105,'ink',W,14));ND['weapon']=wnode('R',False)
    # ---- dòng mực sống bay quanh người
    for j,(R0,y1,tw_,ph,rm) in enumerate(((.60,.95,.34,.0,.0150),(.52,1.28,-.28,2.1,.0120))):
        W=f'@ink{j}';t=np.linspace(0,1,56);a=ph+t*4.3;C=np.stack([np.cos(a)*R0*(1+.10*np.sin(t*9)),tw_*np.sin(t*math.pi*1.4)+.05*np.sin(t*14),np.sin(a)*R0*(1+.10*np.sin(t*9))],1);P.append(tube(C,rm,'ink',raw_=True,k=9,flat=.55,taper=lambda t:np.sin(np.clip(t*.97+.02,0,1)*math.pi)**.75*(1+.30*np.sin(t*38)),w=W));P.append(tube(C+A(0,.030,0)+A(0,1,0)*(.012*np.sin(t*21))[:,None],rm*.34,'ink',raw_=True,k=6,taper=lambda t:np.sin(np.clip(t,0,1)*math.pi)**.6,w=W))
        for i in range(9):k=i/8;q=C[int(3+k*50)];P.append(ball(q+A(.03*math.cos(i*2.4),.035+.03*math.sin(i*1.7),.03*math.sin(i*2.4)),.0048+.0042*abs(math.sin(i*1.9)),'ink' if i%3 else 'glow',W,10))
        ND[f'ink{j}']=dict(parent='root',at=[0,y1,0],anim='wheel',a=1,sp=(.55,-.42)[j],wob=.10,i=j)
    return P,M,ND
