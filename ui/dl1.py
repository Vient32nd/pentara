# biểu tượng tải bản máy tính: màn hình viền vàng, mũi tên vàng rơi vào khay; hai lớp để mũi tên chuyển động
import re
s=open('/home/claude/ui/top5.py').read();i=s.index('L=[cv2.resize');exec(s[:i])
def base():
    s=Ic('#8ab0ff','#ffffff',4)
    ob(s,poly([(-.20,.40),(.20,.40),(.30,.80),(-.30,.80)]),'silver',.08,env=1.);ob(s,rrect(-.52,.72,1.04,.18,.08),'gold',.07,env=1.)
    ob(s,rrect(-.92,-.82,1.84,1.30,.13),'gold',.12,env=1.);ob(s,rrect(-.77,-.67,1.54,1.00,.06),NAV,.12,sh=.35)
    ob(s,poly([(-.50,.04),(-.36,.04),(-.36,.17),(.36,.17),(.36,.04),(.50,.04),(.50,.30),(-.50,.30)]),'silver',.05,env=1.,sh=.3)
    s.star(-.70,-.62,.32,'#fff',1.2,.2);return s
def arrow():
    s=Ic('#ffd070','#ffffff',8);ob(s,poly([(-.15,-.62),(.15,-.62),(.15,-.28),(.38,-.28),(0,.10),(-.38,-.28),(-.15,-.28)]),['#6a2a04','#c0701a','#ffb03a','#ffe08a','#fffbe8','#fff'],.08,env=1.,glow=.7,gc='#ffb03a');return s
L=[cv2.resize(f().rgba(384,384,paint=.22,sharp=.6,sat=1.08,glow=.6),(160,160),interpolation=cv2.INTER_AREA) for f in(base,arrow)]
o=np.hstack(L);cv2.imwrite('/home/claude/game3/art/ui-dl.webp',o,[cv2.IMWRITE_WEBP_QUALITY,92])
a,b=[x.astype(float) for x in L];A=b[...,3:]/255;m=a[...,:3]*(a[...,3:]/255)+np.array([70,30,24.])*(1-a[...,3:]/255);cv2.imwrite('/tmp/dli.png',cv2.resize((b[...,:3]*A+m*(1-A)).astype(np.uint8),(480,480)))
