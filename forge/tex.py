import json,struct,sys,os
n=sys.argv[1];out='/home/claude/forge/tex_'+n;os.makedirs(out,exist_ok=True)
b=open(f'/home/claude/forge/src/{n}.glb','rb').read();L=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+L]);bin_=b[20+L+8:]
for i,im in enumerate(j['images']):
    v=j['bufferViews'][im['bufferView']];o=v.get('byteOffset',0);d=bin_[o:o+v['byteLength']]
    open(f"{out}/{i:02d}_{im.get('name','x')}.{im['mimeType'].split('/')[1]}",'wb').write(d)
for i,m in enumerate(j['materials']):
    t=m.get('pbrMetallicRoughness',{}).get('baseColorTexture',{}).get('index');print(i,m['name'],'tex',t,j['textures'][t]['source'] if t is not None else None,m.get('alphaMode'),m.get('doubleSided'))
