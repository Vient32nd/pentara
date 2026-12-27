import bpy,sys,numpy as np
from mathutils import Vector
for n in sys.argv[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=f'/home/claude/forge/src/{n}.glb')
    print('=====',n)
    for o in bpy.data.objects:
        if o.type=='MESH':
            me=o.data;co=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
            mi=np.empty(len(me.polygons),int);me.polygons.foreach_get('material_index',mi)
            if o.name.startswith('Hair') : 
                print(o.name,len(me.vertices),len(me.polygons),[s.material.name[-28:] for s in o.material_slots]);continue
            print(o.name,'v',len(me.vertices),'f',len(me.polygons),'shapekeys',len(me.shape_keys.key_blocks) if me.shape_keys else 0)
            for i,s in enumerate(o.material_slots):
                sel=[p for p in me.polygons if p.material_index==i]
                if not sel: continue
                vs=np.array(sorted({v for p in sel for v in p.vertices}));c=co[vs]
                print('   ',i,s.material.name[-30:],'faces',len(sel),'z',c[:,2].min().round(3),c[:,2].max().round(3),'x',c[:,0].min().round(3),c[:,0].max().round(3))
        elif o.type=='ARMATURE':
            bs=[b for b in o.data.bones if b.name.startswith('J_Bip')];print('ARM',len(o.data.bones),len(bs))
