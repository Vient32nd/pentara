import json,struct,glob
def rd(p):
    b=open(p,'rb').read();l=struct.unpack('<I',b[12:16])[0];return json.loads(b[20:20+l]),b[28+l:]
if __name__=='__main__':
    for p in ['/home/claude/dl/anim/ual/UAL1_Standard.glb','/home/claude/dl/anim/ual/UAL2_Standard.glb','/home/claude/dl/anim/kay/addons/kaykit_character_pack_adventures/Characters/gltf/Knight.glb']:
        j,b=rd(p);A=j['accessors'];print('\n##',p.split('/')[-1],len(j['animations']),j.get('extensionsUsed'));print(' '.join(f"{a['name']}:{max(A[s['input']]['max'][0] for s in a['samplers']):.2f}" for a in j['animations']));print([n.get('name') for n in j['nodes']][:70])
