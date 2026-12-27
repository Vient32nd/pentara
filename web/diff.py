import json,hashlib,os,sys
# diff.py <list_files json> : liệt kê tệp cần cập nhật lên artifact
q=json.load(open(sys.argv[1]));t=q[0]['text'] if isinstance(q,list) else q;d=json.loads(t);L={f['path']:f.get('sha256') for f in d['files']};G='/home/claude/game3/';H='/home/claude/forge/hero/';loc={}
import re
src=open(G+'index.html').read();ids=set(re.findall(r"push\(\{id:'([a-z]+)'",src))|set(re.findall(r"\{id:'([a-z]+)',n:'",src))
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
loc['index.html']=G+'dist/index.html'
for r in('art','snd','kit'):
    for f in os.listdir(G+r):
        if os.path.isfile(G+r+'/'+f):loc[r+'/'+f]=G+r+'/'+f
for f in os.listdir(H):
    if f.endswith('.json'):loc['hero/'+f]=H+f
ch=[k for k,p in sorted(loc.items()) if L.get(k)!=sha(p) and not(k.startswith('hero/') and k[5:-5] not in ids and k not in L)]
miss=[k for k in L if k not in loc]
print('version',d.get('version'),'server',len(L),'thay đổi',len(ch),'chỉ có trên máy chủ',miss[:12])
new=[k for k in ch if k not in L]
print('mới',len(new),' '.join(new[:80]));print('sửa',len(ch)-len(new),' '.join(k for k in ch if k in L))
json.dump([{'as':k,'path':loc[k]} for k in ch],open('/tmp/pub.json','w'));print(sum(os.path.getsize(loc[k]) for k in ch)/1e6,'MB')
