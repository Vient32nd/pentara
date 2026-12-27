"""Hình nhân gốc: lấy mặt + thân từ mẫu VRoid CC0, nắn lại tỉ lệ anh hùng, đưa về hệ toạ độ game (x trái, y lên, z trước)."""
import bpy,numpy as np,math,pickle,os
JN=['hips','spine','chest','neck','head','shL','shR','elL','elR','haL','haR','thL','thR','knL','knR','foL','foR','slL','slR','hq','tHL','tHR','kHL','kHR','fHL','fHR']
AA=.62
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def g2(v):  # blender -> game
    v=np.asarray(v,float);return np.stack([-v[...,0],v[...,2],v[...,1]],-1)
def b2(v):  # game -> blender
    v=np.asarray(v,float);return np.stack([-v[...,0],v[...,2],v[...,1]],-1)
def rotz(a):
    c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def roty(a):
    c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rotx(a):
    c,s=math.cos(a),math.sin(a);return np.array([[1.,0,0],[0,c,-s],[0,s,c]])
def raw(name):
    p=f'/home/claude/forge/cache_{name}.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    reset();bpy.ops.import_scene.gltf(filepath=f'/home/claude/forge/src/{name}.glb')
    arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];mw=np.array(arm.matrix_world)
    B={}
    for b in arm.data.bones:
        h=arm.matrix_world@b.head_local;B[b.name]=dict(h=g2(np.array(h)),p=b.parent.name if b.parent else None)
    out=dict(bones=B,mesh={})
    for o in bpy.data.objects:
        if o.type!='MESH' or o.name.startswith('Ico'):continue
        me=o.data;n=len(me.vertices);co=np.empty(n*3);me.vertices.foreach_get('co',co);M=np.array(o.matrix_world);co=co.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        me.calc_loop_triangles();T=np.array([t.loops[:] for t in me.loop_triangles]);mi=np.array([t.material_index for t in me.loop_triangles])
        lv=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',lv);uv=np.empty(len(me.loops)*2);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
        vg=[g.name for g in o.vertex_groups];W=[[(vg[g.group],g.weight) for g in v.groups] for v in me.vertices]
        sk={}
        if me.shape_keys:
            for k in me.shape_keys.key_blocks:
                a=np.empty(n*3);k.data.foreach_get('co',a);d=(a.reshape(-1,3)@M[:3,:3].T+M[:3,3])-co
                if abs(d).max()>1e-6:sk[k.name]=g2(d)
        out['mesh'][o.name.split('.')[0]]=dict(v=g2(co),t=lv[T],tuv=uv[T],mi=mi,mats=[s.material.name for s in o.material_slots],W=W,sk=sk)
    pickle.dump(out,open(p,'wb'));return out
