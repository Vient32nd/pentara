from base import *
from mathutils import Vector,Matrix
import time
def srgb(h):
    if not isinstance(h,str):return tuple(h)[:3]
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(q*2 for q in h);c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return tuple(np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4))
IM={}
def img(p,cs='sRGB'):
    k=p+cs
    if k in IM:
        try:IM[k].name;return IM[k]
        except ReferenceError:pass
    i=bpy.data.images.load(p,check_existing=False);i.colorspace_settings.name=cs;IM[k]=i;return i
def new_mat(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];return m,n,b
def tex_mat(name,tex,rough=.5,spec=.4,alpha=False,nml=None,sss=0,aniso=0,mult=None,emit=0,nstr=1,coat=0,hsv=None,shadow=True):
    m,n,b=new_mat(name);t=n.nodes.new('ShaderNodeTexImage');t.image=img(tex);c=t.outputs['Color']
    if hsv:
        h=n.nodes.new('ShaderNodeHueSaturation');h.inputs['Hue'].default_value=hsv[0];h.inputs['Saturation'].default_value=hsv[1];h.inputs['Value'].default_value=hsv[2];n.links.new(c,h.inputs['Color']);c=h.outputs['Color']
    if mult:
        x=n.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;n.links.new(c,x.inputs[6]);x.inputs[7].default_value=(*srgb(mult),1);c=x.outputs[2]
    n.links.new(c,b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    if alpha:n.links.new(t.outputs['Alpha'],b.inputs['Alpha'])
    if nml:
        q=n.nodes.new('ShaderNodeTexImage');q.image=img(nml,'Non-Color');k=n.nodes.new('ShaderNodeNormalMap');k.inputs['Strength'].default_value=nstr;n.links.new(q.outputs['Color'],k.inputs['Color']);n.links.new(k.outputs['Normal'],b.inputs['Normal'])
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.012
    if aniso:b.inputs['Anisotropic'].default_value=aniso
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.05
    if emit:n.links.new(c,b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    return m
def obj(name,v,f,mats,mi=None,luv=None,cols=None,smooth=True,col=None):
    """v: game coords; f: (n,3|4) hoặc list; luv: uv theo góc (n,k,2); cols: dict tên->(nv,4)"""
    me=bpy.data.meshes.new(name);bv=b2(v)
    f=np.asarray(f) if not isinstance(f,list) else f
    if isinstance(f,np.ndarray):
        k=f.shape[1];nl=f.size;me.vertices.add(len(bv));me.vertices.foreach_set('co',bv.astype(np.float32).ravel());me.loops.add(nl);me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,nl,k,dtype=np.int32));
    else:
        me.from_pydata(bv.tolist(),[],[list(map(int,q)) for q in f])
    for m in mats:me.materials.append(m)
    if mi is not None:me.polygons.foreach_set('material_index',np.asarray(mi,np.int32))
    me.update(calc_edges=True)
    if luv is not None:
        u=me.uv_layers.new(name='UVMap');u.data.foreach_set('uv',np.asarray(luv,np.float32).ravel())
    for n,c in(cols or {}).items():
        a=me.color_attributes.new(n,'FLOAT_COLOR','POINT');a.data.foreach_set('color',np.asarray(c,np.float32).ravel())
    if smooth:me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    me.validate(clean_customdata=False);o=bpy.data.objects.new(name,me);(col or bpy.context.scene.collection).objects.link(o);return o
def setup(W=800,H=1000,spp=64,bg=(.05,.05,.07),view='Standard',look=None,film=False):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=spp;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03
    try:s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
    except Exception as e:print('denoise',e)
    s.cycles.max_bounces=6;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3;s.cycles.transmission_bounces=4;s.cycles.transparent_max_bounces=16;s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False
    s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=100;s.render.film_transparent=film;s.render.threads_mode='AUTO'
    s.view_settings.view_transform=view
    if look:s.view_settings.look=look
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*bg,1);w.node_tree.nodes['Background'].inputs[1].default_value=1;return s
def cam(pos,at,fov=30,dof=None):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(o);p=Vector(b2(pos));a=Vector(b2(at));o.location=p;o.rotation_euler=(a-p).to_track_quat('-Z','Y').to_euler();c.sensor_fit='VERTICAL';c.angle=math.radians(fov);bpy.context.scene.camera=o
    if dof:c.dof.use_dof=True;c.dof.focus_distance=(a-p).length;c.dof.aperture_fstop=dof
    return o
def area(pos,at,e,size=1,c='#ffffff',shape=None,sy=None):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=srgb(c)
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);bpy.context.scene.collection.objects.link(o);p=Vector(b2(pos));a=Vector(b2(at));o.location=p;o.rotation_euler=(a-p).to_track_quat('-Z','Y').to_euler();return o
def render(path):
    t=time.time();s=bpy.context.scene;s.render.filepath=path;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True);print('render',path,round(time.time()-t,1),'s')
