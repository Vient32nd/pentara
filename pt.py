#!/usr/bin/env python3
"""Công cụ dựng PENTARA, chạy được trên Windows, macOS, Linux ở bất kỳ thư mục nào.
  python pt.py setup          cài thư viện, kéo nhánh main vào pentara/
  python pt.py build          ghép giao diện và mã game
  python pt.py check          kiểm lỗi (không in lỗi nào là đạt)
  python pt.py serve [cổng]   chạy thử tại http://localhost:4188
  python pt.py pack           đóng gói vào pentara/public, chưa push
  python pt.py push "nội dung"   đóng gói rồi push nhánh main
  python pt.py deploy         đưa main lên Vercel, đợi web nhận bản mới
"""
import os,sys,re,subprocess,json,time,builtins,shutil
if not sys.flags.utf8_mode:sys.exit(subprocess.run([sys.executable,'-X','utf8',*sys.argv]).returncode)
ROOT=os.path.dirname(os.path.abspath(__file__)).replace('\\','/');T=ROOT+'/t';WIN=os.name=='nt'
def fix(s):return s.replace('/home/claude',ROOT).replace('/tmp/t/',T+'/').replace('/tmp/w_',T+'/w_')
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
    c=sys.argv[1:] or['']
    if c[0]=='serve':mjs('web/dev.mjs',c[1] if len(c)>1 else '4188')
    elif c[0]=='push':push(c[1] if len(c)>1 else 'Cập nhật')
    elif c[0] in('setup','build','check','pack','deploy'):globals()[c[0]]()
    else:print(__doc__)
