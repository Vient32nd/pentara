from sculpt import *
from cerberus import cracks
SEX='M';LIGHT=('#fff0dc','#ffa02a','#3a7aff');META=dict(c1='#ffb02a',c2='#3a8aff');BODY=dict(uni=1.15,shoulder=1.60,armT=1.58,chestx=1.36,curlR=66,curlL=66)
def cloudtex(out,N=1024,base='#0e1a3c',c1='#2a4a9a',c2='#e8eefc',gold='#e8b04a'):
    """vải chàm vẽ mây cuộn trắng và tia sét"""
    from PIL import Image,ImageDraw
    S=2;im=Image.new('RGB',(N,N),tuple(int(c*255) for c in hexf(base)));d=ImageDraw.Draw(im);q=lambda h:tuple(int(c*255) for c in hexf(h));r=np.random.default_rng(7)
    for i in range(26):
        x,y,s=r.uniform(0,N),r.uniform(0,N),r.uniform(46,96)
        for dx in(-N,0,N):
            for dy in(-N,0,N):
                X,Y=x+dx,y+dy
                if X<-160 or X>N+160 or Y<-160 or Y>N+160:continue
                for k,(ox,oy,rr) in enumerate(((-.8,.1,.42),(-.2,-.2,.62),(.55,0,.46))):
                    for j,cc in enumerate((c2,base,c1)):R=s*rr*(1-.20*j);d.ellipse([X+ox*s-R,Y+oy*s-R,X+ox*s+R,Y+oy*s+R],fill=q(cc))
                    a=np.linspace(0,1,30);R=s*rr*.52;d.line([(X+ox*s+math.cos(t*9+k)*R*(1-t*.8),Y+oy*s+math.sin(t*9+k)*R*(1-t*.8)) for t in a],fill=q(c2),width=4)
    for i in range(9):
        x,y=r.uniform(0,N),r.uniform(0,N);L=[(x,y)]
        for j in range(5):L.append((L[-1][0]+(28 if j%2 else -36)+r.uniform(-8,8),L[-1][1]+r.uniform(30,46)))
        d.line(L,fill=q(gold),width=7)
    im.save(out);return out
def drum(W,o,M=None,r=.125,h=.150):
    """trống trận: thân sơn son, đinh vàng, mặt da vẽ xoáy sét ba nhánh"""
    P=[lathe([(r*.86,-h/2),(r*1.02,-h*.28),(r*1.08,0),(r*1.02,h*.28),(r*.86,h/2)],'laq',34,w=W,M=rotx(math.pi/2))]
    for s_ in(1,-1):
        z=s_*h/2;P.append(lathe([(0,0),(r*.80,0),(r*.88,-.004),(r*.93,-.016),(r*.93,-.028)],'skinD',34,w=W,M=rotx(math.pi/2*s_),o=(0,0,z)));P.append(ring3(r*.93,.0058,'gold',38,w=W,o=(0,0,z-s_*.020)))
        for i in range(16):a=i/16*2*math.pi;P.append(ball((math.cos(a)*r*.955,math.sin(a)*r*.955,z-s_*.010),.0062,'gold',W,8))
        for j in range(3):
            a0=j*2*math.pi/3;Q=[(0.02,0.),(.20,.28),(.44,.22),(.40,.52),(.66,.60)];L=[]
            for u,v in Q:a=a0+v*2.0;L.append((math.cos(a)*r*u*1.12,math.sin(a)*r*u*1.12,z+s_*.0030))
            P.append(tube(np.array(L),.0085,'glow',raw_=True,k=5,flat=.35,taper=lambda t:np.interp(t,[0,.5,1],[1.2,1.,.25]),w=W))
    return xf(P,M,o)
def twist(C,r,mat,W,n=3,tw=9.,rs=.60):
    """dây thừng bện"""
    C=np.asarray(C,float);t=np.linspace(0,1,len(C));g=np.gradient(C,axis=0);g/=np.linalg.norm(g,axis=1,keepdims=True);u=np.cross(g,A(.02,1,.03));u/=np.linalg.norm(u,axis=1,keepdims=True);v=np.cross(g,u);return [tube(C+(u*np.cos(t*tw*2*math.pi+k*2*math.pi/n)[:,None]+v*np.sin(t*tw*2*math.pi+k*2*math.pi/n)[:,None])*r*.52,r*rs,mat,raw_=True,k=7,w=W) for k in range(n)]
def build(b,D):
    f=Face(b,eyeh=.66,browang=.62,low=1.12,jaw=.0045,browth=2.4);SK='#c07a58';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={};at=facefn(f)
    def paint(col,x,y,z,ax,fr,mix,mul):
        k=np.zeros_like(x)
        for y0 in(.030,.016):k=np.maximum(k,smooth(.0042,.0026,abs(y-y0+.16*(ax-.05)))*smooth(.024,.030,ax)*smooth(.082,.070,ax))
        k=k*(z>0);return col*(1-k[...,None])+np.array([.10,.26,.70])*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#ffc02a',iris2='#fff4c0',brow='#0c1024',line='#0a0610',emit=2.2,lips='#8a4638',blush=.08,contour=.55,fn=paint)
    mats(M,b,D,SK,main='#8a1420',mainm=.75,mainr=.20,coat=1.,gold='#f0b84a',goldr=.20,suit='#141a30',cloth='#e8dcc4',lining='#c8541a',cape='#101c40',gem='#ffb02a',glow='#ffc04a',boot='#1a1420',glove=SK,leather='#3a2014',laq=dict(c='#a8141c',metal=.10,rough=.14,coat=1.),skinD=dict(c='#f0e2c4',rough=.55,sheen=.2),rope=dict(c='#d8b878',rough=.85,sheen=.3),wrap=dict(c='#e8e0d0',rough=.75,sheen=.2),paperw=dict(c='#fbf8f0',rough=.6),wood_=dict(c='#6a3a1c',rough=.35,coat=.6),lava=dict(c='#ffd070',rough=.3,emit=3.0,ec='#ffa01a'),bluef=dict(c='#6ab8ff',rough=.3,emit=2.6,ec='#2a7aff'))
    M['cloud']=pmat('cloud','#ffffff',0,.52,tex=cloudtex(D+'/cloud.png'),sheen=.3)
    P.append(muscles(nothigh(under(b,glove=False,extra=lambda y,x,z,k:'bodyskin' if y>hy-.03 or k[:2] in('ha','el') else 'suit'),b,.05,.05),b,.82,2))
    # ---- vải quấn ngực, áo khoác mây một bên vai, giáp vai sơn son
    for i in range(19):y=wy-.024+.0142*i;a=np.linspace(0,360,56)[:-1];C=T(a,np.full(55,y)+.006*np.sin(a*D2+i*1.9),.0020+.0012*(i%2));P.append(tube(np.vstack([C,C[:1]]),.0125,'wrap',raw_=True,k=7,flat=.62,w='body'))
    P+=jacket(b,'cloud','gold',a0=34,off=.026,open_=10,lapm='metal',tw=.010,ytop=sy+.052,ybot=hy-.02,wide=.006);P+=collar(b,h=.10,a0=52,fl=.045,mat='cloud',lin='lining',y=sy+.040,off=.034,pt=.02,back=.02,tw=.009)
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.4,'sh'+S:.6};q,Sh=pauldron(b,[dict(r=(.128,.108,.120),el0=.50,el1=1.06,az=76,pt=.10,flare=.03,nv=6,mat='metal'),dict(r=(.128,.114,.126),el0=.22,el1=.80,az=84,pt=.10,flare=.04,nv=7,mat='metal'),dict(r=(.124,.122,.132),el0=-.10,el1=.54,az=90,pt=.12,flare=.08,up=.012,nv=9,tw=.010,fil=baroque(.5,.50,.38,asp=2.2),fr=.0026)],side=S,tilt=12,off=(.004,.010,0));P+=q
        o=Sh(np.array([0.]),np.array([.36]),(.132,.122,.136))[0];q=drum(w,(0,0,0),None,.052,.040);n=nrm(Sh.X*.75+A(0,.35,.45));xf(q,np.stack([nrm(np.cross(A(0,1,0),n)),nrm(np.cross(n,nrm(np.cross(A(0,1,0),n)))),n],1),o+n*.012);P+=q
        F_=b.limbs['fa'+S]
        for i in range(9):t=.30+.062*i;a=np.linspace(0,360,30)[:-1];C=F_(a,np.full(29,t)+.012*np.sin(a*D2+i*2.),.0030);P.append(tube(np.vstack([C,C[:1]]),.0105,'wrap',raw_=True,k=6,flat=.55,w={'el'+S:1.}))
        for t in(.27,.86):a=np.linspace(0,360,40);P+=twist(F_(a,np.full(40,t),.010),.0125,'rope',{'el'+S:1.},3,7)
        U=b.limbs['ua'+S];P+=cracks(lambda a,y,o,U=U:U(a,y,o),[(10,.34),(-40,.42),(60,.46),(110,.40)],8,11+(k>0),w='sh'+S,sp=(12.,.055),r0=.0034)
        P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=.02,heel=.014,point=.4,flare=.012,gemm='gem')
    # ---- dây thừng thiêng to bản quanh hông, giấy trắng gấp sét, váy hakama xẻ
    y=hy+.030;a=np.linspace(0,360,120);P+=twist(T(a,np.full(120,y)+.012*np.cos(a*D2),.050),.044,'rope','hips',3,13);kn=T(np.array([0.]),np.array([y+.004]),.082)[0]
    for s_ in(1,-1):P+=twist(cr([kn,kn+A(s_*.050,.030,.016),kn+A(s_*.085,-.010,.012),kn+A(s_*.040,-.040,.014),kn],30),.022,'rope','hips',3,5);P+=twist(cr([kn,kn+A(s_*.030,-.09,.018),kn+A(s_*.044,-.20,.010)],20),.020,'rope','hips',3,3.5)
    for az in(-62,-34,34,62,118,-118):
        p=T(np.array([az*1.]),np.array([y-.040]),.078)[0];n=nrm(p*A(1,0,1));t=nrm(np.cross(A(0,1,0),n));L=[]
        for j in range(4):
            c=p-A(0,.034+.050*j,0)+t*(.020 if j%2 else -.020)+n*.003*j;V=np.array([c-t*.024+A(0,.030,0),c+t*.024+A(0,.030,0),c+t*.024-A(0,.030,0),c-t*.024-A(0,.030,0)]);V=np.vstack([V,V-n*.002]);P.append(Part(V,np.array([[0,2,1],[0,3,2],[4,5,6],[4,6,7]]),'paperw',None,'hips',sway=np.array([.1+.1*j]*8),name='shide'))
    P+=panel(b,112,248,y-.020,.12,wid=1.14,tip=.02,flare=.22,back=.12,nf=4,amp=.020,seed=6,off=.024,nu=40,mat='cloud',lin='lining',tw=.010,shape='round',full=1.5,lam=.09)
    for s_ in(1,-1):P+=panel(b,min(s_*8,s_*122),max(s_*8,s_*122),y-.018,.14,wid=1.10,tip=.03,flare=.22,nf=3.4,amp=.020,seed=8+s_,off=.028,nu=38,mat='cloud',lin='lining',tw=.010,shape='slant',side=s_,full=1.5,lam=.09)
    P+=panel(b,-15,15,y-.014,.24,wid=1.05,tip=.10,flare=.14,nf=.9,amp=.007,seed=30,off=.052,nu=16,mat='metal' if 0 else 'cape',lin='lining',tw=.010,fil=baroque(.5,.36,.24,asp=.36),full=1.12)
    # ---- râu quai nón bện, tóc búi cao, băng trán
    h=Hair(b,f);L_=LINE['short'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#070a16','#18244a','#5a7ac8',streak=.26));P.append(h.cap(L_));r=h.rg;kn2=H+A(0,.205,-.055)
    for i in range(34):a=i/34*2*math.pi;d=A(math.sin(a),0,math.cos(a));C=cr([H+A(d[0]*.092,.104+.012*max(0,d[2]),d[2]*.104-.006),H+A(d[0]*.082,.165,d[2]*.090-.018),kn2+d*.024],10);P+=h.clump(C,.0180,1,sway=False)
    P+=twist(np.array([kn2+A(math.sin(q)*.030,0,math.cos(q)*.030) for q in np.linspace(0,2*math.pi,30)]),.0110,'rope','head',3,5)
    for i in range(26):a=r.uniform(0,2*math.pi);d=A(math.sin(a),0,math.cos(a));l=r.uniform(.12,.22);P+=h.clump(cr([kn2+d*.012,kn2+d*.034+A(0,l*.44,-.012),kn2+d*.050+A(0,l*.70,-.045),kn2+d*.046+A(r.uniform(-.03,.03),l*.62,-.110)],14),.0165,1)
    for i in range(30):
        q=(i-14.5)/14.5;az=q*74;x=.074*math.sin(az*D2*1.06);yy=-.044+.056*abs(q)**2.2;p=at(np.array([np.clip(x,-.070,.070)]),np.array([max(yy,-.050)]),-.002)[0];d=nrm(A(x*4.,-.95,.42*(1-abs(q))+.05));l=lerp(.125,.045,abs(q))*r.uniform(.85,1.12);P.append(spike(cr([p-d*.006,p+d*l*.45+A(0,0,.008),p+d*l],9),.0125,.0070,'hair',n=9,ref=A(0,.2,1),w='head',prof=lambda t:np.interp(t,[0,.3,1],[.7,1,.05])))
    for s_ in(1,-1):
        for i in range(5):Q=at(np.array([s_*(.004+.008*i)]),np.array([.004-.003*i]),.003)[0];P.append(spike(cr([Q,Q+A(s_*.010,-.010,.006),Q+A(s_*.016,-.030-.006*i,.002)],7),.0070,.0050,'hair',n=7,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.3,1],[.7,1,.1])))
    hb=[h.scalp(a_,lerp(34,26,abs(a_)/180.))[0]+h.scalp(a_,lerp(34,26,abs(a_)/180.))[1]*.010 for a_ in np.linspace(-180,180,49)];P+=[tube(np.array(hb)+A(0,yy,0),.0105,'cloth',raw_=True,k=8,w='head') for yy in(-.011,.0,.011)];P+=gem(hb[24]+A(0,0,.006),A(0,.25,1),A(0,1,0),.013,.016,'gem','gold','oval',w='head')
    for s_ in(1,-1):e=hb[0];P.append(spike(cr([e,e+A(s_*.03,-.05,-.06),e+A(s_*.05,-.17,-.09),e+A(s_*.04,-.30,-.08)],14),.0190,.0030,'cloth',n=14,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.2,.9,1],[.6,1,1,.6]),sway=.5))
    # ---- vòng tám trống trận sau lưng
    W='@halo';R=.70;P.append(ring3(R,.0190,'laq',88,w=W));P.append(ring3(R-.035,.0065,'gold',84,w=W));P.append(ring3(R+.035,.0065,'gold',84,w=W))
    for i in range(8):
        a=i/8*2*math.pi+math.pi/8;d=A(math.cos(a),math.sin(a),0);P+=drum(W,d*R,rotz(a-math.pi/2),.128,.160);a2=a+math.pi/8;d2=A(math.cos(a2),math.sin(a2),0);P.append(ball(d2*R,.030,'gold',W,16));P+=[spike([d2*(R+.02),d2*(R+.08),d2*(R+.17)],.020,.008,'gold',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.5,1,0]))]
        L=[d*(R-.13)+A(0,0,0)];
        for j in range(5):L.append(L[0]*(1-.10*(j+1))+A(-d[1],d[0],0)*(.030 if j%2 else -.030))
        P.append(tube(np.array(L),.0060,'bluef' if i%2 else 'lava',raw_=True,k=5,taper=lambda t:1-.75*t,w=W))
    ND['halo']=dict(parent='chest',at=[0,cy+.26,-.40],anim='spin',sp=.10)
    # ---- đôi dùi trống
    for S,nm in(('R','weapon'),('L','weapon2')):
        W='@'+nm;P.append(lathe([(0,-.16),(.017,-.155),(.018,-.13),(.0155,-.10),(.0160,.10),(.0200,.30),(.0250,.42),(.0270,.47),(.0240,.50),(0,.505)],'wood_',20,w=W));P+=twist(np.array([[0,-.09+.016*i,0] for i in range(12)],float)+0,.0165,'rope',W,3,4,rs=.40) if 0 else [ring3(.0185,.0040,'gold',20,w=W,o=(0,yy,0),M=rotx(math.pi/2)) for yy in(-.115,.105,.30)]
        P.append(lathe([(.0235,.38),(.0300,.385),(.0310,.44),(.0295,.505),(.0200,.525),(0,.53)],'gold',22,w=W));P+=[tube(np.array([[math.cos(a)*.0312,.392,math.sin(a)*.0312],[math.cos(a+.5)*.0318,.44,math.sin(a+.5)*.0318],[math.cos(a+.2)*.0300,.500,math.sin(a+.2)*.0300]]),.0034,'glow',n=5,k=5,w=W) for a in(0,2.09,4.19)]
        for i in range(5):a=i/5*2*math.pi;P.append(spike(cr([A(math.cos(a)*.006,-.155,math.sin(a)*.006),A(math.cos(a)*.016,-.20,math.sin(a)*.016),A(math.cos(a)*.014,-.27,math.sin(a)*.014)],7),.0055,.0050,'laq',n=7,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.9,1],[1,.8,1.,.5]),sway=.3))
        ND[nm]=wnode(S,False)
    return P,M,ND
