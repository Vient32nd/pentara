import numpy as np, cv2, math, json, os, sys
K=3; SC=2/3; CW=620; W,H=650*K,900*K
rng=np.random.default_rng(7)
def noise(sx,sy,seed,w=W,h=H):
    r=np.random.default_rng(seed); a=r.random((max(2,int(h/sy))+3,max(2,int(w/sx))+3),np.float32)
    return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
def fbm(s,seed,w=W,h=H): return (noise(s,s,seed,w,h)+.5*noise(s/2,s/2,seed+1,w,h)+.25*noise(s/4,s/4,seed+2,w,h))/1.75
Y,X=np.mgrid[0:H,0:W].astype(np.float32)/K
# nét cắt tay: méo nhẹ toàn bộ bản vẽ
X=X+(fbm(150,3)-.5)*9; Y=Y+(fbm(150,9)-.5)*9
def poly(p):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.array(p,float)*K*16).astype(np.int32)],255,cv2.LINE_8,4)
    # méo cùng trường nhiễu
    return cv2.remap(m,X*K,Y*K,cv2.INTER_NEAREST)>0
def disc(cx,cy,r): return (X-cx)**2+(Y-cy)**2<r*r
def bins(v,edges): return np.digitize(v,edges).astype(np.int32)
def rays(cx,cy,ang): return bins(np.degrees(np.arctan2(Y-cy,X-cx)),ang)
def rings(cx,cy,rs): return bins(np.hypot(X-cx,Y-cy),rs)
def hexc(s): s=s.lstrip('#'); return np.array([int(s[i:i+2],16) for i in(0,2,4)],np.float32)/255

class Pane:
    def __init__(s,out): s.o=poly(out); s.out=out; s.lab=np.zeros((H,W),np.int32); s.col={}; s.n=1
    def field(s,ids,pal,mask=None,dark=None):
        """nền: mỗi ô chì một màu lấy từ bảng màu; dark(x,y)->hệ số tối"""
        m=s.o if mask is None else (s.o&mask)
        for u in np.unique(ids[m]):
            q=m&(ids==u)
            if q.sum()<260: continue
            s.n+=1; s.lab[q]=s.n; cy,cx=np.argwhere(q).mean(0)/K
            c=pal(u,cx,cy); s.col[s.n]=c*(dark(cx,cy) if dark else 1)
    def put(s,m,c,g=1):
        s.n+=1; s.lab[m&s.o]=s.n; s.col[s.n]=hexc(c)*g
    def P(s,p,c,g=1): s.put(poly(p),c,g)

def mixp(cols,seed,j=.16):
    cs=[hexc(c) for c in cols]; r=np.random.default_rng(seed); mem={}
    def f(u,cx,cy):
        if u not in mem: mem[u]=cs[r.integers(len(cs))]*(1+r.uniform(-j,j))
        return mem[u]
    return f

STK=[]
for i in range(6):
    a=noise(420,34,50+i,W*2,H*2)*.5+noise(260,15,70+i,W*2,H*2)*.2+cv2.resize(fbm(120,95+i),(W*2,H*2))*.3
    M=cv2.getRotationMatrix2D((W,H),rng.uniform(0,180),1); M[:,2]-=[W/2,H/2]
    STK.append(cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT))
BUB=fbm(26,90)

def render(p,hot,name):
    L=p.lab.copy(); o=p.o
    # ô quá nhỏ còn sót: lấy nhãn gần nhất
    hole=(o&(L==0)).astype(np.uint8)
    if hole.any():
        _,ix=cv2.distanceTransformWithLabels((L==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
        src=np.zeros(ix.max()+1,np.int32); src[ix[L>0]]=L[L>0]; L=np.where(hole>0,src[ix],L)
    L[~o]=0
    e=np.zeros((H,W),bool); d1=L[:,1:]!=L[:,:-1]; d2=L[1:]!=L[:-1]; e[:,1:]|=d1; e[1:]|=d2
    inn=e&(cv2.erode(o.astype(np.uint8),np.ones((5,5)))>0)
    di=cv2.distanceTransform((~inn).astype(np.uint8),cv2.DIST_L2,5)/K
    do=cv2.distanceTransform(o.astype(np.uint8),cv2.DIST_L2,5)/K
    wob=(fbm(40,120)-.5)
    wi=2.5+wob*1.5; wo=(4.2+wob*1.0) if name[0]=='b' else 6.2+wob*2.2
    # mối hàn ở chỗ ba đường chì gặp nhau
    J=np.zeros((H,W),np.uint8); a=L[:-1,:-1];b=L[1:,:-1];c=L[:-1,1:];d=L[1:,1:]
    k=np.sort(np.stack([a,b,c,d]),0); J[:-1,:-1]=((np.diff(k,axis=0)!=0).sum(0)>=2)&(k[0]>0)
    dj=cv2.distanceTransform(1-J,cv2.DIST_L2,5)/K
    hi=np.sqrt(np.clip(1-(di/wi)**2,0,1))*wi; ho=np.sqrt(np.clip(1-((do-wo*.35)/wo)**2,0,1))*wo*(do<wo*1.35); hj=np.sqrt(np.clip(1-(dj/4.6)**2,0,1))*4.2
    h=np.maximum(np.maximum(hi,ho),hj); lead=np.clip(h*1.6,0,1)
    hh=cv2.GaussianBlur(h+fbm(9,140)*.5,(0,0),1.2); gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)/8*K; gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)/8*K
    nz=1/np.sqrt(gx*gx+gy*gy+1); lit=np.clip((-gx*-.55-gy*-.62)*-1*nz+.45*nz,0,1)
    sp=np.clip(lit,0,1)**5
    lc=np.array([.052,.056,.068],np.float32)[None,None]+lit[...,None]*np.array([.12,.118,.12],np.float32)+sp[...,None]*np.array([.62,.5,.32],np.float32)
    # kính
    lut=np.zeros((L.max()+1,3),np.float32); stp=np.zeros(L.max()+1,np.int32); sh=np.zeros((L.max()+1,2),np.float32); r=np.random.default_rng(5)
    for q in range(1,len(lut)): lut[q]=p.col.get(q,np.zeros(3)); stp[q]=r.integers(6); sh[q]=r.uniform(-1,1,2)
    base=lut[L]; st=np.choose(stp[L],STK)
    tilt=(X/620-.5)*sh[L][...,0]+(Y/900-.5)*sh[L][...,1]
    dd=np.minimum(di-wi,do-wo); grime=1-.55*np.exp(-np.clip(dd,0,99)/5.)
    st=st*.4+.3 if name[0]=='b' else st
    tex=(.72+.56*np.clip((st-.5)*1.9+.5,0,1))*(.9+.24*(BUB-.5)*2)*grime*(1+tilt*.5)
    hx,hy,hr=hot; glow=np.exp(-(((X-hx)/hr)**2+((Y-hy)/hr)**2))
    g=base*tex[...,None]
    lum=g.mean(2,keepdims=True)
    gd=lum*.24+g*.76; on=np.power(np.clip(gd,0,None),.95)*(.86+.62*glow[...,None]); on=np.where(on>.72,.72+(1-np.exp(-(on-.72)*2.2))*.25,on)
    off=(lum*.4+g*.6)*(.5+.3*glow[...,None])+np.clip(st-.74,0,1)[...,None]*.12*np.array([.7,.8,1.],np.float32)
    res={}
    for nm,G in(('d',off),('l',on)):
        im=G*(1-lead[...,None])+lc*(1.0 if nm=='d' else 1.35)*lead[...,None]
        if nm=='l':
            bl=cv2.GaussianBlur(np.clip(G-.4,0,2)*(1-lead[...,None]),(0,0),9*K); im=im+bl*.42*(1-.25*lead[...,None])
        al=cv2.GaussianBlur(o.astype(np.float32),(0,0),.8)
        res[nm]=np.dstack([np.clip(im,0,1),al])
    ys,xs=np.where(o); x0,x1,y0,y1=max(0,xs.min()-4),min(CW*K,xs.max()+5),max(0,ys.min()-4),min(H,ys.max()+5)
    # viền cắt thật (sau khi méo) để CSS cắt vùng bấm
    ct=max(cv2.findContours(o.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len); ap=cv2.approxPolyDP(ct,5.0,True)[:,0]
    for nm,im in res.items():
        c=cv2.resize((im[y0:y1,x0:x1]*255+.5).astype(np.uint8),None,fx=SC,fy=SC,interpolation=cv2.INTER_AREA); cv2.imwrite(f'{OUT}/ui-g{name}{nm}.webp',cv2.cvtColor(c,cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_WEBP_QUALITY,84])
    return dict(box=[round(float(v),2) for v in(x0/K/CW*100,y0/H*100,(x1-x0)/K/CW*100,(y1-y0)/H*100)],clip=[[min(100,round((a-x0)/(x1-x0)*100,1)),round((b-y0)/(y1-y0)*100,1)] for a,b in ap.tolist()]),res
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/glass'; os.makedirs(OUT,exist_ok=True)
def textdark(x0,x1,lo): return lambda cx,cy: lo+(1-lo)*min(1,max(0,(cx-x0)/(x1-x0)))

R={};S={}
# ===== KHÁM PHÁ: trăng, núi, đường lên cổng
p=Pane([(212,4),(690,4),(690,322),(344,300),(66,262),(104,150)])
sky=rays(478,96,[-168,-150,-128,-96,-60,-22,8,30,58,88,112,132,149,163,174])*10+rings(478,96,[92,150,226,318])
p.field(sky,mixp(['1d4a63','235a73','173a55','2b6a7e','1f4f6e','274b78'],11),dark=textdark(150,420,.34))
p.put(disc(478,96,58),'f3e2b4'); p.put(disc(478,96,58)&disc(505,78,52),'fbf1d2')
p.P([(250,240),(306,176),(338,190),(376,132),(420,184),(452,172),(520,236),(690,214),(690,330),(230,330)],'33507c',.8)
p.P([(376,132),(420,184),(398,196),(384,180),(362,200),(338,190)],'c9dbe2',.85)
p.P([(500,240),(560,150),(596,186),(690,150),(690,330),(470,330)],'2c3f6b',.85); p.P([(560,150),(596,186),(574,200),(556,184),(538,190)],'c9dbe2',.8)
p.P([(60,300),(60,246),(190,236),(310,252),(420,232),(520,262),(690,244),(690,340),(60,340)],'1c4a44',.62)
p.P([(420,340),(446,296),(424,272),(452,250),(474,252),(456,272),(492,298),(500,340)],'dcb56a',.92)
p.P([(436,254),(436,206),(445,206),(445,254)],'b5402f');p.P([(483,254),(483,206),(492,206),(492,254)],'b5402f');p.P([(422,208),(426,194),(502,194),(506,208)],'c94b35');p.P([(434,226),(434,218),(494,218),(494,226)],'b5402f')
S['ex']=p; R['ex'],a1=render(p,(478,120,210),'ex')
# ===== ĐẤU TRƯỜNG: hai lưỡi kiếm chéo, tia nổ quanh điểm chạm
p=Pane([(63,273),(344,312),(690,334),(690,566),(300,556),(14,520),(40,392)])
cx,cy=468,446
bg=rays(cx,cy,[-176,-160,-138,-118,-92,-70,-48,-24,-6,20,44,70,96,116,140,162])*10+rings(cx,cy,[74,158,268])
p.field(bg,mixp(['7d1f28','96272b','681a2b','a8372c','5c1830','8a2433'],23),dark=textdark(120,400,.3))
def sword(px,py,ang,fl=1):
    a=math.radians(ang); u=(math.cos(a),math.sin(a)); v=(-u[1]*fl,u[0]*fl)
    T=lambda l,w:(px+u[0]*l+v[0]*w,py+u[1]*l+v[1]*w)
    p.P([T(-92,-9),T(96,-7),T(128,2),T(-92,0)],'dfe6ea'); p.P([T(-92,0),T(128,2),T(98,9),T(-92,10)],'8fa3b4')
    p.P([T(-104,-34),T(-96,-36),T(-90,-10),T(-90,10),T(-97,36),T(-105,33),T(-102,0)],'e0b050')
    p.P([T(-142,-5),T(-104,-6),T(-104,6),T(-142,6)],'3a2434',1.5); p.put(disc(*T(-149,0),9),'e8bd62')
sword(cx-6,cy+4,-38,1); sword(cx+4,cy+2,-142,-1)
q=[(cx+math.cos(t*math.pi/4+.2)*(30 if t%2==0 else 12),cy-6+math.sin(t*math.pi/4+.2)*(30 if t%2==0 else 12)) for t in range(8)]; p.P(q,'fff0c4',1.05)
S['ar']=p; R['ar'],a2=render(p,(cx,cy-6,190),'ar')
# ===== THÁP: ô quả trám, tháp nhiều tầng, cửa sổ sáng
p=Pane([(18,531),(300,567),(690,577),(690,722),(360,734),(58,752),(34,640)])
q1=bins(X*.62+Y,np.arange(200,1500,44)); q2=bins(X*.62-Y,np.arange(-1000,900,44))
p.field(q1*100+q2,mixp(['3a3168','463a78','2f2b5c','54407f','34386f','5b4a86'],31),dark=textdark(120,400,.34))
p.put(disc(505,640,74)&(Y<760),'6f5a9c',.95)
tx=505
p.P([(tx-46,760),(tx-40,690),(tx+40,690),(tx+46,760)],'1d1c33',1.3)
p.P([(tx-50,692),(tx-36,678),(tx+36,678),(tx+50,692)],'c79a4c')
p.P([(tx-30,679),(tx-27,644),(tx+27,644),(tx+30,679)],'26243f',1.3)
p.P([(tx-37,646),(tx-24,633),(tx+24,633),(tx+37,646)],'c79a4c')
p.P([(tx-18,634),(tx-16,608),(tx+16,608),(tx+18,634)],'2e2b4c',1.3)
p.P([(tx-25,610),(tx,570),(tx+25,610)],'d9ab58')
for wx,wy,ww,hh in((tx,732,9,24),(tx-23,730,6,17),(tx+23,730,6,17),(tx,666,7,16),(tx,625,5,11)):
    p.put(((np.abs(X-wx)<ww)&(Y>wy-hh*.4)&(Y<wy+hh*.6))|disc(wx,wy-hh*.4,ww),'ffd98a',1.08)
S['to']=p; R['to'],a3=render(p,(505,650,170),'to')
# ===== LUYỆN TẬP: bia tròn đồng tâm, một mũi tên
p=Pane([(62,763),(362,745),(690,733),(690,868),(470,886),(196,872),(92,846)])
cx,cy=498,806
bg=rays(cx,cy,[-170,-146,-120,-88,-58,-28,4,34,66,98,126,154,172])*10+rings(cx,cy,[62,130,230,330])
p.field(bg,mixp(['1f4a3c','28594a','183d38','336650','234f52','2b5b41'],41),dark=textdark(150,420,.34))
for r_,c in((58,'d8cfa8'),(44,'37705c'),(30,'d8cfa8'),(16,'b23f33')): p.put(disc(cx,cy,r_),c)
p.P([(cx-4,cy+1),(cx+4,cy-4),(cx+92,cy-52),(cx+95,cy-47)],'e9d9a6')
p.P([(cx+80,cy-46),(cx+100,cy-72),(cx+128,cy-84),(cx+112,cy-60)],'c94b35');p.P([(cx+82,cy-42),(cx+112,cy-60),(cx+128,cy-52),(cx+104,cy-36)],'e07a4a')
S['tr']=p; R['tr'],a4=render(p,(cx,cy,150),'tr')

def button(name,cols,seed,ox):
    global S,X,Y,W,H
    X0,Y0=np.mgrid[0:H,0:W].astype(np.float32)[::-1]/K
    X=X0+(fbm(70,33+seed)-.5)*3.2; Y=Y0+(fbm(70,39+seed)-.5)*3.2
    p=Pane([(5,ox+6),(150,ox+4),(352,ox+7),(355,ox+88),(200,ox+91),(4,ox+89)])
    p.field(np.zeros((H,W),np.int32),mixp(cols,seed,.02)); r,im=render(p,(180,ox+20,240),name); return r
R['b1']=button('b1',['b08544'],5,40); R['b2']=button('b2',['27303f'],6,300)
json.dump(R,open(f'{OUT}/glass.json','w'))
def comp(k):
    c=np.zeros((H,W,3),np.float32)+np.array([.03,.045,.08],np.float32)
    for a in(a1,a2,a3,a4): c=c*(1-a[k][...,3:])+a[k][...,:3]*a[k][...,3:]
    return c
cv2.imwrite('/tmp/glass_prev.png',cv2.resize(cv2.cvtColor((np.hstack([comp('d')[:,:CW*K],comp('l')[:,:CW*K]])*255).astype(np.uint8),cv2.COLOR_RGB2BGR),(1240,900),interpolation=cv2.INTER_AREA)); print({k:v['box'] for k,v in R.items()}); None
