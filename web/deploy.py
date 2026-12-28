"""Gộp bản game hiện tại sang kho pentara để đưa lên Vercel.  python3 deploy.py
Mã game được rút gọn, mã hoá thành public/g/<mã>.bin, chỉ mở được bằng khoá lấy từ /api/k; mô hình, đạo cụ, âm thanh đóng gói .bin."""
import os,re,shutil,hashlib,filecmp,gzip,subprocess,json,base64
G='/home/claude/game3/';R='/home/claude/pentara/';P=R+'public/';H='/home/claude/forge/hero/';C='/home/claude/web/cache/';os.makedirs(C,exist_ok=True)
h=hashlib.sha1();n=0
def sync(src,dst):
    global n
    os.makedirs(dst,exist_ok=True);S=sorted(f for f in os.listdir(src) if os.path.isfile(src+f))
    for f in S:
        b=open(src+f,'rb').read();h.update(f.encode()+hashlib.sha1(b).digest())
        if not os.path.exists(dst+f) or not filecmp.cmp(src+f,dst+f,False):shutil.copyfile(src+f,dst+f);n+=1
    for f in os.listdir(dst):
        if f not in S:os.remove(dst+f);n+=1
def xor(b):
    n=len(b);s=(0x9E3779B9^(n*0x5bd1e995&0xffffffff))or 1;m=0xffffffff;K=bytearray()
    for _ in range((n+3)//4):s^=s<<13&m;s^=s>>17;s^=s<<5&m;K+=s.to_bytes(4,'little')
    return (int.from_bytes(b,'little')^int.from_bytes(K[:n],'little')).to_bytes(n,'little')
def pack(src,dst):
    global n
    os.makedirs(dst,exist_ok=True);keep=set()
    for f in sorted(os.listdir(src)):
        if not f.endswith('.json'):continue
        b=open(src+f,'rb').read();q=hashlib.sha1(b).hexdigest();h.update(f.encode()+q.encode());o=f[:-5]+'.bin';keep.add(o);c=C+q+'.bin'
        if not os.path.exists(c):
            old=open(dst+o,'rb').read() if os.path.exists(dst+o) else b''
            try:same=old and gzip.decompress(xor(old))==b
            except Exception:same=False
            open(c,'wb').write(old if same else xor(gzip.compress(b,9,mtime=0)))
        if not os.path.exists(dst+o) or not filecmp.cmp(c,dst+o,False):shutil.copyfile(c,dst+o);n+=1
    for f in os.listdir(dst):
        if f not in keep:os.remove(dst+f);n+=1
sync(G+'art/',P+'art/')
for d,s in(('hero/',H),('kit/',G+'kit/'),('snd/',G+'snd/')):pack(s,P+d)
v=h.hexdigest()[:8];x=open(G+'index.html',encoding='utf8').read()
i=x.index('<script type="module">');j=x.index('</script>',i);js=x[i+22:j]
def fv(p):
    """Phiên bản theo nội dung từng tệp: tệp không đổi thì máy người chơi khỏi tải lại."""
    d,b=p.rsplit('/',1)
    if '${' not in p and os.path.exists(P+p):return hashlib.sha1(open(P+p,'rb').read()).hexdigest()[:8]
    z=b.split('${')[0];q=hashlib.sha1()
    for f in sorted(os.listdir(P+d)):
        if f.startswith(z) and not (d=='art' and not z and re.match('ui-|bg-|fx-',f)):q.update(f.encode()+hashlib.sha1(open(P+d+'/'+f,'rb').read()).digest())
    return q.hexdigest()[:8]
FVM={}
def fvm(d,ext):
    if d not in FVM:FVM[d]={f[:-len(ext)]:hashlib.sha1(open(P+d+'/'+f,'rb').read()).hexdigest()[:6] for f in sorted(os.listdir(P+d)) if f.endswith(ext) and (d!='art' or re.search(r'-[spbt]\.webp$',f))}
    return FVM[d]
def each(t):
    # mẫu có biến: mỗi tệp một phiên bản riêng, thêm tướng mới không bắt tải lại tướng cũ
    U=set()
    def a(m):U.add('art');return 'art/${%s}-${%s}.webp?v=${FV.art[(%s)+"-"+(%s)]||0}`'%(m[1],m[2],m[1],m[2])
    def b(m):U.add('art');return 'art/${%s}-%s.webp?v=${FV.art[(%s)+"-%s"]||0}'%(m[1],m[2],m[1],m[2])
    def c(m):U.add(m[1]);return '%s/${%s}.bin?v=${FV.%s[%s]||0}`'%(m[1],m[2],m[1],m[2])
    t=re.sub(r"art/\$\{([^{}`]+)\}-\$\{([^{}`]+)\}\.webp(?=\"[^`]*`)",lambda m:a(m)[:-1],t)
    t=re.sub(r"art/\$\{([^{}`]+)\}-\$\{([^{}`]+)\}\.webp`",a,t)
    t=re.sub(r'art/\$\{([^{}`]+)\}-([spbt])\.webp',b,t);t=re.sub(r'(hero|kit|snd)/\$\{([^{}`]+)\}\.json`',c,t)
    return 'const FV='+json.dumps({d:fvm(d,'.webp' if d=='art' else '.bin') for d in sorted(U)},separators=(',',':'))+';\n'+t
def ver(t):
    t=t.replace("art/${id}-${z?'p':p}.webp`","art/${id}-${z?'p':p}.webp?v="+fv('art/${')+"`").replace("art/${id}-${z?'p':p}.webp\"","art/${id}-${z?'p':p}.webp?v="+fv('art/${')+"\"")
    t,k1=re.subn(r'((?:art)/[^\'"`)\s<>]*?\.webp)(?=[\'"`)])',lambda m:m[1]+'?v='+fv(m[1]),t);t,k2=re.subn(r'((?:hero|kit|snd)/[^\'"`)\s<>]*?)\.json(?=[\'"`)])',lambda m:m[1]+'.bin?v='+fv(m[1]+'.bin'),t);return t,k1+k2
js=each(js);print('phiên bản riêng:',{d:len(q) for d,q in FVM.items()},js.count('FV.art['),js.count('FV.hero['));js,k=ver(js);open('/tmp/w_in.mjs','w').write(js)
ES='/tmp/t/node_modules/@esbuild/win32-%s/esbuild.exe'%('arm64' if 'ARM64' in os.environ.get('PROCESSOR_ARCHITECTURE','') else 'x64') if os.name=='nt' else '/tmp/t/node_modules/.bin/esbuild'
subprocess.run([ES,'/tmp/w_in.mjs','--minify','--format=esm','--target=es2022','--charset=utf8','--legal-comments=none','--outfile=/tmp/w_out.mjs','--log-level=error','--allow-overwrite'],check=True)
r=subprocess.run(['node','/home/claude/web/enc.mjs','/tmp/w_out.mjs',P+'g/',R+'lib/keys.js'],check=True,capture_output=True,text=True).stdout.strip();gid=r.split()[0]
LD='''<script type="module">
const g="%s",Z=ms=>new Promise(r=>setTimeout(r,ms));let u;for(let t=0;;t++)try{const[k,b]=await Promise.all([fetch("/api/k?h="+g,{method:"POST"}).then(r=>r.ok?r.json():Promise.reject(r.status)),fetch("/g/"+g+".bin").then(r=>r.ok?r.arrayBuffer():Promise.reject(r.status))]),B=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)),K=await crypto.subtle.importKey("raw",B(k.k),"AES-GCM",!1,["decrypt"]),d=await crypto.subtle.decrypt({name:"AES-GCM",iv:B(k.i)},K,b);u=URL.createObjectURL(await new Response(new Blob([d]).stream().pipeThrough(new DecompressionStream("gzip")),{headers:{"content-type":"text/javascript"}}).blob());break}catch(e){if(t>2){bootFail("Không tải được trò chơi"+(typeof e=="number"?" (mã "+e+")":"")+". Kiểm tra mạng rồi tải lại trang.");break}await Z(900*(t+1))}
if(u)try{await import(u)}catch(e){console.error(e);bootFail(/webgl|context/i.test(e.message)?"Trình duyệt chưa bật tăng tốc đồ họa WebGL. Bật tăng tốc phần cứng trong cài đặt trình duyệt rồi tải lại trang.":"Trò chơi không khởi động được: "+e.message)}finally{URL.revokeObjectURL(u)}
</script>'''%gid
x=x[:i]+LD+x[j+9:]
x,k3=ver(x);k+=k3
x=re.sub(r'<meta name="claude:search"[^>]*>\n','',x);x=re.sub(r'/\*[^*]*\*/\n?','',x)
D='Đấu tay đôi 3D góc nhìn thứ nhất. Mở rương, ghép đủ năm ấn để triệu hồi tướng, đi khám phá chín vùng đất rồi bước vào đấu trường.'
U='https://pentara-arena.vercel.app'
x=x.replace('<meta name="theme-color"',f'''<meta name="description" content="{D}">
<link rel="canonical" href="{U}/">
<link rel="icon" href="/favicon.png?v=4" type="image/png" sizes="96x96"><link rel="shortcut icon" href="/favicon.ico?v=4">
<link rel="manifest" href="/manifest.webmanifest">
<meta property="og:type" content="website"><meta property="og:title" content="Pentara: Arena of Five Seals"><meta property="og:description" content="{D}"><meta property="og:url" content="{U}/"><meta property="og:image" content="{U}/og.jpg?v={v}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color"''',1)
assert x.count('<script type="importmap">')==1;x=x.replace('<script type="importmap">','<script>window.PENTARA_NET=1;window.PV="'+v+gid[:6]+'";if("serviceWorker"in navigator)navigator.serviceWorker.register("/sw.js").catch(()=>{})</script>\n<script type="importmap">',1)
a=x.index('<script type="importmap">');b=x.index('</script>',a)+9;im=x[a:b];x=x[:a]+x[b:];TJ='https://cdn.jsdelivr.net/npm/three@0.170.0/'
FX=fv('art/fx-${n}.webp');AD=['postprocessing/EffectComposer','postprocessing/RenderPass','postprocessing/UnrealBloomPass','postprocessing/OutputPass','postprocessing/ShaderPass','postprocessing/Pass','postprocessing/MaskPass','shaders/CopyShader','shaders/LuminosityHighPassShader','shaders/OutputShader','utils/SkeletonUtils','utils/BufferGeometryUtils','loaders/GLTFLoader','libs/meshopt_decoder.module','geometries/RoundedBoxGeometry']
PL=im+f'<link rel="preload" as="fetch" crossorigin href="/g/{gid}.bin"><link rel="modulepreload" href="{TJ}build/three.module.min.js">'+''.join(f'<link rel="modulepreload" href="{TJ}examples/jsm/{q}.js">' for q in AD)+''.join(f'<link rel="preload" as="image" href="art/{q}?v={FX}">' for q in sorted(os.listdir(P+'art')) if q.startswith('fx-'))
c=re.search(r'<meta charset[^>]*>',x,re.I).end();x=x[:c]+'\n'+PL+x[c:]
open(P+'ver.json','w').write(json.dumps({'v':v+gid[:6]}));os.makedirs(P+'app',exist_ok=True);E='/home/claude/win/Pentara.exe'
if os.path.exists(E) and (not os.path.exists(P+'app/Pentara.exe') or not filecmp.cmp(E,P+'app/Pentara.exe',False)):shutil.copyfile(E,P+'app/Pentara.exe')
open(P+'index.html','w',encoding='utf8').write(x);print('đường dẫn gắn phiên bản:',k,'· phiên bản',v,'· tệp đổi:',n,'· trang',len(x)//1024,'KB · mã',r)
