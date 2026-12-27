# Các nền sảnh khác: cùng khung kiến trúc với sảnh gốc, đổi chất liệu, cửa sổ, ánh sáng và đồ trang trí.  python3 hall2.py tên W H mẫu
import sys;A=sys.argv[:];sys.argv=['x']
import hall
from hall import *
from icons import ext,spl,crystal,gem,glow,horn,vein as _v
K=['#e8b048','#b87a2c','#0a0f2a','#2c3f8a','#070b20','#24357c','#2a3560','#5a6cae','#1a2246','#3a4884','#8a5bff','#7a4aff','#6fd0ff','#58b8ff','#1a2ab0','#7fd8ff','#6a3aff','#b89aff','#e4dcff','#4a6aff','#2a1a7a','#8a78ff','#ffdcb0','#8fb4ff','#9a8aff','#fff0dc','#7fc0ff']
T=dict(
 crimson=['#e0a050','#a86a34','#1c0609','#8a1a26','#14040a','#6a1220','#4a1a1e','#8a3438','#2a0c12','#6a1e26','#ff4a3a','#ff2a2a','#ffa060','#ff6a2a','#8a0c18','#ffa888','#c81a2a','#ff6a58','#ffc0a8','#ff3a2a','#70101c','#ff5a48','#ffd8a8','#ff8a70','#ff7060','#ffe8d0','#ff8a50'],
 frost=['#e4eef6','#a8bccc','#2a566e','#a8e0f4','#163850','#6ac0e4','#a8cce0','#eefaff','#3c6c8a','#b0e0f4','#90ecff','#6ae0ff','#d0f8ff','#a0ecff','#2070b8','#e0fcff','#50b8f0','#b0ecff','#f0fcff','#6ac8ff','#1c5c90','#80d0ff','#e8f4ff','#b0e4ff','#a0dcff','#ffffff','#b0ecff'],
 sun=['#f0b84a','#c08430','#4a3620','#d8a854','#5a4428','#d8b070','#ece0c8','#c8a468','#9a8254','#e0c48a','#ffcc58','#ffb030','#ffe8b0','#ffd070','#d07818','#fff4c0','#ffa428','#ffdc80','#fff8dc','#ffc860','#90201c','#ffd890','#fff0d0','#ffe0b0','#ffe4a8','#fff8e8','#ffdc98'],
 sakura=['#e8b860','#b8803c','#2c1020','#9a4468','#180c20','#6a3054','#962428','#c24a3c','#201e3c','#54427a','#ff94c8','#ff70b0','#ffd49a','#ffb060','#2c1e64','#ffd8ea','#8c40a0','#ffa4c8','#fff4e4','#b070e0','#cc5080','#d890e0','#ffe0c8','#f0b0e0','#d8a0f0','#fff0e8','#ffc080'],
 jade=['#d8b860','#9a8038','#0a261e','#309068','#081e16','#246a4c','#42664e','#88b896','#163824','#447a54','#6affac','#40ff90','#c8ff98','#a0ff70','#0c6440','#e0ffb8','#30b474','#98ffb8','#f0ffe0','#50e090','#1c6440','#80f0b0','#f0ffd0','#a8f0c0','#90e8b0','#fcffe8','#b8ffa0'],
 void=['#c8a0e8','#8858b8','#07050f','#48208a','#05030c','#341470','#241a3e','#6a48b0','#0c0818','#281650','#d060ff','#b030ff','#ff9af0','#ff60e0','#0e0634','#ff98ec','#5820d0','#9868ff','#ffd0a0','#7030f0','#400c64','#a060ff','#ffc0e8','#8080ff','#9050ff','#f0e0ff','#ff80e8'])
n=A[1];MP=dict(zip(K,T[n]));_s=hall.srgb
def srgb2(h):return _s(MP.get(h.lower(),h) if isinstance(h,str) else h)
hall.srgb=srgb2
import scene;scene.srgb.__globals__  # đèn cũng phải đổi màu
_ar=hall.area
def area2(p,a,e,s=1,c='#ffffff',**k):return _ar(p,a,e*EG.get(n,1.),s,MP.get(c,c),**k)
EG=dict(sun=1.35,frost=1.15,void=.85);hall.area=area2
_sh=0
def extra():
    r=np.random.default_rng(5);Z=-8.86
    def orb(c,k,R=1.86,tex=None):
        m=M('orb',c,.6,0,0,k,c);nt=m.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');x=nt.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=1.7;x.inputs['Detail'].default_value=7;nt.links.new(tc.outputs['Object'],x.inputs['Vector']);rm=nt.nodes.new('ShaderNodeValToRGB');e=rm.color_ramp.elements;e[0].position=.36;e[0].color=(*[v*.30 for v in _s(c)],1);e[1].position=.60;e[1].color=(*_s(c),1);nt.links.new(x.outputs['Fac'],rm.inputs[0]);nt.links.new(rm.outputs[0],b.inputs['Emission Color']);disc((0,3.55,Z),R,m,96)
    if n=='crimson':
        orb('#ff5a44',1.25)
        for sx in(-1,1):
            for x,z in((2.05,-2.2),(2.25,-1.2),(1.9,-3.9)):
                for d in((0,0,.62),(.16,.10,.44),(-.15,.08,.52)):
                    p=(sx*x+d[0],-.48,z+d[1]);lathe([(0,0),(.055,0),(.05,d[2]),(0,d[2]-.02)],p,16,M('wx','#e8d8c0',.5,0,.2));lathe([(0,0),(.022,.03),(.014,.10),(0,.15)],(p[0],-.48+d[2],p[2]),10,glow('#ffb050',26))
    if n=='sun':
        orb('#ffd878',1.7);g=M('sg','#f0b84a',.2,1.)
        for i in range(24):a=i*TAU/24;ext([(math.cos(a-.05)*1.9,3.55+math.sin(a-.05)*1.9),(math.cos(a)*(2.5 if i%2 else 2.8),3.55+math.sin(a)*(2.5 if i%2 else 2.8)),(math.cos(a+.05)*1.9,3.55+math.sin(a+.05)*1.9)],.08,g,.01,Z)
        l=bpy.data.lights.new('s','SUN');l.energy=2.2;l.color=_s('#ffe0a8');l.angle=.03;o=bpy.data.objects.new('s',l);bpy.context.scene.collection.objects.link(o);o.rotation_euler=(math.radians(48),0,math.radians(28))
    if n=='frost':
        ic=gem('#a8e8ff',.5,.04)
        for sx in(-1,1):
            for k in range(26):
                z=r.uniform(-6.8,1.6);x=sx*r.uniform(2.75,4.6);h=r.uniform(.25,1.5)*(1.2 if abs(x)>3.4 else .7);crystal((x,-.50,z),h,h*.17,ic,(r.uniform(-.35,.35),r.uniform(-.35,.35)+sx*.2))
            for k in range(34):x=sx*r.uniform(1.2,4.2);z=r.choice([-.9,-3.9,-6.9]);y=5.5+math.sqrt(max(0,1-(x/3.6)**2))*2.4;h=r.uniform(.25,.95);lathe([(0,-h),(h*.10,0),(0,.05)],(x,y,z+.1),7,ic)
    if n=='sakura':
        orb('#ffe4cc',.95);pk=M('pk','#ffb8d4',.6,0,0,.25,'#ff90c0')
        for _ in range(170):
            p=np.array([r.uniform(-4,4),r.choice([-.47,r.uniform(-.3,5)]),r.uniform(-7,1.5)]);s=r.uniform(.035,.07);a=r.uniform(0,TAU,3);q=np.array([(0,0,0),(s*.7,0,s*.6),(0,s*.25,s*1.6),(-s*.7,0,s*.6)]);c1,s1=math.cos(a[0]),math.sin(a[0]);c2,s2=math.cos(a[1]),math.sin(a[1]);flat=p[1]<-.4;Rm=np.array([[c1,0,s1],[0,1,0],[-s1,0,c1]])@(np.eye(3) if flat else np.array([[1,0,0],[0,c2,-s2],[0,s2,c2]]));obj('pt',q@Rm.T+p,[(0,1,2,3)],[pk],smooth=False)
        lp=M('lp','#ffe0b0',.7,0,0,5,'#ffb868');wd=M('wd','#1a0c0c',.4,0,.5)
        for sx in(-1,1):
            for x,z,y in((2.5,-1.6,3.7),(2.35,-4.7,3.9),(1.9,-6.6,4.6)):
                lathe([(.10,-.34),(.24,-.26),(.30,0),(.24,.26),(.10,.34)],(sx*x,y,z),20,lp,10,.06)
                for q in(-.36,.36):lathe([(0,-.04),(.13,-.04),(.13,.04),(0,.04)],(sx*x,y+q,z),20,wd)
                tube([(sx*x,y+.4,z),(sx*x,7.6,z)],.012,wd);tube([(sx*x,y-.4,z),(sx*x,y-.75,z)],.02,M('ts','#c02a3a',.7))
    if n=='jade':
        orb('#d8ffb0',.9);vn=M('vn','#2a5a2c',.7);lf=[M('lf%d'%i,c,.5,0,.2) for i,c in enumerate(('#3f8a3a','#62a848','#2c6a34'))]
        for sx in(-1,1):
            for x,z in((3.55,-.9),(3.45,-3.9),(3.35,-6.9),(4.6,2.0)):
                for k in range(3):
                    t=np.linspace(0,1,60);a=t*(5+k)+k*2.1;P=np.stack([sx*x+.46*np.cos(a),-.4+t*(4.6+k*.5),z+.46*np.sin(a)],1);tube(P,.026,vn)
                    for q in P[::2]:
                        s=r.uniform(.10,.20);d=r.normal(size=3);d/=np.linalg.norm(d);u=np.cross(d,[0,1,0]);u/=np.linalg.norm(u)+1e-6;w=np.cross(d,u);obj('lf',np.array([q,q+(u*.45+w)*s*.5,q+w*s,q+(-u*.45+w)*s*.5])+d*.04,[(0,1,2,3)],[lf[r.integers(3)]],smooth=False)
            for k in range(9):
                x=sx*r.uniform(1.0,3.0);z=r.choice([-.9,-3.9,-6.9]);y=5.6+math.sqrt(max(0,1-(x/3.5)**2))*2.5;L=r.uniform(.8,2.2);P=np.stack([np.full(24,x)+.05*np.sin(np.linspace(0,6,24)),y-np.linspace(0,L,24),np.full(24,z+.2)],1);tube(P,.012,vn)
                for q in P[1::1]:s=r.uniform(.07,.15);a=r.uniform(0,TAU);obj('lf',np.array([q,q+[math.cos(a)*s*.5,-.3*s,math.sin(a)*s*.5+.02],q+[math.cos(a)*s,-s*.7,math.sin(a)*s],q+[math.cos(a+.8)*s*.5,-.4*s,math.sin(a+.8)*s*.5]]),[(0,1,2,3)],[lf[r.integers(3)]],smooth=False)
        for _ in range(70):lathe([(0,-.018),(.018,0),(0,.018)],(r.uniform(-3.6,3.6),r.uniform(-.2,4.4),r.uniform(-7,1.4)),6,glow('#d8ff8a',30))
    if n=='void':
        disc((0,3.55,Z),1.9,M('bk','#000000',.9,0,0,0,'#000000'),96)
        for R,t,c,k in((1.22,.085,'#ffd8a0',16),(1.34,.05,'#ff8a50',10),(1.48,.03,'#c850ff',9),(1.66,.016,'#7a5aff',7)):ringZ((0,3.55,Z+.03),R,t,glow(c,k))
        a=np.linspace(0,TAU,120,endpoint=False);tube(np.stack([2.35*np.cos(a),3.55+.30*np.sin(a)-.18*np.cos(a),np.full(120,Z+.12)],1),.045,glow('#ffb070',14),True)
        rk=_v(M('rk','#1a1430',.7),3,.6,'#4a2a80',.4);cr=gem('#d070ff',1.4)
        for sx in(-1,1):
            for _ in range(11):
                p=(sx*r.uniform(1.7,3.1),r.uniform(1.6,5.6),r.uniform(-7.5,-1.6));s=r.uniform(.12,.40);o=lathe([(0,-1.5),(.5,-.7),(1,.0),(.8,.35),(0,.5)],(0,0,0),7,rk,smooth=False);o.scale=(s,s,s);o.rotation_euler=(r.uniform(-.4,.4),r.uniform(0,6),r.uniform(-.4,.4));o.location=b2(np.array([p]))[0]
                if r.random()<.6:crystal((p[0],p[1]+s*.3,p[2]),s*1.5,s*.26,cr,(r.uniform(-.3,.3),r.uniform(-.3,.3)))
        for _ in range(130):lathe([(0,-.012),(.012,0),(0,.012)],(r.uniform(-3.4,3.4),r.uniform(0,6),r.uniform(-8,1)),4,glow('#f0d8ff',24))
build();extra();import os;os.makedirs(f'/home/claude/forge/hall/{n}',exist_ok=True);shoot(int(A[2]),int(A[3]),int(A[4]),f'/home/claude/forge/hall/{n}/hall.png')
