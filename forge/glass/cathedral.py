"""cathedral.py: năm ô chọn chế độ bằng kính ghép chì nhà thờ. Nền kính ô trám, hoa hồng gothic, ánh sáng xuyên từ sau."""
import numpy as np,cv2,math,json,os,sys
from scipy import ndimage as nd
K=3;SC=2/3;CW=620;W,H=650*K,900*K;OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/glass';os.makedirs(OUT,exist_ok=True)
F=np.float32;Y,X=np.mgrid[0:H,0:W].astype(F)/K
hexc=lambda s:np.array([int(s.lstrip('#')[i:i+2],16) for i in(0,2,4)],F)/255
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s) if s<8 else cv2.resize(cv2.GaussianBlur(cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),s/4),(a.shape[1],a.shape[0]))
def noise(sx,sy,seed,w=W,h=H):
    r=np.random.default_rng(seed);return cv2.resize(r.random((max(2,int(h/sy))+3,max(2,int(w/sx))+3)).astype(F),(w,h),interpolation=cv2.INTER_CUBIC)
fbm=lambda s,seed:(noise(s,s,seed)+.5*noise(s/2,s/2,seed+1)+.25*noise(s/4,s/4,seed+2))/1.75
# thớ kính thổi tay: vệt chảy theo nhiều hướng, bọt li ti
rng=np.random.default_rng(11);STK=[]
for i in range(7):
    a=noise(520,26,50+i,W*2,H*2)*.55+noise(300,11,70+i,W*2,H*2)*.22+noise(150,150,90+i,W*2,H*2)*.23;M=cv2.getRotationMatrix2D((W,H),rng.uniform(0,180),1);M[:,2]-=[W/2,H/2];STK.append(cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT))
SEED=np.zeros((H,W),F)
for _ in range(2600):
    x,y=rng.integers(8,W-8),rng.integers(8,H-8);cv2.ellipse(SEED,(int(x),int(y)),(int(rng.integers(1,4)),1),float(rng.uniform(0,180)),0,360,float(rng.uniform(.3,1)),-1,cv2.LINE_AA)
RIP=fbm(30,140)*6+fbm(11,150)*1.6;RX=cv2.Sobel(RIP,cv2.CV_32F,1,0,ksize=5)/20;RY=cv2.Sobel(RIP,cv2.CV_32F,0,1,ksize=5)/20
AR=640;edge=lambda y:18+AR-math.sqrt(AR*AR-(y-450)**2);PH=173.6;GAP=8;CX=520;RI=70;RP=112
def poly(p,m=None):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(np.array(p,float)*K*16).astype(np.int32)],255,cv2.LINE_8,4);return m>0
disc=lambda x,y,r:(X-x)**2+(Y-y)**2<r*r
class Win:
    def __init__(s,i,pal,seed):
        s.y0=i*(PH+GAP);s.y1=s.y0+PH;s.c=(s.y0+s.y1)/2;s.o=poly([(edge(s.y0),s.y0),(690,s.y0),(690,s.y1),(edge(s.y1),s.y1)]);s.L=np.zeros((H,W),np.int32);s.col=[np.zeros(3,F)];s.g=[1.];s.r=np.random.default_rng(seed);s.pal=[hexc(q) for q in pal]
    def put(s,m,c,g=1.,j=.07):
        c=hexc(c) if isinstance(c,str) else c;s.col.append(np.clip(c*(1+s.r.uniform(-j,j)),0,1.6));s.g.append(g);s.L[m&s.o]=len(s.col)-1
    def quarry(s,qw=50,qh=66):
        """nền ô trám"""
        u=X/qw+(Y-s.c)/qh;v=X/qw-(Y-s.c)/qh;a=np.floor(u+.5).astype(int);b=np.floor(v+.5).astype(int);ids=(a+400)*1000+(b+400)
        for q in np.unique(ids[s.o]):
            m=(ids==q)&s.o
            if m.sum()<40:continue
            t=s.r.random();c=s.pal[0]*(1-t)+s.pal[1]*t
            if s.r.random()<.13:c=s.pal[2]
            s.put(m,c,1.,.10)
    def border(s,w=11,n=30):
        """dải viền kính nhỏ chạy quanh như cửa sổ nhà thờ"""
        d=cv2.distanceTransform(s.o.astype(np.uint8),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)/K;e0,e1=edge(s.y0),edge(s.y1);sl=(e1-e0)/PH;xl=e0+sl*(Y-s.y0);dl=(X-xl)/math.sqrt(1+sl*sl);dt=Y-s.y0;db=s.y1-Y;f=6.5
        k=np.argmin(np.stack([dl,dt,db]),0);D=np.minimum(np.minimum(dl,dt),db);band=(D>f-1)&(D<f+w)&s.o;ids=np.where(k==0,np.floor((Y-s.y0)/n)+1,np.where(k==1,np.floor(X/n)+100,np.floor(X/n)+200)).astype(int)
        for q in np.unique(ids[band]):
            m=band&(ids==q)
            if m.sum()<30:continue
            c=s.pal[3] if q%2 else s.pal[4];s.put(m,c,1.1,.09)
        s.D=D
    def rose(s,n=16):
        """hoa hồng gothic: cánh tròn đầu, hạt giữa các cánh, vành mảnh"""
        R=np.hypot(X-CX,Y-s.c);A=(np.degrees(np.arctan2(Y-s.c,X-CX))+360+180/n)%360;k=np.floor(A/(360/n)).astype(int);s.put((R<RP+16)&s.o&(s.D>17.5),s.pal[5],.9)
        ring=(R>RP+6)&(R<RP+16)&(s.D>17.5);kk=np.floor(A/(180/n)).astype(int)
        for q in range(2*n):s.put(ring&(kk==q),s.pal[4] if q%2 else s.pal[3],1.05,.12)
        s.put((R<RP+5.5)&(s.D>17.5),s.pal[5],.9)
        for q in range(n):
            a=math.radians(q*360/n);h=math.radians(180/n);r1=RP-14;w1=r1*math.tan(h)*.80;ca,sa=math.cos(a),math.sin(a);x=(X-CX)*ca+(Y-s.c)*sa;y=-(X-CX)*sa+(Y-s.c)*ca;ww=RI*math.tan(h)*.80+(w1-RI*math.tan(h)*.80)*np.clip((x-RI)/(r1-RI),0,1)
            m=(x>RI-4)&(((x<r1)&(np.abs(y)<ww))|((x-r1)**2+y*y<w1*w1));m&=(s.D>17.5);s.put(m,s.pal[6] if q%2 else s.pal[7],1.15,.08)
            s.put(m&(x>r1-26)&(np.abs(y)<w1*.42)&(x<r1+w1*.35),s.pal[8],1.25,.06)
            b=a+h;s.put(disc(CX+(RP-3)*math.cos(b),s.c+(RP-3)*math.sin(b),6.2)&(s.D>17.5),s.pal[8],1.2,.1)
        s.put(R<RI+1,s.pal[4],1.);s.M=R<RI-6;s.put(s.M,s.pal[9],1.05)
    def pic(s,m,c,g=1.):s.put(m&s.M,c,g,.05)
def render(p,name,hot):
    L=p.L.copy();o=p.o;hole=o&(L==0)
    if hole.any():
        _,ix=cv2.distanceTransformWithLabels((L==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);src=np.zeros(ix.max()+1,np.int32);src[ix[L>0]]=L[L>0];L=np.where(hole,src[ix],L)
    L[~o]=0;e=np.zeros((H,W),bool);e[:,1:]|=L[:,1:]!=L[:,:-1];e[1:]|=L[1:]!=L[:-1];inn=e&(cv2.erode(o.astype(np.uint8),np.ones((5,5)))>0);di=cv2.distanceTransform((~inn).astype(np.uint8),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)/K;do=cv2.distanceTransform(o.astype(np.uint8),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)/K
    fine=p.fine;wi=np.where(fine,.86,1.20).astype(F);wo=6.4
    J=np.zeros((H,W),np.uint8);k=np.sort(np.stack([L[:-1,:-1],L[1:,:-1],L[:-1,1:],L[1:,1:]]),0);J[:-1,:-1]=((np.diff(k,axis=0)!=0).sum(0)>=2)&(k[0]>0);dj=cv2.distanceTransform(1-J,cv2.DIST_L2,5)/K
    hi=np.sqrt(np.clip(1-(di/wi)**2,0,1))*wi;hj=np.sqrt(np.clip(1-(dj/(wi*1.28))**2,0,1))*wi*1.12;ho=np.interp(do,[0,.5,1.5,2.4,3.0,3.8,4.8,5.8,6.4,900],[0,1.6,2.9,3.0,2.0,1.9,2.6,2.0,0,0]).astype(F);h=np.maximum(np.maximum(hi,hj),ho);lead=np.clip(h*1.9,0,1);hh=B(h,1.1);gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)/8*K;gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)/8*K;nz=1/np.sqrt(gx*gx+gy*gy+1);lit=np.clip((gx*.55+gy*.66)*-1*nz*-1*0+((-gx)*(-.50)+(-gy)*(-.62)+.60)*nz,0,1.3)
    rim=ho>0;lc=np.where(rim[...,None],hexc('3a2c14')[None,None]+lit[...,None]**1.5*np.array([.86,.66,.36],F)+np.clip(lit-.80,0,1)[...,None]*np.array([2.2,2.0,1.5],F),np.array([.018,.020,.030],F)+lit[...,None]**2*np.array([.16,.155,.165],F)+np.clip(lit-.85,0,1)[...,None]*np.array([.9,.85,.75],F))
    n=len(p.col);lut=np.stack(p.col);gg=np.array(p.g,F);r=np.random.default_rng(5);stp=r.integers(0,len(STK),n);tl=r.uniform(-1,1,(n,2)).astype(F);br=r.uniform(.84,1.18,n).astype(F)
    st=np.choose(stp[L],STK);st=(st-.5)*1.5;tex=np.clip(1+st*.72,.35,1.75);cx=nd.mean(X,L,np.arange(n)).astype(F);cy=nd.mean(Y,L,np.arange(n)).astype(F);tilt=((X-cx[L])*tl[L][...,0]+(Y-cy[L])*tl[L][...,1])*.012;tex=tex*(1+np.clip(tilt,-.28,.28))*br[L]*gg[L]
    dd=np.clip(di-wi,0,99);edge_=(1-.42*np.exp(-dd/2.6))*(1-.60*np.exp(-np.clip(do-wo,0,99)/6.))
    hx,hy,hr=hot;gl=np.exp(-(((X-hx)/hr)**2+((Y-hy)/(hr*.92))**2));ray=.5+.5*np.sin((X*.62+Y*.40)*.045+np.sin(X*.011)*1.7);ray=B(ray.astype(F),10)
    base=lut[L]**2.0;soft=np.clip((X-p.tx0)/(p.tx1-p.tx0),0,1);soft=soft*soft*(3-2*soft)
    trans=base*tex[...,None]*edge_[...,None]
    # ánh phản mặt trước: gợn sóng rất nhẹ
    sp=np.clip(1-((RX+.10)**2+(RY+.16)**2)*22,0,1)**5
    res={}
    for nm in('d','l'):
        a,b_,c_=(.60,.62,.16) if nm=='d' else (1.02,1.35,.30)
        light=(a*(.55+.45*soft)+b_*gl+c_*ray*(.4+.6*soft));g=trans*light[...,None];lum=g.mean(2,keepdims=True);g=g*.90+lum*.10+SEED[...,None]*g*.8
        mx=g.max(2,keepdims=True)+1e-5;t=1-np.exp(-mx*(1.55 if nm=='d' else 1.75));g=g*(t/mx);g=g+(t-g)*(.06+.20*np.clip(t-.70,0,1));g=np.clip(g,0,1)**(1/2.05)
        g=g*np.array([1.,.985,.97],F);l2=g.mean(2,keepdims=True);g=l2+(g-l2)*(.88 if nm=='d' else .96)
        g=g+sp[...,None]*np.array([.75,.82,1.],F)*(.045 if nm=='d' else .06)
        im=g*(1-lead[...,None])+lc*(.80 if nm=='d' else 1.12)*lead[...,None]
        q=np.clip(g-.55,0,1)*(1-lead[...,None]);bl=B(q,5*K)*.5+B(q,16*K)*.5;im=im+bl*(.30 if nm=='d' else .80)
        al=B(o.astype(F),.8);res[nm]=np.dstack([np.clip(im,0,1),al])
    ys,xs=np.where(o);x0,x1,y0,y1=max(0,xs.min()-4),min(CW*K,xs.max()+5),max(0,ys.min()-4),min(H,ys.max()+5);ct=max(cv2.findContours(o.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len);ap=cv2.approxPolyDP(ct,2.0,True)[:,0]
    for nm,im in res.items():
        c=cv2.resize((im[y0:y1,x0:x1]*255+.5).astype(np.uint8),None,fx=SC,fy=SC,interpolation=cv2.INTER_AREA);cv2.imwrite(f'{OUT}/ui-g{name}{nm}.webp',cv2.cvtColor(c,cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_WEBP_QUALITY,86])
    return dict(box=[round(float(v),2) for v in(x0/K/CW*100,y0/H*100,(x1-x0)/K/CW*100,(y1-y0)/H*100)],clip=[[min(100,round((a-x0)/(x1-x0)*100,1)),round((b-y0)/(y1-y0)*100,1)] for a,b in ap.tolist()]),res
T=lambda pts,cx,cy,s=1.:poly([(cx+x*s,cy+y*s) for x,y in pts]);mir=lambda P:[(-x,y) for x,y in P]
R={};P_={}
def win(i,name,pal,seed,draw):
    p=Win(i,pal,seed);p.quarry();p.border();p.rose();p.fine=np.hypot(X-CX,Y-p.c)<RI-5;c=p.c;draw(p,c);p.tx0,p.tx1=edge(c)+40,CX-RP;R[name],P_[name]=render(p,name,(CX,c,150));print(name,len(p.col),flush=True)
# bảng màu: nền tối, nền sáng, điểm, viền a, viền b, sau hoa, cánh a, cánh b, hạt, lòng tranh
def d_ra(p,c):  # huy hiệu bảy cạnh với cánh
    for q in range(12):
        a=math.radians(q*30);b=math.radians(q*30+30);p.pic(poly([(CX,c),(CX+90*math.cos(a),c+90*math.sin(a)),(CX+90*math.cos(b),c+90*math.sin(b))]),'5c1a30' if q%2 else '742238')
    for Q,k in(([(-10,-14),(-34,-50),(-26,-10),(-12,4)],'f6d991'),([(-16,-8),(-58,-34),(-44,-2),(-14,10)],'e6b45a'),([(-16,4),(-60,2),(-38,20),(-12,22)],'f6d991'),([(-12,14),(-46,28),(-24,36),(-6,30)],'d79a44')):p.pic(T(Q,CX,c,.98),k,1.2);p.pic(T(mir(Q),CX,c,.98),k,1.2)
    H7=[(0,-34),(24,-21),(28,2),(20,20),(0,38),(-20,20),(-28,2),(-24,-21)];p.pic(T(H7,CX,c-2,1.05),'ffe9b4',1.25);p.pic(T(H7,CX,c-2,.76),'8a4fd0',1.1)
    for Q,k in(([(0,-20),(12,0),(0,0)],'e8d4ff'),([(0,-20),(-12,0),(0,0)],'c7a2ff'),([(0,24),(12,0),(0,0)],'a274ee'),([(0,24),(-12,0),(0,0)],'7d4fd2')):p.pic(T(Q,CX,c-2,.86),k,1.35)
def d_ex(p,c):  # núi, trăng, cổng đền
    for y0,y1,k in((-90,-34,'1c3f7e'),(-34,-14,'3c6cae'),(-14,8,'86aede')):p.pic((Y>c+y0)&(Y<c+y1),k)
    p.pic(disc(CX+22,c-28,16.5),'ffe9b0',1.25)
    p.pic(T([(-80,30),(-42,-22),(-22,2),(-6,30)],CX,c),'34598f');p.pic(T([(-42,-22),(-32,-9),(-42,-3),(-52,-8)],CX,c),'eef4ff',1.3);p.pic(T([(-30,30),(2,-12),(24,10),(40,-6),(80,30)],CX,c),'24447a');p.pic(T([(2,-12),(12,-2),(2,4),(-7,0)],CX,c),'dbe8fb',1.25)
    p.pic(Y>c+26,'1d5a52');p.pic((Y>c+40),'174a48');p.pic(T([(-9,64),(9,64),(4,26),(-4,26)],CX,c),'e6d3a0',1.2)
    for Q in([(-17,50),(-17,0),(-11,0),(-11,50)],[(17,50),(17,0),(11,0),(11,50)],[(-19,18),(-19,12.5),(19,12.5),(19,18)],[(-29,2),(-25,-7),(25,-7),(29,2)]):p.pic(T(Q,CX,c+4),'e2503c',1.3)
def d_ar(p,c):  # hai kiếm bắt chéo trên khiên
    for q in range(16):
        a=math.radians(q*22.5);b=math.radians(q*22.5+22.5);p.pic(poly([(CX,c),(CX+90*math.cos(a),c+90*math.sin(a)),(CX+90*math.cos(b),c+90*math.sin(b))]),'3f1230' if q%2 else '56183a')
    S=[(0,-40),(30,-30),(28,8),(0,42),(-28,8),(-30,-30)];p.pic(T(S,CX,c+1),'d9a95a',1.1)
    for Q,k in(([(0,-31),(22,-23),(21,4),(0,4)],'c03a4c'),([(0,-31),(-22,-23),(-21,4),(0,4)],'e0586a'),([(0,4),(21,4),(0,32)],'8d2238'),([(0,4),(-21,4),(0,32)],'b23348')):p.pic(T(Q,CX,c+1),k,1.05)
    for sx in(1,-1):
        r=math.radians(-47);u=(math.cos(r)*sx,math.sin(r));v=(-u[1],u[0]);Q=lambda L:poly([(CX+u[0]*l+v[0]*w,c+u[1]*l+v[1]*w) for l,w in L])
        p.pic(Q([(-26,-4.6),(48,-4.6),(60,0),(-26,0)]),'f2f6ff',1.25);p.pic(Q([(-26,0),(60,0),(48,4.6),(-26,4.6)]),'b7c8dc',1.2);p.pic(Q([(-33,-15),(-26,-15),(-26,15),(-33,15)]),'ffd678',1.4);p.pic(Q([(-50,-3.2),(-33,-3.2),(-33,3.2),(-50,3.2)]),'9a5a34',1.1);p.pic(disc(CX+u[0]*-54,c+u[1]*-54,5),'ffd678',1.4)
def d_to(p,c):  # tháp chuông, sao
    for y0,y1,k in((-90,-40,'1b1c52'),(-40,-10,'34307c'),(-10,20,'5c4aa6'),(20,90,'8a6cc8')):p.pic((Y>c+y0)&(Y<c+y1),k)
    p.pic(disc(CX+34,c-30,10),'fff3cf',1.6);p.pic(disc(CX+30,c-32,8.6),'34307c')
    for x,y,s in((-36,-34,6),(-46,-6,4),(44,2,4.5),(-24,-50,4)):p.pic(T([(0,-1),(.28,-.28),(1,0),(.28,.28),(0,1),(-.28,.28),(-1,0),(-.28,-.28)],CX+x,c+y,s*1.5),'fff0c0',1.6)
    for Q,k,g in(([(-30,70),(-28,30),(28,30),(30,70)],'46306e',1.),([(-34,33),(-24,22),(24,22),(34,33)],'f0c46c',1.3),([(-20,22),(-19,-4),(19,-4),(20,22)],'5a3f88',1.),([(-25,-2),(-17,-11),(17,-11),(25,-2)],'f0c46c',1.3),([(-13,-11),(-12,-28),(12,-28),(13,-11)],'6b4c9c',1.),([(-17,-26),(0,-58),(17,-26)],'f7d88c',1.35),([(0,-58),(17,-26),(0,-26)],'d39a4a',1.2)):p.pic(T(Q,CX,c+4),k,g)
    for y,w,h in((46,6.5,13),(6,5,9),(-17,3.4,6)):p.pic(((np.abs(X-CX)<w)&(Y>c+4+y-h*.3)&(Y<c+4+y+h*.8))|disc(CX,c+4+y-h*.3,w),'ffe9a6',1.7)
def d_tr(p,c):  # bia tập với hoa thị gió
    for r_,k,k2 in((66,'0f4a40','165a4c'),(50,'e9e2c0','d8d0a8'),(37,'2b7a62','359072'),(24,'f2ecce','ddd6b0'),(12,'d8503e','ee7258')):
        for q in range(8):
            a0=math.radians(q*45-22.5);a=(np.arctan2(Y-c,X-CX)-a0)%(2*math.pi);p.pic(disc(CX,c,r_)&(a<math.pi/4),k if q%2 else k2,1.15)
    for q in range(4):
        a=math.pi/2*q;ca,sa=math.cos(a),math.sin(a);p.pic(poly([(CX+ca*62,c+sa*62),(CX+ca*40-sa*5,c+sa*40+ca*5),(CX+ca*40+sa*5,c+sa*40-ca*5)]),'ffd678',1.4)
win(0,'ra',['5a2c10','7c4416','a8641e','c98a34','7a2a30','3c1622','e0a848','c27a2c','ffe39a','6a1f36'],3,d_ra)
win(1,'ex',['0e2a58','17407a','2a63a6','3f86c8','c9a254','0a1f44','3a86c6','2563a4','bfe6ff','2c5a9c'],4,d_ex)
win(2,'ar',['4c0f22','701a30','9c2a3e','c4445a','c9a254','2e0a1c','c23a4e','8f2238','ffc2b0','5a1830'],5,d_ar)
win(3,'to',['261a56','3c2a7c','5b42a6','8468cc','c9a254','180f3c','7a5cc8','533c9c','e2d0ff','34307c'],6,d_to)
win(4,'tr',['0b352e','124c40','1f7058','3a9a7c','c9a254','07241f','2f8c6e','1c6650','c8f4dc','0f4a40'],7,d_tr)
old=json.load(open('/home/claude/forge/glass/glass.json'));R.update({k:old[k] for k in('b1','b2','fr') if k in old});json.dump(R,open(f'{OUT}/glass.json','w'))
def comp(k):
    c=np.zeros((H,W,3),F)+np.array([.05,.06,.14],F)
    for n in P_:a=P_[n][k];c=c*(1-a[...,3:])+a[...,:3]*a[...,3:]
    return c
q=np.hstack([comp('d')[:,:CW*K],comp('l')[:,:CW*K]]);cv2.imwrite('/tmp/glass_prev.png',cv2.resize(cv2.cvtColor((q*255).astype(np.uint8),cv2.COLOR_RGB2BGR),(1520,1103),interpolation=cv2.INTER_AREA));print({k:v['box'] for k,v in R.items()})
