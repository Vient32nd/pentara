import bpy,sys
for n in ['HairSample_Male','HairSample_Female']:
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'/home/claude/forge/src/{n}.glb')
    a=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
    print(n)
    for b in a.data.bones:
        if b.name.startswith('J_Bip') and not any(k in b.name for k in ['Middle','Ring','Little','Index','_R_']):
            h=a.matrix_world@b.head_local;print('  ',b.name,[round(-h.x,4),round(h.z,4),round(h.y,4)])
    print([b.name for b in a.data.bones if not b.name.startswith('J_Bip')][:14])
