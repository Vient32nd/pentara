from common import *
from scipy.interpolate import PchipInterpolator
SEX='F';LIGHT=('#fff2ff','#8a4aff','#e08aff');META=dict(c1='#8f5bff',c2='#e6b0ff',eye=1.86,hh=2.08,centaur=1);LIFT=.245;BODY=dict(uni=1.03,lift=LIFT)
# ---- mặt cắt thân ngựa: z, tâm y, bán kính ngang, bán kính trên, bán kính dưới
ST=np.array([(.235,.935,.012,.02,.02),(.215,.935,.075,.085,.085),(.175,.940,.130,.150,.165),(.09,.950,.172,.180,.225),(-.03,.955,.186,.178,.235),(-.18,.950,.186,.172,.232),(-.34,.945,.190,.168,.228),(-.50,.945,.186,.172,.205),(-.64,.950,.190,.190,.185),(-.78,.955,.190,.196,.190),(-.90,.955,.160,.176,.180),(-.99,.950,.100,.125,.130),(-1.03,.945,.045,.06,.06),(-1.045,.945,.008,.01,.01)])
_o=np.argsort(ST[:,0]);_I=[PchipInterpolator(ST[_o,0],ST[_o,i]) for i in range(1,5)]
def HB(z,a,off=0.):
    """điểm trên thân ngựa: a độ, 0 = lưng, 90 = sườn trái, 180 = bụng"""
    z=np.asarray(z,float);a=np.asarray(a,float)*D2;yc,rx,rt,rb=[f(np.clip(z,ST[:,0].min(),ST[:,0].max())) for f in _I];c,s_=np.cos(a),np.sin(a);aa=abs(((np.asarray(a)/D2+180)%360)-180)
    m=.022*np.exp(-((z-.045)/.085)**2-((aa-104)/34.)**2)+.034*np.exp(-((z+.78)/.125)**2-((aa-92)/42.)**2)+.012*np.exp(-((z+.60)/.07)**2-((aa-60)/30.)**2)-.010*np.exp(-((z+.10)/.045)**2-((aa-95)/35.)**2)-.010*np.exp(-(aa/7.)**2)*(1-smooth(-.6,-.72,z))-.010*np.exp(-(aa/6.)**2)*smooth(-.66,-.74,z)
    R=np.where(c>=0,rt,rb);return np.stack([s_*(rx+m+off),yc+c*(R+m*.6+off),z+0*a],-1)
def legpath(S,hind):
    k=1 if S=='L' else -1
    return np.array([(k*.120,.900,-.760),(k*.150,.780,-.700),(k*.138,.640,-.790),(k*.126,.505,-.925),(k*.124,.330,-.905),(k*.124,.145,-.885),(k*.124,.085,-.855),(k*.124,.055,-.835)]) if hind else np.array([(k*.120,.900,.055),(k*.134,.780,.050),(k*.128,.640,.070),(k*.124,.490,.082),(k*.123,.320,.074),(k*.123,.145,.064),(k*.123,.085,.094),(k*.123,.055,.112)])
RAD=(np.array([.105,.098,.066,.047,.033,.040,.036,.040]),np.array([.120,.118,.070,.052,.036,.042,.037,.041]))
def build(b,D):
    f=Face(b,ear=.026,eyeh=.86,browang=.22,tilt=.0055,low=1.08,smile=.12);SK='#f0d4c8';Lv=levels(b);T=b.torso;H=f.H;J=b.j
    # khớp chân trước dùng chung tên chân người, thêm nửa sau
    for S,k in(('L',1),('R',-1)):J['th'+S]=A(k*.126,.885,.050);J['kn'+S]=A(k*.124,.490,.082);J['fo'+S]=A(k*.123,.130,.066);J['tH'+S]=A(k*.130,.880,-.735);J['kH'+S]=A(k*.126,.505,-.925);J['fH'+S]=A(k*.124,.130,-.882)
    J['hq']=A(0,.98,-.46)
    P,M=face_parts(f,D,skin=SK,iris='#a04bff',iris2='#f0c8ff',brow='#8a74b8',line='#1a1028',emit=1.2,lips='#b85a78',shad=.5,shadow='#7a4ab8',blush=.24,contour=.44,lipk=.75)
    def coattex(out,N=1024):
        r=np.random.default_rng(4);v=np.linspace(0,1,N)[:,None,None];im=np.ones((N,N,3),np.float32)*hexf('#7c6a9c');n=np.zeros((N,N),np.float32)
        for q,a in((9,1.),(22,.7),(60,.35)):n+=cv2.resize(r.normal(size=(q,q)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)*a
        im=im*(1+.16*n[...,None]);G=np.zeros((N,N),np.float32)
        for _ in range(420):x,y=r.integers(0,N,2);cv2.circle(G,(int(x),int(y)),int(r.uniform(5,17)),float(r.uniform(.25,.8)),-1,cv2.LINE_AA)
        im=im+cv2.GaussianBlur(G,(0,0),3)[...,None]*np.array([.16,.13,.20]);s=cv2.GaussianBlur(r.normal(size=(N,N)).astype(np.float32),(0,0),sigmaX=9,sigmaY=.8);im=im*(1+.9*s[...,None]);cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
    mats(M,b,D,SK,main='#5a2aa8',mainm=.95,mainr=.22,coat=.6,gold='#eec27a',goldr=.2,suit='#1f1636',cloth='#4a1f96',lining='#d8a0ff',cape='#3a1878',gem='#b05aff',glow='#d08aff',boot='#2a1c48',glove='#241a3c',leather='#33204e',dk2=dict(c='#241640',metal=.9,rough=.3,coat=.5),hoof=dict(c='#2a1a44',metal=.5,rough=.22,coat=.6),silk=dict(c='#cbb8f0',rough=.42,sheen=.4),crys=dict(c='#9a4bff',rough=.06,emit=1.5,ec='#8a30ff',coat=1))
    M['coat']=pmat('coat','#ffffff',0,.46,tex=coattex(D+'/cloth.png'),sheen=.35);h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#7a62b0','#c8b4f0','#f8f0ff',streak=.22))
    # ================= THÂN NGƯỜI =================
    P.append(under(b,glove=True,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.12,abs(v[:,0])-.122,-1.),lambda v:Lv['chest']+.030-v[:,1]],extra=lambda y,x,z,k:None if (k[:2] in('th','kn','fo') or y<Lv['hip']-.10) and 0 else 'bodyskin' if (x>.122 and k[:2] in('sh','ch')) or (y>Lv['chest']+.030 and k in('chest','neck','shL','shR')) else None));p0=P[-1];c=p0.v[p0.t].mean(1);kp=(c[:,1]>Lv['hip']-.085)|(abs(c[:,0])>.23);p0.t=p0.t[kp];p0.m=np.asarray(p0.m)[kp]
    q,yb,U=bodice(b,'metal','gold',mid='dk2',top=.055,vneck=.024,gemm=None);P+=q;c=T(np.array([0.]),np.array([U+.024]),.026)[0];P+=gem(c+A(0,0,.004),A(0,.1,1),A(0,1,0),.016,.026,'gem','gold','rhomb',w='chest');P+=neckguard(b,'metal','gold',h=.034,off=.006,fl=.005,gemm='gem')
    for S in 'LR':
        q,Sh=pauldron(b,[dict(r=(.112,.092,.098),el0=.48,el1=1.04,az=72,pt=.16,flare=.05,nv=7,mat='dk2'),dict(r=(.108,.104,.110),el0=.0,el1=.70,az=82,pt=.26,flare=.08,up=.026,nv=10,tw=.010,fil=baroque(.5,.52,.38,asp=1.9),fr=.0024)],side=S,tilt=13,off=(-.016,-.004,0));P+=q;w={'chest':.5,'sh'+S:.5}
        for az,L in((-34,.10),(-10,.16),(14,.14),(38,.09)):p=Sh(np.array([az*1.]),np.array([.44]),(.108,.104,.110))[0]+Sh.Y*.008;d=nrm(Sh.X*.7+Sh.Y*.85+Sh.Z*math.sin(az*D2)*.8);P.append(spike([p-d*.012,p+d*L*.55,p+d*L],.0165,.0145,'crys',edge='crys',n=6,ref=Sh.Z,w=w,prof=lambda t:np.interp(t,[0,.35,.7,1],[.8,1.,.75,0])))
        P+=cuffs(b,S,'ua',((.56,.05),),'metal','gold',.006,gemm='gem');P+=arm(b,S,claw=0,spk=2,sp=.045,mat='metal',gemm='gem',flare=.018,rere=False)
    P+=belt(b,'metal','gold',gemm='gem',size=(.032,.030),shape='rhomb',h=.044,y=Lv['hip']+.050)
    # giáp váy nơi eo người nối lưng ngựa
    y=Lv['hip']+.046
    for a_,L,wd,m_ in((0,.20,20,'metal'),(36,.22,18,'dk2'),(70,.20,18,'metal'),(104,.17,17,'dk2'),(-36,.22,18,'dk2'),(-70,.20,18,'metal'),(-104,.17,17,'dk2'),(140,.13,18,'metal'),(-140,.13,18,'metal')):P+=tasset(b,a_,y,L=L,wd=wd,off=.030,mat=m_,flare=.42,gemm='gem' if a_ in(0,70,-70) else None);
    for p in P[-60:]:
        if p.name in('tasset',) or 0:p.w='hips'
    # ================= THÂN NGỰA =================
    zz=lambda t:.235-1.28*t
    def hw(v):
        W=np.zeros((len(v),len(JN)));k=smooth(-.20,-.62,v[:,2]);W[:,0]=1-k;W[:,JN.index('hq')]=k
        for S,kk in(('L',1),('R',-1)):
            sd=smooth(.02,.09,v[:,0]*kk);f1=sd*np.exp(-((v[:,2]-.055)/.10)**2)*smooth(.98,.80,v[:,1])*.75;f2=sd*np.exp(-((v[:,2]+.75)/.13)**2)*smooth(1.0,.80,v[:,1])*.80;W*=(1-f1-f2)[:,None];W[:,JN.index('th'+S)]+=f1;W[:,JN.index('tH'+S)]+=f2
        return W
    nu_,nv_=(44,56) if LOD_()>=1 else (32,40);u=np.linspace(0,1,nu_+1);t=np.r_[0,np.linspace(.004,.996,nv_-1),1];UU,TT=np.meshgrid(u,t);V_=HB(zz(TT),UU*360).reshape(-1,3);tr=[]
    for r_ in range(nv_):
        for c_ in range(nu_):i=r_*(nu_+1)+c_;tr+=[[i,i+1,i+nu_+2],[i,i+nu_+2,i+nu_+1]]
    tr=np.array(tr);nn=np.cross(V_[tr[:,1]]-V_[tr[:,0]],V_[tr[:,2]]-V_[tr[:,0]]);cc=V_[tr].mean(1)-np.array([0,.945,0]);cc[:,2]=0
    if (nn*cc).sum()<0:tr=tr[:,::-1]
    P.append(Part(V_,tr,'coat',np.stack([UU.ravel(),1-TT.ravel()],1),hw(V_),tone=(.62+.42*smooth(.70,1.05,V_[:,1])),name='horse'))
    for S in 'LR':
        for hind in(0,1):
            Q=legpath(S,hind);C=cr(Q,34);R=np.interp(np.linspace(0,1,34),np.linspace(0,1,8),RAD[hind]);n1,n2,n3=('tH'+S,'kH'+S,'fH'+S) if hind else ('th'+S,'kn'+S,'fo'+S);jy,fy=.505 if hind else .490,.130
            def lw(v,n1=n1,n2=n2,n3=n3,jy=jy,fy=fy):W=np.zeros((len(v),len(JN)));a=smooth(jy+.055,jy-.055,v[:,1]);b_=smooth(fy+.035,fy-.030,v[:,1]);W[:,JN.index(n1)]=1-a;W[:,JN.index(n2)]=a*(1-b_);W[:,JN.index(n3)]=a*b_;return W
            q=tube(C,1.,'coat',raw_=True,k=18,taper=lambda t,R=R:np.interp(t,np.linspace(0,1,34),R),w='hips');q.w=lw(q.v);q.uv=np.stack([q.uv[:,0]*.5,q.uv[:,1]*.6],1);q.tone=q.tone*(.30+.62*smooth(.12,.78,q.v[:,1]));q.v[:,0]+=0;P.append(q)
            e=C[-1];tz=nrm(A(0,-.055,.040));P.append(lathe([(0,.052),(.042,.050),(.050,.030),(.062,-.040),(.064,-.052),(0,-.052)],'hoof',26,o=A(e[0],.052,e[2]+.010),M=np.array([[1,0,0],[0,1,0],[0,-.35,1.]]),w=n3,trimrows=(1,)));P.append(ring3(.050,.0065,'gold',28,w=n3,o=A(e[0],.092,e[2]-.004)))
            # lông cổ chân và giáp ống chân
            r=h.rg
            for i in range(16):
                a=i/16*2*math.pi;p=C[27]+A(math.sin(a)*.036,0,math.cos(a)*.036);d=A(math.sin(a),0,math.cos(a));l=r.uniform(.085,.125);q=h.clump(cr([p-d*.012+A(0,.02,0),p+d*.016-A(0,l*.25,0),p+d*.030-A(0,l*.7,0),p+d*.034-A(0,l,-.004)],8),.017,1,sway=False);[setattr(x,'w',n3) for x in q];P+=q
            z0=C[16] if not hind else C[17];mid=C[18:25]
            def gv(u,v,C=C,hind=hind):
                i=np.clip(lerp(15.,25.5,v),0,33);c_=np.stack([np.interp(i,np.arange(34),C[:,j]) for j in range(3)],-1);r_=np.interp(i,np.arange(34),R_)+.010+.012*(1-v)**2+.004*v**3;a=(u-.5)*2.6*math.pi*.72;return c_+np.stack([np.sin(a)*r_,.030*np.cos(a)*(1-v)*0+.022*(1-abs(u*2-1))*(1-2*v),np.cos(a)*r_],-1)
            R_=R;P.append(plate(gv,'metal','gold',tw=.0075,ht=.003,nu=20,nv=12,ku=(.5,),crease=[('u',.5,.007,.16)],out=('c',*C[20]),w=n2,back=True,backmat='dark',name='cannon'));k_=C[14 if not hind else 13];P.append(spike([k_+A(0,.030,.040 if not hind else -.040),k_+A(0,.045,.062 if not hind else -.072),k_+A(0,.095,.074 if not hind else -.100)],.016,.013,'crys',n=6,ref=A(1,0,0),w={n1:.5,n2:.5},prof=lambda t:np.interp(t,[0,.35,.7,1],[.8,1.,.7,0])));P+=gem(k_+A(0,-.0,.056 if not hind else -.052),A(0,.1,1 if not hind else -1),A(0,1,0),.013,.018,'gem','gold','rhomb',w={n1:.5,n2:.5})
    # ---- giáp ngực ngựa
    def hp(z0,z1,a0,a1,off,pt=0.,m_='metal',tr='gold',nu=22,nv=12,tw=.010,sd=1,fil=None,name='hp',bul=.0,**k):
        g=lambda u,v:HB(lerp(z0,z1,u)+pt*(1-abs(v*2-1))*(1 if z1>z0 else -1)*u**2,sd*lerp(a0,a1,v),off+bul*np.sin(np.clip(u,0,1)*math.pi)*np.sin(np.clip(v,0,1)*math.pi));am=(a0+a1)/2*sd;c_=HB(np.array([(z0+z1)/2]),np.array([am*1.]))[0];nr=nrm(c_*[1,1,0]-A(0,.945,0)+A(0,0,.25 if z0>0 else 0));q=[plate(g,m_,tr,tw=tw,ht=.0036,nu=nu,nv=nv,out=('c',0,.945,c_[2]-.12*np.sign(z0+.3)),w=hw,back=True,backmat='dark',name=name,**k)]
        if fil:q+=filig(g,fil,r=.0030,h=.0065,out=nr,w=hw)
        return q
    ch=lambda u,v,off=.014:np.stack([(u*2-1)*lerp(.205,.150,v)*(1-.12*v),lerp(1.075,.800,v)-.055*(1-abs(u*2-1))*(1-v)*0-.050*(1-abs(u*2-1))*v,.235-.150*abs(u*2-1)**1.7-.060*v**2+off+.012*np.sin(np.clip(v,0,1)*math.pi)],-1);P.append(plate(ch,'metal','gold',tw=.011,ht=.004,nu=30,nv=16,ku=(.5,),crease=[('u',.5,.010,.12)],out=('c',0,.94,-.05),w=hw,back=True,backmat='dark',name='peytral'));P+=filig(ch,baroque(.27,.48,.36,asp=1.0),r=.0032,h=.0070,out=A(-.4,0,1),w=hw);P+=filig(ch,mirror2(baroque(.27,.48,.36,asp=1.0)),r=.0032,h=.0070,out=A(.4,0,1),w=hw);c=ch(np.array([.5]),np.array([.36]),.036)[0];P+=gem(c,A(0,.1,1),A(0,1,0),.030,.046,'gem','gold','rhomb',w=hw)
    for s_ in(1,-1):
        # tấm vai, tấm mông xếp lớp
        P+=hp(.170,-.030,40,116,.016,pt=.0,sd=s_,m_='dk2',bul=.012,fil=None,nu=16,nv=14)
        for j,(z0,z1,a0,a1,m_) in enumerate(((-.985,-.80,18,112,'dk2'),(-.90,-.68,16,118,'metal'),(-.80,-.555,14,112,'dk2'))):P+=hp(z0,z1,a0,a1,.014+.007*j,pt=.045,sd=s_,m_=m_,bul=.010,nu=16,nv=16)
        p=HB(np.array([-.70]),np.array([s_*66.]),.044)[0];P+=gem(p,nrm(p-A(0,.95,-.70)),A(0,1,0),.026,.034,'gem','gold','rhomb',w=hw)
        # tấm phủ yên thêu vàng
        for lay,(z0,z1,y1,m_,off) in enumerate(((.030,-.565,.590,'cloth',.016),(-.010,-.520,.700,'cape',.024))):
            def cl(u,v,z0=z0,z1=z1,y1=y1,off=off,s_=s_):
                z=lerp(z0,z1,u);a=lerp(4,96,np.minimum(1,v*1.55));p=HB(z,s_*a,off);q=np.clip((v-.645)/.355,0,1);yb=y1-.060*(1-abs(np.mod(u*3,1)*2-1));y_=p[...,1]*(1-q)+yb*q;x_=p[...,0]+s_*(.020*q+.010*np.sin(u*19)*q);return np.stack([np.where(v>.645,x_,p[...,0]),np.where(v>.645,y_,p[...,1]),z],-1)
            P.append(plate(cl,m_,'gold',tw=.011,ht=.003,th=.004,nu=36,nv=26,out=('c',0,.95,-.27),back=True,backmat='lining',w=hw,sway=lambda u,v:np.clip((v-.6)/.4,0,1)*.45,name='caparison',tone=lambda u,v:.70+.34*v))
            if lay==0:P+=filig(cl,baroque(.5,.80,.20,asp=2.2),r=.0026,h=.0052,out=A(s_,0,0),w=hw)
    # gai tinh thể dọc sống lưng
    for i,z in enumerate(np.linspace(-.60,-.98,6)):p=HB(np.array([z]),np.array([0.]),.012)[0];L=.15-.017*abs(i-1.5);P.append(spike([p-A(0,.02,0),p+A(0,L*.55,-.025),p+A(0,L,-.075)],.024,.019,'crys',n=6,ref=A(1,0,0),w=hw,prof=lambda t:np.interp(t,[0,.35,.7,1],[.8,1.,.72,0])))
    for i in range(9):z=-.02-.062*i;p=HB(np.array([z]),np.array([0.]),.020)[0];P+=gem(p,A(0,1,0),A(0,0,1),.010,.014,'gem' if i%2==0 else 'gold','gold','oval',w=hw)
    # đuôi dài
    r=h.rg;tb=A(0,1.055,-1.005)
    for i in range(34):
        a=r.uniform(-1,1);b_=r.uniform(0,1);l=r.uniform(.78,1.0);o=tb+A(a*.028,.02*b_-.02,0);C=cr([o,o+A(a*.035,.045*b_+.02,-.085-.05*b_),o+A(a*.095,-.10,-.20-.07*b_),o+A(a*.125,-.38*l,-.23-.06*b_),o+A(a*.10,-.68*l,-.15-.04*b_),o+A(a*.12,-.92*l,-.10-.06*b_)],24);q=h.clump(C,.032,2);[setattr(x,'w','hq') for x in q];P+=q
    P.append(ring3(.044,.012,'gold',24,w='hq',o=tb+A(0,.030,-.055),M=rotx(-.95)))
    # ================= TÓC =================
    P.append(h.cap(L_));kn=H+A(0,.150,-.105);HH=[]
    for ring,(nn,wd,azm) in enumerate([(19,.0185,96),(17,.020,130),(15,.021,160)]):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm;yl=L_(abs(az));best=None
            for el in np.arange(-30,88,2):
                p,d=h.scalp(az,el)
                if p[1]-H[1]>yl+ring*.028+.003:best=(p,d);break
            if best is None:continue
            p,d=best;q_=nrm(p-(H+A(0,.06,0)));m=(p+kn)/2+q_*.045*(1-ring*.2);HH+=h.clump(h.push(cr([p-d*.003,p+(m-p)*.55+d*.014,m,kn+(p-kn)*.10],14),.010),wd,1,sway=False)
    P.append(ring3(.036,.013,'gold',30,w='head',o=kn+A(0,.012,-.012),M=rotx(-.75)));P+=gem(kn+A(0,.052,.012),A(0,.8,.6),A(0,1,0),.014,.018,'gem','gold','rhomb',w='head')
    for i in range(24):
        a=i/24*2*math.pi;d=A(math.sin(a),0,math.cos(a));l=r.uniform(.72,.98);s0=A(d[0]*.020,.03+.012*d[2],-.02);C=cr([kn+s0,kn+A(d[0]*.045,.105,-.060+.03*d[2]),kn+A(d[0]*.085,.080,-.150+.035*d[2]),kn+A(d[0]*.105,-.12,-.215+.03*d[2]),kn+A(d[0]*.110,-.12-l*.45,-.180+.03*d[2]),kn+A(d[0]*.12,-.12-l*.90,-.200+.05*d[2])],28);HH+=h.clump(C,.0235,2)
    for s_ in(1,-1):
        for az,el,L,w,x in((60,48,.32,.0130,.088),(76,40,.42,.0125,.094)):p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.014,-.018,.012),H+A(s_*x,.02,.034),H+A(s_*(x+.004),-.08,.052),H+A(s_*(x-.010),-.18,.090),H+A(s_*(x+.006),-L,.104)],22);HH+=h.clump(h.push(C,.010),w,2)
    HH+=bangs(h,f,[(-42,-.064,-.088,-.002,.013),(-28,-.046,-.072,.034,.0135),(-15,-.026,-.048,.060,.0125),(-3,-.006,-.022,.076,.0115),(9,.014,.014,.082,.011),(21,.034,.046,.066,.0125),(34,.052,.074,.036,.0135),(46,.068,.090,-.004,.013)]);P+=HH
    at=facefn(f);c=at(np.array([0.]),np.array([.106]),.014)[0]
    for s_ in(1,-1):
        P.append(tube(at(np.linspace(0,.078,16)*s_,.106-.030*np.linspace(0,1,16)**1.5,.011),.0030,'gold',raw_=True,k=6,w='head'))
        for x,L in((.020,.045),(.040,.036),(.058,.026)):p=at(np.array([x*s_]),np.array([.108-.05*x/.078*.6]),.013)[0];P.append(spike([p,p+A(s_*.006,L*.55,-.004),p+A(s_*.012,L,-.012)],.0070,.0060,'crys',n=5,ref=A(0,0,1),w='head',prof=lambda t:np.interp(t,[0,.35,.7,1],[.8,1.,.72,0])))
    P+=gem(c,A(0,.25,1),A(0,1,0),.011,.019,'gem','gold','rhomb',w='head')
    # ================= CUNG THẠCH ANH =================
    W='@weapon'
    for s_ in(1,-1):
        C=cr([(0,0,0),(0,s_*.09,.030),(0,s_*.24,.062),(0,s_*.42,.030),(0,s_*.57,-.075),(0,s_*.67,-.150),(0,s_*.755,-.150),(0,s_*.81,-.085)],40);P.append(spike(C,.021,.0125,'metal',edge='gold',n=40,ref=A(1,0,0) if 0 else A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.12,.3,.7,1],[.8,1.05,1.,.62,.10])))
        for t_,L in((.16,.10),(.28,.15),(.40,.12),(.52,.09)):i=int(t_*39);p=C[i];d=nrm(A(0,s_*.55,1.));P.append(spike([p-d*.008,p+d*L*.5,p+d*L],.0175,.0150,'crys',n=6,ref=A(1,0,0),w=W,prof=lambda t:np.interp(t,[0,.35,.7,1],[.75,1.,.72,0])))
        for i in(5,12,20,28):P.append(ring3(.019*np.interp(i/39,[0,.12,.3,.7,1],[.8,1.05,1.,.62,.10])*1.12,.0035,'gold',16,w=W,o=C[i],M=align(nrm(C[i+1]-C[i]))))
        P.append(tube(np.array([[0,s_*.735,-.156],[0,s_*.36,-.158],[0,0,-.160]]),.0022,'glow',n=6,k=5,w=W))
    P.append(tube(np.array([[0,-.075,0],[0,0,.004],[0,.075,0]]),.0165,'leather',n=8,k=12,w=W))
    for z in(1,-1):P+=gem(A(z*.014,.105,.026),A(z,0,0),A(0,1,0),.012,.018,'gem','gold','rhomb',w=W)
    # ống tên sau lưng
    q0=A(-.085,Lv['chest']-.02,-.155);qd=nrm(A(.36,1.,-.10));Mx=align(qd,(0,0,1)) if 0 else rotz(-.35)@rotx(-.10);P.append(lathe([(0,-.22),(.034,-.22),(.040,-.20),(.044,.0),(.050,.16),(.056,.20),(.046,.20),(0,.16)],'dk2',24,o=q0,M=Mx,w='chest',trimrows=(2,4,5)))
    for i in range(6):a=i/6*2*math.pi;o=q0+Mx@A(math.sin(a)*.026,.20,math.cos(a)*.026);d=Mx@A(math.sin(a)*.10,1,math.cos(a)*.10);P.append(tube(np.array([o,o+d*.11]),.0032,'gold',n=2,k=5,w='chest'));[P.append(spike([o+d*.055+n_*.0,o+d*.085+n_*.012,o+d*.125+n_*.006],.013,.002,'silk',n=6,ref=np.cross(d,n_),w='chest')) for n_ in(nrm(np.cross(d,A(0,0,1))),nrm(np.cross(d,A(1,0,0))),-nrm(np.cross(d,A(0,0,1))))]
    return P,M,dict(weapon=wnode('L',rot=[math.pi/2+.05,0,0]))
def mirror2(L):return [np.stack([1-np.asarray(c)[:,0],np.asarray(c)[:,1]],1) for c in L]
