from more import *
from nezha import flamep
from wuchang import robetex
SEX='M';LIGHT=('#ffe8d8','#ff4a2a','#5a9aff');META=dict(c1='#ff4a2a',c2='#ffc84a');BODY=dict(uni=1.10,shoulder=1.46,armT=1.44,chestx=1.28,curlR=48,curlL=48)
def moodface(kind,W,s=1.):
    """một trong ba mặt A Tu La: 0 giận, 1 buồn, 2 vui; tâm ở sống mũi, nhìn về +z"""
    m=('mred','mblue','mgold')[kind];g=('eyeR','eyeB','eyeG')[kind];P=tmask(s=s,ma=m,mb=m,trim='gold',eye=g,mood=1 if kind==2 else -1,w=W,seam=False,back=True,brow='gold')
    for sd in(1,-1):
        if kind==0:
            # mày lửa, nanh, sừng cong
            P.append(spike(cr([A(sd*.010,.034,.066)*s,A(sd*.034,.052,.070)*s,A(sd*.064,.078,.052)*s,A(sd*.084,.112,.026)*s],16),.0105*s,.007*s,'gold',n=14,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.5,1,0])))
            for x,L,u in((.021,.034,1),(.012,.022,1),(.024,.030,-1)):P.append(spike([A(sd*x,-.062-u*.004,.056)*s,A(sd*x*1.08,-.062-u*L*.55,.066)*s,A(sd*x*1.02,-.062-u*L,.062)*s],.0056*s,.0050*s,'ivory',n=8,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.25,1],[.8,1,0])))
            P.append(spike(cr([A(sd*.040,.094,.046)*s,A(sd*.070,.150,.050)*s,A(sd*.074,.215,.020)*s,A(sd*.050,.268,-.012)*s],20),.0165*s,.0150*s,'horn',edge='gold',n=20,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,1],[.9,1,0])))
        elif kind==1:
            for x,L in((.034,.072),(.047,.046)):P.append(spike([A(sd*x,.006,.054)*s,A(sd*(x+.002),.006-L*.6,.056)*s,A(sd*(x+.001),.006-L,.050)*s],.0052*s,.0045*s,'gem2',n=9,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.55,.82,1],[.35,.7,1,0])))
            P.append(tube(cr([A(sd*.008,.074,.062)*s,A(sd*.034,.082,.058)*s,A(sd*.066,.052,.040)*s],12),.0036*s,'gold',raw_=True,k=6,w=W))
        else:
            P.append(tube(cr([A(sd*.012,.060,.066)*s,A(sd*.036,.086,.060)*s,A(sd*.066,.064,.040)*s],12),.0040*s,'mred',raw_=True,k=6,w=W));P.append(lathe([(0,.004),(.0125,.002),(.0135,-.002),(0,-.004)],'mred',16,o=A(sd*.046,-.024,.044)*s,M=align(nrm(A(sd*.55,0,1)))@rotx(math.pi/2),w=W))
            for i in range(3):P.append(spike([A(sd*(.005+.009*i),-.060+.004*i,.062)*s,A(sd*(.005+.009*i),-.068+.004*i,.064)*s,A(sd*(.005+.009*i),-.074+.004*i,.062)*s],.0042*s,.003*s,'ivory',n=4,ref=A(0,0,1),w=W,prof=lambda t:1+0*t))
        # vành tai và khuyên
        P.append(ring3(.012*s,.0026*s,'gold',18,w=W,o=A(sd*.082,-.050,.0)*s,M=roty(sd*1.3)@rotx(math.pi/2)))
    P+=gem(A(0,.092,.060)*s,A(0,.25,1),A(0,1,0),.0105*s,.0150*s,('gem','gem2','gem3')[kind],'gold','drop',w=W)
    for i in range(5):a=(i-2)*.40;d=A(math.sin(a),math.cos(a),-.05);P.append(spike([A(math.sin(a)*.070,.080+.040*math.cos(a),.036)*s,(A(math.sin(a)*.074,.086+.044*math.cos(a),.030)+d*.030)*s,(A(math.sin(a)*.078,.090+.046*math.cos(a),.020)+d*(.062 if i==2 else .046))*s],.0125*s,.0045*s,'gold',n=10,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.4,1],[.55,1,0])))
    return P
def handprop(b,S,pose,node,o,sc,parts,rx=math.pi/2+.12,rot=None):
    """gắn đồ vật vào bàn tay của cánh tay phụ (đồ vật dựng theo hệ vũ khí: cán dọc trục y)"""
    from rig import T4
    R=Rig(b);W=R.world(pose);k=1 if S=='R' else -1;M=W['ha'+S]@T4(rotx(rx),[k*.030,-.076,0]);sh=b.j['sh'+S];xf(parts,M[:3,:3] if rot is None else rot);
    for p in parts:p.v=(p.v+M[:3,3]-sh)*sc+np.asarray(o,float);p.w=node
    return parts
def build(b,D):
    f=Face(b,eyeh=.70,browang=.6,low=1.10);SK='#a4583c';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#ffb020',iris2='#fff0a0',brow='#1a0c0a',line='#140406',emit=2.,lips='#7a2a20',contour=.7)
    mats(M,b,D,SK,main='#7a1420',mainm=.9,mainr=.26,coat=.6,gold='#ffc85a',goldr=.18,suit='#1c1018',cloth='#7a1018',lining='#d8962a',cape='#2a1838',gem='#ff2a1a',glow='#ffb04a',boot='#4a1014',glove=SK,leather='#2a1410',mred=dict(c='#c0141c',metal=.35,rough=.22,coat=.9),mblue=dict(c='#1c4a9a',metal=.35,rough=.22,coat=.9),mgold=dict(c='#e8a83a',metal=.75,rough=.24,coat=.8),eyeR=dict(c='#ffd070',rough=.3,emit=3.4,ec='#ff7a1a'),eyeB=dict(c='#d0f0ff',rough=.3,emit=3.2,ec='#4ab0ff'),eyeG=dict(c='#fff8d0',rough=.3,emit=3.2,ec='#ffd04a'),ivory=dict(c='#fff2dc',rough=.25,coat=.5),horn=dict(c='#1a0c0c',metal=.5,rough=.30,coat=.6),gem2=dict(c='#5ac0ff',rough=.05,emit=1.6,ec='#3aa0ff',coat=1),gem3=dict(c='#ffe07a',rough=.05,emit=1.6,ec='#ffc03a',coat=1),fire1=dict(c='#ff6a14',rough=.4,emit=1.0,ec='#ff4a08'),fire2=dict(c='#ffd86a',rough=.4,emit=1.3,ec='#ffb030'),bead=dict(c='#4a1810',metal=.1,rough=.22,coat=.8))
    M['gown']=pmat('gown','#ffffff',0,.5,tex=robetex(D+'/gown.png','#6a0e18','#1a1238','#e0b050',seed=4),sheen=.3)
    base0=len(P);P.append(muscles(nothigh(under(b,glove=False,extra=lambda y,x,z,k:'bodyskin'),b,.05,.05),b,1.25,2))
    # ---- vòng tràng hạt lớn, kiềng vàng, đai chéo
    P+=beads(b,33,.0190,168,sy+.052,.150,4,.032)
    P+=neckguard(b,'metal','gold',h=.030,off=.007,fl=.006,gemm=None)
    for S in 'LR':
        k=1 if S=='L' else -1;P+=cuffs(b,S,'ua',((.40,.10),),'metal','gold',.012,gemm='gem');P+=arm(b,S,claw=.012,spk=2,sp=.045,mat='metal',gemm='gem',flare=.016,rere=False,glove='leather');P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=.03,heel=.020,point=.7,gemm='gem',flare=.014)
        q,Sh=pauldron(b,[dict(r=(.112,.092,.106),el0=.44,el1=1.02,az=74,pt=.22,flare=.04,nv=7),dict(r=(.108,.104,.114),el0=-.04,el1=.64,az=86,pt=.30,flare=.08,up=.030,nv=10,tw=.009,fil=baroque(.5,.50,.40,asp=2.0),fr=.0024)],side=S,tilt=10,off=(0,.004,0));P+=q
    # ---- thắt lưng mặt quỷ, khố và vạt vải
    y=hy+.040;P+=belt(b,'gown','gold',gemm=None,h=.080,y=y,off=.022);P+=belt(b,'metal','gold',gemm=None,h=.030,y=y,off=.032);q=moodface(0,'hips',.44);xf(q,None,T(np.array([0.]),np.array([y+.004]),.040)[0]);P+=q
    P+=panel(b,122,238,y-.018,.20,wid=1.12,tip=.12,flare=.20,back=.12,nf=3,amp=.016,seed=6,off=.018,nu=34,mat='gown',lin='lining',tw=.008,full=1.44,lam=.09)
    for s_ in(1,-1):P+=panel(b,min(s_*24,s_*124),max(s_*24,s_*124),y-.016,.30,wid=1.08,tip=.14,flare=.20,nf=2.4,amp=.014,seed=8+s_,off=.022,nu=30,mat='gown',lin='lining',tw=.008,shape='slant',side=s_,full=1.42,lam=.09);P+=tasset(b,s_*52,y-.004,L=.20,wd=17,off=.040,flare=.24);P+=tasset(b,s_*86,y-.004,L=.18,wd=16,off=.040,flare=.26)
    P+=panel(b,-18,18,y-.012,.26,wid=1.05,tip=.16,flare=.14,nf=1,amp=.008,seed=30,off=.034,nu=18,mat='cloth',lin='lining',tw=.008,fil=baroque(.5,.40,.24,asp=.45),full=1.12)
    base=[p for p in P[base0:] if not(isinstance(p.w,str) and p.w.startswith('@'))]
    # ---- bốn cánh tay phụ cầm pháp khí
    W='@x';sw=sword(.70,.030,'long',mat='steel',edge='edge',glow='glow',guard='wing',g=.19,gemm='gem',w=W)
    ring=[ring3(.150,.0125,'gold',52,w=W,o=(0,.17,0),M=rotx(math.pi/2)),ring3(.105,.0055,'gold',40,w=W,o=(0,.17,0),M=rotx(math.pi/2))]+[q for i in range(9) for q in flamep(A(math.cos(i*.698)*.155,.17+math.sin(i*.698)*.155,0),A(math.cos(i*.698+.6),math.sin(i*.698+.6),0),.075,.020,W)]+[tube(np.array([[0,-.08,0],[0,.02,0]]),.0125,'leather',n=4,k=9,w=W)]
    vaj=[lathe([(0,-.045),(.013,-.040),(.013,.040),(0,.045)],'gold',14,w=W)]+[lathe([(.010,s_*.040),(.030,s_*.050),(.012,s_*.062)],'gold',16,w=W) for s_ in(1,-1)]+[spike(cr([(math.cos(a)*.010,s_*.055,math.sin(a)*.010),(math.cos(a)*.040,s_*.100,math.sin(a)*.040),(math.cos(a)*.028,s_*.150,math.sin(a)*.028),(0,s_*.178,0)],12),.0085,.0085,'gold',n=12,ref=A(math.sin(a),0,-math.cos(a)),w=W,prof=lambda t:np.interp(t,[0,.4,1],[.8,1,.3])) for s_ in(1,-1) for a in(0,math.pi/2,math.pi,-math.pi/2)]
    trd=[tube(np.array([[0,-.52,0],[0,.10,0],[0,.62,0]]),.0115,'leather',n=8,k=9,w=W)]+[spike(cr([(s_*.004,.60,0),(s_*.062,.66,0),(s_*.066,.76,0),(s_*.054,.90,0)],14),.013,.008,'steel',edge='edge',n=14,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,.7,1],[.8,1,.8,0])) for s_ in(1,-1)]+[spike([[0,.58,0],[0,.76,0],[0,.98,0]],.022,.010,'steel',edge='edge',n=14,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.5,1],[.5,.9,1,0])),lathe([(.012,.54),(.026,.57),(.012,.60)],'gold',16,w=W)]
    ap=[p for p in base if p.name not in('pauldron','pauld0','pauld1')]
    for S in 'LR':
        k=1 if S=='L' else -1
        for j,(dy,dz,pose,prop,rt) in enumerate(((.040,-.075,{'sh':(-.30,0,k*2.25),'el':(-.70,-k*.35,0),'ha':(-.10,0,0)},sw if S=='R' else ring,rotz(k*-.42)@rotx(-.15) if S=='R' else rotz(k*-.30)),(-.090,-.080,{'sh':(-.30,0,k*1.22),'el':(-.95,-k*.45,0),'ha':(-.10,0,0)},vaj if S=='R' else trd,rotz(.55) if S=='R' else rotz(-.10)))):
            n_=f'xa{j}{S}';o_=J['sh'+S]+A(-k*.020,dy,dz);ps={q+S:v for q,v in pose.items()};P+=armcopy(b,ap,S,ps,'@'+n_,o_,.96);P+=handprop(b,S,ps,'@'+n_,o_,.96,prop,rot=rt);ND[n_]=dict(parent='chest',pivot=o_.tolist(),anim='limb',side=k,i=j*2+(k<0),ax=.40,sp=.28)
    # ---- ba mặt quanh đầu: xoay 120 độ mỗi lần đổi tâm trạng
    o=H+A(0,.030,-.004)
    for kd in range(3):
        a=kd*2*math.pi/3;q=moodface(kd,'@faces',1.04);xf(q,roty(a),roty(a)@A(0,0,.040));P+=q
    q=[ring3(.108,.0085,'gold',44,w='@faces',o=(0,.112,-.004)),ring3(.112,.0048,'gold',44,w='@faces',o=(0,.132,-.004))];P+=q;ND['faces']=dict(parent='head',at=o.tolist(),anim='turn3')
    # ---- tóc lửa búi cao
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#1a0406','#7a1008','#ff8a2a',streak=.32));P.append(h.cap(L_));r=h.rg;kn=H+A(0,.200,-.030);HH=[]
    for i in range(30):
        a=i/30*2*math.pi;d=A(math.sin(a),0,math.cos(a));C=cr([H+A(d[0]*.098,.118,d[2]*.108-.004),H+A(d[0]*.082,.172,d[2]*.090-.012),kn+d*.026],10);HH+=h.clump(C,.0190,1,sway=False)
    P.append(ring3(.034,.012,'gold',30,w='head',o=kn));
    for i in range(24):
        a=i/24*2*math.pi+r.uniform(-.1,.1);d=A(math.sin(a),0,math.cos(a));l=r.uniform(.24,.40);HH+=h.clump(cr([kn+d*.014,kn+d*.040+A(0,l*.42,-.010),kn+d*.052+A(0,l*.74,-.040),kn+d*.030+A(r.uniform(-.03,.03),l,-.085)],16),.0165,1)
    P+=HH
    # ---- vòng lửa sau lưng
    W='@halo';P.append(ring3(.50,.0150,'gold',84,w=W));P.append(ring3(.43,.0070,'gold',72,w=W))
    for i in range(18):
        a=i/18*2*math.pi;d=A(math.cos(a),math.sin(a),0);t=A(-math.sin(a),math.cos(a),0);P+=flamep(d*.510,d*.80+t*.55,.17 if i%2 else .125,.036,W)
        if i%2==0:P.append(tube(np.array([d*.43,d*.50]),.0060,'gold',n=2,k=6,w=W));P+=gem(d*.465+A(0,0,.008),A(0,0,1),d,.013,.018,('gem','gem2','gem3')[(i//2)%3],'gold','rhomb',w=W)
    ND['halo']=dict(parent='chest',at=[0,cy+.20,-.30],anim='spin',sp=.22);return P,M,ND
