"""vẽ hình xăm thẳng lên da: tính vị trí 3D của từng điểm ảnh trên tấm da rồi lấy mẫu từ các tranh mực trải phẳng quanh thân và tay"""
from more import *
import sys
sys.path.insert(0,'/home/claude/ui')
def uvmaps(b,N=1024):
    X=np.full((N,N),-1,np.int32);P=np.zeros((N,N,3),np.float32);dom=b.w.argmax(1);B_=np.full((N,N),-1,np.int16)
    for t,uv in zip(b.t,b.tuv):
        q=np.stack([uv[:,0]*N-.5,(1-uv[:,1])*N-.5],1);x0,y0=np.maximum(np.floor(q.min(0)).astype(int)-1,0);x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+2,N)
        if x1<=x0 or y1<=y0:continue
        gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));a,c,d=q;den=(c[1]-d[1])*(a[0]-d[0])+(d[0]-c[0])*(a[1]-d[1])
        if abs(den)<1e-9:continue
        l0=((c[1]-d[1])*(gx-d[0])+(d[0]-c[0])*(gy-d[1]))/den;l1=((d[1]-a[1])*(gx-d[0])+(a[0]-d[0])*(gy-d[1]))/den;l2=1-l0-l1;m=(l0>-.06)&(l1>-.06)&(l2>-.06)
        if not m.any():continue
        p=l0[...,None]*b.v[t[0]]+l1[...,None]*b.v[t[1]]+l2[...,None]*b.v[t[2]];P[gy[m],gx[m]]=p[m];w=b.w[t].sum(0);B_[gy[m],gx[m]]=w.argmax()
    return P,B_
PXM=2170.
def ink(fn,W,H,bg=None):
    """tranh mực: hàm vẽ cairo, đơn vị là điểm ảnh"""
    import cairocffi as cairo
    s=cairo.ImageSurface(cairo.FORMAT_A8,W,H);c=cairo.Context(s);c.set_source_rgba(1,1,1,1);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);fn(c);s.flush();a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,s.get_stride())[:,:W].astype(np.float32)/255;return a
def stroke(c,pts,w0,w1=None,prof=None,n=48):
    """nét cọ thuôn hai đầu"""
    P=np.array(cr(np.c_[np.array(pts,float),np.zeros(len(pts))],n))[:,:2];T=np.gradient(P,axis=0);T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-6);N=np.stack([-T[:,1],T[:,0]],1);t=np.linspace(0,1,len(P));w=(prof(t) if prof else np.sin(np.clip(t*.94+.06,0,1)*math.pi)**.7)*w0*.5;L=np.vstack([P+N*w[:,None],(P-N*w[:,None])[::-1]]);c.move_to(*L[0]);[c.line_to(*q) for q in L[1:]];c.close_path();c.fill()
def tiger(c,cx,cy,s):
    """mặt hổ gầm nhìn thẳng"""
    def S(p,w,**k):
        for m in(1,-1):stroke(c,[(cx+m*x*s,cy+y*s) for x,y in p],w*s,**k)
    S([(.12,-.86),(.46,-.80),(.70,-.52),(.80,-.10),(.70,.28),(.50,.56)],.060);S([(.44,-.80),(.56,-1.06),(.80,-1.04),(.86,-.74),(.74,-.52)],.055);S([(.60,-.82),(.70,-.90),(.76,-.76)],.09)
    S([(.05,-.06),(.22,-.20),(.48,-.36),(.66,-.38)],.17);S([(.12,.0),(.28,-.13),(.52,-.22),(.44,-.03),(.26,.05),(.12,.0)],.045);S([(.31,-.13),(.33,-.03)],.10);S([(.10,-.28),(.24,-.40),(.46,-.52)],.07);S([(.05,-.34),(.07,-.08),(.12,.16)],.045);S([(.0,.16),(.12,.14),(.20,.22),(.10,.30),(.0,.32)],.075)
    S([(.0,.32),(.05,.42),(.22,.44),(.42,.36),(.50,.24)],.060);S([(.42,.36),(.50,.62),(.40,.92),(.18,1.06),(.0,1.08)],.065);S([(.22,.45),(.25,.60),(.20,.72)],.10,prof=lambda t:(1-t)**.6);S([(.30,.92),(.30,.80),(.25,.70)],.09,prof=lambda t:(1-t)**.6);S([(.10,.44),(.11,.52)],.07);S([(.10,.98),(.10,.90)],.06);S([(.0,.60),(.12,.62),(.20,.80),(.12,.92),(.0,.90)],.045);S([(.0,.62),(.0,.86)],.03)
    for p,w in(([(.0,-.80),(.08,-.62),(.05,-.46)],.10),([(.14,-.72),(.26,-.58),(.22,-.42)],.10),([(.34,-.66),(.48,-.52),(.44,-.40)],.10),([(.80,-.24),(.62,-.10),(.54,-.06)],.10),([(.82,.0),(.64,.06),(.54,.08)],.10),([(.78,.20),(.62,.20),(.54,.22)],.09),([(.66,.42),(.56,.36),(.50,.36)],.08),([(.0,-1.02),(.0,-.90)],.06)):S(p,w,prof=lambda t:(1-t)**.8)
    for i in range(4):S([(.16,.30+.030*i),(.60,.24+.09*i),(1.02,.10+.17*i)],.016)
def cloud(c,x,y,s,f=1):
    for dx,dy,k in((0,0,1.),(-1.1,.30,.72),(1.05,.32,.66)):
        t=np.linspace(0,1,40);a=(math.pi*.5+t*5.6)*f;R=s*k*(1-.80*t);stroke(c,np.stack([x+dx*s*f+np.cos(a)*R,y+dy*s-np.sin(a)*R],1)[::3],s*.16)
    stroke(c,[(x-2.0*s*f,y+.95*s),(x-.4*s*f,y+1.10*s),(x+2.8*s*f,y+.75*s)],s*.16)
def flower(c,x,y,s,n=6,rot=0):
    for l,(m,r,w) in enumerate(((n+2,1.,.52),(n,.68,.46),(n-1,.38,.36))):
        for i in range(m):
            a=rot+(i+l*.5)/m*2*math.pi;d=np.array([math.cos(a),math.sin(a)]);q=np.array([-d[1],d[0]]);o=np.array([x,y])
            for k in(1,-1):stroke(c,[o+d*s*r*.20,o+d*s*r*.62+q*k*s*r*w*.62,o+d*s*r*.98+q*k*s*r*w*.30,o+d*s*r*1.02],s*.060)
            stroke(c,[o+d*s*r*.3,o+d*s*r*.75],s*.03)
    stroke(c,[(x-s*.08,y),(x+s*.08,y)],s*.16)
def icon_ink(name,n=640,seed=1):
    """đổi đầu rồng đã vẽ cho biểu tượng thành nét mực xăm"""
    import os
    os.environ['PS']='640'
    import paint,ic5
    s=paint.__dict__.get('Ic')('#ffffff','#ffffff',seed);ic5.dragon(s,-.05,.02,.92,-.10,mane=True,glow=0.,open_=.35);im=s.rgba(n,n,paint=0,sharp=1.);g=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)/255;al=im[:,:,3].astype(np.float32)/255;b_=cv2.GaussianBlur(g,(0,0),9);k=np.clip((b_-g)*9+.05,0,1);e=cv2.Canny(cv2.GaussianBlur((al*255).astype(np.uint8),(0,0),1.5),40,120);e=cv2.dilate(e,np.ones((4,4),np.uint8)).astype(np.float32)/255;return np.clip(np.maximum(k*al+.55*al*(1-g)**2,cv2.GaussianBlur(e,(0,0),1.)),0,1),al
def helix(ang,t,L,turns,ph,wd,sc=26,taper=.0):
    """thân rồng hoặc cá quấn quanh tay: vảy xếp lớp, bụng khía ngang, viền đậm"""
    q=ang/360.-turns*t-ph;v=(np.mod(q+.5,1)-.5)/wd;s=t*L*8+ang/360*.9*np.sign(turns);av=abs(v);m=smooth(1.02,.96,av);ed=smooth(.86,.93,av)*m;bel=v>.36
    sc_=seigaiha(s*sc*.085*np.sign(turns)+9 if 0 else v*2.1+9,s*sc*.10+9,1.,(.53,.47))*(~bel);sp=np.exp(-((np.mod(v*2.1+.5*0,1)-.5)/.05)**2)*0;lad=np.exp(-((np.mod(s*sc*.20,1)-.5)/.13)**2)*bel;sep=np.exp(-((v-.36)/.035)**2)*m;ink_=np.maximum.reduce([ed,sc_,lad*.9,sep]);shade=.62*smooth(-.35,-1.,v)+.30*smooth(.75,1.,v);return np.clip(ink_+shade*(1-ink_),0,1)*m,m,v
def seigaiha(x,y,s,rings=(.54,.40,.26,.12)):
    """vân sóng vảy cá"""
    o=np.zeros_like(x)
    for r in range(3,-2,-1):pass
    yy=y/s*2;row=np.floor(yy);out=np.zeros_like(x);done=np.zeros(x.shape,bool)
    for k in range(3):
        rw=row+1-k+1;xx=x/s+.5*np.mod(rw,2);cx=np.round(xx);d=np.hypot(xx-cx,(yy-rw)*.5);ins=(d<.56)&~done&(yy<=rw);ringk=np.maximum.reduce([np.exp(-((d-q)/.030)**2) for q in rings]);out=np.where(ins,ringk,out);done|=ins
    return out
def fillmask(L,grow=3):
    """tô kín bên trong nét vẽ"""
    a=(L>.25).astype(np.uint8);a=cv2.dilate(a,np.ones((grow*2+1,)*2,np.uint8));a=cv2.copyMakeBorder(a,2,2,2,2,cv2.BORDER_CONSTANT,value=0);ff=a.copy();m=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8);cv2.floodFill(ff,m,(0,0),2);f=(ff!=2).astype(np.uint8);f=cv2.erode(f,np.ones((grow*2+1,)*2,np.uint8))[2:-2,2:-2];return cv2.GaussianBlur(f.astype(np.float32),(0,0),1.2)
def canvas(b,out,skin,N=2048,inkc='#0d1a26',teal='#1c8f94',red='#b3262c'):
    from kit import skin_tex,levels
    base=cv2.resize(cv2.imread(skin_tex(b,out,skin)).astype(np.float32)[:,:,::-1]/255,(N,N),interpolation=cv2.INTER_CUBIC);P,B=uvmaps(b,N);Lv=levels(b);X,Y,Z=P[...,0],P[...,1],P[...,2];J=b.j;ok=B>=0;nm=np.array(JN+['?']);bn=nm[np.clip(B,-1,len(JN)-1)]
    dens=np.zeros((N,N),np.float32);cr_=np.zeros((N,N),np.float32);ct=np.zeros((N,N),np.float32)
    # ---- thân: hai mảng ngực chừa dải giữa, lưng kín
    tor=ok&np.isin(bn,['hips','spine','chest','neck','shL','shR','thL','thR']);yn=Lv['neck'];ys,yc,yw,yh=Lv['sh'],Lv['chest'],Lv['waist'],Lv['hip'];front=Z>J['chest'][2]-.012
    xb=np.interp(Y,[yh-.1,yw-.02,yc-.10,yc,ys,ys+.05],[.115,.098,.064,.034,.030,.046])+.0045*np.sin(Y*95);edge=np.where(front,smooth(0,.006,abs(X)-xb),1.)*smooth(ys+.080,ys+.066,Y+.18*np.clip(abs(X)-.05,0,.1)*0)
    u=np.where(front,X,-X);wv=seigaiha(u+.5,1.6-Y,.050);bgd=(.86-.10*np.sin(Y*40+X*30))*(1-.80*wv)
    d=bgd.copy();r_=np.zeros_like(d);t_=np.zeros_like(d)
    def put(L,m,ox,oy,side,red_=None,teal_=None,flip=False):
        """dán tranh mực L (tâm ox,oy mét) lên mặt trước hoặc sau"""
        nonlocal d,r_,t_
        h,w=L.shape;q=(X if side>0 else -X)-ox;mx=(q*(-1 if flip else 1)*PXM+w/2).astype(np.float32);my=((oy-Y)*PXM+h/2).astype(np.float32);S=lambda a:cv2.remap(a.astype(np.float32),mx,my,cv2.INTER_LINEAR,borderValue=0)*(front if side>0 else ~front);k=S(m);l=S(L);d=d*(1-k)+l*np.maximum(k,.0)+l*(1-k)*(1-d)
        if red_ is not None:r_=np.maximum(r_*(1-k),S(red_))
        if teal_ is not None:t_=np.maximum(t_*(1-k),S(teal_))
    def art(fn,s,pad=1.3,g=4):
        W=int(2*pad*s*PXM);L=ink(lambda c:fn(c,W/2,W/2,s*PXM),W,W);return L,fillmask(L,g)
    def rad(W,c,r,k=1.):yy,xx=np.mgrid[0:W,0:W].astype(np.float32);return np.exp(-((xx-c[0])**2+(yy-c[1])**2)/(2*r*r))*k
    L,m=art(lambda c,x,y,s:flower(c,x,y,s,6,.3),.062,1.25);W=L.shape[0];put(L,m,.098,yc+.052,1,red_=m*(.55+.45*rad(W,(W/2,W/2),W*.2)))
    L,m=art(lambda c,x,y,s:flower(c,x,y,s,5,.9),.040,1.25);W=L.shape[0];put(L,m,.140,yc-.052,1,red_=m*.75);put(L,m,-.150,yc-.085,1,red_=m*.75)
    L,m=art(tiger,.074,1.25);W=L.shape[0];put(L,m,-.112,yc+.022,1,teal_=m*.0,red_=rad(W,(W/2,W*.70),W*.05,.9)*m)
    for ox,oy,s,f in((.112,yc-.128,.019,1),(-.118,yc-.150,.018,-1),(.128,yw+.030,.015,-1),(-.130,yw+.020,.015,1),(.060,yc+.105,.013,1),(-.056,yc+.112,.013,-1)):
        L=ink(lambda c:cloud(c,.10*PXM,.07*PXM,s*PXM,f),int(.20*PXM),int(.14*PXM));m=cv2.GaussianBlur(cv2.dilate(L,np.ones((13,13))),(0,0),4);put(L,m,ox,oy,1)
    L,m=art(tiger,.150,1.25);W=L.shape[0];put(L,m,.0,yc+.012,-1,red_=rad(W,(W/2,W*.70),W*.05,.9)*m)
    for ox,oy,q,a in((.150,yc+.105,.058,.2),(-.150,yc+.105,.058,.9),(.120,yc-.145,.050,.5),(-.120,yc-.145,.050,1.3)):L,m=art(lambda c,x,y,s,a=a:flower(c,x,y,s,6,a),q,1.25);put(L,m,ox,oy,-1,red_=m*.85)
    dens=np.where(tor,d*edge,dens);cr_=np.where(tor,r_*edge,cr_);ct=np.where(tor,t_*edge,ct)
    # ---- hai cánh tay: rồng quấn tay phải, cá chép vượt sóng tay trái
    for S in 'LR':
        a,e,h=J['sh'+S],J['el'+S],J['ha'+S];l1,l2=np.linalg.norm(e-a),np.linalg.norm(h-e);x1,x2=(e-a)/l1,(h-e)/l2;s1=(P-a)@x1;s2=(P-e)@x2;arm_=ok&np.isin(bn,['sh'+S,'el'+S,'ha'+S]);up_=(s1<l1)&(s2<0)|(s1<l1*.9);s=np.where(up_,s1,l1+np.maximum(s2,0));t=s/(l1+l2)
        ax=np.where(up_[...,None],x1,x2);c=np.where(up_[...,None],a+s1[...,None]*x1,e+s2[...,None]*x2);q=P-c;rf=np.array([0,0,1.]);r1=rf-ax*(ax@rf)[...,None];r1/=np.linalg.norm(r1,axis=-1,keepdims=True);r2=np.cross(ax,r1);ang=np.degrees(np.arctan2((q*r2).sum(-1),(q*r1).sum(-1)))
        if S=='R':I,m,v=helix(ang,t,1.,1.55,.12,.30,26);col=('t',.95)
        else:I,m,v=helix(ang,t,1.,-1.35,.35,.29,22);col=('r',.92)
        wv=seigaiha(ang/360*.30+3,2-s,.046);bg=(.88-.08*np.sin(s*60))*(1-.80*wv);D=bg*(1-m)+I*m
        # vây lưng nhọn dọc thân
        fin=(v<-.97)&(v>-1.42+.30*np.abs(np.mod(t*26,1)*2-1));D=np.where(fin,.95-.6*(np.mod(t*52,1)<.12),D)
        w_=smooth(-.02,.05,s-.035*0)*smooth(.945,.935,t);k=np.where(arm_,smooth(.0,.06,s-.02),0);k2=np.where(arm_,smooth(.945,.936,t),0);dens=np.where(arm_,(dens*(1-k)+D*k)*k2,dens);cr_=np.where(arm_,cr_*(1-k)*k2+(m*col[1]*np.where(v<.36,1,.0) if col[0]=='r' else 0)*k*k2,cr_);ct=np.where(arm_,ct*(1-k)*k2+(m*col[1]*np.where(v<.36,1,.0) if col[0]=='t' else 0)*k*k2,ct)
    legs=ok&np.isin(bn,['knL','knR','anL','anR','toL','toR','head']);dens[legs]=0;dens[ok&(Y>ys+.075)&(abs(X)<.09)]=0;dens=np.clip(dens,0,1)[...,None]*.95;im=base*(1-cr_[...,None]*.86)+hexf(red)*(cr_[...,None]*.86)*(.55+.55*base.mean(-1,keepdims=True));im=im*(1-ct[...,None]*.86)+hexf(teal)*(ct[...,None]*.86)*(.55+.55*base.mean(-1,keepdims=True));im=im*(1-dens)+hexf(inkc)*dens;cv2.imwrite(out,(np.clip(im,0,1)[:,:,::-1]*255).astype(np.uint8));return out
