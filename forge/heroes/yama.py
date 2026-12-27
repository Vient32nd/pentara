from sculpt import *
from wuchang import robetex,lapel,FNT,rgb,inkroll,_tw,hattex
from PIL import Image,ImageDraw,ImageFont
SEX='M';LIGHT=('#ffe8d4','#ff3a2a','#ffb03a');META=dict(c1='#ff3a2a',c2='#ffc84a');BODY=dict(uni=1.14,shoulder=1.44,armT=1.26,chestx=1.26,curlR=40,curlL=26)
def dragontex(out,base='#1a0508',hem='#5a0a10',gold='#e8b04a',N=1024):
    """long bào: nền đen đỏ, rồng vàng cuộn tròn, sóng nước ở gấu"""
    robetex(out,base,hem,gold,seed=8);im=cv2.imread(out)[::-1].astype(np.float32)/255;G=np.zeros((N,N),np.uint8)
    for i in range(8):
        for r_ in(1.,.74,.48):cv2.ellipse(G,(int(i*N/7),N-10),(int(78*r_),int(96*r_)),0,180,360,235,5,cv2.LINE_AA)
    for cx,cy,R in((512,330,190),(150,470,120),(880,470,120)):
        cv2.circle(G,(cx,cy),R,235,6,cv2.LINE_AA);cv2.circle(G,(cx,cy),int(R*.92),150,2,cv2.LINE_AA);t=np.linspace(0,1,110);a=-1.2+t*7.2;rr=R*(.74-.50*t);C=np.stack([cx+np.cos(a)*rr,cy+np.sin(a)*rr],1);w=R*.11*np.sin(np.clip(t*.95+.05,0,1)*math.pi)**.6;d=np.gradient(C,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);n=np.stack([-d[:,1],d[:,0]],1);poly=np.vstack([C+n*w[:,None],(C-n*w[:,None])[::-1]]);cv2.fillPoly(G,[np.round(poly*8).astype(np.int32)],225,cv2.LINE_AA,3)
        for j in range(6,104,4):p=C[j];q=p+n[j]*(w[j]+R*.085)+d[j]*R*.05;cv2.line(G,tuple(np.round(p+n[j]*w[j]).astype(int).tolist()),tuple(np.round(q).astype(int).tolist()),235,max(2,int(R*.026)),cv2.LINE_AA)
        for j in(26,52,78):
            for s in(1,-1):p=C[j]+n[j]*w[j]*s;q=p+n[j]*s*R*.16+d[j]*R*.04;cv2.line(G,tuple(np.round(p).astype(int).tolist()),tuple(np.round(q).astype(int).tolist()),235,max(3,int(R*.04)),cv2.LINE_AA)
        p=C[-1];cv2.circle(G,tuple(np.round(p).astype(int).tolist()),int(R*.13),235,-1,cv2.LINE_AA)
    k=(G/255.*.92)[...,None];im=im*(1-k)+hexf(gold)[::-1]*k;cv2.imwrite(out,(np.clip(im,0,1)[::-1]*255).astype(np.uint8));return out
def booktex(out,N=512):
    im=Image.new('RGB',(N,N),rgb('#e8d8b0'));d=ImageDraw.Draw(im);f=ImageFont.truetype(FNT,46,index=3);S='生死簿善惡有報因果輪迴天網恢恢疏而不漏'
    for c in range(6):
        x=N-52-c*80;d.line([(x-38,30),(x-38,N-30)],fill=rgb('#b0281c'),width=3)
        for r in range(8):d.text((x,58+r*57),S[(c*8+r)%len(S)],fill=rgb('#1a0c08') if (c+r)%7 else rgb('#c01818'),font=f,anchor='mm')
    im.transpose(Image.FLIP_TOP_BOTTOM).save(out);return out
def build(b,D):
    f=Face(b,eyeh=.70,browang=.78,low=1.16,tilt=.0050,jaw=.0062,cheek=.0040,browth=2.2);SK='#8a4030';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    def third(col,x,y,z,ax,fr,mix,mul):k=smooth(1.1,.9,np.hypot(x/.0052,(y-.092)/.0165))*(z>0);col=col*(1-k[...,None])+np.array([1.,.72,.20])*k[...,None];k=smooth(1.1,.9,np.hypot(x/.0022,(y-.092)/.0100))*(z>0);return col*(1-k[...,None])+np.array([.30,.02,.02])*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#ffb020',iris2='#fff0a0',brow='#0c0606',line='#0c0406',emit=2.4,lips='#5a1a18',contour=.8,fn=third)
    mats(M,b,D,SK,main='#5a0c14',mainm=.95,mainr=.26,coat=.6,gold='#ffc85a',goldr=.18,suit='#12060a',cloth='#16080c',lining='#a81420',cape='#1a070c',gem='#ff2a1a',glow='#ff6a3a',boot='#1a0c0c',glove=SK,leather='#2a1210',bead1=dict(c='#ff3a2a',rough=.10,coat=1.,emit=.35,ec='#ff1a0a'),bead2=dict(c='#ffd87a',metal=1.,rough=.16),jade=dict(c='#4ac090',rough=.12,coat=.8,emit=.12,ec='#1a9060'),lac=dict(c='#6a0a10',metal=.1,rough=.16,coat=1.),brush=dict(c='#1a0c10',rough=.55,sheen=.4),inkr=dict(c='#ff2a1a',rough=.25,emit=1.4,ec='#ff1a08'),white=dict(c='#efe6d6',rough=.6,sheen=.3))
    M['gown']=pmat('gown','#ffffff',.05,.46,tex=dragontex(D+'/gown.png'),sheen=.35);M['page']=pmat('page','#ffffff',0,.7,tex=booktex(D+'/book.png'))
    P.append(nothigh(under(b,glove=False),b,.05,.05));hb=hy+.010;tw_=lambda v:_tw(v,b)
    # ---- long bào vạt chéo
    for s_,o_ in((-1,.010),(1,.020)):
        top=[(s_*118,sy-.040),(s_*96,sy-.034),(s_*66,sy+.020),(s_*34,sy+.050),(s_*16,cy+.070),(s_*-6,cy-.010),(s_*-34,wy+.010)];bot=[(s_*118,hb),(s_*80,hb),(s_*40,hb),(s_*0,hb),(s_*-34,hb)];q,_=togapatch(b,top,bot,(s_*44,sy+.10),off=o_,amp=.005,n=13,seed=3+s_,mat='gown' if s_>0 else 'cloth',lin='lining',w=tw_,lift_=.012,sides='');P+=q;P+=lapel(b,[(s_*32,sy+.062),(s_*20,sy+.020),(s_*7,cy+.018),(s_*-10,cy-.050),(s_*-35,wy+.002)] if s_>0 else [(s_*32,sy+.062),(s_*22,sy+.028),(s_*12,cy+.050),(s_*3,cy+.012)],.046,o_+.009,'lining' if s_>0 else 'white',w=tw_)
    q,_=togapatch(b,[(116,sy-.040),(132,sy-.006),(154,sy+.046),(180,sy+.062),(206,sy+.046),(228,sy-.006),(244,sy-.040)],[(116,hb),(150,hb),(180,hb),(210,hb),(244,hb)],(180,sy+.16),off=.014,amp=.006,n=15,seed=6,mat='gown',lin='lining',w=tw_,sides='');P+=q
    P+=collar(b,h=.120,a0=56,fl=.055,mat='cape',lin='lining',y=sy+.040,off=.034,pt=.05,back=.02,tw=.010);m,_=mantle(b,L=.21,n=7,tip=.05,mat='gown',lin='lining',off=.034,flare=.05,a0=34,tw=.010,shape='round' if 0 else 'point',fil=[c for i in range(7) for c in baroque((i+.5)/7,.62,.24,asp=8.,kind='pal')]);P+=m
    for i in range(31):
        a=(i-15)/15*150;p=T(np.array([a]),np.array([sy+.060-.150*max(0,math.cos(a*D2*.60))**4]),.060)[0];P.append(ball(p,.0135 if i%5 else .0185,'jade' if i%5 else 'gold','chest',14))
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.45,'sh'+S:.55};q,Sh=pauldron(b,[dict(r=(.142,.118,.128),el0=.42,el1=1.08,az=78,pt=.22,flare=.05,nv=7),dict(r=(.142,.130,.140),el0=.0,el1=.72,az=90,pt=.28,flare=.09,up=.030,nv=10,tw=.011,fil=baroque(.5,.50,.40,asp=2.0),fr=.0028)],side=S,tilt=12,off=(-.004,.010,0));P+=q
        # đầu quỷ ngậm vai
        q=tmask(s=.86,ma='metal',mb='metal',trim='gold',eye='bead1',mood=-1,w=w,seam=False,back=True,brow='gold')
        for s_ in(1,-1):q.append(spike(cr([A(s_*.034,.080,.044),A(s_*.062,.128,.050),A(s_*.066,.182,.024),A(s_*.044,.222,-.006)],16),.0150,.0135,'gold',n=16,ref=A(0,0,1),w=w,prof=lambda t:np.interp(t,[0,.2,1],[.9,1,0])));q.append(spike([A(s_*.022,-.062,.056),A(s_*.024,-.080,.064),A(s_*.022,-.098,.060)],.0060,.0052,'white',n=7,ref=A(0,0,1),w=w,prof=lambda t:np.interp(t,[0,.25,1],[.8,1,0])))
        xf(q,roty(k*.95)@rotx(-.42),Sh(np.array([0.]),np.array([.34]),(.150,.138,.148))[0]);P+=q
        P+=bagsleeve(b,S,t0=-.02,L=.250,cut=.40,D=.40,wd=.080,mat='gown',lin='lining',seed=2+(S=='L'),pw=1.6,r0=.018)[0];P+=arm(b,S,claw=.016,spk=0,mat='metal',gemm='gem',flare=.022,rere=False,glove='leather');P+=leg(b,S,mat='metal',knee=False,thigh=False,kspike=0,heel=.026,point=.6,flare=.012,gemm='gem')
    # ---- đai ngọc bản to, tà long bào
    y=hy+.040;P+=belt(b,'lac','gold',gemm=None,h=.072,y=y,off=.030)
    for i,a_ in enumerate((-66,-44,-22,22,44,66)):p=T(np.array([a_*1.]),np.array([y]),.040)[0];P+=gem(p,nrm(p*[1,0,1]),A(0,1,0),.015,.021,'jade','gold','rhomb' if i%2 else 'oval',w='hips')
    q=tmask(s=.60,ma='metal',mb='metal',trim='gold',eye='bead1',mood=-1,w='hips',seam=False,back=True,brow='gold');xf(q,None,T(np.array([0.]),np.array([y+.004]),.046)[0]);P+=q
    P+=panel(b,112,248,y-.014,.05,wid=1.12,tip=.05,flare=.20,back=.10,nf=3,amp=.018,seed=6,off=.022,nu=38,mat='gown',lin='lining',tw=.011,shape='round',full=1.46,lam=.092)
    for s_ in(1,-1):P+=panel(b,min(s_*16,s_*122),max(s_*16,s_*122),y-.012,.07,wid=1.08,tip=.05,flare=.20,nf=2.6,amp=.016,seed=8+s_,off=.026,nu=34,mat='gown',lin='lining',tw=.011,shape='slant',side=s_,full=1.44,lam=.092)
    P+=panel(b,-24,24,y-.012,.12,wid=1.06,tip=.10,flare=.12,nf=1.4,amp=.010,seed=30,off=.036,nu=20,mat='cape',lin='lining',tw=.010,fil=baroque(.5,.34,.26,asp=.40),full=1.24);cp,_=cape(b,a0=104,y0=sy,y1=.06,tip=.06,n=5,flare=.34,nf=5,amp=.022,shape='round',off=.060,tw=.010,mat='gown',trim='gold');P+=cp
    # ---- râu dài năm chòm, tóc búi
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#040203','#150e10','#3a2c2e',streak=.22),rough=.58,aniso=.4,spec=.18);P.append(h.cap(L_));r=h.rg;at=facefn(f)
    for ring,(ys,L,w,z) in enumerate(((-.028,.20,.0135,.004),(-.044,.30,.0155,.010),(-.058,.40,.0165,.006))):
        for i in range(11):
            x=(i-5)/5*(.058-.009*ring);yy=ys+.040*abs(i-5)/5*(1.15-.2*ring);p=at(np.array([x]),np.array([max(yy,-.060)]),.002)[0];l=L*(1-.42*abs(i-5)/5)*r.uniform(.92,1.08);C=cr([p,p+A(x*.30,-l*.22,.028+z),p+A(x*.10,-l*.55,.046+z),p+A(-x*.30,-l,.050+z)],18);P+=h.clump(C,w,2,sway=False)
    for s_ in(1,-1):
        for k_,(x0,L,w) in enumerate(((.004,.24,.0105),(.008,.19,.0095))):p=at(np.array([s_*x0]),np.array([-.0020]),.004)[0];C=cr([p,at(np.array([s_*.022]),np.array([-.004]),.014)[0],at(np.array([s_*.046]),np.array([-.026]),.022)[0],H+A(s_*(.074+.008*k_),-.050-L*.45,.098),H+A(s_*(.070+.012*k_),-.050-L,.112)],20);P+=h.clump(C,w,1,sway=False)
        for i in range(5):p=at(np.array([s_*(.018+.011*i)]),np.array([.050+.010*math.sin(i*.8)]),.004)[0];d=nrm(A(s_*(.35+.22*i),.70,.40));P+=h.clump(cr([p,p+d*.014,p+d*.030+A(s_*.010,.004,-.004)],7),.0070,1,sway=False)
    for i in range(20):az=180+(i-9.5)*12;az=az if az<180 else az-360;p,d=h.scalp(az,22-14*(i%2));l=r.uniform(.30,.42);C=h.flow(p,nrm(A(d[0]*.7,-.35,d[2]*.6-.2)),l,n=18,grav=.60,off=.014,boff=.075,stiff=.5,wave=.008,wf=1.4,ph=i);P+=h.clump(C,.020,2)
    # ---- mũ miện: bản dài phẳng, mười hai chuỗi ngọc trước sau
    hc=H+A(0,.128,-.006);HP=[lathe([(.090,-.020),(.0965,-.006),(.0940,.044),(.0880,.072),(0,.078)],'lac',40,w='head',sc=(1,1.12)),ring3(.0975,.0055,'gold',44,w='head',o=(0,-.004,0),flat=1.8),ring3(.0915,.0040,'gold',44,w='head',o=(0,.064,0))];Mb=rotx(-.05)
    bd=lambda u,v:np.stack([(u-.5)*.215,.086+.010*np.cos((u-.5)*math.pi)+.0*v,(.5-v)*.420],-1);HP.append(plate(bd,'lac','gold',tw=.010,ht=.004,th=.014,gap=.006,gd=.0015,nu=12,nv=16,out=A(0,1,0),back=True,backmat='lining',w='head',name='board'));HP+=gem(A(0,.040,.110),A(0,.05,1),A(0,1,0),.018,.022,'gem','gold','oval',w='head')
    for i in range(9):
        a=(i-4)*.30;d=A(math.sin(a),0,math.cos(a)*1.12)
        HP.append(spike([d*.094+A(0,.012,0),d*.100+A(0,.034,0),d*.096+A(0,.060 if i%2 else .052,0)],.0105,.005,'gold',n=8,ref=d,w='head',prof=lambda t:np.interp(t,[0,.35,1],[.7,1,0])))
    for zz,n_ in((.206,9),(-.206,9)):
        for i in range(n_):
            x=(i-(n_-1)/2)/((n_-1)/2)*.092;L=8 if zz>0 else 10
            for j in range(L):HP.append(ball((x,.078-.0165*j-.004,zz+(.004*math.sin(i*2+j))),.0058,('bead1','bead2','jade')[(i+j)%3],'head',9))
    for s_ in(1,-1):HP.append(tube(cr([(s_*.092,.030,0),(s_*.104,-.040,.018),(s_*.100,-.130,.040),(s_*.090,-.210,.060)],14),.0042,'cloth' if 0 else 'lining',raw_=True,k=6,w='head',flat=.5));HP.append(ball((s_*.090,-.216,.061),.0110,'jade','head',14))
    P+=xf(HP,Mb,hc)
    # ---- phán quan bút khổng lồ: cán sơn son, ngòi lông thấm mực đỏ
    W='@weapon';P+=grip(.30,.0200,'leather','gold',pommel=None);P.append(tube(np.array([[0,-.66,0],[0,.10,0],[0,.74,0]]),.0185,'lac',n=10,k=16,w=W))
    for yy in(-.62,-.40,.24,.46,.68):P.append(lathe([(.0185,-.018),(.0235,-.010),(.0245,0),(.0235,.010),(.0185,.018)],'gold',22,o=(0,yy,0),w=W))
    P.append(lathe([(.0190,.70),(.0300,.73),(.0420,.77),(.0440,.81),(.0380,.84)],'gold',26,w=W));r=np.random.default_rng(5)
    for i in range(70):
        a=i*2.4;k=math.sqrt((i+.5)/70);d=A(math.cos(a),0,math.sin(a));L=.40*(1-.16*k)*r.uniform(.94,1.04);P.append(spike(cr([A(0,.80,0)+d*.034*k,A(0,.80+L*.30,0)+d*.058*k,A(0,.80+L*.66,0)+d*.040*k,A(0,.80+L,0)+d*.004*k],12),.0105,.0060,'brush' if i%5 else 'inkr',n=12,ref=d,w=W,prof=lambda t:np.interp(t,[0,.3,.8,1],[.7,1,.7,0])))
    P.append(spike([[0,1.02,0],[0,1.12,0],[0,1.25,0]],.030,.030,'inkr',n=10,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.4,1],[.6,1,0])));P.append(spike([[0,1.02,0],[0,1.12,0],[0,1.25,0]],.030,.030,'inkr',n=10,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.4,1],[.6,1,0])))
    q=tmask(s=.44,ma='gold',mb='gold',trim='gold',eye='bead1',mood=-1,w=W,seam=False,back=True,brow='gold');xf(q,rotx(-.1),A(0,-.70,.012));P+=q;P.append(ring3(.024,.0055,'gold',20,w=W,o=(0,-.79,0),M=rotx(math.pi/2)))
    ND['weapon']=wnode('R',True)
    # ---- sổ sinh tử mở, lơ lửng bên trái
    W='@book'
    for s_ in(1,-1):
        pg=lambda u,v,s_=s_:np.stack([s_*(.006+.165*u),.012+.045*np.sin(u*2.4)*1.-.030*u,(.5-v)*.250],-1);P.append(plate(pg,'page','gold',tw=.0,ht=0,th=.022,nu=14,nv=8,out=A(0,1,0),back=True,backmat='lac',w=W,name='page',uvs=(1,1)));cv_=lambda u,v,s_=s_:np.stack([s_*(.0+.178*u),-.016+.045*np.sin(u*2.4)-.030*u,(.5-v)*.272],-1);P.append(plate(cv_,'lac','gold',tw=.008,ht=.002,th=.008,nu=12,nv=8,out=A(0,-1,0),back=True,backmat='lac',w=W,name='cover'))
    P.append(spike(cr([(0,.02,-.12),(.02,-.02,-.20),(.03,-.12,-.22),(.02,-.24,-.20)],12),.0100,.002,'lining',n=12,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.9,1],[1,1,.3]),sway=.3));ND['book']=dict(parent='root',at=[.52,1.30,.30],rot=[.62,-.42,0],anim='head',i=1);return P,M,ND
