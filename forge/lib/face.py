from asm import *
import cv2,glob
SRC='/home/claude/forge/tex_'
def tfile(src,k):
    T=SRC+src+'/'
    if not os.path.exists(T):os.system('python3 /home/claude/forge/tex.py '+src+' >/dev/null')
    return [x for x in sorted(glob.glob(T+'*.png')) if k in os.path.basename(x) and not any(z in x for z in('_nml','_spe','_out','Matcap'))][0]
def loopsub(V,F):
    """Loop subdivision giữ nguyên biên. Trả về ma trận thưa S (nv' x nv) và tam giác mới + cha của mỗi đỉnh góc"""
    from scipy.sparse import lil_matrix
    n=len(V);E={};fe=[]
    for f in F:
        r=[]
        for i in range(3):
            a,b=sorted((int(f[i]),int(f[(i+1)%3])));k=E.setdefault((a,b),[len(E),[]]);k[1].append(int(f[(i+2)%3]));r.append(k[0])
        fe.append(r)
    m=len(E);S=lil_matrix((n+m,n));nb=[set() for _ in range(n)];bd=np.zeros(n,bool)
    for (a,b),(i,o) in E.items():
        nb[a].add(b);nb[b].add(a)
        if len(o)==2:S[n+i,a]+=.375;S[n+i,b]+=.375;S[n+i,o[0]]+=.125;S[n+i,o[1]]+=.125
        else:S[n+i,a]=.5;S[n+i,b]=.5;bd[a]=bd[b]=True
    for i in range(n):
        k=len(nb[i])
        if bd[i] or k<3:S[i,i]=1;continue
        q=(.625-(.375+.25*math.cos(2*math.pi/k))**2)/k
        for j in nb[i]:S[i,j]=q
        S[i,i]=1-k*q
    fe=np.array(fe)+n;F=np.asarray(F);T=np.concatenate([np.stack([F[:,0],fe[:,0],fe[:,2]],1),np.stack([F[:,1],fe[:,1],fe[:,0]],1),np.stack([F[:,2],fe[:,2],fe[:,1]],1),fe]);return S.tocsr(),T
def g1(x,s):return np.exp(-(x/s)**2)
class Face:
    """mặt tướng: chín chắn hơn mẫu gốc; o: eyeh, eyew, tilt, chin, jaw, nose, brow(góc), brow_y, lip"""
    def __init__(s,b,**o):
        M=b.sex=='M';O=dict(eyeh=.80 if M else .82,eyew=1.0,eyes=.93,tilt=.004 if M else .0058,low=1.17 if M else 1.135,top=.95,chinw=.96 if M else .925,jaw=.0025 if M else 0,nose=.0045 if M else .0036,browang=.42 if M else .18,browy=-.004 if M else -.002,browth=1.25 if M else .9,lip=.0016 if M else .0026,smile=0,cheek=.0012 if M else .0019,ear=0);O.update(o);s.o=O;s.b=b;F=b.F;H=b.j['head'];s.H=H
        V=F['v']-H;ang=[k for k in F['sk']];tn=lambda k:F['sk'].get(k)
        ALL={'M':dict(angry='target_2',brow='target_7',joy='target_3',blink='target_10',a='target_23',fang='target_35',fun='target_0'),'F':dict(angry='target_0',brow='target_5',joy='target_2',blink='target_12',a='target_29',fang='target_36',fun='target_1')}[b.sex];s.keys=ALL
        mats=[('brow','FaceBrow'),('mouth','FaceMouth'),('iris','EyeIris'),('spec','EyeHighlight'),('white','EyeWhite'),('skin','Face_00_SKIN'),('lash','FaceEyelash'),('line','FaceEyeline')]
        s.ex=.043 if M else .0425;s.ey=.0575 if M else .0585;s.P={};s.K={}
        for k,q in mats:
            i=[a for a,n in enumerate(F['mats']) if q in n][0];sel=F['mi']==i;t=F['t'][sel];uv=F['tuv'][sel];pos=V.copy();sk={a:tn(c) for a,c in ALL.items() if tn(c) is not None}
            if k=='skin':
                # hàn đỉnh theo vị trí rồi chia nhỏ
                u=np.unique(t);key=np.round(V[u]*2e4).astype(int);kk=np.concatenate([key]+[np.round(d[u]*2e4).astype(int) for d in sk.values()],1);_,fi,inv=np.unique(kk,axis=0,return_index=True,return_inverse=True);mp=np.full(len(V),-1);mp[u]=inv.ravel();f=mp[t];vv=V[u][fi];S,T=loopsub(vv,f);sub=S@vv;skn={a:S@d[u][fi] for a,d in sk.items()}
                a_,b_,c_=uv[:,0],uv[:,1],uv[:,2];ab,bc,ca=(a_+b_)/2,(b_+c_)/2,(c_+a_)/2;UV=np.concatenate([np.stack([a_,ab,ca],1),np.stack([b_,bc,ab],1),np.stack([c_,ca,bc],1),np.stack([ab,bc,ca],1)]);v0,T0,UV0,sk0=sub,T,UV,skn
            else:
                u,iv=np.unique(t,return_inverse=True);v0=V[u];T0=iv.reshape(-1,3);UV0=uv;sk0={a:d[u] for a,d in sk.items()}
            # mỗi góc (đỉnh, uv) thành một đỉnh riêng
            key=np.concatenate([T0.reshape(-1,1),np.round(UV0.reshape(-1,2)*8192)],1);_,fi,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);vi=T0.reshape(-1)[fi];v1=v0[vi];uv1=UV0.reshape(-1,2)[fi];t1=inv.reshape(-1,3)
            base=v1.copy();dk={a:d[vi] for a,d in sk0.items()}
            if k=='brow':base=base+dk['brow']*O['browang'];cy=np.median(base[:,1]);base[:,1]=cy+(base[:,1]-cy)*O['browth']+O['browy']
            else:base=base+dk['angry']*.0
            if O['smile'] and k in('mouth','skin'):base=base+dk['fun']*O['smile']*(base[:,1]<.03)[:,None]
            s.P[k]=dict(v0=v1,v=s.warp(base,k),t=t1,uv=uv1,sk={a:s.warp(base+d,k)-s.warp(base,k) for a,d in dk.items()})
    def warp(s,p,k):
        O=s.o;p=p.copy();x,y,z=p[:,0].copy(),p[:,1].copy(),p[:,2].copy();sg=np.sign(x);ax=abs(x);fr=smooth(.0,.05,z)
        # mắt hẹp lại, đuôi mắt vuốt lên
        w=np.exp(-((ax-s.ex)/.036)**4-((y-s.ey)/.030)**4)*fr;cy=s.ey-.002
        if k in('iris','spec'):
            y=cy+(y-cy)*O['eyes'];ax=s.ex+(ax-s.ex)*O['eyes'];y+=O['tilt']*(ax-s.ex)/.03
            if k=='iris':z=z-.0006
        else:
            y=y-(y-cy)*(1-O['eyeh'])*w;ax=ax+(ax-s.ex)*(O['eyew']-1)*w;y+=O['tilt']*np.clip((ax-s.ex)/.03,-1.2,1.6)*w
        # nửa dưới mặt dài ra, sọ gọn lại
        y=np.where(y<.030,.030+(y-.030)*O['low'],y);yt=.105;y=np.where(y>yt,yt+(y-yt)*O['top'],y)
        # cằm gọn, góc hàm
        c=smooth(.0,-.055,y);ax=ax*(1-(1-O['chinw'])*c);ax=ax+O['jaw']*np.exp(-((y+.012)/.022)**2-((ax-.062)/.02)**2)*fr
        z=z+.003*np.exp(-((y+.052)/.014)**2-(ax/.018)**2)*(z>.05)
        # gò má, hõm má
        z=z+O['cheek']*np.exp(-((y-.030)/.013)**2-((ax-.052)/.018)**2)*fr-O['cheek']*.9*np.exp(-((y-.0)/.014)**2-((ax-.046)/.014)**2)*fr
        if k=='skin':
            # sống mũi cao, cánh mũi, môi có khối
            n=O['nose'];z=z+n*np.exp(-(ax/.0075)**2)*smooth(.022,.04,y)*smooth(.088,.06,y);z=z-n*.35*np.exp(-((ax-.0135)/.005)**2)*smooth(.022,.036,y)*smooth(.075,.055,y)
            m=-.0145 if s.b.sex=='M' else -.0035;L=O['lip'];lw=.021;e=np.sqrt(np.maximum(0,1-(ax/lw)**2));z=z+L*np.exp(-((y-(m+.0045))/.0032)**2)*e+L*1.35*np.exp(-((y-(m-.0055))/.0036)**2)*e-L*.8*np.exp(-((y-(m-.0125))/.0034)**2)*e
            z=z-.0012*np.exp(-(ax/.0022)**2)*np.exp(-((y-(m+.012))/.004)**2)
            # hốc mắt sâu
            z=z-.0014*np.exp(-((ax-.026)/.010)**2-((y-.070)/.009)**2)
        if O['ear'] and k=='skin':
            q=smooth(.088,.105,ax)*smooth(.045,.075,y)*(z<.045);y=y+O['ear']*q;z=z-O['ear']*.75*q;ax=ax+O['ear']*.25*q
        return np.stack([sg*ax,y,z],1)
    def posmap(s,N=1024):
        """bản đồ vị trí 3D trên mặt phẳng texture da"""
        P=s.P['skin'];M=np.zeros((N,N,3),np.float32);C=np.zeros((N,N),np.uint8);uv=P['uv']*[N,-N]+[0,N];v=P['v']
        for t in P['t']:
            q=uv[t];x0,y0=np.floor(q.min(0)).astype(int)-1;x1,y1=np.ceil(q.max(0)).astype(int)+2;x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,N),min(y1,N)
            if x1<=x0 or y1<=y0:continue
            X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);d=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
            if abs(d)<1e-9:continue
            a=((q[1,1]-q[2,1])*(X-q[2,0])+(q[2,0]-q[1,0])*(Y-q[2,1]))/d;b=((q[2,1]-q[0,1])*(X-q[2,0])+(q[0,0]-q[2,0])*(Y-q[2,1]))/d;c=1-a-b;m=(a>-.02)&(b>-.02)&(c>-.02);r=a[...,None]*v[t[0]]+b[...,None]*v[t[1]]+c[...,None]*v[t[2]];S=M[y0:y1,x0:x1];S[m]=r[m];C[y0:y1,x0:x1][m]=1
        return M,C
def hexf(h):h=h.lstrip('#');return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
def paint_skin(f,out,skin='#f3d3c0',lips='#c86a66',liner='#2a1418',shadow='#b8705e',shad=.0,blush=.25,contour=.5,fn=None,warm=None,N=1024,lipk=.6,beard=0):
    """vẽ da mặt trong toạ độ 3D của đầu"""
    M=f.b.sex=='M';im=cv2.imread(tfile(f.b.h['src'],'Face_00'))[:,:,::-1]/255.;im=cv2.resize(im,(N,N));P,C=f.posmap(N);x,y,z=P[...,0],P[...,1],P[...,2];ax=abs(x);base=np.median(im[int(N*.3):int(N*.4),int(N*.4):int(N*.6)].reshape(-1,3),0);S=hexf(skin)
    # giữ bóng vẽ sẵn, đổi tông da
    r=np.clip(im/base,0,1.12);r=1-(1-r)*[.62,.85,.85];col=np.clip(r*S,0,1);fr=smooth(.03,.07,z)*(C>0)
    mix=lambda c,k:col*(1-(k*fr)[...,None])+np.asarray(c)*(k*fr)[...,None];mul=lambda c,k:col*(1-(k*fr)[...,None]*(1-np.asarray(c)))
    m=-.0145 if M else -.0035;ey=f.ey;ex=f.ex
    tw=np.array([.80,.52,.50]) if warm is None else np.asarray(warm)
    # khối mặt: má, thái dương, hai bên mũi, dưới môi, dưới cằm
    col=mul(tw,contour*.55*smooth(.050,.082,ax)*smooth(.05,-.03,y));col=mul(tw,contour*.42*g1(ax-.0125,.0048)*smooth(.022,.034,y)*smooth(.088,.066,y));col=mul(tw,contour*.6*g1(ax-.0,.012)*g1(y-(.0098 if M else .0165),.0034));col=mul(tw*.9,contour*.75*g1(ax-.0065,.0032)*g1(y-(.0118 if M else .019),.0022));col=mul(tw,contour*.38*g1(ax,.016)*g1(y-(m-.0145),.0032));col=mul(tw,contour*.8*smooth(-.050,-.066,y) if M else contour*.6*smooth(-.034,-.046,y))
    col=mul(tw,contour*.5*g1(ax-ex*.62,.009)*g1(y-(ey+.0165),.007));col=mix(np.minimum(1,S*1.10+.03),.55*g1(ax,.0042)*smooth(.024,.034,y)*smooth(.082,.06,y));col=mix(np.minimum(1,S*1.12+.04),.6*g1(ax,.004)*g1(y-(.0205 if M else .026),.0035))
    if blush:col=mix(S*[1.02,.72,.70],blush*g1(ax-.050,.017)*g1(y-.026,.013))
    # phấn mắt, viền mắt
    if shad:col=mix(hexf(shadow),shad*np.exp(-((ax-ex-.004)/.026)**4-((y-(ey+.008))/.0125)**4)*smooth(ey-.006,ey+.004,y)+shad*.55*np.exp(-((ax-ex-.012)/.018)**2-((y-(ey-.013))/.005)**2))
    # môi
    Lp=hexf(lips);w=.0205 if M else .0185;e=np.clip(1-(ax/w)**2,0,1);up=m+.0002+(.0052 if M else .0062)*e**.6-.0018*g1(ax,.0028);lo=m-(.0072 if M else .0078)*e**.62;q=smooth(up+.0012,up-.0004,y)*smooth(lo-.0012,lo+.0004,y)*(ax<w);col=mix(Lp*S/np.array([.95,.83,.75]),lipk*q);col=mix(np.minimum(1,Lp*1.35+.14),lipk*.55*q*g1(ax,.009)*g1(y-(m-.0040),.0016));ln=smooth(.0010,.0002,abs(y-(m-.0004*np.cos(ax*300))))*(ax<w*1.12);col=mix(Lp*.32,.85*ln)
    if beard:col=mul([.62,.62,.68],beard*smooth(.030,.004,y)*smooth(-.075,-.05,y)*(1-q)*(1-g1(ax,.03)*g1(y-.02,.012)))
    if fn:col=fn(col,x,y,z,ax,fr,mix,mul)
    g=cv2.GaussianBlur(col.astype(np.float32),(0,0),.8);im=np.clip(g,0,1)
    cv2.imwrite(out,(im[:,:,::-1]*255).astype(np.uint8));return out
def paint_iris(f,out,c='#d02840',c2=None,pupil='round',glow=.0,ring='#1a0812',N=1024):
    a=cv2.imread(tfile(f.b.h['src'],'EyeIris'),cv2.IMREAD_UNCHANGED);H=a.shape[0];A_=(a[:,:,3]>40).astype(np.uint8);n,lab,st,cen=cv2.connectedComponentsWithStats(A_);o=np.argsort(-st[1:,4])[:2]+1;im=np.zeros((H,H*2,4),np.float32);cols=c if isinstance(c,(list,tuple)) else [c,c];rg=np.random.default_rng(3)
    for k,i in enumerate(sorted(o,key=lambda q:cen[q][0])):
        cx,cy=st[i,0]+st[i,2]/2,st[i,1]+st[i,3]/2;rx,ry=st[i,2]/2*.98,st[i,3]/2*.98;Y,X=np.mgrid[0:H,0:H*2];u=(X+.5-cx)/rx;v=(Y+.5-cy)/ry;r=np.sqrt(u*u+v*v);th=np.arctan2(v,u);C=hexf(cols[k]);D=C*.22+hexf(ring)*.3;L=np.minimum(1,C*1.25+.22) if c2 is None else hexf(c2)
        t=np.clip((v+.75)/1.6,0,1)[...,None];col=D*(1-t)+C*t;fib=sum(np.sin(th*q+p)*w for q,p,w in((23,1.2,.5),(41,.4,.35),(67,2.2,.25)));fm=smooth(.35,.6,r)*smooth(1.0,.8,r);col=col*(1+.38*(fib*fm)[...,None]);low=np.exp(-((v-.52)/.33)**2-(u/.62)**2)*smooth(.30,.45,r);col=col+(L-col)*(low*.85)[...,None];col=col+(L-col)*(.35*smooth(.34,.42,r)*smooth(.52,.42,r))[...,None]
        rim=smooth(.80,.97,r);col=col*(1-rim[...,None]*.88)+hexf(ring)*(rim[...,None]*.88)*.6;pr=.31 if pupil=='round' else 0;pm=smooth(.36,.29,r) if pupil=='round' else smooth(1.08,.92,np.sqrt((u/.13)**2+(v/.66)**2));col=col*(1-pm[...,None])+np.array([.02,.0,.02])*pm[...,None];top=smooth(-.05,-.85,v)*.55;col=col*(1-top[...,None])
        # đốm sáng
        h1=smooth(1.05,.85,np.sqrt(((u+.32)/.22)**2+((v+.36)/.20)**2));h2=smooth(1.1,.7,np.sqrt(((u-.34)/.10)**2+((v-.40)/.09)**2));col=np.clip(col,0,1);col=col+(1-col)*np.maximum(h1,h2*.8)[...,None];al=smooth(1.0,.97,r);im[...,:3]=im[...,:3]*(1-al[...,None])+col*al[...,None];im[...,3]=np.maximum(im[...,3],al)
    cv2.imwrite(out,(np.clip(np.dstack([im[...,2],im[...,1],im[...,0],im[...,3]]),0,1)*255).astype(np.uint8));return out
def tint_alpha(f,key,out,c,gain=1.6,pw=.75):
    """lông mày, mi: đổi màu, giữ alpha"""
    a=cv2.imread(tfile(f.b.h['src'],key),cv2.IMREAD_UNCHANGED).astype(np.float32)/255;C=hexf(c);al=np.clip(a[...,3]**pw*gain,0,1);im=np.dstack([np.full(al.shape,C[2]),np.full(al.shape,C[1]),np.full(al.shape,C[0]),al]);cv2.imwrite(out,(im*255).astype(np.uint8));return out
