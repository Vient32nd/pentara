import math,numpy as np
PI=math.pi;TAU=2*PI;sin,cos=math.sin,math.cos
def T(fn,x=0,y=0,rot=0,sc=1,sx=1,sy=1):
    def f(c): c.save();c.translate(x,y);c.rotate(rot);c.scale(sc*sx,sc*sy);fn(c);c.restore()
    return f
def U(*fs):
    def f(c):
        for g in fs: g(c)
    return f
def poly(p):
    def f(c):
        c.move_to(*p[0])
        for q in p[1:]: c.line_to(*q)
        c.close_path();c.fill()
    return f
def _cr(p,closed=True):
    n=len(p);o=[]
    for i in range(n if closed else n-1):
        a,b,c,d=(p[(i-1)%n] if closed or i>0 else p[0]),p[i],p[(i+1)%n],(p[(i+2)%n] if closed or i+2<n else p[-1])
        o.append(((b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6),(c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6),c))
    return o
def smooth(p):
    def f(c):
        c.move_to(*p[0])
        for a,b,d in _cr(p): c.curve_to(*a,*b,*d)
        c.close_path();c.fill()
    return f
def line(p,w=.03,sm=True):
    def f(c):
        c.set_line_width(w);c.move_to(*p[0])
        if sm:
            for a,b,d in _cr(p,False): c.curve_to(*a,*b,*d)
        else:
            for q in p[1:]: c.line_to(*q)
        c.stroke()
    return f
def taper(p,w0,w1=None,n=40,prof=None):
    """nét thuôn theo đường cong"""
    P=np.array(p,float);t=np.linspace(0,1,n);k=np.linspace(0,1,len(P));
    from numpy import interp
    if len(P)>2:
        C=[];m=len(P)
        for i in range(n):
            u=t[i]*(m-1);j=min(int(u),m-2);f=u-j;a,b,c,d=P[max(j-1,0)],P[j],P[j+1],P[min(j+2,m-1)];C.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
        C=np.array(C)
    else: C=np.stack([interp(t,k,P[:,0]),interp(t,k,P[:,1])],-1)
    d=np.gradient(C,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;nr=np.stack([-d[:,1],d[:,0]],-1)
    w=np.array([prof(x) for x in t])*w0 if prof else w0+(( w1 if w1 is not None else 0)-w0)*t
    q=np.concatenate([C+nr*w[:,None]/2,(C-nr*w[:,None]/2)[::-1]]);return poly([tuple(x) for x in q])
def circ(x=0,y=0,r=1,rx=1.,ry=1.):
    def f(c): c.save();c.translate(x,y);c.scale(r*rx,r*ry);c.new_sub_path();c.arc(0,0,1,0,TAU);c.restore();c.fill()
    return f
def ring(x=0,y=0,r=1,w=.05,a0=0,a1=TAU,ry=1.,rot=0):
    def f(c): c.save();c.translate(x,y);c.rotate(rot);c.scale(1,ry);c.new_sub_path();c.arc(0,0,r,a0,a1);c.restore();c.set_line_width(w);c.stroke()
    return f
def star(n=5,r=1,q=.45,rot=-PI/2,x=0,y=0):
    return poly([(x+cos(rot+i*PI/n)*(r if i%2==0 else r*q),y+sin(rot+i*PI/n)*(r if i%2==0 else r*q)) for i in range(2*n)])
def ngon(n,r=1,rot=-PI/2,x=0,y=0): return poly([(x+cos(rot+i*TAU/n)*r,y+sin(rot+i*TAU/n)*r) for i in range(n)])
def gram(n,k,r=1,w=.03,rot=-PI/2,x=0,y=0):
    def f(c):
        c.set_line_width(w)
        for i in range(n):
            a=rot+i*TAU/n;b=rot+(i+k)*TAU/n;c.move_to(x+cos(a)*r,y+sin(a)*r);c.line_to(x+cos(b)*r,y+sin(b)*r);c.stroke()
    return f
def rrect(x,y,w,h,r):
    def f(c): c.new_sub_path();c.arc(x+w-r,y+r,r,-PI/2,0);c.arc(x+w-r,y+h-r,r,0,PI/2);c.arc(x+r,y+h-r,r,PI/2,PI);c.arc(x+r,y+r,r,PI,1.5*PI);c.close_path();c.fill()
    return f
def crescent(r=1,o=.42,q=.82,x=0,y=0,rot=0):
    def g(c):
        import cairocffi as cairo
        c.push_group();c.arc(0,0,r,0,TAU);c.fill();c.set_operator(cairo.OPERATOR_DEST_OUT);c.arc(o*r,-.0*r,q*r,0,TAU);c.fill();c.pop_group_to_source();c.paint();c.set_source_rgba(1,1,1,1)
    return T(g,x,y,rot)
def cut(a,b):
    """a trừ b"""
    def f(c):
        import cairocffi as cairo
        c.push_group();a(c);c.set_operator(cairo.OPERATOR_DEST_OUT);b(c);c.pop_group_to_source();c.paint();c.set_source_rgba(1,1,1,1)
    return f
def blade(L=1.5,w=.17,tip=.22,base=.8):
    """lưỡi kiếm dựng đứng, mũi ở trên, gốc ở (0,0)"""
    return poly([(-w/2*base,0),(-w/2,-L*.35),(-w/2*.92,-(L-tip)),(0,-L),(w/2*.92,-(L-tip)),(w/2,-L*.35),(w/2*base,0)])
def spearhead(L=.6,w=.24): return smoothish([(0,-L),(w*.22,-L*.62),(w/2,-L*.30),(w*.16,-L*.04),(w*.10,0),(-w*.10,0),(-w*.16,-L*.04),(-w/2,-L*.30),(-w*.22,-L*.62)])
def smoothish(p):
    def f(c):
        c.move_to(*p[0]);n=len(p)
        for i in range(1,n+1):
            a=p[(i-1)%n];b=p[i%n];c.line_to(*b)
        c.close_path();c.fill()
    return f
def bolt(s=1.):
    return poly([(x*s,y*s) for x,y in[(.16,-1),(-.52,.10),(-.08,.10),(-.30,1),(.56,-.22),(.10,-.22),(.44,-1)]])
def drop(r=.5): return lambda c:(c.move_to(0,-r*1.75),c.curve_to(r*.35,-r*.95,r,-r*.45,r,r*.15),c.curve_to(r,r*.75,r*.55,r*1.1,0,r*1.1),c.curve_to(-r*.55,r*1.1,-r,r*.75,-r,r*.15),c.curve_to(-r,-r*.45,-r*.35,-r*.95,0,-r*1.75),c.fill())
def shield(w=1.,h=1.2):
    def f(c):
        c.move_to(0,-h*.52);c.curve_to(w*.18,-h*.44,w*.36,-h*.42,w*.5,-h*.42);c.curve_to(w*.53,-h*.05,w*.46,h*.26,0,h*.54);c.curve_to(-w*.46,h*.26,-w*.53,-h*.05,-w*.5,-h*.42);c.curve_to(-w*.36,-h*.42,-w*.18,-h*.44,0,-h*.52);c.close_path();c.fill()
    return f
def heart(r=.5):
    def f(c): c.move_to(0,r*.95);c.curve_to(-r*1.5,-r*.05,-r*1.05,-r*1.05,-r*.45,-r*.85);c.curve_to(-r*.18,-r*.78,0,-r*.55,0,-r*.40);c.curve_to(0,-r*.55,r*.18,-r*.78,r*.45,-r*.85);c.curve_to(r*1.05,-r*1.05,r*1.5,-r*.05,0,r*.95);c.close_path();c.fill()
    return f
def spade(r=.5):
    def f(c): c.move_to(0,-r);c.curve_to(r*.25,-r*.55,r*.95,-r*.25,r*.85,r*.22);c.curve_to(r*.78,r*.55,r*.30,r*.58,r*.10,r*.32);c.curve_to(r*.10,r*.62,r*.22,r*.82,r*.36,r*.92);c.line_to(-r*.36,r*.92);c.curve_to(-r*.22,r*.82,-r*.10,r*.62,-r*.10,r*.32);c.curve_to(-r*.30,r*.58,-r*.78,r*.55,-r*.85,r*.22);c.curve_to(-r*.95,-r*.25,-r*.25,-r*.55,0,-r);c.close_path();c.fill()
    return f
def club(r=.5): return U(circ(0,-r*.42,r*.36),circ(-r*.44,r*.14,r*.36),circ(r*.44,r*.14,r*.36),poly([(0,-r*.1),(r*.32,r*.92),(-r*.32,r*.92)]),circ(0,0,r*.22))
def diamond(r=.5): return poly([(0,-r),(r*.68,0),(0,r),(-r*.68,0)])
def eyeshape(w=1.,h=.5):
    def f(c): c.move_to(-w,0);c.curve_to(-w*.5,-h*1.15,w*.5,-h*1.15,w,0);c.curve_to(w*.5,h*1.05,-w*.5,h*1.05,-w,0);c.close_path();c.fill()
    return f
def leaf(L=1.,w=.42):
    def f(c): c.move_to(0,0);c.curve_to(w*.9,-L*.18,w*.78,-L*.66,0,-L);c.curve_to(-w*.78,-L*.66,-w*.9,-L*.18,0,0);c.close_path();c.fill()
    return f
def gear(n=10,r=.6,h=.12,hole=.22):
    p=[]
    for i in range(n):
        a=i*TAU/n;q=TAU/n
        for u,v in((-.30,r),(-.20,r+h),(.20,r+h),(.30,r)): p.append((cos(a+u*q)*v,sin(a+u*q)*v))
    g=poly(p);return cut(g,circ(0,0,hole)) if hole else g
def crystal(L=1.,w=.3,tip=.32): return poly([(0,-L),(w/2,-L+tip),(w*.46,-.02),(0,.06),(-w*.46,-.02),(-w/2,-L+tip)])
def link(L=.34,w=.20,t=.07): return lambda c:(c.set_line_width(t),c.new_sub_path(),c.arc(0,-L/2+w/2,w/2,PI,0),c.arc(0,L/2-w/2,w/2,0,PI),c.close_path(),c.stroke())
def linkside(L=.30,t=.075): return line([(0,-L/2),(0,L/2)],t,False)
def feather(L=1.,w=.22,b=.12): return smooth([(0,0),(w*.5,-L*.18),(w*.62,-L*.5),(w*.42,-L*.82),(b*.2,-L),(-w*.20,-L*.80),(-w*.34,-L*.45),(-w*.22,-L*.12)])
def wingp(n=7,L=1.,spread=(.15,1.75),w=.22,root=(0,0)):
    """danh sách lông cánh (fn, góc) xòe về bên phải"""
    o=[]
    for i in range(n):
        t=i/(n-1);a=spread[0]+(spread[1]-spread[0])*t;l=L*(1-.52*t**1.3);o.append((T(feather(l,w*(1.05-.25*t)),root[0]+cos(a-PI/2)*.04+t*.02,root[1]+t*.16,a),t))
    return o
