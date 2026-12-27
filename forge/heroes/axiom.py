from common import *
SEX='M';LIGHT=('#f4f8ff','#3f8fff','#ff4a4a');META=dict(c1='#3f8fff',c2='#ff5a5a')
def build(b,D):
    f=Face(b,eyeh=.76,browang=.45,low=1.16);SK='#e8cbbb';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris=['#ff2020','#ff2020'],iris2='#ffc0a0',brow='#16203c',line='#0c0f1c',emit=1.2,lips='#b07068',blush=.05,contour=.62)
    mats(M,b,D,SK,main='#1450d8',mainr=.22,coat=.7,gold='#aeb9cc',goldr=.22,suit='#121a30',cloth='#16245a',lining='#0c1a48',gem='#ff2430',glow='#38b8ff',boot='#101626',glove='#10182c',leather='#1a2238',white=dict(c='#dfe6f2',metal=.5,rough=.3,coat=.5),mech=dict(c='#2a3246',metal=.9,rough=.36,noise=.08),red=dict(c='#ff2430',rough=.3,emit=3.,ec='#ff2430'))
    P.append(vhair(b,f,D,('#070c1c','#1c3a86','#6fb4ff'),grow=1.02));M['hair']=hair_mat('hair',D+'/hair.png');P.append(under(b))
    # ---- nửa mặt máy (bên phải nhân vật: x âm)
    fn=facepatch(f,[(-.002,.150),(-.030,.150),(-.062,.125),(-.090,.085)],[(-.002,-.060),(-.022,-.052),(-.052,-.030),(-.088,.020)],mid=[(-.0015,.05),(-.030,.05),(-.062,.055),(-.092,.055)],off=.0045);P.append(plate(fn,'white','gold',tw=.0032,ht=.0015,th=.0035,nu=20,nv=26,out=('c',*(H+A(0,.05,0))),w='head',name='mask'))
    for (t,bt) in(([(-.004,.150),(-.034,.148),(-.060,.128)],[(-.004,.092),(-.030,.092),(-.058,.090)]),([(-.010,.020),(-.034,.026),(-.070,.036)],[(-.012,-.048),(-.034,-.040),(-.060,-.012)])):
        g=facepatch(f,t,bt,off=.0078);P.append(plate(g,'metal','gold',tw=.0025,ht=.0014,th=.003,nu=12,nv=8,out=('c',*(H+A(0,.05,0))),w='head'))
    at=facefn(f);e=at(np.array([-.043]),np.array([.0575]),.004)[0];n=nrm(e-(H+A(0,.0575,.012)));Me=align(n,(0,1,0));P+=[lathe([(0,-.004),(.0205,-.004),(.0225,.002),(.0205,.0075),(.0165,.0085),(.0150,.004),(0,.004)],'mech',30,o=e,M=Me,w='head'),lathe([(0,.003),(.0125,.0035),(.0105,.0075),(0,.0095)],'red',24,o=e,M=Me,w='head')];P.append(ring3(.0142,.0012,'gold',30,o=e+n*.0085,M=Me@rotx(math.pi/2),w='head'))
    P.append(tube(at(np.array([-.0165,-.014,-.012,-.010]),np.array([.140,.10,.03,-.045]),.0105),.0013,'glow',raw_=True,k=5,w='head'))
    # tai nghe ăng-ten
    p=H+A(-.098,.055,-.004);Mx=align(A(-1,0,0));P+=[lathe([(0,-.012),(.030,-.012),(.034,-.004),(.030,.008),(.020,.013),(0,.013)],'metal',30,o=p,M=Mx,w='head',trimrows=(2,)),lathe([(0,.012),(.013,.0125),(.011,.017),(0,.018)],'glow',20,o=p,M=Mx,w='head')];P.append(spike([p+A(-.006,.015,-.008),p+A(-.016,.085,-.030),p+A(-.012,.165,-.062)],.0085,.0045,'metal',edge='gold',n=12,ref=A(-1,0,0),w='head'))
    # ---- thân
    P+=chest(b,ab=4,gemm=None,fil=False,pk='tech',abmat='mech')
    c=T(np.array([0.]),np.array([Lv['chest']-.005]),.030)[0];n=nrm(A(0,.10,1));Mx=align(n);P+=[lathe([(0,-.022),(.052,-.020),(.056,-.004),(.050,.006),(.040,.008),(.036,.0),(0,.0)],'mech',40,o=c,M=Mx,w='chest',trimrows=(2,3)),lathe([(0,.0),(.030,.001),(.026,.010),(.012,.015),(0,.016)],'red',32,o=c,M=Mx,w='chest')]
    for i in range(6):a=i/6*2*math.pi;d=Mx@A(math.cos(a),0,math.sin(a));P.append(spike([c+d*.030+n*.010,c+d*.046+n*.016,c+d*.062+n*.006],.0065,.005,'gold',n=6,ref=n,w='chest'))
    g=lambda s:T.patch([(s*16,Lv['sh']+.02),(s*40,Lv['sh']+.03),(s*62,Lv['sh']-.0)],[(s*20,Lv['chest']-.045),(s*46,Lv['chest']-.06),(s*78,Lv['chest']-.02)],off=.034)
    for s in(-1,):P.append(plate(g(s),'metal','gold',tw=.007,nu=14,nv=10,out='y',w='body',crease=[(lambda U,V:V-.5+.3*U,.0,.006,.10)]))
    for s in(1,-1):
        for a0,a1 in((12,30),(16,44),(20,58)):
            y=Lv['chest']-.055-.028*(a0-12)/4;P.append(tube(T(np.linspace(a0,a1+20,8)*s,y+np.linspace(0,.045,8)-.02,.0185),.0020,'glow',raw_=True,k=5,w='body'))
    P+=neckguard(b,'mech','gold',h=.030);P+=belt(b,'mech','gold',gemm='red',size=(.024,.018),shape='hex')
    # ---- tay phải máy lớn
    Sh=Shoulder(b,'R',12,(0,.012,0));w={'chest':.4,'shR':.6}
    q,_=pauldron(b,[dict(r=(.150,.120,.130),el0=.55,el1=1.02,az=80,pt=.05,flare=.06,nv=6,mat='mech',crease=[]),dict(r=(.150,.140,.146),el0=.30,el1=.78,az=88,pt=.06,flare=.06,nv=6,mat='white',crease=[]),dict(r=(.142,.156,.158),el0=-.12,el1=.52,az=92,pt=.08,flare=.06,nv=10,tw=.010,crease=[('u',.5,.010,.2)])],side='R',tilt=10);P+=q
    c=Sh.c+A(-.02,.175,-.045);box=lambda c,sx,sy,sz,m:[_box(c,sx,sy,sz,m,w)];P+=_box(c,.075,.050,.085,'metal',w)
    for i in range(2):
        for j in range(2):P.append(lathe([(0,.0),(.0165,.0),(.0185,.004),(.0185,.012),(.014,.013),(.013,.006),(0,.006)],'mech',18,o=c+A((i-.5)*.044,(j-.5)*.044,.084),M=rotx(math.pi/2),w=w,trimrows=(2,)));P.append(lathe([(0,.0),(.0115,.0),(.006,.016),(0,.022)],'red',14,o=c+A((i-.5)*.044,(j-.5)*.044,.090),M=rotx(math.pi/2),w=w))
    F=b.limbs['faR'];U=b.limbs['uaR'];W={'elR':1.}
    P.append(plate(U.patch([(0,.30),(180,.30),(359.9,.30)],[(0,.95),(180,.95),(359.9,.95)],off=lambda u,v:.014+.004*np.sin(v*18)),'mech','mech',tw=0,nu=28,nv=18,out=limb_out(U),w={'shR':1.}))
    prof=lambda v:np.interp(v,[0,.12,.3,.7,.9,1],[.026,.040,.044,.036,.040,.030])
    for (a0,a1,m) in((20,160,'metal'),(200,340,'white')):P.append(plate(lambda u,v,a0=a0,a1=a1:F(a0+(a1-a0)*u,-.05+1.05*v,prof(v)),m,'gold',tw=.006,nu=18,nv=18,out=limb_out(F),back=True,backmat='dark',w=W,crease=[('u',.5,.006,.2)]))
    P.append(plate(lambda u,v:F(u*359.9,-.02+.98*v,prof(v)*.62),'mech','mech',tw=0,nu=26,nv=12,out=limb_out(F),w=W))
    for t in(.15,.5,.85):P.append(ringtube(F.ring(t,float(prof(np.array([t+.05]))[0])*.62+.006,n=32),.0032,'glow',5,ref=lambda c:c-c.mean(0),w=W))
    # lưỡi năng lượng trên cẳng tay
    for i,(t0,L) in enumerate(((.05,.20),(.22,.16),(.38,.12))):q0=F(np.array([90.]),np.array([t0]),.046)[0];d=nrm(F(np.array([90.]),np.array([t0]),.1)[0]-F(np.array([90.]),np.array([t0]),0)[0]);P.append(spike([q0,q0+d*L*.30-F.x*L*.4,q0+d*L*.42-F.x*L*1.0],.016,.006,'metal',edge='glow',n=12,ref=np.cross(d,F.x),w=W))
    P+=[p for p in fingers(b,'R','mech','gold',.014,off=.004)]
    # ---- tay trái người
    P+=cuffs(b,'L','fa',((.92,.06),(.12,.05)),'mech','gold',.010);P+=cuffs(b,'L','ua',((.80,.07),),'mech','gold',.010);q,_=pauldron(b,[dict(r=(.112,.104,.108),el0=.30,el1=.80,az=78,pt=.06,flare=.03,nv=6,mat='mech',crease=[]),dict(r=(.106,.114,.120),el0=-.05,el1=.52,az=84,pt=.08,flare=.03,nv=8,mat='dark2')],side='L',tilt=12);M['dark2']=pmat('dark2','#1c2a4e',.85,.32,coat=.4);P+=q;P+=fingers(b,'L','mech','gold',0)
    for t in np.linspace(.2,.8,4):
        F2=b.limbs['faL'];P.append(tube(F2(np.linspace(30,150,8),np.full(8,t)+np.linspace(-.05,.05,8),.0065),.0016,'glow',raw_=True,k=5,w={'elL':1.}))
    # ---- chân: phải giáp xanh, trái giáp tối
    P+=leg(b,'R',mat='metal',fil=False,kspike=.03,boot='mech',heel=.018,point=.3);P+=leg(b,'L',mat='dark2',fil=False,kspike=0,boot='mech',heel=.018,point=.3)
    for S in 'LR':
        N=b.limbs['sn'+S]
        for a in(-22,22):P.append(tube(N(np.full(8,a*1.),np.linspace(.12,.80,8),.024),.0020,'glow',raw_=True,k=5,w={'kn'+S:1.}))
        P.append(tube(b.limbs['th'+S](np.full(6,52.),np.linspace(.34,.74,6),.026),.0022,'glow' if S=='L' else 'red',raw_=True,k=5,w={'th'+S:1.}))
    for s_ in(1,-1):P+=tasset(b,s_*74,Lv['hip']+.045,L=.20,wd=22,off=.030,fil=False,mat='metal' if s_<0 else 'dark2',tip=.03,flare=.10)
    # động cơ + vây lưng
    for s_ in(1,-1):
        o=A(s_*.075,Lv['chest']+.03,-.125);P+=_box(o,.038,.075,.030,'mech','chest');P.append(lathe([(0,-.030),(.026,-.030),(.034,-.010),(.026,.020),(.018,.030),(0,.030)],'metal',22,o=o+A(0,-.095,-.012),w='chest',trimrows=(1,)));P.append(lathe([(0,-.048),(.018,-.046),(.021,-.030),(0,-.029)],'glow',18,o=o+A(0,-.095,-.012),w='chest'))
        for i,(an,L) in enumerate(((62,.34),(34,.30),(6,.24))):d=A(s_*math.cos(an*D2),math.sin(an*D2),-.45);d=nrm(d);p0=o+A(s_*.02,.03-.035*i,-.03);P.append(spike([p0,p0+d*L*.5+A(0,.02,0),p0+d*L],.030,.0065,'metal',edge='glow',n=12,ref=nrm(np.cross(d,A(0,0,1)))*0+A(0,0,1),prof=lambda t:np.interp(t,[0,.12,.7,1],[.45,.9,1.,.0]),w='chest'))
    return P,M,{}
def _box(c,sx,sy,sz,m,w,bev=.12,trim=None):
    """hộp vát cạnh"""
    out=[];b_=bev*min(sx,sy,sz);v=[];t=[]
    for z,k in((-sz,1-bev),(-sz+b_,1),(sz-b_,1),(sz,1-bev)):
        q=[(sx*k,sy*k*.72),(sx*k*.72,sy*k),(-sx*k*.72,sy*k),(-sx*k,sy*k*.72),(-sx*k,-sy*k*.72),(-sx*k*.72,-sy*k),(sx*k*.72,-sy*k),(sx*k,-sy*k*.72)];v+=[(x,y,z) for x,y in q]
    for r in range(3):
        for i in range(8):j=(i+1)%8;t+=[[r*8+i,r*8+j,(r+1)*8+j],[r*8+i,(r+1)*8+j,(r+1)*8+i]]
    t+=[[0,i+1,i] for i in range(1,7)]+[[24,24+i,25+i] for i in range(1,7)];return [Part(np.array(v)+c,np.array(t),m,None,w)]
