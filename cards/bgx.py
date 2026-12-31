# nền riêng cho 4 tướng mới
import numpy as np,cv2,cairocffi as cairo,math,sys
sys.path.insert(0,'/home/claude/cards');import comp
W,H=840,1120;TAU=2*math.pi;rg=np.random.default_rng
hx=lambda h:(np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255)**2.2
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def mk(fn):
    s=cairo.ImageSurface(cairo.FORMAT_A8,W,H);c=cairo.Context(s);c.set_source_rgba(1,1,1,1);c.set_line_join(cairo.LINE_JOIN_ROUND);fn(c);s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(H,s.get_stride())[:,:W].astype(np.float32)/255
gb=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def poly(P):
    def f(c):
        c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.fill()
    return f
def noise(seed,s=(5,7),o=5):
    g=rg(seed);n=np.zeros((H,W),np.float32);k=1
    for i in range(o):n+=k*cv2.resize(g.random((s[1]*2**i,s[0]*2**i)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);k*=.5
    n-=n.min();return n/n.max()
def spr(h,x,y0,hh):
    im=cv2.imread(f'/tmp/{h}_wide.png').astype(np.float32);d=np.abs(im-im[4,4]).max(-1);a=(cv2.GaussianBlur((d>14).astype(np.float32),(3,3),0));yy=np.where(a.max(1)>.5)[0];k=hh/(yy[-1]-yy[0]);M=np.float32([[k,0,x-im.shape[1]/2*k],[0,k,y0-yy[-1]*k]])
    r=cv2.warpAffine(np.dstack([im/255,a]),M,(W,H),flags=cv2.INTER_CUBIC);m=np.clip(r[...,3],0,1);l=np.clip(r[...,:3].mean(-1),0,1)**1.6;return m,l*m
class I:
    def __init__(s,top,bot):t=(Y/H)[...,None];s.a=hx(top)*(1-t)+hx(bot)*t
    def add(s,m,c,k=1.):s.a=s.a+m[...,None]*hx(c)*k;return s
    def over(s,m,c,k=1.):s.a=s.a*(1-m[...,None]*k)+m[...,None]*hx(c)*k;return s
    def glow(s,x,y,r,c,k):return s.add(np.exp(-((X-x)**2+(Y-y)**2)/(r*r)),c,k)
    def neon(s,m,c,k=1.,g=10):s.add(m,'#ffffff',k*.6);return s.add(gb(m,g)*3+gb(m,g*4)*4,c,k)
    def stars(s,n,seed,c='#ffffff'):
        g=rg(seed);m=np.zeros((H,W),np.float32)
        for _ in range(n):cv2.circle(m,(int(g.integers(W)),int(g.integers(H))),int(g.random()<.06)+(1 if g.random()<.3 else 0),float(g.uniform(.2,1)),-1,cv2.LINE_AA)
        return s.add(m+gb(m,3),c,1.4)
    def save(s,n):
        if n not in('evander','caelan','orion','bodhi','valen','kestra','balgor'):vg=1-.55*np.clip(np.hypot((X-420)/560,(Y-430)/760),0,1.2)**2;s.a=np.clip(s.a,0,4)*vg[...,None];l=s.a.mean(-1,keepdims=True);s.a=np.clip(l+(s.a-l)*1.18,0,4)**1.28
        o=np.zeros((H,W,4),np.float16);o[...,:3]=s.a[::-1];o[...,3]=1;open(comp.D+f'BG{n}_0.bin','wb').write(o.tobytes());v=np.clip(s.a,0,1)**(1/2.2);cv2.imwrite(f'/tmp/bg_{n}.jpg',(v[...,::-1]*255).astype(np.uint8))
def evander():
    b=I('#04242c','#0a5a60');b.glow(420,430,420,'#3ae0d8',.55);b.a*=(.55+.6*noise(3))[...,None]
    # sảnh gương tròn: gương cao xếp vòng, xa nhỏ gần lớn, trong gương là bóng người
    L=[(math.sin(t)*1.0,math.cos(t),t) for t in np.arange(11)/11*TAU+.28]
    for sx,cz,t in sorted(L,key=lambda q:q[1]):
        d=(cz+1)/2;w=(46+74*d)*(.45+.55*abs(math.cos(t)));h=360+420*d;x=420+sx*(330+110*d);y=640+130*d;P=[(x,y-h),(x+w,y-h*.80),(x+w,y),(x-w,y),(x-w,y-h*.80)]
        m=mk(poly(P));g=np.clip((X-x+w)/(2*w),0,1)
        b.over(m,'#021418',.80);b.add(m*(.25+.75*np.abs(g-.35))*(.5+.5*noise(int(t*9)+4)),'#2aa8b0',.55*(.5+d*.6))
        hh=h*.62
        f,l=spr('evander',x,y-6,h*.70);f=f*m;l=l*m
        b.over(gb(f,1+1.5*(1-d)),'#021a20',.92);b.add(gb(l,1),'#7af4f0',2.4*(.4+.6*d));b.add(np.clip(gb(f,8)-f*.9,0,1)*m,'#5af0ea',.5)
        e=mk(lambda c:(c.set_line_width(2+3*d),c.move_to(*P[0]),[c.line_to(*p) for p in P[1:]],c.close_path(),c.stroke()));b.neon(e,'#5af0ea',.40*(.4+d*.6),6)
    fl=np.clip((Y-770)/350,0,1);b.a*=(1-.55*fl)[...,None]
    for r in(.35,.6,.9):b.neon(mk(lambda c:(c.translate(420,880),c.scale(1,.24),c.set_line_width(5),c.arc(0,0,460*r,0,TAU),c.stroke())),'#4ae0d8',.45,5)
    b.stars(120,2,'#bffcff');b.save('evander')
def caelan():
    b=I('#0a0628','#2a1060');n=noise(7);b.add(n**2,'#7a4aff',.55);b.add(noise(9)**3,'#ff5ac8',.45);b.stars(420,5,'#e8dcff')
    g=rg(4);pts=[]
    y=-30;x=640.
    while y<1160:pts.append((x,y));y+=g.uniform(50,95);x+=g.uniform(-95,42)
    wd=[8+70*math.exp(-((p[1]-470)/330)**2) for p in pts];Pl=[(p[0]-w*g.uniform(.6,1.1),p[1]) for p,w in zip(pts,wd)]+[(p[0]+w*g.uniform(.6,1.1),p[1]+g.uniform(-14,14)) for p,w in reversed(list(zip(pts,wd)))]
    m=mk(poly(Pl));b.add(gb(m,60),'#9a5aff',1.6);b.add(gb(m,16),'#d8b0ff',1.2);b.over(m,'#ffffff',.92);b.over(gb(mk(poly([(p[0]*.97+12,p[1]) for p in Pl])),2)*m,'#c8a0ff',.55)
    def br(c):
        for i,p in enumerate(pts[1:-1]):
            for s in(-1,1):
                x,y=p;c.set_line_width(4.5);c.move_to(x,y);a=(0 if s>0 else math.pi)+g.uniform(-.6,.6)
                for k in range(int(g.integers(3,6))):x+=math.cos(a)*g.uniform(30,70);y+=math.sin(a)*g.uniform(30,70);a+=g.uniform(-.7,.7);c.line_to(x,y)
                c.stroke()
    b.neon(mk(br),'#b07aff',.9,7)
    for x,c,k,hn in((95,'#ffc040',1,'bodhi'),(275,'#5affb0',.8,'evander'),(585,'#ff7ae0',.8,'caelan'),(750,'#3ad0ff',1,'orion')):
        q=np.exp(-((X-x)/38)**2)*np.clip(1.1-Y/1000,0,1);b.add(q,c,.55*k)
        f,l=spr(hn,x,900,700 if hn!='bodhi' else 760);z=np.clip((880-Y)/300,0,1);f=f*z;l=l*z;b.over(f,'#0a0424',.85);b.add(gb(l,1),c,2.2);b.add(np.clip(gb(f,10)-f*.85,0,1),c,.8)
        0 and b.neon(mk(lambda cc:(cc.set_line_width(4),cc.arc(x,298,52,0,TAU),cc.stroke())),c,.7,6)
    for _ in range(26):
        x,y=g.uniform(0,W),g.uniform(0,H);r=g.uniform(8,40);a=g.uniform(0,TAU);b.over(mk(poly([(x+math.cos(a+t)*r*g.uniform(.5,1.1),y+math.sin(a+t)*r*g.uniform(.5,1.1)) for t in(0,1.6,2.8,4.4)])),'#8a7ac8',.55)
    b.save('caelan')
def orion():
    b=I('#0a1230','#3a1a10');b.glow(420,470,360,'#ffb060',.9);b.add(noise(12)**2,'#2a5ac0',.35);b.stars(160,8,'#ffe8c8')
    for i in range(9):
        k=1.45*(.72**i);x=420+36*math.sin(i*.9)*(1-i/12);y=480+22*math.cos(i*1.2);R=560*k;c='#ff9a3a' if i%2 else '#4aa8ff'
        def ring(q,lw=1.):return mk(lambda cc:(cc.set_line_width(max(1.2,46*k*lw)),cc.arc(x,y,R*q,0,TAU),cc.stroke()))
        m=ring(1.);b.over(m,'#0a0c18',.92);b.add(m*(.3+.7*noise(20+i))*(.4+.6*np.clip((y+R-Y)/(2*R),0,1)),'#c88a4a',.30);b.neon(ring(.955,.10),c,.95,5+9*k);b.neon(ring(1.04,.07),'#ffd8a0',.35,4)
        def tk(cc):
            for j in range(24):
                a=j/24*TAU+i*.2;cc.set_line_width(5*k+1);cc.move_to(x+math.cos(a)*R*.975,y+math.sin(a)*R*.975);cc.line_to(x+math.cos(a)*R*(1.03 if j%6 else 1.10),y+math.sin(a)*R*(1.03 if j%6 else 1.10));cc.stroke()
        b.add(mk(tk),'#ffe0b0',.7)
    a=np.arctan2(Y-480,X-420);r=np.hypot(X-420,Y-480);s=np.clip(np.sin(a*3+r*.022)*.5+.5,0,1)**6;b.add(s*np.exp(-(r/420)**2),'#ffb86a',.55);b.glow(420,480,70,'#ffffff',1.6);b.save('orion')
def bodhi():
    b=I('#3a1404','#7a3208');b.glow(420,400,460,'#ffb040',.9);a=np.arctan2(Y-400,X-420);r=np.hypot(X-420,Y-400)
    b.add((np.cos(a*24)*.5+.5)**3*np.exp(-(r/640)**2),'#ffc860',.35)
    # vầng hoa sen nhiều lớp
    for L,(n,r0,r1,w,c) in enumerate(((20,300,520,.15,'#8a3a08'),(16,215,420,.19,'#c8660e'),(12,140,310,.24,'#ffa830'))):
        for j in range(n):
            t=j/n*TAU+L*.13;p=lambda rr,o:(420+math.cos(t+o)*rr,400+math.sin(t+o)*rr)
            m=mk(lambda cc:(cc.move_to(*p(r0*.6,0)),cc.curve_to(*p(r0,-w*1.2),*p(r1*.82,-w),*p(r1,0)),cc.curve_to(*p(r1*.82,w),*p(r0,w*1.2),*p(r0*.6,0)),cc.fill()))
            e=mk(lambda cc:(cc.set_line_width(2.6),cc.move_to(*p(r0*.6,0)),cc.curve_to(*p(r0,-w*1.2),*p(r1*.82,-w),*p(r1,0)),cc.curve_to(*p(r1*.82,w),*p(r0,w*1.2),*p(r0*.6,0)),cc.stroke()))
            b.over(m,c,.55);b.add(m*np.clip((r-r0*.6)/(r1-r0*.6),0,1)**2,'#ffd070',.28);b.add(e,'#ffe8a8',.75);
    for q in(150,560,590):b.neon(mk(lambda cc:(cc.set_line_width(5),cc.arc(420,400,q,0,TAU),cc.stroke())),'#ffc850',.45,8)
    # cột điện vàng hai bên và mây
    for sx in(-1,1):
        for k,(o,w) in enumerate(((395,62),(305,34))):
            x=420+sx*o;m=((np.abs(X-x)<w)&(Y>120+k*90)).astype(np.float32);m=gb(m,1);u=np.clip((X-x)/w,-1,1);b.over(m,'#1c0702',.94);b.add(m*(np.sqrt(1-u*u*.98))**3*(.6+.4*np.cos(u*22)),'#d08030',.42)
            for yy in(120+k*90,170+k*90,820):b.over(gb(((np.abs(X-x)<w*1.25)&(np.abs(Y-yy)<13)).astype(np.float32),1),'#ffc058',.8)
    n=noise(31,(4,9));c=np.clip((Y-760)/300,0,1)*np.clip(n*2.4-.7,0,1);b.over(gb(c,3),'#ffb868',.55);b.add(np.clip(gb(c,3)-gb(c,20),0,1),'#fff0c8',.9)
    b.stars(130,6,'#ffe8a0');b.save('bodhi')
def valen():
    b=I('#12020a','#30040c');cx,cy=430,430;dx,dy=(X-cx),(Y-cy)*1.02;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);n=noise(21);R=430
    ir=np.clip((R-r)/6,0,1);sp_=np.log(r/40+.3)*2.3-a;arm=(np.clip(np.cos(sp_*3)*.5+.5,0,1))**3
    g=rg(3);f1=np.interp((a+math.pi)/TAU*300,np.arange(301),g.random(301)).astype(np.float32);f2=np.interp((a+math.pi)/TAU*90,np.arange(91),g.random(91)).astype(np.float32)
    b.a*=(1-.75*ir)[...,None];b.add(ir*(.25+f1*.5+f2*.4),'#a00818',.55);b.add(ir*arm*(.35+.8*n)*(.5+f1),'#ff3a30',1.1);b.add(ir*(arm*n)**3,'#ffd0a0',2.6)
    b.add(np.exp(-np.abs(r-R)/9),'#ff4a34',1.3);b.add(np.exp(-np.abs(r-R)/60),'#c01020',.5);b.add(np.exp(-np.abs(r-R*.64)/5),'#ff5a40',.5);b.a*=(1-.85*np.clip(1-np.abs(r-R-26)/20,0,1))[...,None]
    pu=mk(poly([(cx+math.sin(t)*(150 if k%8==0 else 74 if k%4==0 else 34),cy-math.cos(t)*(230 if k%8==0 else 74 if k%4==0 else 34)) for k,t in ((k,k/16*TAU) for k in range(16))]))
    b.over(pu,'#050002',1);b.add(np.clip(gb(pu,7)-pu,0,1),'#ff6a4a',1.6)
    # gân mắt lan ra ngoài
    v=np.clip(noise(31,(12,16),4)-.5,0,1);b.add((1-ir)*np.clip(1-np.abs(noise(8,(6,8),5)-.5)*22,0,1)*np.clip((r-R)/80,0,1),'#a01020',.5)
    for i in range(46):
        t=g.uniform(0,TAU);q=g.uniform(500,760);m=mk(lambda c:(c.set_line_width(g.uniform(1.5,4)),c.move_to(cx+math.cos(t)*q,cy+math.sin(t)*q),c.curve_to(cx+math.cos(t+.2)*q*.8,cy+math.sin(t+.2)*q*.8,cx+math.cos(t+.5)*q*.65,cy+math.sin(t+.5)*q*.65,cx+math.cos(t+.8)*q*.5,cy+math.sin(t+.8)*q*.5),c.stroke()));b.add(m+gb(m,4),'#ff5a40',.30)
    b.a*=(1-.45*np.clip((Y-760)/360,0,1))[...,None];b.a*=.62;b.stars(160,4,'#ffc0a0');b.save('valen')
def kestra():
    b=I('#1c1c62','#1c1c62');n=noise(5);h=520+(X-420)*.16;d=np.abs(Y-h)
    b.add(np.exp(-d/190),'#c86ac0',.55);b.add(np.exp(-d/60),'#ffd0b8',.45);b.add(n**2*np.exp(-d/420),'#5a7aff',.8);b.add(np.clip(1-np.abs(noise(12,(4,9),5)-.5)*9,0,1)*np.exp(-d/300),'#a0b4ff',.35)
    b.stars(420,6,'#e8ecff')
    # hai dãy núi đối đỉnh: đất dưới chân và đất treo trên đầu
    g=rg(9);xs=np.arange(W)
    def ht():
        # hành tinh lớn ngay đường chân trời, vành đai nghiêng
        px,py,pr=600,430,140;pl=np.clip((pr-np.hypot(X-px,Y-py))/2,0,1);lt=np.clip(((X-px)*.55-(Y-py)*.75)/pr*.6+.45,0,1);bd=.5+.5*np.sin((Y-py+(X-px)*.35)/11+noise(3)*5)
        b.over(pl,'#2a2070',1);b.add(pl*lt*(.6+.4*bd),'#ff9ad0',.75);b.add(pl*lt**3,'#fff0d8',.5);b.add(np.clip(gb(pl,14)-pl,0,1),'#ff9ae0',.7)
        X1=(X-px)*math.cos(-.35)-(Y-py)*math.sin(-.35)*-1;Y1=(X-px)*math.sin(.35)*-1+(Y-py)*math.cos(.35);rr=np.hypot(X1,Y1/.24);rm=np.clip(1-np.abs(rr-265)/48,0,1)**.5*(.45+.55*np.abs(np.sin(rr/6)));fr=np.where((Y1>0),1,1-pl);b.add(rm*fr,'#ffd8c0',.85)
    for lay in range(4):
        if lay==2:ht()
        for sgn in(1,-1):
            q=sum(np.interp(xs,np.linspace(0,W,5*2**o+1),g.random(5*2**o+1))*.55**o for o in range(6));q=(q-q.min())/(q.max()-q.min());off=(150+lay*105)-q*(150-lay*8)*(1 if lay else .8);L=(520+(xs-420)*.16)+sgn*off;m=np.clip((Y-L[None])*sgn/1.5+.5,0,1)
            b.over(m,('#5a50b4','#3a3692','#22226a','#101244')[lay],.95);b.add(np.clip(1-np.abs((Y-L[None])*sgn-2)/5,0,1),('#ffc0e0','#c8a8ff','#8a9aff','#6a7ae0')[lay],.16);b.add(m*np.exp(-np.clip((Y-L[None])*sgn,0,9e9)/70),('#ff9ad0','#a888f0','#6a78e0','#4a58c0')[lay],.22)
    for r_,k_ in((330,.8),(392,.45)):
        b.neon(mk(lambda c:(c.set_line_width(4),c.arc(420,470,r_,0,TAU),c.stroke(),[(c.move_to(420+math.cos(t)*r_,470+math.sin(t)*r_),c.line_to(420+math.cos(t)*(r_+(22 if i%5==0 else 10)),470+math.sin(t)*(r_+(22 if i%5==0 else 10))),c.stroke()) for i,t in enumerate(np.arange(60)/60*TAU)])),'#8aa8ff',.32*k_,6)
    b.save('kestra')
def balgor():
    b=I('#22060a','#5a1408');n=noise(13);b.add(n**2,'#a02410',.8);b.a*=(.35+.9*noise(17,(7,5)))[...,None]
    g=rg(12);pts=[];y=-30;x=520.
    while y<1170:pts.append((x,y));y+=g.uniform(46,84);x+=g.uniform(-62,40)
    wd=[34+74*abs((p[1]-560)/560)**1.2+20*g.random() for p in pts];Pl=[(p[0]-w,p[1]+g.uniform(-14,14)) for p,w in zip(pts,wd)]+[(p[0]+w,p[1]+g.uniform(-14,14)) for p,w in reversed(list(zip(pts,wd)))]
    m=mk(poly(Pl));q=noise(41,(7,10),5);vn=np.clip(1-np.abs(q-.5)*11,0,1)**1.4
    b.add(gb(m,95),'#ff4a14',1.5);b.add(gb(m,24),'#ff8a34',.9);b.over(m,'#5a0a04',1);b.add(m*q**2,'#ff4a10',1.5);b.add(m*vn,'#ffc46a',1.8);b.add(np.clip(gb(m,4)-gb(m,.01),0,1)*(1-m)+np.clip(m-cv2.erode(m,np.ones((7,7))),0,1),'#ffe0a0',1.2)
    def br(c):
        for p,w in list(zip(pts,wd))[1:-1]:
            for s in(-1,1):
                x,y=p[0]+s*w,p[1];a=(0 if s>0 else math.pi)+g.uniform(-.7,.7);lw=6.
                for k in range(int(g.integers(3,7))):
                    c.set_line_width(lw);c.move_to(x,y);x+=math.cos(a)*g.uniform(26,62);y+=math.sin(a)*g.uniform(26,62);a+=g.uniform(-.8,.8);c.line_to(x,y);c.stroke();lw*=.74
    b.neon(mk(br)*(1-m),'#ff5a1a',.75,7)
    for lay,(c0,yb) in enumerate((('#3a0e0a',820),('#1a0606',940))):
        P=[(-10,1140)];x=-10
        while x<860:P.append((x,yb+g.uniform(-150,40)*(.4+abs(x-420)/420)));x+=g.uniform(24,70)
        P.append((860,1140));k=mk(poly(P));b.over(k*(1-m*.9),c0,.96);b.add(np.clip(k-np.roll(k,4,0),0,1)*(1-m),'#ff7a3a',.8)
    for i in range(34):
        x,y,s=g.uniform(0,840),g.uniform(20,900),g.uniform(6,34);k=mk(poly([(x+math.cos(t)*s*g.uniform(.6,1.1),y+math.sin(t)*s*g.uniform(.6,1.1)) for t in np.arange(7)/7*TAU]));b.over(k,'#140506',.95);b.add(np.clip(k-np.roll(k,(3 if x<500 else 3),0),0,1),'#ff8a4a',.9)
    b.stars(260,8,'#ffb060');b.save('balgor')

# ---------------------------------------------------------------- nền không khí riêng cho bậc Tối thượng
def ln(P,w,close=False):
    def f(c):
        c.set_line_width(w);c.set_line_cap(cairo.LINE_CAP_ROUND);c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]]
        if close:c.close_path()
        c.stroke()
    return f
def arc_(x,y,r,w,a0=0,a1=TAU,sy=1.):return lambda c:(c.save(),c.translate(x,y),c.scale(1,sy),c.set_line_width(w),c.new_sub_path(),c.arc(0,0,r,a0,a1),c.restore(),c.stroke())
def rays(b,x,y,n,c,k,R=900,p=6,seed=1):
    a=np.arctan2(Y-y,X-x);r=np.hypot(X-x,Y-y);g=rg(seed).random(361);b.add((np.interp((a+math.pi)/TAU*360,np.arange(361),np.r_[(q:=cv2.GaussianBlur(np.tile(g[:360],3)[None].astype(np.float32),(0,0),2.2)[0][360:720]),q[:1]]).astype(np.float32)-.38).clip(0,1)*2.2*(np.cos(a*n)*.35+.65)*np.exp(-(r/R)**2),c,k)
def pillar(b,x,w,top,body,lit,side=1,fl=8):
    m=gb(((np.abs(X-x)<w)&(Y>top)).astype(np.float32),1.2);u=np.clip((X-x)/w,-1,1);b.over(m,body,.96);b.add(m*(.35+.65*np.cos(u*fl*math.pi)**2)*np.clip(.5+.6*u*side,0,1)**2*(1-.5*np.clip((Y-top)/900,0,1)),lit,.9)
    cp=mk(poly([(x-w*1.5,top-34),(x+w*1.5,top-34),(x+w*1.15,top+16),(x-w*1.15,top+16)]));b.over(cp,body,1);b.add(cp*np.clip(.5+.6*u*side,0,1),lit,.7)
def arch(b,x,y,w,h,c,k=.5,lw=5,pt=1.25):
    f=lambda cc:(cc.set_line_width(lw),cc.move_to(x-w,y),cc.line_to(x-w,y-h),cc.curve_to(x-w,y-h-w*pt*.7,x-w*.4,y-h-w*pt,x,y-h-w*pt*1.25),cc.curve_to(x+w*.4,y-h-w*pt,x+w,y-h-w*pt*.7,x+w,y-h),cc.line_to(x+w,y))
    m=mk(lambda cc:(f(cc),cc.close_path(),cc.fill()));e=mk(lambda cc:(f(cc),cc.stroke()));b.neon(e,c,k,6);return m
def motes(b,n,seed,c,k=1.2,big=5):
    g=rg(seed);m=np.zeros((H,W),np.float32);q=m.copy()
    for _ in range(n):cv2.circle(m,(int(g.integers(W)),int(g.integers(H))),int(g.integers(1,big)),float(g.uniform(.3,1)),-1,cv2.LINE_AA)
    for _ in range(n//7):cv2.circle(q,(int(g.integers(W)),int(g.integers(H))),int(g.integers(9,24)),float(g.uniform(.10,.35)),-1,cv2.LINE_AA)
    b.add(m+gb(m,5)*1.5+gb(q,3)*.5,c,k)
def fog(b,c,k,seed,y0=640,h=460):b.add(noise(seed,(4,6),5)**1.7*np.clip((Y-y0)/h,0,1),c,k)
def fade(b,k=.5,y0=800):b.a*=(1-k*np.clip((Y-y0)/320,0,1))[...,None]
def evangeline():  # sân khấu rối: màn nhung đỏ vén hai bên, đèn rọi, tay điều khiển và dây treo
    b=I('#24040c','#3a0814');b.glow(420,430,430,'#ff5a78',.75);rays(b,420,-120,9,'#ffb0a8',.55,1300,seed=4)
    for i in range(7):
        x=90+i*110;y=90+34*math.sin(i*2.1);bar=mk(ln([(x-46,y),(x+46,y)],11));b2=mk(ln([(x,y-30),(x,y+30)],9));b.over(np.maximum(bar,b2),'#1a0406',.95);b.add(np.maximum(bar,b2),'#d08a5a',.35)
        for d in(-42,0,42):e=mk(ln([(x+d,y),(x+d*.7+10*math.sin(i+d),560+90*math.sin(i*1.7+d))],1.8));b.add(e+gb(e,3),'#ffc0c8',.55)
    for sx in(-1,1):
        u=(X-420)*sx;ed=250+150*np.sin(np.clip((Y+80)/900,0,1)*math.pi*.92)**1.0*-1+110*np.clip((Y-560)/400,0,1)+120;m=gb((u>ed).astype(np.float32),1.5);f=np.cos((u-ed)*.062+np.sin(Y*.006)*1.2)*.5+.5
        b.over(m,'#2a0208',.97);b.add(m*f**2,'#c01030',.75);b.add(m*f**9,'#ff7a80',.55);g_=np.clip(1-np.abs(u-ed-6)/7,0,1);b.add(g_,'#ffc070',.9)
    sw=130+46*np.abs(np.sin(X/840*math.pi*4));m=gb((Y<sw).astype(np.float32),1.2);b.over(m,'#30030a',.96);b.add(m*(np.cos(X*.09)*.5+.5)**2,'#c81434',.6);b.add(np.clip(1-np.abs(Y-sw)/6,0,1),'#ffc878',1.)
    motes(b,90,5,'#ffb0a0',.9);fade(b,.45);b.save('evangeline')
def leoric():  # nửa miệng núi lửa, nửa sông băng, hai luồng rồng va nhau ở giữa
    b=I('#0a0a14','#181018');n=noise(4);n2=noise(9,(4,8),6);bd=420+90*np.sin(Y*.006)+120*(n-.5);k=np.clip((bd-X)/46+.5,0,1);L=k;R=1-k
    b.add(L*(n2**2.2),'#ff5a10',2.1);b.add(L*np.clip(1-np.abs(noise(14,(6,9),5)-.5)*15,0,1)**2,'#ffb040',1.3);b.add(R*(n2**1.8),'#2a8aff',1.1);b.add(R*np.clip(1-np.abs(noise(22,(7,10),5)-.5)*17,0,1)**2,'#c8f0ff',.9)
    g=rg(3)
    for i in range(15):
        x=470+i*30+g.uniform(-14,14);h=g.uniform(180,560)*(.5+.5*(x-420)/420);w=g.uniform(16,40);m=mk(poly([(x-w,1130),(x-w*.6,1130-h*.8),(x+w*.1,1130-h),(x+w*.7,1130-h*.74),(x+w,1130)]));b.over(m,'#0c2c5a',.80);b.add(m*np.clip((X-x+w)/(2*w),0,1)**2,'#9adcff',.9)
    for i in range(13):
        x=-10+i*32+g.uniform(-12,12);h=g.uniform(140,460)*(1-.6*x/420);w=g.uniform(24,46);m=mk(poly([(x-w,1130),(x-w*.4,1130-h*.7),(x,1130-h),(x+w*.5,1130-h*.6),(x+w,1130)]));b.over(m,'#1a0604',.92);b.add(m*np.clip(1-np.abs(X-x-w*.2)/w*1.6,0,1)**3,'#ff6a1a',1.0)
    e=np.exp(-np.abs(X-bd)/7);b.add(e,'#ffffff',1.2);b.add(np.exp(-np.abs(X-bd)/46),'#ffd8b0',.55);b.glow(420,400,250,'#fff0e0',.55);motes(b,110,6,'#ffb070',1.2);fade(b,.4);b.save('leoric')
def kairon():  # lòng tháp đồng hồ: mặt số khổng lồ, bánh răng chồng lớp, tia sáng qua khe
    b=I('#04181c','#0c2a2c');b.glow(420,410,430,'#40e0d0',.55);rays(b,420,410,12,'#bffcf0',.35)
    def gear(x,y,r,n,c,k,ro=0):
        P=[]
        for i in range(n):
            for a,q in((-.28,.88),(-.17,1.),(.17,1.),(.28,.88)):t=(i+a)/n*TAU+ro;P.append((x+math.cos(t)*r*q,y+math.sin(t)*r*q))
        def f(cc):
            poly_=P;cc.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);cc.move_to(*poly_[0]);[cc.line_to(*q) for q in poly_[1:]];cc.close_path();cc.new_sub_path();cc.arc(x,y,r*.70,0,TAU);cc.fill()
            cc.set_line_width(r*.10);[(cc.move_to(x+math.cos(i/6*TAU+ro)*r*.16,y+math.sin(i/6*TAU+ro)*r*.16),cc.line_to(x+math.cos(i/6*TAU+ro)*r*.72,y+math.sin(i/6*TAU+ro)*r*.72),cc.stroke()) for i in range(6)];cc.new_sub_path();cc.arc(x,y,r*.18,0,TAU);cc.fill()
        m=mk(f);b.over(gb(m,9),'#000808',.6);b.over(m,'#1a1408',.96);ed=np.clip(m-cv2.erode(m,np.ones((5,5))),0,1);b.add(m*np.clip(.5-(X-x+Y-y)/(2*r),0,1)**2,c,k);b.add(ed,'#ffe0a0',k*.8)
    gear(70,190,210,18,'#c89040',.5);gear(790,250,180,16,'#a87a38',.45,.1);gear(760,900,260,22,'#c89040',.5,.05);gear(40,860,230,20,'#8a6430',.45)
    b.neon(mk(lambda c:(arc_(420,410,330,8)(c),arc_(420,410,268,3)(c))),'#6affea',.5,8)
    for i in range(60):t=i/60*TAU;r0=276 if i%5 else 262;b.neon(mk(ln([(420+math.cos(t)*r0,410+math.sin(t)*r0),(420+math.cos(t)*318,410+math.sin(t)*318)],7 if i%5==0 else 2.2)),'#ffd890',.30 if i%5==0 else .10,4) if i%5==0 else b.add(mk(ln([(420+math.cos(t)*300,410+math.sin(t)*300),(420+math.cos(t)*318,410+math.sin(t)*318)],2.4)),'#9affee',.6)
    motes(b,90,8,'#ffe0a0');fade(b,.45);b.save('kairon')
def medusa():  # đền đá rêu, cột xoắn, tượng người hoá đá, sương độc
    b=I('#02180e','#07301c');b.glow(420,380,420,'#3aff9a',.55);rays(b,420,60,7,'#c8ffd0',.40,1100,seed=6);fog(b,'#2ad87a',.8,5,380)
    for i,(x,w,t) in enumerate(((300,26,250),(545,26,250),(205,38,190),(640,38,190),(70,62,110),(775,62,110))):pillar(b,x,w,t,'#04140c','#6ad89a',1 if x<420 else -1)
    for x,k,h in((160,1,330),(688,-1,350)):
        f,l=spr('evander' if k>0 else 'astoria' if 0 else 'evander',x,1090,h);b.over(f,'#0a1a12',.97);b.add(np.clip(l,0,1)**.8,'#9ac8a8',1.0)
    for j in range(4):
        P=[(x_:= 60+j*240+44*math.sin(t*.9+j),1100-t*26) for t in np.linspace(0,14+j*2,50)];m=mk(ln(P,20-2*j));b.over(m,'#03100a',.95);b.add(np.clip(m-gb(m,4),0,1),'#5affa0',1.1)
    motes(b,100,3,'#a8ffb8');fade(b,.45);b.save('medusa')
def felix():  # rạp xiếc đêm: sọc vải toả từ đỉnh, dây đèn, pháo giấy
    b=I('#0c0420','#1c0a34');cx,cy=420,-160;a=np.arctan2(Y-cy,X-cx);r=np.hypot(X-cx,Y-cy);s_=np.clip(np.cos(a*26)*5+.5,0,1);m=np.clip((820+40*np.abs(np.sin(a*13))-r)/3,0,1)
    b.over(m*s_,'#5a20c0',.75);b.over(m*(1-s_),'#0e1406',.9);b.add(m*(1-s_),'#8ad820',.22);b.a*=(1-.55*m*np.clip(r/900,0,1)*(.6+.4*noise(3)))[...,None];b.add(np.clip(1-np.abs(r-820-40*np.abs(np.sin(a*13)))/6,0,1),'#ffd870',.9)
    b.glow(420,440,360,'#c8ff5a',.40);rays(b,60,-60,5,'#e0c0ff',.35,1300,seed=2);rays(b,780,-60,5,'#e0ffa0',.35,1300,seed=5)
    for q in range(3):
        for i in range(17):t=i/16;x=t*840;y=250+q*120+90*math.sin(t*math.pi)-q*30;d=mk(lambda c:(c.arc(x,y,7,0,TAU),c.fill()));b.neon(d,('#ffd860','#a8ff4a','#c880ff')[(i+q)%3],.55,8)
    g=rg(5)
    for i in range(90):x,y,t,w=g.uniform(0,840),g.uniform(0,1120),g.uniform(0,3),g.uniform(5,13);m=mk(poly([(x+math.cos(t)*w,y+math.sin(t)*w),(x+math.cos(t+1.9)*w*.6,y+math.sin(t+1.9)*w*.6),(x-math.cos(t)*w,y-math.sin(t)*w),(x-math.cos(t+1.9)*w*.6,y-math.sin(t+1.9)*w*.6)]));b.add(m,('#ffd040','#9aff3a','#b060ff','#ff5ab0')[i%4],.8)
    fade(b,.5);b.save('felix')
def silas():  # đại sảnh cung điện: vòm nhọn hút vào tâm xoáy thôi miên
    b=I('#0c0220','#1c0638');dx,dy=X-420,Y-400;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);sp_=np.clip(np.cos(a*2-np.log(r/18+.6)*5.2)*4+.5,0,1);b.add(sp_*np.exp(-(r/420)**2),'#b040ff',.75);b.add(sp_*np.exp(-(r/200)**2),'#ffb8ff',.5)
    for i in range(6):
        w=130+i*62;arch(b,420,1120,w,480+i*36,'#c070ff',.24+.03*i,4+i)
    for x,w,t in((60,50,200),(780,50,200),(170,30,260),(670,30,260)):pillar(b,x,w,t,'#0c0218','#a860e0',1 if x<420 else -1)
    for i in range(9):x=60+i*90;y=120+50*math.cos(i*1.1);b.add(mk(ln([(x,0),(x,y)],2)),'#e0c0ff',.6);d=mk(lambda c:(c.arc(x,y+16,15,0,TAU),c.set_line_width(4),c.stroke()));b.neon(d,'#ffcf7a',.45,6)
    motes(b,90,9,'#e0a0ff');fade(b,.45);b.save('silas')
def vermilia():  # thánh đường gothic, cửa kính hoa hồng và trăng máu, đàn dơi
    b=I('#16020a','#2c0410');b.glow(420,370,400,'#ff2a3a',.85);mo=mk(lambda c:(c.arc(420,370,236,0,TAU),c.fill()));b.over(mo,'#7a0a14',.9);b.add(mo*(.35+.8*noise(6)),'#ff3a34',.75);b.add(np.clip(gb(mo,30)-mo,0,1),'#ff5a4a',.9)
    for j in range(12):
        t=j/12*TAU;p=(420+math.cos(t)*160,370+math.sin(t)*160);b.over(mk(arc_(*p,56,7)),'#120006',.95);b.over(mk(ln([(420,370),(420+math.cos(t)*236,370+math.sin(t)*236)],6)),'#120006',.9)
    for q,w in((236,16),(100,8),(46,6)):b.over(mk(arc_(420,370,q,w)),'#120006',.97)
    for sx in(-1,1):
        for i in range(3):
            x=420+sx*(270+i*92);m=arch(b,x,1000,34,430-i*20,'#ff5a50',.30,4);b.add(m*(.4+.6*noise(12+i)),'#c01828',.55)
    for x,w,t in((40,44,90),(800,44,90)):pillar(b,x,w,t,'#100206','#c04048',1 if x<420 else -1)
    g=rg(8)
    for i in range(20):x,y,z=g.uniform(60,780),g.uniform(60,480),g.uniform(9,26);m=mk(poly([(x,y),(x+z*.5,y-z*.5),(x+z*1.5,y-z*.2),(x+z*1.1,y+z*.25),(x+z*.5,y+z*.1),(x,y+z*.5),(x-z*.5,y+z*.1),(x-z*1.1,y+z*.25),(x-z*1.5,y-z*.2),(x-z*.5,y-z*.5)]));b.over(m,'#0a0004',.95)
    fog(b,'#c01830',.7,7);motes(b,90,3,'#ff8a80');fade(b,.45);b.save('vermilia')
def phaedra():  # mặt trời tái sinh trên biển lửa, cánh lửa xoè sau lưng
    b=I('#2a0a04','#5a1604');b.glow(420,400,470,'#ff9a2a',1.);su=mk(lambda c:(c.arc(420,400,220,0,TAU),c.fill()));b.add(su*(.5+.5*noise(5)),'#ffb040',1.);b.add(np.clip(gb(su,24)-su,0,1),'#fff0a0',1.);rays(b,420,400,16,'#ffd070',.8,900,seed=3)
    for sx in(-1,1):
        for i in range(12):
            t=.10+i*.115;l=560-i*16;p0=(420+sx*120,520);p1=(420+sx*(120+math.cos(t)*l),520-math.sin(t)*l+40);nx,ny=math.sin(t)*34,math.cos(t)*34*sx
            m=mk(lambda c:(c.move_to(*p0),c.curve_to((p0[0]+p1[0])/2+nx,(p0[1]+p1[1])/2-60,p1[0],p1[1]-20,*p1),c.curve_to(p1[0]-nx,p1[1]+30,(p0[0]+p1[0])/2-nx,(p0[1]+p1[1])/2+30,*p0),c.fill()));b.add(m*(.3+.7*noise(20+i)),'#ff5a10',.75);b.add(np.clip(m-cv2.erode(m,np.ones((5,5))),0,1),'#ffd080',.7)
    n=noise(11,(6,5),6);f=np.clip((Y-760+260*(n-.5))/220,0,1);b.add(f*n**1.4,'#ff6a10',1.7);b.add(f*n**5,'#fff0a0',2.2);motes(b,150,4,'#ffd070',1.4);b.save('phaedra')
def astoria():  # toà án thiên giới: cột trắng, bậc thang, cán cân sáng treo sau lưng
    b=I('#1a1408','#3a2c10');b.glow(420,360,440,'#ffe0a0',.9);rays(b,420,-60,10,'#fff0c8',.7,1300,seed=8)
    for x,w,t in((290,24,290),(550,24,290),(200,36,230),(640,36,230),(70,60,150),(770,60,150)):pillar(b,x,w,t,'#2a2010','#fff0d0',1 if x<420 else -1)
    pe=mk(lambda c:(ln([(20,120),(420,10),(820,120)],16)(c),ln([(20,128),(820,128)],12)(c)));b.over(pe,'#2a2010',.9);b.add(pe,'#ffe8b8',.6)
    e=mk(lambda c:(ln([(420,150),(420,330)],7)(c),ln([(170,230),(420,196),(670,230)],8)(c),[ln([(x,230),(x-70,400)],2.5)(c) or ln([(x,230),(x+70,400)],2.5)(c) for x in(170,670)],[arc_(x,400,74,7,0,math.pi,.55)(c) for x in(170,670)]));b.neon(e,'#ffd070',.55,9)
    for i in range(7):y=860+i*40;m=((Y>y)&(np.abs(X-420)<330+i*50)).astype(np.float32);b.over(gb(m,1),'#1c1508',.5);b.add(np.clip(1-np.abs(Y-y)/3,0,1)*(np.abs(X-420)<330+i*50),'#ffe8b0',.6)
    motes(b,100,6,'#fff0c0');fade(b,.4,860);b.save('astoria')
def mirelle():  # hành lang gương: khung gương lồng nhau vào vô tận, lăng kính tách màu
    b=I('#0c1024','#1c2444');b.glow(420,400,400,'#c8dcff',.8)
    for i in range(9):
        k=.80**i;w,h=430*k,620*k;x,y=420+26*math.sin(i*.9),470-20*i;P=[(x-w,y+h),(x-w,y-h*.70),(x-w*.6,y-h),(x+w*.6,y-h),(x+w,y-h*.70),(x+w,y+h)];b.neon(mk(ln(P,9*k+1,True)),'#dfe8ff' if i%2 else '#ffc8f0',.42*(.5+.5*k),7);m=mk(poly(P));b.add(m*np.clip(1-np.abs((X-x)*.8+(Y-y)*.4-w*.3)/(60*k+8),0,1),'#e8f0ff',.10)
    for j,c in enumerate(('#ff6a8a','#ffc86a','#8affb0','#6ac8ff','#b88aff')):b.add(gb(mk(poly([(420,390),(860,80+j*50),(860,130+j*50)])),5),c,.42);b.add(gb(mk(poly([(420,390),(-20,700+j*46),(-20,746+j*46)])),5),c,.34)
    g=rg(6)
    for i in range(26):x,y=g.uniform(0,840),g.uniform(0,1100);s_=g.uniform(10,42);t=g.uniform(0,TAU);P=[(x+math.cos(t+q)*s_*z,y+math.sin(t+q)*s_*z) for q,z in((0,1.5),(1.4,.5),(3.1,1.1),(4.5,.6))];m=mk(poly(P));b.over(m,'#8aa0d0',.5);b.add(m*np.clip(.5+(X-x)/s_*.6,0,1),'#ffffff',.7)
    motes(b,80,4,'#ffffff',.9);fade(b,.4);b.save('mirelle')
def ambrose():  # ngục sâu: song sắt, xích treo, ổ khoá khổng lồ phát sáng, cửa sổ trăng
    b=I('#020814','#06142a');b.glow(420,350,380,'#5aa8ff',.8);n=noise(4,(6,8),5)
    for yy in range(12):
        for xx in range(8):
            x0=xx*120-(yy%2)*60;y0=yy*96;m=((np.abs(X-x0-60)<56)&(np.abs(Y-y0-48)<44)).astype(np.float32);b.add(gb(m,2)*n*np.exp(-((x0+60-420)**2+(y0+48-350)**2)/500**2),'#3a6aa8',.45)
    k_=mk(lambda c:(c.arc(420,320,92,0,TAU),c.fill(),c.move_to(386,370),c.line_to(454,370),c.line_to(486,600),c.line_to(354,600),c.close_path(),c.fill()));b.add(k_,'#a8d8ff',1.0);b.add(np.clip(gb(k_,34),0,1),'#4a9aff',1.);b.neon(mk(lambda c:(arc_(420,400,300,14)(c),arc_(420,400,266,4)(c))),'#6ab8ff',.40,9);rays(b,420,360,9,'#a8d8ff',.6,900,seed=7)
    for x in(30,120,215,625,720,810):m=((np.abs(X-x)<13)).astype(np.float32);u=np.clip((X-x)/13,-1,1);b.over(gb(m,1),'#02060c',.97);b.add(m*np.clip(.5+u*(1 if x<420 else -1),0,1)**3,'#7ab0f0',.6)
    for j,(x,l) in enumerate(((75,560),(170,360),(670,430),(770,620))):
        def ch(c):
            c.set_line_width(7)
            for i in range(int(l/30)):c.save();c.translate(x+8*math.sin(i*.4+j),i*30);c.scale(.55 if i%2 else 1,1);c.new_sub_path();c.arc(0,0,17,0,TAU);c.restore();c.stroke()
        m=mk(ch);b.over(m,'#0a121e',.98);b.add(np.clip(m-gb(m,2),0,1),'#ffcf8a',1.2)
    motes(b,80,5,'#a8d8ff');fade(b,.5);b.save('ambrose')
def brynhild():  # cổng trời trong bão: mây cuộn, sét vàng, cột sáng
    b=I('#0a1430','#1c2a54');n=noise(5,(4,6),6);n2=noise(8,(5,7),6);b.add(n**1.6,'#4a78d0',1.1);b.add(np.clip(n2-.45,0,1)**1.3,'#fff0d0',1.6);b.glow(420,340,360,'#ffe8b0',1.);rays(b,420,-100,8,'#fff0c0',.9,1300,seed=5)
    g=rg(9)
    for x0 in(90,250,610,770):
        x=x0;P=[(x,-10)]
        for y in range(50,800,46):x+=g.uniform(-44,44);P.append((x,y))
        e=mk(ln(P,5));b.neon(e,'#ffe08a',.55,9)
        for q in range(3):i=int(g.integers(3,12));xx,yy=P[i];Q=[(xx,yy)]+[(xx:=xx+g.uniform(10,46)*(1 if q%2 else -1),yy:=yy+g.uniform(18,46)) for _ in range(4)];b.neon(mk(ln(Q,2.4)),'#ffe8b0',.35,6)
    for i in range(3):m=arch(b,420,1000-i*10,170+i*48,520+i*36,'#ffd888',.32,6-i)
    fog(b,'#a8c8ff',1.1,12,600);motes(b,90,6,'#fff0c0');fade(b,.35);b.save('brynhild')
def malachai():  # hầm mộ: tường đầu lâu, vòm xương sườn, lửa hồn xanh
    b=I('#02140e','#062a1c');b.glow(420,380,400,'#3affa8',.8);g=rg(4)
    def sk(c,x,y,s_):
        c.arc(x,y,s_,math.pi*.86,math.pi*.14);c.line_to(x+s_*.56,y+s_*.62);c.line_to(x+s_*.50,y+s_*1.12);c.line_to(x-s_*.50,y+s_*1.12);c.line_to(x-s_*.56,y+s_*.62);c.close_path();c.fill()
    for yy in range(9):
        for xx in range(9):
            x=xx*108+(yy%2)*54-20;y=70+yy*132;s_=46;d=math.hypot(x-420,y-380)
            if d<250:continue
            m=mk(lambda c:sk(c,x,y,s_));e=mk(lambda c:(c.arc(x-17,y+10,13,0,TAU),c.fill(),c.arc(x+17,y+10,13,0,TAU),c.fill(),poly([(x,y+24),(x+7,y+38),(x-7,y+38)])(c)));L=math.exp(-(d/560)**2);b.over(m,'#0c1c14',.95);b.add(m*np.clip(.62-(np.hypot(X-x+(x-420)*.03,Y-y+14)/s_)*.42,0,1),'#c8e8c8',1.0*L+.12);b.over(e,'#010604',.97);b.add(gb(e,3),'#2affa0',.22*L)
    for sx in(-1,1):
        for i in range(6):r_=250+i*44;m=mk(arc_(420,470,r_,17-1.4*i,math.pi*1.52 if sx>0 else math.pi*1.02,math.pi*1.98 if sx>0 else math.pi*1.48));b.over(gb(m,5),'#000000',.5);b.over(m,'#c8d8b8',.80-.09*i);b.add(np.clip(m-gb(m,3),0,1),'#f0ffe0',.5)
    n=noise(13,(7,5),6);f=np.clip((Y-800+240*(n-.5))/200,0,1);b.add(f*n**1.5,'#1affa0',1.4);b.add(f*n**5,'#e0fff0',2.);motes(b,100,3,'#8affc8');b.save('malachai')
def ondine():  # thuỷ cung dưới vực: tia nắng qua nước, vòm san hô, đàn cá sáng
    b=I('#04304c','#020c24');rays(b,420,-200,10,'#a0f0ff',1.3,1300,seed=3);b.glow(420,330,420,'#3ac8ff',.6);n=noise(6,(9,12),5);b.add(np.clip(1-np.abs(n-.5)*20,0,1)**2*np.clip(1-Y/700,0,1),'#c8f8ff',.6)
    for i in range(4):arch(b,420,1000,170+i*66,470+i*34,'#5ad8ff',.30,7-i)
    for x,w,t in((60,48,180),(780,48,180)):pillar(b,x,w,t,'#02101e','#5ac0e8',1 if x<420 else -1)
    g=rg(7)
    for i in range(16):
        x0=g.choice([g.uniform(0,230),g.uniform(610,840)]);h=g.uniform(130,360);P=[(x0+22*math.sin(t*2.2+i)*t,1130-h*t) for t in np.linspace(0,1,16)];m=mk(ln(P,g.uniform(9,20)));b.over(m,'#021424',.92);b.add(np.clip(m-gb(m,4),0,1),('#ff7ab0','#5affe0','#ffb070')[i%3],.8)
    for i in range(34):t=i/34*TAU;x,y=420+math.cos(t)*(300+30*math.sin(i*3)),360+math.sin(t)*(210+30*math.cos(i*5));z=11;d=t+math.pi/2;q=(math.cos(d),math.sin(d));m=mk(poly([(x+q[0]*z*1.4,y+q[1]*z*1.4),(x-q[1]*z*.5,y+q[0]*z*.5),(x-q[0]*z*1.2-q[1]*z*.6,y-q[1]*z*1.2+q[0]*z*.6),(x-q[0]*z*1.2+q[1]*z*.6,y-q[1]*z*1.2-q[0]*z*.6),(x+q[1]*z*.5,y-q[0]*z*.5)]));b.neon(m,'#6ae8ff',.30,5)
    for i in range(46):x,y,z=g.uniform(0,840),g.uniform(0,1100),g.uniform(4,20);b.add(mk(arc_(x,y,z,2)),'#c8f8ff',.6)
    fade(b,.4);b.save('ondine')
def lacviet():  # trời vàng nhạt buổi sớm, núi đá xanh rì dựng đứng, mây luồn chân núi, đàn cò trắng bay ngang
    b=I('#5a5434','#1a2c20');g=rg(12);n=noise(51,(4,6),6);n2=noise(52,(3,7),6);b.glow(330,300,430,'#ffd880',.55);b.add(np.clip(n-.45,0,1)*2.*np.clip(1-Y/820,0,1),'#fff0c0',.42);b.over(np.clip(n2-.52,0,1)*1.6*np.clip(1-Y/760,0,1),'#4a5a4a',.7);rays(b,330,250,20,'#ffe8b0',.35,1100,seed=4)
    for q_,(base,hh,col,lit,sd) in enumerate(((830,520,'#3a5a4c','#b8f0a0',21),(950,560,'#1c3c30','#7ad880',28),(1080,330,'#0c2018','#4aa860',34))):
        r=rg(sd);x=-70
        while x<860:
            w=r.uniform(170,290)*(1-.12*q_);c_=abs(x+w/2-420)/420;h=hh*r.uniform(.62,1.)*(.35+.65*min(1,c_*1.25));k=r.uniform(.34,.62);L_=[];R_=[]
            for t in np.linspace(0,1,40):
                z=t**.62;q=math.sin(t*9+x)*5*(1-t);z=1-math.sqrt(max(0,1-t**1.7))**.62*.86-.14*(1-t);L_.append((x+w*k*z+q,base-h*t));R_.append((x+w-w*(1-k)*z+q,base-h*t*.985))
            m=mk(poly([(x-24,H+20)]+L_+R_[::-1]+[(x+w+24,H+20)]));b.over(m,col,1.)
            xx=(X-x)/w;sh=np.clip(1.15-np.abs(xx-.30)*2.6,0,1)*m;st=cv2.resize(rg(sd+int(x)+99).random((5,90)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);b.add(sh*np.clip(st*1.5-.45,0,1)*np.clip((base-Y)/h+.12,0,1),lit,.40-.06*q_);b.over(m*np.clip(xx-.55,0,1)*1.6,'#0a1a16',.6)
            x+=w*r.uniform(.62,.86)
        f=np.exp(-((Y-base+20)/64.)**2)*(.3+.7*noise(60+q_,(3,10),5));b.over(f,'#c8d4b0' if q_<2 else '#5a7a60',.55-.12*q_)
    def cran(x,y,z,t,fl,up):
        c,s_=math.cos(t),math.sin(t);T=lambda P:[(x+fl*z*(px*c-py*s_),y+z*(px*s_+py*c)) for px,py in P];w=-1 if up else .72
        body=mk(poly(T([(2.15,.02),(1.75,-.09),(1.45,-.12),(.75,-.02),(.45,-.20),(-.3,-.22),(-.95,-.04),(-1.1,.08),(-.3,.20),(.4,.16),(.8,.09),(1.45,.0),(1.75,.03)])));wg=mk(poly(T([(.42,-.12),(.30,.55*w),(-.05,1.25*w),(-.65,1.95*w),(-.95,1.75*w),(-1.05,1.40*w),(-.95,1.0*w),(-.75,.5*w),(-.5,-.05)])));w2=mk(poly(T([(.40,-.12),(.62,.70*w),(.55,1.30*w),(.25,1.75*w),(.05,1.30*w),(-.05,.65*w),(-.15,-.1)])))
        tip=mk(poly(T([(-.42,1.62*w),(-.65,1.97*w),(-.97,1.75*w),(-1.07,1.38*w),(-.96,.98*w),(-.76,.50*w),(-.66,.72*w),(-.72,1.2*w)])));bk=mk(poly(T([(2.15,.02),(1.72,-.09),(1.45,-.12),(1.40,.01),(1.75,.03)])));lg=mk(poly(T([(-1.0,.0),(-2.0,.10),(-2.0,.15),(-1.0,.10)])));tl=mk(poly(T([(-.8,-.08),(-1.25,.0),(-1.15,.16),(-.7,.12)])))
        b.over(w2,'#a8b0a4',.95);b.over(lg,'#1a1412',.9);b.over(np.maximum(body,wg),'#f4f2e4',1.);b.over(np.maximum(np.maximum(tip,bk),tl),'#14140f',.95)
    for x,y,z,t,fl,up in((150,250,48,-.12,1,1),(96,470,34,.06,1,0),(236,560,27,-.05,1,1),(700,210,40,-.10,-1,0),(772,420,46,.05,-1,1),(640,520,24,-.08,-1,1),(60,690,30,-.1,1,1),(790,660,30,.0,-1,0)):cran(x,y,z,t,fl,up)
    motes(b,90,3,'#fff0c0');b.save('lacviet')
def auco():  # hoàng hôn đỏ trên biển núi đá vôi, mặt trống đồng khổng lồ mọc như mặt trời, đàn chim Lạc bay vòng
    b=I('#0c3a44','#04121c');g=rg(18);cx,cy,R=420,400,372;n=noise(21,(7,9),5)
    b.glow(cx,cy,520,'#ffb040',.55);b.add(np.clip(n-.42,0,1)*2.*np.clip(1-np.abs(Y-420)/620,0,1),'#1a8a7a',.55);rays(b,cx,cy,28,'#ffb060',.5,1000,seed=8)
    eg=1/(1+np.exp((np.hypot((X-cx)/(1-.10*(Y-cy)/R*-1),(Y-cy)*.80)-R*.80)/3.));b.add(eg*(.35+.65*np.clip(1-(Y-cy+300)/760,0,1))*(.8+.4*noise(77,(5,7),5)),'#ffd890',.42);b.neon(np.clip(eg-np.roll(np.roll(eg,5,0),0,1),0,1),'#ffd070',.25,6)
    for j in range(5):
        x,y=cx+g.uniform(-190,190),cy-R*.55+g.uniform(-60,60);P=[(x,y)]
        for t in range(9):x+=g.uniform(-34,34);y+=g.uniform(26,46);P.append((x,y))
        def ln(c,P=P):c.set_line_width(3.2);c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];c.stroke()
        b.neon(mk(ln),'#ffe8a0',.20,6)
    def bird(x,y,z,t,fl=1):
        c,s_=math.cos(t),math.sin(t);T=lambda P:[(x+z*(px*c-fl*py*s_),y+z*(px*s_+fl*py*c)) for px,py in P]
        m=mk(poly(T([(1.9,.10),(.95,-.08),(.70,-.20),(.05,-.52),(-.45,-.55),(.35,-.18),(-.1,-.20),(-.55,-1.45),(-1.05,-1.75),(-.75,-.30),(-1.9,-.16),(-2.5,.12),(-1.6,.10),(-.6,.12),(-.95,.75),(-.65,.95),(.15,.18),(.75,.12)])));return m
    # núi đá vôi ba lớp, sương giữa các lớp
    for q_,(base,hh,col,lit,sd) in enumerate(((800,250,'#14504e','#7af0d0',3),(900,300,'#0a2e34','#3ad0b0',5),(1010,330,'#041418','#1a9a88',9))):
        r=rg(sd);P=[(-20,H+20)];x=-20
        while x<880:
            w=r.uniform(60,130);h=hh*r.uniform(.35,1.)*(.45+.55*min(1,abs(x+w/2-420)/260));
            for t in np.linspace(0,1,12):P.append((x+w*t,base-h*math.sin(math.pi*t)**.42+r.uniform(-4,4)))
            x+=w*.82
        P.append((880,H+20));m=mk(poly(P));b.over(m,col,1.);b.add(np.clip(m-np.roll(m,5,0),0,1),lit,.55);b.add(np.exp(-((Y-base-20)/70.)**2)*(.35+.65*noise(30+q_,(4,9),4)),'#6af0d8',.12)
    for i in range(15):
        x,y,z=g.uniform(20,820),g.uniform(60,820),g.uniform(9,24);m=bird(x,y,z,g.uniform(-.5,.3) if x<420 else g.uniform(-.3,.5)+math.pi,1 if x<420 else -1);b.over(m,'#04161a',.95);b.add(np.clip(m-gb(m,3),0,1),'#ffc86a',.8)
    motes(b,120,3,'#ffe0a0');b.save('auco')
def thessaly():  # điện ngai đổ nát dưới nhật thực đỏ, cửa vòm nhọn, lông vũ đen đỏ rơi
    b=I('#2a060e','#080104');g=rg(31);cx,cy=420,360;n=noise(41,(6,8),5);b.glow(cx,cy,560,'#c0101e',.85);b.add(np.clip(n-.45,0,1)*2.*np.clip(1-np.abs(Y-360)/640,0,1),'#a00c18',.8);rays(b,cx,cy,22,'#ff5a4a',.8,1100,seed=12)
    d=np.hypot(X-cx,Y-cy);b.add(np.exp(-np.abs(d-262)/7.)+.5*np.exp(-np.abs(d-262)/34.)*(d>255),'#ff6a4a',1.3);b.over(1/(1+np.exp((d-254)/2.)),'#0a0205',.93)
    b.add(np.exp(-((X-560)**2+(Y-170)**2)/2600.),'#ffe0c8',1.4)
    for i in range(4):arch(b,cx,1080,215+i*62,480+i*40,'#ff3a40',.26,7-i)
    for x,w,t in((52,46,150),(788,46,150),(164,26,330),(676,26,330)):pillar(b,x,w,t,'#0c0306','#d02030',1 if x<420 else -1)
    for i in range(46):
        x,y,z,a=g.uniform(0,840),g.uniform(20,1060),g.uniform(14,46),g.uniform(0,TAU);c,s_=math.cos(a),math.sin(a);P=[(px*c-py*s_,px*s_+py*c) for px,py in((0,-1),(.17,-.55),(.21,0),(.13,.55),(0,.95),(-.13,.55),(-.20,0),(-.14,-.6))]
        m=mk(poly([(x+z*p[0],y+z*p[1]) for p in P]));b.over(m,'#0a0205' if i%2 else '#8a0c18',.95);b.add(np.clip(m-gb(m,2.4),0,1),'#ff5a4a',.7)
    b.add(np.exp(-((Y-1040)/120.)**2)*(.4+.6*noise(44,(4,9),4)),'#c01020',.5);motes(b,110,7,'#ff8a6a');b.save('thessaly')
def lucien():  # đại sảnh xứ Grata lúc sáng sớm: vòm trắng ngà, cột mạ vàng, nắng rọi, cờ đỏ thẫm
    b=I('#6a5430','#1a1424');g=rg(41);cx=420;n=noise(61,(5,6),5)
    b.glow(cx,300,520,'#ffd878',.85);rays(b,cx,120,20,'#fff0c0',.55,1400,seed=9);b.add(np.clip(n-.45,0,1)*1.6*np.clip(1-Y/800,0,1),'#fff0d0',.35)
    for i in range(5):arch(b,cx,1130,150+i*68,620+i*30,'#ffe2a0',.30,8-i)
    for x,w,t in((40,54,110),(800,54,110),(150,30,300),(690,30,300)):pillar(b,x,w,t,'#2a2030','#ffd070',1 if x<420 else -1)
    for sx in(-1,1):
        x=cx+sx*300;m=mk(poly([(x-46,0),(x+46,0),(x+46,470),(x,420),(x-46,470)]));b.over(m,'#5a0e1c',.92);b.add(m*(np.cos((X-x)*.09)*.5+.5)**3,'#c02438',.5)
        t=mk(poly([(x-18,150),(x-9,185),(x,140),(x+9,185),(x+18,150),(x+14,215),(x-14,215)]));b.over(t,'#f0c860',1.)
    b.add(np.exp(-((Y-1000)/90.)**2),'#ffd890',.35);motes(b,110,11,'#fff0c0');fade(b,.45);b.save('lucien')
def soren():  # đêm tím: trăng khuyết lớn, vết chém chéo trời, sương tím bốc từ dưới lên
    b=I('#1c0a38','#05020c');g=rg(43);cx,cy=420,330;n=noise(63,(8,5),6);n2=noise(64,(10,6),5)
    b.glow(cx,cy,540,'#7a20e0',.75)
    d=np.hypot(X-cx,Y-cy);d2=np.hypot(X-cx-84,Y-cy+52);moon=np.clip((250-d)/3,0,1)*np.clip((d2-232)/3,0,1);b.add(moon+gb(moon,26)*1.2,'#e6c8ff',.95)
    for x0,y0,x1,y1,w,k in((40,880,800,90,9,1.3),(100,980,830,330,4,.9),(-20,560,520,40,3,.7)):
        L=math.hypot(x1-x0,y1-y0);u=((X-x0)*(x1-x0)+(Y-y0)*(y1-y0))/L**2;dd=np.abs((X-x0)*(y1-y0)-(Y-y0)*(x1-x0))/L;m=np.exp(-dd/(w*np.clip(np.sin(np.clip(u,0,1)*math.pi),.02,1)))*(u>0)*(u<1);b.add(m+gb(m,10)*.8,'#c060ff',k)
    b.add(np.clip(n-.46,0,1)*2.6*np.clip((Y-420)/600,0,1),'#9a30f0',.8);b.add(np.clip(n2-.55,0,1)*2.4*np.clip((Y-200)/700,0,1),'#ff60d0',.45)
    motes(b,130,13,'#d8a0ff');fade(b,.4);b.save('soren')
def ilaria():  # nhà hát gương: vòm xanh ngọc, mảnh gương lơ lửng, sương tím
    b=I('#10323c','#0a0620');g=rg(47);cx=420;n=noise(65,(7,6),5)
    b.glow(cx,340,520,'#5ae8d8',.7);rays(b,cx,200,18,'#d8fff8',.35,1300,seed=5);b.add(np.clip(n-.45,0,1)*2.*np.clip((Y-200)/800,0,1),'#7a5ae0',.6)
    for i in range(4):arch(b,cx,1130,190+i*70,600+i*34,'#a8fff0',.26,7-i)
    for i in range(26):
        x=float(g.uniform(20,820));y=float(g.uniform(20,760));r=float(g.uniform(14,60))*(.5+abs(x-cx)/500);a=float(g.uniform(0,6.3))
        P=[(x+r*math.cos(a+t)*k,y+r*math.sin(a+t)*k) for t,k in((0,1.3),(2.3,.5),(3.6,.9))];m=mk(poly(P));b.add(m*np.clip(1-(Y-y+r)/(2.4*r),0,1),'#c8fff8',.75);b.add(np.clip(m-np.roll(m,3,1),0,1),'#ffffff',.9)
    motes(b,100,17,'#c8fff0');fade(b,.45);b.save('ilaria')
def kai():  # đèo gió lúc hoàng hôn: trời cam ngọc, núi xa, vệt tốc độ, thư bay
    b=I('#d8743a','#0c3038');g=rg(48);n=noise(66,(4,8),5)
    b.glow(420,560,520,'#ffd080',.9);b.glow(420,80,460,'#2ad8c0',.6);b.add(np.clip(n-.48,0,1)*2.*np.clip(1-Y/760,0,1),'#fff0d8',.45)
    for base,hh,col in((830,260,'#28606a'),(940,240,'#123c46'),(1060,200,'#061c24')):
        P=[(-20,H+20)];x=-20
        while x<880:w=g.uniform(90,190);P+=[(x+w*.5,base-hh*g.uniform(.35,1.)),(x+w,base-hh*g.uniform(.05,.3))];x+=w
        b.over(mk(poly(P+[(880,H+20)])),col,1.)
    for i in range(70):
        y=float(g.uniform(0,900));x=float(g.uniform(-200,820));L=float(g.uniform(80,380));m=mk(poly([(x,y),(x+L,y-L*.16-2),(x+L,y-L*.16+2)]));b.add(m*np.clip((X-x)/L,0,1),'#d8fff4',float(g.uniform(.3,.9)))
    for i in range(14):
        x=float(g.uniform(30,810));y=float(g.uniform(30,700));r=float(g.uniform(14,30));a=float(g.uniform(-.6,.6));T=lambda px,py:(x+r*(px*math.cos(a)-py*math.sin(a)),y+r*(px*math.sin(a)+py*math.cos(a)))
        m=mk(poly([T(-1.4,-.8),T(1.4,-.8),T(1.4,.8),T(-1.4,.8)]));b.over(m,'#fff4e0',.9);b.over(mk(poly([T(-1.4,-.8),T(1.4,-.8),T(0,.15)])),'#e8b878',.8)
    motes(b,80,19,'#fff0d0');fade(b,.45);b.save('kai')
def bao():  # sân chùa trên núi lúc bình minh: mặt trời lớn, mái ngói, khí vàng cuộn
    b=I('#c0602a','#1a1028');g=rg(52);n=noise(67,(5,7),6);cx,cy=420,330
    b.glow(cx,cy,560,'#ffd060',.95);d=np.hypot(X-cx,Y-cy);b.add(np.clip((235-d)/3,0,1),'#ffe8a0',.8);rays(b,cx,cy,24,'#fff0c0',.35,1300,seed=12)
    for base,col,w in((700,'#6a2a2a',300),(860,'#3a1420',420)):
        for k,(dx,sc) in enumerate(((-300,1.),(300,.9))):
            x=cx+dx
            for j in range(3):
                y=base-j*105*sc;ww=(w*.5-j*38)*sc;b.over(mk(poly([(x-ww,y),(x-ww*.55,y-42*sc),(x+ww*.55,y-42*sc),(x+ww,y),(x+ww*.86,y-8),(x+ww*.5,y-18),(x-ww*.5,y-18),(x-ww*.86,y-8)])),col,1.);b.over(mk(poly([(x-ww*.45,y),(x+ww*.45,y),(x+ww*.45,y+62*sc),(x-ww*.45,y+62*sc)])),col,.95)
    b.add(np.clip(n-.45,0,1)*2.4*np.clip((Y-520)/500,0,1),'#ffb040',.7);motes(b,90,23,'#ffe0a0');fade(b,.45);b.save('bao')
def quill():  # đêm phố: trăng tròn lớn, mái nhà, lá bài bay
    b=I('#3a0c28','#0a0414');g=rg(53);cx,cy=420,320
    b.glow(cx,cy,520,'#ff3a6a',.6);d=np.hypot(X-cx,Y-cy);b.add(np.clip((270-d)/3,0,1)*(.75+.25*noise(68,(6,6),5)),'#ffe0e8',.9);b.add(np.exp(-np.abs(d-270)/40.),'#ff6a90',.8)
    x=-20
    while x<860:
        w=g.uniform(70,150);h=g.uniform(150,390)*(.55+.5*min(1,abs(x-cx)/300));y=1120-h
        b.over(mk(poly([(x,H+20),(x,y),(x+w*.5,y-g.uniform(14,60)),(x+w,y),(x+w,H+20)])),'#12040e',1.)
        for _ in range(9):
            px=x+g.uniform(8,w-14);py=y+g.uniform(14,h-30);b.add(mk(poly([(px,py),(px+7,py),(px+7,py+11),(px,py+11)])),'#ffc070',.8)
        x+=w
    for i in range(20):
        x=float(g.uniform(20,820));y=float(g.uniform(20,720));r=float(g.uniform(12,30));a=float(g.uniform(-1,1));T=lambda px,py:(x+r*(px*math.cos(a)-py*math.sin(a)),y+r*(px*math.sin(a)+py*math.cos(a)))
        m=mk(poly([T(-.7,-1),T(.7,-1),T(.7,1),T(-.7,1)]));b.over(m,'#fff4f0',.92);b.over(mk(poly([T(0,-.45),T(.32,0),T(0,.45),T(-.32,0)])),'#d01848',.95)
    motes(b,80,25,'#ffc0d0');fade(b,.45);b.save('quill')
def rowena():  # thư phòng phá án: đèn bàn vàng, bảng manh mối nối chỉ đỏ, sương
    b=I('#3a2612','#08100e');g=rg(54);cx=420
    b.glow(cx,300,500,'#ffc060',.75);b.glow(cx,900,520,'#1a8a7a',.5);P=[]
    for i in range(11):
        x=float(g.uniform(50,790));y=float(g.uniform(60,640));P.append((x,y));r=float(g.uniform(34,64));a=float(g.uniform(-.25,.25));T=lambda px,py:(x+r*(px*math.cos(a)-py*math.sin(a)),y+r*(px*math.sin(a)+py*math.cos(a)))
        b.over(mk(poly([T(-.8,-1),T(.8,-1),T(.8,1),T(-.8,1)])),'#e8d8b0',.75)
        for k in range(5):b.over(mk(poly([T(-.55,-.6+k*.32),T(.5,-.6+k*.32),T(.5,-.5+k*.32),T(-.55,-.5+k*.32)])),'#5a4a30',.7)
    for i in range(len(P)-1):
        (x0,y0),(x1,y1)=P[i],P[i+1];L=math.hypot(x1-x0,y1-y0)+1e-3;nx,ny=-(y1-y0)/L*1.6,(x1-x0)/L*1.6;b.over(mk(poly([(x0+nx,y0+ny),(x1+nx,y1+ny),(x1-nx,y1-ny),(x0-nx,y0-ny)])),'#c01830',.95)
    for x,y in P:b.add(np.exp(-((X-x)**2+(Y-y)**2)/60.),'#ff5060',1.4)
    b.add(np.clip(noise(69,(5,5),5)-.5,0,1)*2.*np.clip((Y-500)/500,0,1),'#c8fff0',.4);motes(b,60,27,'#ffe0b0');fade(b,.5);b.save('rowena')
def lysander():  # lâu đài băng giữa núi tuyết, cực quang
    b=I('#2a5a9a','#060c20');g=rg(61);n=noise(71,(3,9),6);b.glow(420,330,520,'#a8dcff',.75)
    for k,(c,y) in enumerate((('#60ffd8',200),('#6a90ff',330),('#b080ff',120))):
        w=y+70*np.sin(X/130+k*2)+90*(n-.5);b.add(np.exp(-np.abs(Y-w)/np.where(Y<w,150,16)),c,.42)
    for base,col,am in((760,'#3a689c',330),(900,'#1c3a68',250),(1040,'#0c1c3c',150)):
        for _ in range(9):x=g.uniform(-40,880);h=am*g.uniform(.5,1.);w=h*g.uniform(.5,.8);b.over(mk(poly([(x-w,H+20),(x-w*.5,base+40),(x,base-h),(x+w*.45,base+20),(x+w,H+20)])),col,1.);b.over(mk(poly([(x,base-h),(x-w*.16,base-h*.62),(x,base-h*.68),(x+w*.15,base-h*.60)])),'#e8f6ff',.8)
    for dx,h,w in((-300,420,46),(-225,300,34),(300,440,46),(230,310,34)):x=420+dx;b.over(mk(poly([(x-w,1000),(x-w,1000-h),(x,1000-h-150),(x+w,1000-h),(x+w,1000)])),'#5a94cc',.9);b.add(mk(poly([(x-w,1000),(x-w,1000-h),(x,1000-h-150),(x-w*.1,1000)])),'#c8f0ff',.35)
    motes(b,170,31,'#ffffff');fade(b,.45);b.save('lysander')
def selene():  # hồ đêm, trăng khuyết khổng lồ, mây bạc, sao
    b=I('#2a2a7a','#06061c');g=rg(62);cx,cy=430,340;n=noise(72,(5,5),6);d=np.hypot(X-cx,Y-cy);d2=np.hypot(X-cx-95,Y-cy+35)
    b.glow(cx,cy,560,'#8a96ff',.7);m=np.clip((300-d)/3,0,1);b.add(m*np.clip((d2-262)/5,0,1),'#fff2cc',1.15);b.add(m*(1-np.clip((d2-262)/5,0,1)),'#4a50a8',.30);b.add(np.exp(-np.abs(d-300)/30.)*.7,'#c8ccff',.6)
    b.add(np.clip(n-.5,0,1)*2.6*np.exp(-((Y-760)/170.)**2),'#b0b8ff',.7)
    r=np.clip((Y-860)/20,0,1);b.add(r*np.exp(-((X-cx)/(60+(Y-860)*.35))**2)*(.5+.5*np.sin(Y/5.+6*n)),'#ffeec0',.75)
    motes(b,200,33,'#fff4e0');fade(b,.42);b.save('selene')
def rosalind():  # vòm hồng hoàng hôn, cánh hoa bay
    b=I('#d8705a','#24080e');g=rg(63);cx=420;b.glow(cx,320,560,'#ffd8a0',1.0);rays(b,cx,240,22,'#fff0c8',.30,1300,seed=14)
    for r,w,c in((365,26,'#4a1a1c'),(330,9,'#ffe0a8')):b.over(np.clip((w-np.abs(np.hypot(X-cx,np.minimum(Y,430)-430)-r))/3,0,1)*np.where(Y<430,1,0)+np.where(Y>=430,np.clip((w-np.abs(np.abs(X-cx)-r))/3,0,1),0),c,.95)
    def ros(x,y,r,c1,c2):
        b.over(np.clip((r-np.hypot(X-x,Y-y))/2,0,1),c1,1.);t=np.arctan2(Y-y,X-x);q=np.hypot(X-x,Y-y)/r;b.add(np.clip(1-q,0,1)*(.5+.5*np.sin(q*17+t*2))*(q<1),c2,.8)
    for i in range(110):
        t=i/110*2-1;a=abs(t);x=cx+np.sign(t)*365 if a>.55 else cx+365*math.sin(t/.55*math.pi/2);y=430+(a-.55)/.45*760 if a>.55 else 430-365*math.cos(t/.55*math.pi/2)
        x+=g.uniform(-32,32);y+=g.uniform(-30,30)
        if i%3==0:b.over(np.clip((22-np.hypot((X-x)*.8+(Y-y)*.5,(Y-y)*1.5))/3,0,1),'#2a5a30',.9)
        ros(x,y,float(g.uniform(13,32)),['#a01c30','#d83a4c','#f0e0d0'][i%3],['#ff6a78','#ffa8a0','#ffffff'][i%3])
    motes(b,110,35,'#ffd0c0');fade(b,.45);b.save('rosalind')
def zane():  # đỉnh núi trong bão, tia sét lớn
    b=I('#2a4a9a','#060818');g=rg(64);n=noise(73,(5,4),6);b.add(np.clip(n-.38,0,1)*2.2*np.clip((760-Y)/500,0,1),'#7a9aff',.75);b.glow(430,380,480,'#ffd860',.6)
    def bolt(x,y,x2,y2,w,dep):
        P=[(x,y)];k=13
        for i in range(1,k):t=i/k;P.append((x+(x2-x)*t+g.uniform(-34,34),y+(y2-y)*t))
        P.append((x2,y2))
        for i in range(k):
            (a,c),(d,e)=P[i],P[i+1];L=math.hypot(d-a,e-c)+1e-3;tt=np.clip(((X-a)*(d-a)+(Y-c)*(e-c))/L**2,0,1);q=np.hypot(X-a-(d-a)*tt,Y-c-(e-c)*tt);b.add(np.exp(-q/(w*7)),'#ffb820',.40);b.add(np.clip((w-q)/1.6,0,1),'#fffbe0',1.)
            if dep and i in(3,6,8):bolt(a,c,a+g.uniform(-260,260),c+g.uniform(120,300),w*.45,0)
    bolt(250,-20,150,900,5.5,1);bolt(640,-20,730,860,5,1)
    for base,col in((940,'#1c2c5c'),(1060,'#0a1028')):
        for _ in range(9):x=g.uniform(-40,880);h=g.uniform(80,260);w=h*.8;b.over(mk(poly([(x-w,H+20),(x-w*.3,base-h*.5),(x,base-h),(x+w*.4,base-h*.4),(x+w,H+20)])),col,1.)
    motes(b,90,37,'#fff0a0');fade(b,.45);b.save('zane')
def nadia():  # đêm hội sa mạc: cồn cát, lều, lửa cuộn thành vòng
    b=I('#a83c18','#1c0610');g=rg(65);cx,cy=420,370;n=noise(74,(5,6),6);t=np.arctan2(Y-cy,X-cx);d=np.hypot(X-cx,Y-cy);b.glow(cx,cy,540,'#ffa040',.85)
    R=290+26*np.sin(t*5+n*7)+40*(n-.5);b.add(np.exp(-np.abs(d-R)/np.where(d>R,62*(.5+n),13)),'#ff7a20',1.1);b.add(np.exp(-np.abs(d-R)/9.),'#fff0a0',.9)
    for k,(base,c) in enumerate(((800,'#7a2c18'),(900,'#4a1814'),(1010,'#260a10'))):b.over(np.clip((Y-(base+46*np.sin(X/170+k*1.9)+22*np.sin(X/67+k)))/3,0,1),c,1.)
    for x,y,s in((110,880,95),(720,860,110),(235,850,60),(610,835,62)):b.over(mk(poly([(x-s,y),(x-s*.72,y-s*.55),(x,y-s*1.4),(x+s*.72,y-s*.55),(x+s,y)])),'#3a1014',1.);b.add(mk(poly([(x-s*.16,y),(x,y-s*.75),(x+s*.16,y)])),'#ffc050',1.)
    motes(b,190,39,'#ffd070');fade(b,.42);b.save('nadia')
def seg_(b,x0,y0,x1,y1,w,c,am=1.,ov=True):
    L=math.hypot(x1-x0,y1-y0)+1e-3;t=np.clip(((X-x0)*(x1-x0)+(Y-y0)*(y1-y0))/L**2,0,1);m=np.clip((w-np.hypot(X-x0-(x1-x0)*t,Y-y0-(y1-y0)*t))/1.5,0,1);(b.over if ov else b.add)(m,c,am)
def emeric():  # lòng tháp đồng hồ: mặt kính khổng lồ, bánh răng
    b=I('#1c5a58','#061212');g=rg(71);cx,cy=420,350;d=np.hypot(X-cx,Y-cy);b.glow(cx,cy,560,'#ffd890',.9);b.add(np.clip((300-d)/3,0,1),'#ffe8b8',.45)
    def cog(x,y,r,n,c,ph):
        a=np.arctan2(Y-y,X-x);q=np.hypot(X-x,Y-y);R=r*(1+.10*np.clip(np.sin(a*n+ph)*4,-1,1));m=np.clip((R-q)/2,0,1)*np.clip((q-r*.62)/2,0,1);sp_=np.clip((r*.09-np.abs(np.sin((a+ph)*2.5)*q))/2,0,1)*(q<r*.66);b.over(np.maximum(m,np.maximum(sp_,np.clip((r*.2-q)/2,0,1))),c,1.)
    for x,y,r,n,c in((60,120,150,14,'#3a2c14'),(800,170,130,12,'#3a2c14'),(40,820,210,20,'#241a0c'),(820,850,230,22,'#241a0c'),(700,640,90,10,'#6a5024'),(150,600,80,10,'#6a5024')):cog(x,y,r,n,c,float(g.uniform(0,6)))
    for r,w in((300,13),(268,4),(150,3)):b.over(np.clip((w-np.abs(d-r))/2,0,1),'#c8963c',1.)
    for i in range(12):a=i/12*2*math.pi;k=22 if i%3 else 40;seg_(b,cx+math.sin(a)*254,cy-math.cos(a)*254,cx+math.sin(a)*(254-k),cy-math.cos(a)*(254-k),5 if i%3 else 8,'#3a2a10')
    seg_(b,cx,cy,cx+math.sin(2.18)*150,cy-math.cos(2.18)*150,8,'#3a2a10');seg_(b,cx,cy,cx+math.sin(1.05)*225,cy-math.cos(1.05)*225,5,'#3a2a10')
    motes(b,120,41,'#ffe8b0');fade(b,.45);b.save('emeric')
def amara():  # đền nắng: mặt trời chính ngọ, cột sa thạch, tia sáng
    b=I('#e08a28','#3a1206');g=rg(72);cx,cy=420,300;d=np.hypot(X-cx,Y-cy);a=np.arctan2(Y-cy,X-cx);b.glow(cx,cy,620,'#fff0b0',1.);rays(b,cx,cy,30,'#fff8d8',.38,1400,seed=16)
    b.add(np.clip((190-d)/3,0,1),'#fffbe0',.9)
    for k in range(24):
        q=k/24*2*math.pi;l=330 if k%2==0 else 270;b.over(mk(poly([(cx+math.cos(q-.05)*208,cy+math.sin(q-.05)*208),(cx+math.cos(q)*l,cy+math.sin(q)*l),(cx+math.cos(q+.05)*208,cy+math.sin(q+.05)*208)])),'#fff0b0' if k%2==0 else '#ff9a30',.85)
    for x,w in((60,62),(780,62),(190,40),(650,40)):
        b.over(mk(poly([(x-w,H+20),(x-w*.86,330 if w>50 else 470),(x+w*.86,330 if w>50 else 470),(x+w,H+20)])),'#7a3a14' if w>50 else '#a85a20',1.)
        for k in(-.5,0,.5):seg_(b,x+k*w,350 if w>50 else 490,x+k*w*1.1,H,3,'#4a1e0a',.7)
        yy=330 if w>50 else 470;b.over(mk(poly([(x-w*1.25,yy-46),(x+w*1.25,yy-46),(x+w*.86,yy+6),(x-w*.86,yy+6)])),'#c87a30',1.)
    motes(b,150,43,'#fff0b0');fade(b,.4);b.save('amara')
def hector():  # lò rèn: miệng lò đỏ rực, xích, tàn lửa
    b=I('#3a1c14','#0c0606');g=rg(73);n=noise(75,(6,5),6);cx=420
    for r in range(17):
        for k in range(9):x=k*110+(r%2)*55-60;y=r*78;b.over(mk(poly([(x+3,y+3),(x+105,y+3),(x+105,y+73),(x+3,y+73)])),['#4a2418','#3c1c14','#542c1c'][int(g.integers(3))],.9)
    q=np.where(Y<470,np.hypot(X-cx,(Y-470)),np.abs(X-cx));b.over(np.clip((330-q)/3,0,1),'#1c0c08',1.);m=np.clip((292-q)/3,0,1);b.add(m*(.55+.9*np.clip(n-.2,0,1)),'#ff6a18',1.15);b.add(m*np.exp(-((X-cx)/170)**2-((Y-560)/300)**2),'#fff0a0',1.)
    b.glow(cx,520,620,'#ff7a20',.5)
    for x in(70,770):
        for k in range(13):y=k*62;b.over(np.clip((7-np.abs(np.hypot((X-x)/(15. if k%2 else 7.),(Y-y)/36.)*20-20))/2.,0,1),'#0c0808',1.);b.add(np.clip((2-np.abs(np.hypot((X-x)/(15. if k%2 else 7.),(Y-y)/36.)*20-23))/2.,0,1),'#ffa050',.6)
    motes(b,260,45,'#ffb050');fade(b,.45);b.save('hector')
def odessa():  # tranh thủy mặc: núi mực, mặt trời đỏ, cành mai
    b=I('#f0e8d8','#a8a09a');g=rg(74);n=noise(76,(6,8),6);cx=470
    b.over(np.clip((205-np.hypot(X-cx,Y-310))/3,0,1)*(.8+.3*n),'#d02a30',.95)
    for k,(base,am,c,al) in enumerate(((560,190,'#9a98a4',.65),(720,230,'#5a5a6c',.8),(900,200,'#26263a',.95))):
        x=np.arange(X.shape[1]);h=base-am*(.5+.5*np.sin(x/(95.+k*22)+k*2.1))*(.6+.4*np.sin(x/41.+k));yy=np.broadcast_to(h[None],Y.shape);b.over(np.clip((Y-yy)/6,0,1)*np.clip(1.15-(Y-yy)/(380.+k*200),0,1)*(.72+.5*n),c,al)
    P=[(-20,90),(110,150),(230,140),(330,215),(420,205)]
    for i in range(4):seg_(b,*P[i],*P[i+1],15-3.2*i,'#14141e')
    for x0,y0,x1,y1 in((110,150,180,70),(230,140,290,60),(230,140,250,250),(330,215,390,290)):seg_(b,x0,y0,x1,y1,4,'#14141e')
    for i in range(34):
        t=g.uniform(0,3.99);j=int(t);x=P[j][0]+(P[j+1][0]-P[j][0])*(t-j)+g.uniform(-52,52);y=P[j][1]+(P[j+1][1]-P[j][1])*(t-j)+g.uniform(-62,62);r=g.uniform(6,12)
        for a in range(5):b.over(np.clip((r*.66-np.hypot(X-x-r*.7*math.cos(a*1.257),Y-y-r*.7*math.sin(a*1.257)))/1.5,0,1),'#d83844',.95)
    for i in range(26):x,y,r=g.uniform(0,840),g.uniform(0,1100),g.uniform(2,11);b.over(np.clip((r-np.hypot(X-x,Y-y))/1.5,0,1),'#14141e',.8)
    b.a=b.a*.72;fade(b,.35);b.save('odessa')
def linnea():  # nhà hát dưới trăng: màn nhung, khuông nhạc sáng, nốt nhạc
    b=I('#5a3a9a','#120a28');g=rg(75);cx=420;b.glow(cx,320,560,'#ffd8f0',.85);b.add(np.clip((230-np.hypot(X-cx,Y-320))/3,0,1),'#fff0dc',.6)
    for s in(-1,1):
        u=(X-cx)*s;e=250+70*np.cos(np.clip(Y/760,0,1)*math.pi);b.over(np.clip((u-e)/4,0,1)*(.65+.35*np.sin(X/15.+Y/260.)),'#7a1c5a',1.)
    b.over(np.clip((105+34*np.abs(np.sin(X/84.))-Y)/3,0,1)*(.7+.3*np.sin(X/12.)),'#8a2468',1.);b.add(np.clip((4-np.abs(Y-105-34*np.abs(np.sin(X/84.))))/2,0,1),'#ffd890',.9)
    for k in range(5):w=430+k*30+95*np.sin(X/210.+.6);b.add(np.exp(-np.abs(Y-w)/2.2),'#ffe8c0',.95);b.add(np.exp(-np.abs(Y-w)/14.),'#c080ff',.25)
    for i in range(13):
        x=30+i*64+g.uniform(-14,14);y=430+int(g.integers(5))*30+95*math.sin(x/210.+.6);b.add(np.clip((1-np.hypot((X-x)*.92+(Y-y)*.38,(Y-y)*1.4-(X-x)*.2)/15)*8,0,1),'#fff4e0',1.);seg_(b,x+13,y-4,x+13,y-78,2.6,'#fff4e0',1.,False)
        if i%2:seg_(b,x+13,y-78,x+36,y-46,3,'#fff4e0',1.,False)
    motes(b,130,47,'#ffe0ff');fade(b,.45);b.save('linnea')
def severin():  # lâu đài dưới trăng máu, dơi, cửa sổ nhọn
    b=I('#6a0c1c','#0c0206');g=rg(76);cx,cy=420,310;n=noise(77,(6,6),6);d=np.hypot(X-cx,Y-cy);b.glow(cx,cy,540,'#ff3040',.8);b.add(np.clip((250-d)/3,0,1)*(.7+.4*n),'#ff8a70',.95);b.add(np.clip(n-.48,0,1)*2.6*np.clip((700-Y)/500,0,1),'#a01828',.6)
    for x,w,h in((90,84,520),(230,46,380),(610,52,410),(752,88,560),(-10,50,330),(860,50,350)):
        y=1120-h;b.over(mk(poly([(x-w*.5,H+20),(x-w*.5,y),(x-w*.62,y),(x,y-w*1.7),(x+w*.62,y),(x+w*.5,y),(x+w*.5,H+20)])),'#160408',1.)
        for k in range(3):q=y+50+k*84;b.add(mk(poly([(x-w*.12,q+36),(x-w*.12,q+8),(x,q-10),(x+w*.12,q+8),(x+w*.12,q+36)])),'#ff8a40',.95)
    b.over(mk(poly([(-10,H+20),(-10,930),(850,930),(850,H+20)])),'#100306',1.)
    for i in range(15):
        x,y,r,a=g.uniform(60,780),g.uniform(60,520),g.uniform(9,24),g.uniform(-.3,.3);T=lambda u,v:(x+r*(u*math.cos(a)-v*math.sin(a)),y+r*(u*math.sin(a)+v*math.cos(a)));b.over(mk(poly([T(0,.35),T(-.5,.05),T(-1.,.35),T(-1.7,.0),T(-1.,-.5),T(-.3,-.15),T(-.15,-.4),T(0,-.2),T(.15,-.4),T(.3,-.15),T(1.,-.5),T(1.7,0),T(1.,.35),T(.5,.05)])),'#120206',1.)
    motes(b,130,49,'#ff8070');fade(b,.45);b.save('severin')
def cassius():  # nhà ngục chìm: vòm đá, ánh nước xanh, xích treo
    b=I('#1c5a52','#030c0c');g=rg(77);cx=420;n=noise(78,(4,9),6);b.glow(cx,360,500,'#80ffd8',.75)
    for k in range(9):x=40+k*95+g.uniform(-24,24);b.add(np.exp(-((X-x-(Y*.16))/26.)**2)*np.clip(1-Y/900,0,1)*(.5+.7*n),'#a0ffe8',.34)
    q=np.where(Y<430,np.hypot(X-cx,Y-430),np.abs(X-cx));b.over(np.clip((q-330)/3,0,1),'#0a1c1c',1.);b.over(np.clip((15-np.abs(q-336))/2,0,1),'#2a5a50',1.)
    for i in range(16):
        a=math.pi*(1+i/15);seg_(b,cx+math.cos(a)*324,430+math.sin(a)*324,cx+math.cos(a)*352,430+math.sin(a)*352,2.4,'#061212')
    for k in range(7):x=cx-270+k*90;b.over(np.clip((8-np.abs(X-x))/2,0,1)*np.where(Y>150+.0028*(x-cx)**2,1,0)*.85,'#0c2420',1.)
    for x,L in((120,520),(205,360),(640,420),(735,560)):
        for k in range(int(L/34)):y=k*34;hw=11. if k%2 else 4.5;b.over(np.clip((3.6-np.abs(np.hypot((X-x)/hw,(Y-y)/21.)*11-11)),0,1),'#8ac8b0',.9)
    for i in range(46):x,y,r=g.uniform(60,780),g.uniform(60,1050),g.uniform(3,13);b.add(np.clip((1.6-np.abs(np.hypot(X-x,Y-y)-r)),0,1),'#d0fff0',.7)
    motes(b,90,51,'#a0ffe0');fade(b,.45);b.save('cassius')
def thalia():  # rạn san hô, tia nắng xuyên nước, vỏ sò lớn
    b=I('#2ab8b8','#04242c');g=rg(78);cx=420;n=noise(79,(4,8),6);b.glow(cx,120,560,'#e0fff8',.8)
    for k in range(10):x=20+k*88;b.add(np.exp(-((X-x-(Y*.20-60))/(22.+Y*.02))**2)*np.clip(1-Y/980,0,1)*(.4+.7*n),'#f0fff8',.32)
    cy=620;t=np.arctan2(X-cx,cy-Y);d=np.hypot(X-cx,Y-cy);R=430*(1+.035*np.cos(t*22))*(np.abs(t)<1.42);b.over(np.clip((R-d)/3,0,1)*.92,'#ffc8b4',1.);b.over(np.clip((R-d)/3,0,1)*np.clip(np.cos(t*22)*-1.6-.3,0,1),'#e88a78',.55);b.add(np.clip((R-d)/3,0,1)*np.exp(-d/190.),'#fff4e8',.7)
    def cor(x,y,l,a,w,c,dep):
        x1,y1=x+math.sin(a)*l,y-math.cos(a)*l;seg_(b,x,y,x1,y1,w,c)
        if dep:
            for k in(-1,1):cor(x1,y1,l*.72,a+k*g.uniform(.25,.55),w*.74,c,dep-1)
    for x,l,c in((60,130,'#ff6a5a'),(165,86,'#ff9a50'),(770,140,'#e84a78'),(670,92,'#ff8a70'),(300,60,'#c84a90'),(560,62,'#ff6a5a')):cor(x,1090,l,0,17,c,4)
    for i in range(60):x,y,r=g.uniform(20,820),g.uniform(40,1080),g.uniform(3,14);b.add(np.clip((1.6-np.abs(np.hypot(X-x,Y-y)-r)),0,1),'#ffffff',.8)
    fade(b,.4);b.save('thalia')
def barnaby():  # trời giấy gấp: mây giấy xếp lớp, mặt trời đỏ, đàn hạc
    b=I('#8ad0f0','#f0dcc0');g=rg(79);cx=420;b.over(np.clip((215-np.hypot(X-cx,Y-330))/2,0,1),'#f05a44',1.)
    for i in range(24):
        a=i/24*2*math.pi
        if i%2==0:b.over(mk(poly([(cx+math.cos(a)*226,330+math.sin(a)*226),(cx+math.cos(a+.13)*226,330+math.sin(a+.13)*226),(cx+math.cos(a+.17)*900,330+math.sin(a+.17)*900),(cx+math.cos(a-.04)*900,330+math.sin(a-.04)*900)])),'#c8ecfa',.38)
    for k,(base,c) in enumerate(((560,'#fff8ec'),(700,'#ffe0c4'),(830,'#f8a890'),(960,'#d86a58'))):
        x=np.arange(X.shape[1]);p=150.-k*8;u=(x+k*57)%p/p;h=base-(78-6*k)*np.sqrt(np.clip(1-(2*u-1)**2,0,1));yy=np.broadcast_to(h[None],Y.shape);b.over(np.clip((yy+0-Y+16)/16,0,1)*np.clip((Y-yy+16)/16,0,1)*.32,'#5a3020',1.);b.over(np.clip((Y-yy)/2,0,1),c,1.)
    for i in range(17):
        x,y,r,a=g.uniform(40,800),g.uniform(40,620),g.uniform(20,46),g.uniform(-.4,.4);T=lambda u,v:(x+r*(u*math.cos(a)-v*math.sin(a)),y+r*(u*math.sin(a)+v*math.cos(a)));w=['#ffffff','#fff0dc','#ff8a74'][i%3]
        b.over(mk(poly([T(0,.1),T(-1.25,-.8),T(-.35,.25)])),w,1.);b.over(mk(poly([T(0,.1),T(1.1,-1.0),T(.35,.25)])),w,1.);b.over(mk(poly([T(-.35,.25),T(0,.1),T(.35,.25),T(0,.55)])),'#e0c8b0',1.);b.over(mk(poly([T(.3,.25),T(1.15,-.15),T(1.45,.08),T(1.12,.0)])),w,1.);b.over(mk(poly([T(-.3,.25),T(-1.2,.15),T(-.1,.45)])),w,1.)
    b.a=b.a*.80;motes(b,50,53,'#ffffff');fade(b,.3);b.save('barnaby')
def ottilie():  # rừng nấm khổng lồ phát sáng lúc chạng vạng
    b=I('#4a7a50','#0a1a10');g=rg(80);cx=420;n=noise(80,(5,6),6);b.glow(cx,360,540,'#ffe8a0',.9);rays(b,300,-60,16,'#fff4c0',.28,1400,seed=18)
    for x,w in((30,46),(150,28),(700,30),(815,52),(560,18),(270,18)):b.over(np.clip((w*(1+np.clip((Y-900)/420,0,1))-np.abs(X-x-14*np.sin(Y/150.+x)))/3,0,1),'#1c2c18' if w>40 else '#2c4424',.95)
    def mus(x,y,s,c,al=1.):
        b.over(mk(poly([(x-s*.13,y),(x-s*.09,y-s*.9),(x+s*.09,y-s*.9),(x+s*.15,y)])),'#f0dcb8',al);dx=(X-x)/(s*.72);cap=np.clip((np.sqrt(np.clip(1-dx**2,0,1))*s*.62-(y-s*.78-Y))/2.,0,1)*np.clip((y-s*.78+s*.08*np.cos(dx*3)-Y)/2+1,0,1)*(np.abs(dx)<1);b.over(cap,c,al);b.add(cap*np.clip((y-s*1.1-Y)/(s*.4),0,1),'#ffd8b0',.4)
        for k in range(7):b.over(np.clip((s*g.uniform(.04,.08)-np.hypot(X-x-g.uniform(-.45,.45)*s,Y-y+s*g.uniform(.9,1.2)))/1.5,0,1),'#fff4dc',.95*al)
        b.glow(x,y-s*.7,s*.7,'#ffd080',.22)
    for a in((120,840,150,'#b8583c'),(720,820,170,'#4a88b8'),(60,1000,240,'#d8442c'),(790,1010,260,'#d8442c'),(230,980,120,'#5a9ad0'),(620,960,110,'#e87a40')):mus(*a)
    b.over(np.clip((Y-1010-14*np.sin(X/60.)-10*n)/6,0,1),'#16280f',1.);motes(b,200,55,'#e8ffa0');fade(b,.42);b.save('ottilie')
def gaspard():  # đại sảnh cờ: sàn ô phối cảnh, quân cờ khổng lồ, cửa tròn
    b=I('#6a5a40','#0c0a10');g=rg(81);cx=420;b.glow(cx,360,540,'#ffe8b8',1.);b.add(np.clip((230-np.hypot(X-cx,Y-340))/3,0,1),'#fff6dc',.6);rays(b,cx,340,20,'#fff4d0',.25,1300,seed=20)
    hz=640.;t=np.clip((Y-hz)/(H-hz),1e-3,1);wx=(X-cx)/(t*150+8);wz=11/(t+.10);chk=((np.floor(wx)+np.floor(wz))%2);fl=np.clip((Y-hz)/3,0,1);b.over(fl*chk*np.clip(t*3+.2,0,1),'#e8d8b0',.92);b.over(fl*(1-chk),'#14101a',.94)
    def piece(x,y,s,c,k):
        P=[(0,0),(.52,0),(.50,.14),(.40,.24),(.42,.34),(.28,.46),(.20,.9),(.17,1.5)]+([(.36,1.62),(.20,1.72),(.36,2.2),(.30,2.32),(.08,2.34),(.08,2.46),(.2,2.46),(.2,2.56),(.08,2.56),(.08,2.72),(0,2.72)] if k==0 else [(.42,1.62),(.42,2.05),(.26,2.05),(.26,1.92),(.12,1.92),(.12,2.05),(0,2.05)] if k==1 else [(.32,1.6),(.18,1.68),(.32,1.95),(.24,2.2),(0,2.3)])
        b.over(mk(poly([(x+a*s,y-q*s) for a,q in P]+[(x-a*s,y-q*s) for a,q in P[::-1]])),c,1.);b.add(mk(poly([(x-a*s*.86,y-q*s) for a,q in P]+[(x-a*s*.52,y-q*s) for a,q in P[::-1]])),'#ffd890' if c<'#8' else '#ffffff',.20)
    for a in((90,760,170,'#1a1420',0),(752,770,170,'#e8dcc0',0),(215,700,96,'#e8dcc0',1),(628,700,96,'#1a1420',1),(20,980,230,'#e8dcc0',2),(825,990,230,'#1a1420',2)):piece(*a)
    motes(b,110,57,'#fff0c0');fade(b,.4);b.save('gaspard')
def quentin():  # nhà ga ma: đầu tàu đang tới, vòm kính, khói xanh
    b=I('#144a4c','#030a0e');g=rg(82);cx=420;n=noise(81,(5,6),6);b.glow(cx,430,460,'#90fff0',.7)
    for k in range(7):r=430-k*18-k*k*3;b.over(np.clip((6-np.abs(np.hypot(X-cx,np.minimum(Y-470,0))-r))/2,0,1)*(Y<470)+np.clip((6-np.abs(np.abs(X-cx)-r))/2,0,1)*(Y>=470),'#0a2226',.95)
    for i in range(13):a=math.pi*(1+i/12);seg_(b,cx+math.cos(a)*215,470+math.sin(a)*215,cx+math.cos(a)*432,470+math.sin(a)*432,3,'#0a2226')
    for s in(-1,1):b.over(mk(poly([(cx+s*30,560),(cx+s*42,560),(cx+s*300,H+20),(cx+s*255,H+20)])),'#7affe8',.9)
    for i in range(13):t=(i/12)**2;y=570+t*560;w=60+t*330;b.over(mk(poly([(cx-w,y),(cx+w,y),(cx+w*1.04,y+6+t*26),(cx-w*1.04,y+6+t*26)])),'#0c2024',.85)
    d=np.hypot(X-cx,Y-400);b.over(np.clip((165-d)/3,0,1),'#0c1c20',1.);b.over(np.clip((9-np.abs(d-160))/2,0,1),'#c89a48',1.);b.over(mk(poly([(cx-190,520),(cx+190,520),(cx+150,640),(cx-150,640)])),'#0c1c20',1.);b.over(mk(poly([(cx-34,250),(cx-46,130),(cx+46,130),(cx+34,250)])),'#0c1c20',1.)
    for k in range(-5,6):seg_(b,cx+k*13,540,cx+k*27,650,3.4,'#c89a48')
    b.glow(cx,390,90,'#ffffff',1.6);b.glow(cx,390,240,'#a0fff0',.8);b.add(np.clip(n-.42,0,1)*2.6*np.clip((Y-60)/300,0,1)*np.clip((700-Y)/500,0,1),'#b0fff0',.45)
    for s in(-1,1):
        for y,z in((560,60),(700,95)):x=cx+s*(330+(y-560)*.4);seg_(b,x,y-150,x,y+260,6,'#081418');b.glow(x,y-160,z,'#ffb050',1.1)
    motes(b,130,59,'#c0fff0');fade(b,.45);b.save('quentin')
def ingrid():  # thiên văn đài: dải ngân hà, chòm sao khâu chỉ sáng, vòng thiên cầu
    b=I('#1c2474','#04051a');g=rg(83);cx=420;n=noise(82,(4,4),7);u=(X-cx)*.62+(Y-430)*.78;b.add(np.exp(-(u/(150.+60*n))**2)*(.3+1.1*n),'#8a9cff',.95);b.add(np.exp(-(u/52.)**2)*np.clip(n-.3,0,1)*2,'#ffd8f0',.8)
    for r,k in((330,1.),(330,.42),(330,.72)):b.over(np.clip((4-np.abs(np.hypot((X-cx)/k if k<1 else X-cx,(Y-400))-r)*(.6 if k<1 else 1))/2,0,1),'#f0cc80',.75)
    b.over(np.clip((5-np.abs(np.hypot(X-cx,(Y-400)/.36)-330)*.4)/2,0,1),'#f0cc80',.75)
    P=[(90,130),(210,90),(330,170),(470,120),(600,190),(740,110),(780,300),(690,420),(150,360),(60,520),(210,610),(640,640),(770,560),(330,60)];E=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(0,8),(8,9),(9,10),(7,12),(12,11),(1,13),(13,3)]
    for i,j in E:seg_(b,*P[i],*P[j],1.6,'#fff0c0',.9,False)
    for i,(x,y) in enumerate(P):
        r=15 if i%3==0 else 10;b.glow(x,y,r*3,'#a0b0ff',.9)
        for a in range(4):q=a*math.pi/4;l=r*2.3 if a%2==0 else r;b.add(np.clip((1-np.abs((X-x)*math.cos(q)+(Y-y)*math.sin(q))/l)*4,0,1)*np.clip((2.2-np.abs(-(X-x)*math.sin(q)+(Y-y)*math.cos(q))*(1+np.hypot(X-x,Y-y)/l*2))/1.5,0,1),'#fffbe8',1.)
    for k in range(3):x=cx+(k-1)*330;b.over(mk(poly([(x-190,H+20),(x-150,960+abs(k-1)*-40),(x-60,900),(x+60,910),(x+150,960),(x+190,H+20)])),'#070820',.95)
    motes(b,260,61,'#ffffff');fade(b,.4);b.save('ingrid')
def barth():  # biển đêm: tàu ma, trăng xanh, sóng lớn
    b=I('#145a58','#020c12');g=rg(84);cx,cy=440,300;n=noise(83,(5,5),6);d=np.hypot(X-cx,Y-cy);b.glow(cx,cy,500,'#80ffd8',.7);b.add(np.clip((205-d)/3,0,1)*(.75+.3*n),'#e0fff0',.95);b.add(np.clip(n-.5,0,1)*2.4*np.clip((620-Y)/420,0,1),'#5ac8b0',.5)
    S='#04181a'
    for x,h in((250,420),(400,520),(545,400)):
        seg_(b,x,720,x,720-h,5,S)
        for k,(yy,w,hh) in enumerate(((.42,92,130),(.74,66,96))):y=720-h*yy-60;b.over(mk(poly([(x-w,y+hh*.5),(x-w*.84,y-hh*.5),(x+w*.84,y-hh*.5),(x+w,y+hh*.5),(x+w*.5,y+hh*.36),(x,y+hh*.52),(x-w*.45,y+hh*.34)])),'#0c3a38',.94);b.add(mk(poly([(x-w,y+hh*.5),(x-w*.84,y-hh*.5),(x-w*.3,y-hh*.5),(x-w*.4,y+hh*.4)])),'#60e8c0',.16)
    b.over(mk(poly([(120,700),(150,640),(210,690),(600,700),(700,640),(770,590),(735,700),(650,840),(200,850)])),S,1.);seg_(b,690,660,830,560,5,S)
    for k in range(6):b.glow(230+k*76,755,18,'#50ffc8',1.3)
    for k in range(3):b.glow(152+k*22,668,10,'#ffc060',1.4)
    for k,(base,c,am) in enumerate(((800,'#0c4a48',34),(890,'#083436',44),(990,'#04181c',52))):
        w=base+am*np.sin(X/(88.+k*14)+k*2)+am*.4*np.sin(X/37.+k);b.over(np.clip((Y-w)/3,0,1),c,1.);b.add(np.exp(-np.abs(Y-w-4)/5.),'#a0ffe0',.5)
    motes(b,130,63,'#a0ffe0');fade(b,.45);b.save('barth')
def orsolya():  # sân khấu rối: màn đỏ, đèn chiếu, đôi tay gỗ và dây
    b=I('#8a1c30','#140408');g=rg(85);cx=420
    b.over(np.ones_like(X)*(.5+.5*np.sin(X/21.+.5*np.sin(Y/300.))),'#5a0c1c',.55);b.glow(cx,420,470,'#ffe0b0',1.);b.over(mk(poly([(cx-60,-20),(cx+60,-20),(cx+330,H),(cx-330,H)]))*.30,'#fff0d8',1.)
    b.over(np.clip((118+42*np.abs(np.sin(X/67.))-Y)/3,0,1)*(.75+.25*np.sin(X/11.)),'#b82038',1.);b.over(np.clip((5-np.abs(Y-118-42*np.abs(np.sin(X/67.))))/2,0,1),'#ffd080',1.)
    for s in(-1,1):
        u=(X-cx)*s;e=300+60*np.cos(np.clip(Y/820,0,1)*math.pi)-40*np.exp(-((Y-640)/70.)**2);b.over(np.clip((u-e)/4,0,1)*(.7+.3*np.sin(X/13.)),'#a01830',1.);b.over(np.clip((9-np.abs(Y-640))/2,0,1)*(u>e-6),'#ffd080',1.)
        px,py=cx+s*205,250;w='#c8935a'
        b.over(np.clip((1-np.hypot((X-px)/58,(Y-py)/50))*20,0,1),w,1.);seg_(b,px,py-40,px+s*14,py-120,24,w)
        for i in range(5):
            a=(-.62+.31*i)-s*.12;l=(92,112,118,104,74)[i];x1,y1=px+math.sin(a)*48,py+math.cos(a)*44;x2,y2=px+math.sin(a)*(48+l*.5),py+math.cos(a)*(44+l*.5);x3,y3=x2+math.sin(a*.4)*l*.5,y2+math.cos(a*.4)*l*.5
            seg_(b,x1,y1,x2,y2,10,w);seg_(b,x2,y2,x3,y3,8,w)
            for x,y in((x1,y1),(x2,y2)):b.over(np.clip((10-np.hypot(X-x,Y-y))/2,0,1),'#f0c870',1.)
            seg_(b,x3,y3,cx+(i-2)*46+s*28,H,1.1,'#ffe8e0',.75,False)
    b.over(np.clip((Y-1010)/3,0,1)*(.8+.2*np.sin(X/40.)),'#3a1408',1.);motes(b,130,65,'#ffe0c0');fade(b,.38);b.save('orsolya')
def finn():  # hồ đêm: trăng khổng lồ, bóng cá lớn dưới nước, đèn lồng nổi
    b=I('#1c3c8a','#030816');g=rg(91);cx=430;n=noise(91,(5,6),6);d=np.hypot(X-cx,Y-330);b.glow(cx,330,560,'#a0c8ff',.8);b.add(np.clip((265-d)/3,0,1)*(.80+.28*n),'#fff4cc',1.1);b.add(np.clip(n-.5,0,1)*2.4*np.exp(-((Y-520)/120.)**2),'#a8c8ff',.6)
    for k,(base,am,c) in enumerate(((640,90,'#122a5c'),(690,60,'#0a1a40'))):x=np.arange(X.shape[1]);h=base-am*(.5+.5*np.sin(x/(100.-k*20)+k*2.4));b.over(np.clip((Y-np.broadcast_to(h[None],Y.shape))/3,0,1),c,1.)
    w=np.clip((Y-700)/2,0,1);b.over(w,'#08183c',1.);b.add(w*np.exp(-((X-cx)/(70+(Y-700)*.45))**2)*(.35+.65*np.sin(Y/6.+9*n)),'#fff0c0',.8)
    fx,fy=400,930;q=np.hypot((X-fx)/300,(Y-fy)/88);b.add(np.clip((1-q)*3,0,1)*w,'#2a6aff',.55);b.over(mk(poly([(fx+260,fy),(fx+400,fy-90),(fx+360,fy),(fx+400,fy+90)])),'#1c50c8',.8);b.glow(fx-200,fy-14,26,'#ffe890',1.8)
    for k in range(4):b.add(np.clip((2.4-np.abs(np.hypot(X-fx,(Y-fy)*3.2)-330-k*52)*.7),0,1)*w,'#a0d0ff',.6)
    for i in range(12):x,y=g.uniform(20,820),g.uniform(720,1090);r=6+(y-700)*.035;b.over(np.clip((r*1.3-np.maximum(np.abs(X-x),np.abs(Y-y+r)))/2,0,1),'#ffb84a',1.);b.glow(x,y-r,r*5,'#ffb040',.7)
    motes(b,170,71,'#fff4d8');fade(b,.42);b.save('finn')
GCOL=['#ff3a70','#3a98ff','#ffb830','#3ad080','#b060ff']
def aub():  # lòng thánh đường: cửa hoa hồng, vòm nhọn, vệt nắng nhiều màu
    b=I('#4a3a50','#0e0a14');g=rg(92);cx,cy=420,350;d=np.hypot(X-cx,Y-cy);a=np.arctan2(X-cx,cy-Y);b.glow(cx,cy,560,'#ffe8d0',.9)
    for r in range(8):
        for k in range(16):pass
    for r0,r1,nn,o in((195,300,16,0),(92,186,12,1),(26,84,8,2)):
        s_=((a/(2*np.pi))*nn+.5)%1-.5;idx=(np.floor((a/(2*np.pi))*nn+.5).astype(int)+o)%5;m=np.clip((d-r0)/2,0,1)*np.clip((r1-d)/2,0,1)*np.clip((.40+.06*np.cos((d-r0)/(r1-r0)*3.14)-np.abs(s_))*60,0,1)
        for j in range(5):b.add(m*(idx==j),GCOL[j],1.05)
    for r,w in((304,10),(190,6),(88,5),(20,14)):b.over(np.clip((w-np.abs(d-r))/2,0,1),'#e8c890',1.)
    for i in range(9):
        x=70+i*88;b.add(np.exp(-((X-cx-(x-cx)*np.clip((Y-cy)/420,0,2.2))/(18.+Y*.03))**2)*np.clip((Y-cy-120)/200,0,1)*np.clip(1.25-Y/1150,0,1),GCOL[i%5],.42)
    for s in(-1,1):
        for k,(x,w,c) in enumerate(((395,64,'#1c1420'),(318,34,'#33283a'),(268,20,'#4a3a50'))):
            px=cx+s*x;b.over(np.clip((w-np.abs(X-px))/2,0,1)*np.clip((Y-250-k*34)/3,0,1),c,1.);b.add(np.clip((3-np.abs(X-px+s*w*.7))/2,0,1)*np.clip((Y-250)/3,0,1),'#ffd8b0',.35)
    for k,(R,c,w) in enumerate(((560,'#1c1420',40),(470,'#33283a',22),(400,'#4a3a50',13))):
        for s in(-1,1):q=np.hypot(X-(cx-s*(R-330+k*20)),Y-440);b.over(np.clip((w-np.abs(q-R))/2,0,1)*(((X-cx)*s)>-2)*(Y<445),c,1.)
    b.over(np.clip((Y-1010)/3,0,1),'#140e18',.9);motes(b,130,73,'#fff0e0');fade(b,.4);b.save('aub')
def meli():  # trong lòng tổ ong: vách lục giác phát sáng, mật chảy, ong
    b=I('#c87010','#180a02');g=rg(93);cx=420;n=noise(93,(5,6),6);b.glow(cx,380,560,'#ffe070',1.)
    s=62.;yy=Y/(s*1.5);r0=np.floor(yy).astype(int);best=np.full(X.shape,9e9);sec=np.full(X.shape,9e9);idv=np.zeros(X.shape)
    for dr in(-1,0,1):
        r=r0+dr
        for dc in(-1,0,1):
            c=np.floor(X/(s*1.732)-(r%2)*.5+.5)+dc;hx=(c+(r%2)*.5)*s*1.732;hy=r*s*1.5;q=np.hypot(X-hx,Y-hy);m=q<best;sec=np.where(m,best,np.minimum(sec,q));idv=np.where(m,(c*7+r*13)%11,idv);best=np.where(m,q,best)
    e=np.clip((sec-best)/9,0,1);near=np.exp(-(np.hypot(X-cx,Y-400)/470)**2);b.over(1-np.clip(e*1.6-.35,0,1),'#5a2a06',.95);b.add(np.clip(e-.5,0,1)*2*(.15+.85*(idv%3==0))*(.35+.8*near),'#ffb020',.75);b.add(np.clip(e-.8,0,1)*5*(idv%5==0),'#fff0a0',.45)
    for x,L in((70,380),(140,240),(700,300),(775,460),(620,180),(230,150)):w=15+L*.02;b.over(np.clip((w*(1-.45*np.clip(Y/L,0,1))-np.abs(X-x))/2,0,1)*(Y<L),'#ffb428',.95);b.over(np.clip((w*.95-np.hypot(X-x,(Y-L)*.8))/2,0,1),'#ffb428',1.);b.add(np.clip((3-np.abs(X-x+w*.3)),0,1)*(Y<L),'#fff4c0',.7)
    for i in range(12):
        x,y,r,a=g.uniform(40,800),g.uniform(60,900),g.uniform(13,25),g.uniform(-.6,.6)
        T=lambda u,v:(x+r*(u*math.cos(a)-v*math.sin(a)),y+r*(u*math.sin(a)+v*math.cos(a)));q=np.hypot(((X-x)*math.cos(a)+(Y-y)*math.sin(a))/1.35,(-(X-x)*math.sin(a)+(Y-y)*math.cos(a)))
        for k in(-.5,.35):wx,wy=T(k,-1.15);b.add(np.clip((r*.85-np.hypot(X-wx,(Y-wy)*1.2))/2,0,1),'#fff4d0',.5)
        b.over(np.clip((r*.72-q)/1.5,0,1),'#2a1406',1.);b.over(np.clip((r*.72-q)/1.5,0,1)*(np.sin(((X-x)*math.cos(a)+(Y-y)*math.sin(a))/r*7)>0),'#ffc030',1.)
    motes(b,170,75,'#fff0a0');fade(b,.45);b.save('meli')
def lenore():  # buồng tối: đèn đỏ, dây phơi ảnh, phim cuộn
    b=I('#7a0c18','#0c0204');g=rg(94);cx=420;n=noise(94,(6,6),6);b.glow(cx,250,520,'#ff4050',1.);b.add(np.clip((92-np.hypot(X-cx,Y-215))/3,0,1),'#ffd8d0',1.);b.over(mk(poly([(cx-150,165),(cx-60,70),(cx+60,70),(cx+150,165)])),'#140406',1.);seg_(b,cx,0,cx,80,5,'#140406');b.over(mk(poly([(cx-100,170),(cx+100,170),(cx+420,H),(cx-420,H)]))*.16,'#ff9080',1.)
    for j,(y0,sg) in enumerate(((330,46),(560,60),(800,52))):
        yl=y0+sg*(1-((X-cx)/430)**2);b.over(np.clip((2.6-np.abs(Y-yl))/1.5,0,1),'#e8c8c0',.9)
        for k in range(5):
            x=60+k*180+j%2*70+g.uniform(-14,14)
            if x>800:continue
            y=y0+sg*(1-((x-cx)/430)**2);a=g.uniform(-.13,.13);w,h=56,72;T=lambda u,v:(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a))
            b.over(mk(poly([T(-w,0),T(w,0),T(w,h*2),T(-w,h*2)])),'#f0d8cc',.96);b.over(mk(poly([T(-w+8,9),T(w-8,9),T(w-8,h*2-30),T(-w+8,h*2-30)])),['#5a1a1c','#3a1418','#7a2a28'][(j+k)%3],1.);px,py=T(0,h*.72);b.over(np.clip((17-np.hypot(X-px,Y-py))/1.5,0,1),'#f0c0b0',.75);b.over(mk(poly([T(-32,h*2-30),T(-24,h*1.12),T(24,h*1.12),T(32,h*2-30)])),'#f0c0b0',.75);b.over(mk(poly([T(-5,-13),T(5,-13),T(5,13),T(-5,13)])),'#14080a',1.)
    for s in(-1,1):
        xc=cx+s*(385+22*np.sin(Y/120.+s));u=X-xc;b.over(np.clip((34-np.abs(u))/2,0,1),'#120406',1.);b.over(np.clip((20-np.abs(u))/1.5,0,1)*((Y%70)<58),'#6a1c20',.9);b.over(np.clip((4-np.abs(np.abs(u)-27))/1.2,0,1)*((Y%22)<11),'#f0c8c0',.9)
    motes(b,110,77,'#ffb0a0');fade(b,.42);b.save('lenore')
def auguste():  # bếp hoàng gia: cột lửa flambé, chảo đồng treo, vòm gạch
    b=I('#a85420','#180804');g=rg(95);cx=420;n=noise(95,(5,7),7);b.glow(cx,470,560,'#ffc860',1.)
    for r in range(15):
        for k in range(8):x=k*120+(r%2)*60-60;y=r*80;b.over(mk(poly([(x+3,y+3),(x+115,y+3),(x+115,y+75),(x+3,y+75)])),['#f0dcc0','#e8d0b0','#f8e8d0'][int(g.integers(3))],.30)
    q=np.where(Y<480,np.hypot(X-cx,Y-480),np.abs(X-cx));b.over(np.clip((345-q)/3,0,1),'#7a2c10',1.);b.glow(cx,420,380,'#ff9a30',.7);b.over(np.clip((13-np.abs(q-345))/2,0,1),'#e8b860',1.)
    m=np.clip((330-q)/4,0,1);fl=np.zeros_like(X)
    for x,h,w in((cx,1010,190),(cx-170,800,120),(cx+170,850,125),(cx-80,930,140),(cx+95,900,135)):t=np.clip((1050-Y)/h,0,1.3);xc=x+34*np.sin(Y/58.+x)*t+46*(n-.5)*t;fl=np.maximum(fl,np.clip((w*np.clip(1-t,0,1)**.62*(.6+.9*np.sin(np.clip(t,0,1)*2.4))-np.abs(X-xc))/40,0,1)*(t<1))
    b.add(m*fl,'#ff6a10',1.1);b.add(m*np.clip(fl*1.6-.6,0,1),'#ffd040',.9);b.add(m*np.clip(fl*2.4-1.5,0,1),'#fffbe0',.8)
    seg_(b,0,92,840,92,7,'#2a120a')
    for x,r,kind in((70,58,0),(190,40,1),(300,34,0),(540,36,1),(650,44,0),(775,60,0)):
        seg_(b,x,92,x,150,4,'#2a120a');seg_(b,x,150,x,190+r*.5,8,'#5a2a14');y=190+r*1.4
        if kind:b.over(np.clip((r-np.hypot((X-x)*1.1,Y-y))/2,0,1)*(Y>y-r*.5),'#d8dce4',1.)
        else:b.over(np.clip((r-np.hypot(X-x,Y-y))/2,0,1),'#d8783a',1.);b.add(np.clip((r*.8-np.hypot(X-x+r*.2,Y-y+r*.2))/r,0,1),'#ffe0a0',.8);b.over(np.clip((4-np.abs(np.hypot(X-x,Y-y)-r*.86))/2,0,1),'#7a3414',.8)
    motes(b,230,79,'#ffd070');fade(b,.4);b.save('auguste')
def thad():  # hố khai quật: xương khổng lồ trong vách đất, đèn, tầng địa chất
    b=I('#c8904a','#1a0e06');g=rg(101);cx=430;n=noise(101,(5,7),7);b.glow(cx,300,540,'#ffe8a8',1.)
    for k in range(9):
        yb=150+k*108+22*np.sin(X/(120.+k*9)+k*1.7)+26*(n-.5);b.over(np.clip((Y-yb)/3,0,1),['#b8803c','#8a5a2a','#a87038','#6a4220','#805028','#523218','#6a4220','#3a2210','#241408'][k],.80);b.add(np.exp(-np.abs(Y-yb)/3.),'#ffe0a0',.30)
    B='#f4e6c4';D_='#5a3818'
    def bn(x0,y0,x1,y1,w):seg_(b,x0+4,y0+6,x1+4,y1+6,w+2,D_,.55);seg_(b,x0,y0,x1,y1,w,B)
    P=[(60,520),(130,440),(215,385),(305,355),(400,350),(495,365),(580,400)]
    for i in range(6):bn(*P[i],*P[i+1],10)
    for i,(x,y) in enumerate(P):
        b.over(np.clip((19-np.hypot(X-x,Y-y))/2,0,1),B,1.);bn(x,y-14,x-6,y-52,6)
        if 1<=i<=5:L=190-22*abs(i-3);bn(x,y+12,x+26,y+L*.5,8);bn(x+26,y+L*.5,x-4,y+L,7)
    hx,hy=690,440;b.over(np.clip((1-np.hypot((X-hx)/96,(Y-hy)/66))*30,0,1),B,1.);b.over(mk(poly([(hx+20,hy-52),(hx+170,hy-10),(hx+170,hy+44),(hx-20,hy+58)])),B,1.);b.over(mk(poly([(hx-50,hy+66),(hx+160,hy+92),(hx+150,hy+122),(hx-60,hy+96)])),B,1.);b.over(np.clip((25-np.hypot(X-hx-4,Y-hy+12))/2,0,1),'#1c0e06',1.);b.glow(hx-4,hy-12,30,'#60ffb0',1.7);b.over(np.clip((13-np.hypot(X-hx-96,Y-hy+16))/2,0,1),'#1c0e06',1.)
    for k in range(7):b.over(mk(poly([(hx+22+k*20,hy+46),(hx+38+k*20,hy+46),(hx+30+k*20,hy+78)])),'#fffaf0',1.)
    for x in(110,740):seg_(b,x,-10,x,130,3,'#2a1808');b.glow(x,150,70,'#ffe090',1.5)
    motes(b,170,81,'#ffe8b8');fade(b,.42);b.save('thad')
def cosima():  # phòng may: vải buông, bàn tay chỉ vàng, kéo lớn, cuộn chỉ
    b=I('#a83898','#16061c');g=rg(102);cx=420;b.glow(cx,340,540,'#ffd8f0',1.)
    for k in range(9):
        x=k*105+10;c=['#d85ac0','#7a2a8a','#f0b050','#a83898','#5a1c6a'][k%5];w=62+10*np.sin(Y/150.+k);b.over(np.clip((w-np.abs(X-x-16*np.sin(Y/210.+k*1.4)))/3,0,1)*(.66+.34*np.sin((X-x)/9.+np.sin(Y/90.)))*np.clip((X-cx)**2/52000.-.22,0,1),c,1.)
    q=np.hypot(X-cx,Y-350)
    for r,w in((305,5),(280,2),(190,3)):b.add(np.clip((w-np.abs(q-r))/1.5,0,1),'#ffe0a0',.95)
    pt=[(cx+math.sin(i/11*2*math.pi)*292,350-math.cos(i/11*2*math.pi)*292) for i in range(11)]
    for i in range(11):seg_(b,*pt[i],*pt[(i+4)%11],1.7,'#ffe4a8',.8,False)
    for x,y in pt:b.over(np.clip((9-np.hypot(X-x,Y-y))/1.5,0,1),'#ffd070',1.)
    for s in(-1,1):b.over(mk(poly([(cx-s*4,405),(cx+s*24,360),(cx+s*118,40),(cx+s*96,36),(cx-s*10,350)])),'#e8e8f8',.92);seg_(b,cx,390,cx-s*62,560,13,'#ffd070');b.over(np.clip((12-np.abs(np.hypot(X-cx+s*92,(Y-640)*.86)-58))/2,0,1),'#ffd070',1.)
    b.over(np.clip((17-np.hypot(X-cx,Y-392))/2,0,1),'#ff60d0',1.)
    for x,y,c in((90,1010,'#e02a5a'),(200,1040,'#f0b030'),(660,1030,'#3a8ae0'),(765,1000,'#50c070')):b.over(mk(poly([(x-44,y-70),(x+44,y-70),(x+44,y-56),(x+32,y-50),(x+32,y+50),(x+44,y+56),(x+44,y+70),(x-44,y+70),(x-44,y+56),(x-32,y+50),(x-32,y-50),(x-44,y-56)])),'#c8925a',1.);b.over(np.clip((36-np.abs(X-x))/2,0,1)*np.clip((48-np.abs(Y-y))/2,0,1)*(.75+.25*np.sin(Y/2.2)),c,1.)
    motes(b,150,83,'#ffe0f8');fade(b,.42);b.save('cosima')
def phil():  # bản đồ cổ phủ trời, la bàn lớn, tàu và núi giấy
    b=I('#f0d8a0','#8a6a3c');g=rg(103);cx=430;n=noise(103,(6,8),7);b.over(np.clip(n-.42,0,1)*2.2,'#c89850',.45)
    for k in range(1,8):b.over(np.clip((1.3-np.abs(X-k*105-20*np.sin(Y/300.)))/1,0,1),'#3a7a80',.4);b.over(np.clip((1.3-np.abs(Y-k*140-16*np.sin(X/260.)))/1,0,1),'#3a7a80',.4)
    for x,y,r,c in((130,240,170,'#a8c898'),(760,420,190,'#d8b878'),(180,800,180,'#b8d0a0'),(700,900,170,'#a8c898')):
        a=np.arctan2(Y-y,X-x);R=r*(.82+.18*np.sin(a*3+x)+.10*np.sin(a*7+y));q=np.hypot(X-x,Y-y);b.over(np.clip((R-q)/2,0,1),c,.9);b.over(np.clip((3.2-np.abs(q-R))/1.5,0,1),'#6a4020',.9)
        for k in(1.07,1.14):b.over(np.clip((1.8-np.abs(q-R*k))/1.2,0,1),'#3a8a90',.6)
        for _ in range(6):u,v=x+g.uniform(-.5,.5)*r,y+g.uniform(-.45,.45)*r;b.over(mk(poly([(u-24,v+16),(u,v-28),(u+24,v+16)])),'#8a5a30',1.);b.over(mk(poly([(u-9,v-12),(u,v-28),(u+9,v-12),(u,v-7)])),'#fffaf0',1.)
    d=np.hypot(X-cx,Y-340)
    for r,w in((250,7),(228,2.4),(120,2.4)):b.over(np.clip((w-np.abs(d-r))/1.4,0,1),'#1c5a68',.95)
    for i in list(range(1,16,2))+[2,6,10,14,0,4,8,12]:
        a=i/16*2*math.pi;L=222 if i%4==0 else 165 if i%2==0 else 100;w=26 if i%2==0 else 13;T=lambda r_,s_:(cx+math.sin(a)*r_+math.cos(a)*s_,340-math.cos(a)*r_+math.sin(a)*s_)
        b.over(mk(poly([T(L,0),T(34,w),T(0,0)])),'#c8482c' if i%4==0 else '#1c5a68',1.);b.over(mk(poly([T(L,0),T(34,-w),T(0,0)])),'#fff4d0',1.)
    P=[(40,1080),(150,960),(300,980),(420,870),(560,930),(640,760),(790,700)]
    for i in range(6):
        (x0,y0),(x1,y1)=P[i],P[i+1]
        for t in(0,.34,.68):seg_(b,x0+(x1-x0)*t,y0+(y1-y0)*t,x0+(x1-x0)*(t+.18),y0+(y1-y0)*(t+.18),4,'#c83a28')
    b.a=b.a*.74;b.glow(cx,340,420,'#fff0c0',.30);motes(b,70,85,'#fff4d0');fade(b,.38);b.save('phil')
def leon():  # trong lều xiếc: mái sọc tỏa tia, đèn dây, ngựa gỗ, pháo giấy
    b=I('#8a1424','#1a0408');g=rg(104);cx,cy=420,250;a=np.arctan2(Y-cy,X-cx);d=np.hypot(X-cx,Y-cy);k=np.sin(a*12)>0;b.over(k*1.,'#f8e4c0',.80);b.over((~k)*1.,'#c0182c',.85);b.over(np.clip(d/900,0,1),'#2a0610',.70);b.glow(cx,cy,420,'#fff0b0',1.);b.over(np.clip((40-d)/2,0,1),'#ffd050',1.)
    for r in(300,430):
        for i in range(34):x,y=cx+math.cos(i/34*2*math.pi)*r,cy+math.sin(i/34*2*math.pi)*r;b.glow(x,y,20,['#ffe080','#ff8090','#a0e0ff'][i%3],1.6)
    def horse(x,y,s,f):
        T=lambda L:[(x+f*u*s,y+v*s) for u,v in L];seg_(b,x,y-250*s,x,y+210*s,5*s,'#ffd050');c='#fff4e4'
        b.over(mk(poly(T([(-78,-20),(-50,-42),(20,-36),(48,-60),(66,-118),(92,-140),(98,-122),(140,-94),(138,-76),(110,-74),(92,-60),(84,-10),(62,22),(-52,24),(-80,10)]))),c,1.)
        for L in([(50,14),(92,40),(70,84),(58,80),(70,46),(34,24)],[(30,16),(36,66),(12,100),(2,92),(18,62),(8,20)],[(-62,14),(-96,56),(-78,96),(-90,102),(-114,56),(-80,4)],[(-40,18),(-52,70),(-32,108),(-44,112),(-70,70),(-62,14)]):b.over(mk(poly(T(L))),c,1.)
        b.over(mk(poly(T([(20,-36),(48,-62),(64,-118),(82,-140),(56,-134),(34,-84),(6,-44)]))),'#ffc040',1.);b.over(mk(poly(T([(-78,-14),(-120,0),(-134,56),(-114,42),(-98,20),(-74,6)]))),'#ffc040',1.);b.over(mk(poly(T([(-26,-46),(22,-42),(18,-8),(-30,-10)]))),'#d01c30',1.);px,py=T([(100,-106)])[0];b.over(np.clip((5*s-np.hypot(X-px,Y-py))/1.2,0,1),'#2a0a10',1.)
    horse(120,560,.95,1);horse(725,600,.95,-1);horse(90,930,1.15,1);horse(750,950,1.15,-1)
    for _ in range(90):
        x,y,r,t=g.uniform(0,840),g.uniform(0,1120),g.uniform(4,10),g.uniform(0,3);T=lambda u,v:(x+u*math.cos(t)-v*math.sin(t),y+u*math.sin(t)+v*math.cos(t));b.over(mk(poly([T(-r,-r*.5),T(r,-r*.5),T(r,r*.5),T(-r,r*.5)])),['#ffd050','#ff5060','#50b0ff','#60e080','#ffffff'][int(g.integers(5))],.95)
    fade(b,.42);b.save('leon')
def jasper():  # nhà kính đêm: khung sắt, cây bắt mồi khổng lồ, dây leo
    b=I('#3a8a4c','#04140a');g=rg(105);cx=420;n=noise(105,(5,6),6);b.glow(cx,320,540,'#f0ffb0',1.);b.add(np.clip((190-np.hypot(X-cx,Y-300))/3,0,1),'#fffbe0',.55)
    for r in(500,360,220):b.over(np.clip((5-np.abs(np.hypot(X-cx,np.minimum(Y-520,0))-r))/2,0,1)*(Y<520)+np.clip((5-np.abs(np.abs(X-cx)-r))/2,0,1)*(Y>=520),'#0e3a20',.95)
    for i in range(11):a=math.pi*(1+i/10);seg_(b,cx,520,cx+math.cos(a)*620,520+math.sin(a)*620,3,'#0e3a20',.9)
    for k in range(3):b.over(np.clip((3-np.abs(Y-520-k*180))/1.5,0,1),'#0e3a20',.9)
    def trap(x,y,s,f,c1='#4aa832'):
        P=[(x+f*s*.1,1150),(x-f*s*.5,y+s*2.4),(x+f*s*.35,y+s*1.2),(x,y)]
        for i in range(3):
            for t in np.linspace(0,1,9)[:-1]:
                q=lambda u:(P[i][0]+(P[i+1][0]-P[i][0])*u,P[i][1]+(P[i+1][1]-P[i][1])*u);seg_(b,*q(t),*q(t+.13),s*.13,'#2c7a24')
        T=lambda u,v:(x+f*u*s,y+v*s)
        for sg in(-1,1):
            L=[T(-.1,0)]+[T(.1+1.45*u,sg*(.10+.95*math.sin(u*2.5))-.10*u) for u in np.linspace(0,1,12)]+[T(1.25-1.25*u,sg*(.22+.30*math.sin((1-u)*2.4))) for u in np.linspace(0,1,8)]
            b.over(mk(poly(L)),c1,1.);M=[T(.05,sg*.05)]+[T(.15+1.25*u,sg*(.14+.62*math.sin(u*2.4))) for u in np.linspace(0,1,10)]+[T(1.2-1.15*u,sg*.16) for u in np.linspace(0,1,5)];b.over(mk(poly(M)),'#f03a64',1.)
            for i in range(8):u=i/7;p,q_=T(.25+1.2*u,sg*(.16+.36*math.sin((1-u)*1.2+.6))),T(.33+1.2*u,sg*(.16+.36*math.sin((1-u)*1.2+.6)));z=T(.32+1.25*u,sg*-.12);b.over(mk(poly([p,q_,z])),'#fff6d0',1.)
    trap(70,330,150,1);trap(775,400,150,-1);trap(40,760,120,1,'#3a9028');trap(800,800,125,-1,'#3a9028')
    for k in range(8):
        x=20+k*115;L=g.uniform(90,300)
        for i in range(int(L/26)):yy=i*26;b.over(np.clip((1-np.hypot((X-x-12*math.sin(i)-(9 if i%2 else -9))/15,(Y-yy)/9))*8,0,1),['#2c7a24','#4aa832'][i%2],1.)
    motes(b,190,87,'#f0ffa0');fade(b,.44);b.save('jasper')
def rot_(x,y,r,t):return lambda u,v:(x+r*(u*math.cos(t)-v*math.sin(t)),y+r*(u*math.sin(t)+v*math.cos(t)))
def corne():  # sảnh khách sạn vô tận: cửa nối cửa, thảm đỏ, cửa bay lơ lửng
    b=I('#6a1828','#120408');g=rg(111);cx=420
    for i in range(11):
        k=(1-i/11.)**1.7;w=400*k+34;y0=330-330*k;h=300*k+70;c=['#7a2434','#4a1420'][i%2]
        b.over(mk(poly([(cx-w-26*k,Y.max()+20 if i==0 else 420+h*1.9),(cx-w-26*k,y0+20),(cx-w*.6,y0-30*k),(cx+w*.6,y0-30*k),(cx+w+26*k,y0+20),(cx+w+26*k,Y.max()+20 if i==0 else 420+h*1.9)])),'#e8b860',.95);b.over(mk(poly([(cx-w,1200),(cx-w,y0+26),(cx-w*.58,y0-16*k),(cx+w*.58,y0-16*k),(cx+w,y0+26),(cx+w,1200)])),c,1.)
    b.glow(cx,430,230,'#ffc878',.55);b.over(mk(poly([(cx-20,520),(cx+20,520),(cx+260,1140),(cx-260,1140)])),'#b01c34',1.)
    for s_ in(-1,1):b.over(mk(poly([(cx+s_*15,520),(cx+s_*18,520),(cx+s_*232,1140),(cx+s_*212,1140)])),'#ffd070',1.)
    def dr(x,y,r,t,c,o):
        T=rot_(x,y,r,t);b.over(mk(poly([T(-.62,-1.1),T(.62,-1.1),T(.62,1.05),T(-.62,1.05)])),'#e8b860',1.);b.over(mk(poly([T(-.5,-.98),T(.5,-.98),T(.5,1.02),T(-.5,1.02)])),'#fff0b8',1.);px,py=T(0,0);b.glow(px,py,r*1.5,'#ffc860',.55)
        b.over(mk(poly([T(-.5,-.98),T(-.5+o,-.98+.16*(1-o)),T(-.5+o,1.02+.18*(1-o)),T(-.5,1.02)])),c,1.);q=T(-.5+o*.86,.1);b.over(np.clip((r*.06-np.hypot(X-q[0],Y-q[1]))/1.5,0,1),'#ffd070',1.)
        for v0,v1 in((-.78,-.12),(.12,.80)):b.over(mk(poly([T(-.5+o*.18,v0),T(-.5+o*.74,v0+.04),T(-.5+o*.74,v1+.04),T(-.5+o*.18,v1)])),'#1c060c',.35)
    for a in((100,250,92,-.22,'#1c5478',.62),(738,210,86,.24,'#1f6a48',.55),(70,610,110,.14,'#6a3a8a',.68),(775,570,112,-.16,'#8a2436',.60),(150,930,104,-.10,'#1f6a48',.58),(705,930,108,.12,'#1c5478',.62)):dr(*a)
    motes(b,150,91,'#ffe8b0');fade(b,.42);b.a=b.a*.85;b.save('corne')
def horatio():  # cửa hầm tròn khổng lồ, chốt thép, vàng chất đống
    b=I('#2c4260','#060a12');g=rg(112);cx,cy=420,390;d=np.hypot(X-cx,Y-cy);a=np.arctan2(Y-cy,X-cx);b.glow(cx,cy,600,'#ffd870',.8)
    for k in range(8):b.over(np.clip((2-np.abs(X-k*120))/1,0,1),'#0c1624',.8);b.over(np.clip((2-np.abs(Y-k*160))/1,0,1),'#0c1624',.8)
    b.over(np.clip((372-d)/3,0,1),'#5a6a80',1.);b.over(np.clip((330-d)/3,0,1),'#3a485c',1.);b.add(np.clip((330-d)/3,0,1)*np.clip(np.cos(a*2+1.2),0,1)**3,'#b8d0f0',.42)
    for r,w in((350,14),(262,8),(176,8)):b.over(np.clip((w-np.abs(d-r))/2,0,1),'#f0bc48',1.);b.add(np.clip((w*.4-np.abs(d-r+w*.3))/2,0,1),'#fff8d0',.6)
    for i in range(20):q=i/20*2*math.pi;x,y=cx+math.cos(q)*306,cy+math.sin(q)*306;b.over(np.clip((13-np.hypot(X-x,Y-y))/2,0,1),'#f0bc48',1.);b.add(np.clip((5-np.hypot(X-x+3,Y-y+4))/2,0,1),'#fffbe0',.9)
    for i in range(8):q=i/8*2*math.pi+.39;seg_(b,cx+math.cos(q)*364,cy+math.sin(q)*364,cx+math.cos(q)*430,cy+math.sin(q)*430,20,'#a8b8cc')
    for i in range(5):q=i/5*math.pi+.3;seg_(b,cx-math.cos(q)*178,cy-math.sin(q)*178,cx+math.cos(q)*178,cy+math.sin(q)*178,11,'#f0bc48')
    b.over(np.clip((54-d)/2,0,1),'#f0bc48',1.);b.over(np.clip((32-d)/2,0,1),'#3a90ff',1.);b.glow(cx,cy,60,'#60b0ff',.8)
    for i in range(330):
        x=g.uniform(-20,860);t=abs(x-cx)/420;y=g.uniform(1010-150*t**1.3,1150);r=g.uniform(15,27);e=g.uniform(.35,.9);T=np.hypot(X-x,(Y-y)/e);b.over(np.clip((r+2.5-T)/1.5,0,1),'#6a4008',1.);b.over(np.clip((r-T)/1.5,0,1),['#ffc840','#f0a828','#ffe080'][i%3],1.);b.over(np.clip((1.6-np.abs(T-r*.66))/1,0,1),'#b87818',.9)
    motes(b,170,93,'#fff0a0');fade(b,.42);b.save('horatio')
def rosalba():  # lò thổi thủy tinh: cửa lò, thiên nga kính, bình treo ánh màu
    b=I('#8a3418','#120408');g=rg(113);cx=420;n=noise(113,(6,6),6);d=np.hypot(X-cx,Y-340);b.glow(cx,340,580,'#ffb050',1.1);b.over(np.clip((236-d)/3,0,1),'#5a1808',1.);b.add(np.clip((212-d)/4,0,1)*(.6+.8*n),'#ff8020',1.2);b.add(np.clip((130-d)/60,0,1),'#fff0a0',1.);b.over(np.clip((11-np.abs(d-226))/2,0,1),'#e0a060',1.)
    GG=['#60f0ff','#ff9070','#c8a0ff','#80ffc0']
    def jar(x,y,s,c,k):
        P=[(.0,1.),(.5,.96),(.78,.6),(.82,.2),(.6,-.2),(.26,-.5),(.22,-.8),(.38,-.98),(0,-.98)] if k==0 else [(0,1),(.42,.98),(.36,.8),(.12,.66),(.12,.2),(.62,-.2),(.72,-.8),(.6,-1),(0,-1)] if k==1 else [(0,.9),(.62,.62),(.88,0),(.62,-.62),(.2,-.9),(.2,-1.1),(0,-1.1)]
        m=mk(poly([(x+u*s,y+v*s) for u,v in P]+[(x-u*s,y+v*s) for u,v in P[::-1]]));b.over(m,c,.42);b.add(m*np.clip(np.abs(X-x)/(s*.8),0,1)**2,c,.7);b.add(np.clip((s*.07-np.abs(X-x+s*.34))/2,0,1)*m,'#ffffff',.85);b.glow(x,y,s*1.3,c,.28)
    for i,x in enumerate((60,165,690,795)):y=150+60*(i%2);seg_(b,x,-10,x,y-70,1.6,'#e0a060');jar(x,y,58,GG[i],2)
    for i,(x,y) in enumerate(((75,470),(180,500),(672,495),(778,468),(60,760),(175,790),(680,785),(790,755))):jar(x,y,66,GG[(i*3+1)%4],i%2)
    for y in(570,868):
        for s_ in(-1,1):x=cx+s_*318;b.over(mk(poly([(x-125,y-28),(x+125,y-28),(x+125,y-10),(x-125,y-10)])),'#3a1408',1.);b.add(np.clip((2-np.abs(Y-y+28))/1.5,0,1)*(np.abs(X-x)<125),'#ffb060',.9)
    for i in range(46):x,y,r,t=g.uniform(0,840),g.uniform(880,1120),g.uniform(10,34),g.uniform(0,6);T=rot_(x,y,r,t);m=mk(poly([T(0,-1),T(.5,.3),T(-.35,.8)]));b.over(m,GG[i%4],.5);b.add(m,'#ffffff',.16)
    motes(b,200,95,'#ffd890');fade(b,.42);b.save('rosalba')
def tamsin():  # trời xanh lộng gió: đàn diều, diều rồng dài uốn, đồi cỏ
    b=I('#3a98e8','#d8f0ff');g=rg(114);n=noise(114,(4,6),6);b.add(np.clip(n-.46,0,1)*3.2*np.clip((900-Y)/700,0,1),'#ffffff',.85);b.glow(640,150,330,'#fff8d0',.8)
    def kt(x,y,r,t,c1,c2,L=5):
        T=rot_(x,y,r,t);b.over(mk(poly([T(0,-1.2),T(.8,-.2),T(0,-.2)])),c1,1.);b.over(mk(poly([T(0,-1.2),T(0,-.2),T(-.8,-.2)])),c2,1.);b.over(mk(poly([T(.8,-.2),T(0,1.25),T(0,-.2)])),c2,1.);b.over(mk(poly([T(-.8,-.2),T(0,-.2),T(0,1.25)])),c1,1.);p=T(0,1.25)
        for j in range(1,L*2):q=T(.22*math.sin(j*.9),1.25+j*.24);seg_(b,*p,*q,1.8,'#ffffff',.9);p=q
        for j in range(L):q=T(.22*math.sin((j*2+1)*.9),1.25+(j*2+1)*.24);b.over(mk(poly([q,(q[0]-r*.18,q[1]-r*.10),(q[0]-r*.18,q[1]+r*.10)])),c1,1.);b.over(mk(poly([q,(q[0]+r*.18,q[1]-r*.10),(q[0]+r*.18,q[1]+r*.10)])),c1,1.)
    P=lambda u:(430+330*math.sin(u*5.6+.4)*(1-.15*u),90+u*660)
    for i in range(40,-1,-1):
        u=i/40;x,y=P(u);x2,y2=P(u+.01);t=math.atan2(y2-y,x2-x);r=52*(1-.55*u)
        for k in(-1,1):px,py=x-math.sin(t)*r*k,y+math.cos(t)*r*k;b.over(mk(poly([(px+math.cos(t)*7,py+math.sin(t)*7),(px-math.cos(t)*7,py-math.sin(t)*7),(px-math.sin(t)*r*.7*k,py+math.cos(t)*r*.7*k)])),'#ffc838',1.)
        q=np.hypot(((X-x)*math.cos(t)+(Y-y)*math.sin(t))/.42,-(X-x)*math.sin(t)+(Y-y)*math.cos(t));b.over(np.clip((r-q)/2,0,1),['#e8402f','#fff4dc'][i%2],1.);b.over(np.clip((3-np.abs(q-r))/1.5,0,1),'#d89020',1.)
    for a in((90,170,62,-.3,'#f0483c','#fff8e8'),(770,330,58,.35,'#3a90e8','#fff8e8'),(110,560,54,.2,'#ffc838','#f0483c'),(745,650,60,-.25,'#f0483c','#ffc838'),(250,60,34,.1,'#3a90e8','#ffc838',3),(600,560,36,-.4,'#fff8e8','#3a90e8',3)):kt(*a)
    for k,(yb,c) in enumerate(((900,'#8ad070'),(985,'#58b050'),(1060,'#348a40'))):b.over(np.clip((Y-yb-32*np.sin(X/(150.-k*20)+k*2))/3,0,1),c,1.)
    b.a=b.a*.80;motes(b,90,97,'#ffffff');fade(b,.30);b.save('tamsin')
def octavio():  # bàn bi khổng lồ: đèn neon, nút bật, bi thép, cần gạt
    b=I('#4a1690','#0a0424');g=rg(115);cx,cy=420,350;d=np.hypot(X-cx,Y-cy);NN=['#ff50c8','#40d0ff','#ffe040','#60ff90'];b.glow(cx,cy,520,'#8030d0',.35)
    for i,r in enumerate((330,268,206)):b.add(np.clip((5-np.abs(d-r))/2,0,1),NN[i],1.3);b.add(np.exp(-np.abs(d-r)/9.),NN[i],.25)
    for i in range(28):q=i/28*2*math.pi;x,y=cx+math.cos(q)*299,cy+math.sin(q)*299;b.over(np.clip((9-np.hypot(X-x,Y-y))/1.5,0,1),'#ffffff',1.);b.glow(x,y,16,NN[i%4],.6)
    S=[(cx+math.sin(i/10*2*math.pi)*(84 if i%2 else 186),cy-math.cos(i/10*2*math.pi)*(84 if i%2 else 186)) for i in range(10)];b.over(mk(poly(S)),'#ffe040',.95);b.glow(cx,cy,220,'#ffb040',.15)
    for x,y,r,c in((95,190,70,0),(748,175,74,1),(70,560,78,1),(772,545,80,2),(170,820,66,3),(676,815,68,0)):
        q=np.hypot(X-x,Y-y);b.glow(x,y,r*1.5,NN[c],.28);b.over(np.clip((r-q)/2,0,1),'#e8ecff',1.);b.over(np.clip((r*.84-q)/2,0,1),NN[c],1.);b.over(np.clip((r*.54-q)/2,0,1),'#ffffff',1.);b.over(np.clip((r*.40-q)/2,0,1),'#2a0e60',1.);b.add(np.clip((r*.12-np.hypot(X-x+r*.5,Y-y+r*.55))/2,0,1),'#ffffff',1.)
    for s_,c in((-1,1),(1,0)):
        x0,x1=cx+s_*330,cx+s_*95;seg_(b,x0,985,x1,1075,34,'#e8ecff');seg_(b,x0,985,x1,1075,19,NN[c]);b.over(np.clip((44-np.hypot(X-x0,Y-985))/2,0,1),'#e8ecff',1.);b.over(np.clip((18-np.hypot(X-x0,Y-985))/2,0,1),'#2a0e60',1.)
    for x,y,r in((275,640,42),(600,690,36),(520,95,30)):q=np.hypot(X-x,Y-y);b.over(np.clip((r-q)/2,0,1),'#8a94b8',1.);b.add(np.clip((r-q)/2,0,1)*np.clip(1-np.hypot(X-x+r*.35,Y-y+r*.4)/r,0,1),'#ffffff',1.2);b.over(np.clip((r-q)/2,0,1)*np.clip((Y-y)/r,0,1),'#3a2070',.6)
    motes(b,150,99,'#ffd0ff');fade(b,.42);b.a=b.a*.80;b.save('octavio')
def everard():  # đêm bão: hải đăng, hai luồng đèn, sóng lớn, tàu ma phía xa
    b=I('#0a1830','#1c4a70');g=rg(121);n=noise(121,(4,6),6);b.add(np.clip(n-.45,0,1)*2.2*np.clip((760-Y)/600,0,1),'#4a78a0',.55);cx,cy=420,250
    for t,w,k in((math.radians(158),.105,.75),(math.radians(-14),.12,.8),(math.radians(196),.05,.3)):
        dx,dy=math.cos(t),math.sin(t);u=(X-cx)*dx+(Y-cy)*dy;v=np.abs(-(X-cx)*dy+(Y-cy)*dx);m=(u>0)*np.clip((u*w+12-v)/14,0,1);b.add(m*np.exp(-u/700.),'#ffe090',k)
    # tàu ma
    x,y=140,690;b.over(mk(poly([(x-90,y-10),(x+100,y-26),(x+76,y+46),(x-66,y+46)])),'#0c2030',1.)
    for i,(mx,h) in enumerate(((-50,150),(5,190),(56,150))):
        seg_(b,x+mx,y,x+mx,y-h,3,'#0c2030')
        for f in(.30,.66):q=y-h*f;w=44-10*f;b.over(mk(poly([(x+mx-w,q+20),(x+mx-w*.8,q-26),(x+mx+w*.8,q-26),(x+mx+w,q+20),(x+mx,q+32)])),'#5a98a8',.8)
    b.glow(x,y-40,150,'#40e0d0',.22)
    def rf(y):return 92-34*(y-330)/600.
    for i in range(9):y0=330+i*92;w0=78+i*9;w1=78+(i+1)*9;b.over(mk(poly([(cx-w0,y0),(cx+w0,y0),(cx+w1,y0+93),(cx-w1,y0+93)])),['#f0e8d8','#b02824'][i%2],1.)
    sh=np.clip((X-cx)/110,-1,1);b.over(np.clip((120-np.abs(X-cx))/4,0,1)*(Y>330)*np.clip(sh,0,1),'#081428',.55)
    b.over(mk(poly([(cx-112,310),(cx+112,310),(cx+104,336),(cx-104,336)])),'#d8a848',1.);b.over(mk(poly([(cx-58,190),(cx+58,190),(cx+58,310),(cx-58,310)])),'#ffe8a0',1.);b.glow(cx,cy,150,'#fff0b0',1.)
    for q in(-58,-20,20,58):seg_(b,cx+q,190,cx+q,310,3,'#a87830')
    b.over(mk(poly([(cx-76,192),(cx+76,192),(cx+16,112),(cx-16,112)])),'#b02824',1.);b.over(np.clip((13-np.hypot(X-cx,Y-100))/2,0,1),'#e8bc60',1.)
    for k,(yb,a,c) in enumerate(((800,34,'#1c5a88'),(890,44,'#12446c'),(990,40,'#0a2c4c'))):
        w=yb-a*np.abs(np.sin(X/(118.-k*14)+k*1.3))**.7;b.over(np.clip((Y-w)/3,0,1),c,1.);b.add(np.exp(-np.abs(Y-w)/5.)*(Y>w-4),'#e0f8ff',.75);b.add(np.clip((Y-w)/60,0,1)*np.clip(1-(Y-w)/120,0,1),'#60b8e8',.15)
    motes(b,140,101,'#d8f0ff');fade(b,.40);b.save('everard')
def winifred():  # sách nổi: sách mở, lâu đài giấy, mây giấy, máy bay giấy
    b=I('#f0a8b4','#7a2c4c');g=rg(122);cx=420;b.a=b.a*.9
    q=np.hypot(X-cx,Y-330);b.over(np.clip((260-q)/3,0,1),'#f8d8b0',1.);b.over(np.clip((236-q)/3,0,1),'#fff0d4',1.)
    def cl(x,y,s,c):
        for dx,r in((-.7,.36),(-.25,.52),(.28,.46),(.7,.32)):b.over(np.clip((r*s-np.hypot(X-x-dx*s,(Y-y)))/2,0,1)*(Y<y+s*.12),c,1.)
    for x,y,s in((110,160,110),(740,130,120),(60,420,90),(790,400,100)):cl(x+6,y+8,s,'#5a1c38');cl(x,y,s,'#fff6ea')
    def tw(x,h,w,c,r,y=930):
        b.over(mk(poly([(x-w+8,y),(x-w+8,y-h),(x+w+10,y-h),(x+w+10,y)])),'#4a1430',.45);b.over(mk(poly([(x-w,y),(x-w,y-h),(x+w,y-h),(x+w,y)])),c,1.);b.over(mk(poly([(x,y),(x,y-h),(x+w,y-h),(x+w,y)])),'#5a2038',.16);b.over(mk(poly([(x-w*1.3,y-h),(x+w*1.3,y-h),(x,y-h-w*2.5)])),r,1.);b.over(mk(poly([(x,y-h),(x+w*1.3,y-h),(x,y-h-w*2.5)])),'#401028',.20)
        for k in range(int(h//95)):v=y-h+42+k*95;b.over(mk(poly([(x-w*.24,v+36),(x-w*.24,v+8),(x,v-8),(x+w*.24,v+8),(x+w*.24,v+36)])),'#ffc850',1.)
        seg_(b,x,y-h-w*2.5,x,y-h-w*2.5-34,2,'#a06830');b.over(mk(poly([(x,y-h-w*2.5-34),(x+34,y-h-w*2.5-24),(x,y-h-w*2.5-14)])),r,1.)
    for a in((420,640,74,'#fff4e0','#d8607c'),(255,520,56,'#f4c0c4','#4aa8c0'),(585,520,56,'#c4e4ec','#d8607c'),(120,390,50,'#fff4e0','#f0b850'),(720,390,50,'#fff4e0','#4aa8c0'),(190,240,42,'#c4e4ec','#d8607c'),(650,240,42,'#f4c0c4','#f0b850')):tw(*a)
    for k in(-1,1):b.over(mk(poly([(cx,925),(cx+k*430,890),(cx+k*450,1030),(cx,1075)])),'#6a1c38',1.);b.over(mk(poly([(cx,912),(cx+k*415,878),(cx+k*428,1006),(cx,1050)])),'#fff4e0',1.)
    for j in range(5):
        for k in(-1,1):seg_(b,cx+k*50,945+j*21,cx+k*(360-(j%3)*40),918+j*21,2,'#c89a88',.8)
    def pl(x,y,s,t,c):T=rot_(x,y,s,t);b.over(mk(poly([T(1,0),T(-.8,-.5),T(-.5,0)])),c,1.);b.over(mk(poly([T(1,0),T(-.5,0),T(-.7,.34)])),'#b86878',1.)
    for a in((150,290,50,-.5,'#ffffff'),(700,270,54,3.6,'#ffffff'),(90,560,44,-.3,'#fff0d0'),(770,590,46,3.4,'#fff0d0')):pl(*a)
    b.a=b.a*.80;motes(b,110,103,'#fff4e0');fade(b,.36);b.save('winifred')
def noelle():  # bên trong quả cầu tuyết: làng nhỏ đèn sáng, thông phủ tuyết, vỏ kính cong
    b=I('#1c3870','#8ab8e8');g=rg(123);cx=420;d=np.hypot(X-cx,(Y-480)/1.12);b.glow(cx,430,420,'#a0d0ff',.45)
    for i in range(60):x,y=g.uniform(0,840),g.uniform(0,420);b.add(np.exp(-((X-x)**2+(Y-y)**2)/(g.uniform(1.4,3)**2)),'#ffffff',.8)
    def pine(x,y,s,c):
        for k,(w,h) in enumerate(((.62,.0),(.48,.34),(.34,.66))):b.over(mk(poly([(x-w*s,y-h*s),(x+w*s,y-h*s),(x,y-h*s-.72*s)])),c,1.);b.over(mk(poly([(x-w*s*.55,y-h*s-.32*s),(x-w*s*.2,y-h*s-.24*s),(x+w*s*.1,y-h*s-.30*s),(x+w*s*.55,y-h*s-.32*s),(x,y-h*s-.72*s)])),'#f0f8ff',1.)
    def hs(x,y,s,c):
        b.over(mk(poly([(x-s,y),(x-s,y-s*.9),(x+s,y-s*.9),(x+s,y)])),c,1.);b.over(mk(poly([(x-s*1.25,y-s*.8),(x,y-s*1.8),(x+s*1.25,y-s*.8)])),'#f4faff',1.);b.over(mk(poly([(x-s,y-s*.84),(x,y-s*1.56),(x+s,y-s*.84)])),'#6a2838',1.)
        for q in(-.5,.5):b.over(mk(poly([(x+q*s-s*.2,y-s*.25),(x+q*s-s*.2,y-s*.68),(x+q*s+s*.2,y-s*.68),(x+q*s+s*.2,y-s*.25)])),'#ffd870',1.);b.glow(x+q*s,y-s*.46,s*.55,'#ffb040',.55)
        b.over(mk(poly([(x+s*.5,y-s*1.75),(x+s*.5,y-s*1.2),(x+s*.78,y-s*1.0),(x+s*.78,y-s*1.75)])),'#8a3a40',1.)
    b.over(np.clip((Y-650-30*np.sin(X/120.))/4,0,1),'#a8ccf0',1.)
    for x,y,s in((60,680,120),(780,670,130),(300,660,90),(560,664,90),(170,670,100),(670,665,105)):pine(x,y,s,'#1c5a50')
    hs(120,790,66,'#a04848');hs(716,785,70,'#a85c40');hs(420,730,54,'#8a4050')
    b.over(np.clip((Y-780-26*np.sin(X/95.+1))/4,0,1),'#cfe6fc',1.)
    for x,y,s in((36,900,150),(806,890,160),(250,880,100),(600,884,100)):pine(x,y,s,'#1c7058')
    b.over(np.clip((Y-890-22*np.sin(X/110.+2.4))/4,0,1),'#f0f8ff',1.)
    b.add(np.exp(-((d-470)/16.)**2),'#d8f0ff',.55);b.add(np.clip((d-478)/140,0,1),'#204880',.0);b.over(np.clip((d-476)/6,0,1),'#5a1024',1.)
    r=np.clip((d-476)/6,0,1);b.over(r*np.clip((14-np.abs(d-500))/3,0,1),'#e0b060',1.)
    a=np.arctan2(Y-480,X-cx);b.add(np.exp(-((d-430)/14.)**2)*np.clip(1-np.abs(a+2.35)/.42,0,1),'#ffffff',.8)
    b.a=b.a*.88;motes(b,260,105,'#ffffff');fade(b,.32);b.save('noelle')
def desmond():  # xoáy ốc domino đổ dần, quân khổng lồ hai bên
    b=I('#5a1018','#0c0406');g=rg(124);cx=420;b.glow(cx,360,430,'#ff5040',.35);PP={1:[(0,0)],2:[(-1,1),(1,-1)],3:[(-1,1),(0,0),(1,-1)],4:[(-1,1),(1,1),(-1,-1),(1,-1)],5:[(-1,1),(1,1),(0,0),(-1,-1),(1,-1)],6:[(-1,1),(1,1),(-1,0),(1,0),(-1,-1),(1,-1)]}
    def tl(x,y,s,t,p,q,k,al=1.):
        T=rot_(x,y,s,t);bg,fg=('#fff4dc','#141418') if k else ('#1a1a22','#fff0d0');o=rot_(x+s*.09,y+s*.10,s,t);b.over(mk(poly([o(-.55,-1.05),o(.55,-1.05),o(.55,1.05),o(-.55,1.05)])),'#000000',.45);b.over(mk(poly([T(-.55,-1.05),T(.55,-1.05),T(.55,1.05),T(-.55,1.05)])),'#d8a850',al);b.over(mk(poly([T(-.50,-1.),T(.50,-1.),T(.50,1.),T(-.50,1.)])),bg,al);b.over(mk(poly([T(-.40,-.022),T(.40,-.022),T(.40,.022),T(-.40,.022)])),'#d8a850',al)
        for n,v in((p,-.5),(q,.5)):
            for i,j in PP[n]:c=T(i*.26,v+j*.26);b.over(np.clip((s*.095-np.hypot(X-c[0],Y-c[1]))/1.5,0,1),fg,al)
    for i in range(46,-1,-1):
        u=i/46;a=u*13.5-1.2;R=60+400*u;x,y=cx+math.cos(a)*R,390+math.sin(a)*R*.86;tl(x,y,17+27*u,a+math.pi/2+.35,i%6+1,(i*2)%6+1,i%2)
    tl(70,560,150,-.20,5,3,1);tl(772,540,158,.22,6,2,0);tl(120,980,130,.42,4,1,0);tl(716,990,132,-.38,2,5,1)
    motes(b,120,107,'#ffd890');fade(b,.42);b.save('desmond')
def rainer():  # phố treo ô nhiều màu dưới mưa, mặt đường ướt phản chiếu đèn
    b=I('#1c4450','#0a1a22');g=rg(125);cx=420;b.glow(cx,560,260,'#ffd080',.55);n=noise(125,(4,6),6);b.add(np.clip(n-.5,0,1)*(Y<300),'#6090a0',.8)
    for k in(-1,1):
        for i in range(5):
            f=(1-i/5.)**1.5;x0=cx+k*(70+390*f);x1=cx+k*(70+390*(1-(i+1)/5.)**1.5);t0,t1=560-620*f,560-620*(1-(i+1)/5.)**1.5;y0,y1=640+330*f,640+330*(1-(i+1)/5.)**1.5;b.over(mk(poly([(x0,t0),(x1,t1),(x1,y1),(x0,y0)])),['#24505c','#1c404c','#2c4a50'][i%3],1.)
            for r in range(3):
                for q in(.28,.70):x=x0+(x1-x0)*q;tp=t0+(t1-t0)*q;bt=y0+(y1-y0)*q;y=tp+(bt-tp)*(.30+.22*r);w=abs(x1-x0)*.13;h=(bt-tp)*.055;b.over(mk(poly([(x-w,y-h),(x+w,y-h),(x+w,y+h),(x-w,y+h)])),'#ffcc70',.95);b.glow(x,y,w*2.2,'#ffa040',.18)
    b.over(mk(poly([(cx-70,640),(cx+70,640),(cx+520,1120),(cx-520,1120)])),'#12303a',1.)
    for i in range(26):x,y=g.uniform(60,780),g.uniform(720,1100);b.add(np.exp(-((X-x)/(4+g.uniform(0,10)))**2-((Y-y)/60)**2)*(Y>650),['#ffc060','#60e0d8','#ff7080'][i%3],.35)
    UC=['#1c8c88','#e8b040','#cc4a5c','#4a6cd0','#8c54b4']
    def um(x,y,r,t,c):
        T=rot_(x,y,r,t);P=[T(math.cos(q)*1.,-math.sin(q)*.78) for q in np.linspace(math.pi,0,40)];S=[]
        for j in range(4):
            u0=1-j*.5;S+=[T(u0-.5*v,-.13*math.sin(v*math.pi)) for v in np.linspace(0,1,10)]
        m=mk(poly(P+S));b.over(m,c,1.)
        for j,(p,q_) in enumerate(((-1.,-.5),(0,.5))):b.over(m*mk(poly([T(p,.05),T(p*.55,-.5),T(0,-.80),T(q_*.55,-.5),T(q_,.05)])),'#ffffff',.14)
        b.over(mk(poly([T(-.02,-.74),T(.02,-.74),T(.02,.80),T(-.02,.80)])),'#7a4c28',1.);b.over(mk(poly([T(-.03,-.78),T(.03,-.78),T(0,-1.)])),'#e8c070',1.);b.add(m*np.exp(-((X-T(-.4,-.5)[0])**2+(Y-T(-.4,-.5)[1])**2)/(r*.22)**2),'#ffffff',.25)
    for i,(x,y,r,t) in enumerate(((300,250,54,.1),(540,240,56,-.12),(420,170,66,.05),(200,150,84,-.14),(650,140,86,.16),(80,300,96,.12),(770,290,98,-.1),(420,40,92,-.06),(95,50,92,.1),(750,30,94,-.12))):um(x,y,r,t,UC[(i*2)%5])
    for i in range(150):x,y,l=g.uniform(0,860),g.uniform(-20,1060),g.uniform(24,70);seg_(b,x,y,x-l*.10,y+l,1.1,'#c8f4ff',.35)
    motes(b,60,109,'#e0ffff');fade(b,.40);b.save('rainer')
for f in sys.argv[1:] or['evander','caelan','orion','bodhi']:globals()[f]()
