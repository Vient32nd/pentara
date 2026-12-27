"""vitre.py: năm ô kính nhà thờ trong suốt. Kính mỏng màu phấn, nét chì vàng nhạt mảnh, tia nan toả từ hoa hồng, nhìn xuyên thấy sảnh."""
import numpy as np,cv2,math,json,os,sys
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/vitre';os.makedirs(OUT,exist_ok=True)
F=np.float32;U=1.7;Q=2;K=U*Q;CW,CH=1000,1064;W,H=int(CW*K),int(CH*K);Y,X=np.mgrid[0:H,0:W].astype(F)/K
hexc=lambda s:np.array([int(s.lstrip('#')[i:i+2],16) for i in(0,2,4)],F)/255
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s) if s<8 else cv2.resize(cv2.GaussianBlur(cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),s/4),(a.shape[1],a.shape[0]))
def noise(sx,sy,seed,w=W,h=H):
    r=np.random.default_rng(seed);return cv2.resize(r.random((max(2,int(h/sy))+3,max(2,int(w/sx))+3)).astype(F),(w,h),interpolation=cv2.INTER_CUBIC)
rng=np.random.default_rng(3);STK=[]
for i in range(6):
    a=noise(900,46,50+i,W*2,H*2)*.55+noise(420,18,70+i,W*2,H*2)*.18+noise(260,260,90+i,W*2,H*2)*.27;M=cv2.getRotationMatrix2D((W,H),rng.uniform(0,180),1);M[:,2]-=[W/2,H/2];STK.append(cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT))
def bz(p,n=40):
    t=np.linspace(0,1,n)[:,None];a,b,c,d=[np.array(q,float) for q in p];return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
def poly(p,m=None):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(np.array(p,float)*K*16).astype(np.int32)],1,cv2.LINE_8,4);return m>0
# ---------- dáng năm ô: ô giữa mũi vòm nhọn, bốn ô kia nửa vòm, đối xứng qua trục ngang
YS=[(0,142),(179.5,352.5),(390,674),(711.5,884.5),(922,1064)];AB=[(472,598),(286,392),None,(286,392),(472,598)]
def shape(i):
    y0,y1=YS[i]
    if i==2:
        c=532;a=250;h=142;t=bz([(0,c),(70,c-62),(150,c-h),(a,c-h)]);b=bz([(a,c+h),(150,c+h),(70,c+62),(0,c)]);return np.vstack([t,[[1010,c-h],[1010,c+h]],b])
    a,b=AB[i];h=y1-y0;L=np.vstack([bz([(a,y1),(a+(b-a)*.16,y1-h*.40),(a+(b-a)*.42,y0+h*.12),(b,y0)]),[[1010,y0],[1010,y1]]])
    if i>2:L[:,1]=y0+y1-L[:,1]
    return L
class Pane:
    def __init__(s,i,pal,seed):
        s.i=i;s.P=shape(i);s.o=poly(s.P);s.y0,s.y1=YS[i];s.cy=(s.y0+s.y1)/2;s.h=s.y1-s.y0;s.r=np.random.default_rng(seed);s.pal=pal;s.L=np.zeros((H,W),np.int32);s.c=[np.zeros(3,F)];s.a=[0.];s.do=cv2.distanceTransform(s.o.astype(np.uint8),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)/K
    def put(s,m,c,a,j=.04):
        c=hexc(c) if isinstance(c,str) else c;s.c.append(np.clip(c*(1+s.r.uniform(-j,j)),0,1));s.a.append(a);s.L[m&s.o]=len(s.c)-1
    def shards(s,cx,cy,r1,rays,rings,amin=.20,amax=.50):
        """mảnh kính toả nan: mỗi nan cắt thành vài khúc lệch nhau"""
        n=len(rays);last=-1
        for k in range(n-1):
            t0,t1=math.radians(rays[k]),math.radians(rays[k+1]);off=s.r.uniform(-.16,.16,len(rings));R=[r1*.7]+[q*(1+o)+(k%2)*q*.13 for q,o in zip(rings,off)]+[1500]
            for q in range(len(R)-1):
                f=1+s.r.uniform(-.09,.09);p=[(cx+R[q]*math.cos(t0),cy+R[q]*math.sin(t0)),(cx+R[q+1]*math.cos(t0),cy+R[q+1]*math.sin(t0)),(cx+R[q+1]*f*math.cos(t1),cy+R[q+1]*f*math.sin(t1)),(cx+R[q]*(s.f if q else 1)*math.cos(t1),cy+R[q]*(s.f if q else 1)*math.sin(t1))];s.f=f
                c=s.r.choice([u for u in range(len(s.pal)) if u!=last]);last=c;a=s.r.uniform(amin,amax)*(1.25 if s.r.random()<.14 else 1);s.put(poly(p),s.pal[c],a)
    f=1.
    def rose(s,cx,cy,r0,n,pal,amul=1.):
        """hoa hồng: cánh đầu tròn mảnh, vành ngoài, lòng để trống cho hình"""
        R=np.hypot(X-cx,Y-cy);r2=r0*1.62;s.put(R<r2,s.pal[0],.10);s.put((R<r2)&(R>r2-r0*.10),'#fff1cf',.42*amul)
        for q in range(n):
            a=q*2*math.pi/n+math.pi/n;h=math.pi/n;ca,sa=math.cos(a),math.sin(a);x=(X-cx)*ca+(Y-cy)*sa;y=-(X-cx)*sa+(Y-cy)*ca;r1=r0*1.34;w1=r1*math.tan(h)*.84;ww=r0*math.tan(h)*.84+(w1-r0*math.tan(h)*.84)*np.clip((x-r0)/(r1-r0),0,1);m=(x>r0*.95)&(((x<r1)&(np.abs(y)<ww))|((x-r1)**2+y*y<w1*w1));s.put(m,pal[q%len(pal)],.40*amul)
        s.put(R<r0*1.04,'#fff1cf',.46*amul);s.put(R<r0*.965,pal[-1],.30*amul);s.M=R<r0*.965
    def pic(s,m,c,a=.62):s.put(m&s.M,c,a,.02)
def T(P,cx,cy,k=1.):return poly([(cx+x*k,cy+y*k) for x,y in P])
disc=lambda x,y,r:(X-x)**2+(Y-y)**2<r*r
mir=lambda P:[(-x,y) for x,y in P]
def finish(p,name,lw=1.6):
    L=p.L.copy();o=p.o;hole=o&(L==0)
    if hole.any():
        _,ix=cv2.distanceTransformWithLabels((L==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);src=np.zeros(ix.max()+1,np.int32);src[ix[L>0]]=L[L>0];L=np.where(hole,src[ix],L)
    n=len(p.c)
    # dải viền trong sát mép
    band=(p.do<9.5)&o;p.c.append(hexc('#fff6e2'));p.a.append(.26);L[band]=n;n+=1;L[~o]=0
    e=np.zeros((H,W),np.uint8);e[:,1:]|=L[:,1:]!=L[:,:-1];e[1:]|=L[1:]!=L[:-1];d=cv2.distanceTransform(1-e,cv2.DIST_L2,cv2.DIST_MASK_PRECISE)/K
    lut=np.stack(p.c);al=np.array(p.a,F);r=np.random.default_rng(7);st=np.choose(r.integers(0,len(STK),n)[L],STK);tx=r.uniform(-1,1,(n,2)).astype(F);g=((X-500)*tx[L][...,0]/260+(Y-p.cy)*tx[L][...,1]/90)
    col=lut[L];A=al[L]*(1+np.clip((st-.5)*.55,-.2,.26))*(1+np.clip(g,-.34,.34))
    # mép vát của từng mảnh: sáng ở cạnh hứng sáng
    sm=B(d,1.2);gx=cv2.Sobel(sm,cv2.CV_32F,1,0,ksize=3)/8*K;gy=cv2.Sobel(sm,cv2.CV_32F,0,1,ksize=3)/8*K;f=np.clip(gx*.5+gy*.8,-1,1);bev=np.exp(-((d-3.0)/2.0)**2)*np.clip(f,0,1);bdk=np.exp(-((d-2.6)/2.0)**2)*np.clip(-f,0,1)
    # vệt phản chiếu chéo
    u=(X*.80+(Y-p.cy)*1.);gl=sum(k*np.exp(-((u-c)/w)**2) for c,w,k in((p.g0,26,.17),(p.g0+58,8,.13),(p.g0+330,40,.10),(p.g0+392,9,.08)))*o
    W_=np.ones(3,F);S=bev*.40+gl;A=np.clip(A,0,.9);oa=A+S*(1-A);C=(col*A[...,None]+W_*(S*(1-A))[...,None])/np.maximum(oa,1e-4)[...,None];C=C*(1-bdk*.16)[...,None]
    # nét chì vàng nhạt
    rim=np.clip(1-np.abs(p.do-1.0)/1.15,0,1)*o;ln=np.clip((lw/2+.45-d)/.75,0,1)*o*(p.do>.6);ln=np.maximum(ln*.86,rim*.98);lc=hexc('#f6dfae')*(.80+.30*np.clip(1-(Y-p.y0)/p.h,0,1))[...,None];lc=np.clip(lc,0,1);sh=np.clip((lw/2+2.2-d)/2.2,0,1)*o*.20
    oa2=ln+oa*(1-ln);C=(lc*ln[...,None]+C*(oa*(1-ln)*(1-sh))[...,None])/np.maximum(oa2,1e-4)[...,None];A=oa2*B(o.astype(F),.7)
    im=np.dstack([C*A[...,None],A]);ys,xs=np.where(o);x0,x1,y0,y1=max(0,int(xs.min()/K)-2),1000,max(0,int(p.y0)-2),min(CH,int(math.ceil(p.y1))+2);x0,y0=int(x0),int(y0)
    im=im[int(y0*K):int(y1*K),int(x0*K):int(x1*K)];im=cv2.resize(im,(int((x1-x0)*U),int((y1-y0)*U)),interpolation=cv2.INTER_AREA);im[...,:3]/=np.maximum(im[...,3:],1e-4);cv2.imwrite(f'{OUT}/ui-v{name}.webp',(np.clip(im[...,[2,1,0,3]],0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86])
    Pc=np.vstack([p.P[:40:3],p.P[39:42],p.P[42::3],p.P[-1:]]) if len(p.P)>60 else np.vstack([p.P[:40:3],p.P[39:]]);idx=np.arange(len(Pc));cl=[[round(float((a-x0)/(x1-x0)*100),2),round(float((b-y0)/(y1-y0)*100),2)] for a,b in Pc[idx]];return dict(box=[round(x0/CW*100,3),round(y0/CH*100,3),round((x1-x0)/CW*100,3),round((y1-y0)/CH*100,3)],clip=[[min(100,a),b] for a,b in cl]),(im,x0,y0)
R={};I={}
def swords(p,x,y,k):
    for sx in(1,-1):
        r=math.radians(-47);u=(math.cos(r)*sx,math.sin(r));v=(-u[1],u[0]);q=lambda L:poly([(x+(u[0]*l+v[0]*w)*k,y+(u[1]*l+v[1]*w)*k) for l,w in L])
        p.pic(q([(-26,-5),(46,-5),(60,0),(-26,0)]),'#ffffff',.88);p.pic(q([(-26,0),(60,0),(46,5),(-26,5)]),'#c9d6f2',.80);p.pic(q([(-33,-16),(-26,-16),(-26,16),(-33,16)]),'#ffe2a0',.88);p.pic(q([(-50,-3.4),(-33,-3.4),(-33,3.4),(-50,3.4)]),'#e8a98a',.8);p.pic(disc(x+u[0]*-55*k,y+u[1]*-55*k,5.4*k),'#ffe2a0',.9)
def make(i,name,pal,seed,ro,rays,rings,draw,g0,rp,am=1.):
    p=Pane(i,pal,seed);p.g0=g0;cx,r0,n=ro;cy=p.cy;p.shards(cx,cy,r0*1.6,rays,rings);p.rose(cx,cy,r0,n,rp,am);draw(p,cx,cy,r0/62.);R[name],I[name]=finish(p,name);print(name,len(p.c),R[name]['box'],flush=True)
def d_ex(p,x,y,k):
    for a,b,c in((-90,-22,'#bcd6ff'),(-22,6,'#d6e8ff'),(6,26,'#eaf4ff'),(26,40,'#b8ecd6'),(40,90,'#9fdcc6')):p.pic((Y>y+a*k)&(Y<y+b*k+.5),c,.42)
    p.pic(disc(x+20*k,y-24*k,15*k),'#fff3c9',.9);p.pic(T([(-80,28),(-40,-20),(-20,4),(-6,28)],x,y,k),'#93b4ee',.62);p.pic(T([(-40,-20),(-30,-8),(-40,-2),(-50,-7)],x,y,k),'#ffffff',.85);p.pic(T([(-30,28),(4,-10),(24,10),(40,-4),(80,28)],x,y,k),'#a9c5f4',.60)
    for Q in([(-17,52),(-17,2),(-11,2),(-11,52)],[(17,52),(17,2),(11,2),(11,52)],[(-20,20),(-20,14),(20,14),(20,20)],[(-31,4),(-26,-6),(26,-6),(31,4)]):p.pic(T(Q,x,y,k),'#ff9d8e',.90)
def d_ar(p,x,y,k):
    for q in range(12):
        a,b=math.radians(q*30),math.radians(q*30+30);p.pic(poly([(x,y),(x+90*k*math.cos(a),y+90*k*math.sin(a)),(x+90*k*math.cos(b),y+90*k*math.sin(b))]),'#ffd3dc' if q%2 else '#f0c4ea',.34)
    swords(p,x,y+2*k,k*.98)
def d_to(p,x,y,k):
    for a,b,c in((-90,-34,'#b9b4ff'),(-34,-6,'#ccc3ff'),(-6,24,'#e2d6ff'),(24,90,'#f3e2ff')):p.pic((Y>y+a*k)&(Y<y+b*k+.5),c,.40)
    p.pic(disc(x+34*k,y-28*k,9.5*k),'#fff3c9',.9)
    for a,b,s in((-36,-32,6),(-46,-4,4.4),(44,4,4.4)):p.pic(T([(0,-1),(.28,-.28),(1,0),(.28,.28),(0,1),(-.28,.28),(-1,0),(-.28,-.28)],x+a*k,y+b*k,s*1.5*k),'#fff6d6',.95)
    for Q,c,a in(([(-28,70),(-26,30),(26,30),(28,70)],'#a99be8',.72),([(-34,33),(-24,22),(24,22),(34,33)],'#ffe2a0',.9),([(-19,22),(-18,-4),(18,-4),(19,22)],'#b8abf0',.72),([(-25,-2),(-17,-11),(17,-11),(25,-2)],'#ffe2a0',.9),([(-12,-11),(-11,-28),(11,-28),(12,-11)],'#c7bbf6',.74),([(-17,-26),(0,-56),(17,-26)],'#ffe9b8',.92)):p.pic(T(Q,x,y+4*k,k),c,a)
    for q,w,h in((46,6,12),(6,4.6,9)):p.pic(((np.abs(X-x)<w*k)&(Y>y+(4+q-h*.3)*k)&(Y<y+(4+q+h*.8)*k))|disc(x,y+(4+q-h*.3)*k,w*k),'#fffbe8',.95)
def d_tr(p,x,y,k):
    for r_,c,c2 in((62,'#c4f3de','#d8f8ea'),(46,'#fff6dc','#fdeec4'),(31,'#a8e8cc','#bdf0da'),(16,'#ffb3a6','#ff9d8e')):
        for q in range(8):
            a=(np.arctan2(Y-y,X-x)-math.radians(q*45-22.5))%(2*math.pi);p.pic(disc(x,y,r_*k)&(a<math.pi/4),c if q%2 else c2,.62)
def d_ra(p,x,y,k):
    for q in range(16):
        a,b=math.radians(q*22.5),math.radians(q*22.5+22.5);p.pic(poly([(x,y),(x+90*k*math.cos(a),y+90*k*math.sin(a)),(x+90*k*math.cos(b),y+90*k*math.sin(b))]),'#ffe6c4' if q%2 else '#e9d4ff',.26)
make(0,'ex',['#b4d6ff','#9fe6ee','#cbc6ff','#dff2ff','#acebd8'],4,(905,50,12),[112,128,141,152,162,171,180,190,202,217,236],[128,205,320,470],d_ex,700,['#bfe0ff','#d9d2ff','#c9f2ee','#dcecff'])
make(1,'ar',['#ffbccb','#f0b9ee','#ffd8b8','#ffeaee','#d9beff'],5,(880,60,14),[108,124,137,148,158,167,175,183,192,203,217,236],[140,225,345,500,680],d_ar,560,['#ffc9d4','#f0cbf0','#ffe0c4','#ffe6ec'])
make(2,'ra',['#ffe0a8','#ecccff','#ffc6d4','#fff4dd','#c4d3ff','#d8bcff'],9,(845,96,16),[100,114,127,138,148,157,165,172,179,186,194,203,213,225,240,258],[205,300,430,590,770],d_ra,330,['#ffe3b0','#e6d0ff','#ffd2dc','#d6e2ff'],1.)
make(3,'to',['#c5b9ff','#b3c9ff','#e9c4ff','#ece6ff','#ffcfe6'],6,(880,60,14),[124,143,157,168,177,185,193,202,212,223,236,252],[140,225,345,500,680],d_to,600,['#cfc4ff','#c6d6ff','#efd3ff','#ddd3ff'])
make(4,'tr',['#aff0d2','#dbf4b8','#aee6f0','#e6fbf0','#c4dbff'],7,(905,50,12),[124,143,158,170,180,189,198,208,219,232,248],[128,205,320,470],d_tr,760,['#bff0da','#dcf6c8','#c2ecee','#cdf4e6'])
json.dump(R,open(f'{OUT}/vitre.json','w'))
if len(sys.argv)>2:
    bg=cv2.imread(sys.argv[2])[...,::-1].astype(F)/255;h_,w_=bg.shape[:2];ch=h_-84;cw=int(ch*CW/CH);s=ch/CH;c=bg.copy();ox,oy=w_-cw,66
    m=np.zeros((h_,w_),F)
    for n_,(im,x0,y0) in I.items():
        q=cv2.resize(np.dstack([im[...,:3]*im[...,3:],im[...,3:]]),(int(im.shape[1]/U*s),int(im.shape[0]/U*s)),interpolation=cv2.INTER_AREA);yy,xx=int(oy+y0*s),int(ox+x0*s);hh,ww=min(q.shape[0],h_-yy),min(q.shape[1],w_-xx);q=q[:hh,:ww];bb=B(c[yy:yy+hh,xx:xx+ww],2.);k=(q[...,3:]>.02);z=np.where(k,np.clip(bb*1.12+.015,0,1),c[yy:yy+hh,xx:xx+ww]);c[yy:yy+hh,xx:xx+ww]=z*(1-q[...,3:])+q[...,:3]
    cv2.imwrite('/tmp/vit.png',(np.clip(c[...,::-1],0,1)*255).astype(np.uint8))
