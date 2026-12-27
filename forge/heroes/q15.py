"""q15.py: Leoric Twinscale, hoàng đế song long: Blaise và Drake hợp nhất. Nửa giáp lửa đỏ, nửa giáp băng bạc, hai con rồng thon dài quấn quanh"""
from q13 import *
from cut import cut
from drgkit import drg
import q12 as _q;_q.HERO12={}
def coil(c,o,s_,turn,ph,r0,y0,y1,n=22):
    K=[]
    for i in range(n):
        t=i/(n-1);a=ph+s_*turn*2*math.pi*t;r=r0*(1.0-.20*t+.10*math.sin(t*9+ph));K.append(o+A(math.sin(a)*r,y0+(y1-y0)*t+.05*math.sin(t*14+ph),math.cos(a)*r*.86))
    return K
def f_leoric(c):
    b=c.b;P=c.P;sh,ch,wy=c.Lv['sh'],c.Lv['chest'],c.Lv['waist'];y=c.y
    plate_(c,4);pads(c,1.20,3,'metal',(-46,-23,0,23,46),'gold',L=.17,tilt=16);blt(c,'metal',(.040,.040),.056);tas(c,((34,.27),(66,.29)))
    sk2(c,'emb','fro',y1=-.05,ys=-.02,fl=.60,fm='emb')
    for S in 'LR':
        m='ice_' if S=='L' else 'crim';g='gemi' if S=='L' else 'gem'
        P+=arm(b,S,claw=.020,spk=3,sp=.070,mat=m,gemm=g,flare=.022);P+=leg(b,S,mat=m,gemm=g,kspike=.050,flare=.020,cuffmat='metal')
    # hai áo choàng: nửa lửa nửa băng
    cp(c,'emb','lining',y1=-.05,a0=76,flare=.88);col(c,'emb','fro',.19,60,.14)
    q=c.T(np.array([0.]),np.array([ch-.005]),.060)[0]
    for k,m in((1,'ice_'),(-1,'crim')):
        P.append(tube(np.array([q+A(k*(.030+.024*math.sin(t)),.052*math.cos(t),0) for t in np.linspace(0,math.pi,18)]),.0075,m,raw_=True,k=8,w='chest',taper=lambda t:np.interp(t,[0,.5,1],[.3,1.2,.3])))
    P+=gem(q+A(0,0,.006),A(0,0,1),A(0,1,0),.020,.028,'gemi','gold','rhomb',w='chest')
    # tóc: đen ánh tro, một bên ánh lửa
    h=cut(c,('#120a0c','#3a1c20','#eef4ff'),[
        dict(n=17,az=(80,280),e0=40,e1=-18,w=.0190,out=.014,L=.62,g=.42,lift=.10,wave=.030,bk=-.45),
        dict(n=17,az=(68,292),e0=60,e1=2,w=.0200,out=.022,L=.46,g=.40,lift=.18,wave=.030,bk=-.45),
        dict(n=15,az=(58,302),e0=78,e1=26,w=.0205,out=.030,L=.080,g=.20,lift=.50),
        dict(n=12,az=(42,318),e0=88,e1=48,w=.0205,out=.036,L=.075,g=.05,lift=.62)],
        [(k*a,k*x,k*x2,y_,w_) for k in(1,-1) for a,x,x2,y_,w_ in((60,.080,.098,-.075,.0150),(47,.068,.092,-.030,.0155),(33,.050,.080,.012,.0150),(20,.030,.062,.040,.0145),(8,.012,.034,.060,.0130))],seed=9)
    # vương miện sừng rồng: phải lửa, trái băng
    X=np.linspace(-88,88,60);P.append(tube(np.array([h.scalp(x,40-9*(abs(x)/92)**2,.013)[0] for x in X]),.0066,'gold',raw_=True,k=8,flat=.55,w='head'));p,d=h.scalp(0,39,.014);P+=gem(p,d,A(0,1,0),.0100,.018,'gemi','gold','drop',w='head')
    for k in(1,-1):
        m,e=('iceh','gemi') if k>0 else('firh','lava');hp,hd=h.scalp(k*34,48,-.004);C=cr([hp,hp+A(k*.042,.060,-.012),hp+A(k*.092,.135,-.070),hp+A(k*.112,.230,-.150),hp+A(k*.086,.330,-.200)],34)
        P.append(tube(C,.0175,m,raw_=True,k=12,w='head',taper=lambda t:np.interp(t,[0,.08,.5,.85,1],[1.25,1.,.68,.32,.04])*(1+.05*np.sin(t*80)*(t<.4))));P.append(tube(C[4:26]+A(0,0,.012),.0030,e,raw_=True,k=6,w='head',taper=lambda t:np.interp(t,[0,.3,1],[.4,1,.1])))
        for ti,Q in((.30,[(0,0,0),(k*.036,.036,.026),(k*.066,.086,.020),(k*.070,.130,-.010)]),):pp=C[int(ti*33)];P.append(tube(cr([pp+A(*z) for z in Q],16),.0095,m,raw_=True,k=9,w='head',taper=lambda t:np.interp(t,[0,.15,.5,1],[.6,1.,.62,.04])))
    # hai con rồng thon dài: đỏ bên phải, băng bên trái, đan nhau rồi vươn đầu hai phía vai
    W='@halo';o=A(0,ch,0)
    for s_,pre,cols in((-1,'df_',dict(scale=('#8a1014',.80,.22),skin=('#2a0608',.4,.35),belly=('#ff9a4a',.4,.3,.35,'#ff5a10'),horn=('#1a0e0c',.7,.22),mane=('#ff5a18',.1,.34,.45,'#ff3a06'),manel=('#ffc060',.1,.34,.7,'#ff9a20'),fin=('#c8380c',.4,.24,.35,'#ff3a06'),eye=('#ffe27a',0,.1,4.6,'#ffb020'),maw=('#ff5a10',0,.35,1.2,'#ff3a06'))),(1,'di_',dict(scale=('#b8d4f0',.80,.18),skin=('#2c4468',.4,.3),belly=('#e8f6ff',.4,.22,.12,'#8ad0ff'),horn=('#f4fbff',.5,.14),mane=('#8ac8f8',.1,.30,.22,'#4aa8ff'),manel=('#f0faff',.1,.30,.35,'#a0dcff'),fin=('#7ab8f4',.5,.18,.25,'#4aa8ff'),eye=('#e8ffff',0,.1,4.6,'#6ad8ff'),maw=('#2a5a9a',0,.35,.5,'#4ab0ff')))):
        K=coil(c,o+A(0,0 if s_>0 else .13,0),-s_,.925,s_*2.35*math.pi,.90+(.10 if s_<0 else 0),-1.20,.12)
        K+=[o+A(s_*.86,.42,-.30),o+A(s_*.98,.72,-.34),o+A(s_*.92,.98,-.16),o+A(s_*.80,1.02,.14),o+A(s_*.74,.84,.40),o+A(s_*.72,.70,.62)]
        P+=drg(c,np.array(cr(K,320)),.150,W,cols,pre=pre,keep=.22,det=.27)
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=0.)
    # song long kiếm: lưỡi lửa ở tay phải, lưỡi băng ở tay trái
    for S,W,m,e,g in(('R','@weapon','crim','lava','gem'),('L','@weapon2','ice_','gemi','gemi')):
        P.append(tube(np.array([[0,-.10,0],[0,.0,0],[0,.10,0]]),.0135,'leather',raw_=True,k=12,w=W));P+=[ring3(.0155,.0035,'gold',20,w=W,o=A(0,yy,0),M=rotx(math.pi/2)) for yy in(-.095,-.045,.045,.095)]+[ball(A(0,-.122,0),.020,g,W,14)]
        for k in(1,-1):P+=[sp([A(0,.118,0),A(k*.055,.112,0),A(k*.100,.140,0),A(k*.112,.190,0)],.022,.013,'gold',W,n=16),sp([A(k*.03,.130,0),A(k*.060,.165,0),A(k*.058,.225,0)],.012,.008,m,W,n=10)]
        P+=gem(A(0,.135,.014),A(0,0,1),A(0,1,0),.016,.022,g,'gold','rhomb',w=W)
        P.append(blade_(A(0,.150,0),A(0,1,0),1.06,.034,.0090,m,W,'edge'));P.append(tube(np.array([[0,.20+.045*i,.0062] for i in range(16)]),.0055,e,raw_=True,k=6,w=W,taper=lambda t:np.interp(t,[0,.2,1],[.8,1,.1])))
    wpn(c,'R',False);wpn(c,'L',False,W='weapon2')
Z('leoric','M',('#fff4ec','#5ac0ff','#ff4a2a'),'#ff6a2a','#9adcff',dict(eyeh=.75,browang=.34,browth=1.08,tilt=.009,low=1.03),dict(iris='#ff8a20',iris2='#a8ecff',brow='#120a0c',line='#080608',lips='#9a5f56',shad=.75,shadow='#5a1c1a',blush=.03,contour=.66,emit=3.6),'#e4bfa4',dict(main='#17161c',mainm=.94,mainr=.20,coat=1.,gold='#ffcf70',goldr=.14,suit='#0c0a0e',cloth='#16101a',lining='#8fd0ff',gem='#ff5a18',gemk=2.8,glow='#dff4ff',boot='#17161c',glove='#141218',leather='#1c1418',crim=SM('#9a1218',.22,metal=.92,coat=1.) if False else dict(c='#a01218',metal=.92,rough=.22,coat=1.),ice_=dict(c='#a8ccf0',metal=.92,rough=.16,coat=1.),gemi=dict(c='#6ad4ff',rough=.08,coat=1.,emit=2.4,ec='#3ab8ff'),lava=dict(c='#ff5a10',rough=.4,emit=2.4,ec='#ff3a06'),iceh=dict(c='#e4f4ff',metal=.4,rough=.10,coat=1.,emit=.25,ec='#7ac8ff'),firh=dict(c='#2a0c0a',metal=.6,rough=.22,coat=1.,emit=.10,ec='#ff4a10')),[('emb',('#4a0a12','#24060c','#0c0408'),'#ffb060','feath',dict(n=(10,16),k=.55,metal=.2,rough=.45,sheen=.5)),('fro',('#d8ecff','#8ab8ec','#3a68b0'),'#ffffff','feath',dict(n=(10,16),k=.5,metal=.3,rough=.3,sheen=.6))],f_leoric,hh=2.02,uni=1.17,shoulder=1.30,armT=1.10,chestx=1.10,curlR=62,curlL=62)
for k_,v_ in _q.HERO12.items():open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q15 import *\nfrom q15 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
