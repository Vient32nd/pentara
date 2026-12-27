# năm biểu tượng thanh trên sảnh: quà đăng nhập, pass, sự kiện, cấp độ, vip
import os;os.environ.update(PS='440',PW='520',PH='520')
from motif import *
RED=['#2a0410','#7a1230','#d03a5a','#ff8a9c','#ffe0e4','#ffffff'];NAV=['#070b26','#18246a','#3a54b8','#88a4f4','#dfe8ff','#ffffff'];VIO=['#14063a','#3c1c8c','#7c50e0','#bca0ff','#efe6ff','#ffffff'];IVR=['#5a4a30','#a8946a','#e8dcb8','#fff8e6','#ffffff','#ffffff']
def ob(s,f,m,w=.06,**k):s.obj(f,m,w=w,k=k.pop('k',1.35),sh=k.pop('sh',.7),**k)
def gift():
    s=Ic('#ff8aa0','#ffffff',1)
    for m in(1,-1):ob(s,T(curve([(0,-.42),(m*.10,-.86,m*.52,-1.02,m*.62,-.74),(m*.68,-.52,m*.34,-.40,0,-.42)]),0,0),'gold',.10,env=1.);s.obj(curve([(m*.10,-.50),(m*.18,-.72,m*.44,-.86,m*.50,-.70),(m*.52,-.58,m*.30,-.50,m*.10,-.50)]),['#2a1404','#5a2e0a','#8a5414','#c08830','#ffe0a0','#fff'],w=.05,k=1.2,sh=0)
    ob(s,rrect(-.74,-.12,1.48,1.02,.10),NAV,.20);ob(s,rrect(-.88,-.44,1.76,.40,.09),NAV,.13);ob(s,rrect(-.15,-.12,.30,1.02,.02),'gold',.07,env=1.);ob(s,rrect(-.17,-.44,.34,.40,.02),'gold',.07,env=1.);ob(s,T(diamond(.17),0,-.42),ramp('#ff5a7a'),None,prof='chisel',glow=.7,gc='#ff5a7a',k=1.6)
    s.star(-.56,-.30,.34,'#fff',1.2,.2);return s
def passt():
    s=Ic('#ffd070','#ffffff',2)
    def tk(k=1.):
        n=[];h=.56*k;w=.98*k
        return cut(cut(rrect(-w,-h,2*w,2*h,.10),circ(-w,0,.17)),circ(w,0,.17))
    ob(s,T(tk(),.10,-.24,-.42),VIO,.12);ob(s,T(tk(),-.02,.10,-.20),'gold',.10,env=1.);ob(s,T(tk(.84),-.02,.10,-.20),NAV,.08,sh=.3)
    ob(s,T(star(5,.36,.46),-.02,.10,-.20),'gold',None,prof='chisel',glow=.5,gc='#ffd070',k=1.6)
    for m in(1,-1):
        for y in(-.24,0,.24):ob(s,T(T(diamond(.055),m*.60,y),-.02,.10,-.20),'gold',.02,sh=0)
    s.star(.62,-.44,.36,'#fff',1.2,.2);return s
def event():
    s=Ic('#8ab0ff','#ffffff',3);ob(s,rrect(-.82,-.62,1.64,1.50,.14),'gold',.12,env=1.);ob(s,rrect(-.70,-.24,1.40,1.00,.06),IVR,.06,sh=.2);ob(s,rrect(-.70,-.52,1.40,.32,.05),NAV,.08,sh=.2)
    for m in(1,-1):ob(s,rrect(m*.42-.075,-.86,.15,.44,.07),'silver',.06,env=1.)
    ob(s,T(star(5,.42,.46),0,.27),['#6a2a04','#c0701a','#ffb03a','#ffe08a','#fffbe8','#fff'],None,prof='chisel',glow=.5,gc='#ffb03a',k=1.6);s.star(-.60,-.50,.30,'#fff',1.1,.2);return s
def level():
    s=Ic('#7ae0ff','#ffffff',4);H=lambda k:smooth([(0,-.98*k),(.80*k,-.62*k),(.78*k,.20*k),(.46*k,.68*k),(0,.98*k),(-.46*k,.68*k),(-.78*k,.20*k),(-.80*k,-.62*k)])
    H=lambda k:poly([(0,-.98*k),(.80*k,-.60*k),(.80*k,.24*k),(0,.98*k),(-.80*k,.24*k),(-.80*k,-.60*k)])
    ob(s,H(1.),'gold',.12,env=1.);ob(s,H(.80),NAV,.14,sh=.4)
    for i,(y,m) in enumerate(((.34,'silver'),(.04,'silver'),(-.28,'gold'))):ob(s,poly([(0,y-.34),(.44,y+.02),(.44,y+.20),(0,y-.14),(-.44,y+.20),(-.44,y+.02)]),m,.07,env=1.,glow=.3,gc='#8ae4ff')
    s.star(-.52,-.62,.32,'#fff',1.1,.2);return s
def vip():
    s=Ic('#d0a0ff','#ffffff',5);ob(s,curve([(-.98,-.42),(-.72,-.20,-.52,-.10,-.40,-.06),(-.24,-.30,-.10,-.62,0,-.92),(.10,-.62,.24,-.30,.40,-.06),(.52,-.10,.72,-.20,.98,-.42),(.88,.0,.80,.34,.72,.62),(.30,.76,-.30,.76,-.72,.62),(-.80,.34,-.88,.0,-.98,-.42)]),'gold',.18,env=1.)
    ob(s,curve([(-.74,.50),(-.30,.66,.30,.66,.74,.50),(.72,.62,.70,.74,.68,.84),(.28,.98,-.28,.98,-.68,.84),(-.70,.74,-.72,.62,-.74,.50)]),VIO,.09,sh=.3)
    for x,y,r in((0,-.96,.115),(-.98,-.48,.10),(.98,-.48,.10)):s.obj(circ(x,y,r),ramp('#b06aff'),w=.08,k=1.4,glow=.6,gc='#b06aff',sh=.5)
    ob(s,T(diamond(.26),0,.14),ramp('#b06aff'),None,prof='chisel',glow=.8,gc='#b06aff',k=1.7);[ob(s,T(diamond(.13),m*.46,.28),ramp('#7ae0ff'),None,prof='chisel',glow=.6,gc='#7ae0ff',k=1.6,sh=.3) for m in(1,-1)];s.star(-.30,-.16,.34,'#fff',1.2,.2);return s
def curve(P):
    def f(c):
        c.move_to(*P[0])
        for q in P[1:]:c.curve_to(*q) if len(q)==6 else c.line_to(*q)
        c.close_path();c.fill()
    return f
L=[cv2.resize(f().rgba(384,384,paint=.22,sharp=.6,sat=1.08,glow=.6),(128,128),interpolation=cv2.INTER_AREA) for f in(gift,passt,event,level,vip)]
o=np.hstack(L);cv2.imwrite('/home/claude/game3/art/ui-top.webp',o,[cv2.IMWRITE_WEBP_QUALITY,92]);b=o.astype(float);a=b[...,3:]/255;cv2.imwrite('/tmp/top5.png',(b[...,:3]*a+np.array([70,30,24.])*(1-a)).astype(np.uint8));print(o.shape)
