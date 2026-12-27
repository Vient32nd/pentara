import os,sys,subprocess
if os.environ.get('PW')!='600': sys.exit(subprocess.run([sys.executable,__file__,*sys.argv[1:]],env={**os.environ,'PW':'600','PH':'900','PS':'600'}).returncode)
from motif import *
from kit import letter,text,curl,MT,GEM
from ic5 import sun
def pack(k,c1,c2,c3,hero,emb,yo=.12,zoom=1.):
    s=Ic(c1,c2,7);W,H_=.90,1.38;C1,C2,C3=hx(c1),hx(c2),hx(c3)
    P=[(-W,-H_)]+[(-W+2*W*(i+.5)/24,-H_-.022*(i%2)) for i in range(24)]+[(W,-H_),(W-.012,-H_+.13),(W+.012,0),(W-.012,H_-.13),(W,H_)]+[(W-2*W*(i+.5)/24,H_+.022*(i%2)) for i in range(24)]+[(-W,H_),(-W+.012,H_-.13),(-W-.012,0),(-W+.012,-H_+.13)];m=mk(poly(P));s.al=m.copy()
    # giấy bạc
    n=nz(X*.35,Y*.30,1.9,5);n2=nz(X*.9+Y*.2,Y*.12,1.4,6);g=np.clip(.5+.42*np.sin(X*2.1-Y*1.3+n*5.2),0,1)
    s.im=(C3*(.30+.5*n[...,None])*(1-g[...,None])+C1*g[...,None]*(.45+.5*n2[...,None]))*m[...,None]
    s.rays((0,-.10),c2,.55);magic(s,0,-.10,.80,[5,6,12][['b','s','g'].index(k)],[2,2,5][['b','s','g'].index(k)],c2,.55)
    s.glow(0,-.12,.85,c1,.5)
    # hình tướng
    a=cv2.imread(f'/home/claude/forge/artout/{hero}/f.png',-1).astype(np.float32)/255;h=int(Hp*.80*zoom);w=int(h*a.shape[1]/a.shape[0]);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);L=np.zeros((Hp,Wp,4),np.float32);x0=(Wp-w)//2;y0=int(Hp*yo);xa,ya=max(0,x0),max(0,y0);xb,yb=min(Wp,x0+w),min(Hp,y0+h);L[ya:yb,xa:xb]=a[ya-y0:yb-y0,xa-x0:xb-x0]
    A=L[...,3]*mk(rrect(-W+.05,-1.6,2*W-.10,2.56,.02));A=A*ss(.99,.70,Y);s.im+=C2*((blur(A,.05)*.5+blur(A,.14)*.5)*.8)[...,None];rgb=np.where(L[...,2::-1]<=.04045,L[...,2::-1]/12.92,((L[...,2::-1]+.055)/1.055)**2.4);s.im=s.im*(1-A[...,None])+rgb*1.25*A[...,None]
    # dải tên và biểu tượng
    bd=ss(.52,.80,Y)*m;s.im=s.im*(1-bd[...,None]*.88)+C3*.10*bd[...,None]
    t=mk(text('Ngũ Ấn',.40,0,.93,'Xalegreyasc900',-.008));O=np.clip(blur(t,.02)*4,0,1);s.flat(O,'#0a0416');s.obj(t,'gold',w=None,prof='chisel',k=1.4,sh=.3,ol=0,env=.8,glow=.4,gc='#ffb52e')
    {'b':lambda:seal(s,0,1.12,.115,gl=.8,mc=c2),'s':lambda:s.obj(crescent(.12,.40,.84,0,1.12,-.5),'silver',w=.04,glow=.9),'g':lambda:sun(s,0,1.12,.085,12,1.,True,1.)}[k]()
    for sx in(-1,1): s.obj(T(taper([(0,0),(.22,-.02),(.52,.03)],.035,.0),sx*.17,1.12,0,1,sx,1),'gold',w=None,prof='chisel',k=1.4,sh=.3)
    # mép dập và ánh giấy
    for sy in(-1,1):
        e=mk(rrect(-W-.02,sy*(H_-.055)-.075,2*W+.04,.15,.0))*m;st=.5+.5*np.sin(X*150);s.im=s.im*(1-e[...,None]*.75)+(C1*.5+.25)*(e*(.22+.75*st**2))[...,None];s.im+=(.6*C2+.4)*(np.exp(-((Y-sy*(H_-.135))/.006)**2)*m*.8)[...,None]
    e=np.clip(blur(m,.035),0,1);hh=m*np.clip((1-e)*2.2,0,1);s.im*=(1-hh*.55)[...,None]
    hl=np.exp(-((X*.94+Y*.34+.42)/.10)**2)*.34+np.exp(-((X*.94+Y*.34-.36)/.05)**2)*.22+np.exp(-((X*.94+Y*.34+.20)/.02)**2)*.16;s.im+=(C2*.5+.5)*(hl*m*(.6+.8*n))[...,None];s.im+=np.exp(-((X+W-.035)/.014)**2)[...,None]*m[...,None]*.5
    s.im*=m[...,None];o=s.rgba(400,600,paint=.12,shadow=.0,glow=0.);cv2.imwrite(f'/home/claude/game3/art/pack-{k}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,88]);print(k,os.path.getsize(f'/home/claude/game3/art/pack-{k}.webp')//1024,'KB')
CF=dict(b=('#e0a45a','#ffe2b0','#5a2f14','seiran','seal'),s=('#7f9bff','#eaf0ff','#1c2470','tuyet','moon'),g=('#ff5a4a','#ffd76a','#6a0f2a','kairon','sun'))
if __name__=='__main__':
    a=sys.argv[1:]
    for x in a:
        k,h=x.split('=');CF[k]=(*CF[k][:3],h,CF[k][4])
    for k,v in CF.items(): pack(k,*v)
