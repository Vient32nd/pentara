from kit2 import *
import sys,re
def mats(M,b,D,skin,main='#3a1266',gold='#f0b450',suit='#1c1128',cloth='#3a1068',lining='#b0102e',cape=None,gem='#ff1034',glow=None,boot='#160e20',glove='#171020',leather='#24142e',steel='#c8d0dc',edge='#eef4ff',gemk=1.6,goldr=.24,mainr=.27,coat=.6,mainm=.92,**x):
    glow=glow or gem;M.update(metal=pmat('metal',main,mainm,mainr,noise=.08,bscale=35,coat=coat),gold=pmat('gold',gold,1,goldr,noise=.07,bscale=50),trimc=pmat('trimc',gold,.45,.50,bump=.45,bscale=620),dark=pmat('dark','#100b18',.3,.5),suit=pmat('suit',suit,0,.48,spec=.5,bump=.35,bscale=420),glove=pmat('glove',glove,0,.42,bump=.3,bscale=420),boot=pmat('boot',boot,0,.36,spec=.6,bump=.2,bscale=350),gem=pmat('gem',gem,0,.05,emit=gemk,ec=gem,coat=1),glow=pmat('glow',glow,0,.3,emit=3.,ec=glow),cape=pmat('cape',cape or cloth,0,.6,sheen=.12),lining=pmat('lining',lining,0,.45,sheen=.3),cloth=pmat('cloth',cloth,0,.55,sheen=.12),leather=pmat('leather',leather,0,.42,bump=.3,bscale=300),steel=pmat('steel',steel,1,.18,noise=.05),edge=pmat('edge',edge,1,.10),bodyskin=pmat('bodyskin','#ffffff',0,.45,tex=skin_tex(b,D+'/body.png',skin),vcol=False))
    for k,v in x.items():M[k]=pmat(k,**v)
def under(b,glove=True,neck=.012,extra=None,cuts=()):
    Lv=levels(b)
    def r(y,x,z,k):
        if extra:
            e=extra(y,x,z,k)
            if e is not None:return e
        return 'bodyskin' if (k in('neck','head') or y>Lv['neck']-neck) and x<.12 else ('glove' if glove else 'bodyskin') if k[:2]=='ha' else 'suit'
    ny=Lv['neck']-neck;return bodyparts(b,r,cuts=[lambda v:np.minimum(v[:,1]-ny,.12-abs(v[:,0]))]+list(cuts))
def nothigh(p,b,top=.05,bot=.05):
    """bỏ phần đùi nằm khuất trong áo dài để vải không bị đùi đâm xuyên"""
    J=b.j;c=p.v[p.t].mean(1);k=~((c[:,1]<J['thL'][1]-top)&(c[:,1]>J['knL'][1]-bot)&(abs(c[:,0])<.29));p.t=p.t[k];p.m=np.asarray(p.m)[k];return p
HID=['']
HATS={'ottilie','gideon','alistair','nell','isolde','cornelius','maren','bram','vesper'}
SLICK={'kairon':0,'silas':0,'balgor':0,'bodhi':0,'drake':0}   # vuốt ngược ra sau
SPIKY=set();LIFTY={'phaedra','hugo','blaise','varek','orion','tobias','rowan','bastian'}      # ngọn tóc hất mạnh hơn
def _sl(a,b,t):
    w=math.acos(float(np.clip(a@b,-1,1)));return a if w<1e-4 else (math.sin((1-t)*w)*a+math.sin(t*w)*b)/math.sin(w)
def hatfit(b,P):
    """mũ nới rộng vừa mái tóc mới, tóc trên vành mũ ép sát đầu"""
    if HID[0] not in HATS:return
    H=b.j['head']
    for q in P:
        ms=set(np.unique(q.m.astype(str)));hr=any('hair' in m for m in ms)
        if hr:
            y=q.v[:,1]-H[1];o=q.v-(H+A(0,.095,.015));L=np.linalg.norm(o,axis=1,keepdims=True);k=smooth(.115,.140,y)[:,None];q.v=q.v-o/np.maximum(L,1e-5)*np.maximum(0,L-(.098 if HID[0]=='nell' else .118))*k
        elif isinstance(q.w,str) and q.w=='head' and not str(q.name).startswith('face') and not any(m.startswith('f_') for m in ms) and q.v[:,1].mean()>H[1]+.10:
            v=q.v.copy();c=A(H[0],0,H[2]-.0);v[:,0]=(v[:,0]-c[0])*1.24+c[0];v[:,2]=(v[:,2]-c[2]-.0)*1.20+c[2];q.v=v
def obst_(h,Pp):
    Q_=[q for q in Pp if getattr(q,'name',None) and re.match('collar|cape|mantle|paul|cup|pec|backplate|gorget|jacket|neckguard|ruff|drape|shoulder',str(q.name)) and not (isinstance(q.w,str) and q.w[:1]=='@')]
    if Q_:h.obstacle(Q_)
    K_=[q for q in Q_ if re.match('collar',str(q.name)) and q.v[:,1].max()>h.H[1]-.03]
    if K_:h.colr=bvh(np.vstack([q.v for q in K_]),np.vstack([q.t+o for q,o in zip(K_,np.cumsum([0]+[len(q.v) for q in K_[:-1]]))]))
def tuck(h,C):
    """tóc rơi vào trong cổ áo cao thì giấu ngọn trong cổ áo, không chọc thủng vải"""
    if not hasattr(h,'colr'):return C
    for i,p in enumerate(C):
        if p[1]>h.H[1]+.12 or i<4:continue
        c=A(0,p[1],0);d=p-c;d[1]=0;L=np.linalg.norm(d);q=h.colr.ray_cast(Vector(c),Vector(d/max(L,1e-5)),.6)
        if q[0] is not None and q[3]>L-.045:
            C=C[:min(len(C),i+2)].copy();o=C[i:]-c;o[:,1]=0;l=np.linalg.norm(o,axis=1,keepdims=True);m=max(.03,q[3]-.055);C[i:]-=o/np.maximum(l,1e-5)*np.maximum(0,l-m);return C if len(C)>=6 else C
    return C
def hair_rows(h,rows,back,wave=.02,wf=1.5,mat='hair',sub=1,push=True,tone=None):
    """mỗi hàng: n,az,e0,e1,w,out,L,g,lift,tw"""
    r=h.rg;H=[];wr=lambda a:(a+180)%360-180
    for q in rows:
        a0,a1=q['az'];n=q['n']
        for i in range(n):
            az=lerp(a0,a1,(i+.5)/n)+r.uniform(-.25,.25)*(a1-a0)/n;tw=q.get('tw',0);tw=tw(az) if callable(tw) else tw;out=q.get('out',.02);e0=q['e0']+r.uniform(-3,3);e1=q['e1']+r.uniform(-7,7);C=[]
            for t in np.linspace(0,1,8):p,d=h.scalp(wr(az+tw*t**1.3),lerp(e0,e1,t));C.append(p+d*(.004+out*math.sin(min(1,.12+t*.95)*math.pi*.62)))
            C=np.array(C);T=nrm(C[-1]-C[-3]);nn=nrm(C[-1]-h.c);L=q.get('L',.05)*r.uniform(.78,1.22);lf=q.get('lift',.3)*r.uniform(.6,1.3);g=q.get('g',.3)
            if L>.17:
                F=h.flow(C[-1],nrm(T+nn*lf),L,n=max(14,int(L*24)),grav=g,style=back,off=.010+out*.4,boff=.034,stiff=.6,wave=max(wave,.010)*r.uniform(.7,1.3),wf=wf,ph=r.uniform(0,6));C=np.vstack([C[:-1],F]);n0=len(C);C=tuck(h,C)
                if push and len(C)==n0:C=h.push(C,.014)
            else:k=np.linspace(0,1,6)[1:,None];C=np.vstack([C,C[-1]+T*L*k+nn*lf*L*k**1.6-A(0,1,0)*g*L*k**2])
            H+=h.clump(cr(C,24 if L<=.17 else 38),q['w']*r.uniform(.85,1.2),sub,mat=mat,spread=.8,root=.55,tip=1.35,sway=L>.045,**({'tone':tone} if tone is not None else {}))
    return H
def slick(h,line,L,g,back,wave,mat,sub,w=.0180):
    r=h.rg;H=[];un=lambda a,e:A(math.sin(a*D2)*math.cos(e*D2),math.sin(e*D2),math.cos(a*D2)*math.cos(e*D2))
    def hl(az):
        for el in np.arange(-36,88,2):
            p,_=h.scalp(az,el)
            if p[1]-h.H[1]>line(abs(az))+.002:return el
        return 60
    for t0,n,out,am in((.42,17,.018,112),(.20,19,.028,106),(.0,25,.036,102)):
        for i in range(n):
            a=lerp(-am,am,(i+.5)/n)+r.uniform(-2,2);sg=1 if a>=0 else -1;e_=hl(a);d0=un(a,max(e_,34) if abs(a)>66 else e_);d1=un(sg*lerp(179,150,min(1,abs(a)/am)),lerp(4,2,abs(a)/am));C=[]
            for t in np.linspace(t0,1,11):
                d=_sl(d0,d1,t);az=math.atan2(d[0],d[2])/D2;el=math.asin(np.clip(d[1],-1,1))/D2;p,dd=h.scalp(az,el);k=(t-t0)/(1-t0);C.append(p+dd*(.003+out*math.sin(min(1,.05+k*1.25)*math.pi*.60)))
            C=np.array(C);T=nrm(C[-1]-C[-3]);l=L*r.uniform(.8,1.15)*(1-.25*t0)
            if l>.12:
                F=tuck(h,np.vstack([C[:-1],h.flow(C[-1],nrm(T+A(0,0,-.25)),l,n=max(12,int(l*24)),grav=max(g,.35),style=back,off=.014,boff=.034,stiff=.6,wave=max(wave,.008),wf=1.4,ph=r.uniform(0,6))]));C=cr(h.push(F,.014) if not hasattr(h,'colr') else F,40)
            else:k=np.linspace(0,1,5)[1:,None];C=cr(np.vstack([C,C[-1]+T*l*k-A(0,1,0)*.3*l*k**2]),26)
            H+=h.clump(C,w*r.uniform(.85,1.2),sub,mat=mat,spread=.8,root=.10,tip=1.4,sway=l>.045)
    # gáy và tóc mai trước tai
    H+=hair_rows(h,[dict(n=15,az=(104,256),e0=34,e1=-20,w=.0175,out=.014,L=.06 if L<.3 else L*.8,g=max(.4,g),lift=.08)],back,wave,1.4,mat,1)
    H+=hair_rows(h,[dict(n=4,az=(k*62,k*82),e0=42,e1=12,w=.0125,out=.006,L=.030,g=.4,lift=.02) for k in(1,-1)],back,mat=mat,sub=1)
    return H
def flows(h,line,rings,back,grav=.42,L=.5,w=.018,off=.008,boff=.045,stick=1.1,sl=.42,stiff=.5,wave=.007,wf=1.1,d0=lambda az,r:A(math.sin(az*D2)*.35,.75-.3*r,-.8),sub=2,mat='hair',step=.022,prof=None,tone=None,laym=.0055,azs=None,push=True):
    """mái tóc cắt lớp: mọi lọn mọc từ xoáy đỉnh đầu, nằm sát sọ rồi buông; phủ kín thái dương và quanh tai"""
    i=HID[0];M=h.b.sex=='M';fr=sys._getframe(1);Pp=None
    while fr is not None and Pp is None:Pp=fr.f_locals.get('P');Pp=Pp if isinstance(Pp,list) else None;fr=fr.f_back
    if Pp:
        obst_(h,Pp)
    rg_=np.random.default_rng(sum(map(ord,i))*7+3);w=max(.0165,min(w,.0195))
    if i in SLICK:return slick(h,line,L*(.95 if L>.25 else .6),grav,back,wave,mat,1)
    top=[dict(n=9,az=(-52,52),e0=89,e1=60,w=w,out=.006 if i in HATS else .020,L=.0,g=0,lift=0)]
    if i in SPIKY:
        q=lambda n,a,e0,e1,l,lf,o:dict(n=n,az=a,e0=e0,e1=e1,w=w*1.02,out=o,L=l,g=-.05,lift=lf)
        k=min(1.25,max(.8,L/.26));R=[dict(n=17,az=(68,292),e0=36,e1=-20,w=w,out=.012,L=.07,g=.5,lift=.12),q(16,(60,300),58,10,.085*k,.75,.020),q(14,(48,312),74,34,.105*k,1.2,.026),q(11,(24,336),86,58,.115*k,1.9,.026),q(7,(-40,40),86,66,.095*k,2.0,.022)]
        if L>.4:R.insert(0,dict(n=15,az=(98,262),e0=40,e1=-14,w=w,out=.014,L=L,g=max(.3,grav),lift=.1))
        return hair_rows(h,R,back,wave,wf,mat,1,push,tone)
    sw=float(rg_.choice([-26,-14,12,24])) if M else float(rg_.choice([-8,0,8]));lf=(1.05 if i in LIFTY else float(rg_.uniform(.30,.70))) if M else .10;vol=.28 if i in HATS else float(rg_.uniform(.85,1.2))
    if M:
        R=[dict(n=17,az=(70,290),e0=36,e1=-20,w=w,out=.012*vol,L=.060,g=.45,lift=.12,tw=sw*.3),dict(n=16,az=(62,298),e0=57,e1=6,w=w,out=.020*vol,L=.070,g=.25,lift=lf*.7,tw=sw*.6),dict(n=14,az=(54,306),e0=75,e1=28,w=w,out=.028*vol,L=.072,g=.10,lift=lf,tw=sw),dict(n=11,az=(42,318),e0=88,e1=50,w=w,out=.034*vol,L=.066,g=.05,lift=lf*1.15,tw=sw*1.2)]
        if L>.24:  # dài: chỉ buông ở gáy, hai bên vẫn gọn
            R.insert(0,dict(n=15,az=(100,260),e0=44,e1=-10,w=w*1.05,out=.018,L=L*.92,g=max(.34,grav),lift=.10));R.insert(1,dict(n=13,az=(92,268),e0=62,e1=4,w=w*1.05,out=.024,L=L*.72,g=max(.34,grav),lift=.14))
    else:
        g=max(.42,grav);R=[dict(n=19,az=(68,292),e0=40,e1=-14,w=w*1.05,out=.018*vol,L=max(.12,L*.92),g=g,lift=lf),dict(n=17,az=(60,300),e0=62,e1=0,w=w*1.08,out=.026*vol,L=max(.12,L*.72),g=g,lift=lf+.05),dict(n=15,az=(52,308),e0=88,e1=12,w=w*1.10,out=.032*vol,L=max(.10,L*.48),g=g,lift=lf+.05)]
    tm=[dict(n=4,az=(k*50,k*74),e0=80,e1=(8 if M else 0),w=w*.92,out=.022*vol,L=(.055 if M else max(.10,L*.45)),g=.45 if M else max(.42,grav),lift=.10) for k in(1,-1)]
    return hair_rows(h,R[:-1]+tm+R[-1:]+top,back,wave,wf,mat,1,push,tone)
LINE=dict(short=lambda a:np.interp(a,[0,25,45,62,74,84,104,116,150,180],[.118,.120,.110,.080,.062,.092,.105,.03,-.02,-.035]),peak=lambda a:np.interp(a,[0,12,28,45,62,74,84,104,116,150,180],[.112,.126,.130,.120,.086,.064,.098,.112,.03,-.02,-.035]),fem=lambda a:np.interp(a,[0,25,45,62,74,84,104,116,150,180],[.128,.128,.116,.082,.060,.092,.105,.03,-.02,-.03]))
WPN=dict(parent='haR',local=1,pos=[0,-.092,.0],rot=[math.pi/2+.12,0,0])
def wnode(side='R',staff=False,**k):
    d=dict(WPN);d['parent']='ha'+side;d['pos']=[(-.012 if side=='L' else .012),-.088,.004];d['staff']=staff;d.update(k);return d
def jacket(b,mat='cloth',trim='gold',a0=12,a1=176,ytop=None,ybot=None,off=.013,open_=6,tw=.007,lap=True,lapm='metal',nu=30,wide=.0,name='jacket'):
    """áo khoác: hai vạt trước mở, lưng liền"""
    T=b.torso;Lv=levels(b);yt=(Lv['sh']+.055) if ytop is None else ytop;yb=(Lv['hip']+.0) if ybot is None else ybot;out=[]
    g=T.patch([(a0,yt-.012),(35,yt+.004),(66,yt-.045),(110,yt-.05),(145,yt),(a1+4,yt+.006)],[(a0+open_,yb-.01),(40,yb),(80,yb),(120,yb),(150,yb),(a1+4,yb)],off=lambda u,v:off+wide*v);out+=both(plate(g,mat,trim,tw=tw,nu=nu,nv=20,sides='tlb',out='y',w='body',name=name))
    if lap:
        g=T.patch([(a0-2,yt-.004),(a0+12,yt+.010),(44,yt+.0)],[(a0+1,Lv['waist']+.03),(a0+3,Lv['waist']+.05),(a0+22,Lv['chest']-.02)],off=lambda u,v:off+.010+.004*np.sin(v*math.pi),mid=[(a0-1,(yt+Lv['waist'])/2+.02),(a0+12,(yt+Lv['waist'])/2+.05),(50,Lv['chest']+.03)]);out+=both(plate(g,lapm,trim,tw=tw*.8,nu=12,nv=16,out='y',w='body',name='lapel'))
    return out
def eyemask(f,sd=-1,mat='gold',trim='gold',outer=None,inner=None,off=.004,fil=False):
    """mặt nạ khoét mắt; sd=-1 bên phải nhân vật"""
    ex,ey=f.ex,f.ey+.002;a=np.linspace(0,2*math.pi,25)[:-1];inn=inner or [(ex+.0295*np.cos(q),ey+.0165*np.sin(q)+.003*np.cos(q)) for q in a]
    o=outer or [(ex+np.interp(q,[0,.6,1.2,1.9,2.6,3.14,3.7,4.3,4.9,5.6,6.283],[.048,.058,.054,.046,.046,.040,.040,.044,.050,.050,.048])*np.cos(q),ey+np.interp(q,[0,.6,1.2,1.9,2.6,3.14,3.7,4.3,4.9,5.6,6.283],[.030,.058,.050,.040,.040,.030,.030,.034,.046,.040,.030])*np.sin(q)) for q in a]
    I=np.array(inn+[inn[0]])*[sd,1];O_=np.array(o+[o[0]])*[sd,1];ci,co_=Curve(I),Curve(O_);at=facefn(f)
    U=np.linspace(0,1,49);V=np.linspace(0,1,9);UU,VV=np.meshgrid(U,V);Q=ci(UU)*(1-VV[...,None])+co_(UU)*VV[...,None];G=at(Q[...,0],Q[...,1],off)
    def fn(u,v):c=[np.clip(v,0,1).ravel()*8,np.clip(u,0,1).ravel()*48];return np.stack([map_coordinates(G[...,i],c,order=1).reshape(u.shape) for i in range(3)],-1)
    return [plate(fn,mat,trim,tw=.0030,ht=.0016,th=.003,nu=46,nv=6,sides='tb',out=('c',*(f.H+A(0,.05,0))),w='head',name='mask')]
def cardtex(out):
    """lá bài: 4 mặt + lưng, 1280x384, lấy từ bộ bài dựng 3D"""
    if os.path.exists('/home/claude/game3/art/fx-cards.webp'):
        from PIL import Image
        q=Image.open('/home/claude/game3/art/fx-cards.webp').convert('RGBA').resize((1280,384),Image.LANCZOS);b=Image.new('RGBA',q.size,(150,96,30,255));b.alpha_composite(q);b.convert('RGB').save(out);return out
    from PIL import Image,ImageDraw
    W,H=1280,384;im=Image.new('RGB',(W,H),(20,10,40));d=ImageDraw.Draw(im,'RGBA')
    def suit(cx,cy,s,k,c):
        P=[];a=np.linspace(0,2*math.pi,60)
        if k==1:x=16*np.sin(a)**3;y=-(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a));P=[list(zip(cx+x/17*s,cy+y/17*s))]
        elif k==0:x=16*np.sin(a)**3;y=(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a));P=[list(zip(cx+x/17*s,cy-s*.1+y/17*s)),[(cx,cy),(cx+s*.42,cy+s*1.05),(cx-s*.42,cy+s*1.05)]]
        elif k==2:P=[[(cx,cy-s*1.1),(cx+s*.75,cy),(cx,cy+s*1.1),(cx-s*.75,cy)]]
        else:
            for ox,oy in((0,-.5),(-.5,.22),(.5,.22)):P.append(list(zip(cx+ox*s+np.cos(a)*s*.45,cy+oy*s+np.sin(a)*s*.45)))
            P.append([(cx,cy),(cx+s*.4,cy+s),(cx-s*.4,cy+s)])
        for p in P:d.polygon(p,fill=c)
    for i in range(5):
        x=i*256
        if i<4:
            d.rounded_rectangle([x+4,4,x+251,379],22,fill=(248,240,222));d.rounded_rectangle([x+16,16,x+239,367],14,outline=(214,160,60),width=6);c=(150,20,60) if i%2 else (70,20,130);suit(x+128,192,66,i,c);suit(x+44,52,15,i,c);suit(x+212,332,15,i,c)
        else:
            d.rounded_rectangle([x+4,4,x+251,379],22,fill=(66,22,130));d.rounded_rectangle([x+14,14,x+241,369],14,outline=(236,180,80),width=6)
            for k in range(-8,16):d.line([(x+16+k*30,18),(x+16+k*30+350,368)],fill=(236,180,80,70),width=2);d.line([(x+16+k*30,368),(x+16+k*30+350,18)],fill=(236,180,80,70),width=2)
            d.rectangle([x-20,0,x+3,384],fill=(248,240,222)) if 0 else None;d.ellipse([x+68,132,x+188,252],fill=(66,22,130),outline=(236,180,80),width=6);suit(x+128,192,32,0,(236,180,80))
    im.save(out);return out
def card(i,w=.063,h=.095,W='@cards',M=None,o=(0,0,0),bend=0):
    """một lá bài hai mặt"""
    r=.006;q=[(w/2-r,-h/2),(w/2,-h/2+r),(w/2,h/2-r),(w/2-r,h/2),(-w/2+r,h/2),(-w/2,h/2-r),(-w/2,-h/2+r),(-w/2+r,-h/2)];v=[];uv=[];t=[]
    for s,k in((1,i),(-1,4)):
        o0=len(v);v+=[(0,0,s*.0006)]+[(x*s,y,s*.0006) for x,y in q];uv+=[((k+.5)/5,.5)]+[((k+.5+x/w*.96)/5,.5+y/h*.96) for x,y in q];t+=[[o0,o0+1+j,o0+1+(j+1)%8] for j in range(8)]
    p=Part(np.array(v),np.array(t),'cards',np.array(uv),W);return xf(p,M,o)
def robe_mats():pass
def ringplate(r0,r1,z=0,th=.012,mat='metal',trim='gold',n=72,tw=.006,w=None,o=(0,0,0),M=None,name='ring'):
    """vành phẳng trong mặt xy"""
    p=plate(lambda u,v:np.stack([np.sin(u*2*math.pi)*(r1+(r0-r1)*v),np.cos(u*2*math.pi)*(r1+(r0-r1)*v),0*u+z],-1),mat,trim,tw=tw,ht=.003,th=th,nu=n,nv=2,sides='tb',out=A(0,0,1),back=True,backmat=mat,w=w,name=name);return xf(p,M,o)

def hoodhair(h,H,L=.42,mat='hair',ws=(.013,.015,.012),x0=(.030,.050,.066),x1=(.070,.092,.108),ps=(.50,.62,.40)):
    """tóc buông ra khỏi miệng mũ trùm"""
    out=[]
    for s_ in(1,-1):
        for a,b_,w,l in zip(x0,x1,ws,ps):
            p,d=h.scalp(math.degrees(a/.075)*s_,58);l=L*l/.5;C=cr([p,H+A(s_*a*1.0,.135,.118),H+A(s_*(a*1.12),.070,.124),H+A(s_*b_*.92,-.045,.112),H+A(s_*b_*1.02,-.045-l*.45,.135),H+A(s_*b_*.96,-.045-l*.85,.150),H+A(s_*b_*1.08,-.045-l,.148)],26);out+=h.clump(h.push(C,.012),w,2,mat=mat)
    return out

def bangs(h,f,L,mat='hair',sub=2,off=.012,spread=.6):
    """tóc mái mọc từ đỉnh đầu đổ xuống trán: (góc gốc, x giữa trán, x ngọn, y ngọn, bản rộng)"""
    at=facefn(f);out=[];r=h.rg;hk=.35 if HID[0] in HATS else 1.
    for az,xm,xe,ye,w in sorted(L,key=lambda q:-abs(q[0])):
        P=[h.scalp(az*.55,87)[0]+A(0,.006,0)]
        for k,e,q in((.75,76,.013),(.92,64,.018),(1.,53,.019)):p,d=h.scalp(az*k,e);P.append(p+d*q*hk)
        P+=[at(np.array([xm]),np.array([.114]),off+.010)[0],at(np.array([(xm+xe*1.5)/2.5]),np.array([lerp(.114,ye,.55)]),off+.006)[0],at(np.array([xe]),np.array([ye]),off*.85)[0]];out+=h.clump(cr(P,28),w*1.16,2,mat=mat,spread=.75,sway=False,root=.5,tip=1.5)
    return out
def curtain(s=1,w=.0135,y=.02):
    """mái ngố rẽ ngôi giữa"""
    out=[]
    for k in(1,-1):out+=[(k*4,k*.012,k*.030,.082*s,w*.8),(k*9,k*.024,k*.052,.066*s,w),(k*18,k*.038,k*.074,.045*s,w*1.05),(k*30,k*.054,k*.086,y,w*1.1),(k*46,k*.070,k*.090,y-.02,w)]
    return out
def fringe(ye=.078,w=.0135,n=9,wd=.062,j=.006,seed=2):
    r=np.random.default_rng(seed);return [(x/wd*46,x*.86,x*1.05,ye+r.uniform(-j,j)-.10*max(0,abs(x)-.045),w*r.uniform(.85,1.15)) for x in np.linspace(-wd,wd,n)]

def feather(p,d,L,w,ref,mat='plume',edge=None,bend=.0,up=(0,1,0),W=None,n=7,h=.0035):
    """một lông vũ: phiến bầu, gân giữa nổi, đầu tròn"""
    p=np.asarray(p,float);d=nrm(np.asarray(d,float));u=np.asarray(up,float);C=[p-d*.004,p+d*L*.34+u*bend*L*.5,p+d*L*.70+u*bend*L*.55,p+d*L]
    return spike(C,w,h,mat,edge=edge or mat,n=n,ref=ref,w=W,prof=lambda t:np.interp(t,[0,.10,.45,.78,.93,1],[.30,.62,1.,.95,.62,.10]))
def birdwing(o,k,W,sc=1.,pts=((.0,.0,.0),(.20,.30,.05),(.50,.50,.04),(.86,.46,-.02)),mat='plume',mat2='plume2',gold='gold',np_=11,ns=9,L=.92,armor=True,seed=3,drop=0.):
    """cánh lông vũ ba lớp, k=±1 là phía; hệ trục: x ra ngoài, y lên, z ra sau"""
    r=np.random.default_rng(seed);out=[];X=lambda q:A(o[0]+k*q[0]*sc,o[1]+q[1]*sc,o[2]-q[2]*sc);C=Curve(np.array([X(q) for q in pts],float));Z=A(0,0,1)
    _pf=lambda t:np.interp(t,[0,.08,.30,.66,.88,.96,1],[.26,.52,.92,1.,.80,.46,.06])
    def fw(p,d,l,w,m,curl,n,j=0):
        # phiến rộng, cong lưỡi liềm nhẹ về phía sau, xếp so le để chồng mí
        s_=nrm(A(d[1],-d[0],0))*k;p=p+Z*(.0022*(j%2));Cv=[p-d*.004,p+d*l*.34-s_*curl*l*.35,p+d*l*.70-s_*curl*l*.18+Z*(-.02*l),p+d*l+s_*curl*l*.45-Z*(.055*l)]
        return spike(Cv,w,.0024,m,edge=m,n=n,ref=Z,w=W,prof=_pf)
    np_=int(np_*1.25);ns=int(ns*1.3)
    dirv=lambda a,z=0:nrm(A(k*math.cos(a*D2),math.sin(a*D2),-z))
    # sơ cấp: xoè từ cổ tay ra ngọn
    for i in range(np_):
        t=i/(np_-1);p=C(np.array([lerp(1.0,.62,t)]))[0];a=lerp(40,-66,t**.92)-drop;l=L*sc*(1-.28*t+.10*math.sin(t*math.pi))*r.uniform(.97,1.03);out.append(fw(p+Z*(.004*t),dirv(a,.05),l,.052*sc*(1.04-.08*t),mat,.10,11,i))
    # thứ cấp
    for i in range(ns):
        t=i/(ns-1);p=C(np.array([lerp(.60,.10,t)]))[0];a=lerp(-68,-98,t)-drop;l=L*sc*lerp(.70,.40,t)*r.uniform(.97,1.03);out.append(fw(p+Z*(.006+.003*t),dirv(a,.10),l,.054*sc,mat,.06,9,i))
    # lông phủ hai hàng
    for row,(q0,q1,l0,l1,n,wd,z) in enumerate(((1.0,.06,.42,.24,17,.030,.016),(1.0,.04,.22,.14,20,.024,.026))):
        for i in range(n):
            t=i/(n-1);p=C(np.array([lerp(q0,q1,t)]))[0];a=lerp(22,-96,t**.8)-drop;l=sc*lerp(l0,l1,t)*r.uniform(.94,1.06);out.append(fw(p+Z*z,dirv(a,.02),l,wd*1.38*sc,mat2 if row==0 else mat,.05,7,i));
            if row==1:out.append(fw(p-Z*.012,dirv(a,.02),l*1.5,wd*1.38*sc,mat2,.05,6,i))
    # xương cánh dát vàng
    if armor:
        V=C(np.linspace(0,1,26));out.append(tube(V+Z*.020,.0155*sc,gold,raw_=True,k=8,taper=lambda t:1-.55*t,w=W))
        for t in(.12,.34,.62,.86):
            q=C(np.array([t]))[0]+Z*.026;d=nrm(C(np.array([min(1,t+.05)]))[0]-C(np.array([t-.05]))[0]);u=nrm(np.cross(d,Z)*-k);out.append(spike([q-u*.018*sc,q+u*.030*sc,q+u*.075*sc+d*.035*sc],.013*sc,.008*sc,gold,n=9,ref=Z,w=W));out+=gem(q+Z*.010*sc,Z,A(0,1,0),.0095*sc,.0125*sc,'gem',gold,'oval',w=W)
    return out

def batwing(o,k,W,sc=1.,bone='bone',wing='wing',vein='vein',tipm='gold'):
    """cánh da có xương và mạch sáng"""
    P=[];X=lambda x,y,z:A(o[0]+k*x*sc,o[1]+y*sc,o[2]-z*sc);
    el=X(.20,.30,.13);wr=X(.42,.50,.10);tips=[X(.98,.40,.02),X(.92,.10,.06),X(.72,-.16,.10),X(.44,-.30,.12)]
    P.append(tube([o,X(.10,.12,.09),el],.018,bone,n=10,k=8,taper=lambda t:1-.35*t,w=W));P.append(tube([el,X(.30,.44,.13),wr],.0125,bone,n=10,k=8,w=W));P.append(spike([wr,wr+A(k*.02,.06,.01),wr+A(k*.055,.115,.05)],.012,.010,tipm,n=8,w=W,ref=A(0,0,1)))
    F=[]
    for i,tp in enumerate(tips):
        m=(wr+tp)/2+A(k*[.05,.07,.06,.03][i],[.10,.05,.02,-.01][i],-.03);C=cr([wr,m,tp],16);F.append(C);P.append(tube(C,.0085,bone,raw_=True,k=6,taper=lambda t:1-.75*t,w=W));P.append(spike([C[-2],C[-1],C[-1]+nrm(C[-1]-C[-3])*.05],.006,.005,tipm,n=6,w=W))
    root=[wr+(el-wr)*t for t in np.linspace(0,1,8)]+[el+(o-el)*t for t in np.linspace(.12,1,8)];F.append(np.array(root))
    for i in range(4):
        c1,c2=Curve(F[i]),Curve(F[i+1])
        def g(u,v,c1=c1,c2=c2,i=i):
            a,b_=c1(v),c2(v);s=np.sin(u*math.pi)[...,None];hem=(.16 if i<3 else .12)*(v**6)[...,None]*s;m=a*(1-u[...,None])+b_*u[...,None];return m-(m-wr)*hem+A(0,0,-.030)*s*v[...,None]
        P.append(plate(g,wing,vein if 0 else bone,tw=.004,ht=.0015,th=.002,nu=14,nv=16,out=A(0,0,1),back=True,backmat=wing,w=W,sides='b',name='wingm'))
        rr=np.random.default_rng(i+3)
        for q in range(3):
            x=rr.uniform(.2,.8);u=x+np.cumsum(rr.normal(0,.035,12));v=np.linspace(.12,rr.uniform(.6,.9),12);P+=filig(g,[np.stack([np.clip(u,.03,.97),v],1)],r=.0022,h=.0035,mat=vein,out=A(0,0,1),w=W)
    return P

def chainon(C,l=.046,r=.0068,wd=.030,mat='iron',w='body',ref=None,sway=None,n=14):
    """xích thật: mắt xích đan vuông góc chạy theo đường cong C"""
    C=np.asarray(C,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];m=max(2,int(d[-1]/(l*.74)));out=[]
    for i in range(m):
        t=(i+.5)/m*d[-1];p=np.array([np.interp(t,d,C[:,j]) for j in range(3)]);q=np.array([np.interp(min(t+.01,d[-1]),d,C[:,j]) for j in range(3)]);q0=np.array([np.interp(max(t-.01,0),d,C[:,j]) for j in range(3)]);T=nrm(q-q0);R=ref(p) if callable(ref) else (A(0,0,1) if ref is None else np.asarray(ref,float));N=nrm(np.cross(T,R));B=np.cross(N,T);S=N if i%2 else nrm(B*.85+N*.5) if 0 else (N if i%2 else B)
        a=np.linspace(0,2*math.pi,n,endpoint=False);h=l/2-wd/2+r*.4;x=np.cos(a)*(wd/2-r);y=np.sin(a)*(wd/2-r)+np.sign(np.sin(a))*h;P_=p+S*x[:,None]+T*y[:,None];P_=np.vstack([P_,P_[:1]]);tb=tube(P_,r,mat,raw_=True,k=6,w=w);out.append(tb)
    return out

def subdiv(p,sel,times=1):
    """chia nhỏ các tam giác được chọn (nội suy uv, trọng số)"""
    for _ in range(times):
        t=p.t[sel];e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1);u,inv=np.unique(e,axis=0,return_inverse=True);inv=inv.ravel();n=len(p.v);k=len(t);m=n+inv;a,b_,c=m[:k],m[k:2*k],m[2*k:]
        mid=lambda x:(x[u[:,0]]+x[u[:,1]])/2
        new=np.concatenate([np.stack([t[:,0],a,c],1),np.stack([a,t[:,1],b_],1),np.stack([c,b_,t[:,2]],1),np.stack([a,b_,c],1)]);mt=np.asarray(p.m,object)
        p.v=np.vstack([p.v,mid(p.v)]);p.uv=np.vstack([p.uv,mid(p.uv)]);p.w=np.vstack([p.w,mid(p.w)])
        for q in('tone','sway'):
            x=getattr(p,q,None)
            if isinstance(x,np.ndarray) and len(x)==n:setattr(p,q,np.r_[x,mid(x)])
        p.t=np.vstack([p.t[~sel],new]);p.m=np.concatenate([mt[~sel],np.tile(mt[sel],4)]);sel=np.r_[np.zeros((~sel).sum(),bool),np.ones(len(new),bool)]
    return p
def relax(p,mat,Lv,n=26):
    """làm mịn mặt da trước khi đắp cơ, bỏ vết gãy của lưới gốc"""
    from scipy.sparse import coo_matrix
    v=p.v;_,pid=np.unique(np.round(v*2e4).astype(np.int64),axis=0,return_inverse=True);pid=pid.ravel();N=pid.max()+1;t=pid[p.t];E=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);E=np.concatenate([E,E[:,::-1]]);A_=coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(N,N)).tocsr();A_.data[:]=1.;dg=np.asarray(A_.sum(1)).ravel();X=np.zeros((N,3));X[pid]=v
    k=np.zeros(N);on=np.asarray(p.m,object)==mat;k[np.unique(t[on])]=1;k[np.unique(t[~on])]=0;y=X[:,1];k*=smooth(Lv['neck']+.0,Lv['sh']+.02,y)*smooth(Lv['hip']-.03,Lv['hip']+.03,y)*smooth(.19,.15,abs(X[:,0]))
    for _ in range(n):
        for f_ in(.55,-.565):X=X+(A_@X/np.maximum(dg,1)[:,None]-X)*(k*f_)[:,None]
    p.v=X[pid];return p
def muscles(p,b,k=1.,times=1,mat='bodyskin'):
    """nổi khối cơ ngực, bụng, lưng, tay trên thân trần"""
    sel=np.asarray(p.m,object)==mat;c=p.v[p.t].mean(1);sel&=c[:,1]<levels(b)['neck']+.02;p=subdiv(p,sel,times);T=b.torso;Lv=levels(b);TJ=None
    if times>1:
        c=p.v[p.t].mean(1);xs=(np.asarray(p.m,object)==mat)&(c[:,2]>.055)&(abs(c[:,0])<.125)&(c[:,1]>Lv['hip']+.01)&(c[:,1]<Lv['chest']+.02);key=lambda X:[tuple(q) for q in np.round(X*2e5).astype(np.int64)];ct=p.t[~xs];CE=np.concatenate([ct[:,[0,1]],ct[:,[1,2]],ct[:,[2,0]]]);V0=p.v.copy();p=subdiv(p,xs,1);K_={}
        for n_,q in enumerate(key(p.v)):K_.setdefault(q,[]).append(n_)
        TJ=[(K_[m],K_[a_],K_[b_]) for m,a_,b_ in zip(key((V0[CE[:,0]]+V0[CE[:,1]])/2),key(V0[CE[:,0]]),key(V0[CE[:,1]])) if m in K_ and a_ in K_ and b_ in K_]
    p=relax(p,mat,Lv);cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];v=p.v;y=v[:,1];zc=np.interp(y,T.y,T.zc);dx,dz=v[:,0],v[:,2]-zc;a=np.degrees(np.arctan2(dx,dz));aa=abs(a);R=np.hypot(dx,dz);arm=p.w[:,[JN.index(q) for q in('shL','shR','elL','elR','haL','haR')]].sum(1);tw=np.clip(1-arm*1.6,0,1)
    el=lambda a0,y0,ra,ry,pw=.7:np.clip(1-((aa-a0)/ra)**2-((y-y0)/ry)**2,0,1)**pw
    # khối cơ mặt trước theo giải phẫu: u = lệch ngang chia nửa bề rộng thân, h = 0 ở eo, 1 ở ngực, 1.5 ở vai
    B_=np.maximum(np.array(T.r(np.full(len(y),88.),y)),.05);u=abs(dx)/B_;U_=cy-wy;h=(y-wy)/U_;fr=smooth(-.012,.022,dz);m_=U_/.188
    sq=lambda x,c,r,pw=4.:np.clip(1-np.abs((x-c)/r)**pw,0,1)**.5
    # ngực: hai tấm dày, mép dưới cong và gờ rõ, tan dần lên xương đòn
    lo=.835-.075*np.exp(-((u-.46)/.26)**2)+.30*np.clip(u-.62,0,1)**1.2;e=h-lo;px=smooth(.035,.17,u)*smooth(1.06,.80,u)
    pec=smooth(-.015,.105,e)*(1-.80*smooth(.16,.62,e))*px;f=.0215*pec-.0050*np.exp(-((e+.030)/.034)**2)*smooth(.10,.24,u)*smooth(.98,.74,u)
    f+=.0035*np.exp(-((h-(.97+.16*u))/.012)**2)*0
    # bụng: hai cột bốn hàng, khối phồng tròn cạnh, hàng dưới dài
    uo=np.interp(h,[-.75,-.40,0,.35,.80],[.20,.34,.455,.49,.50]);ui=.030;uc=(uo+ui)/2;ur=(uo-ui)/2;hh=h-.055*(u/.5)**2;bl=0*h
    for h1,h0,am in((.785,.565,.0112),(.545,.295,.0122),(.275,.015,.0118),(-.010,-.66,.0074)):bl=np.maximum(bl,sq(u,uc,ur,2.6)*sq(hh,(h1+h0)/2,(h1-h0)/2,2.7 if am>.01 else 2.2)*am)
    f+=bl;ab=smooth(uo+.035,uo-.02,u)*smooth(-.72,-.45,h)*smooth(.83,.76,h);f-=.0032*np.exp(-(u/.020)**2)*smooth(-.70,-.30,h)*smooth(1.30,1.0,h)
    sl=np.exp(-((u-uo-.030)/.034)**2)*smooth(-.70,-.35,h)*smooth(.86,.70,h);f-=.0050*sl
    # cơ răng cưa, cơ chéo, rãnh chữ V
    ser=0*h
    for i in range(4):uu,hc=.875-.050*i,.86-.150*i;ca,sa=.90,.44;p1=(u-uu)*B_/U_*ca+(h-hc)*sa;p2=-(u-uu)*B_/U_*sa+(h-hc)*ca;ser=np.maximum(ser,np.clip(1-(p1/.155)**2-(p2/.056)**2,0,1)**.6)
    f+=.0080*ser+.0085*np.clip(1-((u-.80)/.30)**2-((h+.16)/.36)**2,0,1)**.8
    vl=np.exp(-((h-(-.80+.86*(u-.16)))/.050)**2)*smooth(.16,.26,u)*smooth(.80,.62,u);f-=.0058*vl
    # xương đòn và hõm cổ
    cl=np.exp(-((h-(1.560+.10*u))/.045)**2)*smooth(.06,.16,u)*smooth(.92,.70,u);f+=.0036*cl
    f=f*fr*m_;dk=(.40*np.exp(-((e+.028)/.042)**2)*smooth(.10,.24,u)*smooth(1.,.76,u)+.34*ab*(1-np.clip(bl/.0074,0,1))+.24*sl+.24*vl+.16*np.exp(-(u/.030)**2)*smooth(.80,.95,h)*smooth(1.42,1.20,h))*fr
    f+=.012*el(132,cy-.010,34,.110,.7)-.0070*np.exp(-((aa-180)/6.)**2)*smooth(sy+.04,sy,y)+.0060*el(164,wy+.03,13,.10,.7)+.0060*el(150,sy-.01,24,.050,.7)
    d=np.stack([dx/np.maximum(R,1e-4),0*y,dz/np.maximum(R,1e-4)],1);v=v+d*(f*tw*k)[:,None];tone=1-np.clip(dk,0,.55)*tw*min(1.,.55+.45*k)
    for S,kk in(('L',1),('R',-1)):
        for nm,E in(('ua',((8,.16,95,.26,.0085),(0,.56,60,.30,.0105),(182,.50,62,.34,.0095),(90,.36,40,.20,.0040))),('fa',((60,.22,70,.30,.0070),(200,.24,60,.30,.0050)))):
            L=b.limbs[nm+S];j='sh' if nm=='ua' else 'el';q=v-L.a;t=(q@L.x)/L.L;o_=q@L.o;f_=q@L.f;an=np.degrees(np.arctan2(o_,f_));w=np.clip(p.w[:,JN.index(j+S)]*1.3-.15,0,1);g=0
            for a0,t0,ra,rt,h in E:da=(an-a0+180)%360-180;g=g+h*np.clip(1-(da/ra)**2-((t-t0)/rt)**2,0,1)**.7
            if nm=='ua':g=g-.0035*np.exp(-((t-.36-.0010*abs(an))/.035)**2)
            rr=np.maximum(np.hypot(o_,f_),1e-4)[:,None];v=v+((L.o*o_[:,None]+L.f*f_[:,None])/rr)*(g*w*k)[:,None];tone=tone*(1-np.clip(-g,0,.004)/.004*.22*w)
    for m_i,a_i,b_i in TJ or():v[m_i]=(v[a_i[0]]+v[b_i[0]])/2
    p.v=v;p.tone=(p.tone if isinstance(getattr(p,'tone',None),np.ndarray) and len(p.tone)==len(v) else np.ones(len(v)))*tone;return p

def tmask(M=None,o=(0,0,0),s=1.,ma='maska',mb='maskb',trim='gold',eye='glow',mood=1,w='head',seam=True,back=True,brow='maskb'):
    """mặt nạ sân khấu hai nửa: mood 1 cười, -1 mếu; tâm ở sống mũi, nhìn về +z, cao ~0.24"""
    M=np.eye(3) if M is None else M;o=np.asarray(o,float);out=[]
    W_=lambda y:np.interp(y,[-.128,-.110,-.080,-.040,.010,.060,.100,.120],[.012,.036,.058,.073,.080,.080,.066,.046])
    def S(x,y,off=0.):
        x=np.asarray(x,float);y=np.asarray(y,float);r=np.clip(abs(x)/np.maximum(W_(y),1e-3),0,1);z=.060*np.sqrt(np.clip(1-(r*.985)**2.1,0,1))*(1-.18*np.clip((y-.05)/.08,0,1)**2)-.010*np.clip((-y-.06)/.07,0,1)**2
        z=z+.017*np.exp(-(x/.0115)**2)*np.exp(-((y+.012)/.026)**2)+.007*np.exp(-(x/.010)**2)*smooth(-.03,.03,y)*smooth(.075,.04,y)-.0075*np.exp(-((abs(x)-.032)/.017)**2-((y-.018)/.014)**2)+.0045*np.exp(-((abs(x)-.044)/.018)**2-((y+.030)/.018)**2)+.004*np.exp(-((abs(x)-.030)/.022)**2-((y-.046)/.010)**2)
        P_=np.stack([x,y,z+off],-1)*s;return P_@M.T+o
    n=M@A(0,0,1)
    for sd,m_ in((1,ma),(-1,mb)):
        g=lambda u,v,sd=sd:S(sd*u*W_(lerp(.120,-.128,v)),lerp(.120,-.128,v));out.append(plate(g,m_,trim,tw=.0030*s**.5,ht=.0014*s,th=.003*s,nu=15,nv=26,sides='tbr',out=n,back=back,backmat='dark',w=w,name='tmask'))
        # mắt lưỡi liềm và lông mày
        ex=np.linspace(-1,1,13);cv=.010*mood
        e=lambda u,v,sd=sd:S(sd*(.034+(u-.5)*.040),.015+cv*(1-(u*2-1)**2)-.004*mood+(.5-v)*(.0135*np.sqrt(np.clip(1-(u*2-1)**2,0,1))+.0012)+.004*(u-.5),.0022);out.append(plate(e,'dark','dark',tw=0,nu=12,nv=3,out=n,w=w,wall=False))
        e2=lambda u,v,sd=sd:S(sd*(.034+(u-.5)*.030),.015+cv*(1-(u*2-1)**2*.6)-.004*mood+(.5-v)*(.0072*np.sqrt(np.clip(1-(u*2-1)**2,0,1))+.0006)+.004*(u-.5),.0036);out.append(plate(e2,eye,eye,tw=0,nu=10,nv=2,out=n,w=w,wall=False))
        x=np.linspace(0,1,12);C=S(sd*lerp(.016,.060,x),.046+.010*np.sin(x*math.pi)+(-.012*(1-x) if mood<0 else .006*x),.0024);out.append(tube(C,.0030*s,mb if m_==ma else ma,raw_=True,k=5,taper=lambda t:np.interp(t,[0,.4,1],[.5,1,.2]),w=w))
        # miệng
        u_=lambda u:(u*.036);yc=lambda u:-.064+(.030*u**1.6 if mood>0 else -.026*u**1.6+.012);th_=lambda u:.0155*(1-u**1.5)+.0012
        g=lambda u,v,sd=sd:S(sd*u_(u),yc(u)+(.5-v)*th_(u)*1.25,.0022);out.append(plate(g,'dark','dark',tw=0,nu=10,nv=3,out=n,w=w,wall=False));C=S(sd*u_(x),yc(x)+th_(x)*.62,.003);out.append(tube(C,.0016*s,trim,raw_=True,k=5,w=w))
        # giọt lệ / kim cương trên má
        if (sd>0)==(mood>0):q=S(np.array([sd*.040]),np.array([-.020]),.003)[0];out.append(spike([q+M@A(0,.014*s,0),q,q-M@A(0,.018*s,0)],.0062*s,.0022*s,eye,n=8,ref=n,w=w,prof=lambda t:np.interp(t,[0,.45,1],[0,1,0])))
    if seam:y=np.linspace(.120,-.126,22);out.append(tube(S(0*y,y,.0010),.0018*s,trim,raw_=True,k=5,w=w))
    return out
def harlequin(out,cols,line='#e8c060',nx=6,ny=8,N=1024,lw=5):
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(N,N),cols[0]);d=ImageDraw.Draw(im);cw,ch=N/nx,N/ny;r=np.random.default_rng(3)
    for j in range(-1,2*ny+2):
        for i in range(-1,nx+2):
            cx=(i+(.5 if j%2 else 0))*cw;cy=j*ch/2;c=cols[(i*2+j)%len(cols)] if j%2==0 else cols[(i+j+1)%len(cols)];d.polygon([(cx,cy-ch/2),(cx+cw/2,cy),(cx,cy+ch/2),(cx-cw/2,cy)],fill=c)
    for j in range(-1,2*ny+2):
        for i in range(-1,nx+2):cx=(i+(.5 if j%2 else 0))*cw;cy=j*ch/2;d.line([(cx,cy-ch/2),(cx+cw/2,cy),(cx,cy+ch/2),(cx-cw/2,cy),(cx,cy-ch/2)],fill=line,width=lw)
    a=np.asarray(im).astype(np.float32);a*=(1-.10*r.random((N,N,1)));Image.fromarray(a.clip(0,255).astype(np.uint8)).save(out);return out
def bell(o,r=.017,mat='gold',w='head',M=None):
    M=np.eye(3) if M is None else M;return [lathe([(0,r),(r*.5,r*.86),(r*.86,r*.5),(r,0),(r*.86,-r*.5),(r*.5,-r*.86),(0,-r)],mat,16,o=o,M=M,w=w),ring3(r*1.02,r*.10,mat,18,w=w,o=o,M=M@rotx(math.pi/2)),lathe([(0,.003),(r*.22,.002),(r*.22,-.002),(0,-.003)],'dark',8,o=np.asarray(o)-M@A(0,r*.97,0),M=M,w=w)]
def ruff(b,y,r0=.045,r1=.155,n=22,amp=.020,mat='white',trim='gold',drop=.02,w=None,off=.012):
    """cổ bèo xếp nếp"""
    T=b.torso
    def fn(u,v):a=u*359.99;p=T(a,0*u+y-.014*np.cos(a*D2),off);d=np.stack([np.sin(a*D2),0*a,np.cos(a*D2)],-1);k=v**.8;q=p+d*((r1*k*(1+.12*abs(np.sin(a*D2))))[...,None]);q[...,1]=p[...,1]+.016-drop*v*2.2+amp*np.sin(u*n*2*math.pi)*(.25+.75*v)*1.;return q
    return [plate(fn,mat,trim,tw=.005,ht=.002,th=.0025,nu=n*8,nv=8,sides='b',out='y',back=True,backmat=mat,w=w or {'chest':.75,'neck':.25},name='ruff',tone=lambda u,v:.66+.30*v+.12*np.sin(u*n*2*math.pi))]
