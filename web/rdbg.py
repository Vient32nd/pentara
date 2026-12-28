# nền và bóng cho tướng chưa lộ diện: mỗi bậc một nền riêng, bóng trọn người không chạm mép
import cv2,numpy as np,math
from PIL import Image
try: import cairocffi as cairo
except ImportError: import cairo
A='/home/claude/game3/art/'
W,H=640,960;cx,cy=W/2,H*.36;R=np.random.RandomState(4)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def g(x0,y0,sx,sy):return np.exp(-(((xx-x0)/sx)**2+((yy-y0)/sy)**2))
def fbm():
    o=np.zeros((H,W),np.float32);a=1
    for k in(4,8,16,32,64):o+=a*cv2.resize(R.rand(k*3//2,k).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);a*=.5
    return (o-o.min())/(o.max()-o.min())
sm=fbm();sm2=fbm()
# chùm sáng mềm toả từ sau lưng
an=np.arctan2(yy-cy,xx-cx);ray=np.zeros((H,W),np.float32)
for i in range(26):
    a=R.uniform(-math.pi,math.pi);w=R.uniform(.015,.06);d=np.abs((an-a+math.pi)%(2*math.pi)-math.pi);ray+=R.uniform(.25,1)*np.exp(-(d/w)**2)
rd=np.hypot(xx-cx,yy-cy);ray*=np.exp(-rd/330)*np.clip(rd/90,0,1)
# vòng ấn: hai vòng mảnh, vạch chia và sao năm cánh
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s);c.set_source_rgba(1,1,1,1);c.translate(cx,cy)
for r,w in((232,2.4),(216,1),(168,1.2)):c.set_line_width(w);c.arc(0,0,r,0,7);c.stroke()
for i in range(60):
    a=i*math.pi/30;r0=219 if i%5 else 212;c.set_line_width(1 if i%5 else 2.2);c.move_to(math.cos(a)*r0,math.sin(a)*r0);c.line_to(math.cos(a)*229,math.sin(a)*229);c.stroke()
P=[(math.sin(i*2*math.pi/5)*216,-math.cos(i*2*math.pi/5)*216) for i in range(5)];c.set_line_width(1.3)
for i in range(5):c.move_to(*P[i]);c.line_to(*P[(i+2)%5]);c.stroke()
for p in P:c.arc(*p,9,0,7);c.stroke()
rg=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[...,3].astype(np.float32)/255
rg=rg*.62+cv2.GaussianBlur(rg,(0,0),5)*1.5+cv2.GaussianBlur(rg,(0,0),16)*1.3
rg*=.35+.65*np.clip(sm*1.4-.1,0,1)
# sàn: bậc tròn phản sáng
fy=H*.91;fl=g(cx,fy,300,52)*.55+np.exp(-((np.hypot((xx-cx)/280,(yy-fy)/46)-1)/.035)**2)*.55+np.exp(-((np.hypot((xx-cx)/205,(yy-fy)/33)-1)/.04)**2)*.35
dust=np.zeros((H,W),np.float32)
for _ in range(90):cv2.circle(dust,(int(R.randint(W)),int(R.randint(H))),int(R.choice([1,1,1,2,3])),float(R.uniform(.2,1)),-1,cv2.LINE_AA)
dust=cv2.GaussianBlur(dust,(0,0),1.1)
key=g(cx,cy,215,270);wide=g(cx,cy+60,430,560)
# đúng màu bậc: bậc thường một màu, ba bậc cao dùng dải màu chuyển như chữ trong game
C=dict(N='#6f8cff',C='#b8ad98',R='#46a6ff',SR='#c063ff',SSR='#ffb52e',UR='#ff3f62',EX='#93dcf5 #cfeeff@.26 #f3a6e2@.5 #f8dc92@.74 #8aecc6',SX='#7b3dff #c79aff@.22 #e2c8ff@.38 #a24bff@.6 #ff8af0@.78 #7b3dff',GX='#ff8a5a #ffe08a@.22 #fff2cc@.42 #8adaff@.6 #c09aff@.78 #ffe6a8')
def field(t):
    P=[p.split('@') for p in t.split()];n=len(P);X=[float(p[1]) if len(p)>1 else (0 if i==0 else 1) for i,p in enumerate(P)];K=np.array([hx(p[0]) for p in P])
    u=np.clip(((xx/W-.5)*.80+(yy/H-.42)*.62)+.5+(sm2-.5)*.10,0,1);return np.stack([np.interp(u,X,K[:,q]) for q in range(3)],-1).astype(np.float32)
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
vig=np.clip(1.08-.62*((xx-cx)/(W*.62))**2-.5*((yy-H*.42)/(H*.66))**2,.12,1)
for k,t in C.items():
    a=field(t);m=a.max(-1,keepdims=True);sat=np.clip(m-(m-a)*1.18,0,1);b=sat**1.7*.30;o=np.zeros((H,W,3),np.float32)
    def L(m_,col,t_):
        global o;o=o+(m_*t_)[...,None]*col
    L(.55+.7*sm2,b,.9);L(wide*(.6+.55*sm),sat,.42);L(key*(.72+.42*sm),sat,.95);L(g(cx,cy,110,150),a*.6+.4,.32);L(ray,a*.7+.3,.42);L(rg,a*.6+.4,.5);L(fl,a*.7+.3,.6);L(dust,a*.5+.5,.6)
    o*=vig[...,None];pk=o.max(-1,keepdims=True);o=o*((1-np.exp(-(1.7 if k in("EX","SX","GX") else 1.3)*pk))/np.maximum(pk,1e-4)) # nén sáng mà không bạc màu
    Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save(A+f'rd-{k}.webp',quality=82)
if len(__import__('sys').argv)>1:raise SystemExit
# bóng: cắt sát người, đặt giữa khung 2:3 cao 90%
import glob,os
for f in glob.glob(A+'sil-*'):os.remove(f)
for n,i in enumerate(['drake','medusa','astoria','vesper','yama']):
    p=cv2.imread(f'/tmp/sil_{i}.png',-1);m=(p[...,3]>110).astype(np.uint8)*255;k,l,s,_=cv2.connectedComponentsWithStats(m);b=1+int(np.argmax(s[1:,4]))
    for j in range(1,k):
        if j!=b and s[j][4]<(4000 if i in('vesper','yama') else 700):m[l==j]=0
    ys,xs=np.where(m>0);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;z=min(864/(y1-y0),610/(x1-x0));w,h=int((x1-x0)*z),int((y1-y0)*z)
    r=lambda q:cv2.resize(q[y0:y1,x0:x1],(w,h),interpolation=cv2.INTER_CUBIC)
    mm=cv2.GaussianBlur(r(m),(0,0),1.2).astype(np.float32)/255;mm=np.clip((mm-.35)/.3,0,1);lu=cv2.GaussianBlur(r(cv2.cvtColor(p[...,:3],cv2.COLOR_BGR2GRAY)),(0,0),2).astype(np.float32)/255
    M=np.zeros((H,W),np.float32);U=M.copy();ox,oy=(W-w)//2,int(H*.955)-h;M[oy:oy+h,ox:ox+w]=mm;U[oy:oy+h,ox:ox+w]=lu
    rim=np.clip((1-cv2.GaussianBlur(M,(0,0),3.4))*1.7,0,1)*M*np.linspace(1,.15,H)[:,None]
    v=np.clip(6+20*U+150*rim,0,255);Image.fromarray(np.dstack([v,v,np.clip(v+5,0,255),M*255]).astype(np.uint8),'RGBA').save(A+f'sil-{n}.webp',quality=80);print(i,w,h)
