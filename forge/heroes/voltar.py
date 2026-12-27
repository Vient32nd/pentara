from common import *
SEX='M';LIGHT=('#fff6dc','#5a9aff','#ffd84a');META=dict(c1='#5a9aff',c2='#ffe14a');BODY=dict(curlR=60,armT=1.36,chestx=1.27,shoulder=1.42,uni=1.055)
def build(b,D):
    f=Face(b,eyeh=.72,browang=.55,low=1.16,browth=1.7,jaw=.004,cheek=.0024);SK='#d8a486';Lv=levels(b);T=b.torso;H=f.H
    def old(col,x,y,z,ax,fr,mix,mul):
        for yy,k in((.108,.32),(.118,.26)):col=mul([.72,.5,.46],k*np.exp(-((y-yy-.004*np.cos(ax*60))/.0011)**2)*smooth(.045,.03,ax))
        col=mul([.70,.48,.44],.5*np.exp(-((ax-(.026+(.02-y)*.42))/.0016)**2)*smooth(-.022,-.01,y)*smooth(.026,.016,y));return col
    P,M=face_parts(f,D,skin=SK,iris='#ffd020',iris2='#fff6c0',brow='#dfe6f6',line='#1c120c',emit=2.2,lips='#9a5a4a',blush=.08,contour=.75,fn=old)
    mats(M,b,D,SK,main='#f2b83c',mainm=1,mainr=.26,coat=.2,gold='#ffd870',goldr=.2,suit='#141f52',cloth='#1c3aa8',lining='#e9b93c',cape='#16287a',gem='#5ab8ff',glow='#ffe75a',boot='#1a2248',glove='#1a2248',leather='#3a2a18',navy=dict(c='#1b3490',metal=.9,rough=.28,coat=.6,noise=.08),drum=dict(c='#f4ecd8',rough=.6),white=dict(c='#eef2ff',rough=.6))
    # ---- tóc trắng dựng ngược như sét + râu
    h=Hair(b,f);L_=LINE['peak'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#a8b6d8','#eaf0ff','#ffffff'));P.append(h.cap(L_));r=h.rg
    for ring,(nn,L,w,azm) in enumerate([(15,.15,.017,70),(15,.19,.019,92),(13,.22,.021,120),(9,.23,.022,150)]):
        for i in range(nn):
            az=(i-(nn-1)/2)/((nn-1)/2)*azm;yl=L_(abs(az));best=None
            for el in np.arange(-10,88,2):
                p,d=h.scalp(az,el)
                if p[1]-h.H[1]>yl+ring*.024+.003:best=(p,d);break
            if best is None:continue
            p,d=best;u=nrm(d*.55+A(0,.9,-.55)+A(r.uniform(-.15,.15),0,0));L2=L*r.uniform(.8,1.25)*(1-.3*abs(az)/150);j=r.uniform(-.02,.02);C=cr([p-d*.004,p+u*L2*.35+d*.012,p+u*L2*.68+A(j,-.0,-.02)+d*.020,p+u*L2+A(j*2.2,.01,-.045)+d*.014],16);P+=h.clump(C,w,1)
    for s_ in(1,-1):
        for az,el,L in((100,30,.24),(116,16,.26),(132,2,.28),(150,-6,.28),(168,-10,.28)):p,d=h.scalp(az*s_,el);C=h.flow(p,nrm(A(s_*.4,.1,-1)),L,n=18,grav=.45,off=.012,boff=.05,stiff=.6);P+=h.clump(C,.019,2)
    for ring,(e0,nn,L,w) in enumerate(((58,9,.23,.022),(38,11,.24,.022),(18,11,.24,.021),(-2,9,.20,.019))):
        for i in range(nn):
            az=180+(i-(nn-1)/2)/((nn-1)/2)*(74-6*ring);p,d=h.scalp(az if az<180 else az-360,e0);u=nrm(d*.62+A(0,.62-.42*ring,-.42)+A(r.uniform(-.14,.14),0,0));L2=L*r.uniform(.85,1.2);C=cr([p-d*.004,p+u*L2*.35+d*.014,p+u*L2*.70+A(0,-.012*ring,-.012)+d*.016,p+u*L2+A(0,-.03*ring,-.03)],14);P+=h.clump(C,w,1)
    at=facefn(f)
    for ring,(ys,L,w,z) in enumerate(((-.030,.11,.013,.004),(-.046,.17,.015,.010),(-.058,.22,.017,.004))):
        for i in range(9):
            x=(i-4)/4*(.052-.008*ring);y=ys+.034*abs(i-4)/4*(1.15-.2*ring);p=at(np.array([x]),np.array([max(y,-.060)]),.002)[0];l=L*(1-.42*abs(i-4)/4)*r.uniform(.88,1.12);C=cr([p,p+A(x*.25,-l*.28,.022+z),p+A(-x*.10,-l*.66,.026+z),p+A(-x*.62,-l,.012+z+r.uniform(-.006,.006))],14);P+=h.clump(C,w,1,sway=False)
    for s_ in(1,-1):
        for k_,(x0,x1,dy,w) in enumerate(((.004,.050,-.052,.0085),(.006,.040,-.036,.0070),(.003,.060,-.075,.0060))):p=at(np.array([s_*x0]),np.array([-.0015]),.003)[0];C=cr([p,at(np.array([s_*.020]),np.array([-.004]),.012)[0],at(np.array([s_*x1*.85]),np.array([-.02]),.012)[0],H+A(s_*x1*1.12,-.02+dy,.085)],14);P.append(h.lock(C,w,sway=False))
    # vương miện sấm
    P+=crown(b,f,n=5,h=.085,y=.120,a=64,r=.101,front=1.5,tilt=-12,wid=.010,band=.022,gemm='gem')
    ua,fa=armt(b,'ua'),armt(b,'fa');P.append(under(b,cuts=[lambda v:np.where(v[:,1]>Lv['chest']-.12,abs(v[:,0])-.178,-1.)],extra=lambda y,x,z,k:'bodyskin' if (x>.178 and k[:2] in('sh','el','ch')) else None))
    P+=chest(b,mat='metal',ab=4,abmat='navy',gemm=None,pk='s',fil=True)
    c=T(np.array([0.]),np.array([Lv['chest']-.0]),.034)[0];Z=np.array([(.012,.075),(-.030,.004),(-.006,.004),(-.014,-.070),(.030,.014),(.006,.014)]);cz=Z.mean(0);v=[];t=[]
    for zz,k in((.0,1.),(.012,.72)):v+=[c+A(*(cz+(p-cz)*k),zz) for p in Z]
    n=6
    for i in range(n):j=(i+1)%n;t+=[[i,j,n+j],[i,n+j,n+i]]
    t+=[[6,7,8],[6,8,10],[6,10,11],[8,9,10]];t=np.array(t);v=np.array(v);nn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);bad=nn[:,2]<-1e-9;t[bad]=t[bad][:,::-1];P.append(Part(v,t,'glow',None,'chest'));P+=[lathe([(0,-.014),(.082,-.012),(.090,-.002),(.082,.005),(.076,.0),(0,-.002)],'navy',44,o=c,M=rotx(math.pi/2-.05),w='chest',trimrows=(1,2,3))]
    P+=neckguard(b,'metal','gold',h=.030);P+=belt(b,'leather','gold',gemm='gem',size=(.036,.032),shape='oval',h=.052)
    for S in 'LR':
        q,Sh=pauldron(b,[dict(r=(.156,.118,.126),el0=.60,el1=1.10,az=76,pt=.12,flare=.05,nv=6,mat='navy'),dict(r=(.154,.134,.142),el0=.36,el1=.86,az=84,pt=.16,flare=.07,up=.02,nv=7),dict(r=(.146,.152,.158),el0=-.10,el1=.58,az=90,pt=.24,flare=.10,up=.055,nv=12,tw=.012,mat='navy',fil=baroque(.5,.52,.38,asp=2.1),fr=.0028)],side=S,tilt=12);P+=q;k=Sh.k;w={'chest':.5,'sh'+S:.5}
        for i,(az,L) in enumerate(((-46,.17),(-16,.24),(16,.22),(46,.14))):p=Sh(np.array([az*1.]),np.array([.26]),(.146,.152,.158))[0];d=nrm(Sh.X*.5+Sh.Y*.9+Sh.Z*math.sin(az*D2)*.7);P.append(spike([p-d*.01,p+d*L*.38+Sh.X*.020,p+d*L*.52-Sh.X*.008,p+d*L+Sh.X*.02],.019,.010,'metal',edge='gold',n=14,ref=nrm(np.cross(d,Sh.Z)+Sh.Z*.6),w=w,sharp=(1,2)))
        P+=cuffs(b,S,'ua',((.70,.09),),'metal','gold',.012,gemm='gem');P+=arm(b,S,claw=0,spk=2,sp=.055,rere=False,mat='metal',gemm='gem',flare=.022);P+=leg(b,S,mat='metal',gemm='gem',kspike=.035)
    y=Lv['hip']+.024;P+=panel(b,-20,20,y,.34,wid=1.05,tip=.12,flare=.12,nf=1.2,amp=.007,off=.032,seed=3,mat='cloth',lin='cloth',nu=16,fil=baroque(.5,.50,.14,asp=.40))
    for s_ in(1,-1):P+=panel(b,min(s_*30,s_*104),max(s_*30,s_*104),y,.40,wid=1.08,tip=.14,flare=.26,nf=2.2,amp=.013,seed=4,off=.022,nu=22,mat='white',lin='cloth');P+=tasset(b,s_*42,y+.030,L=.24,wd=17,off=.036,mat='metal');P+=tasset(b,s_*80,y+.030,L=.24,wd=18,off=.036,mat='navy',flare=.22)
    P+=panel(b,104,256,y,.30,wid=1.15,tip=.12,flare=.34,back=.08,nf=3,amp=.016,seed=7,off=.018,nu=30,mat='cloth',lin='lining',shape='swallow');cp,_=cape(b,tip=.11,n=5,y1=.16,flare=.44,mat='cape',lin='lining');P+=cp
    # ---- vành tám trống sấm
    W='@drums';P+=[ring3(.42,.011,'gold',90,w=W),ring3(.385,.0045,'glow',90,w=W)]
    for i in range(8):
        a=(i+.5)/8*2*math.pi;d=A(math.sin(a),math.cos(a),0);o=d*.42;Mx=rotx(math.pi/2);P+=[lathe([(0,-.030),(.050,-.030),(.058,-.026),(.064,0),(.058,.026),(.050,.030),(0,.030)],'navy',28,o=o,M=Mx,w=W,trimrows=(1,4)),lathe([(0,.0305),(.047,.0305),(.047,.033),(0,.034)],'drum',28,o=o,M=Mx,w=W)];P.append(ring3(.050,.0045,'gold',28,o=o+A(0,0,.032),w=W))
        for s_ in(0,1,2):q=s_/3*2*math.pi;c_,_=eul((math.cos(q)*.006,math.sin(q)*.006),math.degrees(q)+40,.036,1.0,1,n=9);P.append(tube(np.column_stack([c_,np.full(9,.0355)])+o,.0032,'glow',raw_=True,k=4,taper=lambda t:1-.6*t,w=W))
        a=i/8*2*math.pi;d=A(math.sin(a),math.cos(a),0);P.append(spike([d*.43,d*.49,d*.58],.018,.008,'gold',n=8,ref=A(0,0,1),w=W))
    # ---- đinh ba sấm sét
    st,y1=staff(1.95,.0135,'navy','gold',base=.42,rings=5);P+=st;W='@weapon'
    P.append(spike([[0,y1,0],[0,y1+.16,0],[0,y1+.40,0]],.030,.012,'steel',edge='edge',n=18,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,.45,1],[.5,.7,1.,0])))
    for s_ in(1,-1):P.append(spike([[0,y1-.02,0],[s_*.070,y1-.01,0],[s_*.105,y1+.07,0],[s_*.085,y1+.17,0],[s_*.098,y1+.29,0]],.020,.011,'gold',edge='steel',n=20,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.35,.7,1],[.8,1,.8,0])));P.append(spike([[s_*.01,y1-.03,0],[s_*.05,y1-.07,0],[s_*.095,y1-.075,0]],.013,.009,'gold',n=9,ref=A(0,0,1),w=W))
    for z in(1,-1):P+=gem(A(0,y1+.015,z*.012),A(0,0,z),A(0,1,0),.018,.026,'gem','gold','drop',w=W)
    P.append(spike([[0,y1+.05,0],[.004,y1+.15,0],[0,y1+.30,0]],.006,.015,'glow',n=8,ref=A(0,0,1),w=W));return P,M,dict(drums=dict(parent='chest',pivot=[0,0,0],at=[0,Lv['chest']+.16,-.185],anim='spin',sp=.25),weapon=wnode('R',True))
