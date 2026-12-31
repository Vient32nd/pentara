"""q31.py: Everard hải đăng, Winifred sách nổi, Noelle quả cầu tuyết, Desmond domino, Rainer gọi mưa"""
from softhair import *
from q24 import loop_
from q27 import lat,star5
from q28 import pane_
import q30 as _p
from q30 import box_,rotz_
import q12 as _q, common as _c
TAU=2*math.pi
RX=lambda:rotx(math.pi/2)
def light_(W,o,s=1.):
    """hải đăng nhỏ: thân kẻ sọc, ban công, lồng đèn, mái"""
    o=np.asarray(o,float);T=lambda y:o+A(0,y*s,0);P=[]
    for i in range(5):r0,r1=.034-.0032*i,.034-.0032*(i+1);y=-.09+.026*i;P.append(lat(W,o,[(0,y),(r0,y),(r1,y+.026),(0,y+.026)],('lhw','lhr')[i%2],s,26))
    P+=[lat(W,o,[(0,.040),(.030,.040),(.030,.048),(0,.048)],'gold',s,26),ball(T(.068),.016*s,'glow',W,14),lat(W,o,[(.026,.090),(.026,.094),(.010,.112),(.003,.128),(0,.130)],'lhr',s,24),ring3(.028*s,.0018*s,'gold',26,w=W,o=T(.060),M=RX()),lat(W,o,[(0,-.102),(.044,-.102),(.042,-.090),(0,-.090)],'gold',s,28)]
    for i in range(6):a=i/6*TAU;p=A(math.sin(a)*.0225*s,0,math.cos(a)*.0225*s);P.append(tube(np.array([T(.048)+p,T(.092)+p]),.0022*s,'gold',raw_=True,k=5,w=W))
    return P
def wheel_(W,o,s=1.):
    o=np.asarray(o,float);P=[ring3(.046*s,.0065*s,'wood_',34,w=W,o=o),ring3(.046*s,.003*s,'gold',34,w=W,o=o+A(0,0,.006*s)),ball(o,.014*s,'gold',W,14)]
    for i in range(8):
        a=i/8*TAU;d=A(math.cos(a),math.sin(a),0)*s;P+=[tube(np.array([o+d*.010,o+d*.066]),.0038*s,'wood_',raw_=True,k=7,w=W),ball(o+d*.068,.0065*s,'gold',W,9)]
    return P
def f_everard(c):
    suit(c,'shirt','storm',lin='lining',y1=-.02,vest='vest',fl=.56);pads(c,1.02,3,'brass_',(),'gold',tilt=12);blt(c,'gold',h=.056);limbs(c,'brass_','leather',claw=0,heel=.026,thigh=True,glove='glove',ks=.016);cp(c,'storm','lining',y1=.10,flare=.50);col(c,'storm','lining',.13,44,.08)
    for k in(1,-1):
        for i in range(4):q=c.T(np.array([k*(18+2*i)]),np.array([c.Lv['chest']+.07-.062*i]),.062)[0];c.P.append(ball(q,.0115,'gold','body',12))
    # dây thừng vắt chéo ngực, phù hiệu bánh lái
    t=np.linspace(0,1,60);C=np.array([c.T(np.array([-52+100*u]),np.array([c.Lv['sh']-.02-.30*u]),.070)[0] for u in t])
    for ph in(0,2.1,4.2):c.P.append(tube(C+np.stack([0*t,np.sin(t*70+ph)*.006,np.cos(t*70+ph)*.006],1),.0056,'rope_',raw_=True,k=6,w='chest'))
    c.P+=wheel_('chest',c.T(np.array([-2.]),np.array([c.Lv['sh']-.17]),.082)[0],.62)
    sM(c,('#0c1c2c','#3a6484','#e8f4ff'),L=.34,part=-1,ye=.050,seed=601,wave=.034,up=.55,back=-.75)
    W='@weapon';o=pole(c,1.46,.0135,'wood_',True);c.P+=light_(W,o+A(0,.12,0),1.35)+[ring3(.020,.006,'gold',22,w=W,o=o+A(0,y,0),M=RX()) for y in(-.05,-.40,-.80)]
    a=np.linspace(0,TAU*5,90);c.P.append(tube(np.stack([o[0]+np.sin(a)*.018,o[1]-.12-a*.0045,np.cos(a)*.018],1),.0045,'rope_',raw_=True,k=6,w=W))
    for k in(1,-1):c.P+=[tube(cr([o+A(k*.015,-.06,0),o+A(k*.085,-.02,0),o+A(k*.095,.05,0)],12),.007,'gold',raw_=True,k=7,w=W),ball(o+A(k*.095,.060,0),.011,'gem',W,10)]
    wpn(c,'R',True);orbs(c,6,lambda W,i:light_(W,(0,-.01,0),.95) if i%2==0 else wheel_(W,(0,0,0),1.05),r=.94,y=1.15,sp_=.34,tilt=.22)
mk('everard','M',('#fff4d8','#40a0d8','#ffd070'),'#ffdc80','#a0e0ff',dict(eyeh=.72,browang=.18,browth=1.2,tilt=.010),dict(iris='#50b8e8',iris2='#fff8e0',brow='#1c3448',lips='#946458',shad=.34,contour=.86,emit=2.1),'#e4c4b0',dict(main='#203a58',mainm=.6,mainr=.35,gold='#e8bc60',goldr=.14,suit='#0c121a',cloth='#16283c',lining='#d8a840',gem='#ffd060',gemk=2.8,glow='#fff4c0',boot='#1a1512',glove='#2c2018',leather='#2c2018',brass_=dict(c='#c89848',metal=1.,rough=.24,coat=.5),lhw=dict(c='#fff8ec',rough=.4,coat=.6),lhr=dict(c='#c8302c',rough=.3,coat=.8),wood_=dict(c='#6a4020',rough=.4,coat=.6),rope_=SM('#d8b880',.8,sheen=.4),shirt=SM('#f0ece0',.6,sheen=.5)),[('storm',('#24486c','#142c48','#081422'),'#7ac8f0','dia',dict(n=(7,10),k=.32,sheen=.7)),('vest',('#d8b060','#7a5418'),'#fff4c8','dia',dict(n=(12,18),k=.35))],f_everard,hh=1.94,uni=1.08,shoulder=1.24,armT=1.12,curlR=70,curlL=42)
def bookp_(W,o,s=1.,cas=True):
    """sách mở đứng, lâu đài giấy bật lên"""
    o=np.asarray(o,float);P=[]
    for k in(1,-1):M=rotz_(k*.22);P+=[box_(W,o+A(k*.050*s,-.004*s,0),.100*s,.008*s,.130*s,'cover_',M),box_(W,o+A(k*.047*s,.005*s,0),.090*s,.014*s,.118*s,'paper_',M)]
    P.append(tube(np.array([o+A(0,-.014*s,-.066*s),o+A(0,-.014*s,.066*s)]),.007*s,'gold',raw_=True,k=8,w=W))
    if cas:
        for x,z,h,w,m in((0,-.012,.115,.036,'papb'),(-.040,.012,.075,.026,'papr'),(.040,.012,.080,.026,'papr'),(-.018,.030,.050,.022,'paper_'),(.020,.032,.046,.022,'paper_')):
            q=o+A(x*s,.010*s+h*s/2,z*s);P+=[box_(W,q,w*s,h*s,w*s,m),lat(W,q+A(0,h*s/2,0),[(w*.85,0),(0,w*1.7)],'gold' if h>.07 else 'papb',s,4),ball(q+A(0,h*.18*s,w*.5*s),.0045*s,'glow',W,8)]
    return P
def f_winifred(c):
    dress(c,'plumv','paper_',top=.036);sk2(c,'page_','lining',y1=.0,ys=.08,fl=.70,fw=14,fm='plumv');blt(c,'gold');limbs(c,'gold','leather',claw=0,heel=.044,knee=False,thigh=False,ks=.010,glove='glove');slv(c,'page_','lining',t0=.02,L=.26,D=.38)
    h=sF(c,('#2c0c1c','#a03a58','#ffc8b8'),L=.70,part=1,ye=.050,seed=611,wave=.056,wf=2.0)
    # vương miện là lâu đài giấy dựng nổi
    for i in range(7):
        x=(i-3)*15;p,d=h.scalp(x,48-5*(abs(x)/48)**2,.034);H_=(.034,.050,.044,.082,.044,.050,.034)[i];M=align(d,A(0,1,0)) if False else np.eye(3);w=.024 if i!=3 else .030
        c.P+=[box_('head',p+A(0,H_/2,0),w,H_,w*.55,('papr','papb','paper_')[i%3]),lat('head',p+A(0,H_,0),[(w*.66,0),(0,w*1.4)],'gold',1.,4),ball(p+A(0,H_*.62,w*.30),.0042,'glow','head',8)]
    # trang giấy xòe ở vai
    for k in(1,-1):
        q=c.T(np.array([k*82.]),np.array([c.Lv['sh']+.0]),.03)[0]
        for i in range(5):a=k*(.25+.30*i);u=A(math.sin(a),math.cos(a),0);n=A(-u[1],u[0],0);c.P.append(pane_('chest',q+A(0,0,-.018+.008*i),[(n*.010)[:2],(u*.125+n*.036)[:2],(u*.150)[:2],(u*.125-n*.036)[:2],(-n*.010)[:2]],('paper_','papr','papb')[i%3],.003))
    W='@weapon';o=pole(c,1.36,.0115,'gold');c.P+=bookp_(W,o+A(0,.045,0),1.15)+[ring3(.016,.005,'gem',20,w=W,o=o+A(0,y,0),M=RX()) for y in(-.05,-.30)]
    for k in(1,-1):X=np.linspace(0,1,16);c.P.append(sp(np.stack([o[0]+k*(.03+.05*X+.012*np.sin(X*8)),o[1]+.02-.22*X,0*X],1),.010,.002,'papr',W,n=20))
    wpn(c,'R',True);orbs(c,6,lambda W,i:bookp_(W,(0,-.03,0),.78,i%2==0),r=.92,y=1.2,sp_=.42,tilt=.28)
mk('winifred','F',('#fff4e8','#e0608a','#60b0d8'),'#ff90a8','#fff0c8',dict(eyeh=.92,browang=.08,tilt=.010,smile=.22),dict(iris='#d86088',iris2='#fff0d8',brow='#5a2034',lips='#c04860',shad=.42,shadow='#a04070',blush=.22,contour=.48,emit=1.8),'#f8d8c8',dict(main='#a86a80',mainm=.5,mainr=.3,gold='#f0c878',goldr=.15,suit='#180c14',cloth='#6a2040',lining='#c8ecf0',gem='#40b8d0',gemk=2.4,glow='#fff0b0',boot='#4a2434',glove='#4a2434',leather='#4a2434',plumv=SM('#8a2c50',.34,sheen=1.),cover_=dict(c='#6a1c38',rough=.4,coat=.6),paper_=dict(c='#fff6e4',rough=.8,emit=.10,ec='#fff0d0'),papr=dict(c='#f08a90',rough=.8,emit=.10,ec='#ff8080'),papb=dict(c='#6ac0d8',rough=.8,emit=.10,ec='#40a0d0')),[('page_',('#fff8ea','#f4e0d0','#e08a9c','#6a2040'),'#c08a50','dia',dict(n=(8,12),k=.26,sheen=.6))],f_winifred,hh=1.73,uni=.99)
def flake_(W,o,s,m='icem',M=None):
    M=np.eye(3) if M is None else M;o=np.asarray(o,float);P=[ball(o,.008*s,'glow',W,10)]
    for i in range(6):
        a=i/6*TAU;R=M@rotz_(a);T=lambda x,y:o+R@A(x*s,y*s,0);P.append(tube(np.array([T(0,0),T(0,.062)]),.0038*s,m,raw_=True,k=6,w=W))
        for y,l in((.026,.018),(.044,.013)):P+=[tube(np.array([T(0,y),T(k*l,y+l*.8)]),.0028*s,m,raw_=True,k=5,w=W) for k in(1,-1)]
    return P
def globe_(W,o,s=1.):
    o=np.asarray(o,float);P=[ring3(.060*s,.0022*s,'icem',40,w=W,o=o,M=roty(a_)) for a_ in(0,math.pi/3,2*math.pi/3)]+[ball(o+A(-.030*s,.034*s,.036*s),.006*s,'snow_',W,8),lat(W,o,[(0,-.082),(.050,-.082),(.054,-.072),(.046,-.060),(.040,-.046),(0,-.046)],'gold',s,28),lat(W,o,[(.0,-.044),(.036,-.044),(.026,-.030),(0,-.026)],'snow_',s,22),ring3(.045*s,.004*s,'gem',28,w=W,o=o+A(0,-.064*s,0),M=RX())]
    for y,r in((-.036,.034),(-.014,.026),(.008,.017)):P.append(lat(W,o,[(r,y),(0,y+.030)],'pine_',s,12))
    return P+[ball(o+A(0,.034*s,0),.004*s,'glow',W,8)]+[ball(o+A(.040*math.sin(i*2.4)*s,(-.03+.012*i)*s,.036*math.cos(i*2.4)*s),.0030*s,'snow_',W,6) for i in range(7)]
def f_noelle(c):
    dress(c,'berry','snow_',top=.034);sk2(c,'frost','lining',y1=.10,ys=.18,fl=.74,fw=14,fm='berry');blt(c,'gold',h=.044);limbs(c,'gold','berry',claw=0,heel=.036,thigh=False,glove='glove',ks=.010);slv(c,'frost','lining',t0=.02,L=.20,D=.34)
    # cổ lông trắng
    for i in range(26):a=i/26*360-180;q=c.T(np.array([a]),np.array([c.Lv['sh']+.030-.030*math.cos(a*D2)]),.030)[0];c.P.append(ball(q,.030+.004*math.sin(i*2.7),'snow_','chest',12))
    h=sF(c,('#7a90b8','#d8e8ff','#ffffff'),L=.26,part=-1,ye=.052,seed=621,wave=.040,wf=1.9)
    for az,e,s in((58,44,.62),(74,30,.46),(48,30,.36)):p,d=h.scalp(az,e,.036);c.P+=flake_('head',p,s,'icem',align(d,A(0,1,0)))
    X=np.linspace(-80,80,40);c.P.append(tube(np.array([h.scalp(x,48-5*(abs(x)/80)**2,.034)[0] for x in X]),.0070,'berry',raw_=True,k=7,flat=.5,w='head'))
    W='@weapon';o=pole(c,1.34,.0115,'gold');c.P+=globe_(W,o+A(0,.105,0),1.45)+[ring3(.017,.005,'gold',22,w=W,o=o+A(0,y,0),M=RX()) for y in(-.06,-.34,-.62)]
    for k in(1,-1):c.P+=[tube(cr([o+A(k*.012,-.06,0),o+A(k*.07,-.03,0),o+A(k*.075,.02,0),o+A(k*.045,.025,0)],18),.0055,'gold',raw_=True,k=7,w=W)]
    wpn(c,'R',True);orbs(c,7,lambda W,i:globe_(W,(0,.01,0),.92) if i%2==0 else flake_(W,(0,0,0),1.1),r=.90,y=1.2,sp_=.44,tilt=.30)
mk('noelle','F',('#f4fbff','#ff6080','#70c0ff'),'#c8ecff','#ff90a0',dict(eyeh=.98,browang=.05,tilt=.008,smile=.20),dict(iris='#70b8f8',iris2='#ffffff',brow='#8098c0',lips='#d85870',shad=.30,shadow='#8090e0',blush=.32,contour=.40,emit=1.7),'#ffe6dc',dict(main='#b83048',mainm=.3,mainr=.35,gold='#f0d090',goldr=.14,suit='#1c1420',cloth='#8a1c34',lining='#e8f6ff',gem='#e83858',gemk=2.4,glow='#ffffff',boot='#8a1c34',glove='#fff6f4',leather='#8a1c34',berry=SM('#a82040',.36,sheen=1.),snow_=SM('#fdfeff',.85,sheen=1.),icem=dict(c='#c8f0ff',metal=.3,rough=.08,coat=1.,emit=.7,ec='#60c0ff'),glas_=dict(c='#bfe8ff',metal=.0,rough=.02,coat=1.,emit=.25,ec='#60b0ff',alpha=.30),pine_=dict(c='#1c7a50',rough=.6,emit=.15,ec='#20a060')),[('frost',('#ffffff','#e0f2ff','#a8d0f4','#6a1c38'),'#e83858','dia',dict(n=(8,12),k=.20,sheen=1.))],f_noelle,hh=1.67,uni=.96)
PIP={1:[(0,0)],2:[(-1,1),(1,-1)],3:[(-1,1),(0,0),(1,-1)],4:[(-1,1),(1,1),(-1,-1),(1,-1)],5:[(-1,1),(1,1),(0,0),(-1,-1),(1,-1)],6:[(-1,1),(1,1),(-1,0),(1,0),(-1,-1),(1,-1)]}
def tile_(W,o,s,a=5,b=3,m='ivory',d='ebon',M=None):
    M=np.eye(3) if M is None else M;o=np.asarray(o,float);P=[box_(W,o,.066*s,.132*s,.018*s,m,M),box_(W,o,.071*s,.137*s,.010*s,'gold',M)]
    for f in(1,-1):
        P.append(box_(W,o+M@A(0,0,f*.0095*s),.050*s,.0035*s,.002*s,'gold',M))
        for n,y in((a,.033),(b,-.033)):
            for x,z in PIP[n]:P.append(ball(o+M@A(x*.018*s,(y+z*.018)*s,f*.0085*s),.0066*s,d,W,9))
    return P
def f_desmond(c):
    suit(c,'shirt','ebonc','lining',y1=.02,vest='vest',fl=.48) if False else suit(c,'shirt','ebonc',lin='lining',y1=.02,vest='vest',fl=.48)
    pads(c,.86,2,'ivory',(),'gold',tilt=10);blt(c,'gold',h=.050);limbs(c,'ivory','leather',claw=0,heel=.028,thigh=True,glove='glove',ks=.014);col(c,'ebonc','lining',.12,44,.08)
    for i in range(5):c.P+=tile_('hips' if i>3 else 'chest',c.T(np.array([34.-1.5*i]),np.array([c.Lv['chest']+.09-.068*i]),.068)[0],.40,i%6+1,(i+3)%6+1,'ivory' if i%2 else 'ebon','ebon' if i%2 else 'ivory',roty(.55)@rotz_(.25))
    sM(c,('#050508','#14141a','#4a4a58'),L=.22,part=1,ye=.048,seed=631,wave=.020,up=.60,back=-.65)
    W='@weapon';o=pole(c,1.20,.0140,'ebon',True);c.P+=tile_(W,o+A(0,.10,0),1.75,6,4)+tile_(W,o+A(-.105,.045,0),.85,2,5,'ebon','ivory',rotz_(.35))+tile_(W,o+A(.105,.045,0),.85,1,3,'ebon','ivory',rotz_(-.35))+[ring3(.019,.006,'gold',22,w=W,o=o+A(0,y,0),M=RX()) for y in(-.04,-.30,-.56)]
    wpn(c,'R',True);orbs(c,8,lambda W,i:tile_(W,(0,0,0),1.05,i%6+1,(i*2+3)%6+1,'ivory' if i%2 else 'ebon','ebon' if i%2 else 'ivory'),r=.92,y=1.12,sp_=.30,tilt=.22)
mk('desmond','M',('#fffaf0','#ff4048','#e8c880'),'#ff5058','#fff4d8',dict(eyeh=.68,browang=.20,browth=1.1,tilt=.014,smile=.16),dict(iris='#e83840',iris2='#fff0d0',brow='#0c0c10',lips='#946058',shad=.42,contour=.84,emit=2.3),'#e8cab8',dict(main='#e8e0cc',mainm=.2,mainr=.3,gold='#e8c070',goldr=.12,suit='#0a0a0e',cloth='#121218',lining='#c81c28',gem='#ff3038',gemk=2.8,glow='#fff0d0',boot='#0c0c10',glove='#f4f0e8',leather='#121218',ivory=dict(c='#fff8e8',rough=.18,coat=1.),ebon=dict(c='#101016',rough=.12,coat=1.),shirt=SM('#f8f4ea',.5,sheen=.6)),[('ebonc',('#22222c','#101016','#050508'),'#e8dcc0','dia',dict(n=(8,12),k=.45,sheen=.6)),('vest',('#b81c28','#5a0a12'),'#ffd890','dia',dict(n=(12,18),k=.4))],f_desmond,hh=1.90,uni=1.04,shoulder=1.16,armT=1.02,curlR=70,curlL=40)
def umb_(W,o,s=1.,m='umc',op=1.,M=None,hook=True):
    """ô: op=1 mở hết, nhỏ hơn thì khép"""
    M=np.eye(3) if M is None else M;o=np.asarray(o,float);R=.110*op;top=.060+.06*(1-op);n=8;P=[]
    def F(u,v):
        a=u*TAU;r=R*np.sin(v*1.45)/math.sin(1.45)*(1-.10*v*np.abs(np.sin(a*n/2)));y=top-(top+.012+.05*(1-op))*(1-np.cos(v*1.45))/(1-math.cos(1.45))+.014*v**3*np.abs(np.sin(a*n/2))
        return o+(np.stack([np.sin(a)*r,y,np.cos(a)*r],-1)*s)@M.T
    P.append(plate(F,m,m,tw=0,th=.002,nu=64,nv=12,out='y',back=True,backmat=m,w=W,name='umb'));T=lambda x,y,z=0:o+M@(A(x,y,z)*s)
    for i in range(n):
        a=i/n*TAU;v=np.linspace(.03,1,9);P+=[tube(F(np.full(9,i/n),v)+M@A(0,.0012*s,0),.0020*s,'gold',raw_=True,k=5,w=W),ball(F(np.array([i/n]),np.array([1.]))[0],.0042*s,'gold',W,7)]
    P+=[tube(np.array([T(0,top+.022),T(0,-.115)]),.0038*s,'gold',raw_=True,k=7,w=W),ball(T(0,top+.024),.006*s,'gem',W,9)]
    if hook:a=np.linspace(0,math.pi,14);P.append(tube(np.array([T(.014-.014*math.cos(x),-.115-.014*math.sin(x)) for x in a]),.0052*s,'wood_',raw_=True,k=7,w=W))
    return P
def f_rainer(c):
    suit(c,'shirt','rainc',lin='lining',y1=-.02,vest='vest',fl=.58);pads(c,.80,2,'pewt',(),'gold',tilt=8);blt(c,'gold',h=.050);limbs(c,'pewt','leather',claw=0,heel=.026,thigh=False,glove='glove',ks=.012);cp(c,'cape','lining',y1=.16,flare=.48);col(c,'rainc','lining',.12,44,.07);loop_(c,2)
    for i in range(9):q=c.T(np.array([-60+15.*i]),np.array([c.Lv['sh']-.05-.05*math.cos((-60+15*i)*D2*1.3)]),.075)[0];c.P.append(sp([q+A(0,.012,0),q,q+A(0,-.016,0),q+A(0,-.026,0)],.0095,.0095,'dropm','chest',n=10,prof=PR([0,.6,.85,1],[.08,.9,1,.3])))
    sM(c,('#1c0e06','#54301a','#c89a68'),L=.30,part=-1,ye=.050,seed=641,wave=.040,up=.35,back=-.6)
    W='@weapon';o=pole(c,1.05,.0120,'wood_',True);c.P+=umb_(W,o+A(0,.24,0),1.9,'umc',.42,None,False)+[ring3(.017,.0055,'gold',22,w=W,o=o+A(0,y,0),M=RX()) for y in(-.02,-.28)]
    a=np.linspace(0,math.pi*1.15,20);lo=o+A(0,-1.05+.02,0);c.P.append(ball(o+A(0,.055,0),.020,'gem',W,14));wpn(c,'R',True)
    orbs(c,6,lambda W,i:umb_(W,(0,.02,0),.92,('umc','umy','umr')[i//2%3]) if i%2==0 else [sp([A(0,.075,0),A(0,.03,0),A(0,-.015,0),A(0,-.045,0)],.036,.036,'dropm',W,n=18,prof=PR([0,.6,.85,1],[.05,.85,1,.15]))],r=.94,y=1.22,sp_=.40,tilt=.26)
mk('rainer','M',('#eefcff','#30b0a8','#ffd070'),'#50d8d0','#ffe8a0',dict(eyeh=.80,browang=.06,browth=1.0,tilt=.008,smile=.14),dict(iris='#48c8c0',iris2='#f0fff8',brow='#3a2214',lips='#9a6a62',shad=.36,shadow='#406080',contour=.70,emit=1.9),'#ecd0c0',dict(main='#5a7080',mainm=.8,mainr=.28,gold='#e4c078',goldr=.16,suit='#0c1418',cloth='#1c3a40',lining='#e0b850',gem='#40e0d0',gemk=2.6,glow='#e0ffff',boot='#14181c',glove='#20282c',leather='#20282c',cape='#16343a',pewt=dict(c='#8aa0ac',metal=.95,rough=.22,coat=.6),umc=dict(c='#18706e',rough=.35,coat=.6,emit=.12,ec='#20a0a0'),umy=dict(c='#e8b040',rough=.35,coat=.6,emit=.12,ec='#ffb020'),umr=dict(c='#c84858',rough=.35,coat=.6,emit=.12,ec='#ff4060'),dropm=dict(c='#a8f4ff',metal=.1,rough=.03,coat=1.,emit=.6,ec='#30c0e0'),wood_=dict(c='#7a4a28',rough=.35,coat=.8),shirt=SM('#e8f0ee',.55,sheen=.6)),[('rainc',('#2c5a60','#163438','#08181c'),'#80e8e0','dia',dict(n=(8,12),k=.30,sheen=.8)),('vest',('#d0a848','#6a4a14'),'#fff4c8','dia',dict(n=(12,18),k=.35))],f_rainer,hh=1.89,uni=1.05,shoulder=1.14,armT=1.0,curlR=68,curlL=36)
I_=('everard','winifred','noelle','desmond','rainer')
for k_ in I_:open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q31 import *\nfrom q31 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
