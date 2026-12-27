#!/usr/bin/env python3
"""Công cụ dựng PENTARA, chạy được trên Windows, macOS, Linux ở bất kỳ thư mục nào.
  python pt.py setup          cài thư viện, kéo nhánh main vào pentara/
  python pt.py build          ghép giao diện và mã game
  python pt.py check          kiểm lỗi (không in lỗi nào là đạt)
  python pt.py serve [cổng]   chạy thử tại http://localhost:4188
  python pt.py pack           đóng gói vào pentara/public, chưa push
  python pt.py push "nội dung"   đóng gói rồi push nhánh main
  python pt.py deploy         đưa main lên Vercel, đợi web nhận bản mới
Dựng tướng 3D (Python 3.13, xem TUONG.md):
  python pt.py setup3d              cài Blender dạng thư viện và công cụ ảnh
  python pt.py hero-gen q18         chạy forge/heroes/q18.py, sinh ra <id>.py
  python pt.py hero-view <id> [bust,wide,back,side,head] [mẫu] [rộng]   ảnh xem thử ở tmp/<id>.png
  python pt.py hero-export <id>     xuất forge/hero/<id>.json và chép vào nơi game đọc
  python pt.py skills <id> [giây tuyệt kỹ, ví dụ 1,2.2,3.7]   chụp từng chiêu vào tmp/skills-<id>.jpg
  python pt.py card <id>            chụp thẻ và 5 mảnh ghép, xem ở tmp/card-<id>.jpg
  python pt.py bg <id>              vẽ nền thẻ trong cards/bgx.py, xem ở tmp/bg_<id>.jpg
  python pt.py icons <id>           vẽ dải biểu tượng chiêu, xem ở tmp/icons-<id>.png
"""
import os,sys,re,subprocess,json,time,builtins,shutil
if not sys.flags.utf8_mode:sys.exit(subprocess.run([sys.executable,'-X','utf8',*sys.argv]).returncode)
ROOT=os.path.dirname(os.path.abspath(__file__)).replace('\\','/');T=ROOT+'/t';WIN=os.name=='nt'
TMP=ROOT+'/tmp';os.makedirs(TMP,exist_ok=True)
def fix(s):
    # đổi một lượt duy nhất, để thư mục dự án nằm đâu cũng đúng
    s=re.sub(r"/home/claude|(?<![\w/])/tmp/(t/|w_)?",lambda m:ROOT if m[0][1]=='h' else {'t/':T+'/','w_':T+'/w_',None:TMP+'/'}[m[1]],s)
    return re.sub(r"(libdrape|/k)\.so'",r"\1.dll'",s) if WIN else s
def run(*a,**k):
    if WIN and a[0] in('npm','npx','vercel'):a=(shutil.which(a[0]+'.cmd') or a[0]+'.cmd',)+a[1:]
    return subprocess.run(list(a),check=k.pop('check',True),**k)
_o=builtins.open
def uopen(f,mode='r',*a,**k):
    if 'b' not in mode:k.setdefault('encoding','utf-8');k.setdefault('newline','\n' if any(c in mode for c in'wax') else None)
    return _o(f,mode,*a,**k)
def py(p):
    """chạy một script Python của dự án với đường dẫn đổi về thư mục này"""
    os.chdir(os.path.dirname(ROOT+'/'+p));s=fix(uopen(ROOT+'/'+p).read());exec(compile(s,p,'exec'),{'__name__':'__main__','__file__':ROOT+'/'+p,'open':uopen})
def mjs(p,*a):
    s=fix(uopen(ROOT+'/'+p).read());q=T+'/_'+os.path.basename(p);uopen(q,'w').write(s);run('node',q,*a)
def hook():
    # mọi module Python của dự án được đổi đường dẫn khi nạp; tệp chữ luôn là UTF-8
    import importlib.machinery as M,concurrent.futures as F
    class L(M.SourceFileLoader):
        def get_code(s,name):return compile(fix(s.get_data(s.path).decode('utf-8')),s.path,'exec')
    f=M.FileFinder.path_hook((L,['.py']))
    def h(p):
        if not os.path.abspath(p).replace('\\','/').startswith((ROOT+'/forge',ROOT+'/cards',ROOT+'/ui')):raise ImportError
        return f(p)
    sys.path_hooks.insert(0,h);sys.path_importer_cache.clear();builtins.open=uopen
    F.ProcessPoolExecutor=lambda n=1,**k:F.ThreadPoolExecutor(1)
    if WIN:
        try:import cairo;sys.modules.setdefault('cairocffi',cairo)
        except ImportError:pass
def tool(p,*a,cwd=None):
    """chạy script của khâu dựng hình trong tiến trình riêng"""
    run(sys.executable,'-X','utf8',ROOT+'/pt.py','_py',p,cwd or os.path.dirname(p),*a)
def node_tool(p,*a,cwd):
    r=uopen(ROOT+'/t/run3.mjs').read();c=os.environ.get('PT_CHROME') or next((x for x in (['C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',os.environ.get('LOCALAPPDATA','').replace('\\','/')+'/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','C:/Program Files/Microsoft/Edge/Application/msedge.exe'] if WIN else ['/usr/bin/google-chrome','/usr/bin/chromium','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']) if os.path.exists(x)),None)
    if not c:sys.exit('không thấy Chrome hay Edge, đặt biến PT_CHROME')
    r=r.replace('/usr/bin/google-chrome',c);old="const f='/home/claude/game3/'+q[1]";assert old in r;r=r.replace(old,"const f=(q[1].startsWith('hero/')?'/home/claude/forge/':'/home/claude/game3/')+q[1]")
    if WIN and not os.environ.get('PT_SOFT'):r=r.replace("'--use-angle=swiftshader','--enable-unsafe-swiftshader'","'--use-angle=d3d11'")
    def imp(s):s=fix(s.replace('/tmp/t/run3.mjs','/tmp/t/_run3.mjs').replace("'./run3.mjs'","'/tmp/t/_run3.mjs'"));return re.sub(r"(from |import\()'((?:[A-Za-z]:)?/[^']*)'",lambda m:m[1]+"'"+('file:///' if WIN else 'file://')+m[2].replace(' ','%20')+"'",s)
    uopen(T+'/_run3.mjs','w').write(fix(r));d,b=os.path.split(p);q=f'{ROOT}/{d}/_{b}';uopen(q,'w').write(imp(uopen(ROOT+'/'+p).read()));run('node',q,*a,cwd=ROOT+'/'+cwd)
def sheet(files,out,n=4,h=480):
    import cv2,numpy as np
    I=[cv2.imdecode(np.fromfile(f,np.uint8),1) for f in files if os.path.exists(f)];I=[cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h),interpolation=cv2.INTER_AREA) for i in I];w=max(i.shape[1] for i in I);I=[np.pad(i,((0,4),(0,w-i.shape[1]+4),(0,0))) for i in I];I+=[np.zeros_like(I[0])]*(-len(I)%n)
    cv2.imencode('.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,88])[1].tofile(out);print('xem',out)
def setup3d():
    if sys.version_info[:2]!=(3,13):sys.exit('khâu dựng 3D cần đúng Python 3.13 (winget install Python.Python.3.13), rồi chạy: py -3.13 pt.py setup3d')
    run(sys.executable,'-m','pip','install','bpy==5.3.1','numpy','opencv-python-headless','scipy','pillow','fonttools','brotli','pycairo' if WIN else 'cairocffi')
def hero_gen(q):tool('forge/heroes/'+q+'.py')
def hero_view(i,v='bust,wide',spp='10',w='420'):os.environ['POSE']='1';os.makedirs(f'{ROOT}/forge/out/{i}',exist_ok=True);tool('forge/run.py',i,v,spp,w);print('xem',f'{TMP}/{i}.png')
def hero_export(i):
    os.makedirs(f'{ROOT}/forge/out/{i}',exist_ok=True);tool('forge/exp.py',i);node_tool('forge/pack.mjs',i,cwd='forge')
    d=ROOT+'/game3/hero'
    if os.path.isdir(d) and os.path.realpath(d)!=os.path.realpath(ROOT+'/forge/hero'):shutil.copy(f'{ROOT}/forge/hero/{i}.json',d)
def skills(i,us='1,2.2,3.7'):
    for f in os.listdir(TMP):
        if re.match(r'z\d+\.jpg$',f):os.remove(TMP+'/'+f)
    node_tool('t/tst.mjs',i,us,cwd='t');sheet(sorted(TMP+'/'+f for f in os.listdir(TMP) if re.match(r'z\d+\.jpg$',f)),f'{TMP}/skills-{i}.jpg',3,320)
def card(i,w='900'):
    node_tool('cards/cap.mjs',i,w,'6','b01234',cwd='cards');tool('cards/splash.py',i);tool('cards/strip.py',i)
    for k in 'sb':shutil.copy(f'{ROOT}/cards/sp/{i}-{k}.webp',ROOT+'/game3/art/')
    shutil.rmtree(f'{ROOT}/cards/raw/{i}',ignore_errors=True);sheet([f'{ROOT}/game3/art/{i}-{k}.webp' for k in 'sbp'],f'{TMP}/card-{i}.jpg',3,780)
def icons(i):
    if not os.path.exists(f'{TMP}/{i}_bust.png'):hero_view(i,'bust','10','420')
    tool('ui/strips.py',i);sheet([f'{ROOT}/game3/art/sk-{i}.webp'],f'{TMP}/icons-{i}.png',1,192)
def bg(i):
    if not os.path.exists(f'{TMP}/{i}_wide.png'):hero_view(i,'wide','10','420')
    tool('cards/bgx.py',i);print('xem',f'{TMP}/bg_{i}.jpg')
def build():
    s=uopen(ROOT+'/game3/build.sh').read();L=re.search(r'cat (00_head\.html .*?) > \.\./index\.html',s)[1].split()
    ids=sorted(f[:-7] for f in os.listdir(ROOT+'/game3/art') if f.endswith('-s.webp'));lq=ROOT+'/game3/src/06_lq.js'
    if not os.path.exists(lq) or json.dumps(' '.join(ids)) not in uopen(lq).read():py('ui/lq.py')
    py('forge/glass/restyle.py');b=b''.join(_o(f'{ROOT}/game3/src/{f}','rb').read() for f in L);_o(ROOT+'/game3/index.html','wb').write(b)
    x=b.decode();i=x.index('<script type="module">');uopen(T+'/bundle.mjs','w').write(x[i+22:x.index('</script>',i)].lstrip('\n'));print('build xong:',len(L),'tệp,',len(ids),'tướng')
def check():
    r=run('node',T+'/node_modules/eslint/bin/eslint.js','bundle.mjs',cwd=T,capture_output=True,text=True,check=False);E=[l for l in (r.stdout+r.stderr).splitlines() if re.search('no-undef|parsing|cannot find|Error:',l,re.I)]
    print('\n'.join(E) or 'không có lỗi');
    if E:sys.exit(1)
def pack():mjs('web/heroes.mjs');os.makedirs(ROOT+'/web/cache',exist_ok=True);uopen(T+'/_enc.mjs','w').write(fix(uopen(ROOT+'/web/enc.mjs').read()));py('web/deploy.py')
def ver():return json.load(uopen(ROOT+'/pentara/public/ver.json'))['v']
def push(m):
    g=lambda *a,**k:run('git','-C',ROOT+'/pentara',*a,**k);g('pull','--ff-only','origin','main');build();check();pack();g('add','-A')
    if g('diff','--cached','--quiet',check=False).returncode==0:print('không có gì thay đổi');return
    g('-c','user.name=Vient32nd','-c','user.email=104432156+Vient32nd@users.noreply.github.com','commit','-qm',m);g('push','origin','main');print('đã push, bản',ver())
def deploy():
    import urllib.request
    j=T+'/_dep.json';uopen(j,'w').write(json.dumps({'name':'pentara','project':'prj_nLyO9iOeSkUSsfIQlRVRsatAfLxP','target':'production','gitSource':{'type':'github','repoId':1511174559,'ref':'main'}}))
    r=run('npx','-y','vercel','api','/v13/deployments?teamId=team_6KB5K4BjHwqIv83mxXTNnRsz&skipAutoDetectionConfirmation=1','-X','POST','--input',j,capture_output=True,text=True,check=False)
    if r.returncode:print(r.stderr[-900:] or r.stdout[-900:]);sys.exit(1)
    print('đang dựng bản',ver())
    for _ in range(24):
        time.sleep(10)
        try:
            v=json.load(urllib.request.urlopen(urllib.request.Request('https://pentara-arena.vercel.app/ver.json?t=%d'%time.time(),headers={'User-Agent':'pt'}),timeout=15))['v']
            if v==ver():print('web đã chạy bản mới',v);return
        except Exception as e:v=e
    print('chưa thấy bản mới sau 4 phút, web đang trả về:',v);sys.exit(1)
def setup():
    if not os.path.isdir(T+'/node_modules'):run('npm','install','--no-audit','--no-fund',cwd=T)
    try:import cv2,numpy
    except ImportError:run(sys.executable,'-m','pip','install','numpy','opencv-python-headless')
    if not os.path.isdir(ROOT+'/pentara'):run('git','clone','-c','core.autocrlf=false','https://github.com/Vient32nd/pentara.git',ROOT+'/pentara')
    if not os.path.isdir(ROOT+'/pentara/node_modules'):run('npm','install','--no-audit','--no-fund',cwd=ROOT+'/pentara')
    print('thiết lập xong')
if __name__=='__main__':
    c=sys.argv[1:] or[''];H={'hero-gen':hero_gen,'hero-view':hero_view,'hero-export':hero_export,'skills':skills,'card':card,'icons':icons,'bg':bg}
    if c[0]=='_py':
        hook();p,cwd=c[1:3];sys.argv=[p]+c[3:];sys.path[:0]=[os.path.dirname(ROOT+'/'+p),ROOT+'/forge/lib',ROOT+'/forge/heroes'];os.chdir(ROOT+'/'+cwd);exec(compile(fix(uopen(ROOT+'/'+p).read()),p,'exec'),sys.modules['__main__'].__dict__|{'__file__':ROOT+'/'+p,'__name__':'__main__'})
    elif c[0] in H:H[c[0]](*c[1:])
    elif c[0]=='serve':mjs('web/dev.mjs',c[1] if len(c)>1 else '4188')
    elif c[0]=='push':push(c[1] if len(c)>1 else 'Cập nhật')
    elif c[0] in('setup','setup3d','build','check','pack','deploy'):globals()[c[0]]()
    else:print(__doc__)
