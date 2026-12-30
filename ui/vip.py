import os;os.environ.update(PS='440',PW='800',PH='600')
from motif import *
import subprocess
def text(t,sz,x=0,y=0,font='Inter ExtraBold',sx=.92,sl=-.10):
    def f(c):
        c.save();c.translate(x,y);c.transform(cairo.Matrix(sx,0,sl,1,0,0));c.select_font_face(font,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(sz);e=c.text_extents(t);c.move_to(-e[2]/2-e[0],-e[3]/2-e[1]);c.text_path(t);c.fill();c.restore()
    return f
def feather(B,C,P,w,n=60,pk=.58):
    t=np.linspace(0,1,n)[:,None];B,C,P=map(lambda q:np.array(q,float),(B,C,P));Q=(1-t)**2*B+2*t*(1-t)*C+t*t*P;D=np.gradient(Q,axis=0);D/=np.linalg.norm(D,axis=1)[:,None];N=np.c_[-D[:,1],D[:,0]];t=t[:,0]
    pr=np.interp(t,[0,.12,pk,.86,1],[.55,.72,1,.62,.0]);pr=cv2.GaussianBlur(pr[None].astype(np.float32),(0,0),3)[0]*(1-t**14);up=Q-N*(pr*w*.62)[:,None];lo=Q+N*(pr*w*1.0)[:,None];return poly([tuple(q) for q in up]+[tuple(q) for q in lo[::-1]]),Q
mir=lambda f:T(f,0,0,0,1,-1,1)
def curve(P):
    def f(c):
        c.move_to(*P[0])
        for q in P[1:]:c.curve_to(*q) if len(q)==6 else c.line_to(*q)
        c.close_path();c.fill()
    return f
def shieldp(k,dy=0):
    R=[(0,-.415),(.10,-.36,.20,-.335,.30,-.345),(.37,-.352,.41,-.375,.455,-.415),(.475,-.20,.475,.02,.425,.23),(.37,.45,.20,.62,0,.735)];L=[(-.20,.62,-.37,.45,-.425,.23),(-.475,.02,-.475,-.20,-.455,-.415),(-.41,-.375,-.37,-.352,-.30,-.345),(-.20,-.335,-.10,-.36,0,-.415)]
    return T(curve(R+L),0,.10*(1-k)+dy,0,k)
TI=[dict(w=['#22283e','#5c6a92','#a9b7d8','#dfe7f8','#ffffff','#ffffff'],cv=['#0a0e1c','#28324e','#5c6c94','#a4b2d2','#e4ebfa','#ffffff'],rim='silver',r2=['#1a2236','#4a5a80','#8ea0c8','#ccd8f0','#ffffff','#ffffff'],f='#5a78b8',ol='#7f9be0',nm=['#3a4668','#8896ba','#d2dcf2','#ffffff','#ffffff','#ffffff'],cr='silver',g='#9fd8ff'),
 dict(w=['#4a2004','#b06a14','#f0b440','#ffdc84','#fff4c8','#ffffff'],cv=['#050304','#1c1210','#4a3428','#8a6a50','#d8b48c','#fff4e0'],rim=['#0c0808','#33241c','#7a5c42','#c8a078','#fce4c0','#ffffff'],r2='gold',f='#c0501a',ol='#ff9a1a',nm=['#5a2a04','#c07a18','#ffc850','#ffe8a0','#fffbe8','#ffffff'],cr='gold',g='#7ae8ff'),
 dict(w=['#0c1e52','#2e62c0','#7ab0f8','#bfe0ff','#f4fbff','#ffffff'],cv='steel',rim='silver',r2='gold',f='#1f6bff',ol='#1f8bff',nm=['#5a2a04','#c07a18','#ffc850','#ffe8a0','#fffbe8','#ffffff'],cr='gold',g='#5ad8ff'),
 dict(w=['#2c1466','#7a4ad0','#b896f8','#e2d2ff','#fcf8ff','#ffffff'],cv=['#0e0c20','#38345e','#7c78b0','#c0bce6','#f2f0ff','#ffffff'],rim='silver',r2='gold',f='#6a24ff',ol='#a23cff',nm=['#5a2a04','#c07a18','#ffc850','#ffe8a0','#fffbe8','#ffffff'],cr='gold',g='#7ae8ff'),
 dict(w=['#04382c', '#0f8a68', '#4ad8a8', '#a8ffdc', '#f0fff8', '#ffffff'],cv='gold',rim='silver',r2='gold',f='#00a070',ol='#18e0a0',nm=['#5a2a04','#c07a18','#ffc850','#ffe8a0','#fffbe8','#ffffff'],cr='gold',g='#d0fff0'),
 dict(w=['#4a0410', '#b01830', '#f05a68', '#ffb0b0', '#fff0ec', '#ffffff'],cv='gold',rim=['#0c0808', '#33241c', '#7a5c42', '#c8a078', '#fce4c0', '#ffffff'],r2='gold',f='#d01030',ol='#ff2a48',nm=['#5a2a04','#c07a18','#ffc850','#ffe8a0','#fffbe8','#ffffff'],cr='gold',g='#ffe0a0'),
 dict(w=['#4a0838', '#b8288c', '#f878cc', '#ffc8ec', '#fff4fc', '#ffffff'],cv='silver',rim='silver',r2='gold',f='#d01a90',ol='#ff50c0',nm=['#5a2a04','#c07a18','#ffc850','#ffe8a0','#fffbe8','#ffffff'],cr='gold',g='#c0f0ff'),
 dict(w=['#062c48', '#1a90b8', '#60e0f0', '#c0fcff', '#f6ffff', '#ffffff'],cv=['#1c1440', '#4a3aa0', '#8a7af0', '#c8c0ff', '#f4f0ff', '#ffffff'],rim='silver',r2='gold',f='#1040c0',ol='#40f0ff',nm=['#5a2a04','#c07a18','#ffc850','#ffe8a0','#fffbe8','#ffffff'],cr='gold',g='#ffc0f8'),
 dict(w=['#08060c', '#241c30', '#54466c', '#a08cc0', '#f0dcb0', '#ffffff'],cv='gold',rim='gold',r2='gold',f='#7a1010',ol='#ffb030',nm=['#5a2a04','#c07a18','#ffc850','#ffe8a0','#fffbe8','#ffffff'],cr='gold',g='#ff5040'),
 dict(w=['#6a3a04', '#e09a20', '#ffe070', '#fff6c0', '#ffffff', '#ffffff'],cv=['#5a0a20', '#b82040', '#ff6a70', '#ffc0b0', '#fff4ec', '#ffffff'],rim='gold',r2='gold',f='#5a10c0',ol='#ffe060',nm=['#5a2a04','#c07a18','#ffc850','#ffe8a0','#fffbe8','#ffffff'],cr='gold',g='#ff70e0')]
def badge(i):
    q=TI[i//2];hi=i%2;s=Ic(q['ol'],'#ffffff',i+1);K=1.0 if hi else .93
    F=[((.34,-.02),(1.12,-.06),(1.55*K,-.86*K),.185),((.34,.08),(1.12,.12),(1.53*K,-.20),.165),((.32,.18),(.98,.27),(1.36*K,.12),.145),((.30,.28),(.80,.42),(1.12*K,.37),.125)]+([((.26,.38),(.62,.56),(.88,.58),.105)] if hi else [])
    W=[feather(*f) for f in F];V=[feather((.36,-.12),(.80,-.13),(1.10,-.40),.105),feather((.36,.02),(.80,.05),(1.06,-.10),.105),feather((.34,.16),(.70,.22),(.92,.14),.095)]
    ck=1.16 if hi else 1.06;cy=-.425
    CP=lambda *p:(lambda c:None)
    def Cx(f):return T(f,0,cy,0,ck)
    bandp=curve([(-.285,-.02),(-.15,.045,.15,.045,.285,-.02),(.305,-.135),(.16,-.07,-.16,-.07,-.305,-.135)])
    body=curve([(-.29,-.10),(-.40,-.26,-.36,-.42,-.22,-.44),(-.13,-.45,-.07,-.42,0,-.375),(.07,-.42,.13,-.45,.22,-.44),(.36,-.42,.40,-.26,.29,-.10),(.15,-.04,-.15,-.04,-.29,-.10)])
    top=U(circ(0,-.455,.062)) if not hi else U(circ(0,-.44,.055),T(star(4,.135,.40),0,-.585))
    sil=mk(U(*[f for f,_ in W],*[mir(f) for f,_ in W],shieldp(1.07),Cx(U(bandp,body,top))));O=np.clip((blur(sil,.030)-.10)*7,0,1)
    s.im+=s.c1*((blur(sil,.10)*.30+blur(sil,.22)*.14))[...,None]*(1-O)[...,None];s.flat(O,q['ol'],1.05,1.)
    s.im*=(1-.45*np.clip(blur(sil,.012)*6-5,0,1))[...,None]
    for m in(lambda f:f,mir):
        for j in range(len(W)-1,-1,-1):
            f,Q=W[j];M=mk(m(f));dx=np.abs(X);s.obj(m(f),q['w'],w=.055,k=1.22,sh=.7,so=(.0,.05),env=.35,spec=.5,rim=.5,nzk=.03,ol=.35)
            # bóng chuyển: gốc lông đậm, ngọn sáng, và gân lông
            g=np.clip((dx-.45)/(1.15),0,1);s.im*=(1-(.26*(1-g))*M)[...,None]
            sg=lambda a,b,o:line([tuple(Q[int(a*59)]+A_(o)),tuple(Q[int((a+b)/2*59)]+A_(o)),tuple(Q[int(b*59)]+A_(o))],.010)
            A_=lambda o:np.array([0,o]);s.im*=(1-.30*mk(m(U(sg(.30,.90,.02),sg(.42,.80,.075)))))[...,None];s.lines(m(line([tuple(Q[int(t*59)]-np.array([0,F[j][3]*.36])) for t in(.35,.55,.72,.86)],.012)),'#ffffff',.9,.3)
        for j in(2,1,0):s.obj(m(V[j][0]),q['cv'],w=.075,prof='round',k=1.25,sh=.9,so=(.0,.05),env=.9,spec=1.,rim=.6,nzk=.04,ol=.5)
    # khiên: viền dày, nẹp trong, lòng có ánh sáng từ dưới
    s.obj(shieldp(1.07),q['rim'],w=.085,k=1.25,sh=.9,so=(.0,.05),env=.9,spec=1.2,nzk=.03);s.obj(shieldp(.905,.0),q['r2'],w=.030,k=1.4,sh=.6,env=.9,spec=1.2,nzk=.03)
    M=mk(shieldp(.835,.0));fc=hx(q['f']);d=np.exp(-((X/.42)**2+((Y-.42)/.46)**2));fld=fc*.10+0*X[...,None]+(fc*.95)[None,None]*(d*.95+.10)[...,None]+(fc*.5+.5*fc.max())[None,None]*(np.exp(-((X/.26)**2+((Y-.60)/.20)**2))*.55)[...,None]
    edge=np.clip(1-blur(M,.05)*1.0,0,1)*M;fld=fld*(1-.75*np.clip(edge*1.6,0,1))[...,None];s.im=s.im*(1-M)[...,None]+fld*M[...,None];s.al=np.maximum(s.al,M)
    s.im+=(fc*.4+.12)*(mk(curve([(-.36,-.27),(-.2,-.29,.2,-.29,.36,-.27),(.37,-.06),(.12,-.02,-.12,.02,-.38,.16)]))*M*.18)[...,None]
    n=str(i+1);tx=text(n,.80 if i<9 else .60,0,.14,sx=.92 if i<9 else .84);tm=mk(tx);s.im*=(1-.85*np.clip(blur(tm,.028)*3.2,0,1)*M)[...,None];s.obj(tx,q['nm'],w=None,prof='chisel',k=1.5,sh=.8,so=(.02,.035),env=.9,spec=1.1,nzk=.03,ol=.5,rim=.5)
    g=ss(-.16,.50,Y);s.im*=(1-.32*g*tm)[...,None];s.im+=hx('#fff6d8')*(tm*np.exp(-((Y+.02-.25*X)/.06)**2)*.6)[...,None]
    # vương miện
    s.obj(Cx(body),ramp(q['f']),w=.12,k=.95,sh=.7,dome=.5,nzk=.03);rb=lambda P,w0:line(P,w0)
    for m in(lambda f:f,mir):
        s.obj(Cx(m(rb([(.265,-.09),(.335,-.24),(.285,-.37),(.17,-.415),(.03,-.405)],.062))),q['cr'],w=.03,k=1.4,sh=.6,env=.9,spec=1.2,nzk=.03);s.obj(Cx(m(rb([(.135,-.07),(.185,-.22),(.14,-.35),(.015,-.41)],.046))),q['cr'],w=.022,k=1.4,sh=.5,env=.9,spec=1.2,nzk=.03)
        for x,y in((.335,-.285),(.215,-.425)):s.obj(Cx(m(circ(x,y,.034))),'white',w=.03,k=1.3,sh=.4)
    s.obj(Cx(bandp),q['cr'],w=.045,k=1.35,sh=.7,env=1.,spec=1.3,nzk=.03);[s.obj(Cx(T(diamond(.034),x,y)),ramp(q['f']),w=None,prof='chisel',k=1.6,glow=.5,gc=q['f']) for x,y in((-.19,-.055),(.19,-.055))]
    if hi:s.obj(Cx(circ(0,-.43,.062)),q['cr'],w=.04,k=1.35,sh=.5,env=1.);s.obj(Cx(T(star(4,.135,.40),0,-.585)),ramp(q['g'],'#0a2a50'),w=None,prof='chisel',k=1.6,glow=.9,gc=q['g'],sh=.4)
    else:s.obj(Cx(circ(0,-.455,.062)),q['cr'],w=.05,k=1.35,sh=.5,env=1.)
    s.obj(Cx(T(poly([(0,-.185),(.112,0),(0,.185),(-.112,0)]),0,-.20)),q['cr'],w=.03,k=1.4,sh=.8,env=1.,nzk=.03);G=ramp(q['g'],'#06243e')
    s.obj(Cx(T(poly([(0,-.135),(.078,0),(0,.135),(-.078,0)]),0,-.20)),G,w=None,prof='chisel',k=1.7,glow=.7,gc=q['g'],spec=1.6,nzk=.02);s.star(-.02,cy-.24*ck,.20,'#ffffff',1.5,.2)
    if hi:s.obj(T(poly([(0,-.115),(.075,0),(0,.13),(-.075,0)]),0,.735),q['r2'],w=.03,k=1.4,sh=.7,env=1.);s.obj(T(poly([(0,-.075),(.046,0),(0,.085),(-.046,0)]),0,.735),G,w=None,prof='chisel',k=1.7,glow=.8,gc=q['g'],nzk=.02)
    s.star(1.44*K,-.70*K,.24,'#ffffff',1.2,.2);s.star(-.36,-.31,.22,'#ffffff',1.2,.2)
    return s.rgba(420,315,paint=.22,sharp=.6,sat=1.10,glow=.9)[:280]
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p:L=p.map(badge,range(20))
    S_=[cv2.resize(x,(264,176),interpolation=cv2.INTER_AREA) for x in L];g=np.vstack([np.hstack(S_[r*5:r*5+5]) for r in range(4)])
    cv2.imwrite('/home/claude/game3/art/ui-vip.webp',g,[cv2.IMWRITE_WEBP_QUALITY,90]);b=g.astype(float);a=b[...,3:]/255;cv2.imwrite('/tmp/vip.png',(b[...,:3]*a+np.array([50,24,24.])*(1-a)).astype(np.uint8))
