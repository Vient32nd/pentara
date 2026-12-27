# Khung, nút, vòng, chữ nổi cho giao diện (có alpha)
import os,sys,subprocess
CFG={'word':None}
from motif import *
OUT='/home/claude/game3/art/'
def save(n,o,q=90): cv2.imwrite(OUT+n+'.webp',o,[cv2.IMWRITE_WEBP_QUALITY,q]);print(n,o.shape[1],o.shape[0],os.path.getsize(OUT+n+'.webp')//1024,'KB')
MT=dict(C=['#0a0708','#2a1f1c','#64503f','#a68a6c','#dccdb0','#fffaf0'],R=['#040a1a','#0f2c58','#2c68b0','#78bcf0','#d6f0ff','#ffffff'],SR=['#0a0318','#30105c','#7436c0','#bc86f6','#f0dcff','#ffffff'],SSR=RAMP['gold'],UR=['#14020a','#5c0818','#bc1c30','#f45a50','#ffc49a','#fffaf0'])
GEM=dict(C='#b9c2d8',R='#3ea2ff',SR='#b45cff',SSR='#ffb52e',UR='#ff3352')
def text(t,sz,x=0,y=0,font='Xalegreyasc900',sp=0.):
    def f(c):
        c.select_font_face(font);c.set_font_size(sz);ad=[c.text_extents(ch)[4]+sp for ch in t];w=sum(ad)-sp;px=x-w/2
        for ch,a in zip(t,ad): c.move_to(px,y);c.text_path(ch);px+=a
        c.fill()
    return f
def letter(name,t,sz,mat='gold',c1='#ffb52e',ol='#1a0a2a',glow=.5,y=.30,w=None,h=None,sp=.0,extra=None,font='Xalegreyasc900',spark=0):
    s=Ic(c1,'#fff',3)
    if extra: extra(s)
    m=mk(text(t,sz,0,y,font,sp));O=np.clip(blur(m,.030)*4.2,0,1);O2=np.clip(blur(m,.016)*5,0,1)
    s.im+=s.c1*((blur(m,.10)*.55+blur(m,.24)*.45)*glow)[...,None]
    s.flat(O,ol,1.,1.);s.obj(O2,['#000000','#1c0c10','#4a2a14','#8a5a24','#d8a850','#fff0c0'] if mat=='gold' else ['#000004','#0c1024','#222c54','#4a5c94','#98acd8','#ffffff'],w=.03,sh=0,ol=0,k=1.)
    s.obj(m,mat,w=None,prof='chisel',k=1.5,sh=.5,so=(.0,.02),ol=0,env=.8,spec=1.,nzk=.08,rim=.4)
    g=ss(.10,-.5,(Y-y+sz*.35)/sz);s.im*=(1-.30*(1-g)*m)[...,None]
    if spark: s.star(-Wp/S*.55,y-sz*.55,.5,'#fff',1.6,.2);s.star(Wp/S*.48,y-sz*.15,.35,'#fff',1.2,.3)
    save(name,s.rgba(w,h,paint=.2))
def curl(sx=1,sy=1,k=1.,x=0,y=0):
    """hoa văn cuộn ở góc"""
    return T(U(taper([(.02,.42),(.03,.18),(.12,.05),(.34,.02),(.50,.10),(.46,.20),(.36,.17)],.085,.02,prof=lambda t:(.35+.65*sin(PI*min(1,t*1.25+.12))) if t<.8 else .28),taper([(.42,.02),(.18,.03),(.05,.12),(.02,.34),(.10,.50),(.20,.46),(.17,.36)],.085,.02,prof=lambda t:(.35+.65*sin(PI*min(1,t*1.25+.12))) if t<.8 else .28)),x,y,0,k,sx,sy)
def oct_(w,h,c): return poly([(-w+c,-h),(w-c,-h),(w,-h+c),(w,h-c),(w-c,h),(-w+c,h),(-w,h-c),(-w,-h+c)])
def frame(r):
    s=Ic(GEM[r],'#ffe2a0',5);M=MT[r];W,Hh=.875,1.205;c=.13 if r!='C' else .10;t={'C':.060,'R':.056,'SR':.060,'SSR':.066,'UR':.070}[r];lv='C R SR SSR UR'.split().index(r)
    O=oct_(W,Hh,c);I1=oct_(W-t,Hh-t,c*.82);I2=oct_(W-t-.022,Hh-t-.022,c*.76);I3=oct_(W-t-.034,Hh-t-.034,c*.74)
    # bóng trong cửa sổ ảnh
    win=mk(I2);e=np.clip(1-blur(win,.05),0,1)*win;s.al=np.maximum(s.al,e*.75)
    if lv>=2: s.im+=s.c1*((np.clip(blur(mk(O),.05)-mk(O),0,1))*(.5+.35*lv/4))[...,None]
    if lv>=3:
        for sx in(-1,1):
            for i in range(3+(lv>3)): s.obj(T(taper([(0,0),(.05,-.10),(.03,-.24+.03*i)],.075,.0),sx*(W-.10-i*.12),-Hh+.02,sx*(.55-i*.14),1.,sx,1),M,w=None,prof='chisel',k=1.4,sh=.3)
            for i in range(3+(lv>3)): s.obj(T(taper([(0,0),(.05,-.09),(.03,-.20+.03*i)],.065,.0),sx*(W-.02),-Hh+.16+i*.13,sx*(1.05+i*.10),1.,sx,1),M,w=None,prof='chisel',k=1.4,sh=.3)
    s.obj(cut(O,I1),M,w=t*.8,k=1.2,sh=.3,nzk=.18,env=.8);s.obj(cut(I1,I2),'gold' if lv>=1 else 'dark',w=.018,sh=.5,so=(0,.01),k=1.2);
    if lv>=2: s.lines(cut(I2,I3),s.c1,.7,.8)
    # góc
    if lv>=1:
        for sx in(-1,1):
            for sy in(-1,1):
                k=[0,.62,.74,.86,.95][lv];s.obj(curl(-sx,-sy,k,sx*(W-.005),sy*(Hh-.005)),'gold' if lv!=2 else ['#0c0418','#3a1a66','#8a56cc','#d0a4fa','#f8ecff','#ffffff'],w=.035,k=1.4,sh=.55,env=.85);s.obj(T(diamond(.085),sx*(W-.055),sy*(Hh-.055)),ramp(GEM[r]),w=None,prof='chisel',k=1.6,glow=.5,sh=.4,spec=1.2)
    else:
        for sx in(-1,1):
            for sy in(-1,1): s.obj(T(circ(0,0,.034),sx*(W-.09),sy*(Hh-.09)),M,w=.03,sh=.4)
    # ngọc đỉnh
    if lv>=1:
        k=[0,.75,.9,1.,1.1][lv]
        for sx in(-1,1):
            for i in range(lv+1): s.obj(T(taper([(0,0),(.10,-.02),(.24+.07*lv-.06*i,-.10+.075*i)],.075,.0),sx*.06,-Hh+.06+.012*i,0,k,sx,1),'gold',w=None,prof='chisel',k=1.5,sh=.4)
        s.obj(T(diamond(.155),0,-Hh+.055,0,k),'gold',w=.05,k=1.3,sh=.5);s.obj(T(diamond(.105),0,-Hh+.055,0,k),ramp(GEM[r]),w=None,prof='chisel',k=1.7,glow=.9,spec=1.6,sh=.2)
        if lv==4:
            for x,h in((0,.17),(-.085,.12),(.085,.12)): s.obj(T(poly([(-.03,0),(0,-h),(.03,0)]),x,-Hh-.045+abs(x)*.5),'gold',w=None,prof='chisel',k=1.5)
        s.star(-.02,-Hh+.03,.12+.03*lv,'#fff',1.2,0)
    # bảng tên
    y0,y1=.755,1.165;P=poly([(-.76,y0+.07),(-.62,y0),(.62,y0),(.76,y0+.07),(.76,y1-.07),(.62,y1),(-.62,y1),(-.76,y1-.07)]);m=mk(P);h=hx(GEM[r]);s.al=np.maximum(s.al,m*.90);s.im=s.im*(1-m[...,None])+(hx('#07060f')+h*.035*(1+ss(y1,y0,Y)[...,None]*1.6))*m[...,None]
    s.obj(cut(P,T(P,0,(y0+y1)/2*.05,0,.95)),'gold' if lv>=1 else M,w=.02,k=1.3,sh=.3);
    for sx in(-1,1): s.obj(T(diamond(.062),sx*.76,(y0+y1)/2),ramp(GEM[r]) if lv else M,w=None,prof='chisel',k=1.6,glow=.3 if lv else 0,sh=.4)
    s.lines(line([(-.50,y0+.002),(.50,y0+.002)],.008,False),GEM[r],.6 if lv else .2,.8);fd=ss(1.0,.90,np.abs(X))*ss(1.333,1.23,np.abs(Y));s.im=s.im*np.maximum(s.al,fd)[...,None];save('fr-'+r,s.rgba(420,560,paint=.15,shadow=.35,glow=.9),88)
def cardback():
    s=Ic('#8f4bff','#ffd76a',5);W,Hh=.875,1.205;O=oct_(W,Hh,.13);m=mk(O);n=nz(X*.35,Y*.35,1.8,5);s.al=m.copy();s.im+=(hx('#0c0420')+hx('#4a1a9a')*(np.exp(-(np.hypot(X,Y*.8)/.95)**2*1.3)*(.35+.9*ss(.35,.8,n)))[...,None])*m[...,None]
    s.rays((0,0),'#7a3ae0',.35)
    for i in range(24): a=i*TAU/24;s.lines(line([tuple(V2(a,.50)),tuple(V2(a,.50+.24*(1 if i%2 else .7)))],.010,False),'#ffd76a',.6,.6)
    s.lines(U(ring(0,0,.76,.012),ring(0,0,.72,.007)),'#c89aff',.6,.7);s.obj(cut(O,oct_(W-.075,Hh-.075,.105)),'gold',w=.055,k=1.25,env=.8,sh=.6);s.obj(cut(oct_(W-.12,Hh-.12,.10),oct_(W-.145,Hh-.145,.09)),'gold',w=.02,sh=.4)
    for sx in(-1,1):
        for sy in(-1,1): s.obj(curl(-sx,-sy,.95,sx*(W-.06),sy*(Hh-.06)),'gold',w=.035,k=1.4,sh=.6);s.obj(T(diamond(.09),sx*(W-.10),sy*(Hh-.10)),ramp('#ff3df2'),w=None,prof='chisel',k=1.6,glow=.6)
    for sy in(-1,1): s.obj(T(U(taper([(0,0),(.16,-.03),(.30,-.16)],.06,.0),taper([(0,0),(-.16,-.03),(-.30,-.16)],.06,.0)),0,sy*.98,0 if sy<0 else PI,1.),'gold',w=None,prof='chisel',k=1.4);s.obj(T(diamond(.10),0,sy*.98),ramp('#ffb52e'),w=None,prof='chisel',k=1.6,glow=.6)
    for i in range(5): a=-PI/2+i*TAU/5;s.obj(T(circ(0,0,.115),cos(a)*.56,sin(a)*.56),'gold',w=.05,glow=.3);s.obj(T(diamond(.075),cos(a)*.56,sin(a)*.56,a+PI/2),ramp(['#ff4a3a','#ffb52e','#4dffa0','#4db8ff','#c06bff'][i]),w=None,prof='chisel',k=1.7,glow=.9,spec=1.5)
    s.lines(U(*[line([(cos(-PI/2+i*TAU/5)*.45,sin(-PI/2+i*TAU/5)*.45),(cos(-PI/2+(i+2)*TAU/5)*.45,sin(-PI/2+(i+2)*TAU/5)*.45)],.022,False) for i in range(5)]),'#ffd76a',1.1,1.);seal(s,0,0,.30,gl=1.,mc='#ffb0ff');s.star(-.10,-.14,.4,'#fff',1.4,.2);s.im*=m[...,None];save('cback',s.rgba(420,560,paint=.25,glow=0.),88)
def rings():
    s=Ic('#ffb52e','#fff',5);R0=cut(circ(0,0,.985),circ(0,0,.775));s.obj(cut(circ(0,0,.985),circ(0,0,.93)),'dark',w=.03,sh=0,ol=0);s.obj(cut(circ(0,0,.945),circ(0,0,.815)),'gold',w=.055,k=1.25,sh=0,ol=.4,env=.8,nzk=.16,bump=s.groove(ring(0,0,.88,.012),1.));s.obj(cut(circ(0,0,.825),circ(0,0,.765)),'dark',w=.03,sh=0,ol=0,rim=0)
    for i in range(4): a=PI/4+i*PI/2;s.obj(T(diamond(.085),cos(a)*.88,sin(a)*.88,a+PI/2),'gold',w=None,prof='chisel',k=1.6,sh=.5)
    win=mk(circ(0,0,.79));s.al=np.maximum(s.al,np.clip(1-blur(win,.05),0,1)*win*.85);save('ring-s',s.rgba(176,176,paint=.1,glow=0),92)
    s=Ic('#ff5a3a','#fff',6)
    for i in range(5):
        a=-PI/2+PI/5+i*TAU/5
        for o in(-.16,0,.16): s.obj(T(taper([(0,.06),(0,-.10),(0,-.20 if o==0 else -.14)],.12 if o==0 else .08,.0),cos(a+o)*.80,sin(a+o)*.80,a+o+PI/2),'gold',w=None,prof='chisel',k=1.5,sh=.4)
    s.obj(cut(circ(0,0,.875),circ(0,0,.82)),'dark',w=.03,sh=.4,ol=0);s.obj(cut(circ(0,0,.85),circ(0,0,.700)),'gold',w=.06,k=1.25,sh=0,ol=.4,env=.85,nzk=.16,bump=s.groove(ring(0,0,.775,.012),1.));s.obj(cut(circ(0,0,.712),circ(0,0,.655)),'dark',w=.03,sh=0,ol=0,rim=0)
    for i in range(5): a=-PI/2+i*TAU/5;s.obj(T(circ(0,0,.135),cos(a)*.79,sin(a)*.79),'gold',w=.05,k=1.3,sh=.5);s.obj(T(circ(0,0,.085),cos(a)*.79,sin(a)*.79),['#05040a','#0c0a18','#1c1a30','#34304e','#5a5478','#a8a0c8'],w=.07,sh=0,ol=0,rim=0)
    win=mk(circ(0,0,.67));s.al=np.maximum(s.al,np.clip(1-blur(win,.05),0,1)*win*.85);save('ring-u',s.rgba(256,256,paint=.1,glow=0),92)
    s=Ic('#9fc0ff','#fff',7);
    for i in(-1,1): s.obj(T(taper([(0,0),(.22,-.06),(.34,-.26)],.12,.0),i*.62,-.70,0,1.,i,1),'gold',w=None,prof='chisel',k=1.4)
    s.obj(cut(circ(0,0,.96),circ(0,0,.91)),'dark',w=.03,sh=0,ol=0);s.obj(cut(circ(0,0,.925),circ(0,0,.80)),'gold',w=.055,k=1.25,sh=0,ol=.4,env=.8,nzk=.16);s.obj(cut(circ(0,0,.81),circ(0,0,.76)),'dark',w=.03,sh=0,ol=0,rim=0);win=mk(circ(0,0,.78));s.al=np.maximum(s.al,np.clip(1-blur(win,.05),0,1)*win*.85)
    s.obj(T(poly([(-.30,-.13),(.30,-.13),(.38,0),(.26,.15),(-.26,.15),(-.38,0)]),0,.82),'gold',w=.05,k=1.3,sh=.5);s.obj(T(poly([(-.255,-.085),(.255,-.085),(.315,0),(.22,.105),(-.22,.105),(-.315,0)]),0,.82),'dark',w=.04,sh=0,lift=-.18,rim=0,edge=0);save('ring-p',s.rgba(200,200,paint=.1,glow=0),92)
    s=Ic('#9fc0ff','#fff',8);s.obj(cut(circ(0,0,.985),circ(0,0,.89)),'gold',w=.045,k=1.25,sh=0,ol=.3,env=.8,nzk=.16);s.obj(cut(circ(0,0,.905),circ(0,0,.86)),'dark',w=.03,sh=0,ol=0,rim=0)
    for i in range(24):
        a=i*TAU/24;s.flat(T(rrect(-.008,-.035,.016,.05 if i%6 else .08,.006),cos(a)*.93,sin(a)*.93,a+PI/2),'#1a0a08',1.,.8)
    for i in range(4): a=i*PI/2;s.obj(T(diamond(.10),cos(a)*.93,sin(a)*.93,a+PI/2),'gold',w=None,prof='chisel',k=1.6,sh=.5)
    save('ring-m',s.rgba(280,280,paint=.1,glow=0),90)
def buttons():
    for n,c,M,h in(('gold','#ffb52e',['#2a0c04','#7a3208','#d07a14','#f6b838','#ffe488','#fffbe4'],'#ffd76a'),('blue','#3a8aff',['#040a24','#0c2a6a','#1c56b8','#3e8cf0','#9ad0ff','#ffffff'],'#8fd0ff'),('red','#ff3a3a',['#1c0206','#6a0a14','#b81c26','#ee4a3e','#ffa488','#fff4ea'],'#ffb0a0'),('dark','#8f9fe0',['#04050e','#0e1228','#1c2450','#34407c','#6a7cc0','#d8e2ff'],'#9fb4ff')):
        s=Ic(c,'#fff',5);w,hh=Wp/S-.05,.88;K=lambda d:poly([(-w+.62-d*.4,-hh+d),(w-.62+d*.4,-hh+d),(w-d*1.35,0),(w-.62+d*.4,hh-d),(-w+.62-d*.4,hh-d),(-w+d*1.35,0)])
        s.obj(K(0),'gold',w=.10,k=1.2,sh=0,ol=0,env=.85,nzk=.12);s.obj(K(.12),'dark',w=.04,sh=0,ol=0,lift=-.15,rim=0);m=mk(K(.17));s.obj(m,M,w=.16,k=.9,sh=0,ol=0,nzk=.05,tilt=0.,lift=-.06,spec=.4,edge=.3,rim=.3)
        g=ss(.75,-.85,Y);s.im=s.im*(1-m[...,None])+s.im*m[...,None]*(.42+1.05*g[...,None]);s.im+=hx(h)*(m*np.exp(-((Y-.72)/.22)**2)*.55)[...,None]+hx(h)*(m*np.exp(-((Y+.42)/.10)**2)*.16*np.exp(-(X/(w*.8))**4))[...,None]
        for sx in(-1,1): s.obj(T(diamond(.17),sx*(w-.14),0),ramp(c),w=None,prof='chisel',k=1.6,glow=.4,sh=.4,spec=1.2)
        save('btn-'+n,s.rgba(None,None,paint=.0,shadow=.4,glow=0),92)
def panel():
    s=Ic('#8fb0ff','#fff',5);w=.95;O=oct_(w,w,.20);m=mk(O);s.al=m*.86;s.im+=(hx('#070a1e')*(1-ss(-1,1,Y))[...,None]*1.6+hx('#0a0a20')*.9)*m[...,None]
    s.obj(cut(O,oct_(w-.030,w-.030,.19)),'gold',w=.018,k=1.2,sh=0,ol=0,lift=-.12);s.obj(cut(oct_(w-.065,w-.065,.18),oct_(w-.078,w-.078,.175)),'gold',w=.01,sh=0,ol=0,lift=-.28,rim=0)
    for sx in(-1,1):
        for sy in(-1,1): s.obj(T(curl(-1,-1,.66),sx*w*.995,sy*w*.995,0,1,sx,sy),'gold',w=.035,k=1.3,sh=.5);s.obj(T(diamond(.075),sx*(w-.075),sy*(w-.075)),ramp('#4aa8ff'),w=None,prof='chisel',k=1.6,glow=.3)
    save('panel',s.rgba(None,None,paint=0,glow=0),92)
def plate():
    s=Ic('#8fb0ff','#ffd76a',5);P=lambda d:poly([(-1.95+d*2.2,-1.05),(1.95-d*2.2,-1.05),(1.58-d*1.2,-.30+d*.2),(.98-d*.6,.30-d*.8),(.52-d*.4,.80-d),(-.52+d*.4,.80-d),(-.98+d*.6,.30-d*.8),(-1.58+d*1.2,-.30+d*.2)])
    s.obj(P(0),'gold',w=.07,k=1.2,sh=0,ol=0,env=.85,nzk=.12);s.obj(P(.075),'dark',w=.04,sh=0,ol=0,lift=-.2,rim=0);m=mk(P(.105));s.im=s.im*(1-m[...,None])+(hx('#060818')+hx('#1c2a6a')*(ss(.8,-1.,Y)*.55)[...,None])*m[...,None]
    for sx in(-1,1): s.obj(T(taper([(0,0),(.18,.05),(.40,-.05)],.10,.0),sx*1.0,.20,0,1,sx,1),'gold',w=None,prof='chisel',k=1.4)
    s.obj(T(diamond(.17),0,.80),'gold',w=.05,k=1.3,sh=.5);s.obj(T(diamond(.11),0,.80),ramp('#ff3352'),w=None,prof='chisel',k=1.7,glow=.9,spec=1.5);save('plate',s.rgba(None,None,paint=.1,shadow=.4,glow=.8),92)
def bar():
    s=Ic('#8fb0ff','#ffd76a',5);w=Wp/S;P=lambda d:poly([(-w-.2,-.80+d),(w-.62-d*.4,-.80+d),(w-.10-d*1.3,.10),(w-.80-d*.5,.80-d),(-w-.2,.80-d)]);s.obj(cut(P(0),P(.20)),'gold',w=.10,k=1.2,sh=0,ol=0,env=.85,nzk=.12);s.obj(cut(P(.19),P(.28)),'dark',w=.05,sh=0,ol=0,lift=-.2,rim=0);s.obj(T(diamond(.30),w-.36,.06),'gold',w=.08,k=1.3);s.obj(T(diamond(.19),w-.36,.06),ramp('#ff3352'),w=None,prof='chisel',k=1.7,spec=1.4,sh=0);save('bar',s.rgba(None,None,paint=0,shadow=.4,glow=0),92)
def badges():
    o=[]
    for r in'C R SR SSR UR'.split():
        s=Ic(GEM[r],'#ffe2a0',5);lv='C R SR SSR UR'.split().index(r)
        if lv>=2:
            for sx in(-1,1):
                for i in range(lv+1): s.obj(T(taper([(0,0),(.22,-.05),(.46+.08*lv-.08*i,-.34+.20*i)],.17,.0),sx*.26,.10+.03*i,0,1,sx,1),'gold',w=None,prof='chisel',k=1.5,sh=.4)
        if lv==4:
            for x,h in((0,.42),(-.19,.30),(.19,.30)): s.obj(T(poly([(-.08,0),(0,-h),(.08,0)]),x,-.46+abs(x)*.3),'gold',w=None,prof='chisel',k=1.5)
        F=[diamond(.60),ngon(6,.60),star(4,.80,.60),star(5,.78,.62),star(8,.74,.72)][lv];s.obj(F,'gold' if lv else MT['C'],w=.10,k=1.3,sh=.5,glow=.3 if lv>1 else 0);s.obj(T(F,0,0,0,.70),ramp(GEM[r]),w=None,prof='chisel',k=1.7,glow=.7 if lv else 0,spec=1.6);s.star(-.16,-.20,.40,'#fff',1.2,.1);o.append(s.rgba(112,112,paint=.1,glow=.8))
    save('rar',np.hstack(o),92)
def navs():
    o=[]
    def E(f,c='#9fc0ff'): s=Ic(c,'#ffd76a',9);f(s);o.append(s.rgba(160,160,paint=.25,shadow=.5,glow=.8))
    def arena(s): [sword(s,-sin(r)*.62,.60,r,1.,1.38,.24,glow=.5) for r in(-.78,.78)];s.obj(T(shield(.74,.88),0,.06),'gold',w=.08,glow=.3);s.obj(T(shield(.56,.68),0,.05),ramp('#e03a3a','#1a0206'),w=.14,sh=.3,dome=.6);s.obj(T(star(5,.20,.45),0,.03),'gold',w=None,prof='chisel',k=1.5,sh=.3);s.star(.50,-.62,.35,'#fff',1.4,.2)
    def tower(s):
        St=['#0c0c1c','#2c3054','#5e688e','#9aa6c4','#dbe4f4','#ffffff'];s.obj(poly([(-.42,.86),(-.36,-.20),(.36,-.20),(.42,.86)]),St,w=.18,k=1.1,bump=s.groove(U(*[line([(-.45,y),(.45,y)],.02,False) for y in(.0,.22,.44,.66)],*[line([(x+(i%2)*.1,.0+i*.22),(x+(i%2)*.1,.22+i*.22)],.016,False) for i in range(4) for x in(-.2,.05,.25)]),1.3));s.obj(poly([(-.52,-.18),(-.56,-.52),(-.36,-.52),(-.36,-.40),(-.18,-.40),(-.18,-.52),(.18,-.52),(.18,-.40),(.36,-.40),(.36,-.52),(.56,-.52),(.52,-.18)]),St,w=.09,k=1.2)
        s.obj(poly([(-.30,-.42),(0,-.98),(.30,-.42)]),ramp('#7a3ae0'),w=None,prof='chisel',k=1.2,glow=.3);s.obj(circ(0,-.98,.06),'gold',w=.05);s.flat(smooth([(-.13,.86),(-.14,.52),(0,.36),(.14,.52),(.13,.86)]),'#0a0410');s.lines(U(rrect(-.05,.02,.10,.18,.04),rrect(-.22,-.36,.0,.0,.0) if 0 else circ(0,-.60,.05)),'#ffc85a',1.8,1.4)
        for x in(-.56,.56): s.obj(poly([(x-.12,.86),(x-.11,.30),(x+.11,.30),(x+.12,.86)]),St,w=.08,k=1.1);s.obj(poly([(x-.16,.32),(x,-.02),(x+.16,.32)]),ramp('#7a3ae0'),w=None,prof='chisel',k=1.2)
    def pack(s):
        cardback(s,-.30,.06,-.34,.92) if False else None
        for x,y,r,c in((-.32,.02,-.36,'#3a8aff'),(.34,.04,.36,'#ff4a5a')): s.obj(T(rrect(-.40,-.58,.80,1.16,.08),x,y,r),'gold',w=.06,glow=.2);s.obj(T(rrect(-.33,-.51,.66,1.02,.05),x,y,r),ramp(c),w=.10,sh=0,dome=.4)
        s.obj(rrect(-.44,-.66,.88,1.32,.08),'gold',w=.07,glow=.4);s.obj(rrect(-.36,-.58,.72,1.16,.05),ramp('#8a3aff'),w=.12,sh=.2,dome=.5);seal(s,0,0,.26,gl=.7,mc='#ffe0ff');s.star(-.22,-.42,.34,'#fff',1.4,.2)
    def hero(s):
        s.obj(smooth([(0,-.66),(.34,-.56),(.50,-.20),(.48,.20),(.34,.56),(.14,.78),(-.14,.78),(-.34,.56),(-.48,.20),(-.50,-.20),(-.34,-.56)]),'silver',w=.34,k=1.15,glow=.3);s.flat(U(poly([(-.38,-.06),(-.07,.05),(-.07,.16),(-.34,.10)]),poly([(.38,-.06),(.07,.05),(.07,.16),(.34,.10)]),poly([(-.035,.14),(.035,.14),(.055,.76),(-.055,.76)])),'#04040c');s.lines(U(circ(-.21,.055,.03),circ(.21,.055,.03)),'#5fd0ff',2.6,2.,1.)
        s.obj(taper([(0,.02),(0,-.40),(0,-.92)],.17,.05),'gold',w=None,prof='chisel',k=1.4)
        for sd in(-1,1):
            for i in range(3): s.obj(T(taper([(.36,-.10+i*.10),(.62,-.34+i*.14),(.72,-.80+i*.26)],.17-.02*i,.0),0,0,0,1,sd,1),'gold',w=None,prof='chisel',k=1.4,sh=.5)
        s.obj(circ(0,-.24,.10),ramp('#ff3a5a'),w=.09,glow=.7,spec=1.5);s.star(-.22,-.36,.3,'#fff',1.2,.2)
    def relic(s):
        s.obj(ring(0,-.62,.34,.07,PI*.86,PI*2.14,1.1),'gold',w=.03);s.obj(T(star(6,.84,.72),0,.16),'gold',w=.10,k=1.3,glow=.3);s.obj(circ(0,.16,.46),'gold',w=.06,sh=.4);s.facets(circ(0,.16,.38),ramp('#1fd8a0'),n=18,seed=4,k=1.3,edge=1.1,glow=.9);s.star(-.14,.0,.44,'#fff',1.6,.2)
        for i in range(6): a=-PI/2+i*TAU/6;s.obj(circ(cos(a)*.66,.16+sin(a)*.66,.055),ramp('#ff3a5a'),w=.05,sh=.4,glow=.3)
    def train(s):
        for r,m in((.80,'silver'),(.62,ramp('#e03a3a','#1a0206')),(.44,'silver'),(.26,ramp('#e03a3a','#1a0206'))): s.obj(T(circ(0,0,r),-.06,.08),m,w=.07,sh=.3,k=1.1,ol=.5,glow=.15)
        arrow(s,-.06,.08,PI+PI/4+.0,.86,1.28,'gold',.6,'#ffe0a0','white',.17);s.star(-.06,.08,.3,'#fff',1.5,.2)
    def gearic(s): s.obj(gear(10,.62,.20,.0),'steel',w=.10,k=1.25,glow=.2,nzk=.16);s.obj(cut(circ(0,0,.48),circ(0,0,.22)),'gold',w=.08,k=1.3);s.flat(circ(0,0,.20),'#05060e');s.star(-.30,-.34,.3,'#fff',1.1,.2)
    def coin(s): s.obj(circ(0,0,.86),'gold',w=.12,k=1.2,glow=.2,bump=s.groove(ring(0,0,.70,.03),1.6),dome=.5);s.obj(T(star(5,.46,.46),0,.02),'gold',w=None,prof='chisel',k=1.7,sh=.5,lift=.06);s.star(-.42,-.46,.4,'#fff',1.4,.2)
    def dust(s): M=ramp('#b06bff','#140430');[s.cryst(x,y,r,L,w,M,tip=.9,seed=i+1,glow=.4) for i,(x,y,r,L,w) in enumerate([(-.26,.62,-.55,.92,.32),(.28,.62,.55,.96,.32),(0,.74,.0,1.52,.44)])];s.star(-.06,-.34,.5,'#fff',1.7,.1)
    def lockic(s): s.obj(lambda c:(c.set_line_width(.17),c.new_sub_path(),c.arc(0,-.22,.34,PI,0),c.line_to(.34,.06),c.move_to(-.34,-.22),c.line_to(-.34,.06),c.stroke()),'steel',w=.07);s.obj(rrect(-.56,-.04,1.12,.86,.12),'gold',w=.12,k=1.2,dome=.4);s.flat(U(circ(0,.30,.12),poly([(-.06,.34),(.06,.34),(.10,.60),(-.10,.60)])),'#1a0a08')
    def atk(s): sword(s,-.46,.46,PI/4,1.15,1.30,.27,glow=.6);s.slash(-.1,.1,.86,PI*1.15,PI*1.95,.22,c1='#ff6a4a',c2='#a01a1a',k=.9,back=0);s.star(.44,-.46,.4,'#fff',1.5,.2)
    def jump(s): s.obj(poly([(0,-.86),(.62,-.18),(.27,-.18),(.27,.22),(-.27,.22),(-.27,-.18),(-.62,-.18)]),'white',w=None,prof='chisel',k=1.4,glow=.6);[s.lines(ring(0,.58+i*.04,.50-i*.2,.05,0,TAU,.3),'#9fd8ff',1.2,1.) for i in range(2)]
    def dashi(s): [s.obj(T(poly([(.46,0),(-.10,-.60),(-.42,-.60),(.10,0),(-.42,.60),(-.10,.60)]),x,0,0,.95),'white' if i else ramp('#5fc8ff'),w=None,prof='chisel',k=1.5,glow=.5) for i,x in enumerate((-.36,.22))]
    def guardi(s): s.obj(T(shield(1.30,1.50),0,.02),'silver',w=.11,glow=.5);s.obj(T(shield(1.0,1.2),0,.01),ramp('#3a8aff'),w=.2,dome=.7,sh=.3);s.obj(T(star(4,.40,.28),0,-.02),'silver',w=None,prof='chisel',k=1.5,sh=.4)
    for f in(arena,tower,pack,hero,relic,train,gearic,coin,dust,lockic,atk,jump,dashi,guardi): E(f)
    save('ui-ic',np.vstack([np.hstack(o[:7]),np.hstack(o[7:14])]),90)
def words():
    def back(s):
        for r,k in((.92,.8),(.80,.5)): s.lines(T(ring(0,0,r,.014),0,-.12),'#b06bff',k,1.)
        s.lines(T(gram(5,2,.78,.020),0,-.12),'#c88bff',.7,1.);
        for i in range(5): a=-PI/2+i*TAU/5;s.obj(T(diamond(.12),cos(a)*.86,-.12+sin(a)*.86,a+PI/2),'gold',w=.03,k=1.3,sh=.3);s.obj(T(diamond(.075),cos(a)*.86,-.12+sin(a)*.86,a+PI/2),ramp(['#ff4a3a','#ffb52e','#4dffa0','#4db8ff','#c06bff'][i]),w=None,prof='chisel',k=1.7,glow=1.1,spec=1.5)
    w=CFG['word']
    if w=='logo': letter('w-logo','Ngũ Ấn',1.02,glow=.7,y=.22,extra=back,spark=1,sp=-.02)
    if w=='win': letter('w-win','Chiến Thắng',1.36,glow=.8,y=.50,spark=1)
    if w=='lose': letter('w-lose','Thất Bại',1.36,'silver','#5a78ff',glow=.6,y=.50)
    if w=='ko': letter('w-ko','K.O.',1.7,['#1c0206','#7a0c16','#d82a2a','#ff7a4a','#ffe0a0','#fffdf0'],'#ff3a2a',glow=1.,y=.60)
    if w=='vs': letter('w-vs','VS',1.62,glow=.9,y=.58)
    if w=='go': letter('w-go','Chiến!',1.5,['#1c0206','#7a0c16','#d82a2a','#ff7a4a','#ffe0a0','#fffdf0'],'#ff5a2a',glow=1.,y=.54)
    if w=='r1': letter('w-r1','Hiệp 1',1.4,glow=.6,y=.48)
    if w=='r2': letter('w-r2','Hiệp 2',1.4,glow=.6,y=.48)
    if w=='r3': letter('w-r3','Hiệp 3',1.4,glow=.6,y=.48)
    if w=='time': letter('w-time','Hết Giờ',1.4,'silver','#5a78ff',glow=.6,y=.48)
if __name__=='__main__':
    a=sys.argv[1:]
    J={'frames':(480,640,480),'cback':(480,640,480),'rings':(300,300,300),'buttons':(420,110,110),'panel':(256,256,256),'plate':(460,150,150),'bar':(640,72,72),'badges':(200,200,200),'navs':(240,240,240)}
    WD_={'logo':(1000,520,500),'win':(1240,300,260),'lose':(940,300,260),'ko':(560,320,260),'vs':(360,300,260),'go':(720,300,260),'r1':(700,300,260),'r2':(700,300,260),'r3':(700,300,260),'time':(820,300,260)}
    if a and a[0]=='run':
        k=a[1]
        if k=='frames': [frame(r) for r in(a[2:] or 'C R SR SSR UR'.split())]
        elif k=='cback': cardback()
        elif k in J: globals()[k]()
        else: CFG['word']=k;words()
    else:
        for k in a or [*J,*WD_]: w,h,s=(J.get(k) or WD_[k]);subprocess.run([sys.executable,__file__,'run',k],env={**os.environ,'PW':str(w),'PH':str(h),'PS':str(s)},check=True)
