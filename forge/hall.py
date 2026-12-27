# Sảnh Ngũ Ấn: dựng một lần bằng Cycles, trong game chiếu lại lên khối đơn giản
import sys;sys.path.insert(0,'/home/claude/forge/lib')
from scene import *
import bmesh
PI=math.pi;TAU=2*PI
def M(name,base,rough=.4,metal=0,coat=0,emit=0,ec=None,spec=.5):
    m,n,b=new_mat(name);b.inputs['Base Color'].default_value=(*srgb(base),1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.04;b.inputs['Specular IOR Level'].default_value=spec
    if emit:b.inputs['Emission Color'].default_value=(*srgb(ec or base),1);b.inputs['Emission Strength'].default_value=emit
    return m
def vein(m,scale=3.,amt=.5,c='#3a4a8a',bump=.0,rv=.12):
    n=m.node_tree;b=n.nodes['Principled BSDF'];tc=n.nodes.new('ShaderNodeTexCoord');x=n.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=scale;x.inputs['Detail'].default_value=9;x.inputs['Distortion'].default_value=1.6;n.links.new(tc.outputs['Object'],x.inputs['Vector'])
    r=n.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;bc=tuple(b.inputs['Base Color'].default_value);e[0].position=.42;e[0].color=bc;e[1].position=.50;e[1].color=tuple(np.array(bc)*(1-amt)+np.array((*srgb(c),1))*amt);z=r.color_ramp.elements.new(.58);z.color=bc;n.links.new(x.outputs['Fac'],r.inputs[0]);n.links.new(r.outputs[0],b.inputs['Base Color'])
    y=n.nodes.new('ShaderNodeMapRange');y.inputs[3].default_value=max(.03,b.inputs['Roughness'].default_value-rv);y.inputs[4].default_value=b.inputs['Roughness'].default_value+rv;n.links.new(x.outputs['Fac'],y.inputs[0]);n.links.new(y.outputs[0],b.inputs['Roughness'])
    if bump:
        q=n.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;n.links.new(x.outputs['Fac'],q.inputs['Height']);n.links.new(q.outputs[0],b.inputs['Normal'])
    return m
def lathe(P,at=(0,0,0),n=64,mat=None,flute=0,fd=.05,smooth=True,name='l'):
    P=np.array(P,float);v=[];f=[];a=np.arange(n)/n*TAU
    for r,y in P:
        rr=r*(1-(fd*(.5+.5*np.cos(a*flute))**.6 if flute and r>0 else 0));v.append(np.stack([rr*np.cos(a),np.full(n,y),rr*np.sin(a)],1))
    v=np.concatenate(v)+np.array(at)
    for i in range(len(P)-1):
        for j in range(n): f.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
    o=obj(name,v,np.array(f),[mat],smooth=smooth)
    if smooth:
        m=o.modifiers.new('e','EDGE_SPLIT');m.split_angle=math.radians(35)
    return o
def box(c,s,mat,bev=.02,ry=0,name='b'):
    x,y,z=np.array(s)/2;v=np.array([(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)],float);cs,sn=math.cos(ry),math.sin(ry);v=np.stack([v[:,0]*cs+v[:,2]*sn,v[:,1],-v[:,0]*sn+v[:,2]*cs],1)+np.array(c)
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)];o=obj(name,v,f,[mat],smooth=False)
    if bev: m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=2
    return o
def tube(P,r,mat,closed=False,n=10,name='t'):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=max(1,n//4);s=c.splines.new('POLY');P=b2(np.array(P,float));s.points.add(len(P)-1)
    for i,p in enumerate(P): s.points[i].co=(*p,1)
    s.use_cyclic_u=closed;o=bpy.data.objects.new(name,c);bpy.context.scene.collection.objects.link(o);c.materials.append(mat);return o
def ringY(r,y,t,mat,at=(0,0),n=96): a=np.arange(n)/n*TAU;return tube(np.stack([at[0]+r*np.cos(a),np.full(n,y),at[1]+r*np.sin(a)],1),t,mat,True)
def ringZ(c,r,t,mat,a0=0,a1=TAU,n=96):
    full=abs(a1-a0-TAU)<1e-6;a=np.linspace(a0,a1,n,endpoint=not full);return tube(np.stack([c[0]+r*np.cos(a),c[1]+r*np.sin(a),np.full(n,c[2])],1),t,mat,full)
def disc(c,r,mat,n=96,r0=0,axis='z'):
    a=np.arange(n)/n*TAU;R=np.stack([np.cos(a),np.sin(a)],1);o=[]
    v=np.concatenate([R*r,R*max(r0,1e-3)]);v=np.stack([v[:,0]+c[0],v[:,1]+c[1],np.full(2*n,c[2])],1) if axis=='z' else np.stack([v[:,0]+c[0],np.full(2*n,c[1]),-v[:,1]+c[2]],1)
    return obj('d',v,np.array([(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]),[mat],smooth=False)
def build():
    reset();gold=M('gold','#e8b048',.24,1.);gold2=M('gold2','#b87a2c',.34,1.);dk=vein(M('dk','#0a0f2a',.14,0,.6),2.2,.55,'#2c3f8a');fl=vein(M('fl','#070b20',.09,0,.8),1.3,.45,'#24357c');st=vein(M('st','#2a3560',.38),2.6,.35,'#5a6cae',.12);wl=vein(M('wl','#1a2246',.55),1.6,.3,'#3a4884',.25)
    vio=M('vio','#8a5bff',.4,emit=9,ec='#7a4aff');cy=M('cy','#6fd0ff',.4,emit=10,ec='#58b8ff');warm=M('warm','#ffc070',.4,emit=16,ec='#ffb050')
    # sàn và vân vàng
    obj('floor',np.array([(-30,-.48,12),(30,-.48,12),(30,-.48,-14),(-30,-.48,-14)],float),[(0,1,2,3)],[fl],smooth=False)
    for r,t in((2.95,.022),(3.12,.010),(4.6,.018),(7.2,.02)): ringY(r,-.478,t,gold)
    for i in range(20):
        a=i*TAU/20+PI/20;tube([(3.12*math.cos(a),-.478,3.12*math.sin(a)),(4.6*math.cos(a),-.478,4.6*math.sin(a))],.010,gold2)
    for i in range(10): a=i*TAU/10;p=(3.86*math.cos(a),-.476,3.86*math.sin(a));disc(p,.13,gold,4,.0,'y')
    # bệ ba bậc
    lathe([(0,0),(1.46,0),(1.50,-.02),(1.50,-.075),(1.56,-.10),(1.56,-.135),(1.88,-.135),(1.93,-.155),(1.93,-.22),(1.99,-.245),(1.99,-.285),(2.33,-.285),(2.38,-.305),(2.38,-.40),(2.46,-.43),(2.46,-.48)],n=128,mat=dk)
    for r,y,t in((1.50,-.008,.020),(1.935,-.145,.022),(2.385,-.295,.024),(2.47,-.465,.022)): ringY(r,y,t,gold,n=160)
    for r,y in((1.565,-.118),(1.995,-.266),(2.40,-.415)): ringY(r,y,.012,vio,n=160)
    for r,t in((1.36,.010),(1.28,.005),(.62,.006)): ringY(r,.002,t,gold,n=160)
    for i in range(5): a=-PI/2+i*TAU/5;b=a+2*TAU/5;tube([(1.28*math.cos(a),.002,1.28*math.sin(a)),(1.28*math.cos(b),.002,1.28*math.sin(b))],.007,gold);
    for i in range(40): a=i*TAU/40;tube([(1.285*math.cos(a),.002,1.285*math.sin(a)),((1.36 if i%4 else 1.355)*math.cos(a),.002,1.36*math.sin(a))],.004,gold2)
    for i in range(10):
        a=i*TAU/10+PI/10;box((2.18*math.cos(a),-.262,2.18*math.sin(a)),(.16,.05,.05),gold,.01,-a+PI/2)
    # cột
    prof=[(.62,-.48),(.62,-.30),(.56,-.27),(.56,-.10),(.60,-.07),(.60,.0),(.50,.05),(.47,.12)]
    shaft=[(.40,.12),(.385,2.2),(.37,4.7)];cap=[(.42,4.70),(.45,4.76),(.40,4.84),(.44,5.0),(.56,5.24),(.66,5.30),(.66,5.42),(.72,5.46),(.72,5.60)]
    for sx in(-1,1):
        for x,z in((3.55,-.9),(3.45,-3.9),(3.35,-6.9),(4.6,2.0)):
            p=(sx*x,0,z);lathe(prof,p,48,dk);lathe(shaft,p,96,st,16,.10);lathe(cap,p,48,st)
            for r,y,t in((.61,-.29,.022),(.60,-.035,.026),(.475,.12,.022),(.415,.24,.016),(.405,1.0,.012),(.38,4.60,.022),(.43,4.73,.026),(.665,5.36,.026),(.72,5.53,.03)): ringY(r,y,t,gold,(p[0],p[2]),48)
            lathe([(.405,.9),(.418,.93),(.418,1.32),(.405,1.35)],p,48,gold2)
            for i in range(8): a=i*TAU/8;q=(p[0]+.42*math.cos(a),1.125,p[2]+.42*math.sin(a));lathe([(0,-.09),(.035,0),(0,.09)],q,4,cy if i%2 else gold,smooth=False)
            for i in range(10): a=i*TAU/10;tube([(p[0]+.40*math.cos(a),4.86,p[2]+.40*math.sin(a)),(p[0]+.47*math.cos(a),5.04,p[2]+.47*math.sin(a)),(p[0]+.60*math.cos(a),5.20,p[2]+.60*math.sin(a)),(p[0]+.62*math.cos(a),5.12,p[2]+.62*math.sin(a))],.020,gold)
        # vòm nối cột
        for z0,z1,x0,x1 in((-.9,-3.9,3.55,3.45),(-3.9,-6.9,3.45,3.35),(2.0,-.9,4.6,3.55)):
            t=np.linspace(0,PI,30);P=np.stack([sx*(x0+(x1-x0)*(1-np.cos(t))/2),5.6+np.sin(t)*1.25,z0+(z1-z0)*(1-np.cos(t))/2],1);tube(P,.20,st);tube(P+np.array([-sx*.17,-.10,0]),.03,gold)
    for z,x in((-.9,3.55),(-3.9,3.45),(-6.9,3.35)): t=np.linspace(0,PI,40);P=np.stack([np.cos(t)*x,5.6+np.sin(t)*2.6,np.full(40,z)],1);tube(P,.22,st);tube(P*np.array([.95,1,1])+np.array([0,-.12,.12]),.035,gold)
    # tường sau, cửa sổ hoa hồng
    box((0,3.5,-9.6),(24,9.5,.6),wl,0);C=(0,3.55,-9.05)
    gl,n,b=new_mat('glass');tc=n.nodes.new('ShaderNodeTexCoord');vo=n.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=2.6;n.links.new(tc.outputs['Object'],vo.inputs['Vector']);rm=n.nodes.new('ShaderNodeValToRGB');e=rm.color_ramp.elements;e[0].color=(*srgb('#1a2ab0'),1);e[1].color=(*srgb('#7fd8ff'),1);z=e.new(.45);z.color=(*srgb('#6a3aff'),1);z=e.new(.75);z.color=(*srgb('#b89aff'),1);sp=n.nodes.new('ShaderNodeSeparateColor');n.links.new(vo.outputs['Color'],sp.inputs[0]);n.links.new(sp.outputs[0],rm.inputs[0]);n.links.new(rm.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.9;b.inputs['Base Color'].default_value=(0,0,0,1)
    vd=vo.outputs['Distance']
    disc((0,3.55,-9.22),2.75,gl);core=M('core','#ffffff',.4,emit=3.6,ec='#e4dcff');disc((0,3.55,-9.18),.52,core,64)
    for r,t in((2.86,.15),(2.60,.045),(1.95,.05),(1.02,.05),(.56,.07)): ringZ(C,r,t,gold)
    for i in range(5):
        a=PI/2+i*TAU/5;b_=a+2*TAU/5;tube([(1.95*math.cos(a),3.55+1.95*math.sin(a),-9.05),(1.95*math.cos(b_),3.55+1.95*math.sin(b_),-9.05)],.05,gold);q=(2.27*math.cos(a),3.55+2.27*math.sin(a),-9.02);ringZ(q,.30,.04,gold,n=40);disc((q[0],q[1],-9.06),.27,[M(f'gm{i}',c,.3,emit=3.6,ec=c) for c in[['#ff4a3a','#ffb52e','#4dffa0','#4db8ff','#c06bff'][i]]][0],32)
    for i in range(20): a=i*TAU/20+PI/20;tube([(1.95*math.cos(a),3.55+1.95*math.sin(a),-9.05),(2.60*math.cos(a),3.55+2.60*math.sin(a),-9.05)],.022,gold2)
    for i in range(10): a=PI/2+i*TAU/10+PI/10;tube([(.56*math.cos(a),3.55+.56*math.sin(a),-9.05),(1.02*math.cos(a),3.55+1.02*math.sin(a),-9.05)],.022,gold2)
    t=np.linspace(0,PI,50)
    for r,th,m_ in((3.25,.16,st),(3.05,.05,gold),(3.5,.06,gold)): tube(np.concatenate([[(r,-.4,-9.0)],np.stack([np.cos(t)*r,3.55+np.sin(t)*r,np.full(50,-9.0)],1),[(-r,-.4,-9.0)]]),th,m_)
    # cửa sổ hẹp hai bên
    gl2=M('gl2','#000000',.4,emit=2.0,ec='#4a6aff')
    for sx in(-1,1):
        for x in(4.6,6.0,7.4):
            c=(sx*x,3.2,-9.15);t=np.linspace(0,PI,20);v=[(c[0]-.42,.6,-9.24),(c[0]+.42,.6,-9.24)]+[(c[0]+.42*math.cos(q),4.8+.75*math.sin(q),-9.24) for q in t];obj('w',np.array(v,float),[tuple(range(len(v)))],[gl2],smooth=False);tube(v,.05,gold,True)
            for y in(1.6,2.6,3.6,4.6): tube([(c[0]-.42,y,-9.2),(c[0]+.42,y,-9.2)],.018,gold2)
            tube([(c[0],.6,-9.2),(c[0],5.5,-9.2)],.018,gold2)
    # cầu thang sau bệ
    for i in range(8): box((0,-.42+i*.12,-5.6-i*.38),(4.6-i*.12,.13,.44),dk,.01);tube([(-2.3+i*.06,-.352+i*.12,-5.37-i*.38),(2.3-i*.06,-.352+i*.12,-5.37-i*.38)],.014,gold)
    # cờ
    for sx in(-1,1):
        for x,z,ry in((3.05,-2.35,-.55),(2.95,-5.35,-.45)):
            m,n,b=new_mat('cloth');b.inputs['Base Color'].default_value=(*srgb('#2a1a7a'),1);b.inputs['Roughness'].default_value=.75;b.inputs['Sheen Weight'].default_value=.6;W_,H_=1.05,2.7;gx,gy=np.meshgrid(np.linspace(-.5,.5,25),np.linspace(0,1,41));tip=(1-np.abs(gx)*2)*.32;Y_=-gy*(H_+tip*gy);Z_=.05*np.sin(gx*11+gy*3)*(.3+gy);X_=gx*W_*(1-.03*np.sin(gy*4))
            cs,sn=math.cos(ry*sx),math.sin(ry*sx);TR=lambda a,b_,c_:(sx*x+a*cs+c_*sn,4.45+b_,z-a*sn+c_*cs);v=np.stack(TR(X_.ravel(),Y_.ravel(),Z_.ravel()),1);f=[(r*25+c,r*25+c+1,(r+1)*25+c+1,(r+1)*25+c) for r in range(40) for c in range(24)];obj('bn',v,np.array(f),[m])
            for e_ in(0,24): tube(v.reshape(41,25,3)[:,e_],.018,gold)
            tube(v.reshape(41,25,3)[40],.02,gold);tube([TR(-.62,.03,0),TR(.62,.03,0)],.03,gold)
            for i in range(9): q=v.reshape(41,25,3)[40,i*3];tube([q,q+np.array([0,-.14,0])],.014,gold)
            for r_,t_ in((.33,.014),(.27,.007)): a=np.linspace(0,TAU,40,endpoint=False);tube(np.stack(TR(r_*np.cos(a),-1.35+r_*np.sin(a),np.full(40,.085)),1),t_,gold,True)
            for i in range(5): a=PI/2+i*TAU/5;b_=a+2*TAU/5;tube([TR(.27*math.cos(a),-1.35+.27*math.sin(a),.085),TR(.27*math.cos(b_),-1.35+.27*math.sin(b_),.085)],.011,gold)
    # đèn pha lê
    for sx in(-1,1):
        for x,z in((2.72,.55),(2.45,-3.1)):
            p=(sx*x,-.48,z);lathe([(.0,0),(.26,0),(.26,.05),(.14,.09),(.055,.16),(.045,.8),(.075,.84),(.045,.88),(.05,1.12),(.20,1.24),(.24,1.36),(.21,1.37),(.05,1.26),(0,1.26)],p,32,gold)
            for i in range(4): a=i*PI/2+PI/4;tube([(p[0]+.21*math.cos(a),.88,p[2]+.21*math.sin(a)),(p[0]+.30*math.cos(a),1.08,p[2]+.30*math.sin(a)),(p[0]+.17*math.cos(a),1.36,p[2]+.17*math.sin(a))],.014,gold)
            lathe([(0,1.40),(.115,1.62),(.095,1.72),(0,2.0)],p,6,cy,smooth=False)
            l=bpy.data.lights.new('p','POINT');l.energy=26;l.color=srgb('#7fc0ff');l.shadow_soft_size=.15;o=bpy.data.objects.new('p',l);bpy.context.scene.collection.objects.link(o);o.location=b2(np.array([(p[0]*.94,1.25,p[2]+.2)]))[0]
    # đèn chiếu
    area((0,3.6,-8.6),(0,.4,1.),520,4.6,'#8a78ff');area((-3.6,5.2,5.4),(0,.3,-1),420,3.4,'#ffdcb0');area((4.4,4.4,4.6),(0,.5,-2),260,3.4,'#8fb4ff');area((0,7.2,-3),(0,0,-3),190,5.,'#9a8aff');area((0,6.0,1.2),(0,0,0),150,1.6,'#fff0dc')
def shoot(W,H,spp,out):
    s=setup(W,H,spp,(.012,.014,.04));s.cycles.max_bounces=7;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=4;s.view_settings.exposure=0;cam((0,1.30,5.6),(0,1.15,0),48);vl=bpy.context.view_layer;vl.use_pass_z=True;s.render.image_settings.color_mode='RGB';render(out)
if __name__=='__main__':
    a=sys.argv;build();shoot(int(a[1]),int(a[2]),int(a[3]),a[4])
