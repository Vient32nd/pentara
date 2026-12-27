from common import *
SEX='M';LIGHT=('#fff4e2','#6f8bff','#ffb84a');META=dict(c1='#7f9bff',c2='#ffc24a');BODY=dict(curlR=34,curlL=24,uni=1.075,shoulder=1.26,armT=1.18,chestx=1.16)
def build(b,D):
    f=Face(b,eyeh=.80,browang=.30,low=1.10,tilt=.004,jaw=.0015);SK='#d9a988';Lv=levels(b);T=b.torso;H=f.H
    def marks(col,x,y,z,ax,fr,mix,mul):
        c=np.where((x>0)[...,None],np.array([1.,.78,.25]),np.array([.62,.74,1.])) if np.ndim(x) else np.array([1.,.78,.25]);k=np.exp(-((ax-.0)/.0035)**2)*smooth(.070,.080,y)*smooth(.125,.110,y);k=np.maximum(k,.9*np.exp(-((ax-(.040+.25*(.0-y)))/.0024)**2)*smooth(-.040,-.028,y)*smooth(.004,-.006,y));k=np.maximum(k,.8*np.exp(-((ax-(.050+.25*(.0-y)))/.0020)**2)*smooth(-.032,-.022,y)*smooth(.000,-.008,y));return col*(1-k[...,None])+c*k[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#e8b030',iris2='#dfe8ff',brow='#6a5a4a',line='#1c1014',emit=2.0,lips='#a86458',blush=.12,contour=.6,shadow='#8a5a48',shad=.4,fn=marks)
    mats(M,b,D,SK,main='#ffcf62',mainm=1,mainr=.2,coat=.3,gold='#ffd368',goldr=.18,suit='#1a1c44',cloth='#e9dcc0',lining='#ffb63a',cape='#141a4e',gem='#ffb02a',glow='#ffd86a',boot='#e4bc58',glove='#d9a988',leather='#3a2a1c',silver=dict(c='#c6d2f2',metal=1,rough=.2,noise=.06),day=dict(c='#efe2c8',rough=.5,sheen=.3),night=dict(c='#1c2568',rough=.48,sheen=.35),mgem=dict(c='#7fa8ff',rough=.05,emit=1.9,ec='#5f8cff',coat=1),mglow=dict(c='#a8c4ff',rough=.3,emit=3.,ec='#8fb0ff'),sunm=dict(c='#ffb02a',rough=.35,emit=1.7,ec='#ff9a1a'),moonm=dict(c='#dfe6ff',rough=.55,emit=.75,ec='#9fb6ff'))
    hs=Hair(b,f);h=hs;L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#c07a18','#ffc84a','#fff2b8'));M['hairm']=hair_mat('hairm',hair_tex(D+'/hairm.png','#3a4688','#a8b8f0','#f4f8ff',seed=5));bk=lambda p,t:A(0,0,-.32*(1-t)**2)
    G=lambda s_:('metal','gem','glow') if s_>0 else ('silver','mgem','mglow')
    # ---- nửa thân trần, vải quấn hông
    P.append(muscles(nothigh(under(b,glove=False,cuts=[lambda v:v[:,1]-(Lv['hip']+.045)],extra=lambda y,x,z,k:'bodyskin' if y>Lv['hip']+.045 else None),b,.05,.1),b,.78,2))
    Fp=lambda a,y,o=.012:T(np.array([float(a)]),np.array([float(y)]),o)[0];cy=Lv['chest']
    # vòng cổ bản rộng nhiều tầng kiểu thần điện
    for j,(y0,y1,o) in enumerate(((Lv['neck']+.004,Lv['neck']-.030,.012),(Lv['neck']-.030,Lv['neck']-.066,.017),(Lv['neck']-.066,Lv['neck']-.104,.020))):
        for s_ in(1,-1):
            m_,g_,_=G(s_);fn=lambda u,v,s_=s_,y0=y0,y1=y1,o=o:T(s_*(u*180),lerp(y0,y1,v)-(.014+.020*v)*np.cos(u*180*D2)-(.010*np.abs(np.sin(u*180*D2*(5+j*2)))**.6)*(v**3),o+.012*np.sin(np.clip(v,0,1)*math.pi)+.006*j);P.append(plate(fn,m_ if j!=1 else ('day' if s_>0 else 'night'),'gold' if s_>0 else 'silver',tw=.0055,ht=.0026,nu=34,nv=5,sides='tb',out='y',w=lambda v:_nk(b,v,Lv),name='usekh'))
        for i in range(9+2*j):
            a=(i-(8+2*j)/2)/((8+2*j)/2)*(120-10*j);p=T(np.array([a*1.]),np.array([(y0+y1)/2-.024*math.cos(a*D2)]),o+.020+.006*j)[0]
            if j!=1:P+=gem(p,nrm(p*[1,0,1]+A(0,.05,0)),A(0,1,0),.0085,.011,G(a)[1],'gold' if a>=0 else 'silver','drop' if j==2 else 'oval',w='chest')
    # mặt trời - mặt trăng giữa ngực
    c=Fp(0,cy+.006,.026);P+=[lathe([(0,.006),(.028,.004),(.034,-.002),(0,-.004)],'gold',28,o=c,M=rotx(math.pi/2),w='chest')]
    for i in range(12):
        a=i*30*D2;d=A(math.sin(a),math.cos(a),0);P.append(spike([c+d*.032,c+d*.046,c+d*(.066 if i%3==0 else .056)],.0075,.004,'metal' if d[0]>=-.01 else 'silver',n=7,ref=A(0,0,1),w='chest'))
    P+=gem(c+A(0,0,.006),A(0,.05,1),A(0,1,0),.019,.019,'gem','gold','oval',w='chest')
    for S in 'LR':
        k=1 if S=='L' else -1;m_,g_,gl=G(k);tr='gold' if k>0 else 'silver';w={'chest':.5,'sh'+S:.5}
        q,Sh=pauldron(b,[dict(r=(.128,.104,.112),el0=.44,el1=1.02,az=74,pt=.16,flare=.05,nv=7,mat=m_,trim=tr),dict(r=(.124,.120,.128),el0=-.02,el1=.66,az=84,pt=.22,flare=.09,up=.026,nv=10,tw=.010,mat=m_,trim=tr,fil=baroque(.5,.50,.40,asp=2.0),fr=.0026)],side=S,tilt=13);P+=q;R3=(.124,.120,.128)
        if k>0:
            for i in range(7):az=(i-3)*22;L=.20-.018*abs(i-3);p=Sh(np.array([az*1.]),np.array([.42]),R3)[0]+Sh.Y*.010;d=nrm(Sh.X*.55+Sh.Y*.95+Sh.Z*math.sin(az*D2)*1.1);P.append(spike([p-d*.012,p+d*L*.5,p+d*L],.0165,.010,'metal',edge='gold',n=11,ref=nrm(np.cross(d,Sh.Z)+Sh.Z*.15),w=w,prof=lambda t:np.interp(t,[0,.25,.6,1],[.7,1.,.62,0])))
        else:
            for r_,wd,hh in((.115,.026,.06),(.075,.018,.10)):
                a=np.linspace(-1.9,1.9,30);o=Sh(np.array([0.]),np.array([.62]),R3)[0]+Sh.Y*(.050+hh*.5);C=np.stack([o+Sh.Z*r_*math.sin(x)*1.0+(Sh.Y*.94+Sh.X*.30)*(-r_*math.cos(x)+.02) for x in a]);P.append(spike(C,wd,.010,'silver',edge='mglow' if 0 else 'silver',n=30,ref=Sh.X,w=w,prof=lambda t:np.sin(np.clip(t,0,1)*math.pi)**.75))
        p=Sh(np.array([0.]),np.array([.52]),R3,.10)[0]+Sh.X*.012+Sh.Y*.010;P+=gem(p,nrm(Sh.X+Sh.Y*.6),Sh.Y,.014,.019,g_,tr,'drop',w=w)
        P+=cuffs(b,S,'ua',((.62,.07),(.80,.02)),m_,tr,.008,gemm=g_);P+=arm(b,S,claw=0,spk=0,mat=m_,trim=tr,gemm=g_,flare=.018,rere=False,glove='bodyskin');P+=leg(b,S,mat=m_,trim=tr,gemm=g_,kspike=.0,flare=.016,boot='boot' if k>0 else 'silver',fil=True)
        P+=bagsleeve(b,S,t0=.08,L=.205,D=.36,wd=.062,mat='day' if k>0 else 'night',lin='lining' if k>0 else 'mglow' if 0 else 'cape',trim=tr,seed=2,r0=.012)[0]
    P+=belt(b,'leather','gold',gemm=None,h=.052);c=T(np.array([0.]),np.array([Lv['hip']+.030]),.026)[0];P+=[lathe([(0,.008),(.040,.006),(.048,-.002),(0,-.004)],'gold',32,o=c,M=rotx(math.pi/2),w='hips')];P+=gem(c+A(.0,0,.008),A(0,0,1),A(0,1,0),.026,.026,'gem','gold','oval',w='hips')
    for i in range(16):a=i*22.5*D2;d=A(math.sin(a),math.cos(a),0);P.append(spike([c+d*.044,c+d*.058,c+d*(.082 if i%2==0 else .066)],.0085,.0045,'metal' if d[0]>=-.01 else 'silver',n=6,ref=A(0,0,1),w='hips'))
    y=Lv['hip']+.024
    for s_ in(1,-1):
        m_,g_,gl=G(s_);tr='gold' if s_>0 else 'silver';cl='day' if s_>0 else 'night';ln='lining' if s_>0 else 'cape'
        P+=panel(b,min(0,s_*21),max(0,s_*21),y,.16,wid=1.05,tip=.12,flare=.14,nf=.9,amp=.007,off=.032,seed=3,mat=cl,lin=ln,trim=tr,nu=12,shape='slant',side=-s_*1.)
        P+=panel(b,min(s_*26,s_*106),max(s_*26,s_*106),y+.002,.09,wid=1.18,tip=.16,flare=.38,back=.04,nf=2.8,amp=.018,seed=4,off=.020,nu=30,mat=cl,lin=ln,trim=tr,shape='slant',side=s_);P+=panel(b,min(s_*98,s_*181),max(s_*98,s_*181),y,.06,wid=1.25,tip=.10,flare=.50,back=.20,nf=2.6,amp=.020,seed=9,off=.018,nu=28,mat=cl,lin=ln,trim=tr,shape='slant',side=s_)
        P+=tasset(b,s_*40,y+.026,L=.26,wd=17,off=.036,mat=m_,trim=tr,gemm=g_);P+=tasset(b,s_*76,y+.026,L=.22,wd=17,off=.034,mat=m_,trim=tr,flare=.24)
    # ---- tóc hai màu
    P.append(h.cap(L_));HH=flows(h,L_,[(18,1.,.92,68),(16,1.05,1.05,86),(12,1.05,1.15,104)],bk,L=.86,w=.0195,grav=.50,d0=lambda az,r_:A(math.sin(az*D2)*.34,.62-.2*r_,-.95),wave=.020,wf=1.6,boff=.030)
    for s_ in(1,-1):
        for j,(az,el,L) in enumerate([(84,42,.80),(94,34,.84),(106,20,.84),(118,6,.82),(132,-6,.80),(148,-12,.80),(166,-16,.80),(100,50,.88),(116,38,.88),(134,24,.88),(154,12,.86),(174,6,.84)]):p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.24,-.2,-.7)),L,n=28,grav=.58,style=bk,off=.009+.006*(j>6),boff=.030,stiff=.46,wave=.020,wf=1.6,ph=j*1.3,stick=1.1,sl=.3);HH+=h.clump(h.push(C,.012),.0225,2)
        for az,el,L,w,x in((56,54,.42,.0135,.088),(70,48,.52,.0140,.096)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.016,-.018,.012),H+A(s_*x,.030,.036),H+A(s_*(x+.006),-.070,.062),H+A(s_*(x-.004),-.18,.108),H+A(s_*(x+.012),-.30,.124),H+A(s_*(x+.002),-L-.02,.118)],26);HH+=h.clump(h.push(C,.012),w,2)
    HH+=bangs(h,f,[(-46,-.068,-.090,-.004,.0135),(-32,-.050,-.076,.034,.0135),(-18,-.030,-.052,.058,.0125),(-6,-.010,-.028,.074,.0115),(8,.012,.030,.074,.0115),(20,.032,.054,.056,.0125),(34,.052,.078,.032,.0135),(48,.070,.092,-.006,.0135)])
    for q in HH:
        if q.v[:,0].mean()<0:q.m=np.array(['hairm' if x=='hair' else x for x in np.asarray(q.m,object)],object)
    P+=HH
    # vương miện nửa nhật nửa nguyệt
    at=facefn(f)
    for i in range(11):
        t=(i-5)/5;az=t*74;p,d=h.scalp(az,50-6*abs(t));L=.115*(1-.45*abs(t))+(.02 if i%2==1 else 0);u=nrm(d*.35+A(0,1.,-.12)+A(t*.35,0,0));P.append(spike([p+d*.010,p+d*.016+u*L*.45,p+d*.012+u*L],.0105,.0055,'metal' if t>=0 else 'silver',edge='gold' if t>=0 else 'silver',n=9,ref=d,w='head',prof=lambda t_:np.interp(t_,[0,.25,.6,1],[.55,1.,.6,0])))
    C=np.stack([h.scalp(a_,50-6*abs(a_/74))[0]+h.scalp(a_,50-6*abs(a_/74))[1]*.013 for a_ in np.linspace(-80,80,40)]);P.append(tube(C[:21],.0065,'silver',raw_=True,k=8,w='head'));P.append(tube(C[19:],.0065,'metal',raw_=True,k=8,w='head'));c=at(np.array([0.]),np.array([.108]),.016)[0];P+=gem(c,A(0,.25,1),A(0,1,0),.012,.016,'gem','gold','rhomb',w='head')
    # ---- vành hào quang: nửa mặt trời, nửa trăng khuyết
    W='@halo';R_=.40
    for s_ in(1,-1):
        a=np.linspace(0,math.pi,60);m_='gold' if s_>0 else 'silver';P.append(tube(np.stack([s_*np.sin(a)*R_,np.cos(a)*R_,0*a],1),.0115,m_,raw_=True,k=8,w=W));P.append(tube(np.stack([s_*np.sin(a)*(R_-.035),np.cos(a)*(R_-.035),0*a],1),.0045,'glow' if s_>0 else 'mglow',raw_=True,k=6,w=W))
    for i in range(9):
        a=(10+i*20)*D2;d=A(math.sin(a),math.cos(a),0);L=.22 if i%2==0 else .13;P.append(spike([d*(R_+.004),d*(R_+L*.45),d*(R_+L)],.034 if i%2==0 else .022,.009,'metal',edge='gold',n=11,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.5,1],[.75,1.,.62,0])))
    a=np.linspace(math.pi*1.03,math.pi*1.97,44);P.append(spike(np.stack([np.sin(a)*(R_+.085),np.cos(a)*(R_+.085),0*a],1),.082,.011,'silver',edge='silver',n=44,ref=A(0,0,1),w=W,prof=lambda t:np.sin(np.clip(t,0,1)*math.pi)**.8))
    for i in range(5):a=(200+i*35)*D2;d=A(math.sin(a),math.cos(a),0);P+=[star(.026,.010,4,.006,'mglow',W,d*(R_+.19)+A(0,0,.002))]
    # ---- hai thiên thể bay quanh
    for nm,mt_,rr,m_ in(('orb0','sunm',.088,'gold'),('orb1','moonm',.078,'silver')):
        W='@'+nm;P.append(lathe([(math.sin(x)*rr,math.cos(x)*rr) for x in np.linspace(0,math.pi,15)],mt_,26,w=W,o=(0,0,0)));P.append(ring3(rr*1.42,.0052,m_,48,w=W,M=rotx(1.25)));P.append(ring3(rr*1.62,.0032,m_,48,w=W,M=rotx(-1.05)@rotz(.4)))
        if nm=='orb0':
            for i in range(10):a=i*36*D2;d=A(math.sin(a),math.cos(a),0);P.append(spike([d*rr*.98,d*rr*1.22,d*rr*(1.62 if i%2==0 else 1.4)],.016,.008,'gold',n=7,ref=A(0,0,1),w=W))
        else:
            rg=np.random.default_rng(4)
            for i in range(9):d=nrm(rg.normal(size=3));s0=rr*rg.uniform(.12,.26);P.append(ring3(s0,s0*.16,'moonm',18,w=W,o=d*rr*.985,M=align(d)))
    return P,M,dict(halo=dict(parent='chest',pivot=[0,0,0],at=[0,Lv['neck']+.10,-.20]),orb0=dict(parent='root',anim='orbit',i=0,n=2,r=.86,y=1.50,sp=.7),orb1=dict(parent='root',anim='orbit',i=1,n=2,r=.86,y=1.50,sp=.7))
def _nk(b,v,Lv):
    W=np.zeros((len(v),len(JN)));k=smooth(Lv['neck']-.02,Lv['neck']+.03,v[:,1])*.55;s=smooth(.12,.24,abs(v[:,0]))*.30;l=v[:,0]>0;W[:,JN.index('neck')]=k;W[:,JN.index('shL')]=(1-k)*s*l;W[:,JN.index('shR')]=(1-k)*s*(~l);W[:,JN.index('chest')]=(1-k)*(1-s);return W
