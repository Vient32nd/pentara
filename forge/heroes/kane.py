from masks import *
SEX='M';LIGHT=('#fff0e0','#ff3a1a','#ffb84a');META=dict(c1='#ff4a2a',c2='#ffcf7a',hh=2.0);BODY=dict(uni=1.10,shoulder=1.42,armT=1.26,chestx=1.22,curlR=70,curlL=64)
def hakamatex(out,N=768):
    r=np.random.default_rng(3);im=np.zeros((N,N,3))+hexf('#15100f');y,x=np.mgrid[0:N,0:N]/N;im*=(.86+.14*np.sin(x*2*math.pi*90))[...,None];G=np.zeros((N,N),np.uint8);s=N/6
    for j in range(7):
        for i in range(7):
            c=(int((i+.5*(j%2))*s),int(j*s*.86));[cv2.circle(G,c,int(s*q),int(255*k),2,cv2.LINE_AA) for q,k in((.42,.55),(.30,.42),(.18,.35))]
    k=(G/255.)[...,None]*np.clip((y-.35)/.4,0,1)[...,None];im=im*(1-k)+hexf('#b3202a')*k;e=y>.955;im[e]=hexf('#d8a24a');e=abs(y-.935)<.006;im[e]=hexf('#d8a24a');cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def flagtex(out,N=768):
    im=np.zeros((N,N//2,3))+hexf('#120c0c');h,w=im.shape[:2];y,x=np.mgrid[0:h,0:w];im*=(.85+.15*np.sin(x*.9))[...,None];c=(w//2,int(h*.30));m=np.zeros((h,w),np.uint8);cv2.circle(m,c,int(w*.33),255,-1,cv2.LINE_AA)
    for i in range(3):cv2.line(m,(int(w*(.16+.15*i)),int(h*.40)),(int(w*(.52+.15*i)),int(h*.17)),0,int(w*.034),cv2.LINE_AA)
    k=(m/255.)[...,None];im=im*(1-k)+hexf('#c4161f')*k;m=np.zeros((h,w),np.uint8);cv2.circle(m,c,int(w*.385),255,max(3,w//90),cv2.LINE_AA)
    for i in range(3):yy=int(h*(.62+.11*i));cv2.fillPoly(m,[np.array([(w//2,yy-int(h*.038)),(w//2+int(w*.17),yy),(w//2,yy+int(h*.038)),(w//2-int(w*.17),yy)])],255,cv2.LINE_AA);cv2.fillPoly(m,[np.array([(w//2,yy-int(h*.018)),(w//2+int(w*.08),yy),(w//2,yy+int(h*.018)),(w//2-int(w*.08),yy)])],0,cv2.LINE_AA)
    cv2.rectangle(m,(int(w*.045),int(h*.022)),(int(w*.955),int(h*.978)),255,max(4,w//60),cv2.LINE_AA);k=(m/255.)[...,None];im=im*(1-k)+hexf('#d8a24a')*k;cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def rows(b,a0,a1,y1,y0,n,off,fl=.0,mat='lace',trim='gold',ov=.012,uvx=9,w=None,nu=46,tw=.0050,pt=0.,k=1.):
    """giáp phiến xếp hàng: mỗi hàng là bản sơn mài đan dây lụa"""
    T=b.torso;P=[];h=(y1-y0)/n
    for i in range(n):
        yt=y1-h*i+ov*.5;yb=y1-h*(i+1)-ov*.5;fn=lambda u,v,yt=yt,yb=yb,i=i:T(lerp(a0,a1,u),lerp(yt,yb-pt*np.sin(u*math.pi)*(i==n-1),v),off+.0065*v+.0022*(n-i)*0+fl*(i+v)/n);P.append(plate(fn,mat,trim,tw=tw,ht=.0022,th=.0046,nu=nu,nv=5,out='y' if a1-a0>300 else ('c',*T(np.array([(a0+a1)/2.]),np.array([y1]),-.10)[0]),w=w or 'body',back=True,backmat='dark',uvs=(uvx,1),name='rows'))
    return P
def kusa(b,a,wd,y0,n,L,off,fl,w='hips',uvx=3):
    """váy giáp: từng chùm phiến treo quanh hông, xòe dần"""
    T=b.torso;P=[];h=L/n
    for i in range(n):
        fn=lambda u,v,i=i:(lambda q,s_:q+nrm(T(np.array([a*1.]),np.array([y0]),.1)[0]-T(np.array([a*1.]),np.array([y0]),0)[0])*s_[...,None])(T(a+(u*2-1)*wd*.5*(1+.06*i),np.full_like(u,y0),off)-np.stack([0*u,(i+v)*h+.006*v,0*u],-1),fl*((i+v)/n)**1.25+.005*v);P.append(plate(fn,'lace','gold',tw=.0050,ht=.0022,th=.0046,nu=14,nv=5,out=T(np.array([a*1.]),np.array([y0]),.1)[0]-T(np.array([a*1.]),np.array([y0]),0)[0],w={'hips':.62,'th'+('L' if a>0 else 'R'):.38} if abs(a)<150 and abs(a)>8 else 'hips',back=True,backmat='dark',uvs=(uvx,1),name='kusa'))
    return P
def oni(f,W='head'):
    """mặt nạ quỷ nửa mặt: mũi khoằm, má nhăn cuộn, miệng gầm lộ nanh vàng, râu bờm trắng"""
    at=facefn(f);P=[];g=lambda x,s:np.exp(-(x/s)**2)
    top=Curve([(-.088,.004),(-.060,-.004),(-.036,-.014),(-.016,.004),(0,.022),(.016,.004),(.036,-.014),(.060,-.004),(.088,.004)]);bot=Curve([(-.084,-.050),(-.066,-.088),(-.038,-.116),(0,-.130),(.038,-.116),(.066,-.088),(.084,-.050)])
    def D_(x,y):
        a=abs(x);d=.034*g(x,.0115)*g(y+.020,.017)*(y>-.052)+.015*g(a-.0145,.0085)*g(y+.028,.009)+.008*g(a-.050,.018)*g(y+.010,.010);d=d+.010*g(a-.046,.016)*g(y+.030,.014);r=np.hypot(a-.030,(y+.052)*1.05);d=d+.0052*np.sin(np.clip(r/.034,0,2.2)*2*math.pi*1.6)*g(r-.030,.022)*smooth(.018,.030,a);return d+.014*g(y+.108,.018)*g(x,.030)
    def fn(u,v):t=top(u);q=bot(u);x=lerp(t[...,0],q[...,0],v);y=lerp(t[...,1],q[...,1],v);return at(x,y,.0095)+(lambda d:np.stack([d*np.sin(x/.085),0*d,d*np.cos(x/.085)],-1))(D_(x,y))
    G=fn(*np.meshgrid(np.linspace(0,1,61),np.linspace(0,1,41)));fs=lambda u,v:np.stack([map_coordinates(G[...,i],[np.clip(v,0,1).ravel()*40,np.clip(u,0,1).ravel()*60],order=1).reshape(np.shape(u)) for i in range(3)],-1)
    P.append(plate(fs,'oni','gold',tw=.0042,ht=.0020,th=.0040,nu=60,nv=36,out=('c',*(f.H+A(0,-.03,0))),w=W,name='oni'))
    pt=lambda x,y,o=0.:(at(np.array([x*1.]),np.array([y*1.]),.0095+o+float(D_(np.array([x*1.]),np.array([y*1.]))[0]))[0])
    # miệng gầm: khoang đen, môi vàng, hai hàng răng và nanh
    a=np.linspace(0,2*math.pi,49);mx=.036*np.sign(np.cos(a))*abs(np.cos(a))**.8;my=-.066+.0185*np.sin(a)-.010*(1-(mx/.036)**2)*0+.012*(mx/.036)**2;P.append(plate(lambda u,v:np.stack([pt(x_*(1-q)*.036/.036,yy) for x_,yy,q in zip((.036*np.sign(np.cos(u*2*math.pi))*abs(np.cos(u*2*math.pi))**.8*(1-v)).ravel(),(-.066+.0185*np.sin(u*2*math.pi)*(1-v)+.012*((np.cos(u*2*math.pi))**2)*(1-v)).ravel(),(0*v).ravel())]).reshape(*np.shape(u),3)+A(0,0,.0012),'dark','dark',tw=0,nu=40,nv=5,out=A(0,0,1),w=W,wall=False))
    P.append(tube(np.array([pt(x,y,.0030) for x,y in zip(mx,my)]),.0040,'gold',raw_=True,k=7,w=W))
    for i in range(9):x=-.0290+.00725*i;yt=-.0505+.010*(x/.036)**2;yb=-.0840+.012*(x/.036)**2;L=.0185 if i in(1,7) else .0110;P.append(spike([pt(x,yt+.004,.0055),pt(x,yt-L*.5,.0085),pt(x,yt-L,.0080)],.0050,.0045,'tooth',n=7,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[1,.95,.1])));L=.0100;P.append(spike([pt(x,yb-.004,.0055),pt(x,yb+L*.5,.0085),pt(x,yb+L,.0080)],.0046,.0042,'tooth',n=7,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[1,.95,.1])))
    for s_ in(1,-1):p=pt(s_*.0265,-.078,.006);P.append(spike(cr([p,p+A(s_*.005,.018,.008),p+A(s_*.003,.040,.012)],10),.0062,.0058,'tooth',n=10,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.3,1],[1,.95,0])))
    return P,pt
def build(b,D):
    f=Face(b,eyeh=.80,browang=.62,low=1.10,tilt=.008,jaw=.002);SK='#2c1a16';Lv=levels(b);T=b.torso;H=f.H;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    P,M=face_parts(f,D,skin=SK,iris='#ff7a12',iris2='#ffe89a',brow='#0c0808',line='#080506',emit=3.4,lips='#6a3a30',blush=.0,contour=.8,shad=.95,shadow='#120808')
    mats(M,b,D,SK,main='#18141a',mainm=.55,mainr=.20,coat=1.,gold='#e8b452',goldr=.18,suit='#120e10',cloth='#1a1212',lining='#a5141e',cape='#7a0f18',gem='#ff3a1a',glow='#ff7a2a',boot='#141012',glove='#1a1012',leather='#2a1410',red=dict(c='#a80f18',metal=.25,rough=.20,coat=1.),oni=dict(c='#b4121a',metal=.25,rough=.24,coat=1.),tooth=dict(c='#f4d48a',metal=.8,rough=.25),dark=dict(c='#050304',rough=.9),cord=dict(c='#c01a24',rough=.55,sheen=.5),rope=dict(c='#e6dcc8',rough=.7),steel='#cdd4e0',hornm=dict(c='#f0c060',metal=1,rough=.16))
    M['lace']=pmat('lace','#ffffff',.18,.34,tex=lacetex(D+'/lace.png'),coat=.5);M['haka']=pmat('haka','#ffffff',0,.62,tex=hakamatex(D+'/haka.png'),sheen=.3);M['flag']=pmat('flag','#ffffff',0,.55,tex=flagtex(D+'/flag.png'),sheen=.3)
    P.append(nothigh(under(b,glove=True),b,.05,.05))
    # ---- mặt nạ quỷ và mũ kabuto
    q,pt=oni(f);P+=q;h=Helm(f,off=.021,pw=2.);P+=hskull(h,y0=.062,mat='metal',trim='gold',ribs=20,rib='gold',rr=.0026,tw=.006)
    P.append(lathe([(.030,-.006),(.026,.004),(.017,.010),(.019,.020),(.010,.030),(0,.032)],'gold',24,o=H+A(0,.192,-.008),w='head'))
    fn=lambda u,v:h(lerp(-84,84,u),np.full_like(u,.066),.004+.004*v)+np.stack([np.sin(lerp(-84,84,u)*D2)*.018*v,-.020*v+.012*v*np.cos((u*2-1)*math.pi/2)**2,np.cos(lerp(-84,84,u)*D2)*.052*v],-1);P.append(plate(fn,'metal','gold',tw=.0060,ht=.0024,th=.0050,nu=40,nv=8,out=A(0,1,.35),back=True,backmat='red',w='head',name='brim'))
    P+=lames(h,[(.066,.026),(.032,-.010),(-.004,-.048),(-.042,-.088),(-.082,-.132)],80,280,'lace','gold',flare=.020,o=.010,back=.004,wk=lambda i:'head',tw=.0050)
    for s_ in(1,-1):
        fn=lambda u,v,s_=s_:h(np.full_like(u,s_*82.),lerp(.068,-.006,v),.012)+np.stack([s_*(.050*u+.010*u*v),.014*u*(1-v),.020*np.sin(u*2.4)+.010*u],-1);P.append(plate(fn,'red','gold',tw=.0070,ht=.0026,th=.0050,nu=10,nv=10,out=A(s_*.3,0,1),back=True,backmat='lace',w='head',name='fuki'));p=h(np.array([s_*82.]),np.array([.034]),.012)[0]+A(s_*.030,.004,.030);P+=gem(p,A(s_*.25,0,1),A(0,1,0),.0095,.0095,'gem','gold','oval',w='head')
        # sừng kuwagata bản rộng, đầu xẻ
        o=H+A(s_*.026,.094,.128);C=cr([o,o+A(s_*.040,.060,.012),o+A(s_*.092,.150,.012),o+A(s_*.126,.262,-.004),o+A(s_*.118,.372,-.030)],34);P.append(spike(C,.034,.0058,'hornm',edge='hornm',n=34,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.10,.45,.80,1],[.42,.62,1.,.74,0])));q_=C[24];P.append(spike(cr([q_-A(s_*.004,.02,0),q_+A(s_*.030,.030,-.004),q_+A(s_*.052,.090,-.014)],14),.0170,.0052,'hornm',edge='hornm',n=14,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.2,1],[.9,1,0])))
        C2=C+A(0,0,.0062);P.append(tube(C2[4:28],.0024,'red',raw_=True,k=5,w='head'))
    o=H+A(0,.108,.146);Mx=rotx(math.pi/2-.22);P.append(lathe([(0,.010),(.030,.009),(.036,.005),(.040,-.002)],'gold',34,o=o,M=Mx,w='head'));P.append(lathe([(0,.0145),(.017,.012),(.023,.007)],'gem',26,o=o,M=Mx,w='head'))
    for i in range(11):
        a=lerp(-118,118,i/10)*D2;d=rotx(-.22)@A(math.sin(a),math.cos(a),0);L=.050 if i%2 else .034;P.append(spike([o+d*.036,o+d*(.036+L*.5),o+d*(.036+L)],.0075,.0042,'gold',n=9,ref=rotx(-.22)@A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.3,1],[1,.85,0])))
    # râu, tóc bờm trắng tràn sau gáy
    hr=Hair(b,f);M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#8a8078','#d8cfc4','#fffaf0',streak=.28));r=np.random.default_rng(5);HH=[]
    for i in range(24):az=lerp(98,262,i/23);p=h(np.array([az]),np.array([-.060]),.016)[0];d=nrm((p-H)*[1,0,1]);L=r.uniform(.46,.74);HH+=hr.clump(cr([p,p+d*.040+A(0,-.05,0),p+d*.070+A(0,-L*.42,-.02),p+d*.085+A(r.uniform(-.03,.03),-L*.78,-.05),p+d*.060+A(r.uniform(-.04,.04),-L,-.06)],22),.0240,2)
    P+=HH
    # ---- giáp thân phiến đan dây, tấm ngực sơn mài
    P+=rows(b,-180,180,cy+.010,wy-.018,5,.020,uvx=11,nu=70);fn=T.patch([(-100,sy-.050),(-56,sy-.012),(-30,sy-.040),(0,sy-.052),(30,sy-.040),(56,sy-.012),(100,sy-.050)],[(-104,cy+.004),(-52,cy-.006),(0,cy-.012),(52,cy-.006),(104,cy+.004)],off=.026);P.append(plate(fn,'metal','gold',tw=.0090,ht=.0034,th=.006,nu=50,nv=16,out='y',w='body',back=True,backmat='dark',name='mune'));P+=filig(fn,baroque(.5,.46,.42,asp=2.2),r=.0026,h=.0100,out='y',w='body')
    fn=T.patch([(100,sy-.050),(140,sy-.004),(180,sy-.018),(220,sy-.004),(260,sy-.050)],[(96,cy+.004),(180,cy-.006),(264,cy+.004)],off=.026);P.append(plate(fn,'metal','gold',tw=.0090,ht=.0034,th=.006,nu=46,nv=12,out='y',w='body',back=True,backmat='dark',name='sena'))
    c=T(np.array([0.]),np.array([cy+.050]),.034)[0];Mx=rotx(math.pi/2-.10);P.append(lathe([(0,.008),(.036,.008),(.044,.004),(.047,-.004)],'gold',36,o=c,M=Mx,w='chest'));P.append(lathe([(0,.0115),(.026,.0105),(.031,.0060)],'red',30,o=c,M=Mx,w='chest'));P+=gem(c+A(0,.001,.012),A(0,.10,1),A(0,1,0),.0120,.0120,'gem','gold','oval',w='chest')
    for s_ in(1,-1):C=T(np.linspace(s_*58,s_*60,3),np.array([sy-.030,sy+.012,sy+.030]),.030);P.append(tube(cr([T(np.array([s_*44.]),np.array([sy-.040]),.034)[0],T(np.array([s_*56.]),np.array([sy+.022]),.030)[0],T(np.array([s_*120.]),np.array([sy+.020]),.032)[0]],16),.0190,'metal',raw_=True,k=8,flat=.35,w='chest'))
    P+=neckguard(b,'metal','gold',h=.044,off=.012,fl=.010,gemm=None)
    # ---- sode: khiên vai năm hàng phiến
    for S in 'LR':
        k=1 if S=='L' else -1;w={'chest':.35,'sh'+S:.65};q,Sh=pauldron(b,[dict(r=(.134,.112,.128),el0=.56,el1=1.02,az=76,pt=.02,flare=.03,nv=6,mat='red',tw=.010),dict(r=(.136,.114,.134),el0=.34,el1=.68,az=78,pt=.02,flare=.03,nv=5,mat='lace',tw=.0060),dict(r=(.136,.118,.138),el0=.12,el1=.46,az=80,pt=.02,flare=.035,nv=5,mat='lace',tw=.0060),dict(r=(.136,.122,.142),el0=-.10,el1=.24,az=82,pt=.02,flare=.04,nv=5,mat='lace',tw=.0060),dict(r=(.134,.128,.146),el0=-.34,el1=.02,az=82,pt=.03,flare=.05,up=.008,nv=6,mat='lace',tw=.0070)],side=S,tilt=13,off=(.006,.006,0));P+=q
        for z in q:
            if z.name in('pauld1','pauld2','pauld3','pauld4'):z.uv=z.uv*np.array([5.,1.])
        for s2 in(-1,1):p=Sh(np.array([s2*46.]),np.array([.80]),(.142,.122,.138))[0];P+=[ring3(.0125,.0036,'gold',16,w=w,o=p,M=align(Sh.X)),tube(cr([p,p-Sh.Y*.050+Sh.X*.030,p-Sh.Y*.110+Sh.X*.034],14),.0062,'cord',raw_=True,k=7,w=w)]
        P+=cuffs(b,S,'ua',((.70,.05),),'red','gold',.006,gemm=None);P+=arm(b,S,claw=.016,spk=0,mat='metal',gemm='gem',flare=.016,rere=True);P+=leg(b,S,mat='metal',knee=True,thigh=True,kspike=.030,heel=.014,point=.6,flare=.014,gemm='gem',cuffmat='red')
    # ---- váy giáp, hakama, dây thừng
    y=hy+.050
    for a in(-24,24,-72,72,-120,120,180):P+=kusa(b,a,43,y-.012,5,.27,.026,.120)
    for a0,a1,y1,o,sd,fl in((106,254,.05,.012,6,.30),(-128,-36,.10,.012,3,.20),(36,128,.10,.012,4,.20)):P+=panel(b,a0,a1,y-.016,y1,wid=1.14,tip=.05,flare=fl,nf=2.8,amp=.018,seed=sd,off=o,nu=36,mat='haka',lin='lining',tw=.0085,full=1.42,lam=.080,back=.12 if a0>100 else 0,shape='flat' if 0 else 'point')
    t=np.linspace(0,1,120)
    for q0 in(0,1,2):a=lerp(-180,180,t);ph=t*22*2*math.pi+q0*2.094;C=T(a,y+.006+.0125*np.sin(ph),.036+.0125*np.cos(ph));P.append(tube(C,.0125,'rope',raw_=True,k=6,w='hips'))
    c=T(np.array([0.]),np.array([y]),.066)[0]
    for s_ in(1,-1):P.append(tube(cr([c,c+A(s_*.045,.030,.014),c+A(s_*.085,.008,.010),c+A(s_*.050,-.022,.012),c+A(0,-.002,.010)],26),.0110,'cord',raw_=True,k=8,w='hips'));P.append(tube(cr([c,c+A(s_*.022,-.07,.020),c+A(s_*.040,-.17,.026),c+A(s_*.034,-.27,.030)],20),.0095,'cord',raw_=True,k=8,w='hips',sway=.4));e=c+A(s_*.034,-.27,.030);P.append(lathe([(0,.012),(.013,.006),(.015,-.010),(.022,-.070),(0,-.074)],'cord',16,o=e,w='hips'));P.append(lathe([(.012,-.006),(.017,0),(.012,.006)],'gold',16,o=e+A(0,-.012,0),w='hips'))
    # ---- vỏ đao bên hông trái và cờ trận sau lưng
    p=T(np.array([78.]),np.array([y+.010]),.075)[0]
    for i,(L,dy) in enumerate(((.98,0),(.62,.034))):C=cr([p+A(.010+.02*i,dy+.02,.24),p+A(.014+.02*i,dy,.0),p+A(.030+.02*i,dy-.10*L,-.36*L),p+A(.050+.02*i,dy-.22*L,-.74*L)],26);P.append(tube(C,.0185-.002*i,'metal' if i==0 else 'red',raw_=True,k=10,flat=1.35,w='hips'));P+=[lathe([(.016,-.010),(.025,-.006),(.025,.006),(.016,.010)],'gold',18,o=C[j],M=align(C[j+1]-C[j]),w='hips') for j in(2,9,24)]
    for s_ in(1,-1):
        o=T(np.array([s_*158.]),np.array([cy+.02]),.060)[0];d=nrm(A(s_*.40,1,-.22));P.append(tube(np.array([o-d*.16,o+d*.62,o+d*1.12]),.0095,'metal',n=10,k=8,w='chest'));e=o+d*1.10;P.append(lathe([(0,.040),(.012,.026),(.016,.010),(.011,-.006)],'gold',16,o=e,M=align(d),w='chest'));xd=nrm(A(s_*1,-.02,-.16));P.append(tube(np.array([e-d*.02,e-d*.02+xd*.222]),.0070,'metal',n=4,k=7,w='chest'))
        fl_=lambda u,v,e=e,d=d,xd=xd,s_=s_:e-d*.030+xd*(u*.205+.012)[...,None]-nrm(d*.96+A(0,.05,0))*(v*.66)[...,None]+A(0,0,-1)*(.030*np.sin(u*3.2+v*5.5)*v)[...,None];sw_=lambda u,v:np.clip(v*.6+u*.3,0,1)*.55;P.append(plate(fl_,'flag','gold',tw=.0030,ht=.0008,th=.0022,nu=14,nv=26,out=A(0,.05,1),w='chest',name='flag',sway=sw_));P.append(plate(lambda u,v,fl_=fl_:fl_(u,v)-A(0,0,.0006),'flag','gold',tw=.0030,ht=.0008,th=.0022,nu=14,nv=26,out=A(0,-.05,-1),w='chest',name='flag',sway=sw_))
    # ---- đạo cụ chiêu thức: mặt nạ quỷ lớn có sừng, cờ trận cắm đất (ẩn)
    q,_=oni(f,'@onim')
    for s_ in(1,-1):o=H+A(s_*.044,.030,.080);q.append(spike(cr([o,o+A(s_*.022,.040,.020),o+A(s_*.052,.110,.012),o+A(s_*.050,.180,-.020)],22),.0190,.0170,'hornm',edge='hornm',n=22,ref=A(0,.2,1),w='@onim',prof=lambda t:np.interp(t,[0,.15,.6,1],[.8,1,.6,0])));C=facefn(f)(s_*np.linspace(.012,.062,16),.012+.022*np.linspace(0,1,16),.010);q.append(tube(C,.0095,'glow',raw_=True,k=8,flat=.5,w='@onim',taper=lambda t:np.interp(t,[0,.3,1],[.4,1,.1])));q.append(tube(C+A(0,.016,.004),.0100,'red',raw_=True,k=8,w='@onim',taper=lambda t:np.interp(t,[0,.3,1],[.6,1,.3])))
    xf(q,None,-(H+A(0,-.02,.06)));P+=q
    W='@bann';P.append(tube(np.array([[0,-.35,0],[0,1.4,0],[0,3.05,0]]),.028,'metal',n=14,k=9,w=W));P.append(lathe([(0,.14),(.036,.10),(.050,.04),(.034,-.02),(.028,-.05)],'gold',20,o=(0,3.06,0),w=W));P.append(tube(np.array([[-.02,2.96,0],[.86,2.92,0]]),.020,'metal',n=4,k=8,w=W));P.append(ball((.87,2.92,0),.036,'gold',W,12))
    fl2=lambda u,v:np.stack([.036+u*.80,2.92-.04*u-v*1.92,.075*np.sin(u*3.4+v*5.2)*(.25+v)],-1);P.append(plate(fl2,'flag','gold',tw=.0085,ht=.002,th=.006,nu=16,nv=34,out=A(0,0,1),w=W,name='bann'));P.append(plate(lambda u,v:fl2(u,v)-A(0,0,.002),'flag','gold',tw=.0085,ht=.002,th=.006,nu=16,nv=34,out=A(0,0,-1),w=W,name='bann'))
    for n in('onim','bann'):ND[n]=dict(parent='root',at=[0,0,0],hide=1)
    # ---- trường đao: lưỡi cong dài, rãnh than hồng
    P+=sword(1.26,.044,'kat',trim='gold',g=.36,curve=.17,handle='cord',pom=None);W='@weapon';t=np.linspace(0,1,24);y0=.36*.45+.012;P.append(tube(np.stack([0*t,y0+.05+1.12*t,-.17*((.04+.89*t))**2-.0045],1),.0034,'glow',raw_=True,k=5,w=W))
    for i in range(5):yy=-.12+.055*i;P+=gem(A(0,yy,.017),A(0,0,1),A(0,1,0),.0052,.0075,'gold','gold','rhomb',w=W)
    P.append(tube(cr([(0,-.17,0),(.020,-.24,.01),(.010,-.33,.02),(.026,-.42,.02)],16),.0070,'cord',raw_=True,k=7,w=W,sway=.4));P.append(lathe([(0,.012),(.011,.006),(.013,-.010),(.019,-.066),(0,-.070)],'cord',14,o=(.026,-.42,.02),w=W));ND['weapon']=wnode('R',False);return P,M,ND
