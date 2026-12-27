from modern import *
SEX='M';LIGHT=('#f4f8ff','#3a9aff','#5affe8');META=dict(c1='#4ab8ff',c2='#ffd05a');BODY=dict(uni=1.035,shoulder=1.27,armT=1.08,chestx=1.07,curlR=64,curlL=26)
def idtex(out):
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(256,384),(244,247,252));d=ImageDraw.Draw(im);d.rectangle([0,0,256,92],fill=(18,58,120));d.rectangle([0,92,256,100],fill=(240,190,70));d.ellipse([20,18,76,74],outline=(240,190,70),width=6);d.line([(52,30),(46,34),(48,60),(42,64)],fill=(120,220,255),width=6);d.rectangle([92,30,232,42],fill=(240,244,255));d.rectangle([92,54,196,62],fill=(150,180,230));d.rounded_rectangle([64,120,192,262],10,fill=(196,212,236));d.ellipse([100,140,156,200],fill=(40,44,60));d.pieslice([76,196,180,300],180,360,fill=(250,250,255));d.rectangle([64,248,192,262],fill=(244,247,252));d.rectangle([40,280,216,294],fill=(40,60,100));d.rectangle([70,304,186,312],fill=(150,164,190));r=np.random.default_rng(3);x=40
    while x<216:w=int(r.integers(2,7));d.rectangle([x,328,x+w,364],fill=(20,24,34));x+=w+int(r.integers(2,6))
    im.save(out);return out
def build(b,D):
    f=Face(b,eyeh=.76,browang=.30,low=1.12,tilt=.003,jaw=.0010,browth=1.6);SK='#efc6a6';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    def tired(col,x,y,z,ax,fr,mix,mul):
        k=np.exp(-((ax-.036)/.022)**2-((y+.004)/.0085)**2)*.30*(z>0);return col*(1-k[...,None]*np.array([.30,.42,.34]))
    P,M=face_parts(f,D,skin=SK,iris='#3a86d8',iris2='#bfe6ff',brow='#15171e',line='#0c0c12',emit=1.0,lips='#c07a6a',blush=.10,contour=.36,fn=tired)
    mats(M,b,D,SK,main='#8a96a8',mainm=.95,mainr=.24,coat=.5,gold='#f0bc50',goldr=.20,suit='#1c2434',cloth='#1c3a74',lining='#2a5ab0',cape='#12203c',gem='#3ab8ff',glow='#5ad0ff',boot='#1a1e28',glove=SK,leather='#2a1c14',shirt=dict(c='#f4f6fa',rough=.62,sheen=.35,bump=.12,bscale=900),jean2=dict(c='#6c8fc0',rough=.8,sheen=.2),stitch=dict(c='#d89a48',rough=.6),frame=dict(c='#0c0e14',metal=.5,rough=.18,coat=1.),shoe=dict(c='#1c2230',rough=.55,sheen=.2),sole=dict(c='#f2f4f8',rough=.5),bag=dict(c='#141a28',rough=.62,sheen=.25,bump=.3,bscale=600),bag2=dict(c='#1e4a8a',rough=.6,sheen=.25),paper=dict(c='#1a4a9a',rough=.6),band=dict(c='#1c4a9c',rough=.55,sheen=.2),btn=dict(c='#cfd6e2',metal=.3,rough=.2,coat=1.),scr=dict(c='#9ae8ff',rough=.2,emit=2.2,ec='#4ac8ff'),ruler=dict(c='#4a86c8',metal=.35,rough=.22,coat=1.))
    M['jean']=pmat('jean','#ffffff',0,.78,tex=denim(D+'/jean.png'),sheen=.15);M['lens']=pmat('lens','#fff',0,.05,tex=lenstex(D+'/lens.png'),alpha=True,vcol=False);M['idc']=pmat('idc','#fff',0,.3,tex=idtex(D+'/idc.png'),coat=.6,vcol=False)
    P.append(under(b,glove=False,extra=lambda y,x,z,k:'bodyskin' if k[:2] in('ha','el') or (k in('chest','neck') and x<.060 and y>sy-.005 and z>0) else 'jean' if y<hy+.05 and k[:2] in('hi','th','kn') else 'shoe' if k[:2]=='fo' else 'shirt' if y>hy-.02 else 'jean'))
    # ---- sơ mi trắng: thân, nẹp cúc, túi ngực, cổ áo, tay xắn
    q,sg=shirt(b,'shirt',low=.030);P+=q;C=[T(np.array([.0]),np.array([y]),.0)[0] for y in np.linspace(sy+.016,hy+.036,26)];fr=lambda y,x,o=.021:T(np.array([x/.115/D2]),np.array([y]),o+.018*math.exp(-((y-(hy+.085))/.045)**2))[0]
    P.append(plate(lambda u,v:np.stack([T(lerp(-6.2,6.2,u),lerp(sy+.012,hy+.034,v),.0205+.0185*np.exp(-((v-.84)/.11)**2)-.006*smooth(.93,1,v)+.0012*np.sin(v*50))[...,i] for i in range(3)],-1),'shirt','shirt',tw=0,th=.0026,nu=8,nv=26,out=A(0,0,1),back=True,backmat='shirt',w='body',name='placket'))
    for i in range(6):y=lerp(sy-.012,hy+.070,i/5);p=fr(y,0,.0252);P.append(lathe([(0,.0022),(.0058,.0018),(.0062,0),(0,-.001)],'btn',14,o=p,M=rotx(math.pi/2),w='body'))
    pk=lambda u,v:T(lerp(17,43,u),lerp(cy+.052,cy-.030,v)-.012*(1-abs(u*2-1))*smooth(.8,1,v),.0225+.004*np.sin(v*math.pi)*np.sin(u*math.pi));P.append(plate(pk,'shirt','shirt',tw=.004,ht=.0012,th=.0026,nu=14,nv=12,out='y',back=True,backmat='shirt',w='body',name='pocket'));P.append(tube(np.array([pk(np.array([u]),np.array([.12]))[0]+A(0,0,.002) for u in np.linspace(.03,.97,10)]),.0012,'btn',raw_=True,k=4,w='body'))
    p=pk(np.array([.5]),np.array([.52]))[0];n=nrm(p-A(0,p[1],T.b.j['chest'][2] if hasattr(T,'b') else 0));P+=emblem(p+n*.004,n,A(0,1,0),.0245,'body','gold','glow','band')
    for x in(.0,.012):q0=pk(np.array([.80+x*6]),np.array([-.10]))[0];P.append(tube(np.array([q0+A(0,.020,.004),q0+A(0,-.030,.002)]),.0030,'frame' if x else 'band',n=3,k=6,w='body'))
    ny=Lv['neck']
    def col(u,v):
        a=lerp(9.,351.,u);fr_=np.exp(-((np.minimum(a,360-a)-10)/22.)**2);y0=np.interp(np.minimum(a,360-a),[0,30,80,130,180],[sy+.030,sy+.052,sy+.074,sy+.084,sy+.088]);h=.030;up=np.minimum(v/.34,1);dn=np.clip((v-.34)/.66,0,1);y=y0+h*up-(h+.002+.036*fr_)*dn;o=.0080+.0040*np.sin(up*1.5)+.0135*dn**.8+.007*fr_*dn;return T(a,np.minimum(y,sy+.13),o)+np.stack([0*a,0*a,.010*fr_*dn],-1)
    P.append(plate(col,'shirt','shirt',tw=0,th=.0030,nu=54,nv=14,out=('c',0,sy+.04,-.01),back=True,backmat='shirt',w='chest',name='shirtcollar',tone=lambda u,v:.80+.24*smooth(.3,.6,v)))
    for S in 'LR':
        P.append(limbcloth(b,S,'ua',-.10,1.03,.0150,'shirt',seed=1+(S=='R'),amp=.0044,nu=36,nv=30,taper=lambda v:.55+.75*smooth(0,.35,v)));F_=b.limbs['fa'+S]
        for i,(t,r_) in enumerate(((.03,.0155),(.095,.0165),(.155,.0150))):a=np.linspace(0,360,33);C=F_(a,np.full(33,t)+.012*np.sin(a*D2*2+i),.013+.002*i);P.append(tube(C,r_,'shirt',raw_=True,k=9,flat=.62,w='body'))
        P+=jeans(b,S,seed=2+(S=='R'));P+=sneaker(b,S)
    # ---- dây nịt da, dây đeo thẻ
    P+=belt(b,'leather','gold',gemm=None,h=.034,y=hy+.034,off=.020);p=T(np.array([0.]),np.array([hy+.034]),.032)[0];P.append(plate(lambda u,v:np.stack([(u-.5)*.052,(.5-v)*.038,0*u],-1)+p,'metal','gold',tw=.006,ht=.003,th=.005,nu=6,nv=5,out=A(0,0,1),back=True,backmat='metal',w='hips',name='buckle'))
    yc=cy-.085
    for s_ in(1,-1):
        L=[(s_*96,sy+.070,.018),(s_*70,sy+.056,.022),(s_*46,sy+.030,.026),(s_*28,cy+.075,.030),(s_*13,cy+.0,.034),(s_*2.,yc+.040,.040)];C=cr([T(np.array([a]),np.array([y]),o)[0] for a,y,o in L],24);P.append(tube(C,.0082,'band',raw_=True,k=6,flat=.22,w='body'))
    p=T(np.array([0.]),np.array([yc]),.042)[0];P.append(ring3(.0075,.0020,'metal',16,w='body',o=p+A(0,.044,0)));w_,h_=.030,.043;V=np.array([(-w_,-h_,.002),(w_,-h_,.002),(w_,h_,.002),(-w_,h_,.002),(w_,-h_,-.002),(-w_,-h_,-.002),(-w_,h_,-.002),(w_,h_,-.002)])+p+A(0,-.008,0);P.append(Part(V,np.array([[0,1,2],[0,2,3],[4,5,6],[4,6,7]]),'idc',np.array([(0,0),(1,0),(1,1),(0,1)]*2,float),'body'));P.append(tube(np.vstack([V[:4],V[:1]]),.0018,'btn',raw_=True,k=5,w='body'))
    # ---- tóc đen rối, mái chẻ
    P.append(vhair(b,f,D,('#06070c','#151a28','#3c4c70'),grow=1.05));M['hair']=hair_mat('hair',D+'/hair.png');HH=[]
    P+=HH;P+=glasses(b,f)
    # ---- đồng hồ tay trái, găng máy tay phải
    F_=b.limbs['faL'];a=np.linspace(0,360,33);P.append(tube(F_(a,np.full(33,.88),.0045),.0085,'frame',raw_=True,k=7,flat=.42,w='elL'));p=F_(np.array([90.]),np.array([.88]),.012)[0];n=nrm(p-(F_.a+F_.d*.88));P.append(lathe([(0,.005),(.0150,.0045),(.0170,.001),(.0165,-.004),(0,-.004)],'frame',22,o=p,M=align(n)@rotx(math.pi/2) if 0 else np.stack([nrm(np.cross(n,F_.x)),n,F_.x],1),w='elL'));P.append(lathe([(0,.0062),(.0128,.0058),(.0128,.0050),(0,.0050)],'scr',20,o=p,M=np.stack([nrm(np.cross(n,F_.x)),n,F_.x],1),w='elL'))
    P+=cuffs(b,'R','fa',((.62,.05),(.90,.04)),'metal','gold',.008,gemm='gem');F_=b.limbs['faR'];P.append(plate(lambda u,v:F_(lerp(48,132,u),lerp(.60,.92,v),.0130+.003*np.sin(np.clip(u,0,1)*math.pi)),'metal','gold',tw=.005,ht=.002,th=.004,nu=12,nv=14,out=('c',*(F_.a+F_.d*.75)),back=True,backmat='dark',w='elR',name='gaunt'));P.append(plate(lambda u,v:F_(lerp(62,118,u),lerp(.66,.86,v),.0180),'scr','frame',tw=.003,ht=.001,th=.002,nu=8,nv=10,out=('c',*(F_.a+F_.d*.75)),back=True,backmat='dark',w='elR',name='screen'))
    # ---- ba lô, quai đeo, ống bản vẽ
    zb=float(T(np.array([180.]),np.array([cy-.02]),0)[0][2])-.098;o=A(0,cy-.050,zb);P.append(sculpt(lambda x,y,z:rbox(x,y,z*(1+.25*(y+.2)),(.148,.205,.080),.050),(-.17,-.23,-.12),(.17,.23,.12),.0125,'bag','chest',o));P.append(sculpt(lambda x,y,z:rbox(x,y,z,(.112,.085,.034),.026),(-.13,-.10,-.05),(.13,.10,.05),.0095,'bag2','chest',o+A(0,-.095,-.080)))
    P.append(tube(cr([o+A(-.105,-.055,-.112),o+A(0,-.045,-.118),o+A(.105,-.055,-.112)],12),.0032,'gold',raw_=True,k=5,w='chest'));P.append(tube(cr([o+A(-.146,-.10,-.02),o+A(-.140,.13,-.045),o+A(0,.196,-.050),o+A(.140,.13,-.045),o+A(.146,-.10,-.02)],30),.0030,'gold',raw_=True,k=5,w='chest'));P+=emblem(o+A(0,.070,-.076),A(0,.10,-1),A(0,1,0),.060,'chest','gold','glow','band')
    for s_ in(1,-1):
        L=[(s_*150,sy+.050,.022),(s_*96,sy+.066,.020),(s_*62,sy+.036,.024),(s_*47,cy+.040,.030),(s_*50,cy-.070,.034),(s_*72,cy-.150,.030),(s_*120,cy-.175,.030)];C=cr([T(np.array([a]),np.array([y]),q)[0] for a,y,q in L],34);P.append(tube(C,.0200,'bag',raw_=True,k=9,flat=.30,w='chest'));P.append(tube(C+nrm(A(0,0,1))*.0055,.0026,'band',raw_=True,k=5,w='chest'))
    d=nrm(A(.42,1,-.10));c=o+A(.030,.150,.012);P.append(lathe([(0,-.02),(.026,-.02),(.026,.40),(.0265,.402),(.0200,.404),(.0195,.39),(0,.39)],'paper',22,o=c,M=np.stack([nrm(np.cross(d,A(0,0,1))),d,nrm(np.cross(nrm(np.cross(d,A(0,0,1))),d))],1),w='chest'));
    for t in(.10,.33):P.append(ring3(.0270,.0040,'gold',26,w='chest',o=c+d*t,M=np.stack([nrm(np.cross(d,A(0,0,1))),d,nrm(np.cross(nrm(np.cross(d,A(0,0,1))),d))],1)@rotx(math.pi/2)))
    # ---- thước chữ T khổng lồ: đầu búa mang phù hiệu, vạch chia phát sáng
    W='@weapon';P+=grip(.30,.0185,'leather','gold',pommel='gem');P.append(plate(lambda u,v:np.stack([(u-.5)*(.072+.0*v),lerp(.17,1.06,v),0*u+.0055],-1),'ruler','metal',tw=.006,ht=.002,th=.011,nu=6,nv=30,out=A(0,0,1),back=True,backmat='ruler',w=W,name='rule'))
    for i in range(33):
        y=.205+.025*i;L=.030 if i%5==0 else .016
        for sz in(1,-1):P.append(tube(np.array([[-.0345,y,sz*.0075],[-.0345+L,y,sz*.0075]]),.0016 if i%5==0 else .0011,'glow',n=2,k=4,w=W))
    P.append(sculpt(lambda x,y,z:smin(rbox(x,y,z,(.215,.040,.024),.014),rbox(x,y,z,(.074,.064,.030),.016),.012),(-.24,-.08,-.045),(.24,.08,.045),.0085,'metal',W,(0,1.10,0)))
    for s_ in(1,-1):
        P.append(sculpt(lambda x,y,z:rbox(x,y,z,(.026,.052,.034),.012),(-.04,-.065,-.045),(.04,.065,.045),.0075,'gold',W,(s_*.205,1.10,0)));P+=emblem((0,1.10,s_*.031),(0,0,s_),(0,1,0),.056,W,'gold','glow','band');P.append(tube(np.array([[-.165,1.10,s_*.0250],[-.085,1.10,s_*.0250]]),.0040,'glow',n=3,k=5,w=W));P.append(tube(np.array([[.165,1.10,s_*.0250],[.085,1.10,s_*.0250]]),.0040,'glow',n=3,k=5,w=W))
    ND['weapon']=wnode('R',True)
    # ---- ký hiệu toán học bay quanh người
    W='@holo'
    for i,(k,s) in enumerate((('int_',.075),('sig',.056),('pi',.054),('inf',.060),('rt',.056),('lam',.054))):a=i/6*2*math.pi;P+=sym(k,s,'glow',.095,W,roty(a),(math.sin(a)*.62,.08*math.sin(i*2.1),math.cos(a)*.62))
    ND['holo']=dict(parent='root',at=[0,1.26,0],anim='wheel',a=1,sp=.42,wob=.06);return P,M,ND
