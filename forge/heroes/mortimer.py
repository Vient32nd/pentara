from sculpt import *
from wuchang import robetex
SEX='M';LIGHT=('#eaf2ff','#4ae8d0','#8a5aff');META=dict(c1='#5affe0',c2='#9a6aff');BODY=dict(uni=1.06,shoulder=1.32,armT=1.14,chestx=1.12,curlR=62,curlL=24)
def build(b,D):
    f=Face(b,ear=.008,eyeh=.80,browang=.44,low=1.10,tilt=.0062,jaw=-.0004,cheek=.0016,smile=.10,browth=1.15);SK='#efe7ea';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#2ae8cc',iris2='#e0fff8',brow='#c4cad8',line='#141018',emit=2.2,pupil='slit',lips='#b88a90',shad=.85,shadow='#4a4a62',blush=.02,contour=.46,warm=[.70,.62,.74])
    mats(M,b,D,SK,main='#262834',mainm=.95,mainr=.28,coat=.5,gold='#c8ccd8',goldr=.20,suit='#0a0a10',cloth='#0e0f16',lining='#12464a',cape='#0c0d14',gem='#3affe0',glow='#7affea',boot='#0c0c12',glove='#0e0e14',leather='#1c181c',bone=dict(c='#d8d2c4',rough=.48,coat=.2),tooth=dict(c='#efe8d8',rough=.35,coat=.3),eyeg=dict(c='#d8fff6',rough=.3,emit=4.2,ec='#2affdc'),dark=dict(c='#050508',rough=.8),iron=dict(c='#4a4e5c',metal=.95,rough=.36,noise=.10,bscale=50),blade=dict(c='#b8c6d6',metal=1,rough=.14,noise=.04),soul=dict(c='#8affea',rough=.3,emit=2.2,ec='#2affdc'),sand=dict(c='#8affea',rough=.4,emit=1.6,ec='#2affdc'),glassc=dict(c='#cfe8f0',metal=.1,rough=.05,coat=1))
    M['gown']=pmat('gown','#ffffff',0,.56,tex=robetex(D+'/gown.png','#0d0e15','#10383a','#4a9a96',seed=5),sheen=.3)
    P.append(nothigh(under(b,glove=True),b,.05,.05))
    # ---- giáp sườn bạc, áo khoác dài mở ngực, cổ dựng
    P+=chest(b,'metal','gold',off=.012,style='pec',ribs=4,ab=3,abmat='metal',gemm='gem',gshape='drop',gsize=(.018,.028));P+=neckguard(b,'metal','gold',h=.042,off=.006,fl=.004,gemm='gem')
    P+=jacket(b,'gown','gold',a0=30,off=.028,open_=7,lapm='gown',tw=.008,ytop=sy+.052,ybot=hy-.01,wide=.004);P+=collar(b,h=.155,a0=62,fl=.055,mat='cape',lin='lining',y=sy+.036,off=.036,pt=.05,tw=.009,back=.02)
    # ---- mũ trùm hạ sau gáy, áo choàng vai rách
    for i,(dy,r_,o,z) in enumerate(((.060,.036,.052,.0),(.030,.032,.074,.0))):
        a=np.linspace(104,256,30);C=T(a,np.full(30,sy+dy)+.030*np.cos((a-180)*D2)-.016,o);P.append(tube(C,r_,'cape' if i else 'gown',raw_=True,k=11,flat=.70,w='chest',taper=lambda t:np.interp(t,[0,.12,.5,.88,1],[.25,.8,1.1,.8,.25])*(1+.10*np.sin(t*44))))
    m,_=mantle(b,L=.20,n=9,tip=.10,mat='cape',lin='lining',off=.040,flare=.06,a0=46,tw=.006);P+=m
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.45,'sh'+S:.55}
        if S=='L':
            q,Sh=pauldron(b,[dict(r=(.122,.104,.112),el0=.42,el1=1.04,az=76,pt=.22,flare=.05,nv=7),dict(r=(.120,.114,.124),el0=-.04,el1=.68,az=86,pt=.30,flare=.08,up=.024,nv=10,tw=.009,fil=baroque(.5,.50,.40,asp=2.0),fr=.0024)],side=S,tilt=13,off=(-.002,.010,0));P+=q;o=Sh(np.array([0.]),np.array([.62]),(.128,.120,.130))[0];q=skull(np.zeros(3),.70,'bone','eyeg',w,res=.0052);xf(q,roty(k*.62)@rotz(-k*.30)@rotx(-.16),o+A(0,.012,.006));P+=q
            for i in range(3):d=nrm(A(k*(.40+.26*i),1-.24*i,-.42));p=o+d*.052;P.append(spike(cr([p,p+d*.06+A(0,.01,0),p+d*.13+A(0,.045,-.01)],12),.0115,.0100,'iron',edge='gold',n=12,ref=A(0,0,1),w=w,prof=lambda t:np.interp(t,[0,.2,1],[.8,1,0])))
        else:
            q,Sh=pauldron(b,[dict(r=(.116,.096,.106),el0=.46,el1=1.06,az=74,pt=.22,flare=.04,nv=7),dict(r=(.114,.106,.116),el0=.18,el1=.80,az=82,pt=.24,flare=.05,nv=8),dict(r=(.110,.114,.122),el0=-.12,el1=.52,az=86,pt=.30,flare=.08,up=.018,nv=10,tw=.009,fil=baroque(.5,.50,.40,asp=2.0),fr=.0024)],side=S,tilt=12,off=(-.002,.008,0));P+=q
        q=sleeve(b,S,t0=.10,L=.225,r1=.086,mat='gown',lin='lining',tip=.05,nf=4,seed=3);P+=q[0] if isinstance(q,tuple) else q;P+=arm(b,S,claw=.026,spk=2,sp=.045,mat='metal',gemm='gem',flare=.016,rere=False,elbow=False);P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=.03,heel=.026,point=.9,flare=.012,gemm='gem')
    # ---- tóc bạc trắng ngắn, mái dài che mắt phải
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#5a6176','#b4bccd','#f2f6ff',streak=.24));P.append(h.cap(L_));r=h.rg;at=facefn(f)
    # sau và đỉnh đầu: lớp ngắn bồng, rủ theo khối đầu
    for ring,(el,nn,L,w) in enumerate(((-2,21,.080,.0135),(12,22,.100,.0140),(26,21,.118,.0145),(40,19,.130,.0150),(54,16,.138,.0155),(67,12,.142,.0160),(80,8,.145,.0165))):
        for i in range(nn):
            az=180+((i-(nn-1)/2)/((nn-1)/2)*(118 if ring<3 else 128));az=az if az<180 else az-360
            continue
            p,d=h.scalp(az,el+r.uniform(-3,3));u=nrm(A(d[0]*(.75-.05*ring)+r.uniform(-.22,.22),-.62+.10*ring+r.uniform(-.14,.14),d[2]*.55-.22-.04*ring+r.uniform(-.12,.12)));l=L*r.uniform(.62,.95);C=cr([p-d*.004,p+d*(.012+.002*ring)+u*l*.38,p+d*(.020+.003*ring)+u*l*.74+A(0,-.006,0),p+d*.010+u*l+A(0,-.018,0)],13);P+=h.clump(C,w,2)
    # mái: rẽ ngôi lệch trái, quét chéo xuống che mắt phải
    for i in range(12):
        t=i/11;az=lerp(24,-66,t);p,d=h.scalp(az,lerp(47,30,t)+r.uniform(-1.5,1.5));xe=lerp(-.012,-.079,t**.92);ye=lerp(-.012,-.040,t)+.010*math.sin(i*2.1);zf=at(np.array([xe]),np.array([max(ye,-.05)]),.0)[0];zm=at(np.array([lerp(xe,p[0]-H[0],.34)]),np.array([.062]),.0)[0]
        C=cr([p-d*.003,p+d*.020+A(-.010,.008,.012),zm+A(0,.004,.026-.008*t),zf+A(.003,.018,.018-.004*t),zf+A(.010,-.004,.010)],20);P+=h.clump(C,.0170-.002*t,2,sway=False)
    for i in range(6):
        t=i/5;az=lerp(-2,-52,t);p,d=h.scalp(az,lerp(58,44,t));xe=lerp(-.024,-.070,t);ye=lerp(.020,-.004,t);zf=at(np.array([xe]),np.array([ye]),.0)[0];C=cr([p-d*.003,p+d*.028+A(-.008,.006,.014),A(lerp(xe,p[0]-H[0],.4),.075,0)+H+A(0,0,.112-.010*t),zf+A(.004,.010,.024)],18);P+=h.clump(C,.0165,2,sway=False)
    # bên trái ngắn, hở mắt
    for i in range(7):
        t=i/6;az=lerp(30,84,t);p,d=h.scalp(az,lerp(44,26,t));xe=lerp(.050,.084,t);ye=lerp(.078,.018,t);C=cr([p-d*.003,p+d*.020+A(.012,.010,.006),H+A(lerp(xe,p[0]-H[0],.45),lerp(.108,.070,t),lerp(.098,.050,t)),H+A(xe,ye,lerp(.090,.036,t))],14);P+=h.clump(C,.0150,2,sway=False)
    for s_,x,L in((1,.072,.085),(-1,.074,.105)):
        for j in range(2):p=H+A(s_*(x+.004*j),.052-.012*j,.030-.022*j);P+=h.clump(cr([p,p+A(s_*.010,-L*.45,.006),p+A(s_*.002,-L,.010)],10),.0125,1,sway=False)
    k=1;P.append(ring3(.0105,.0018,'gold',18,w='head',o=H+A(.0800,-.020,-.004),M=roty(math.pi/2)));P.append(spike([H+A(.081,-.031,-.004),H+A(.082,-.050,-.004),H+A(.081,-.070,-.004)],.0060,.0040,'gem',n=7,ref=A(1,0,0),w='head',prof=lambda t:np.interp(t,[0,.35,1],[.4,1,0])))
    # ---- mũ trùm đen viền bạc, chóp nhọn rủ ra sau
    hd,_=hood(b,f,'cape','lining','gold',r=(.124,.158,.150),y=.082,z=-.010,open_=57,tail=.15,peak=.034,drop=.140,tw=.0075);P+=hd
    # ---- đai xích, đồng hồ cát, váy rách dài chấm đất
    y=hy+.040;P+=belt(b,'leather','gold',gemm=None,h=.046,y=y,off=.020);P+=skull(T(np.array([0.]),np.array([y+.004]),.020)[0],.52,'bone','eyeg','hips',res=.0062)
    for i,(a0,a1,y1,o,sd,fl) in enumerate(((104,256,-.02,.018,6,.36),(-128,-22,.00,.020,3,.30),(22,128,.0,.020,4,.30),(-40,40,.10,.026,8,.16),(-100,-40,.26,.034,9,.22),(40,100,.22,.034,10,.22))):P+=tatter(b,a0,a1,y-.010,max(.015,y1),mat='gown' if i<3 else 'cape',lin='lining',trim='gown',seed=sd,off=o,flare=fl,nu=40,nf=3,full=1.5,wid=1.18,amp=.022,tip=.20,back=.12 if a0>100 else 0,tw=.002)
    cp,_=cape(b,a0=92,y0=sy+.01,y1=.02,tip=.24,n=8,flare=.34,nf=6,amp=.026,shape='bat',off=.055,tw=.003,trim='cape');P+=cp
    for s_ in(1,-1):P+=chainon(np.array([T(np.array([s_*lerp(18,84,t)]),np.array([y-.030-.075*math.sin(t*math.pi)]),.052)[0] for t in np.linspace(0,1,12)]),.030,.0045,.020,'iron',w='hips')
    p=T(np.array([-56.]),np.array([y-.010]),.060)[0];e=p-A(0,.150,0)+nrm(p*[1,0,1])*.022;P+=chainon(cr([p,(p+e)/2+A(0,.03,0),e+A(0,.070,0)],10),.024,.0036,.016,'iron',w='hips')
    P.append(lathe([(0,-.056),(.030,-.052),(.031,-.030),(.006,0),(.031,.030),(.030,.052),(0,.056)],'glassc',22,o=e,w='hips'));P.append(lathe([(0,-.050),(.026,-.048),(.024,-.030),(.004,-.010),(0,-.008)],'sand',18,o=e,w='hips'))
    for s_ in(1,-1):P.append(lathe([(0,s_*.054),(.038,s_*.056),(.040,s_*.064),(.030,s_*.070),(0,s_*.072)],'gold',22,o=e,w='hips'))
    for i in range(4):a=i*math.pi/2+.6;P.append(tube(np.array([e+A(math.cos(a)*.036,-.060,math.sin(a)*.036),e+A(math.cos(a)*.036,.060,math.sin(a)*.036)]),.0035,'gold',n=3,k=6,w='hips'))
    # ---- lưỡi hái: cán gỗ đen xoắn xương, lưỡi khổng lồ viền hồn hỏa
    W='@weapon';C=cr([(.0,-.78,0),(.020,-.45,0),(.0,-.05,0),(-.012,.35,0),(.010,.75,0),(.0,1.02,0)],44);P.append(tube(C,.0155,'iron',raw_=True,k=9,taper=lambda t:1+.10*np.sin(t*50),w=W));P+=grip(.30,.0180,'leather','gold',pommel=None)
    for i in range(16):t=.66+.30*i/15;j=int(t*43);p=C[j];a=i*1.1;P.append(spike([p+A(math.cos(a)*.012,-.014,math.sin(a)*.012),p+A(math.cos(a)*.026,0,math.sin(a)*.026),p+A(math.cos(a)*.034,.026,math.sin(a)*.034)],.0095,.0080,'bone',n=6,ref=A(-math.sin(a),0,math.cos(a)),w=W,prof=lambda t:np.interp(t,[0,.4,1],[.8,1,0])))
    q=skull(np.zeros(3),.80,'bone','eyeg',W,res=.0052);xf(q,roty(-math.pi/2),A(.0,1.02,0));P+=q
    B=cr([(-.02,1.06,0),(-.18,1.17,0),(-.40,1.17,0),(-.62,1.05,0),(-.79,.82,0),(-.86,.56,0)],50);P.append(spike(B,.092,.0135,'blade',edge='soul',n=50,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.08,.35,.7,1],[.42,.80,1.,.62,0])));P.append(spike(B+A(.0,.050,0)*np.interp(np.linspace(0,1,50),[0,.1,.6,1],[.4,1,.7,0])[:,None],.030,.018,'iron',edge='gold',n=50,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.1,.6,1],[1,1,.6,0])))
    P.append(spike(cr([(.02,1.05,0),(.11,1.12,0),(.21,1.12,0),(.29,1.04,0)],16),.034,.014,'iron',edge='soul',n=16,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[1,.8,0])));P.append(spike([[0,1.08,0],[.004,1.20,0],[0,1.34,0]],.024,.018,'iron',edge='gold',n=12,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.8,1,0])))
    for i in range(5):j=8+i*9;p=B[j]-A(0,.030,0);P+=[ring3(.010,.0026,'soul',14,w=W,o=p+A(0,0,.010),M=rotx(math.pi/2))]
    ND['weapon']=wnode('R',True)
    # ---- hồn ma lượn quanh
    for j,(y1,R0,ph,sp) in enumerate(((.72,.50,.0,.7),(1.30,.56,2.2,-.55))):
        W=f'@soul{j}';t=np.linspace(0,1,40);a=ph+t*2.6;C=np.stack([np.cos(a)*R0,.16*np.sin(t*5),np.sin(a)*R0],1);P.append(tube(C,.017,'soul',raw_=True,k=9,taper=lambda t:np.interp(t,[0,.70,.93,1],[.02,.55,1,.35]),w=W));e=C[-3];d=nrm(C[-1]-C[-4]);q=skull(np.zeros(3),.36,'soul','dark',W,tooth='soul',res=.0075);xf(q,align(A(0,1,0),up=tuple(d)),e);P+=q;ND[f'soul{j}']=dict(parent='root',at=[0,y1,0],anim='wheel',a=1,sp=sp,wob=.10,i=j)
    return P,M,ND
