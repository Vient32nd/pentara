"""q14.py: Alaric, chúa rồng mực: hán phục đen trắng vẽ thủy mặc, tóc đen dài, sừng vàng, rồng đen sừng vàng quấn quanh"""
from q13 import *
from wuchang import robetex,lapel,strip,coin,_tw
from more import togapatch
from drgkit import drg
import q12 as _q;_q.HERO12={}
def shantex(out,N=1024,seed=4,paper='#f3f0e8',ink='#14161c',sun=None,gold=None,flip=True):
    """tranh thủy mặc: núi xa nhạt, núi gần đậm, sương, chim, trăng"""
    r=np.random.default_rng(seed);Y,X=np.mgrid[0:N,0:N].astype(np.float32)/N;im=np.ones((N,N,3),np.float32)*hexf(paper);g=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),3);im*=(1+.018*g/g.std())[...,None];f1=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),22);f1/=f1.std();f2=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),4);f2/=f2.std()
    if sun:
        d=np.hypot(X-.66,Y-.30);k=smooth(.095,.088,d+.002*f2)*.92;im=im*(1-k[...,None])+hexf(sun)*k[...,None]
    x=np.arange(N)/N
    def ridge(b,amp,sd,fr):
        q=np.zeros(N);rr=np.random.default_rng(sd)
        for o in range(7):q+=np.sin((x*fr*2**o+rr.random())*2*math.pi)*.5**o*(1 if o else 1.3)
        pk=sum(rr.uniform(.5,1.)*np.exp(-(abs(((x-px+.5)%1)-.5)/rr.uniform(.030,.075))**1.25) for px in rr.uniform(0,1,5));return b-amp*(.28*q+1.25*pk)
    for i,(b,a,dk,sd) in enumerate(((.60,.20,.20,3),(.72,.19,.38,5),(.84,.17,.62,8),(.98,.15,.92,11))):
        y=ridge(b,a,sd+seed,1+i%2)[None,:]*np.ones((N,1));d=Y-y;m=smooth(-.003,.004,d+.0035*f2);fade=np.exp(-np.clip(d,0,1)/(.10+.05*i))*(.80+.20*np.clip(f1*.5,-1,1));tx_=(.5+.5*np.sin((d*70+f1*2.4+X*26)))**3*.35*np.exp(-np.clip(d,0,1)/.12);k=np.clip(m*(fade*dk+tx_*dk),0,1)[...,None];im=im*(1-k)+hexf(ink)*k
    for j in range(7):
        bx,by,s=.22+.05*j+r.uniform(-.02,.02),.16+.022*abs(j-3)+r.uniform(-.01,.01),r.uniform(9,15);p=np.array([[-1.6,-.5],[-.8,-.75],[0,0],[.8,-.75],[1.6,-.5]])*s+[bx*N,by*N];cv2.polylines(im,[np.round(cr(np.c_[p,p[:,:1]*0],20)[:,:2]*8).astype(np.int32)],False,tuple(float(q) for q in hexf(ink)),2,cv2.LINE_AA,3)
    if gold:
        e=np.abs(np.sin((f1*1.1+Y*9)*math.pi));k=(smooth(.05,.0,e)*.8)[...,None]*0;im=im*(1-k)+hexf(gold)*k
    a=(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1];cv2.imwrite(out,a[::-1] if flip else a);return out
def f_alaric(c):
    b=c.b;T=c.T;sy,cy,wy,hy=c.Lv['sh'],c.Lv['chest'],c.Lv['waist'],c.Lv['hip'];P=c.P;hb=hy+.010;tw_=lambda v:_tw(v,b)
    c.M['shan']=pmat('shan','#ffffff',0,.55,tex=shantex(c.D+'/shan.png',sun='#b0221c'),sheen=.4);c.M['shan2']=pmat('shan2','#ffffff',0,.5,tex=shantex(c.D+'/shan2.png',seed=9),sheen=.4);c.M['ngown']=pmat('ngown','#ffffff',.05,.60,tex=robetex(c.D+'/ngown.png','#08090c','#0e1016','#d8a850',seed=5),sheen=.15)
    P.append(nothigh(under(b,glove=False),b,.05,.05))
    for s_,o_,m in((-1,.010,'whi_'),(1,.019,'ngown')):
        top=[(s_*118,sy-.040),(s_*96,sy-.034),(s_*66,sy+.020),(s_*34,sy+.050),(s_*16,cy+.070),(s_*-6,cy-.010),(s_*-34,wy+.010)];bot=[(s_*118,hb),(s_*80,hb),(s_*40,hb),(s_*0,hb),(s_*-34,hb)];q,_=togapatch(b,top,bot,(s_*44,sy+.10),off=o_,amp=.0045,n=13,seed=3+s_,mat=m,lin='lining',w=tw_,lift_=.012,sides='');P+=q
        L_=[(s_*32,sy+.062),(s_*20,sy+.020),(s_*7,cy+.018),(s_*-10,cy-.050),(s_*-35,wy+.002)] if s_>0 else [(s_*32,sy+.062),(s_*22,sy+.028),(s_*12,cy+.050),(s_*3,cy+.012)]
        P+=lapel(b,L_,.046,o_+.008,'whi_' if s_>0 else 'blk',w=tw_);P+=lapel(b,[(x+s_*7,y-.004) for x,y in L_],.012,o_+.012,'gold',w=tw_)
    q,_=togapatch(b,[(116,sy-.040),(132,sy-.006),(154,sy+.046),(180,sy+.062),(206,sy+.046),(228,sy-.006),(244,sy-.040)],[(116,hb),(150,hb),(180,hb),(210,hb),(244,hb)],(180,sy+.16),off=.014,amp=.006,n=15,seed=6,mat='ngown',lin='lining',w=tw_,sides='');P+=q
    P+=collar(b,h=.085,a0=62,fl=.032,mat='whi_',lin='lining',y=c.Lv['neck']-.012,off=.018,pt=.0,back=.014,tw=.006)
    m,_=mantle(b,L=.23,n=5,tip=.10,mat='ngown',lin='whi_',off=.036,flare=.10,a0=40,tw=.010,shape='point',fil=[q for i in range(5) for q in baroque((i+.5)/5,.58,.30,asp=8.,kind='pal')]);P+=m
    # tà áo: trong là lụa trắng vẽ núi, ngoài là gấm đen, dài chấm gót
    skirt(b,P,c.y,'shan','whi_','gold',y1=-.05,ys=-.04,back=.30,fl=.46,flS=.36,o=.012,tw=.0085,nf=3.4,amp=.020,tip=.06,shape='round');skirt(b,P,c.y+.004,'ngown','whi_','gold',y1=.02,ys=.16,back=.34,fl=.62,flS=.50,o=.034,tw=.0095,seed=41,tip=.16,fw=17,fmat='shan2',fy=.08)
    P+=belt(b,'whi_','gold',gemm='gem',h=.074,y=c.y+.002,off=.042,size=(.030,.036),shape='oval');P+=belt(b,'blk','gold',gemm=None,h=.026,y=c.y+.002,off=.052)
    for k,l in((1,.62),(-1,.50)):
        p=T(np.array([k*20.]),np.array([c.y-.02]),.066)[0];n=nrm(p*[1,0,1]);P.append(strip(p,A(k*.03,-1,0),n,l,.050,'whi_' if k>0 else 'blk','gold','hips',tw=.004,sw=.9));P+=coin(p+n*.014,n,A(0,1,0),.026,'jadew','hips');P+=[tube(np.array([p+n*.016-A(0,.03,0),p+n*.020-A(0,.14,0),p+n*.022-A(0,.24,0)]),.0040,'red_',raw_=True,k=6,w='hips')]
    for S in 'LR':
        P+=LS(bagsleeve(b,S,t0=-.02,L=.265,cut=.45,D=.47,wd=.088,pw=1.6,r0=.018,seed=2+(S=='L'),mat='ngown',lin='shan2',trim='gold',tw=.0080));P+=arm(b,S,claw=.0,spk=0,mat='metal',gemm='gem',flare=.012,rere=False,elbow=False);P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=0,heel=.020,point=.8,flare=.010,gemm='gem')
    cp(c,'ngown','shan',y1=-.05,a0=80,flare=.80)
    # tóc đen dài, đai trán và trâm vàng, sừng rồng vàng
    h=hM(c,('#030305','#14151c','#4a5064'),L=1.28,wave=.020,line='fem',up=.12,back=-.42,sp=.62,rings=[(17,1.,.95,78),(15,1.05,1.1,94),(11,1.05,1.15,110)],bang=curtain(1.05,.0130,.016));X=np.linspace(-88,88,60);P.append(tube(np.array([h.scalp(x,40-9*(abs(x)/92)**2,.013)[0] for x in X]),.0062,'gold',raw_=True,k=8,flat=.55,w='head'));p,d=h.scalp(0,39,.014);P+=gem(p,d,A(0,1,0),.0095,.016,'gem','gold','drop',w='head')
    p,d=h.scalp(180,66,.030);P+=[tube(np.array([p+A(k*.13,.012,0) for k in(-1,-.5,0,.5,1)]),.0055,'gold',raw_=True,k=8,w='head')]+[ball(p+A(k*.135,.012,0),.011,'jadew','head',12) for k in(1,-1)]
    for k in(1,-1):
        hp,hd=h.scalp(k*30,50,-.004);C=cr([hp,hp+A(k*.030,.070,-.010),hp+A(k*.075,.150,-.065),hp+A(k*.098,.240,-.135),hp+A(k*.080,.335,-.170)],34);P.append(tube(C,.0165,'horng',raw_=True,k=12,w='head',taper=lambda t:np.interp(t,[0,.08,.5,.85,1],[1.25,1.,.68,.32,.04])*(1+.05*np.sin(t*80)*(t<.4))))
        for ti,Q in((.26,[(0,0,0),(k*.030,.040,.030),(k*.060,.095,.030),(k*.066,.140,.004)]),(.56,[(0,0,0),(k*.045,.022,-.018),(k*.082,.070,-.052),(k*.086,.120,-.090)])):p=C[int(ti*33)];P.append(tube(cr([p+A(*q) for q in Q],16),.0098,'horng',raw_=True,k=9,w='head',taper=lambda t:np.interp(t,[0,.15,.5,1],[.6,1.,.62,.04])))
    for k in(1,-1):
        for j,(az,el,x,yb,w_) in enumerate(((58,26,.098,.50,.0150),(66,22,.112,.62,.0165),(74,18,.126,.74,.0150),(50,28,.088,.36,.0110))):
            p,d=h.scalp(k*az,el,.004);fr=lambda a_,y_,o_:T(np.array([k*a_]),np.array([y_]),o_)[0];P+=h.clump(cr([p,p+d*.020+A(k*.006,-.050,.012),c.H+A(k*x,-.075,.052-.008*j),fr(38+4*j,sy-.010,.062),fr(36+4*j,cy-.030,.066),fr(38+4*j,cy+.02-yb*.55,.072),fr(40+4*j,cy+.05-yb,.080)],26),w_,2)
    # rồng đen sừng vàng quấn từ gót lên sau lưng, vươn đầu qua vai trái
    W='@halo';o=A(0,cy,0);K=[(.30,-1.16,-.50),(-.30,-1.12,-.62),(-.78,-1.00,-.10),(-.52,-.82,.56),(.22,-.66,.74),(.82,-.46,.30),(.74,-.22,-.40),(.10,.02,-.70),(-.60,.26,-.56),(-.86,.56,-.22),(-.70,.90,-.30),(-.16,1.10,-.52),(.46,1.08,-.50),(.86,.92,-.22),(.84,.70,.22),(.70,.52,.62)];X=np.array(cr([o+A(*q) for q in K],260));P+=drg(c,X,.245,W,dict(scale=('#2b303d',.80,.22),skin=('#050609',.4,.3),belly=('#4a4d58',.55,.28),horn=('#ffc85a',1.,.16),mane=('#15171f',.15,.30),manel=('#e8e6e0',.1,.32),fin=('#2c2f3a',.6,.22),eye=('#ffe08a',0,.1,4.6,'#ffb020'),maw=('#8a1a1e',0,.35)))
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=0.)
    # kiếm mực: lưỡi đen ánh thép, đốc vàng hình mây, tua đỏ
    W='@weapon';P.append(tube(np.array([[0,-.10,0],[0,.0,0],[0,.10,0]]),.0135,'blk',raw_=True,k=12,w=W));P+=[ring3(.0155,.0035,'gold',20,w=W,o=A(0,y,0),M=rotx(math.pi/2)) for y in(-.095,-.045,.045,.095)]+[ball(A(0,-.122,0),.020,'gold',W,14),ball(A(0,.128,0),.026,'jadew',W,16)]
    for k in(1,-1):P+=[sp([A(0,.122,0),A(k*.05,.120,0),A(k*.092,.142,0),A(k*.098,.180,0),A(k*.070,.186,0)],.020,.012,'gold',W,n=16)]
    P.append(blade_(A(0,.135,0),A(0,1,0),1.12,.030,.0085,'inkb',W,'silv'));P.append(tube(cr([A(0,-.13,0),A(.02,-.20,.01),A(.0,-.30,.0),A(.03,-.42,.01)],16),.0050,'red_',raw_=True,k=6,w=W));P+=[sp([A(.03+.008*i,-.42,.01),A(.03+.014*i,-.50,.01),A(.03+.018*i,-.60,.01)],.007,.003,'red_',W,n=7) for i in(-2,-1,0,1,2)]
    wpn(c,'R',False)
    # sáu bức trục họa bay quanh
    def roll(W,i):
        g=lambda u,v:np.stack([(u-.5)*.150,(.5-v)*.250,.012*np.sin(u*math.pi)+.004*np.sin(v*6)],-1);q=[plate(g,'shan' if i%2 else 'shan2','gold',tw=.005,nu=8,nv=12,out=A(0,0,1),back=True,backmat='blk',w=W,name='roll')]
        for s_ in(1,-1):q+=[tube(np.array([[-.094,s_*.130,0],[0,s_*.130,0],[.094,s_*.130,0]]),.0095,'blk',raw_=True,k=10,w=W)]+[ball(A(x*.098,s_*.130,0),.0125,'gold',W,10) for x in(1,-1)]
        return q
    orbs(c,6,roll,r=1.12,y=1.05,sp_=.34,tilt=.18)
Z('alaric','M',('#ffffff','#c8d0e0','#ffc860'),'#e8e6e0','#ffc85a',dict(eyeh=.74,browang=.34,browth=1.05,tilt=.011,low=1.02),dict(iris='#ffc23a',iris2='#fff0b0',brow='#08080c',line='#060608',lips='#a86a64',shad=.75,shadow='#1a1c26',blush=.03,contour=.60,emit=3.2),'#f0ddd0',dict(main='#16181f',mainm=.92,mainr=.18,coat=1.,gold='#ffc85a',goldr=.13,suit='#0a0b0f',cloth='#101116',lining='#e8e4da',gem='#ffd070',gemk=2.4,glow='#fff0c8',boot='#101116',glove='#f0ddd0',leather='#14151b',whi_=SM('#f4f1ea',.52,sheen=.5),blk=SM('#08090c',.55,sheen=.15),red_=SM('#a8201c',.45,sheen=.5),jadew=SM('#e4efe4',.10,coat=1.),horng=MT('#ffc650',.14),inkb=dict(c='#12141a',metal=.95,rough=.12,coat=1.),silv=MT('#dfe4ee',.12)),[],f_alaric,hh=2.02,uni=1.15,shoulder=1.16,armT=1.02,chestx=1.04,curlR=60,curlL=22)
for k_,v_ in _q.HERO12.items():open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q14 import *\nfrom q14 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
