from wuchang import *
import wuchang as _w
SEX='M';LIGHT=('#ffe8e0','#ff4a3a','#8a6aff');META=dict(c1='#ff4a3a',c2='#c8b080');BODY=dict(uni=1.075,shoulder=1.38,armT=1.24,chestx=1.18,curlR=58,curlL=30)
def build(b,D):
    P,M,I=_w.make(b,D,0);W='@weapon'
    # móc câu hồn: cán ngắn quấn vải, lưỡi móc lớn, xích treo ở chuôi
    P+=grip(.34,.0150,'red','gold',pommel='gem');y0=.34*.45+.004
    P.append(lathe([(.010,-.02),(.030,-.012),(.034,.0),(.028,.014),(.012,.022)],'gold',24,o=(0,y0,0),w=W))
    C=cr([(0,y0,0),(0,y0+.12,-.010),(0,y0+.26,.020),(0,y0+.37,.100),(0,y0+.37,.215),(0,y0+.27,.300),(0,y0+.13,.300),(0,y0+.045,.245)],52);P.append(spike(C,.036,.011,'iron',edge='edge',n=46,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.08,.35,.75,1],[.45,.62,1.0,.80,.0])))
    P.append(spike([C[17],C[17]+A(0,.07,-.045),C[17]+A(0,.15,-.030)],.020,.009,'iron',edge='edge',n=12,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.3,1],[.7,1,0])))
    for i in(9,16,23):P+=gem(C[i]+A(.010,0,0),A(1,0,0),A(0,1,0),.0075,.0105,'gem','gold','rhomb',w=W);P+=gem(C[i]-A(.010,0,0),A(-1,0,0),A(0,1,0),.0075,.0105,'gem','gold','rhomb',w=W)
    ND={'weapon':wnode('R',False)};pr='haR'
    P+=chainon(np.array([[0,-.17,0],[0,-.42,0]]),.046,.0062,.027,'iron',w=W)
    # bốn móc xích lơ lửng quanh người
    for i in range(4):
        W=f'@orb{i}';C=cr([(0,.02,0),(0,-.06,0),(0,-.13,.030),(0,-.14,.090),(0,-.08,.120),(0,-.03,.105)],24);P.append(spike(C,.013,.007,'iron',edge='edge',n=22,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.2,.7,1],[.6,1,.8,0])));P.append(ring3(.017,.0042,'iron',18,w=W,o=(0,.036,0),M=Rm(0,0,90)));P+=chainon(np.array([[0,.05,0],[0,.28,0]]),.036,.0046,.020,'iron',w=W);ND[f'orb{i}']=dict(parent='root',anim='orbit',i=i,n=4,r=.96,y=1.12,sp=-.40,tilt=.18)
    return P,M,ND
