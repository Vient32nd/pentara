from common import *
SEX='F';LIGHT=('#fff0dc','#ff7a2a','#ffb84a');META=dict(c1='#ff6a1c',c2='#ffc04a');BODY=dict(uni=1.03,shoulder=1.14,armT=1.08,legT=1.08)
def build(b,D):
    f=Face(b,eyeh=.84,browang=.42,tilt=.0075,low=1.10,lip=.003);SK='#d99a72';Lv=levels(b);T=b.torso;H=f.H
    def mark(col,x,y,z,ax,fr,mix,mul):
        for i,(yy,l) in enumerate(((.032,.030),(.022,.026),(.012,.018))):k=smooth(.0024,.0010,abs(y-(yy+(ax-.045)*.35))*(1+0*ax))*smooth(.034,.038,ax)*smooth(.036+l+.004,.036+l,ax);col=mix(np.array([.95,.28,.05]),.85*k)
        return col
    P,M=face_parts(f,D,skin=SK,iris='#ff8a10',iris2='#fff08a',brow='#7a1c06',line='#1c0804',emit=1.4,lips='#c84a36',shad=.55,shadow='#7a2410',blush=.18,contour=.55,fn=mark,lipk=.75)
    mats(M,b,D,SK,main='#2a1418',mainr=.30,coat=.5,gold='#ff9a3a',goldr=.22,suit='#1c1012',cloth='#b81c0c',lining='#ff7a1a',cape='#8a1208',gem='#ff7a10',glow='#ff8a20',boot='#1a0e10',glove='#1a0e10',leather='#3a1c14',magma=dict(c='#2a1210',metal=.6,rough=.5,noise=.12),horn=dict(c='#1c0c10',metal=.7,rough=.3,coat=.6),lava=dict(c='#ff6a10',rough=.4,emit=2.6,ec='#ff5a08'))
    # ---- tóc lửa
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#a81404','#ff5a0c','#ffe070',streak=.28),emit=0);P.append(h.cap(L_));r=h.rg
    up=lambda p,t:A(0,.55*(1-t)+.10,-.60);HH=[]
    for ring,(nn,L,w,azm) in enumerate([(13,.50,.017,58),(15,.56,.020,86),(13,.60,.022,118),(11,.58,.023,150)]):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm;yl=L_(abs(az));best=None
            for el in np.arange(-20,88,2):
                p,d=h.scalp(az,el)
                if p[1]-h.H[1]>yl+ring*.022+.003:best=(p,d);break
            if best is None:continue
            p,d=best;L2=L*r.uniform(.75,1.2);x=az/150;C=cr([p-d*.003,p+d*.018+A(0,.030,-.030),p+d*.030+A(x*.05,.085+.02*(3-ring),-.115),p+A(x*.16+r.uniform(-.02,.02),.110+r.uniform(-.02,.05),-.115-L2*.42),p+A(x*.24+r.uniform(-.03,.03),.060+r.uniform(-.06,.09),-.115-L2*.78),p+A(x*.30+r.uniform(-.04,.04),.075+r.uniform(-.08,.14),-.115-L2)],26);HH+=h.clump(C,w,2)
    for s_ in(1,-1):
        for az,el,L,w,x in((38,58,.21,.014,1.05),(52,52,.26,.013,1.15),(66,46,.32,.012,1.1)):p,d=h.scalp(az*s_,el);C=h.flow(p,nrm(A(s_*x*.6,.5,1)),L,n=22,grav=.58,off=.011,stiff=.58,wave=.006,wf=1.4,ph=az,style=lambda p,t,s_=s_,x=x:A(s_*x*.10*(1-t),0,.08*(1-t)));HH+=h.clump(C,w,1)
    for ring,(e0,nn,L,w) in enumerate(((60,9,.50,.021),(40,11,.48,.021),(20,11,.44,.021),(0,11,.38,.020),(-18,8,.30,.017))):
        for i in range(nn):
            az=180+(i-(nn-1)/2)/((nn-1)/2)*(72-4*ring);p,d=h.scalp(az if az<180 else az-360,e0);u=nrm(d*.55+A(0,.42-.15*ring,-.62)+A(r.uniform(-.12,.12),0,0));L2=L*r.uniform(.8,1.2);C=cr([p-d*.004,p+u*L2*.30+d*.016,p+u*L2*.62+A(r.uniform(-.02,.02),-.012*ring+r.uniform(-.02,.03),0)+d*.012,p+u*L2*.85+A(r.uniform(-.03,.03),r.uniform(-.03,.06),0),p+u*L2+A(r.uniform(-.04,.04),r.uniform(0,.11),0)],20);HH+=h.clump(C,w,1)
    P+=HH+bangs(h,f,[(k*a,k*x0,k*x1,y,w) for k in(1,-1) for a,x0,x1,y,w in((5,.010,.020,.092,.011),(14,.026,.046,.080,.0135),(26,.044,.070,.060,.014),(40,.062,.088,.030,.013))])
    P.append(under(b,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.10,abs(v[:,0])-.128,-1.),lambda v:Lv['chest']+.040-v[:,1]],extra=lambda y,x,z,k:'bodyskin' if (x>.128 and k[:2] in('sh','ch','el')) or (y>Lv['chest']+.040 and k in('chest','neck','shL','shR')) else None))
    q,yb,U=bodice(b,'metal','gold',mid='magma',top=.058,vneck=.022);P+=q
    for s_ in(1,-1):
        for a0,a1,y0,y1 in((14,34,U-.02,U-.10),(30,56,U-.03,U-.13),(62,84,U-.0,U-.09)):
            a=np.linspace(a0,a1,10);P.append(tube(T(a*s_,np.linspace(y0,y1,10)+.008*np.sin(a*.7),.0125),.0022,'lava',raw_=True,k=5,w='body'))
    # dây choker + vòng cổ
    P+=neckguard(b,'horn','gold',h=.026,gemm='gem',off=.006,fl=.004)
    for S in 'LR':
        q,Sh=pauldron(b,[dict(r=(.110,.094,.100),el0=.55,el1=1.04,az=74,pt=.14,flare=.05,nv=6,mat='magma'),dict(r=(.106,.108,.114),el0=.0,el1=.72,az=86,pt=.24,flare=.08,up=.03,nv=10,fil=baroque(.5,.56,.36,asp=1.8,kind='flame'),fr=.0026,fmat='lava')],side=S,tilt=14,off=(.004,.010,0));P+=q;k=Sh.k;w={'chest':.5,'sh'+S:.5}
        for i,(az,L,o,wd) in enumerate(((-48,.20,.55,.020),(-14,.30,.42,.025),(20,.24,.5,.022),(50,.15,.6,.017))):p=Sh(np.array([az*1.]),np.array([.30]),(.106,.108,.114))[0];d=nrm(Sh.X*o+Sh.Y*.9+Sh.Z*math.sin(az*D2)*.55-Sh.Z*.25);P.append(spike([p-d*.012,p+d*L*.38+Sh.X*.035,p+d*L*.75+Sh.X*.030,p+d*L-Sh.X*.012],wd,wd*.62,'horn',edge='lava',n=16,ref=nrm(np.cross(d,Sh.Z)+Sh.Z*.3),w=w))
        P+=arm(b,S,claw=.026,spk=3,sp=.055,rere=False,gemm='gem',fk='flame',mat='metal',fmat='horn');F=b.limbs['fa'+S]
        for a in(60,120):P.append(tube(F(np.full(9,a*1.)+8*np.sin(np.linspace(0,9,9)),np.linspace(.15,.85,9),.0175),.0022,'lava',raw_=True,k=5,w={'el'+S:1.}))
        P+=cuffs(b,S,'ua',((.62,.07),),'horn','gold',.007);P+=leg(b,S,mat='metal',gemm='gem',kspike=.05,heel=.055,point=1.,fk='flame',flare=.014);N=b.limbs['sn'+S]
        for a in(-46,46):P.append(tube(N(np.full(9,a*1.)+6*np.sin(np.linspace(0,8,9)),np.linspace(.12,.78,9),.019),.0024,'lava',raw_=True,k=5,w={'kn'+S:1.}))
    P+=belt(b,'leather','gold',gemm='gem',size=(.028,.024),shape='rhomb',h=.036,y=Lv['hip']+.045)
    y=Lv['hip']+.040;P+=panel(b,-19,19,y,.40,wid=1.05,tip=.18,flare=.12,nf=1.2,amp=.008,off=.022,seed=3,mat='cloth',lin='lining',nu=16,fil=[c for c in baroque(.5,.42,.13,asp=.36,kind='flame')])
    for s_ in(1,-1):
        P+=tasset(b,s_*46,y+.014,L=.21,wd=18,off=.026,gemm='gem',fil=False);P+=tasset(b,s_*84,y+.014,L=.19,wd=18,off=.026,flare=.26,fil=False)
        P+=panel(b,min(s_*66,s_*122),max(s_*66,s_*122),y,.42,wid=1.05,tip=.26,flare=.34,back=.10,nf=1.8,amp=.014,seed=5,off=.018,nu=18,mat='cloth',lin='lining')
        P+=panel(b,min(180+s_*2,180+s_*62),max(180+s_*2,180+s_*62),y,.22,wid=1.1,tip=.24,flare=.40,back=.20,nf=2,amp=.016,seed=8+s_,off=.018,nu=20,mat='cape',lin='lining',curl=.25)
    return P,M,{}
