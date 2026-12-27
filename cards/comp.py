import numpy as np,cv2,json,sys,ctypes,os,warnings
warnings.filterwarnings("ignore")
cv2.setNumThreads(2)
K=ctypes.CDLL('/home/claude/cards/k.so');FP=np.ctypeslib.ndpointer(np.float32,flags='C')
K.akf.argtypes=[FP,FP,FP,FP,ctypes.c_int,ctypes.c_int,ctypes.c_float];K.akf.restype=None
K.rays.argtypes=[FP,FP,ctypes.c_int,ctypes.c_int,ctypes.c_float,ctypes.c_float,ctypes.c_float,ctypes.c_int,ctypes.c_float];K.rays.restype=None
D='/home/claude/cards/raw/'
def L(h):
    if isinstance(h,(list,tuple)):return np.array(h,np.float32)
    v=np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255;return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4).astype(np.float32)
def aces(x):x=np.maximum(x,0);return np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)
enc=lambda x:np.where(x<=.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-8),1/2.4)-.055).astype(np.float32)
lum=lambda x:(x[...,0]*.2126+x[...,1]*.7152+x[...,2]*.0722)[...,None]
def gb(a,s):
    # mờ rộng làm ở cỡ nhỏ cho nhanh
    k=max(1,int(s//6));h,w=a.shape[:2]
    if k>1:
        b=cv2.resize(a,(max(8,w//k),max(8,h//k)),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(b,(0,0),s/k,borderType=cv2.BORDER_REPLICATE);return cv2.resize(b,(w,h),interpolation=cv2.INTER_CUBIC).reshape(a.shape)
    return cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REPLICATE).reshape(a.shape)
def bgload(m,k):
    p=D+f'BG{m}_{k}.bin';a=np.frombuffer(open(p,'rb').read(),np.float16).reshape(1120,840,4)[::-1,:,:3].astype(np.float32);return np.clip(np.nan_to_num(a),0,30)
G0=dict(e=.62,f=.9,k=1.05,kc='#ffeeda',d=.70,dc='#a9c0ff',r1=1.5,r2=1.5,c1=None,c2=None,u=0,cu=None,b=1,bgx=.42,bgb=5,bgs=.85,bgz=1.0,bgo=(0,0),bgt=None,bgk=.35,glow=.55,gc=None,gp=None,gr=.42,ray=.35,rp=None,fog=.5,fc=None,fx=1,emb=70,ec=None,ek='spark',exp=1.0,con=1.0,sat=1.0,vig=.55,paint=.8,pr=6.0,pw=(0,0),seed=3,haze=.0,hx=0,hy=0,fb=.62,ff=.12,ob=.8,fq=1.0,fqb=5.0,fqt=.8,fqc=None)
def sky(W,H,g,m):
    a=bgload(*m['bg']);z=g['bgz'];M=np.float32([[W/840*z,0,W*(1-z)/2+g['bgo'][0]*W],[0,H/1120*z,H*(1-z)/2+g['bgo'][1]*H]]);a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);a=np.maximum(a,0)
    if g['bgb']:a=gb(a,g['bgb']*W/1080)
    l=lum(a);a=l+(a-l)*g['bgs']
    if g['bgt']:a=a*(1-g['bgk'])+l*L(g['bgt'])/max(1e-3,float(lum(L(g['bgt'])[None])[0,0]))*g['bgk']
    return np.maximum(a,0)*g['bgx']
def dots(W,H,g,c1,c2,rs):
    O=np.zeros((H,W,3),np.float32);n=g['emb'];cs=[L(x) for x in(g['ec'] or [c1,c2,'#ffffff'])]
    for i in range(n):
        z=rs.random();x,y=rs.random()*W,rs.random()*H;q=cs[rs.integers(len(cs))]
        if z<.10:s=rs.uniform(12,30)*W/1080;br=rs.uniform(.05,.16)     # đốm nhoè gần máy
        elif z<.35:s=rs.uniform(3.5,7)*W/1080;br=rs.uniform(.5,1.4)
        else:s=rs.uniform(1.2,2.8)*W/1080;br=rs.uniform(1.6,5)
        r=int(s*3)+2;X,Y=np.meshgrid(np.arange(-r,r+1),np.arange(-r,r+1));X=X.astype(np.float32);Y=Y.astype(np.float32)
        if g['ek']=='streak' and z>.1:
            a=rs.normal(g.get('ea',-.6),.25);u=X*np.cos(a)+Y*np.sin(a);v=-X*np.sin(a)+Y*np.cos(a);k=np.exp(-(u/(s*1.6))**2-(v/(s*.38))**2)
        elif z<.10:k=1/(1+np.exp((np.hypot(X,Y)-s)*1.2))
        else:k=np.exp(-(X*X+Y*Y)/(s*s*.55))
        x0,y0=int(x)-r,int(y)-r;xa,ya=max(0,x0),max(0,y0);xb,yb=min(W,x0+2*r+1),min(H,y0+2*r+1)
        if xb>xa and yb>ya:O[ya:yb,xa:xb]+=k[ya-y0:yb-y0,xa-x0:xb-x0,None]*q*br
    return O
def paint(img,W,H,g,head,hs):
    if g['paint']<=0:return img
    y=cv2.cvtColor(img,cv2.COLOR_RGB2GRAY);y=cv2.GaussianBlur(y,(0,0),1.2);gx=cv2.Sobel(y,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(y,cv2.CV_32F,0,1,ksize=3)
    T=np.dstack([gx*gx,gx*gy,gy*gy]);T=cv2.GaussianBlur(T,(0,0),5*W/1080).astype(np.float32)
    Y,X=np.mgrid[0:H,0:W].astype(np.float32);d=np.hypot((X-head[0])/hs,(Y-head[1]-hs*.25)/(hs*1.25));fm=np.clip((d-.85)/.7,0,1)
    R=(1.6+(g['pr']-1.6)*fm)*W/1080;O=np.empty_like(img);K.akf(np.ascontiguousarray(img),np.ascontiguousarray(T),O,np.ascontiguousarray(R.astype(np.float32)),W,H,8.);k=(g['paint']*(.35+.65*fm))[...,None];return img*(1-k)+O*k
def compose(i,g_=None,c1=None,c2=None,small=None):
    m=json.load(open(D+f'{i}/m.json'));W,H=m['W'],m['H'];g={**G0,**m.get('g',{}),**(g_ or {})}
    rd=lambda k,n=3:np.frombuffer(open(D+f'{i}/{k}','rb').read(),np.float16).reshape(H,W,n)[::-1].astype(np.float32)
    a=(np.frombuffer(open(D+f'{i}/a','rb').read(),np.uint8).reshape(H,W)[::-1].astype(np.float32)/255)[...,None]
    c1=c1 or m['c1'];c2=c2 or m['c2'];C1=L(g['c1'] or c1);C2=L(g['c2'] or c2);CU=L(g['cu'] or c1)
    h=rd('B')*g['b']+rd('E')*g['e']+rd('F')*g['f']+rd('K')*g['k']*L(g['kc'])+rd('D')*g['d']*L(g['dc'])+rd('R1')*g['r1']*C1+rd('R2')*g['r2']*C2
    if g['u']:h+=rd('U')*g['u']*CU
    head=((m['head'][0]*.5+.5)*W,(.5-m['head'][1]*.5)*H);hs=m.get('hs',.085)*H
    f=np.clip(np.nan_to_num(rd('f',4)[...,:3]),0,40)*g['fx'] if os.path.exists(D+f'{i}/f') else np.zeros((H,W,3),np.float32)
    if os.path.exists(D+f'{i}/o'):
        q=rd('o',4);oa=np.clip(q[...,3:],0,1);oc=np.clip(np.nan_to_num(q[...,:3]),0,30)*g['ob']
    else:oa=None
    Y,X=np.mgrid[0:H,0:W].astype(np.float32);fd=np.hypot((X-head[0])/(hs*1.15),(Y-head[1]+hs*.10)/(hs*1.35));fk=np.clip((fd-.75)/.9,0,1)[...,None];f=f*(1-a*(1-g['fb']))*(g['ff']+(1-g['ff'])*fk)
    if os.path.exists(D+f'{i}/q'):
        q=np.clip(np.nan_to_num(rd('q',4)[...,:3]),0,40)*g['fx']*g['fq'];q=gb(q,g['fqb']*W/1080)*.75+gb(q,g['fqb']*3.2*W/1080)*.55;w=q.min(-1,keepdims=True);tc=L(g['fqc'] or c1);tc=tc/tc.max();q=q-w*g['fqt']+w*g['fqt']*(tc*.92+.08)*1.15;f=f+q*(1-a)
    rs=np.random.default_rng(g['seed']);b=sky(W,H,g,m);GC=L(g['gc'] or c1);Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    gp=g['gp'] or (head[0]/W,head[1]/H+.10);d=np.hypot((X/W-gp[0])*W/H,(Y/H-gp[1]));gl=np.exp(-(d/g['gr'])**2*1.6)[...,None]
    b=b+gl*GC*g['glow']+(np.exp(-(d/(g['gr']*.42))**2)[...,None])*(GC*.6+.4)*g['glow']*.8
    fc=L(g['fc'] or c1);fg=np.clip((Y/H-.62)/.38,0,1)[...,None]**1.5;b=b*(1-fg*.55)+fc*fg*g['fog']*.35
    dt=dots(W,H,g,c1,c2,rs);full=h+b*(1-a)+f+dt
    if oa is not None:full=(h+b*(1-a))*(1-oa)+oc+f+dt;a0=a;a=1-(1-a)*(1-oa)
    # tia sáng toả từ sau lưng, chỉ chiếu qua chỗ trống
    if g['ray']:
        s=6;src=cv2.resize(np.maximum((b+f*.5)*(1-a)-.25,0),(W//s,H//s),interpolation=cv2.INTER_AREA);O=np.empty_like(src);rp=g['rp'] or gp;K.rays(np.ascontiguousarray(src),O,W//s,H//s,rp[0]*W/s,rp[1]*H/s,.92,64,.965);ry=cv2.resize(O,(W,H),interpolation=cv2.INTER_CUBIC)*g['ray']
    else:ry=0
    q=np.maximum(full-1.0,0);q=np.minimum(q,12);bl=gb(q,7*W/1080)*.22+gb(q,24*W/1080)*.16+gb(q,80*W/1080)*.13
    vg=1-g['vig']*np.clip((np.hypot((X/W-.5)*.95,(Y/H-.46))-.28)/.55,0,1)[...,None]**1.4
    def tone(x):
        x=(x+bl+ry)*vg*g['exp'];y=enc(aces(x));l=lum(y);y=l+(y-l)*1.06*g['sat'];c=y-.5;y=.5+c*(1+.16*g['con'])-(c**3)*.45*g['con'];sh=np.clip(1-l*2.6,0,1);y=y+sh*np.array([-.004,.002,.020],np.float32)+np.clip(l*2-1.1,0,1)*np.array([.014,.006,-.010],np.float32);return np.clip(y,0,1).astype(np.float32)
    Gm=tone(b+f+dt);Cm=tone(full);Gm=paint(Gm,W,H,g,head,hs*0+1e-3);Cm=paint(Cm,W,H,g,head,hs)
    for z in(Cm,Gm):z+= (z-cv2.GaussianBlur(z,(0,0),1.6))*.55
    return np.clip(Cm,0,1),np.clip(Gm,0,1),a,m
if __name__=='__main__':
    out=[]
    for i in sys.argv[2].split(','):
        g=json.loads(sys.argv[3]) if len(sys.argv)>3 else {};C,Gm,a,m=compose(i,g);W,H=m['W'],m['H'];q=round(m.get('mg',0)*W),round(m.get('mg',0)*H);C=C[q[1]:H-q[1],q[0]:W-q[0]];out.append(cv2.resize(C,(600,800),interpolation=cv2.INTER_AREA))
        if len(sys.argv)>4:out.append(cv2.resize(Gm,(600,800),interpolation=cv2.INTER_AREA))
    n=min(3,len(out));out+= [out[0]*0]*((-len(out))%n);cv2.imwrite(sys.argv[1],(np.vstack([np.hstack(out[k:k+n]) for k in range(0,len(out),n)])[...,::-1]*255).astype(np.uint8),[1,92])
