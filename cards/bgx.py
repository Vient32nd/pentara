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
for f in sys.argv[1:] or['evander','caelan','orion','bodhi']:globals()[f]()
