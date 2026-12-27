"""con trỏ cơ khí mạ vàng: mũi tên giáp nhiều lớp, bánh răng, đinh tán, lõi sáng -> art/ui-cur.png, ui-cur2.png"""
import bpy,math,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,c,m=.72,r=.25,e=0,ec=None):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=m;b.inputs['Roughness'].default_value=r
    if e:b.inputs['Emission Color'].default_value=(*(ec or c),1);b.inputs['Emission Strength'].default_value=e
    return M
G=mat('g',(1.,.62,.16),1,.28);G2=mat('g2',(.80,.34,.06),1,.36);K=mat('k',(.012,.010,.014),.6,.4);hot='2' in sys.argv;L=mat('l',(.06,.45,1.) if not hot else (1.,.42,.12),0,.3,2.2 if not hot else 3.2);BR=mat('b',(.25,.13,.05),1,.4)
def plate(P,z,h,m,bev=.02,holes=()):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=h/2;c.bevel_depth=bev;c.bevel_resolution=3
    for Q in (P,*holes):
        s=c.splines.new('POLY');s.points.add(len(Q)-1);s.use_cyclic_u=True
        for p,q in zip(s.points,Q):p.co=(q[0],q[1],0,1)
    o=bpy.data.objects.new('p',c);o.location.z=z;o.data.materials.append(m);S.collection.objects.link(o);return o
def ci(x,y,r,n=28):return [(x+math.cos(a/n*math.tau)*r,y+math.sin(a/n*math.tau)*r) for a in range(n)]
def gear(x,y,r,n,z,h,m,hole=.4):
    P=[]
    for i in range(n):
        for a,q in((-.30,.82),(-.18,1.),(.18,1.),(.30,.82)):t=(i+a)/n*math.tau;P.append((x+math.cos(t)*r*q,y+math.sin(t)*r*q))
    return plate(P,z,h,m,.012,(ci(x,y,r*hole),))
def ball(x,y,z,r,m):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=24,ring_count=14);o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth()
# hai mảnh kim loại vát cạnh ghép dọc theo sống mũi tên, khe ghép hắt sáng, ngọc cắt giác ở giữa
CG=(.30,.95,1.) if not hot else (1.,.50,.14)
ML=mat('ml',(1.,.50,.08),.7,.28);MR=mat('mr',(.80,.70,.56),.8,.24);GH=mat('gh',CG,0,.2,.95)
def em(n,c):M=mat(n,(0,0,0),0,1,1,c);M.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0;return M
JW=[em('j%d'%i,c) for i,c in enumerate([(.05,.62,1.),(.0,.20,.75),(.0,.10,.45),(.02,.38,.95),(.55,.95,1.)] if not hot else [(1.,.42,.03),(.75,.12,.0),(.45,.05,.0),(.95,.25,.01),(1.,.85,.40)])]
def mesh(V,F,m,name='m'):
    d=bpy.data.meshes.new(name);d.from_pydata(V,[],[f for f in F]);d.update();o=bpy.data.objects.new(name,d)
    for q in (m if isinstance(m,list) else [m]):d.materials.append(q)
    S.collection.objects.link(o);return o
T=(0,0);R=(1.86,-1.74);Q=(1.22,-2.78);B=(0,-2.56);M_=(.60,-2.665);ce=(.70,-1.72)
k=lambda p,q,z:(ce[0]+(p[0]-ce[0])*q,ce[1]+(p[1]-ce[1])*q,z)
plate([k(p,1.075,0)[:2] for p in(T,R,Q,B)],-.12,.16,K,.05)      # đế đen viền ngoài
plate([k(p,.97,0)[:2] for p in(T,R,Q,B)],.0,.06,GH,.0)          # ánh sáng hắt qua khe ghép
def half(P,m,sx,sy):
    V=[];n=len(P)
    for q,z in((1,0.),(.90,.20),(.72,.36),(.47,.16),(.47,.0)):
        for i,p in enumerate(P):
            v=k(p,q,z);e=1 if i in(0,n-1) else .35;V.append((v[0]+sx*e,v[1]+sy*e,z))
    F=[(r*n+i,r*n+i+1,(r+1)*n+i+1,(r+1)*n+i) for r in range(4) for i in range(n-1)]
    F+=[tuple(r*n for r in range(5)),tuple(r*n+n-1 for r in range(4,-1,-1))];o=mesh(V,F,m)
    b=o.modifiers.new('b','BEVEL');b.width=.018;b.segments=2
half([T,B,M_],ML,-.040,.0);half([M_,Q,R,T],MR,.040,.0)
# chốt khoá giữ hai mảnh
plate([k(p,1,0)[:2] for p in((.46,-2.36),(.80,-2.42),(.84,-2.62),(.42,-2.55))],.34,.10,ML,.03);ball(.63,-2.49,.42,.055,K)
# ngọc trên ổ đen
plate([k(p,.49,0)[:2] for p in(T,R,Q,B)],.12,.10,K,.02)
g=[k(p,.41,.20) for p in(T,R,Q,B)];t=[k(p,.17,.52) for p in(T,R,Q,B)]
gem=mesh(g+t,[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]+[(4,5,6,7)],JW)
for i,f in enumerate(gem.data.polygons):f.material_index=i
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.30,.27,.24,1)
def area(p,t,e,s,c):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=c;o=bpy.data.objects.new('a',l);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
area((-2.4,2.2,4),(.8,-1.4,0),270,2.2,(1,.96,.88));area((4,-1,2.4),(.8,-1.4,0),240,1.2,(1,.60,.30));area((-1.5,-5,2.2),(.8,-1.4,0),160,1.6,(.55,.65,1.))
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=3.36;o=bpy.data.objects.new('c',c);o.location=(1.44,-1.44,8);S.collection.objects.link(o);S.camera=o
r=S.render;r.engine='CYCLES';S.cycles.samples=48;S.cycles.use_denoising=False;r.resolution_x=r.resolution_y=256;r.film_transparent=True;r.image_settings.color_mode='RGBA';S.view_settings.view_transform='Standard';r.filepath='/tmp/cur/c2.png' if hot else '/tmp/cur/c1.png';bpy.ops.render.render(write_still=True)
