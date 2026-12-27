# Vật phẩm phong cách huyền ảo: vàng chạm xoắn, đá quý giác cạnh, lõi phát sáng.  python3 icons2.py [tên,tên|all] [cỡ] [mẫu]
import sys;ARG2=sys.argv[:];sys.argv=['x']
import icons as K
from icons import *
_mc={}
def pol(c='#ffcf73',r=.13,m=1.,dk=.30,bp=.0):
    """kim loại đánh bóng: khe tối, mặt sáng gương"""
    q=wear(M('p'+c+str(r),c,r,m),7,.05,bp,dk);return q
def Gd():return pol()
def Gs():return pol('#e6edf8',.12)
def Gk():return pol('#8a6cc8',.16)
K.G=lambda c='#e8a63a',r=.2:pol({'#e8a63a':'#ffcf73','#c98a26':'#e09a34'}.get(c,c),min(r,.17));G=K.G
def jem(c,e=.55,r=.015,t=.55,c2=None):
    """đá quý: trong, giác cạnh, lõi tự sáng, rìa đậm"""
    m=M('j'+c+str(e),c,r,0,1,0);n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=t;b.inputs['IOR'].default_value=1.72;lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.42;rp=n.nodes.new('ShaderNodeValToRGB');q=rp.color_ramp.elements;a=np.array(srgb(c));hi=np.clip(a*.88+.09,0,1) if c2 is None else np.clip(np.array(srgb(c2))*.45+a*.55,0,1);q[0].position=.0;q[0].color=(*hi,1);q[1].position=.85;q[1].color=(*(a*.16),1);z=q.new(.32);z.color=(*a,1);n.links.new(lw.outputs['Facing'],rp.inputs[0]);n.links.new(rp.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e*.62;return m
K.gem=lambda c,e=.35,r=.05:jem(c,min(.95,.35+e*.45));gem=K.gem
def enm(c,r=.12):
    q=K.en(c,.26,.25);return q
def lum(c,k=5):return glow(c,k)
def brl(c,r,mat,n=10,h=None,ax='z',a=0):
    """viên cắt giác hướng ra trước"""
    h=h or r*.9;o=lathe([(0,h*.62),(r*.52,h*.62),(r*.84,h*.34),(r,.0),(r*.62,-h*.45),(0,-h*.8)],(0,0,0),n,mat,smooth=False)
    if ax=='z':o.rotation_euler=(PI/2,0,a)
    else:o.rotation_euler=(0,0,a)
    o.location=b2(np.array([c]))[0];return o
def bez(c,r,mat,t=.028,n=40):return ringZ(c,r,t,mat,n=n)
def drp(c,r,mat,s=1.5,z=.0):
    """đá giọt nước"""
    o=lathe([(0,-r),(r*.62,-r*.78),(r,-r*.1),(r*.80,r*.55),(r*.34,r*s*.86),(0,r*s*1.15)],(0,0,0),9,mat,smooth=False);o.location=b2(np.array([c]))[0];o.scale=(1,.62,1);return o
def vol(c,r,a0,d,mat,t=.040,k=1.15,z=.0,n=46):
    """hoa văn xoắn: thân thuôn, cuộn vào trong"""
    u=np.linspace(0,1,n);R=r*(1-u)**.85+r*.16;A=a0+d*k*TAU*u;P=np.stack([c[0]+R*np.cos(A)-r*1.16*math.cos(a0),c[1]+R*np.sin(A)-r*1.16*math.sin(a0),np.full(n,c[2]+z)],1);horn(P[::3],[t*.35,t,t*.95,t*.8,t*.62],mat,12,3);b=lathe([(0,-t*1.5),(t*1.5,0),(0,t*1.5)],tuple(P[-1]),12,mat);return P
def svol(y,x,r,mat,up=1,t=.036,z=.05,k=1.1):
    for s in(-1,1):vol((s*x,y,z),r,PI/2*up if 0 else (PI*.5 if up>0 else -PI*.5),s*up,mat,t,k)
def tongue(p,h,w,lean,mat,z=.0,curl=.3,n=16):
    """lưỡi lửa cong"""
    x,y=p;return horn([(x,y,z),(x+lean*.35-curl*.12,y+h*.34,z+.05),(x+lean*.75+curl*.14,y+h*.68,z+.04),(x+lean,y+h,z)],[w*.75,w,w*.55,.006],mat,n,8)
def flm(c0,c1,c2,k):
    m=M('fl'+c0+c1+c2+str(k),c1,.35);n=m.node_tree;b=n.nodes['Principled BSDF'];lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.5;rp=n.nodes.new('ShaderNodeValToRGB');q=rp.color_ramp.elements;q[0].position=.0;q[0].color=(*srgb(c2),1);q[1].position=.92;q[1].color=(*(np.array(srgb(c0))*.55),1);z=q.new(.42);z.color=(*srgb(c1),1);z=q.new(.72);z.color=(*srgb(c0),1);n.links.new(lw.outputs['Facing'],rp.inputs[0]);n.links.new(rp.outputs[0],b.inputs['Emission Color']);n.links.new(rp.outputs[0],b.inputs['Base Color']);b.inputs['Emission Strength'].default_value=k;b.inputs['Coat Weight'].default_value=.6;return m
def fire3(p,s=1.,z=.0,c=('#ff3a0a','#ff8a1a','#ffe27a'),k=(1.6,3.,6.)):
    x,y=p;bl=srgb(c[0])[2]>srgb(c[0])[0];A,B,D=(flm('#0a1cff','#1f62ff','#56b4ff',.62),flm('#1a86ff','#58c4ff','#c4f0ff',.80),lum('#e4f8ff',2.2)) if bl else (flm('#e01404','#ff4a08','#ff9420',.62),flm('#ff6a0a','#ffa81e','#ffe066',.80),lum('#fff0b0',2.2))
    for a,h,w,l,q in((-.30,.62,.15,-.20,1),(.30,.66,.15,.22,-1),(-.14,.92,.18,-.06,-1),(.14,.86,.17,.12,1),(0,1.12,.20,.02,1)):tongue((x+a*s,y),h*s,w*s,l*s,A,z-.04,.4*q*s)
    for a,h,w,l,q in((-.14,.52,.12,-.08,1),(.15,.50,.12,.10,-1),(.0,.76,.14,.02,1)):tongue((x+a*s,y),h*s,w*s,l*s,B,z+.12*s,.35*q*s)
    tongue((x,y+.02),.42*s,.10*s,.0,D,z+.22*s,.2*s)
def wing3(s,p,L,mat,n=4,z=0,a0=1.15,da=.34,w=.11,gm=None):
    """cánh bằng lưỡi kim loại cong, gọn, không lông"""
    for i in range(n):
        a=a0-da*i;l=L*(1-.17*i);d=np.array([math.cos(a)*s,math.sin(a)]);q=np.array([-d[1]*s,d[0]*s]);c=np.array(p)+np.array([s*.03*i,-.09*i]);horn([(*c,z-.05*i),(*(c+d*l*.36-q*l*.13*s),z+.04-.05*i),(*(c+d*l*.74-q*l*.06*s),z+.02-.05*i),(*(c+d*l+q*l*.10*s),z-.05*i)],[w*.62,w*(1-.10*i),w*.66,.006],mat if (i%2==0 or gm is None) else gm,14,8)
def beads(c,r,n,s,mat,z=0,a0=0):
    for i in range(n):a=a0+i*TAU/n;lathe([(0,-s),(s*.8,-s*.5),(s,0),(s*.8,s*.5),(0,s)],(c[0]+r*math.cos(a),c[1]+r*math.sin(a),z),10,mat)
def disc3(R,mat,rim,z=0,d=.16,n=72,t=.06):ext(ng(n,R),d,mat,.03,z);ringZ((0,0,z+d*.35),R,t,rim);ringZ((0,0,z+d*.52),R*.86,t*.35,rim)
def crown(y,s,mat,gm,n=3,z=.05):
    P=[(-.50,0),(-.60,.42),(-.30,.20),(0,.62),(.30,.20),(.60,.42),(.50,0)];ext(np.array(P)*s+[0,y],.16,mat,.03,z);horn([(-.52*s,y,z+.05),(0,y-.05*s,z+.12),(.52*s,y,z+.05)],[.06*s]*3,mat,14,8)
    for x,h in((-.60,.44),(0,.64),(.60,.44)):brl((x*s,y+h*s+.03,z+.04),.075*s,gm,8)
    brl((0,y+.14*s,z+.12),.10*s,gm,8)
def halo(R,mat,n=24,L=.14,z=-.12,w=.022,gm=None):
    # vành tròn hai lớp, điểm hạt ngọc đều nhau, bốn mũi thoi ở bốn hướng
    ringZ((0,0,z),R,.030,mat);ringZ((0,0,z),R-.075,.012,mat);gm=gm or lum('#fff2d0',2.2)
    for i in range(n):a=i*TAU/n;lathe([(0,-.030),(.026,0),(0,.030)],(R*math.cos(a),R*math.sin(a),z+.02),8,gm if i%2 else mat)
    for i in range(4):
        a=i*PI/2;c,s_=math.cos(a),math.sin(a);ext([(c*(R-.06)-s_*0,s_*(R-.06)),(c*(R+.02)-s_*.055,s_*(R+.02)+c*.055),(c*(R+.17),s_*(R+.17)),(c*(R+.02)+s_*.055,s_*(R+.02)-c*.055)],.07,mat,.015,z)
J={}
def coinN(R=.92,full=True,d=.16):
    g=Gd();i=pol('#e59a30',.2);ext(ng(72,R),d,g,.05);ext(ng(72,R*.80),d+.004,i,0)
    for sg in(1,-1):
        z=sg*(d/2+.012);ringZ((0,0,z),R*.82,.034,g);pent(R*.60,0,g,z+.012*sg,.040)
        if full:brl((0,0,z+.01*sg),R*.20,jem('#38a8ff',.8),10,R*.16)
    if full:
        for k in range(36):a=k*TAU/36;lathe([(0,-.032),(.032,0),(0,.032)],(R*.91*math.cos(a),R*.91*math.sin(a),d/2+.01),8,g)
def coinS(R,d):
    g=pol('#ffcf73',.20,1.,.12);d=max(d,R*.30);lathe([(0,-d*.32),(R*.74,-d*.32),(R*.80,-d*.5),(R*.94,-d*.5),(R,-d*.36),(R,d*.36),(R*.94,d*.5),(R*.80,d*.5),(R*.74,d*.32),(0,d*.32)],(0,0,0),44,g).rotation_euler=(PI/2,0,0);ext(np.array(star(5,R*.52,R*.22)),d*.98,pol('#ffe09a',.15,1.,.2),R*.03)
K.coin1=lambda R=.92,mat=None,d=.17:coinN(R,True,d) if R>.5 else coinS(R,d)
J['coin']=lambda:rot(grp(coinN),0,-.42,0)
J['coins1']=lambda:K.pile(9,3);J['coins2']=lambda:(K.pile(26,5),brl((.52,-.40,.62),.17,jem('#38a8ff',.8),10),brl((-.60,-.44,.52),.13,jem('#ff3a6a',.8),10))
J['coins3']=lambda:(K.pile(54,8),brl((.42,-.12,.66),.19,jem('#38a8ff',.8),10),brl((-.52,-.22,.62),.17,jem('#ff3a6a',.8),10),brl((.02,-.46,.92),.15,jem('#8a5aff',.8),10),brl((.80,-.52,.44),.13,jem('#3affa0',.8),10))
def dustN(big=0):
    a,b,c=jem('#8a4aff',.75),jem('#4a9aff',.75),jem('#e05aff',.75);L=[((0,-.80,0),1.74,.30,a,(0,0)),((.42,-.76,.12),1.12,.22,b,(.12,.42)),((-.42,-.76,.10),1.22,.23,c,(.10,-.40)),((.20,-.74,.40),.72,.16,c,(.45,.20)),((-.18,-.74,.42),.64,.15,b,(.50,-.16))]
    if big:L+=[((.80,-.74,.05),.82,.18,a,(.1,.75)),((-.82,-.74,.02),.76,.17,b,(.1,-.78)),((.50,-.74,.46),.50,.13,a,(.6,.5)),((-.54,-.74,.44),.52,.13,a,(.6,-.5))]
    for x in L:crystal(*x)
    r=np.random.default_rng(2)
    for _ in range(16 if big else 10):p=(r.uniform(-.85,.85),r.uniform(-.1,.85),r.uniform(-.1,.6));lathe([(0,-.055),(.022,0),(0,.055)],p,4,lum('#e2c8ff',7),smooth=False)
J['dust']=lambda:dustN();J['dust2']=lambda:dustN(1)
def casket():
    g=Gd();b=enm('#4a1488');w=1.42;d=.98;box((0,-.42,0),(w,.72,d),b,.06)
    for s in(-1,1):
        for q in(-1,1):horn([(s*w*.5,-.80,q*d*.5),(s*w*.5,-.40,q*d*.5),(s*w*.5,-.04,q*d*.5)],[.085,.07,.085],g,14,8)
        lathe([(0,-.12),(.11,-.08),(.12,0),(.08,.09),(0,.10)],(s*w*.5,-.86,d*.5),16,g)
    for y in(-.78,-.07):tube([(-w/2,y,d/2),(w/2,y,d/2),(w/2,y,-d/2),(-w/2,y,-d/2)],.045,g,True)
    box((0,-.02,0),(w*.86,.10,d*.80),lum('#ffd98a',7),.02)
    def lid():
        n=22;a=np.linspace(0,PI,n);P=np.stack([np.cos(a)*d*.52,np.sin(a)*.46],1);v=np.concatenate([np.c_[np.full(n,x),P[:,1],P[:,0]] for x in(-w/2,w/2)]);f=[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[tuple(range(n)),tuple(range(2*n-1,n-1,-1)),(0,n,2*n-1,n-1)];obj('lid',v,f,[enm('#5a1aa0')],smooth=False)
        for x in(-w/2,-w*.22,w*.22,w/2):tube(np.c_[np.full(n,x),P[:,1]*1.03,P[:,0]*1.03],.045 if abs(x)>w*.3 else .032,g)
        tube([(-w/2,0,d*.52),(w/2,0,d*.52)],.05,g)
    e=rot(grp(lid),-.62,0,0);e.location=b2(np.array([(0,.02,-.02)]))[0]
    ext(np.array(ng(6,.21))+[0,-.20],.12,g,.03,d/2+.05);brl((0,-.20,d/2+.12),.145,jem('#ff3a7a',.9),10);svol(-.46,.34,.15,g,1,.026,d/2+.03)
J['gift']=lambda:rot(grp(casket),.18,.42,0)
def orbN():
    g=Gd();lathe([(0,-.96),(.58,-.96),(.62,-.88),(.46,-.78),(.20,-.68),(.16,-.60),(.34,-.50),(0,-.48)],(0,0,0),48,g);beads((0,-.0),.0,1,.001,g)
    o=lathe([(r_*math.cos(a),r_*math.sin(a)) for r_ in(.60,) for a in np.linspace(-PI/2,PI/2,26)],(0,.12,0),64,jem('#4a5aff',.42,.02,.75,'#a8f0ff'));ext(star(4,.36,.075,c=(0,.12)),.05,lum('#e8f4ff',6),.01,.38);ext(star(4,.20,.05,45,c=(0,.12)),.05,lum('#bfe0ff',5),.01,.38)
    for k in range(5):a=k*TAU/5+PI/2;horn([(.26*math.cos(a),-.56,.26*math.sin(a)),(.62*math.cos(a),-.30,.62*math.sin(a)),(.68*math.cos(a),.08,.68*math.sin(a)),(.54*math.cos(a),.36,.54*math.sin(a))],[.075,.06,.045,.012],g,12,8)
    r=rot(grp(lambda:(ringZ((0,0,0),.80,.026,g),beads((0,0),.80,8,.05,jem('#ff5ad0',.9)))),1.22,.0,.30);r.location=b2(np.array([(0,.12,0)]))[0]
J['x']=orbN
def coreN():
    g=Gd();st=vein(M('rk2','#6a7a70',.6),3.2,.6,'#2a3a34',.5)
    crystal((0,-.60,.0),1.20,.36,jem('#1aff8a',.9,.015,.5,'#d8ffe8'),(0,0),7)
    r=np.random.default_rng(4)
    for i in range(9):
        a=i*TAU/9+.2;R=.62+.06*(i%2);p=np.array([R*math.cos(a),R*.86*math.sin(a)-.02,.14*math.sin(i*2.1)]);o=lathe([(0,-1),(.62,-.72),(1,-.1),(.78,.60),(0,1)],(0,0,0),6,st,smooth=False);o.scale=(.17+.05*(i%3==0),.17,.25);o.rotation_euler=(r.uniform(-.5,.5),a,r.uniform(0,3));o.location=b2(np.array([p]))[0]
    for x,z,s in((1.15,.30,1.),(1.30,-.72,.92)):rot(grp(lambda:(ringZ((0,0,0),.90*s,.034,g),beads((0,0),.90*s,6,.060,g))),x,0,z)
J['r-core']=coreN
def clawN():
    g=Gd();iv=vein(M('iv','#ffe9c8',.16,0,1),2.,.5,'#ff9a4a')
    fire3((.10,-.55),.95,-.40,('#ff5a1a','#ffa03a','#fff0a0'),(1.1,2.2,4.))
    horn([(-.42,.52,0),(.20,.42,.10),(.56,-.10,.12),(.30,-.92,.02)],[.27,.24,.15,.008],iv,32,16)
    o=grp(lambda:(lathe([(.0,.34),(.17,.30),(.30,.18),(.33,.02),(.29,-.06),(.32,-.12),(.27,-.18)],(0,0,0),36,g),beads((0,0),0,1,.001,g)));e=rot(o,0,0,1.02);e.location=b2(np.array([(-.40,.54,0)]))[0]
    brl((-.34,.50,.30),.15,jem('#ff3a2a',.95),10);bez((-.34,.50,.29),.165,g,.030);ringZ((-.74,.80,0),.12,.038,g);vol((.02,.30,.30),.15,2.4,-1,g,.030);vol((-.10,.66,.26),.12,.6,1,g,.026)
J['r-claw']=clawN
def glassN():
    g=Gd();gl,n,b=new_mat('hg2');b.inputs['Base Color'].default_value=(.86,1,.98,1);b.inputs['Roughness'].default_value=.0;b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.10
    lathe([(0,-.62),(.38,-.60),(.46,-.44),(.40,-.24),(.16,-.07),(.055,0),(.16,.07),(.40,.24),(.46,.44),(.38,.60),(0,.62)],(0,0,0),56,gl)
    s=lum('#6affe8',2.4);lathe([(0,-.58),(.36,-.56),(.40,-.44),(.24,-.32),(0,-.18)],(0,0,0),44,s);lathe([(.02,.05),(.22,.18),(.34,.30),(0,.27)],(0,0,0),44,s);lathe([(.022,-.3),(.022,.1)],(0,0,0),12,lum('#c8fff4',6))
    for q in(1,-1):
        lathe([(0,q*.60),(.46,q*.60),(.60,q*.66),(.64,q*.72),(.58,q*.80),(.40,q*.84),(.16,q*.90),(0,q*.92)],(0,0,0),48,g);o=lathe([(0,-.12),(.10,-.02),(.07,.07),(0,.14)],(0,q*1.0,0),8,jem('#ff5a8a',.9),smooth=False)
        beads((0,0),0,1,.001,g)
        for k in range(8):a=k*TAU/8;lathe([(0,-.05),(.05,0),(0,.05)],(.62*math.cos(a),q*.72,.62*math.sin(a)),8,jem('#38d8c8',.8),smooth=False)
    for k in range(3):
        a0=k*TAU/3+.5;t=np.linspace(0,1,20);tube(np.stack([.55*np.cos(a0+t*1.9),-.62+1.24*t,.55*np.sin(a0+t*1.9)],1),.045,g)
J['r-glass']=lambda:rot(grp(glassN),.14,0,.14)
def bootN(c,gc,wc,sw):
    g=Gd();b=enm(c,.16);S=[(-.16,.92,0),(-.14,.50,0),(-.12,.05,0),(-.02,-.36,0),(.30,-.56,.0),(.68,-.60,0),(.98,-.44,0)];horn(S,[.33,.27,.235,.27,.225,.16,.02],b,36,12)
    lathe([(.30,-.06),(.38,.02),(.42,.12),(.36,.16),(.28,.10)],(-.16,.90,0),40,g);
    for p,r,ax in(((-.135,.42),.285,0),((-.12,.02),.252,0)):o=lathe([(r*.93,-.05),(r+.02,-.03),(r+.02,.03),(r*.93,.05)],(p[0],p[1],0),40,g)
    horn([(-.30,-.62,0),(.10,-.76,0),(.60,-.76,0),(1.00,-.44,0)],[.075,.085,.07,.012],g,16,10);horn([(-.30,-.40,0),(-.36,-.62,0),(-.32,-.88,0)],[.10,.09,.055],g,14,8);horn([(.62,-.60,0),(.88,-.58,0),(1.04,-.38,0),(1.00,-.20,0)],[.175,.13,.06,.008],g,20,8)
    brl((-.12,.22,.25),.13,jem(gc,.95),10);bez((-.12,.22,.24),.145,g,.028);vol((-.13,.62,.27),.10,PI/2,1,g,.022);vol((-.10,-.18,.27),.10,-PI/2,-1,g,.022)
    wing3(-1,(-.26,.18),.95,pol('#f2f6ff',.12),4,.02,1.02,.30,.105,g)
    for r_,y,k in((.78,-.86,1.),(.60,-.74,.7)):
        t=np.linspace(.3,TAU*.88,40);horn(np.stack([.12+r_*np.cos(t),y+.05*np.sin(t*2),r_*.42*np.sin(t)],1)[::4],[.006,.030*k,.036*k,.030*k,.005],lum(sw,1.15),10,6)
J['r-boot']=lambda:rot(grp(lambda:bootN('#1a4a9a','#6af0ff','','#8af4ff')),0,-.22,0);J['i-spd']=lambda:rot(grp(lambda:bootN('#0e7a56','#d8ff6a','','#a8ffcf')),0,-.22,0)
def fangN():
    g=Gd();iv=vein(M('fv','#fff0e0',.14,0,1),2.5,.4,'#c86a5a')
    for s in(-1,1):
        horn([(s*.30,.34,0),(s*.42,-.02,.10),(s*.34,-.44,.08),(s*.16,-.90,.0)],[.19,.165,.10,.006],iv,30,14);o=lathe([(.16,-.16),(.215,-.10),(.235,.04),(.19,.14),(.0,.18)],(s*.30,.36,0),32,g);horn([(s*.24,.50,.0),(s*.50,.80,.02),(s*.86,.92,0)],[.06,.05,.02],g,14,10);vol((s*.52,.46,.12),.13,-PI/2,-s,g,.028);brl((s*.30,.34,.22),.075,jem('#ff2a5a',.9),8)
    ext(spl([(0,.86),(.24,.58),(.14,.22),(0,.08),(-.14,.22),(-.24,.58)],50,True),.16,g,.05,.10);drp((0,.46,.24),.17,jem('#ff1a4a',1.),1.5);drp((0,-.16,.10),.085,jem('#ff1a4a',1.1),1.7);tube([(0,.08,.12),(0,-.02,.12)],.018,g);horn([(-.30,.50,.0),(0,.70,.04),(.30,.50,0)],[.05,.06,.05],g,14,8)
J['r-fang']=fangN
def rageN():
    g=Gd();disc3(.88,enm('#3a0806',.2),g,-.10,.16)
    for k in range(6):a=PI/2+k*TAU/6;brl((.88*math.cos(a),.88*math.sin(a),.02),.085,jem('#ff3a1a',.95),8);horn([(.95*math.cos(a+.52),.95*math.sin(a+.52),-.1),(1.06*math.cos(a+.50),1.06*math.sin(a+.50),-.1),(1.14*math.cos(a+.40),1.14*math.sin(a+.40),-.1)],[.07,.05,.006],g,12,6)
    fire3((0,-.56),1.02,.14)
J['r-rage']=rageN
def wardN():
    g=Gs();P=spl([(0,1.0),(.34,.62),(.78,.40),(.66,-.10),(.40,-.56),(0,-.98),(-.40,-.56),(-.66,-.10),(-.78,.40),(-.34,.62)],80,True);ext(P,.18,g,.06);ext(P*.82,.24,enm('#16307a',.14),.03);tube(np.c_[P*.84,np.full(len(P),.13)],.022,g,True)
    # trăng khuyết ôm viên đá
    a=np.linspace(-2.25,2.25,30);R=.40;C=np.stack([R*np.sin(a),-.02-R*np.cos(a),np.full(30,.18)],1);horn(C[::3],[.008,.06,.10,.115,.10,.06,.008],g,16,6);brl((0,.10,.22),.22,jem('#7ac8ff',.95,.015,.5,'#ffffff'),12);bez((0,.10,.20),.235,g,.026)
    for s in(-1,1):vol((s*.46,.26,.15),.12,PI,-s,g,.026);vol((s*.24,-.52,.15),.10,0 if s>0 else PI,s,g,.022)
    brl((0,.76,.14),.085,jem('#7ac8ff',.9),8);brl((0,-.76,.14),.075,jem('#7ac8ff',.9),8)
J['r-ward']=wardN
def phoN():
    g=Gd();disc3(.90,enm('#5a1204',.2),g,-.16,.14);A,B=lum('#ff6a10',1.5),lum('#ffb52a',2.3)
    for s in(-1,1):wing3(s,(s*.08,.04),1.02,g,5,.10,1.22,.36,.100,A)
    horn([(0,-.30,.16),(0,.06,.24),(.02,.38,.22),(.12,.60,.20)],[.07,.17,.10,.055],g,20,10);horn([(.12,.60,.20),(.24,.62,.22),(.34,.55,.20)],[.075,.05,.005],g,14,6)
    for s in(-.5,0,.5):tongue((s*.10+.0,.66),.26,.035,s*.20+.02,B,.18,.1)
    for l,h in((-.36,.66),(-.16,.84),(.0,.96),(.16,.84),(.36,.66)):horn([(0,-.22,.10),(l*.5,-.22-h*.42,.14),(l*1.15,-.22-h*.72,.12),(l*.8,-.22-h*.80,.10)],[.05,.075,.05,.008],B if l==0 else A,14,8)
    brl((0,.06,.40),.10,jem('#ff2a1a',1.),8)
J['r-pinion']=phoN
def mirN():
    g=Gd();c=(-.10,.26);ext(np.array(ng(64,.56,sy=1.12))+c,.12,g,.05);gl=jem('#a85aff',.40,.01,.35,'#ffd8ff');ext(np.array(ng(64,.46,sy=1.12))+c,.17,gl,.03);tube(np.c_[np.array(ng(64,.475,sy=1.12))+c,np.full(64,.095)],.026,g,True)
    ext(np.array(spl([(-.34,0),(0,.21),(.34,0),(0,-.21)],60,True))+c,.22,lum('#ffd8ff',2.2),.02,0);ext(np.array(ng(36,.165))+c,.26,enm('#4a0a8a',.1),.02);ext(np.array(ng(20,.045,sy=2.9))+c,.30,lum('#ff8af4',5),.01)
    for k in range(10):
        a=PI/2+k*TAU/10+.314;p=(c[0]+.60*math.cos(a),c[1]+.67*math.sin(a));lathe([(0,-.05),(.05,0),(0,.05)],(*p,.04),10,g)
    for s in(-1,1):vol((c[0]+s*.44,c[1]+.60,.02),.17,PI*.5,-s,g,.040);vol((c[0]+s*.40,c[1]-.62,.02),.14,-PI*.5,s,g,.034)
    brl((c[0],c[1]+.76,.05),.115,jem('#ff3ad0',.95),10);horn([(c[0],c[1]-.60,0),(c[0],c[1]-.82,0),(c[0],c[1]-1.10,0),(c[0],c[1]-1.24,0)],[.12,.075,.10,.06],enm('#3a1078',.14),22,10)
    for y,r in((-.62,.125),(-.84,.085),(-1.08,.115)):lathe([(r*.9,-.03),(r+.02,0),(r*.9,.03)],(c[0],c[1]+y,0),30,g)
    drp((c[0],c[1]-1.34,.0),.09,jem('#ff3ad0',.95),1.2)
J['r-lens']=lambda:rot(grp(mirN),0,-.18,-.42)
def boltP(a,b,n,j,seed):
    r=np.random.default_rng(seed);t=np.linspace(0,1,n)[:,None];P=np.array(a)*(1-t)+np.array(b)*t;P[1:-1]+=r.uniform(-j,j,(n-2,3));return P
def pearlN():
    g=Gd();lathe([(.52*math.cos(a),.52*math.sin(a)) for a in np.linspace(-PI/2,PI/2,26)],(0,.06,0),64,jem('#1a4aff',.36,.01,.80,'#8ad8ff'));q=lum('#c8ecff',9)
    for i,(a,b) in enumerate((((0,.06,.0),(.34,.36,.24)),((0,.06,0),(-.38,.26,.22)),((0,.06,0),(-.18,-.34,.28)),((0,.06,0),(.30,-.26,.26)),((0,.06,0),(.02,.50,.16)))):tube(boltP(a,b,7,.07,i),.020,q)
    brl((0,.06,.05),.13,lum('#eaf8ff',10),8)
    for k in range(4):a=k*PI/2+PI/4;horn([(.16*math.cos(a),-.72,.16*math.sin(a)),(.56*math.cos(a),-.46,.56*math.sin(a)),(.66*math.cos(a),.02,.66*math.sin(a)),(.46*math.cos(a),.42,.46*math.sin(a)),(.52*math.cos(a),.58,.52*math.sin(a))],[.07,.08,.055,.035,.008],g,14,8)
    lathe([(0,-1.02),(.20,-.98),(.16,-.86),(.30,-.76),(.26,-.64),(.10,-.58),(0,-.58)],(0,0,0),36,g);drp((0,-.86,.22),.08,jem('#38a8ff',.95),1.1)
    for x,y in((.78,.70),(-.80,.62),(.86,-.10)):ext(star(4,.13,.028,c=(x,y)),.03,lum('#bfe6ff',4),.005,.1)
J['r-cell']=pearlN
def atkN():
    g=Gd();P=spl([(0,.96),(.36,.70),(.80,.52),(.70,-.02),(.44,-.56),(0,-1.0),(-.44,-.56),(-.70,-.02),(-.80,.52),(-.36,.70)],80,True);ext(P,.16,g,.06,-.04);ext(P*.83,.22,enm('#7a0a10',.14),.03,-.04);tube(np.c_[P*.85,np.full(len(P),.09)],.022,g,True);fire3((0,-.50),.92,.06,('#ff2a0a','#ff7a1a','#ffd86a'),(1.2,2.4,4.5))
    st=pol('#f4f8ff',.08);ext([(-.085,-.18),(.085,-.18),(.085,.50),(0,.84),(-.085,.50)],.10,st,.035,.34);ext([(-.012,-.14),(.012,-.14),(.012,.56),(-.012,.56)],.115,lum('#ffb05a',3),.0,.34);horn([(-.34,-.12,.34),(-.18,-.24,.36),(0,-.20,.38),(.18,-.24,.36),(.34,-.12,.34)],[.012,.06,.075,.06,.012],g,14,6);horn([(0,-.24,.34),(0,-.42,.34),(0,-.60,.34)],[.045,.055,.045],enm('#2a0810'),14,6);brl((0,-.68,.36),.085,jem('#ff3a2a',1.),8);brl((0,-.20,.44),.07,jem('#ff3a2a',1.),8)
    for s in(-1,1):vol((s*.52,.42,.09),.13,PI,-s,g,.028);horn([(s*.60,.64,-.04),(s*.86,.86,-.04),(s*.80,1.10,-.04)],[.09,.06,.006],g,14,8)
J['i-atk']=atkN
def shN():
    g=Gd();ext(ng(6,.98,90),.14,g,.07,-.06);ext(ng(6,.84,90),.20,enm('#0a2a6a',.14),.03,-.06);o=lathe([(.66*math.cos(a),.42*math.sin(a)) for a in np.linspace(0,PI/2,14)],(0,0,0),6,jem('#2a9aff',.62,.012,.6,'#d8f8ff'),smooth=False);o.rotation_euler=(PI/2,0,PI/6);o.location=b2(np.array([(0,0,.05)]))[0];tube(np.c_[np.array(ng(6,.69,90)),np.full(6,.09)],.045,g,True)
    for k in range(6):a=math.radians(90+60*k);brl((.88*math.cos(a),.88*math.sin(a),.06),.095,jem('#7af0ff',.95),8);b=a+PI/6;horn([(.78*math.cos(b)-.20*math.sin(b),.78*math.sin(b)+.20*math.cos(b),.05),(.90*math.cos(b),.90*math.sin(b),.08),(.78*math.cos(b)+.20*math.sin(b),.78*math.sin(b)-.20*math.cos(b),.05)],[.012,.055,.012],g,12,6)
    ext(star(4,.40,.10),.10,lum('#f0fcff',3.2),.02,.52)
J['i-sh']=shN
def enN():
    g=Gd();crystal((0,-.72,0),1.72,.40,jem('#a03aff',.85,.012,.5,'#ffd8ff'),(0,0),7);crystal((.40,-.70,.12),.80,.18,jem('#ff5ae0',.85),(.1,.40));crystal((-.40,-.70,.12),.74,.17,jem('#4a8aff',.85),(.1,-.42))
    lathe([(0,-.98),(.46,-.98),(.56,-.90),(.50,-.80),(.62,-.70),(.56,-.62),(.36,-.60),(0,-.60)],(0,0,0),48,g)
    for k in range(6):a=k*TAU/6+.52;horn([(.52*math.cos(a),-.70,.52*math.sin(a)),(.66*math.cos(a),-.48,.66*math.sin(a)),(.56*math.cos(a),-.24,.56*math.sin(a)),(.62*math.cos(a),-.10,.62*math.sin(a))],[.07,.065,.04,.006],g,12,8);lathe([(0,-.06),(.06,0),(0,.06)],(.55*math.cos(a+.52),-.84,.55*math.sin(a+.52)),8,jem('#ff5ae0',.9),smooth=False)
    r=rot(grp(lambda:ringZ((0,0,0),.60,.026,g)),1.30,0,.22);r.location=b2(np.array([(0,.14,0)]))[0]
J['i-en']=enN
def tpN(mp=0):
    pa=vein(M('pp','#f4e0b0',.6),3,.5,'#c89a5a',.05);g=Gd();n=26;t=np.linspace(-1,1,n);v=np.concatenate([np.c_[np.full(n,x),t*.62,.05+.05*np.sin(t*PI)] for x in(-.58,.58)]);o=obj('pg',v,[(i,n+i,n+i+1,i+1) for i in range(n-1)],[pa]);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.03
    for y in(.70,-.70):
        o=lathe([(0,-.72),(.15,-.72),(.15,.72),(0,.72)],(0,0,0),32,pa);o.rotation_euler=(0,PI/2,0);o.location=b2(np.array([(0,y,.02)]))[0]
        for s in(-1,1):
            o=lathe([(0,0),(.20,0),(.21,.05),(.12,.09),(.10,.14),(.15,.20),(.10,.28),(0,.34)],(0,0,0),28,g);o.rotation_euler=(0,s*PI/2,0);o.location=b2(np.array([(s*.70,y,.02)]))[0];o=brl((s*.985,y,.02),.075,jem('#38c8ff' if not mp else '#ff4a4a',.95),8,None,'y');o.rotation_euler=(0,PI/2,0)
    if mp:
        r=M('ri','#9a2a1a',.6);P=spl([(-.42,-.42,.12),(-.20,-.12,.13),(.04,-.26,.13),(.26,.06,.13)],40)
        for i in range(0,len(P)-3,6):tube(P[i:i+4],.022,r)
        for a in(45,-45):c,s=math.cos(math.radians(a)),math.sin(math.radians(a));tube([(.32-.11*c,.24-.11*s,.13),(.32+.11*c,.24+.11*s,.13)],.034,lum('#ff3a2a',1.2))
        ext(np.array(star(8,.24,.08))+[-.26,.22],.03,g,.005,.12);ext(np.array(star(4,.26,.06))+[-.26,.22],.05,pol('#d85a2a',.2),.005,.13);bez((-.26,.22,.13),.17,g,.012)
    else:
        q=lum('#38c8ff',4.5);ringZ((0,.04,.15),.42,.024,q);ringZ((0,.04,.15),.33,.012,q)
        for i in range(5):a=PI/2+i*TAU/5;b=a+2*TAU/5;tube([(.40*math.cos(a),.04+.40*math.sin(a),.15),(.40*math.cos(b),.04+.40*math.sin(b),.15)],.016,q)
        brl((0,.04,.17),.10,jem('#8af0ff',1.),10);o=ext(np.array(ng(24,.15))+[.30,-.46],.07,enm('#a8141e',.2),.03,.16);ext(np.array(star(5,.08,.035))+[.30,-.46],.10,enm('#d83a3a',.2),.01,.16)
J['i-tp']=lambda:rot(grp(tpN),0,-.30,.12);J['map']=lambda:rot(grp(lambda:tpN(1)),0,-.25,.10)
def hornN():
    g=Gd();P=[(.86,.66,0),(.80,.06,.05),(.30,-.46,.08),(-.38,-.46,.05),(-.90,-.02,0)];horn(P,[.40,.29,.20,.13,.07],vein(M('hn2','#a8642e',.18,0,1),4,.6,'#2c1206'),36,16);C=spl(P,200);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
    R=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,5),[.40,.29,.20,.13,.07])
    for f_,wd in((.0,.09),(.30,.055),(.36,.03),(.62,.055),(.68,.03),(.985,.05)):
        i=min(int(f_*len(C)),len(C)-1);r=R[i];o=lathe([(r*.97,-wd),(r+.045,-wd*.6),(r+.055,0),(r+.045,wd*.6),(r*.97,wd)],(0,0,0),44,g);d=T[i];o.rotation_euler=(0,math.atan2(d[0],d[1]),0);o.location=b2(np.array([C[i]]))[0]
    brl((*C[int(.33*len(C))][:2],.36),.13,jem('#ff5a9a',.95),10);bez((*C[int(.33*len(C))][:2],.35),.145,g,.026);tube(spl([(.52,-.14,.26),(.26,.30,.30),(-.26,.42,.24),(-.62,-.20,.16)],50),.024,pol('#ffdf9a',.12))
    for s,x,y in((1,.62,.30),(1,-.10,-.42)):vol((x,y,.26),.10,1.,1,g,.022)
J['i-horn']=hornN
def seal(kind):
    g,c,e,c2=dict(R=(Gs(),'#2a8aff','#0a2456','#bfe6ff'),SR=(pol('#d8c0ff',.12),'#9a3aff','#240a52','#f0c8ff'),SSR=(Gd(),'#ffab1a','#4a2204','#fff0b0'),UR=(pol('#ffb38a',.12),'#ff1a3a','#4a0410','#ffc0c0'),EX=(pol('#eafaff',.10),'#5ae8ff','#083a4a','#ffffff'),SX=(pol('#d8b8ff',.10),'#8a2aff','#0a0218','#ffffff'))[kind];lv=['R','SR','SSR','UR','EX','SX'].index(kind)
    if lv>=4:halo(1.0,g,24 if lv==4 else 32,.16)
    if lv>=3:ext(star(6,1.06,.72,90),.10,g,.03,-.10)
    ext(ng(6,.92,90),.18,g,.07);ext(ng(6,.77,90),.23,enm(e,.14),.03);tube(np.c_[np.array(ng(6,.79,90)),np.full(6,.12)],.022,g,True)
    if lv>=1:
        for k in range(6):a=math.radians(90+60*k);horn([(.76*math.cos(a),.76*math.sin(a),.12),(.60*math.cos(a),.60*math.sin(a),.22),(.44*math.cos(a),.44*math.sin(a),.24)],[.055,.045,.014],g,12,6)
    if lv==5:
        lathe([(.36*math.cos(a),.36*math.sin(a)) for a in np.linspace(-PI/2,PI/2,22)],(0,0,.28),48,M('bk','#030006',.05,0,1));q=rot(grp(lambda:[ringZ((0,0,0),.44+.055*i,.022-.003*i,lum(['#ffffff','#e0a8ff','#a04aff','#6a1aff'][i],7-1.4*i)) for i in range(4)]),1.15,0,.34);q.location=b2(np.array([(0,0,.28)]))[0];ringZ((0,0,.50),.375,.016,lum('#f4dcff',8))
    else:
        brl((0,0,.16),.46 if lv<4 else .50,jem(c,.80,.012,.5,c2),12 if lv<4 else 16,.42);bez((0,0,.18),.48 if lv<4 else .52,g,.034)
    if lv>=2:
        for k in range(6):a=math.radians(90+60*k);brl((.87*math.cos(a),.87*math.sin(a),.12),.088,jem(c,.95),8)
    if lv>=3:
        for k in range(6):a=math.radians(120+60*k);vol((.80*math.cos(a),.80*math.sin(a),.12),.08,a,1 if k%2 else -1,g,.020)
for _k in('R','SR','SSR','UR','EX','SX'):J['b-'+_k]=lambda k=_k:seal(k)
RKM=['#7a8496','#d08a56','#d4deea','#ffcf73','#b8f0ea','#9ab8ff','#cfa0ff','#ffb08a'];RKG=['#9ab0c8','#ff8a3a','#cfe6ff','#ffc02a','#2affd8','#3a7aff','#b03aff','#ff3a2a'];RKE=['#161c28','#34180a','#1c2634','#4a2a06','#063a38','#0a2070','#2c0a62','#5a0a10']
def crest(i):
    """huy hiệu hạng tướng: vòng tròn chạm khắc, càng cao càng nhiều lớp"""
    g=pol(RKM[i],.13 if i else .24);gd=Gd() if i>=3 else g
    if i>=7:halo(.98,gd,28,.18)
    if i>=5:ext(star(8,1.04,.74,90),.09,g,.02,-.12)
    if i>=3:ext(star(4,1.10 if i<5 else 1.18,.52,90),.12,gd,.03,-.06)
    disc3(.78,enm(RKE[i],.14),g,0,.16,72,.075)
    if i>=2:beads((0,0),.78,24 if i>=4 else 12,.045,gd,.10)
    if i>=1:
        for k in range(4):a=k*PI/2+(PI/4);brl((.60*math.cos(a),.60*math.sin(a),.10),.07+.006*i,jem(RKG[i],.9),8)
    if i>=4:
        for k in range(4):a=k*PI/2;vol((.60*math.cos(a),.60*math.sin(a),.12),.11,a,1,gd,.026);vol((.60*math.cos(a),.60*math.sin(a),.12),.11,a,-1,gd,.026)
    r=.22+.028*i;brl((0,0,.16),r,jem(RKG[i],.82,.012,.5),10 if i<4 else 14,r*.95);bez((0,0,.17),r*1.06,g,.036)
    if i>=2:
        for k in range(8):a=k*TAU/8+PI/8;horn([(r*1.05*math.cos(a),r*1.05*math.sin(a),.16),((r+.09)*math.cos(a),(r+.09)*math.sin(a),.15),((r+.17)*math.cos(a),(r+.17)*math.sin(a),.12)],[.032,.026,.005],gd,10,5)
    if i>=6:crown(.70,.62,gd,jem(RKG[i],.95),3,.12)
for _i in range(8):J[f'h{_i}']=lambda i=_i:crest(i)
TKM=['#d08a56','#d4deea','#ffcf73','#b8f0ea','#9ab8ff','#cfa0ff','#ffcf73','#ffb08a','#fff0c0'];TKG=['#ff8a3a','#cfe6ff','#ffb81a','#2affd8','#3a7aff','#b03aff','#ff2a3a','#ff6a1a','#6af0ff'];TKE=['#34180a','#1c2634','#4a2a06','#063a38','#0a2070','#2c0a62','#5a0610','#5a1804','#0a1040']
def tier(i):
    """bậc đấu hạng: khiên đá quý trong khung gothic"""
    g=pol(TKM[i],.13);gd=Gd() if i>=2 else g;cy=-.10 if i>=6 else 0;P=np.array(spl([(0,.94),(.44,.74),(.80,.62),(.76,.02),(.46,-.56),(0,-.98),(-.46,-.56),(-.76,.02),(-.80,.62),(-.44,.74)],80,True))*.92+[0,cy]
    if i>=8:halo(1.02,gd,32,.18)
    if i>=3:
        for s in(-1,1):wing3(s,(s*.52,.26+cy),.62+.07*(i-3 if i<7 else 3),g,2+(i>=4)+(i>=6),-.12,.62,.36,.095,gd)
    ext(P,.18,g,.07);Q=(P-[0,cy])*.83+[0,cy];ext(Q,.23,enm(TKE[i],.14),.03);tube(np.c_[(P-[0,cy])*.85+[0,cy],np.full(len(P),.12)],.024,gd,True)
    r=.30+.018*i;v=np.array([(0,1.28),(.62,.55),(.62,-.30),(0,-1.28),(-.62,-.30),(-.62,.55)])*r*1.12;b=.52;V=np.concatenate([np.c_[v+[0,cy-.02],np.full(6,.14)],np.c_[v*b+[0,cy-.02],np.full(6,.40)]]);obj('kg',V,[(k,(k+1)%6,6+(k+1)%6,6+k) for k in range(6)]+[tuple(range(6,12))],[jem(TKG[i],.80,.012,.45)],smooth=False);tube(np.c_[v*1.04+[0,cy-.02],np.full(6,.15)],.036,g,True)
    if i>=1:
        for s in(-1,1):vol((s*.50,.36+cy,.13),.12,PI if s>0 else 0,-s,gd,.026)
    if i>=2:
        for s in(-1,1):vol((s*.30,-.50+cy,.13),.10,-PI/2,s,gd,.022)
        brl((0,.70+cy,.13),.08,jem(TKG[i],.95),8)
    if i>=5:
        for s in(-1,1):brl((s*.60,.44+cy,.14),.07,jem(TKG[i],.95),8)
        brl((0,-.76+cy,.13),.07,jem(TKG[i],.95),8)
    if i>=6:crown(.80+cy,.74+.05*(i-6),gd,jem(TKG[i],.95),3,.10)
for _i in range(9):J[f'k{_i}']=lambda i=_i:tier(i)
def pouch(c,gm):
    l=vein(M('vl'+c,c,.55,0,.15),5,.4,'#000000',.08);b=l.node_tree.nodes['Principled BSDF'];b.inputs['Sheen Weight'].default_value=.8;g=Gd();n=96;a=np.arange(n)/n*TAU;pr=np.array([(0,-.84),(.40,-.83),(.66,-.70),(.80,-.44),(.80,-.16),(.66,.10),(.44,.30),(.30,.42),(.27,.48),(.34,.58),(.46,.72),(.50,.80),(.40,.76),(.24,.66),(0,.62)]);Y=spl(np.c_[pr,np.zeros(len(pr))],70)[:,:2];V=[]
    for r,y in Y:k=np.clip((y+.75)/1.1,0,1)*(1 if y<.48 else 1.2);V.append(np.stack([r*(1+.075*k*np.cos(a*12))*np.cos(a),np.full(n,y),r*(1+.075*k*np.cos(a*12))*np.sin(a)],1))
    m=len(Y);obj('pc',np.concatenate(V),[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(m-1) for j in range(n)],[l]);ringY(.30,.45,.055,g);ringY(.29,.52,.028,g);tube(spl([(.26,.44,.16),(.46,.26,.40),(.38,-.06,.66)],20),.026,g);drp((.38,-.14,.70),.08,jem(gm,.95),1.3)
    ext(np.array(ng(40,.25))+[-.02,-.26],.07,g,.03,.80);brl((-.02,-.26,.84),.15,jem(gm,.9),10);bez((-.02,-.26,.84),.20,g,.018)
    for p,x,y in(((.62,-.80,.50),-1.2,.3),((.86,-.80,.18),-1.3,.9),((-.66,-.80,.52),-1.25,-.4)):o=rot(grp(lambda:coinN(.20,False,.05)),x,y,0);o.location=b2(np.array([p]))[0]
J['bag']=lambda:pouch('#8a4a22','#38a8ff');J['shop']=lambda:pouch('#6a1488','#ffb52a')
def soulN():
    fire3((0,-.62),1.22,.0,('#1a3aff','#3aa0ff','#e8fbff'),(1.5,3.,7.));g=Gd();a=np.linspace(-2.5,2.5,34);horn(np.stack([.74*np.sin(a),-.10-.74*np.cos(a),np.full(34,-.05)],1)[::3],[.008,.05,.075,.085,.075,.05,.008],g,14,6);brl((0,-.86,.06),.12,jem('#3ac8ff',1.),10);bez((0,-.86,.05),.135,g,.026)
    for x,y in((-.62,.62),(.66,.50),(.40,.90)):lathe([(0,-.10),(.045,0),(0,.10)],(x,y,.1),4,lum('#a8e4ff',7),smooth=False)
J['soul']=soulN
def lockN():
    g=Gd();P=spl([(0,-.96),(.42,-.72),(.72,-.30),(.70,.10),(.40,.26),(0,.20),(-.40,.26),(-.70,.10),(-.72,-.30),(-.42,-.72)],80,True);ext(P,.34,g,.10);ext((P-[0,-.30])*.80+[0,-.30],.42,enm('#2a1050',.14),.05);t=np.linspace(0,PI,30);horn(np.concatenate([[(.40,.10,0)],np.stack([.40*np.cos(t),.42+.42*np.sin(t),0*t],1)[::4],[(-.40,.10,0)]]),[.085]*4,Gs(),20,6);ext(np.array(ng(30,.13))+[0,-.24],.48,g,.02);ext([(-.045,-.26),(.045,-.26),(.085,-.56),(-.085,-.56)],.48,g,.02);ext(np.array(ng(24,.075))+[0,-.24],.50,M('hk','#05020a',.5),0);ext([(-.025,-.26),(.025,-.26),(.05,-.52),(-.05,-.52)],.50,M('hk2','#05020a',.5),0)
    for s in(-1,1):vol((s*.46,.02,.22),.11,0 if s>0 else PI,s,g,.026);vol((s*.36,-.52,.22),.09,0 if s>0 else PI,-s,g,.022)
    brl((0,.08,.24),.075,jem('#ff5ad0',.95),8)
J['lock']=lockN
def gearN():
    g=Gd();P=[]
    for k in range(12):
        for d,r in((-12,.72),(-8,.96),(8,.96),(12,.72)):a=math.radians(k*30+d);P.append((r*math.cos(a),r*math.sin(a)))
    ext(P,.20,g,.06);ringZ((0,0,.11),.64,.036,g);ext(ng(60,.58),.26,enm('#101a4a',.14),.02);ext(star(8,.54,.22),.32,g,.03);brl((0,0,.19),.22,jem('#38a8ff',.9,.012,.5,'#e0f6ff'),12);bez((0,0,.19),.235,g,.03)
    for k in range(12):a=math.radians(k*30);brl((.80*math.cos(a),.80*math.sin(a),.11),.045,jem('#38a8ff',.9),8)
J['gear']=lambda:rot(grp(gearN),0,-.24,0)
def go2(n,px,spp):
    reset();s=setup(px,px,spp,(.075,.082,.12),film=True);J[n]();s.cycles.transmission_bounces=7;s.cycles.glossy_bounces=5;s.cycles.max_bounces=9;s.cycles.sample_clamp_indirect=6
    area((-2.4,3.9,2.8),(0,0,0),300,1.3,'#fff2dc');area((3.9,1.2,2.2),(0,0,0),70,.40,'#e8f0ff',sy=4.4);area((-3.8,-.2,2.0),(0,0,0),46,.35,'#fff0d8',sy=4.4);area((-2.8,.6,-2.6),(0,0,0),460,1.3,'#6a8aff');area((2.8,2.0,-2.4),(0,0,0),420,1.1,'#ff8ad0');area((0,-2.8,2.0),(0,0,0),50,2.2,'#a88aff');area((0,4.6,.2),(0,0,0),80,2.6,'#ffffff');area((0,.4,5.6),(0,0,0),7,3.2,'#ffffff')
    cam((0,.42,6.2),(0,0,0),24.5);s.render.image_settings.color_mode='RGBA';os.makedirs('/home/claude/forge/ico2',exist_ok=True);render(f'/home/claude/forge/ico2/{n}.png')
if __name__=="__main__":
    L=list(J) if len(ARG2)<2 or ARG2[1]=='all' else ARG2[1].split(',');px=int(ARG2[2]) if len(ARG2)>2 else 256;sp=int(ARG2[3]) if len(ARG2)>3 else 64
    for n in L:
        try:go2(n,px,sp)
        except Exception as e:import traceback;print('LOI',n);traceback.print_exc()
