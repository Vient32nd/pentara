from common import *
SEX='M';LIGHT=('#ffe8ff','#ff3df2','#7a5bff');META=dict(c1='#ff3df2',c2='#8a5bff');BODY=dict(curlR=60)
def eye3(c,n,up,rx,ry,W,trim='gold',ball='eyeball',lid='metal',claws=0,lash=0):
    """con mắt phép: mi vàng hình hạnh nhân + nhãn cầu"""
    c=np.asarray(c,float);n=nrm(np.asarray(n,float));u=np.asarray(up,float);u=nrm(u-(u@n)*n);s=np.cross(u,n);out=[];r=rx*.62;a=np.linspace(0,math.pi*2,17 if LOD_()<1 else 25);e=np.linspace(0,math.pi/2,7 if LOD_()<1 else 10);V=np.array([[s*math.sin(t)*math.cos(q)+u*math.sin(t)*math.sin(q)+n*math.cos(t) for q in a] for t in e])*r+c-n*r*.35;uv=np.array([[(.5+.5*math.sin(t)*math.cos(q)*.98,.5+.5*math.sin(t)*math.sin(q)*.98) for q in a] for t in e]);k=len(a);I=np.arange(len(e)*k).reshape(len(e),k);a_,b_,c_,d_=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];t=np.concatenate([np.stack([a_,d_,c_],-1).reshape(-1,3),np.stack([a_,c_,b_],-1).reshape(-1,3)]);v=V.reshape(-1,3);nn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    if (nn@n).sum()<0:t=t[:,::-1]
    out.append(Part(v,t,ball,uv.reshape(-1,2),W))
    x=np.linspace(-1,1,17);up_=c+s*(x*rx*1.12)[:,None]+u*(ry*(1-abs(x)**1.8))[:,None]+n*(r*.42*(1-x**2))[:,None];lo=c+s*(x*rx*1.12)[:,None]-u*(ry*.86*(1-abs(x)**1.8))[:,None]+n*(r*.38*(1-x**2))[:,None]
    for C in(up_,lo):out.append(tube(C,max(.0018,rx*.11),trim,raw_=True,k=6,taper=lambda t:.35+.65*np.sin(t*math.pi)**.6,w=W))
    if lash:
        for q in np.linspace(-.8,.8,lash):
            i=(q+1)/2*16;p=up_[int(i)];out.append(spike([p,p+u*ry*.45+s*q*rx*.25,p+u*ry*.95+s*q*rx*.6],rx*.075,rx*.05,trim,n=6,ref=n,w=W))
    return out
def eyetex(out,c='#ff3df2',c2='#ffd0fa'):
    N=256;Y,X=np.mgrid[0:N,0:N];u=(X+.5)/N*2-1;v=(Y+.5)/N*2-1;r=np.hypot(u,v);th=np.arctan2(v,u);w=np.array([.97,.92,.96]);im=np.ones((N,N,3))*w;ve=np.clip(np.sin(th*17+np.sin(r*9)*2)-.90,0,1)*8*smooth(.5,.95,r);im=im*(1-ve[...,None]*[.0,.55,.35]);C,L=hexf(c),hexf(c2);R=.62;q=np.clip(r/R,0,1);fib=.5+.5*np.sin(th*31+q*4)*.6+.2*np.sin(th*73);ir=C*(.35+.75*q[...,None])*(.75+.5*fib[...,None]);ir=ir+(L-ir)*(np.exp(-((q-.42)/.12)**2)*.75)[...,None];ir=ir*(1-smooth(.82,1.,q)[...,None]*.85);m=smooth(R+.01,R-.01,r)[...,None];im=im*(1-m)+ir*m;p=smooth(1.06,.94,np.hypot(u/.075,v/.44))[...,None];im=im*(1-p)+np.array([.03,.0,.05])*p;h=smooth(1.1,.8,np.hypot((u+.22)/.10,(v+.24)/.085))[...,None];im=np.clip(im+h,0,1);cv2.imwrite(out,(im[:,:,::-1]*255).astype(np.uint8));return out
def build(b,D):
    f=Face(b,eyeh=.72,browang=.35,low=1.18,tilt=.0065,smile=.2);SK='#d9c6dc';Lv=levels(b);T=b.torso;H=f.H
    def tat(col,x,y,z,ax,fr,mix,mul):
        k=smooth(.0016,.0006,abs(ax-(.030+.010*np.sin((y+.06)*70)*1.0)))*smooth(-.045,-.03,y)*smooth(.04,.03,y);col=mix(np.array([.62,.10,.62]),.85*k)
        k=smooth(.0014,.0005,abs(ax-.0))*smooth(-.062,-.05,y)*smooth(-.028,-.034,y);col=col*(1-(k*fr)[...,None])+np.array([.62,.10,.62])*(k*fr)[...,None];return col
    P,M=face_parts(f,D,skin=SK,iris='#ff30e8',iris2='#ffd8ff',brow='#4a3a66',line='#1a0826',pupil='slit',emit=1.6,lips='#7a4070',shad=.9,shadow='#5a1a7a',blush=.0,contour=.66,warm=[.66,.46,.70],fn=tat)
    mats(M,b,D,SK,main='#4a148a',mainr=.30,coat=.5,gold='#e8a848',suit='#150c26',cloth='#3a1080',lining='#7a1070',cape='#1c0c3c',gem='#ff30e8',glow='#ff5af4',boot='#140b22',glove='#1a1030',leather='#2a1640',eyeball=dict(c='#ffffff',rough=.08,tex=eyetex(D+'/eyeball.png'),coat=1,emit=.0,vcol=False))
    M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#8d84ac','#d8d0ea','#ffffff'))
    P.append(nothigh(under(b),b));P+=chest(b,ab=4,gemm=None,pk='s',fil=True)
    p=T(np.array([0.]),np.array([Lv['chest']+.028]),.036)[0];P+=eye3(p,A(0,.12,1),A(0,1,0),.040,.026,'chest',lash=7)
    P+=neckguard(b,'metal','gold',h=.034);P+=belt(b,'leather','gold',gemm=None,size=(.03,.026));c=T(np.array([0.]),np.array([Lv['hip']+.030]),.024)[0];P+=[lathe([(0,-.006),(.036,-.005),(.040,.001),(.036,.007),(0,.006)],'gold',30,o=c,M=rotx(math.pi/2),w='hips')];P+=eye3(c+A(0,0,.008),A(0,0,1),A(0,1,0),.026,.017,'hips')
    # mũ trùm nhọn + khăn vai
    hd,_=hood(b,f,'cape','lining','gold',r=(.112,.152,.136),y=.084,z=-.016,open_=58,tail=.09,peak=.024);P+=hd;m,mf=mantle(b,L=.20,n=8,tip=.07,mat='cape',lin='lining',off=.030,flare=.05,a0=34,fil=[c for i in range(8) for c in baroque((i+.5)/8,.66,.20,asp=7.,kind='pal')]);P+=m
    # con mắt thứ ba trên trán
    at=facefn(f);e=at(np.array([.0]),np.array([.108]),.004)[0];P+=eye3(e,A(0,.12,1),A(1,0,0),.0185,.0130,'head',lash=5)
    q=at(np.linspace(-.075,.075,15),.112+.018*np.cos(np.linspace(-math.pi,math.pi,15)),.0045);P.append(tube(q,.0022,'gold',raw_=True,k=6,w='head'))
    # vài lọn tóc trắng buông trong mũ
    h=Hair(b,f);h.obstacle([q for q in P if q.name in('pec','gorget')])
    P+=hoodhair(h,H,.25)
    for S in 'LR':
        q,Sh=pauldron(b,[dict(r=(.150,.118,.124),el0=.55,el1=1.06,az=76,pt=.18,flare=.06,nv=7),dict(r=(.146,.134,.142),el0=-.02,el1=.72,az=88,pt=.24,flare=.10,up=.045,nv=11,tw=.011,fil=baroque(.5,.60,.30,asp=1.8),fr=.0025)],side=S,tilt=12,off=(0,.030,0));P+=q;k=Sh.k;w={'chest':.45,'sh'+S:.55};p=Sh(np.array([0.]),np.array([.34]),(.146,.134,.142))[0]+Sh.X*.014+Sh.Y*.014;d=nrm(Sh.X*.85+Sh.Y*.6);P+=eye3(p,d,A(0,0,1),.034,.022,w,lash=5)
        for az,L in((-42,.15),(42,.15)):p=Sh(np.array([az*1.]),np.array([.40]),(.146,.134,.142))[0];d=nrm(Sh.X*.8+Sh.Y*.7+Sh.Z*math.sin(az*D2)*.9);P.append(spike([p-d*.01,p+d*L*.5,p+d*L*.9+Sh.Y*.05],.014,.010,'metal',edge='gold',n=12,ref=Sh.Z,w=w))
        P+=bagsleeve(b,S,t0=.0,L=.255,D=.39,wd=.070,mat='cape',lin='lining',seed=2,pw=1.7)[0];P+=arm(b,S,claw=.030,spk=0,rere=False,gemm='gem',flare=.006);P+=leg(b,S,kspike=0,knee=False,thigh=False,fil=True)
    y=Lv['hip']+.020;P+=panel(b,-22,22,y,.13,wid=1.10,tip=.14,flare=.14,nf=1.2,amp=.008,off=.030,seed=3,mat='cloth',lin='lining',nu=16)
    d=A(0,0,1)
    for i in range(3):
        yy=y-.17-.21*i;z=T(np.array([0.]),np.array([y]),.030)[0][2]+.14*(y-yy)*1.0;P+=[q for q in setw(eye3(A(0,yy,z+.012+.012*i),A(0,.12,1),A(0,1,0),.030,.020,'hips'),lambda v:b.skirt(v,y))]
    for s_ in(1,-1):
        P+=panel(b,min(s_*20,s_*96),max(s_*20,s_*96),y+.002,.12,wid=1.16,tip=.16,flare=.34,nf=2.4,amp=.016,seed=4,off=.024,nu=24,mat='cape',lin='lining',shape='slant',side=-s_);P+=panel(b,min(s_*90,s_*182),max(s_*90,s_*182),y,.07,wid=1.2,tip=.12,flare=.46,back=.16,nf=3,amp=.020,seed=9,off=.020,nu=26,mat='cape',lin='lining',shape='slant',side=s_);P+=tasset(b,s_*52,y+.030,L=.25,wd=17,off=.036,gemm='gem')
    cp,_=cape(b,tip=.14,n=5,y1=.08,flare=.48,mat='cape',lin='lining');P+=cp
    # ---- vành vạn nhãn sau lưng
    W='@halo';P+=[ringplate(.300,.335,mat='metal',w=W),ring3(.355,.0055,'gold',90,w=W),ring3(.270,.0040,'glow',90,w=W)]
    for i in range(9):
        a=i/9*2*math.pi;d=A(math.sin(a),math.cos(a),0);P+=eye3(d*.352+A(0,0,.014),A(0,0,1),A(d[1],-d[0],0)*0+d,.034,.022,W);P.append(spike([d*.375,d*.43,d*.50],.014,.007,'gold',n=8,ref=A(0,0,1),w=W))
        a2=(i+.5)/9*2*math.pi;d=A(math.sin(a2),math.cos(a2),0);P.append(spike([d*.345,d*.385,d*.425],.010,.006,'metal',edge='gold',n=7,ref=A(0,0,1),w=W))
    # ---- trượng nhãn
    st,y1=staff(1.78,.0125,'metal','gold',base=.44,rings=5);P+=st;W='@weapon';o=A(0,y1+.115,0)
    for s_ in(1,-1):
        P.append(spike([A(0,y1-.01,0),o+A(s_*.085,-.075,0),o+A(s_*.115,.02,0),o+A(s_*.070,.115,0),o+A(s_*.012,.190,0)],.014,.011,'gold',n=22,ref=A(0,0,1),prof=lambda t:np.interp(t,[0,.3,1],[.8,1,.1]),w=W))
        for q,L in((.35,.07),(.62,.06)):p=o+A(s_*.108,-.05+q*.12,0);P.append(spike([p,p+A(s_*.035,.010,0),p+A(s_*L,.045,0)],.009,.007,'gold',n=7,ref=A(0,0,1),w=W))
    for z in(1,-1):P+=eye3(o+A(0,0,.006*z),A(0,0,z),A(0,1,0),.066,.044,W)
    for i in range(3):
        P+=eye3(A(0,0,0),A(0,0,1),A(0,1,0),.074,.050,f'@orb{i}',lash=5)
        for s_ in(1,-1):P.append(spike([A(s_*.082,0,-.01),A(s_*.13,.012,-.03),A(s_*.185,-.004,-.06)],.020,.010,'metal',edge='gold',n=10,ref=A(0,0,1),w=f'@orb{i}'))
        P.append(spike([A(0,-.040,0),A(0,-.09,0),A(0,-.16,0)],.014,.010,'gold',n=8,ref=A(0,0,1),w=f'@orb{i}'))
    pv=[0,Lv['chest']+.26,-.165];return P,M,dict(**{f'orb{i}':dict(parent='root',anim='orbit',i=i,n=3,r=1.08,y=1.62,sp=.5) for i in range(3)},halo=dict(parent='chest',pivot=[0,0,0],at=pv,anim='spin',sp=.18),weapon=wnode('R',True))
