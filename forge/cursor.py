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
# mũi ở (0,0), thân xuôi xuống phải
A=[(0,0),(0,-2.62),(.60,-2.10),(1.02,-3.02),(1.62,-2.74),(1.20,-1.86),(1.98,-1.80)]
ce=(.72,-1.52);sc=lambda P,k:[(ce[0]+(x-ce[0])*k,ce[1]+(y-ce[1])*k) for x,y in P]
plate(A,0,.30,K,.09)
# khung vàng bao quanh, lòng đen để máy móc nổi lên
plate(A,.16,.12,G,.035,([(.17,-.42),(.17,-2.22),(.66,-1.80),(1.08,-2.72),(1.32,-2.61),(.92,-1.70),(1.50,-1.66)],))
plate([(.06,-.16),(.34,-.50),(.34,-.86),(.17,-1.02),(.06,-1.02)],.30,.10,G,.03);plate([(.16,-.18),(.98,-.98),(.66,-1.00),(.42,-.80),(.42,-.48)],.30,.10,G2,.03)
for y in(-1.18,-1.38,-1.58,-1.78):plate([(.05,y),(.05,y-.12),(.26,y-.12),(.30,y)],.28,.09,G,.015)
plate(ci(.62,-1.36,.43),.22,.08,K,.02);gear(.62,-1.36,.41,9,.34,.12,G);gear(.62,-1.36,.24,8,.46,.10,K,.55);ball(.62,-1.36,.46,.125,L)
plate([(.80,-1.92),(1.16,-1.80),(1.52,-2.62),(1.16,-2.80)],.20,.06,K,.0)
for t in range(5):u=t*.175;plate([(.80+.36*u,-1.90-.86*u),(1.14+.38*u,-1.77-.86*u),(1.17+.38*u,-1.85-.86*u),(.83+.36*u,-1.98-.86*u)],.30,.08,G if t%2 else G2,.018)
plate(ci(1.36,-1.70,.20),.26,.08,K,.02);gear(1.36,-1.70,.20,7,.36,.09,G);ball(1.36,-1.70,.42,.07,L)
for x,y in((.12,-2.34),(1.10,-2.82),(1.42,-2.68),(1.80,-1.76)):ball(x,y,.26,.055,G)
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.30,.27,.24,1)
def area(p,t,e,s,c):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=c;o=bpy.data.objects.new('a',l);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
area((-2.4,2.2,4),(.8,-1.4,0),420,2.2,(1,.96,.88));area((4,-1,2.4),(.8,-1.4,0),240,1.2,(1,.60,.30));area((-1.5,-5,2.2),(.8,-1.4,0),160,1.6,(.55,.65,1.))
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=3.36;o=bpy.data.objects.new('c',c);o.location=(1.44,-1.44,8);S.collection.objects.link(o);S.camera=o
r=S.render;r.engine='CYCLES';S.cycles.samples=48;S.cycles.use_denoising=False;r.resolution_x=r.resolution_y=256;r.film_transparent=True;r.image_settings.color_mode='RGBA';S.view_settings.view_transform='Standard';r.filepath='/tmp/cur/c2.png' if hot else '/tmp/cur/c1.png';bpy.ops.render.render(write_still=True)
