# Đồ vật 3D nhỏ: xu, bụi ấn, vật phẩm, huy hiệu, bậc hạng.  python3 icons.py [tên,tên] [cỡ] [mẫu]
import sys;ARG=sys.argv[:];sys.argv=['x']
from hall import *
import zlib
def wear(m,sc=9,rv=.10,bmp=.05,dk=.35):
    # kim loại có vết dùng: độ bóng không đều, khe tối hơn
    n=m.node_tree;b=n.nodes['Principled BSDF'];tc=n.nodes.new('ShaderNodeTexCoord');x=n.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=8;n.links.new(tc.outputs['Object'],x.inputs['Vector']);y=n.nodes.new('ShaderNodeMapRange');r=b.inputs['Roughness'].default_value;y.inputs[1].default_value=.35;y.inputs[2].default_value=.68;y.inputs[3].default_value=max(.05,r-rv*.6);y.inputs[4].default_value=r+rv;n.links.new(x.outputs['Fac'],y.inputs[0]);n.links.new(y.outputs[0],b.inputs['Roughness'])
    a=n.nodes.new('ShaderNodeAmbientOcclusion');a.inputs['Distance'].default_value=.16;c=tuple(b.inputs['Base Color'].default_value);a.inputs['Color'].default_value=c;mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(c[0]*dk,c[1]*dk*.8,c[2]*dk*.7,1);mx.inputs[7].default_value=c;pw=n.nodes.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=1.7;n.links.new(a.outputs['AO'],pw.inputs[0]);n.links.new(pw.outputs[0],mx.inputs[0]);n.links.new(mx.outputs[2],b.inputs['Base Color'])
    if bmp:q=n.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bmp;q.inputs['Distance'].default_value=.05;n.links.new(x.outputs['Fac'],q.inputs['Height']);n.links.new(q.outputs[0],b.inputs['Normal'])
    return m
def G(c='#e8a63a',r=.2):return wear(M('g'+c+str(r),c,r,1.))
def gem(c,e=.35,r=.05):
    m=M('gem'+c+str(e),c,r,0,1,e*.55,c);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=.72;b.inputs['IOR'].default_value=1.6;return m
def en(c,r=.22,coat=1):return wear(vein(M('en'+c,c,r,.30,coat),3.4,.5,'#000000',0,.05),6,.06,.03,.25)
def glow(c,k=6):return M('gl'+c+str(k),c,.4,0,0,k,c)
def ext(P,d,mat,bev=.05,z=0,seg=3,name='e'):
    """khối đẩy từ hình phẳng, cạnh vát tròn"""
    P=np.array(P,float);n=len(P)
    if np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])<0:P=P[::-1]
    v=np.concatenate([np.c_[P,np.full(n,z+d/2)],np.c_[P,np.full(n,z-d/2)]]);f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
    o=obj(name,v,f,[mat],smooth=False)
    if bev:
        m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=seg;m.limit_method='ANGLE';m.angle_limit=math.radians(25);m.harden_normals=False
        for p in o.data.polygons:p.use_smooth=True
        w=o.modifiers.new('w','WEIGHTED_NORMAL');w.keep_sharp=False
    return o
def ng(n,r,a0=90,sx=1,sy=1,c=(0,0)):return [(c[0]+r*sx*math.cos(math.radians(a0+360*i/n)),c[1]+r*sy*math.sin(math.radians(a0+360*i/n))) for i in range(n)]
def star(n,R,r,a0=90,c=(0,0)):return [(c[0]+(R if i%2==0 else r)*math.cos(math.radians(a0+180*i/n)),c[1]+(R if i%2==0 else r)*math.sin(math.radians(a0+180*i/n))) for i in range(2*n)]
def spl(P,n=60,close=False):
    """đường cong mềm qua các điểm"""
    P=np.array(P,float);k=len(P);o=[]
    seg=k if close else k-1
    for i in range(seg):
        p=[P[(i+j)%k] if close else P[min(max(i+j,0),k-1)] for j in(-1,0,1,2)]
        for t in np.linspace(0,1,max(2,n//seg),endpoint=False):o.append(.5*((2*p[1])+(-p[0]+p[2])*t+(2*p[0]-5*p[1]+4*p[2]-p[3])*t*t+(-p[0]+3*p[1]-3*p[2]+p[3])*t**3))
    if not close:o.append(P[-1])
    return np.array(o)
def horn(P,R,mat,n=28,m=24):
    """ống thuôn dần theo đường cong"""
    C=spl(P,m*4);R=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,len(R)),R);v=[];T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.array([0,0,1.])
    for c,t,r in zip(C,T,R):
        a=np.cross(t,u);a/=np.linalg.norm(a)+1e-9;b=np.cross(t,a);q=np.arange(n)/n*TAU;v.append(c+r*(np.cos(q)[:,None]*a+np.sin(q)[:,None]*b))
    v=np.concatenate(v);k=len(C);f=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k-1) for j in range(n)]+[tuple(range(n)),tuple(range((k-1)*n,k*n))];return obj('h',v,[tuple(q) for q in f],[mat])
def crystal(p,h,r,mat,tilt=(0,0),n=6):
    o=lathe([(0,0),(r*.72,.02*h),(r,.28*h),(r*.86,.72*h),(0,h)],(0,0,0),n,mat,smooth=False);o.location=b2(np.array([p]))[0];o.rotation_euler=(tilt[0],tilt[1],zlib.crc32(str(p).encode())%7);return o
def rot(objs,x=0,y=0,z=0):
    e=bpy.data.objects.new('r',None);bpy.context.scene.collection.objects.link(e)
    for o in objs:
        if o.parent is None:o.parent=e
    e.rotation_euler=(x,-z,y);return e
def grp(f):
    a=set(bpy.context.scene.objects);f();return [o for o in bpy.context.scene.objects if o not in a]
def pent(r,t,mat,z,w=.05):
    for i in range(5):
        a=PI/2+i*TAU/5;b=a+2*TAU/5;tube([(r*math.cos(a),r*math.sin(a),z),(r*math.cos(b),r*math.sin(b),z)],w,mat)
def coin1(R=.92,mat=None,d=.17):
    g=mat or G();i=G('#c98a26',.3);ext(ng(72,R),d,g,.05);ext(ng(72,R*.80),d+.004,i,.0);
    for z in(d/2+.01,-d/2-.01):
        ringZ((0,0,z),R*.82,.030,g);pent(R*.60,0,g,z+.012*np.sign(z),.042);disc_=ext(ng(5,R*.20),.06,gem('#4db8ff',.5),.015,z+.02*np.sign(z))
    for k in range(40):a=k*TAU/40;o=lathe([(0,-.03),(.03,0),(0,.03)],(R*.905*math.cos(a),R*.905*math.sin(a),d/2+.005),8,g)
def pile(n,seed=1):
    r=np.random.default_rng(seed)
    for k in range(n):
        lay=int(k**.62*.9) if n>6 else 0;a=r.uniform(0,TAU);R=r.uniform(0,.95)*(1-.0*lay);y=-.62+.085*lay*1.35
        o=rot(grp(lambda:coin1(.40,None,.085)),-PI/2+r.uniform(-.34,.34),r.uniform(0,TAU),0);o.location=b2(np.array([(R*math.cos(a)*(1.15-.10*lay),y+r.uniform(0,.05),R*math.sin(a)*(.8-.07*lay))]))[0]
def shield(mat,rim,s=1,z=0,d=.2):
    P=spl([(-.72,.62),(0,.86),(.72,.62),(.74,.05),(.42,-.55),(0,-.92),(-.42,-.55),(-.74,.05)],64,True)*s;ext(P,d,rim,.06,z);ext(P*.84,d+.05,mat,.05,z);return P
def medal(n,mc,ec,gc,extra=0):
    g=G(mc,.2);ext(ng(n,.95,90),.22,g,.07);ext(ng(n,.76,90),.27,en(ec),.03);P=np.array(ng(n,.80,90));tube(np.c_[P,np.full(n,.145)],.026,g,True);ext(star(5,.50,.21),.40,g,.05);ext(ng(5,.17,-90),.50,gem(gc,.7),.04)
    if extra:
        for k in range(n):a=math.radians(90+360*k/n);lathe([(0,-.09),(.085,0),(0,.09)],(.86*math.cos(a),.86*math.sin(a),.12),8,gem(gc,.5),smooth=False)
def rank(i):
    # chín bậc: tấm ngũ giác dày dần, thêm lớp, thêm đá, ba bậc cuối có vương miện
    mc=['#b87848','#c4ced8','#e8a63a','#a8d8d8','#8fb0f0','#b890f0','#f0c060','#f09860','#ffe2a0'][i];ec=['#3a2014','#26303c','#4a2c08','#0c3a40','#122a6a','#34146a','#5a0f1e','#5a1406','#10122e'][i];gc=['#ff9a5a','#d8ecff','#ffd050','#5affea','#5aa0ff','#c06aff','#ff3a4a','#ff6a2a','#8ae8ff'][i]
    g=G(mc,.18);g2=G('#e8a63a',.2);cy=-.08 if i>5 else 0
    if i>=3:
        for s in(-1,1):
            for k in range(1+(i>=4)+(i>=6)):ext(np.array([(s*.40,.30-.30*k),(s*(1.06-.10*k),.44-.34*k),(s*(.98-.10*k),.16-.34*k),(s*.40,-.10-.24*k)])+[0,cy],.13,g if k%2==0 else g2,.035,-.10-.03*k)
    ext(np.array(ng(5,.92,90))+[0,cy],.20,g,.07);ext(np.array(ng(5,.74,90))+[0,cy],.27,en(ec),.03);P=np.array(ng(5,.78,90))+[0,cy];tube(np.c_[P,np.full(5,.145)],.028,g2 if i>1 else g,True)
    if i>=1:ext(np.array(ng(5,.50,-90))+[0,cy],.34,g,.05);ext(np.array(ng(5,.38,-90))+[0,cy],.40,en(ec),.02)
    ext(np.array(ng(5 if i<4 else 6,.24+.02*i,90))+[0,cy],.52,gem(gc,.8),.07,seg=2)
    if i>=2:
        for k in range(5):a=math.radians(90+72*k);lathe([(0,-.075),(.075,0),(0,.075)],(.83*math.cos(a),.83*math.sin(a)+cy,.13),8,gem(gc,.6),smooth=False)
    if i>=6:
        h=.0 if i==6 else .06;C=[(-.46,.66),(-.52,1.02+h),(-.26,.84),(0,1.16+h),(.26,.84),(.52,1.02+h),(.46,.66)];ext(np.array(C)+[0,cy],.20,g2,.035,.04);tube([(-.46,.68+cy,.15),(.46,.68+cy,.15)],.04,g2)
        for x,y in((-.52,1.04+h),(0,1.19+h),(.52,1.04+h)):lathe([(0,-.075),(.075,0),(0,.075)],(x,y+cy,.04),12,gem(gc,1.),smooth=False)
        if i>=7:ringZ((0,cy,-.02),1.0,.030,g2)
        if i==8:
            for k in range(20):a=k*TAU/20;lathe([(0,-.06),(.032,0),(0,.06)],(1.0*math.cos(a),1.0*math.sin(a)+cy,-.02),6,glow(gc,4),smooth=False)
def hrk(i):
    mc=['#6a7280','#b87848','#c4ced8','#e8a63a','#a8d8d8','#8fb0f0','#b890f0','#ffb080'][i];ec=['#1a1f28','#3a2014','#26303c','#4a2c08','#0c3a40','#122a6a','#34146a','#5a1420'][i];g=G(mc,.2);shield(en(ec),g,.95)
    if i==0:tube([(-.3,-.02,.2),(.3,-.02,.2)],.05,g)
    for k in range(min(3,((i-1)%3)+1) if i else 0):y=-.34+.30*k;ext([(-.40,y+.16),(0,y-.10),(.40,y+.16),(.40,y+.02),(0,y-.25),(-.40,y+.02)],.42,g,.03)
    if i>3:lathe([(0,-.13),(.12,0),(0,.13)],(0,.56,.17),4,gem(mc,.8),smooth=False)
def boot(c,gc):
    b=en(c,.35,.4);g=G()
    S=spl([(-.34,.86),(.20,.88),(.20,.30),(.24,-.02),(.52,-.22),(.86,-.40),(.88,-.62),(.40,-.66),(-.36,-.66),(-.40,-.30),(-.30,.10)],110,True);ext(S,.50,b,.15,seg=6)
    ext([(-.42,-.62),(.92,-.62),(.92,-.76),(.02,-.76),(-.04,-.84),(-.42,-.84)],.56,g,.03);ext([(-.42,.80),(.27,.82),(.29,.98),(-.44,.96)],.58,g,.04)
    for y in(.42,.12):tube([(-.32,y,.28),(.24,y-.02,.28)],.035,g)
    lathe([(0,-.12),(.10,0),(0,.12)],(-.04,.27,.30),6,gem(gc,.9),smooth=False)
    for k in range(4):ext(spl([(-.30,.30-.13*k),(-.62-.10*(2-k if k<3 else 0),.62-.20*k),(-1.06+.13*k,.72-.24*k),(-.80+.06*k,.44-.20*k),(-.34,.16-.13*k)],40,True),.09,M('w','#f4f1e6',.35,.1,.3) if k%2==0 else G('#ffe0a0',.3),.03,.16-.05*k)
def frame_seal(ec,c='#e8a63a'):
    g=G(c);ext(ng(48,.92),.22,g,.07);ext(ng(48,.76),.27,en(ec),.02);ringZ((0,0,.14),.79,.026,g)
    for k in range(5):a=math.radians(90+72*k);lathe([(0,-.07),(.07,0),(0,.07)],(.84*math.cos(a),.84*math.sin(a),.12),4,g,smooth=False)
def flame(s=1,z=.2,c1='#ff6a1a',c2='#ffd24a'):
    ext(spl([(0,.62),(.10,.30),(.34,.16),(.36,-.20),(.18,-.46),(-.16,-.46),(-.36,-.22),(-.30,.10),(-.14,.02),(-.10,.30)],80,True)*s,.16,M('fl1',c1,.3,0,1,1.4,c1),.05,z);ext(spl([(.02,.14),(.17,-.12),(.10,-.36),(-.08,-.36),(-.16,-.16)],50,True)*s,.20,glow(c2,2.6),.04,z+.02)
def scroll(map_=0):
    pa=M('pa','#e6d3a4',.7);g=G();ext([(-.58,-.62),(.58,-.62),(.58,.62),(-.58,.62)],.05,pa,.01)
    for y in(.68,-.68):
        o=lathe([(0,-.74),(.14,-.74),(.14,.74),(0,.74)],(0,0,0),28,pa);o.rotation_euler=(0,PI/2,0);o.location=b2(np.array([(0,y,.04)]))[0]
        for s in(-1,1):
            o=lathe([(0,0),(.18,.0),(.18,.07),(.09,.10),(.12,.17),(0,.24)],(0,0,0),24,g);o.rotation_euler=(0,s*PI/2,0);o.location=b2(np.array([(s*.72,y,.04)]))[0]
    if map_:
        r=M('ri','#8a3a22',.6);tube(spl([(-.44,-.40,.04),(-.16,-.10,.04),(.06,-.24,.04),(.30,.10,.04)],40),.022,r)
        for a in(45,-45):c,s=math.cos(math.radians(a)),math.sin(math.radians(a));tube([(.32-.10*c,.26-.10*s,.05),(.32+.10*c,.26+.10*s,.05)],.032,M('x','#c22a1a',.5))
        ext(ng(3,.17,90,c=(-.26,.24)),.09,M('mt','#5a6a4a',.6),.01,.04);ext(ng(3,.12,90,c=(-.08,.20)),.09,M('mt','#5a6a4a',.6),.01,.04)
    else:
        q=glow('#58c8ff',3);ringZ((0,0,.05),.36,.022,q);
        for i in range(5):a=PI/2+i*TAU/5;b=a+2*TAU/5;tube([(.34*math.cos(a),.34*math.sin(a),.05),(.34*math.cos(b),.34*math.sin(b),.05)],.016,q)
def bag(c='#6a3a1c'):
    l=M('lt'+c,c,.55,0,.3);g=G();lathe([(0,-.82),(.50,-.80),(.76,-.55),(.80,-.20),(.62,.20),(.34,.42),(.30,.50),(.40,.70),(.46,.82),(.30,.78),(0,.70)],(0,0,0),48,l,14,.07);ringY(.335,.46,.055,g);tube(spl([(.32,.46,.12),(.52,.28,.34),(.42,.02,.62)],20),.030,g)
    o=grp(lambda:coin1(.26,None,.07));e=rot(o,-.18,0,0);e.location=b2(np.array([(.02,-.22,.78)]))[0]
I={}
I['coin']=lambda:rot(grp(coin1),.0,-.42,.0)
I['coins1']=lambda:pile(7,3)
I['coins2']=lambda:pile(24,5)
I['coins3']=lambda:(pile(52,8),crystal((.62,-.62,.62),.8,.17,gem('#4db8ff',.8),(.25,.2)),crystal((-.70,-.62,.60),.62,.15,gem('#ff4a6a',.8),(.2,-.3)))
def dust(big=0):
    a,b,c=gem('#9a6aff',.75),gem('#6fb4ff',.8),gem('#e08cff',.8);L=[((0,-.80,0),1.72,.30,a,(0,0)),((.40,-.76,.12),1.10,.22,b,(.12,.42)),((-.40,-.76,.10),1.20,.23,c,(.10,-.40)),((.20,-.74,.40),.70,.16,c,(.45,.20)),((-.18,-.74,.42),.62,.15,b,(.50,-.16))]
    if big:L+=[((.78,-.74,.05),.80,.18,a,(.1,.75)),((-.80,-.74,.02),.74,.17,b,(.1,-.78)),((.48,-.74,.46),.48,.13,a,(.6,.5)),((-.52,-.74,.44),.50,.13,a,(.6,-.5))]
    for x in L:crystal(*x)
    r=np.random.default_rng(2)
    for _ in range(14 if big else 8):p=(r.uniform(-.8,.8),r.uniform(-.1,.8),r.uniform(-.1,.6));lathe([(0,-.05),(.026,0),(0,.05)],p,4,glow('#d8c0ff',5),smooth=False)
I['dust']=lambda:dust();I['dust2']=lambda:dust(1)
def gift():
    b=en('#8a1a2a',.3);g=G();box((0,-.28,0),(1.34,.96,1.34),b,.05);box((0,.30,0),(1.50,.26,1.50),en('#a8263a',.28),.05);box((0,-.26,0),(.26,.99,1.37),g,.02);box((0,-.26,0),(1.37,.99,.26),g,.02);box((0,.30,0),(.28,.29,1.53),g,.02);box((0,.30,0),(1.53,.29,.28),g,.02)
    for s in(-1,1):ext(spl([(0,.44),(s*.34,.92),(s*.72,.94),(s*.66,.60)],44,True),.24,g,.07)
    lathe([(0,-.13),(.14,0),(0,.13)],(0,.52,.06),16,gem('#4db8ff',.8),smooth=False)
I['gift']=lambda:rot(grp(gift),0,.55,0)
def core():
    r=np.random.default_rng(7);v=[];n=0
    m=vein(M('rk','#3c5a48',.7),4,.6,'#2a3a30',.5)
    for k,(p,s) in enumerate([((0,0,0),.70),((.38,-.30,.24),.40),((-.40,-.28,.20),.42),((.10,.42,.05),.38),((-.20,.12,.42),.34)]):
        o=lathe([(0,-1),(.55,-.80),(.95,-.25),(.90,.35),(.50,.85),(0,1)],(0,0,0),7,m,smooth=False);o.scale=(s,s,s);o.rotation_euler=(k*.7,k*1.1,k);o.location=b2(np.array([p]))[0]
    for a,b,c in((-.30,.30,.62),(.34,.10,.62),(0,-.36,.66)):lathe([(0,-.24),(.15,0),(0,.24)],(a,b,c),6,gem('#5affa0',1.6),smooth=False)
I['r-core']=core
I['r-claw']=lambda:([horn([(-.62+.42*k,.62-.10*k,.04*k),(-.36+.44*k,.30-.05*k,.10),(-.10+.42*k,-.30,.10),(-.34+.42*k,-.88+.10*k,.0)],[.17,.15,.09,.01],M('cl','#f2e2c0',.28,0,1)) for k in range(3)],[lathe([(.19,-.10),(.23,-.06),(.23,.08),(.17,.14),(0,.14)],(-.64+.42*k,.60-.10*k,.03*k),28,G()) for k in range(3)],tube([(-.70,.72,.0),(.32,.50,.10)],.06,G()))
def hourg():
    g=G();gl,n,b=new_mat('hg');b.inputs['Base Color'].default_value=(.85,.95,1,1);b.inputs['Roughness'].default_value=.02;b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.12
    lathe([(.0,-.68),(.46,-.66),(.50,-.42),(.30,-.14),(.075,0),(.30,.14),(.50,.42),(.46,.66),(0,.68)],(0,0,0),48,gl)
    s=M('sd','#ffd27a',.6,0,0,.5,'#ffb84a');lathe([(0,-.64),(.42,-.62),(.42,-.50),(.0,-.22)],(0,0,0),40,s);lathe([(.03,.06),(.30,.24),(.40,.36),(0,.36)],(0,0,0),40,s);lathe([(.018,-.3),(.018,.1)],(0,0,0),10,s)
    for y in(.78,-.78):lathe([(0,y-.10),(.58,y-.10),(.64,y-.05),(.64,y+.05),(.58,y+.10),(0,y+.10)],(0,0,0),6,g,smooth=False)
    for k in range(3):a=k*TAU/3+.5;tube([(.52*math.cos(a),-.72,.52*math.sin(a)),(.52*math.cos(a),.72,.52*math.sin(a))],.045,g)
I['r-glass']=lambda:rot(grp(hourg),.12,0,.16)
I['r-boot']=lambda:rot(grp(lambda:boot('#2a6a8a','#8affe8')),0,-.18,0)
I['i-spd']=lambda:rot(grp(lambda:boot('#1f6a4a','#aaffd0')),0,-.18,0)
I['r-fang']=lambda:([horn([(s*.30,.44,0),(s*.40,.02,.10),(s*.22,-.82,.02)],[.21,.17,.01],M('fg','#f6ead2',.25,0,1)) for s in(-1,1)],[lathe([(.23,-.12),(.27,-.06),(.27,.10),(.20,.18),(0,.18)],(s*.30,.44,0),28,G()) for s in(-1,1)],tube(spl([(-.62,.86,0),(-.30,.62,.02),(0,.72,.05),(.30,.62,.02),(.62,.86,0)],40),.045,G()),lathe([(0,-.18),(.13,0),(0,.18)],(0,.52,.16),6,gem('#ff3a5a',1.2),smooth=False))
I['r-rage']=lambda:(frame_seal('#4a1008'),flame(1.05))
def silver():
    shield(en('#3a5a9a'),G('#d2dae6',.18),1.0);ext(star(4,.52,.15),.40,G('#eef2fa',.16),.03);lathe([(0,-.15),(.15,0),(0,.15)],(0,0,.24),8,gem('#a8c8ff',1.),smooth=False)
I['r-ward']=silver
def phoenix():
    frame_seal('#5a1a08')
    for s in(-1,1):
        for k in range(4):ext(spl([(s*.06,.02-.04*k),(s*(.56-.09*k),.50-.22*k),(s*(.62-.10*k),.34-.22*k),(s*.10,-.12-.05*k)],30,True),.10,M('ph%d'%k,['#ffd24a','#ffa030','#ff7a20','#ff5a1a'][k],.3,.4,1,.6,['#ffb030','#ff8020','#ff5a10','#ff3a08'][k]),.025,.18-.02*k)
    ext(spl([(0,.52),(.12,.30),(.10,-.10),(.20,-.58),(0,-.42),(-.20,-.58),(-.10,-.10),(-.12,.30)],60,True),.16,M('phb','#ffc040',.25,.5,1,.8,'#ff9a20'),.04,.22)
I['r-pinion']=phoenix
def lens():
    g=G();ringZ((-.16,.20,0),.60,.095,g);ringZ((-.16,.20,.02),.50,.03,g);ext(np.array(ng(48,.52))+[-.16,.20],.10,gem('#c89aff',.45),.04)
    ext(spl([(-.50,.20),(-.16,.46),(.18,.20),(-.16,-.06)],60,True),.16,glow('#f4d8ff',1.6),.02);ext(np.array(ng(28,.13))+[-.16,.20],.24,M('pu','#2a0a4a',.2,0,1),.02)
    horn([(.28,-.26,0),(.52,-.50,0),(.84,-.84,0)],[.075,.10,.13],en('#3a1c5a',.3));lathe([(0,-.12),(.15,0),(0,.12)],(.88,-.88,0),16,g)
I['r-lens']=lens
def cell():
    g=G('#c8d4e4',.2);gl,n,b=new_mat('cg');b.inputs['Base Color'].default_value=(.7,.9,1,1);b.inputs['Roughness'].default_value=.03;b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.1
    lathe([(0,-.56),(.44,-.56),(.44,.56),(0,.56)],(0,0,0),48,gl);tube(spl([(0,-.5,0),(.16,-.26,.10),(-.14,0,-.05),(.14,.26,.10),(0,.5,0)],50),.075,glow('#6fc8ff',9));lathe([(0,-.5),(.17,-.4),(.2,0),(.17,.4),(0,.5)],(0,0,0),24,M('pl','#2a7aff',.3,0,0,1.6,'#2a7aff'))
    for y,s in((.56,1),(-.56,-1)):lathe([(0,y),(.52,y),(.56,y+s*.06),(.56,y+s*.22),(.46,y+s*.30),(.20,y+s*.30),(.18,y+s*.40),(0,y+s*.40)],(0,0,0),6 if 0 else 40,g);ringY(.56,y+s*.14,.03,G())
    for k in range(4):a=k*PI/2+PI/4;tube([(.50*math.cos(a),-.6,.50*math.sin(a)),(.50*math.cos(a),.6,.50*math.sin(a))],.04,G())
I['r-cell']=lambda:rot(grp(cell),.15,0,-.3)
def amulet(ec,gc):
    ext([(-.56,.78),(.56,.78),(.66,.64),(.66,-.64),(.50,-.86),(-.50,-.86),(-.66,-.64),(-.66,.64)],.18,G(),.05);ext([(-.46,.66),(.46,.66),(.54,.54),(.54,-.56),(.42,-.72),(-.42,-.72),(-.54,-.56),(-.54,.54)],.24,en(ec),.02);ringZ((0,.92,0),.13,.045,G())
def sword(s=1,z=.2,a=0):
    g=G();st=G('#e8eef4',.14);o=grp(lambda:(ext(np.array([(-.085,-.16),(.085,-.16),(.085,.58),(0,.76),(-.085,.58)])*s,.10,st,.03,z),ext(np.array([(-.28,-.24),(.28,-.24),(.24,-.13),(-.24,-.13)])*s,.16,g,.03,z),ext(np.array([(-.05,-.54),(.05,-.54),(.05,-.22),(-.05,-.22)])*s,.10,en('#3a1420'),.02,z),lathe([(0,-.09),(.085,0),(0,.09)],(0,-.58*s,z),12,gem('#ff4a4a',.8),smooth=False)));return rot(o,0,0,a)
I['i-atk']=lambda:(amulet('#5a1010','#ff4a3a'),sword(.95,.20,.5),sword(.95,.14,-.5))
I['i-sh']=lambda:(shield(en('#1a4a7a'),G(),1.0),ext(spl([(-.42,.36),(0,.50),(.42,.36),(.40,.0),(0,-.50),(-.40,.0)],50,True),.40,gem('#4ab0f0',.9),.09),ext(star(4,.34,.10),.52,G('#dfe8f4',.16),.03))
I['i-en']=lambda:(crystal((0,-.92,0),1.9,.42,gem('#b070ff',1.1)),crystal((.44,-.88,.1),.86,.20,gem('#ff8cf0',1.),(.1,.42)),crystal((-.44,-.88,.1),.80,.19,gem('#7ab0ff',1.),(.1,-.44)),[ringY(.52,y,.04,G()) for y in(-.34,)],lathe([(0,-.98),(.60,-.98),(.66,-.90),(.60,-.80),(.40,-.76),(0,-.76)],(0,0,0),6,G(),smooth=False))
I['i-tp']=lambda:rot(grp(scroll),0,-.3,.12)
def warhorn():
    horn([(.80,.62,0),(.72,.0,.05),(.22,-.46,.08),(-.42,-.42,.05),(-.86,-.02,0)],[.36,.27,.19,.12,.065],vein(M('hn','#7a4a2a',.35,0,.8),5,.5,'#2c160a'));g=G()
    for p,r,a in(((.80,.60),.37,1.45),((.55,-.26),.235,.72),((-.10,-.47),.155,0),((-.86,-.02),.085,-.65)):o=lathe([(r*.96,-.07),(r+.045,-.05),(r+.045,.05),(r*.96,.07)],(0,0,0),40,g);o.rotation_euler=(0,PI/2-a if 0 else -(PI/2-0)+a if 0 else (PI/2-a),0);o.location=b2(np.array([(p[0],p[1],.04)]))[0]
    tube(spl([(.42,-.36,.2),(.10,.30,.25),(-.50,.44,.18),(-.80,.02,.08)],40),.025,en('#8a1a2a'))
I['i-horn']=warhorn
def orb():
    g=G();lathe([(0,-.92),(.56,-.92),(.60,-.84),(.42,-.72),(.22,-.62),(.34,-.52),(0,-.50)],(0,0,0),40,g)
    o=lathe([(0,-.62),(.24,-.57),(.44,-.44),(.57,-.24),(.62,0),(.57,.24),(.44,.44),(.24,.57),(0,.62)],(0,.10,0),56,gem('#3ac0c8',.7,.03))
    for k in range(4):a=k*PI/2+PI/4;tube(spl([(.30*math.cos(a),-.55,.30*math.sin(a)),(.64*math.cos(a),-.20,.64*math.sin(a)),(.60*math.cos(a),.30,.60*math.sin(a))],24),.045,g)
    ext(star(4,.34,.09,c=(0,.10)),.06,glow('#e8ffff',5),.01,.60)
I['x']=orb
I['b-R']=lambda:medal(6,'#a8c4e4','#0f2c52','#58a8ff');I['b-SR']=lambda:medal(6,'#c8b0ea','#2c1058','#b06aff');I['b-SSR']=lambda:medal(6,'#e8a63a','#4a2606','#ffc040',1);I['b-UR']=lambda:medal(6,'#f0a070','#520c18','#ff3a50',1);I['b-EX']=lambda:medal(6,'#e8f2fa','#123a4c','#8af0ff',1)
for _i in range(9):I[f'k{_i}']=lambda i=_i:rank(i)
for _i in range(8):I[f'h{_i}']=lambda i=_i:hrk(i)
I['bag']=lambda:bag();I['shop']=lambda:bag('#5a1c30');I['map']=lambda:rot(grp(lambda:scroll(1)),0,-.25,.10)
def soul():
    for a,c,e,z,k in((1.42,'#1a4ad0',.7,-.10,.34),(1.10,'#3a9aff',1.4,.02,.34),(.70,'#c8f2ff',3.2,.16,.24)):ext(spl([(0,.66),(.09,.34),(.36,.12),(.38,-.22),(.18,-.48),(-.18,-.48),(-.38,-.20),(-.28,.14),(-.18,.02),(-.09,.34)],90,True)*a,k,gem(c,e) if a>.8 else glow(c,e),.13,z,seg=6)
    for x,y in((-.52,.52),(.56,.40),(.34,.80)):lathe([(0,-.10),(.05,0),(0,.12)],(x,y,.1),6,glow('#8ad0ff',4),smooth=False)
I['soul']=soul
def lock():
    g=G();ext([(-.60,-.80),(.60,-.80),(.66,-.70),(.66,.04),(.58,.14),(-.58,.14),(-.66,.04),(-.66,-.70)],.42,g,.07);ext([(-.46,-.66),(.46,-.66),(.50,.0),(-.50,.0)],.47,en('#2a2030'),.03);t=np.linspace(0,PI,24);tube(np.concatenate([[(.38,.08,0)],np.stack([.38*np.cos(t),.42+.40*np.sin(t),0*t],1),[(-.38,.08,0)]]),.095,G('#c8d0dc',.2));ext(ng(24,.12,c=(0,-.24)),.54,g,.02);ext([(-.05,-.28),(.05,-.28),(.08,-.52),(-.08,-.52)],.54,g,.02)
I['lock']=lock
def gear():
    P=[]
    for k in range(10):
        for d,r in((-14,.70),(-9,.94),(9,.94),(14,.70)):a=math.radians(k*36+d);P.append((r*math.cos(a),r*math.sin(a)))
    ext(P,.24,G('#c8d0dc',.22),.05);ringZ((0,0,.13),.52,.05,G());ext(ng(40,.40),.32,en('#141c2c'),.03);lathe([(0,-.20),(.20,0),(0,.20)],(0,0,.14),6,gem('#58b0ff',.9),smooth=False)
I['gear']=lambda:rot(grp(gear),0,-.3,0)
def go(n,px,spp):
    reset();s=setup(px,px,spp,(.055,.062,.085),film=True);I[n]();s.cycles.transmission_bounces=6;s.cycles.glossy_bounces=5
    area((-2.4,3.6,3.2),(0,0,0),330,1.3,'#fff0d8');area((3.6,1.4,2.2),(0,0,0),70,.5,'#dfe8ff',sy=4.);area((-3.4,-.2,2.4),(0,0,0),42,.4,'#ffe2c0',sy=4.);area((-2.8,.6,-2.6),(0,0,0),380,1.3,'#5a94ff');area((2.8,2.0,-2.4),(0,0,0),380,1.1,'#ff9a50');area((0,-2.8,2.0),(0,0,0),26,2.2,'#8a70ff');area((0,4.6,.2),(0,0,0),90,2.6,'#ffffff')
    cam((0,.42,6.2),(0,0,0),27);s.render.image_settings.color_mode='RGBA';render(f'/home/claude/forge/ico/{n}.png')
if __name__=="__main__" and len(ARG)>1:
    L=ARG[1].split(',') if len(ARG)>1 and ARG[1]!='all' else list(I);px=int(ARG[2]) if len(ARG)>2 else 256;sp=int(ARG[3]) if len(ARG)>3 else 64
    for n in L:
        try:go(n,px,sp)
        except Exception as e:import traceback;print('LOI',n);traceback.print_exc()
