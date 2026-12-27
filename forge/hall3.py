# Sảnh dựng đúng góc máy của sảnh trong game, nét gấp đôi, nhiều nguồn sáng.  python3 hall3.py tên W H mẫu   (tên hall = sảnh gốc)
import sys;A=sys.argv[:];sys.argv=['x']
import hall
from hall import *
from icons import ext,spl,crystal,gem,glow,horn
src=open('/home/claude/forge/hall2.py').read();exec(src[src.index('K=['):src.index("n=A[1]")])
n=A[1];MP=dict(zip(K,T[n])) if n in T else {};_s=hall.srgb
def col3(h):return _s(MP.get(h.lower(),h) if isinstance(h,str) else h)
hall.srgb=col3;srgb=col3
import scene;_ar=scene.area
EG=dict(sun=1.30,frost=1.10,void=.95,crimson=1.12,jade=1.12,sakura=1.10)
def area(p,a,e,s=1,c='#ffffff',**k):return _ar(p,a,e*EG.get(n,1.),s,MP.get(c,c),**k)
WZ,WY,WS=-18.6,3.35,1.08
BAY=[-.9,-3.9,-6.9,-9.9,-12.9,-15.9];CX=3.5;SP=4.15
def link(o):bpy.context.scene.collection.objects.link(o);return o
def point(p,e,c,r=.15):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=col3(c);l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=b2(np.array([p]))[0];return o
def build3():
    reset();gold=M('gold','#e8b048',.24,1.);gold2=M('gold2','#b87a2c',.34,1.);dk=vein(M('dk','#0a0f2a',.14,0,.6),2.2,.55,'#2c3f8a');fl=vein(M('fl','#070b20',.07,0,.8),1.3,.45,'#24357c');st=vein(M('st','#2a3560',.38),2.6,.35,'#5a6cae',.12);wl=vein(M('wl','#1a2246',.55),1.6,.3,'#3a4884',.25)
    vio=M('vio','#8a5bff',.4,emit=9,ec='#7a4aff');cy=M('cy','#6fd0ff',.4,emit=11,ec='#58b8ff');ln=M('ln','#6fd0ff',.4,emit=5.5,ec='#58b8ff')
    obj('floor',np.array([(-30,-.48,12),(30,-.48,12),(30,-.48,-26),(-30,-.48,-26)],float),[(0,1,2,3)],[fl],smooth=False)
    for r,t in((2.95,.022),(3.12,.010),(4.6,.018)): ringY(r,-.478,t,gold)
    for i in range(20):
        a=i*TAU/20+PI/20;tube([(3.12*math.cos(a),-.478,3.12*math.sin(a)),(4.6*math.cos(a),-.478,4.6*math.sin(a))],.010,gold2)
    # lối đi khắc ấn dẫn tới bậc thềm: hai đường sáng, các vòng ấn
    for sx in(-1,1):
        tube([(sx*1.62,-.474,-4.35),(sx*1.62,-.474,-14.2)],.020,ln);tube([(sx*1.80,-.474,-4.2),(sx*1.80,-.474,-14.3)],.016,gold);tube([(sx*1.44,-.474,-4.42),(sx*1.44,-.474,-14.2)],.010,gold2)
    for z in(-5.9,-8.9,-11.9):
        for r,t,m in((1.18,.018,gold),(1.02,.010,gold2),(.40,.012,gold)):a=np.arange(80)/80*TAU;tube(np.stack([r*np.cos(a),np.full(80,-.474),z+r*np.sin(a)],1),t,m,True)
        for i in range(5):a=-PI/2+i*TAU/5;b=a+2*TAU/5;tube([(1.02*math.cos(a),-.474,z+1.02*math.sin(a)),(1.02*math.cos(b),-.474,z+1.02*math.sin(b))],.011,ln)
    # ô sàn
    for z in np.arange(-3.,-18.,-1.5):
        for sx in(-1,1):tube([(sx*1.95,-.477,z),(sx*7.,-.477,z)],.007,gold2)
    for sx in(-1,1):
        for x in(2.9,4.3,5.7):tube([(sx*x,-.477,-3),(sx*x,-.477,-18)],.007,gold2)
    # bệ ba bậc
    lathe([(0,0),(1.46,0),(1.50,-.02),(1.50,-.075),(1.56,-.10),(1.56,-.135),(1.88,-.135),(1.93,-.155),(1.93,-.22),(1.99,-.245),(1.99,-.285),(2.33,-.285),(2.38,-.305),(2.38,-.40),(2.46,-.43),(2.46,-.48)],n=160,mat=dk)
    for r,y,t in((1.50,-.008,.020),(1.935,-.145,.022),(2.385,-.295,.024),(2.47,-.465,.022)): ringY(r,y,t,gold,n=160)
    for r,y in((1.565,-.118),(1.995,-.266),(2.40,-.415)): ringY(r,y,.013,vio,n=160)
    for r,t in((1.36,.010),(1.28,.005),(.62,.006),(.48,.004)): ringY(r,.002,t,gold,n=160)
    for i in range(5): a=-PI/2+i*TAU/5;b=a+2*TAU/5;tube([(1.28*math.cos(a),.002,1.28*math.sin(a)),(1.28*math.cos(b),.002,1.28*math.sin(b))],.007,gold)
    for i in range(40): a=i*TAU/40;tube([(1.285*math.cos(a),.002,1.285*math.sin(a)),(1.36*math.cos(a),.002,1.36*math.sin(a))],.004,gold2)
    for i in range(20):
        a=i*TAU/20+PI/20
        for r,y in((1.735,-.128),(2.18,-.278)):lathe([(0,-.012),(.030,0),(0,.012)],(r*math.cos(a),y,r*math.sin(a)),4,cy if i%2 else gold,smooth=False)
    # cột
    prof=[(.62,-.48),(.62,-.30),(.56,-.27),(.56,-.10),(.60,-.07),(.60,.0),(.50,.05),(.47,.12)];Q=SP-1.45
    shaft=[(.40,.12),(.385,1.7),(.37,Q+.55)];cap=[(.42,Q+.55),(.45,Q+.61),(.40,Q+.69),(.44,Q+.85),(.56,Q+1.09),(.66,Q+1.15),(.66,Q+1.27),(.72,Q+1.31),(.72,SP)]
    for sx in(-1,1):
        for x,z in[(CX,z) for z in BAY]+[(4.6,2.0)]:
            p=(sx*x,0,z);lathe(prof,p,48,dk);lathe(shaft,p,96,st,16,.10);lathe(cap,p,48,st)
            for r,y,t in((.61,-.29,.022),(.60,-.035,.026),(.475,.12,.022),(.415,.24,.016),(.405,.78,.012),(.38,Q+.45,.022),(.43,Q+.58,.026),(.665,Q+1.21,.026),(.72,Q+1.38,.03)): ringY(r,y,t,gold,(p[0],p[2]),48)
            lathe([(.405,.82),(.418,.85),(.418,1.24),(.405,1.27)],p,48,gold2)
            for i in range(8): a=i*TAU/8;q=(p[0]+.42*math.cos(a),1.045,p[2]+.42*math.sin(a));lathe([(0,-.09),(.035,0),(0,.09)],q,4,cy if i%2 else gold,smooth=False)
            for i in range(10): a=i*TAU/10;tube([(p[0]+.40*math.cos(a),Q+.71,p[2]+.40*math.sin(a)),(p[0]+.47*math.cos(a),Q+.89,p[2]+.47*math.sin(a)),(p[0]+.60*math.cos(a),Q+1.05,p[2]+.60*math.sin(a)),(p[0]+.62*math.cos(a),Q+.97,p[2]+.62*math.sin(a))],.020,gold)
        # vòm nối cột, đèn lồng treo giữa vòm
        for z0,z1 in zip([2.0]+BAY[:-1],BAY):
            x0=4.6 if z0==2.0 else CX;t=np.linspace(0,PI,34);P=np.stack([sx*(x0+(CX-x0)*(1-np.cos(t))/2),SP+np.sin(t)*1.20,z0+(z1-z0)*(1-np.cos(t))/2],1);tube(P,.20,st,n=16);tube(P+np.array([-sx*.18,-.08,0]),.032,gold);tube(P+np.array([-sx*.10,-.19,0]),.014,gold2)
            if z0<2:
                m=(sx*CX,SP+1.0,(z0+z1)/2);tube([m,(m[0],SP-.42,m[2])],.012,gold);lathe([(0,.52),(.05,.50),(.13,.40),(.15,.36),(.03,.34)],(m[0],SP-.98,m[2]),20,gold);lathe([(.03,-.02),(.12,.0),(.13,.03),(.05,.06),(0,.06)],(m[0],SP-.98,m[2]),20,gold);lathe([(0,.05),(.075,.19),(.06,.27),(0,.36)],(m[0],SP-.98,m[2]),6,cy,smooth=False)
                for i in range(6):a=i*TAU/6;tube([(m[0]+.125*math.cos(a),SP-.96,m[2]+.125*math.sin(a)),(m[0]+.155*math.cos(a),SP-.78,m[2]+.155*math.sin(a)),(m[0]+.135*math.cos(a),SP-.62,m[2]+.135*math.sin(a))],.008,gold)
                point((m[0]*.97,SP-.78,m[2]),9,'#7fc0ff',.1)
    for z in BAY:
        t=np.linspace(0,PI,48);P=np.stack([np.cos(t)*CX,SP+np.sin(t)*3.0,np.full(48,z)],1);tube(P,.20,st,n=16);tube(P*np.array([.95,1,1])+np.array([0,-.12,.12]),.035,gold);tube(P*np.array([.90,1,1])+np.array([0,-.20,.05]),.014,gold2)
    for z0,z1 in zip(BAY[:-1],BAY[1:]):
        for sx in(-1,1):t=np.linspace(0,1,30);P=np.stack([sx*CX*np.cos(t*PI),SP+np.sin(t*PI)*2.95,z0+(z1-z0)*t],1);tube(P,.09,st);tube(P+np.array([0,-.09,0]),.016,gold)
    # trần cong phía trên
    t=np.linspace(0,PI,40);v=np.concatenate([np.stack([np.cos(t)*4.0,SP+np.sin(t)*3.25,np.full(40,z)],1) for z in(3.,-19.)]);obj('vault',v,np.array([(i,i+1,41+i,40+i) for i in range(39)]),[wl])
    # tường hông có cửa sổ cao
    gl2=M('gl2','#000000',.4,emit=2.6,ec='#4a6aff')
    for sx in(-1,1):
        obj('sw',np.array([(sx*7.1,-.48,4),(sx*7.1,-.48,-20),(sx*7.1,9,-20),(sx*7.1,9,4)],float),[(0,1,2,3)],[wl],smooth=False)
        for z in(-2.4,-5.4,-8.4,-11.4,-14.4,-17.2):
            t=np.linspace(0,PI,20);w=.62;v=[(sx*7.05,.55,z-w),(sx*7.05,.55,z+w)]+[(sx*7.05,3.7+.95*math.sin(q),z+w*math.cos(q)) for q in t];obj('w',np.array(v,float),[tuple(range(len(v)))],[gl2],smooth=False);tube([(a-sx*.03,b,c) for a,b,c in v],.055,gold,True)
            for y in(1.2,1.9,2.6,3.3,4.0): tube([(sx*7.0,y,z-w*.97),(sx*7.0,y,z+w*.97)],.018,gold2)
            for dz in(-.21,.21):tube([(sx*7.0,.55,z+dz),(sx*7.0,4.5,z+dz)],.016,gold2)
    # tường sau, cửa sổ hoa hồng
    box((0,3.5,WZ-.55),(24,12,.6),wl,0);C=(0,WY,WZ)
    if n!='void' or 1:
        gl,nd,b=new_mat('glass');tc=nd.nodes.new('ShaderNodeTexCoord');vo=nd.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=2.4;nd.links.new(tc.outputs['Object'],vo.inputs['Vector']);rm=nd.nodes.new('ShaderNodeValToRGB');e=rm.color_ramp.elements;e[0].color=(*srgb('#1a2ab0'),1);e[1].color=(*srgb('#7fd8ff'),1);z=e.new(.45);z.color=(*srgb('#6a3aff'),1);z=e.new(.75);z.color=(*srgb('#b89aff'),1);sp=nd.nodes.new('ShaderNodeSeparateColor');nd.links.new(vo.outputs['Color'],sp.inputs[0]);nd.links.new(sp.outputs[0],rm.inputs[0]);nd.links.new(rm.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.75;b.inputs['Base Color'].default_value=(0,0,0,1)
    R=lambda r:r*WS;disc((0,WY,WZ-.17),R(2.75),gl);core=M('core','#ffffff',.4,emit=2.6,ec='#e4dcff');disc((0,WY,WZ-.13),R(.50),core,64)
    for r,t in((2.90,.17),(2.62,.045),(1.95,.05),(1.02,.05),(.54,.07),(1.47,.022)): ringZ(C,R(r),t,gold)
    for i in range(5):
        a=PI/2+i*TAU/5;b_=a+2*TAU/5;tube([(R(1.95)*math.cos(a),WY+R(1.95)*math.sin(a),WZ),(R(1.95)*math.cos(b_),WY+R(1.95)*math.sin(b_),WZ)],.05,gold);q=(R(2.28)*math.cos(a),WY+R(2.28)*math.sin(a),WZ+.03);ringZ(q,R(.30),.04,gold,n=40);disc((q[0],q[1],WZ-.01),R(.27),[M(f'gm{i}',c,.3,emit=3.4,ec=c) for c in[['#ff4a3a','#ffb52e','#4dffa0','#4db8ff','#c06bff'][i]]][0],32)
    for i in range(20): a=i*TAU/20+PI/20;tube([(R(1.95)*math.cos(a),WY+R(1.95)*math.sin(a),WZ),(R(2.62)*math.cos(a),WY+R(2.62)*math.sin(a),WZ)],.022,gold2)
    for i in range(20):
        a=i*TAU/20
        if i%4!=1:t=np.linspace(-1,1,14);tube(np.stack([R(1.95+.52*(1-t*t)**.5)*np.cos(a+t*TAU/40),WY+R(1.95+.52*(1-t*t)**.5)*np.sin(a+t*TAU/40),np.full(14,WZ)],1),.020,gold)
    for i in range(10): a=PI/2+i*TAU/10+PI/10;tube([(R(.54)*math.cos(a),WY+R(.54)*math.sin(a),WZ),(R(1.02)*math.cos(a),WY+R(1.02)*math.sin(a),WZ)],.022,gold2)
    t=np.linspace(0,PI,60)
    for r,th,m_ in((3.62,.20,st),(3.38,.05,gold),(3.92,.06,gold),(4.25,.12,st)): tube(np.concatenate([[(r,-.4,WZ+.05)],np.stack([np.cos(t)*r,WY+np.sin(t)*r,np.full(60,WZ+.05)],1),[(-r,-.4,WZ+.05)]]),th,m_,n=16)
    # thềm bậc trước cửa sổ
    for i in range(9): box((0,-.42+i*.11,-14.7-i*.36),(5.6-i*.14,.12,.42),dk,.01);tube([(-2.8+i*.07,-.362+i*.11,-14.49-i*.36),(2.8-i*.07,-.362+i*.11,-14.49-i*.36)],.015,gold);tube([(-2.7+i*.07,-.40+i*.11,-14.485-i*.36),(2.7-i*.07,-.40+i*.11,-14.485-i*.36)],.006,ln)
    # cờ
    for sx in(-1,1):
        for z,ry in((-5.4,-.40),(-8.4,-.34),(-11.4,-.30),(-14.4,-.26)):
            x=2.92;m,nd,b=new_mat('cloth');b.inputs['Base Color'].default_value=(*srgb('#2a1a7a'),1);b.inputs['Roughness'].default_value=.72;b.inputs['Sheen Weight'].default_value=.6;W_,H_=.98,2.05;gx,gy=np.meshgrid(np.linspace(-.5,.5,25),np.linspace(0,1,41));tip=(1-np.abs(gx)*2)*.30;Y_=-gy*(H_+tip*gy);Z_=.05*np.sin(gx*11+gy*3)*(.3+gy);X_=gx*W_*(1-.03*np.sin(gy*4));Y0=SP-.30
            cs,sn=math.cos(ry*sx),math.sin(ry*sx);TR=lambda a,b_,c_:(sx*x+a*cs+c_*sn,Y0+b_,z-a*sn+c_*cs);v=np.stack(TR(X_.ravel(),Y_.ravel(),Z_.ravel()),1);f=[(r*25+c,r*25+c+1,(r+1)*25+c+1,(r+1)*25+c) for r in range(40) for c in range(24)];obj('bn',v,np.array(f),[m])
            for e_ in(0,24): tube(v.reshape(41,25,3)[:,e_],.018,gold)
            tube(v.reshape(41,25,3)[40],.02,gold);tube([TR(-.58,.03,0),TR(.58,.03,0)],.03,gold)
            for i in range(9): q=v.reshape(41,25,3)[40,i*3];tube([q,q+np.array([0,-.14,0])],.014,gold)
            for r_,t_ in((.31,.014),(.25,.007)): a=np.linspace(0,TAU,40,endpoint=False);tube(np.stack(TR(r_*np.cos(a),-1.0+r_*np.sin(a),np.full(40,.085)),1),t_,gold,True)
            for i in range(5): a=PI/2+i*TAU/5;b_=a+2*TAU/5;tube([TR(.25*math.cos(a),-1.0+.25*math.sin(a),.085),TR(.25*math.cos(b_),-1.0+.25*math.sin(b_),.085)],.011,gold)
    # đèn pha lê dọc lối đi
    for sx in(-1,1):
        for x,z in((2.72,.55),(2.42,-2.9),(2.30,-5.6),(2.30,-8.4),(2.30,-11.2),(2.30,-13.8)):
            p=(sx*x,-.48,z);lathe([(.0,0),(.26,0),(.26,.05),(.14,.09),(.055,.16),(.045,.8),(.075,.84),(.045,.88),(.05,1.12),(.20,1.24),(.24,1.36),(.21,1.37),(.05,1.26),(0,1.26)],p,32,gold)
            for i in range(4): a=i*PI/2+PI/4;tube([(p[0]+.21*math.cos(a),.88,p[2]+.21*math.sin(a)),(p[0]+.30*math.cos(a),1.08,p[2]+.30*math.sin(a)),(p[0]+.17*math.cos(a),1.36,p[2]+.17*math.sin(a))],.014,gold)
            lathe([(0,1.40),(.115,1.62),(.095,1.72),(0,2.0)],p,6,cy,smooth=False);point((p[0]*.94,1.25,p[2]+.2),24,'#7fc0ff')
    # ánh sáng
    area((0,3.6,WZ+.5),(0,.2,-4.),900,5.4,'#8a78ff');area((-3.4,5.0,5.0),(0,.3,-2),380,3.0,'#ffdcb0');area((3.8,4.4,4.6),(0,.5,-3),240,3.0,'#8fb4ff');area((0,6.6,-6),(0,0,-6),210,5.,'#9a8aff');area((0,6.6,-12),(0,0,-12),230,5.,'#9a8aff');area((0,6.0,1.2),(0,0,0),150,1.6,'#fff0dc')
    for sx in(-1,1):area((sx*6.2,4.6,-8),(sx*3,.0,-8),170,4.,'#6fd0ff')
def extra3():
    r=np.random.default_rng(5);Z=WZ+.10
    def orb(c,k,R=1.86*WS):
        m=M('orb',c,.6,0,0,k,c);nt=m.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');x=nt.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=1.5;x.inputs['Detail'].default_value=8;nt.links.new(tc.outputs['Object'],x.inputs['Vector']);rm=nt.nodes.new('ShaderNodeValToRGB');e=rm.color_ramp.elements;e[0].position=.36;e[0].color=(*[v*.30 for v in _s(c)],1);e[1].position=.60;e[1].color=(*_s(c),1);nt.links.new(x.outputs['Fac'],rm.inputs[0]);nt.links.new(rm.outputs[0],b.inputs['Emission Color']);disc((0,WY,Z),R,m,96)
    side=lambda lo,hi:r.uniform(lo,hi)
    if n=='crimson':
        orb('#ff5a44',1.05);wx=M('wx','#e8d8c0',.5,0,.2);fm=glow('#ffb050',26)
        for sx in(-1,1):
            for x,z in((2.62,-2.0),(2.75,-4.3),(2.72,-6.9),(2.72,-9.7),(2.72,-12.5)):
                for d in((0,0,.62),(.16,.10,.44),(-.15,.08,.52),(.05,-.16,.34)):
                    p=(sx*x+d[0],-.48,z+d[1]);lathe([(0,0),(.055,0),(.05,d[2]),(0,d[2]-.02)],p,16,wx);lathe([(0,0),(.022,.03),(.014,.10),(0,.15)],(p[0],-.48+d[2],p[2]),10,fm)
                point((sx*x,.35,z),10,'#ffb050',.1)
    if n=='sun':
        orb('#ffd878',1.35);g=M('sg','#f0b84a',.2,1.)
        for i in range(24):a=i*TAU/24;q=WS;ext([(math.cos(a-.05)*1.9*q,WY+math.sin(a-.05)*1.9*q),(math.cos(a)*(2.45 if i%2 else 2.62)*q,WY+math.sin(a)*(2.45 if i%2 else 2.62)*q),(math.cos(a+.05)*1.9*q,WY+math.sin(a+.05)*1.9*q)],.08,g,.01,Z)
        l=bpy.data.lights.new('s','SUN');l.energy=1.7;l.color=_s('#ffe0a8');l.angle=.03;o=link(bpy.data.objects.new('s',l));o.rotation_euler=(math.radians(48),0,math.radians(28))
    if n=='frost':
        ic=gem('#a8e8ff',.5,.04)
        for sx in(-1,1):
            for k in range(54):
                z=r.uniform(-15.5,-1.2);x=sx*r.uniform(2.7,4.7);h=r.uniform(.25,1.45)*(1.15 if abs(x)>3.4 else .62);crystal((x,-.50,z),h,h*.17,ic,(r.uniform(-.35,.35),r.uniform(-.35,.35)+sx*.2))
            for k in range(60):
                z=r.choice(BAY[1:]);a=r.uniform(.12,1.45);x=sx*math.cos(a)*CX;y=SP+math.sin(a)*3.0-.2;h=r.uniform(.25,.95);lathe([(0,-h),(h*.10,0),(0,.05)],(x,y,z+.1),7,ic)
    if n=='sakura':
        orb('#ffe4cc',.85);pk=M('pk','#ffb8d4',.6,0,0,.25,'#ff90c0')
        for _ in range(300):
            z=r.uniform(-14,1.2);p=np.array([r.uniform(-3.6,3.6),r.choice([-.47,r.uniform(-.3,4.4)]),z]);s=r.uniform(.035,.07)*(1+max(0,-z)*.05);a=r.uniform(0,TAU,3);q=np.array([(0,0,0),(s*.7,0,s*.6),(0,s*.25,s*1.6),(-s*.7,0,s*.6)]);c1,s1=math.cos(a[0]),math.sin(a[0]);c2,s2=math.cos(a[1]),math.sin(a[1]);flat=p[1]<-.4
            if flat and math.hypot(p[0],p[2])<2.6:continue
            Rm=np.array([[c1,0,s1],[0,1,0],[-s1,0,c1]])@(np.eye(3) if flat else np.array([[1,0,0],[0,c2,-s2],[0,s2,c2]]));obj('pt',q@Rm.T+p,[(0,1,2,3)],[pk],smooth=False)
        lp=M('lp','#ffe0b0',.7,0,0,5,'#ffb868');wd=M('wd','#1a0c0c',.4,0,.5)
        for sx in(-1,1):
            for x,z,y in((2.35,-4.4,2.75),(2.25,-7.2,3.15),(2.2,-10.,3.6),(2.1,-13.,4.1)):
                lathe([(.10,-.34),(.24,-.26),(.30,0),(.24,.26),(.10,.34)],(sx*x,y,z),20,lp,10,.06)
                for q in(-.36,.36):lathe([(0,-.04),(.13,-.04),(.13,.04),(0,.04)],(sx*x,y+q,z),20,wd)
                tube([(sx*x,y+.4,z),(sx*x,7.2,z)],.012,wd);tube([(sx*x,y-.4,z),(sx*x,y-.75,z)],.02,M('ts','#c02a3a',.7));point((sx*x*.95,y,z+.1),14,'#ffb868',.25)
    if n=='jade':
        orb('#d8ffb0',.80);vn=M('vn','#2a5a2c',.7);lf=[M('lf%d'%i,c,.5,0,.2) for i,c in enumerate(('#3f8a3a','#62a848','#2c6a34'))]
        for sx in(-1,1):
            for x,z in[(CX,z) for z in BAY]:
                for k in range(3):
                    t=np.linspace(0,1,56);a=t*(5+k)+k*2.1;P=np.stack([sx*x+.46*np.cos(a),-.4+t*(3.4+k*.4),z+.46*np.sin(a)],1);tube(P,.026,vn)
                    for q in P[::2]:
                        s=r.uniform(.10,.20);d=r.normal(size=3);d/=np.linalg.norm(d);u=np.cross(d,[0,1,0]);u/=np.linalg.norm(u)+1e-6;w=np.cross(d,u);obj('lf',np.array([q,q+(u*.45+w)*s*.5,q+w*s,q+(-u*.45+w)*s*.5])+d*.04,[(0,1,2,3)],[lf[r.integers(3)]],smooth=False)
            for k in range(14):
                a=r.uniform(.35,1.35);z=r.choice(BAY[1:]);x=sx*math.cos(a)*CX;y=SP+math.sin(a)*3.0-.2;L=r.uniform(.8,2.2);P=np.stack([np.full(24,x)+.05*np.sin(np.linspace(0,6,24)),y-np.linspace(0,L,24),np.full(24,z+.2)],1);tube(P,.012,vn)
                for q in P:s=r.uniform(.07,.15);a=r.uniform(0,TAU);obj('lf',np.array([q,q+[math.cos(a)*s*.5,-.3*s,math.sin(a)*s*.5+.02],q+[math.cos(a)*s,-s*.7,math.sin(a)*s],q+[math.cos(a+.8)*s*.5,-.4*s,math.sin(a+.8)*s*.5]]),[(0,1,2,3)],[lf[r.integers(3)]],smooth=False)
        for _ in range(110):lathe([(0,-.018),(.018,0),(0,.018)],(r.uniform(-3.4,3.4),r.uniform(-.2,4.),r.uniform(-14,.8)),6,glow('#d8ff8a',30))
    if n=='void':
        disc((0,WY,Z),1.9*WS,M('bk','#000000',.9,0,0,0,'#000000'),96)
        for R,t,c,k in((1.22,.085,'#ffd8a0',13),(1.34,.05,'#ff8a50',9),(1.48,.03,'#c850ff',8),(1.66,.016,'#7a5aff',7)):ringZ((0,WY,Z+.03),R*WS,t,glow(c,k))
        a=np.linspace(0,TAU,120,endpoint=False);tube(np.stack([2.35*WS*np.cos(a),WY+.30*np.sin(a)-.18*np.cos(a),np.full(120,Z+.12)],1),.045,glow('#ffb070',12),True)
        rk=vein(M('rk','#1a1430',.7),3,.6,'#4a2a80',.4);cr=gem('#d070ff',1.4)
        for sx in(-1,1):
            for _ in range(18):
                z=r.uniform(-14.5,-3.0);p=(sx*r.uniform(1.75,2.9),r.uniform(1.3,3.2-z*.12),z);s=r.uniform(.12,.36);o=lathe([(0,-1.5),(.5,-.7),(1,.0),(.8,.35),(0,.5)],(0,0,0),7,rk,smooth=False);o.scale=(s,s,s);o.rotation_euler=(r.uniform(-.4,.4),r.uniform(0,6),r.uniform(-.4,.4));o.location=b2(np.array([p]))[0]
                if r.random()<.6:crystal((p[0],p[1]+s*.3,p[2]),s*1.5,s*.26,cr,(r.uniform(-.3,.3),r.uniform(-.3,.3)))
        for _ in range(200):lathe([(0,-.012),(.012,0),(0,.012)],(r.uniform(-3.4,3.4),r.uniform(0,6),r.uniform(-15,.8)),4,glow('#f0d8ff',24))
build3();extra3();import os;os.makedirs(f'/home/claude/forge/hall/{n}',exist_ok=True)
W,H,sp=int(A[2]),int(A[3]),int(A[4]);s=setup(W,H,sp,(.012,.014,.04));s.cycles.max_bounces=7;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=4;s.view_settings.exposure=0
if len(A)>6:s.cycles.adaptive_threshold=float(A[6])
cam((0,1.28,4.7),(0,1.02,0),40);s.render.image_settings.color_mode='RGB';render(A[5] if len(A)>5 else f'/home/claude/forge/hall/{n}/hall3.png')
