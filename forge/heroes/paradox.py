from q12 import *
import erebus as E
SEX='M';LIGHT=('#ffffff','#b48aff','#fff0c8');META=dict(c1='#d8c8ff',c2='#fff4dc',hh=2.02);BODY=dict(uni=1.17,shoulder=1.28,armT=1.10,chestx=1.12,waistx=.95,curlR=66,curlL=22)
def build(b,D):
    P,M,ND=E.build(b,D);c=C();c.b=b;c.D=D;c.P=P;c.M=M;c.ND={};c.Lv=levels(b);c.T=b.torso;c.y=c.Lv['hip']+.05
    M['ivg']=pmat('ivg','#ffe6b0',1,.12);M['pri']=pmat('pri','#ffffff',.1,.04,emit=2.4,ec='#f4ecff',coat=1);M['obs']=pmat('obs','#08040f',.4,.06,coat=1)
    P+=LS(cape(b,a0=64,y0=c.Lv['sh']+.030,y1=-.02,mat='cosc',lin='lining',trim='ivg',off=.060,flare=.72,nf=7,amp=.034,tip=.18,shape='bat',n=7,tw=.0115,back=.36,spread=1.6,full=1.6));P+=LS(collar(b,h=.22,a0=58,fl=.17,mat='cosc',lin='lining',trim='ivg',off=.044,pt=.12,tw=.0090,back=.05))
    skirt(b,P,c.y,'cosc','lining','ivg',y1=-.04,ys=.02,back=.36,fl=.58,flS=.44,tw=.0095,nf=3.8,amp=.024,o=.034,tip=.18)
    for s_ in(1,-1):
        for a_,L in((30,.26),(60,.32),(90,.28)):P+=tasset(b,s_*a_,c.y-.002,L=L,wd=16,off=.060,flare=.24,mat='metal',trim='ivg',tw=.0075,gemm='gem')
    H=b.head if hasattr(b,'head') else None;o=A(0,c.Lv['chest']+.36,-.34);W='@halo';R=.56
    for s_,m1,m2 in((1,'obs','ivg'),(-1,'pri','ivg')):
        a=np.linspace(-math.pi/2+.03,math.pi/2-.03,70);X=np.stack([s_*np.cos(a)*R,np.sin(a)*R,0*a],1)+o;P.append(tube(X,.028,m1,raw_=True,k=10,w=W));P.append(tube(np.stack([s_*np.cos(a)*(R+.045),np.sin(a)*(R+.045),0*a],1)+o,.0085,'ivg',raw_=True,k=8,w=W))
        for i in range(11):q=(i-5)/5*1.42;d=A(s_*math.cos(q),math.sin(q),0);l=.14+.13*(i%2==1);P.append(sp([o+d*(R+.04),o+d*(R+.05+l*.4),o+d*(R+.05+l)],.026,.013,m1,W,'ivg',n=11,prof=PR([0,.3,1],[.5,1,0])))
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.10);W='@halob';P+=[ring3(.36,.0070,'ivg',90,w=W,o=o,M=rotx(.5)),ring3(.42,.0055,'glow',90,w=W,o=o,M=rotx(-.4)@roty(.4))];c.ND['halob']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=-.2)
    W='@weapon';P+=grip(.34,.0175,'leather','ivg',pommel='gem')
    for s_,m in((1,'pri'),(-1,'obs')):P.append(sp([[s_*.024,.19,0],[s_*.040,.62,0],[s_*.034,1.08,0],[s_*.004,1.52,0]],.036,.015,m,W,'ivg',n=30,prof=PR([0,.06,.2,.8,1],[.7,1,.82,1,0])));P.append(sp([[s_*.012,.185,0],[s_*.10,.20,0],[s_*.17,.29,0]],.024,.013,m,W,'ivg',n=16))
    P+=[ring3(.062,.0090,'ivg',50,w=W,o=(0,.19,0)),ball((0,.19,0),.036,'vcor' if 0 else 'gem',W,20)];c.ND['weapon']=wnode('R',False)
    for i in range(2):
        W=f'@orb{i}';m=('obs','pri')[i];Q=[ball((0,0,0),.075,m,W,26),ring3(.115,.0075,'ivg',60,w=W,M=rotx(1.25)),ring3(.145,.0045,'glow',60,w=W,M=rotx(1.05)@roty(.3))];orb(P,c.ND,i,2,W,Q,r=1.15,y=1.35,sp=.5,tilt=.3)
    P[:]=[p for p in P if not (isinstance(getattr(p,'w',None),str) and p.w.startswith('@orb') and p.w[4:] in('2','3'))]
    o=[]
    def fl(L):
        for x in L:
            if isinstance(x,(list,tuple)):fl(x)
            elif hasattr(x,'v'):o.append(x)
    fl(P);return o,M,c.ND
