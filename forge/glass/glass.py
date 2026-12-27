import numpy as np, cv2, math, json, os, sys
K=3; SC=2/3; CW=620; W,H=650*K,900*K
rng=np.random.default_rng(7)
def noise(sx,sy,seed,w=W,h=H):
    r=np.random.default_rng(seed); a=r.random((max(2,int(h/sy))+3,max(2,int(w/sx))+3),np.float32)
    return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
def fbm(s,seed,w=W,h=H): return (noise(s,s,seed,w,h)+.5*noise(s/2,s/2,seed+1,w,h)+.25*noise(s/4,s/4,seed+2,w,h))/1.75
Y,X=np.mgrid[0:H,0:W].astype(np.float32)/K
# nét cắt tay: méo nhẹ toàn bộ bản vẽ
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

def stone(seed,tint):
    '''phiến đá đục tay: mặt gồ nhẹ, hạt nhám, vài đường nứt'''
    a=fbm(110,seed);b=fbm(34,seed+10);c=fbm(9,seed+20);d=noise(1.6,1.6,seed+30)
    h=a*13+b*3.0+c*.95+d*.42
    w=np.abs(fbm(150,seed+40)-.5+(c-.5)*.05);cr=np.exp(-(w/.0045)**2)*np.clip((fbm(170,seed+50)-.42)*7,0,1)
    h=h-cr*2.4;h=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.2)
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*K;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*K;nz=1/np.sqrt(gx*gx*1.7+gy*gy*1.7+1)
    lit=np.clip((-gx*-.55-gy*-.62)*-1.35*nz+.72*nz,0,1.5)
    col=np.array([.300,.305,.320],np.float32)*.72+tint*.34
    return col[None,None]*(lit*(.60+.52*(b*.5+c*.3+a*.2)))[...,None]*(1-.62*cr)[...,None]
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
    wob=0.
    wi=2.5; wo=6.2 if name[0] in 'bf' else 8.6
    # mối hàn ở chỗ ba đường chì gặp nhau
    J=np.zeros((H,W),np.uint8); a=L[:-1,:-1];b=L[1:,:-1];c=L[:-1,1:];d=L[1:,1:]
    k=np.sort(np.stack([a,b,c,d]),0); J[:-1,:-1]=((np.diff(k,axis=0)!=0).sum(0)>=2)&(k[0]>0)
    dj=cv2.distanceTransform(1-J,cv2.DIST_L2,5)/K
    hi=np.sqrt(np.clip(1-(di/wi)**2,0,1))*wi; q_=cv2.GaussianBlur(do,(0,0),1.7)/(wo*1.14); ho=np.where(q_<1,np.interp(q_,[0,.10,.30,.40,.60,.70,.90,1.],[0,.30,.78,.84,.84,.78,.30,0]),0).astype(np.float32)*wo*.80; hj=np.sqrt(np.clip(1-(dj/2.6)**2,0,1))*2.4
    h=np.maximum(np.maximum(hi,ho),hj); lead=np.clip(h*1.6,0,1)
    hh=cv2.GaussianBlur(h,(0,0),1.3); gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)/8*K; gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)/8*K
    nz=1/np.sqrt(gx*gx+gy*gy+1); lit=np.clip((-gx*-.55-gy*-.62)*-1*nz+.42*nz,0,1)
    sp=np.clip(lit*1.12,0,1)**4
    rim=(ho>0)[...,None]; lc=np.array([.050,.054,.066],np.float32)[None,None]+lit[...,None]*np.where(rim,np.array([.36,.29,.19],np.float32),np.array([.12,.118,.12],np.float32))+sp[...,None]*np.where(rim,np.array([.58,.48,.30],np.float32),np.array([.52,.45,.33],np.float32))
    # kính
    lut=np.zeros((L.max()+1,3),np.float32); stp=np.zeros(L.max()+1,np.int32); sh=np.zeros((L.max()+1,2),np.float32); r=np.random.default_rng(5)
    for q in range(1,len(lut)): lut[q]=p.col.get(q,np.zeros(3)); stp[q]=r.integers(6); sh[q]=r.uniform(-1,1,2)
    base=lut[L]; st=np.choose(stp[L],STK)
    tilt=(X/620-.5)*sh[L][...,0]+(Y/900-.5)*sh[L][...,1]
    dd=di-wi; grime=(1-.5*np.exp(-np.clip(dd,0,99)/5.))*(1-.72*np.exp(-np.clip(do-wo*1.14,0,99)/7.))
    st=st*.1+.45 if name[0]=='b' else st*.7+.15
    tex=(.72+.56*np.clip((st-.5)*1.9+.5,0,1))*(.9+(.05 if name[0]=='b' else .2)*(BUB-.5)*2)*grime*(1+tilt*.5)
    hx,hy,hr=hot; glow=np.exp(-(((X-hx)/hr)**2+((Y-hy)/hr)**2))
    g=base*tex[...,None]
    lum=g.mean(2,keepdims=True)
    gd=lum*.24+g*.76; on=np.power(np.clip(gd,0,None),.95)*(.86+.62*glow[...,None]); on=np.where(on>.72,.72+(1-np.exp(-(on-.72)*2.2))*.25,on)
    off=(lum*.4+g*.6)*(.5+.3*glow[...,None])+np.clip(st-.74,0,1)[...,None]*.12*np.array([.7,.8,1.],np.float32)
    if hasattr(p,'S'):
        sm=(p.S&o)[...,None];sk=stone(200+sum(map(ord,name)),p.tc)*(1-.55*np.exp(-np.clip(do-wo*1.14,0,99)/8.))[...,None]*(1-.40*np.exp(-np.clip(dd,0,99)/5.))[...,None]
        off=np.where(sm,sk*.80,off);on=np.where(sm,sk*(1.22+.45*glow[...,None]),on)
    res={}
    for nm,G in(('d',off),('l',on)):
        im=G*(1-lead[...,None])+lc*(1.0 if nm=='d' else 1.35)*lead[...,None]
        if nm=='l':
            bl=cv2.GaussianBlur(np.clip(G-.4,0,2)*(1-lead[...,None]),(0,0),9*K); im=im+bl*.42*(1-.25*lead[...,None])
        al=cv2.GaussianBlur((o&(do<wo*1.14)).astype(np.float32) if name=='fr' else o.astype(np.float32),(0,0),.8)
        res[nm]=np.dstack([np.clip(im,0,1),al])
    ys,xs=np.where(o); x0,x1,y0,y1=max(0,xs.min()-4),min(CW*K,xs.max()+5),max(0,ys.min()-4),min(H,ys.max()+5)
    # viền cắt thật (sau khi méo) để CSS cắt vùng bấm
    ct=max(cv2.findContours(o.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len); ap=cv2.approxPolyDP(ct,2.0,True)[:,0]
    for nm,im in res.items():
        c=cv2.resize((im[y0:y1,x0:x1]*255+.5).astype(np.uint8),None,fx=SC,fy=SC,interpolation=cv2.INTER_AREA); cv2.imwrite(f'{OUT}/ui-g{name}{nm}.webp',cv2.cvtColor(c,cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_WEBP_QUALITY,84])
    return dict(box=[round(float(v),2) for v in(x0/K/CW*100,y0/H*100,(x1-x0)/K/CW*100,(y1-y0)/H*100)],clip=[[min(100,round((a-x0)/(x1-x0)*100,1)),round((b-y0)/(y1-y0)*100,1)] for a,b in ap.tolist()]),res
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/glass'; os.makedirs(OUT,exist_ok=True)
def textdark(x0,x1,lo): return lambda cx,cy: lo+(1-lo)*min(1,max(0,(cx-x0)/(x1-x0)))

R={};S={}
CX=540; RI=84; RO=144; PH=173.6; GAP=8; SQ=.80; X9,Y9=X,Y
# mép trái thẳng đứng, thụt vào theo một cung tròn cân đối quanh ô giữa
AR=640
edge=lambda y:18+AR-math.sqrt(AR*AR-(y-450)**2)
def pane(i,cols,seed):
    """khuôn chung: kính trơn bên trái, hoa hồng mười sáu cánh bên phải, tâm và cỡ như nhau"""
    global X,Y
    X,Y=X9,Y9; y0=i*(PH+GAP); y1=y0+PH; cy=(y0+y1)/2
    p=Pane([(edge(y0),y0),(690,y0),(690,y1),(edge(y1),y1)])
    X,Y=(CX+(X9-CX)/SQ).astype(np.float32),(cy+(Y9-cy)/SQ).astype(np.float32)
    cs=[hexc(c) for c in cols]; R_=np.hypot(X-CX,Y-cy); A=np.floor((np.degrees(np.arctan2(Y-cy,X-CX))+360+11.25)%360/22.5).astype(np.int32)
    ids=np.where(R_>RO,99,np.where(R_<RI,98,A))
    p.field(ids,lambda u,cx,cy_:cs[2]*.42 if u==99 else cs[0] if u%2==0 else cs[1])
    p.D=R_<RI; p.cy=cy; p.S=R_>RO; p.tc=cs[2]; return p
def ng_(n,r,a0,x,y): return [(x+r*math.cos(math.radians(a0+360*i/n)),y+r*math.sin(math.radians(a0+360*i/n))) for i in range(n)]
def inner(p,m,c,g=1): p.put(m&p.D,c,g)
# đấu hạng: vương miện trên tấm ngũ giác
p=pane(0,['a87a34','7a5522','8a6228'],7); c=p.cy; inner(p,p.D,'5a3a14',1.1)
inner(p,poly(ng_(5,70,-90,CX,c+8)),'d9a84c'); inner(p,poly(ng_(5,56,-90,CX,c+8)),'4a1420',1.2)
for q in range(5):
    a=math.radians(-90+72*q); b=math.radians(-90+72*(q+1)); inner(p,poly([(CX,c+8),(CX+54*math.cos(a),c+8+54*math.sin(a)),(CX+54*math.cos(b),c+8+54*math.sin(b))]),['8a2234','6a1828','7a1e2e','5c1422','94283a'][q])
inner(p,poly([(CX-38,c+22),(CX-46,c-22),(CX-22,c-2),(CX,c-36),(CX+22,c-2),(CX+46,c-22),(CX+38,c+22)]),'f0c65c'); inner(p,poly([(CX-38,c+22),(CX+38,c+22),(CX+38,c+34),(CX-38,c+34)]),'c98f34')
for x,y in((-46,-26),(0,-40),(46,-26)): inner(p,disc(CX+x,c+y,6.5),'ffe9a8')
inner(p,disc(CX,c+8,8),'5ac8ff')
S['ra']=p; R['ra'],a5=render(p,(CX,c,170),'ra')
# khám phá: trăng, núi, cổng
p=pane(1,['235d7c','1b4766','1f4f6e'],1); c=p.cy
inner(p,p.D,'2f6f92'); inner(p,disc(CX+26,c-34,25),'f3e2b4')
inner(p,poly([(CX-96,c+34),(CX-40,c-34),(CX+4,c+12),(CX+34,c-10),(CX+96,c+40),(CX+96,c+99),(CX-96,c+99)]),'31507e'); inner(p,poly([(CX-40,c-34),(CX-19,c-12),(CX-40,c-2),(CX-60,c-10)]),'d5e3e8',.9)
inner(p,Y>c+36,'1f5449',.85)
for q in([(CX-21,c+58),(CX-21,c+6),(CX-13,c+6),(CX-13,c+58)],[(CX+13,c+58),(CX+13,c+6),(CX+21,c+6),(CX+21,c+58)],[(CX-24,c+26),(CX-24,c+19),(CX+24,c+19),(CX+24,c+26)],[(CX-36,c+9),(CX-32,c-3),(CX+32,c-3),(CX+36,c+9)]): inner(p,poly(q),'cf4a36')
S['ex']=p; R['ex'],a1=render(p,(CX,c,170),'ex')
# đấu trường: hai kiếm chéo
p=pane(2,['93303a','6f1f2e','7a2530'],2); c=p.cy; inner(p,p.D,'5a1826',1.1)
def sword(sx):
    r=math.radians(-45); u=(math.cos(r)*sx,math.sin(r)); v=(-u[1],u[0])
    T=lambda l,w:(CX+u[0]*l+v[0]*w,c+u[1]*l+v[1]*w)
    inner(p,poly([T(-40,-6.5),T(62,-6.5),T(76,0),T(-40,0)]),'e6ecef'); inner(p,poly([T(-40,0),T(76,0),T(62,6.5),T(-40,6.5)]),'9fb1c0')
    inner(p,poly([T(-48,-22),T(-39,-22),T(-39,22),T(-48,22)]),'dba94c'); inner(p,poly([T(-68,-4.5),T(-48,-4.5),T(-48,4.5),T(-68,4.5)]),'7c5a34'); inner(p,disc(*T(-72,0),7),'e8bd62')
sword(1); sword(-1)
S['ar']=p; R['ar'],a2=render(p,(CX,c,170),'ar')
# tháp
p=pane(3,['4d418a','393069','413877'],3); c=p.cy; inner(p,p.D,'7a68b4')
B='262342'; G_='d6a552'
for q,k in(([(CX-40,c+99),(CX-36,c+36),(CX+36,c+36),(CX+40,c+99)],B),([(CX-46,c+40),(CX-34,c+28),(CX+34,c+28),(CX+46,c+40)],G_),([(CX-26,c+28),(CX-24,c-8),(CX+24,c-8),(CX+26,c+28)],B),([(CX-34,c-5),(CX-23,c-16),(CX+23,c-16),(CX+34,c-5)],G_),([(CX-16,c-16),(CX-15,c-40),(CX+15,c-40),(CX+16,c-16)],B),([(CX-24,c-38),(CX,c-74),(CX+24,c-38)],G_)): inner(p,poly(q),k,1.25 if k==B else 1)
for wy,ww,hh in((c+62,9,16),(c+11,7,11),(c-27,4.5,7)): inner(p,((np.abs(X-CX)<ww)&(Y>wy-hh*.3)&(Y<wy+hh*.8))|disc(CX,wy-hh*.3,ww),'ffdc90')
S['to']=p; R['to'],a3=render(p,(CX,c,170),'to')
# luyện tập: bia tròn
p=pane(4,['2d6a53','20503f','265a48'],4); c=p.cy; inner(p,p.D,'1b4437')
for r_,k in((66,'dcd3ac'),(50,'35705b'),(34,'dcd3ac'),(18,'c04636')): inner(p,disc(CX,c,r_),k)
S['tr']=p; R['tr'],a4=render(p,(CX,c,170),'tr')
X,Y=X9,Y9
def button(name,cols,seed,ox):
    global S,X,Y,W,H
    X0,Y0=np.mgrid[0:H,0:W].astype(np.float32)[::-1]/K
    X,Y=X0,Y0
    p=Pane([(5,ox+5),(355,ox+5),(355,ox+90),(5,ox+90)])
    p.field(np.zeros((H,W),np.int32),mixp(cols,seed,.02)); r,im=render(p,(180,ox+20,240),name); return r
R['b1']=button('b1',['b08544'],5,40); R['b2']=button('b2',['27303f'],6,300)
R['fr']=button('fr',['0b1420'],7,560)
json.dump(R,open(f'{OUT}/glass.json','w'))
def comp(k):
    c=np.zeros((H,W,3),np.float32)+np.array([.03,.045,.08],np.float32)
    for a in(a5,a1,a2,a3,a4): c=c*(1-a[k][...,3:])+a[k][...,:3]*a[k][...,3:]
    return c
cv2.imwrite('/tmp/glass_prev.png',cv2.resize(cv2.cvtColor((np.hstack([comp('d')[:,:CW*K],comp('l')[:,:CW*K]])*255).astype(np.uint8),cv2.COLOR_RGB2BGR),(1240,900),interpolation=cv2.INTER_AREA)); print({k:v['box'] for k,v in R.items()}); None
