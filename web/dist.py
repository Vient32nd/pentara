"""Bản artifact: rút gọn mã, giữ dữ liệu .json.  python3 dist.py"""
import subprocess,re,os
G='/home/claude/game3/';x=open(G+'index.html',encoding='utf8').read();i=x.index('<script type="module">');j=x.index('</script>',i);open('/tmp/d_in.mjs','w').write(x[i+22:j])
subprocess.run(['/tmp/t/node_modules/.bin/esbuild','/tmp/d_in.mjs','--minify','--format=esm','--target=es2022','--charset=utf8','--legal-comments=none','--outfile=/tmp/d_out.mjs','--log-level=error','--allow-overwrite'],check=True)
o=open('/tmp/d_out.mjs').read().replace('</script','<\\/script');o,n12=re.subn(r'"lumen paradox [a-z ]*"','"lumen paradox alaric"',o);print('ON12',n12);os.makedirs(G+'dist',exist_ok=True);h=re.sub(r'/\*[^*]*\*/\n?','',x[:i]);
# artifact chỉ chứa tối đa 512 tệp: gom đạo cụ chỉ thuộc một đấu trường vào một gói
import json,collections
M=json.load(open('/home/claude/web/mapprops.json'));C=collections.Counter(p for _,L in M for p in L);PK=collections.defaultdict(list)
for m,L in M:
    for p in L:
        if C[p]==1:PK['p-'+m].append(p)
os.makedirs(G+'dist/kit',exist_ok=True);K={}
for k,L in PK.items():
    b=json.dumps({p:json.load(open(G+'kit/'+p+'.json')) for p in L},separators=(',',':'));q=G+'dist/kit/'+k+'.json'
    if not os.path.exists(q) or open(q).read()!=b:open(q,'w').write(b)
    for p in L:K[p]=k
h,nb=re.subn(r'const B=\[(\[[^\]]*\]),.*?\]\]',r'const B=[\1]',h,count=1);print('banner',nb);h=re.sub(r'art/ui-ban[zlf](-m)?\.webp',r'art/ui-banner\1.webp',h)
h=h.replace('<script type="importmap">','<script>window.KPK='+json.dumps(K,separators=(',',':'))+'</script>\n<script type="importmap">',1);assert 'KPK' in h
open(G+'dist/index.html','w').write(h+'<script type="module">\n'+o+x[j:]);print(len(h+o)//1024,'KB')

# mô hình tướng: nén gzip rồi ghi base64 trong JSON để cả bản artifact nằm gọn dưới 256 MB
import gzip,base64
H='/home/claude/forge/hero/';os.makedirs(G+'dist/hero',exist_ok=True)
for f in sorted(os.listdir(H)):
    if not f.endswith('.json'):continue
    q=G+'dist/hero/'+f
    if os.path.exists(q) and os.path.getmtime(q)>=os.path.getmtime(H+f):continue
    open(q,'w').write('{"z":"'+base64.b64encode(gzip.compress(open(H+f,'rb').read(),9,mtime=0)).decode()+'"}')
