from common import *
SEX='M';LIGHT=('#fff8ee','#8a4aff','#c8ff4a');META=dict(c1='#8a4aff',c2='#d8ff5a');BODY=dict(curlR=30,curlL=18,shoulder=1.08)
def build(b,D):
    f=Face(b,eyeh=.8);SK='#e8d0c4';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris='#c8ff3d',brow='#1a1424',line='#140c1c',emit=1.,shad=.4)
    hq=harlequin(D+'/cloth.png',['#17121f','#ece6da','#4a1f86','#17121f'],nx=5,ny=5,lw=7);hq2=harlequin(D+'/cape.png',['#20162e','#5a28a8','#20162e','#2c1c42'],line='#c89a48',nx=6,ny=6,lw=5)
    mats(M,b,D,SK,main='#1e1628',mainm=.95,mainr=.24,coat=.7,gold='#f0c45c',goldr=.2,suit='#18131f',cloth='#201830',lining='#c4f02a',cape='#1c1528',gem='#d0ff2a',glow='#d8ff4a',boot='#15101c',glove='#f0ece4',leather='#2a1a3a',maska=dict(c='#f4f0ea',rough=.26,coat=.6),maskb=dict(c='#15101c',rough=.24,coat=.7),viol=dict(c='#5a25a8',rough=.5,sheen=.4),ivory=dict(c='#ece6da',rough=.55,sheen=.3),lime=dict(c='#b8e02a',rough=.5,sheen=.3))
    M['harl']=pmat('harl','#ffffff',0,.46,tex=hq,sheen=.2,coat=.25);M['harl2']=pmat('harl2','#ffffff',0,.5,tex=hq2,sheen=.25)
    P.append(nothigh(under(b),b,.05,.1))
    # ---- áo đuôi tôm ca-rô thoi
    P+=jacket(b,mat='harl',trim='gold',lapm='viol',tw=.008,open_=7);g=T.patch([(-17,Lv['sh']+.035),(0,Lv['sh']+.030),(17,Lv['sh']+.035)],[(-13,Lv['waist']-.02),(0,Lv['waist']-.045),(13,Lv['waist']-.02)],off=.010,sharp_b=(1,));P.append(plate(g,'viol','gold',tw=.005,nu=12,nv=16,out='y',w='body',name='vest'))
    for i in range(5):p=T(np.array([0.]),np.array([Lv['sh']-.01-i*.052]),.014)[0];P+=gem(p,A(0,.1,1),A(0,1,0),.0085,.0085,'gem' if i%2==0 else 'gold','gold','oval',w='body')
    P+=ruff(b,Lv['neck']-.002,r1=.150,n=24,amp=.019,mat='ivory');P+=ruff(b,Lv['neck']+.022,r1=.100,n=20,amp=.015,mat='viol',drop=.012)
    P+=belt(b,'leather','gold',gemm='gem',size=(.034,.030),shape='rhomb',h=.046)
    for S in 'LR':
        k=1 if S=='L' else -1;U_=b.limbs['ua'+S];Fa=b.limbs['fa'+S];c=limb_out(U_)
        # tay phồng sọc
        for i in range(10):
            a0=i*36;pf=lambda v:.012+.050*np.sin(np.clip(v,0,1)*math.pi)**.8;g=lambda u,v,a0=a0:U_((a0+u*36.),-.06+.50*v,pf(v)*(1+.10*np.sin(u*math.pi)));P.append(plate(g,'viol' if i%2 else 'ivory','gold',tw=.003,ht=.0016,th=.0025,nu=6,nv=12,sides='lr',out=c,w={'sh'+S:.82,'chest':.18},name='puff'))
        P+=cuffs(b,S,'ua',((.47,.045),),'metal','gold',.012,gemm='gem')
        q,Sh=pauldron(b,[dict(r=(.118,.102,.108),el0=.42,el1=1.06,az=70,pt=.30,flare=.08,nv=8,mat='metal',fil=baroque(.5,.52,.36,asp=1.9),fr=.0024)],side=S,tilt=14);P+=q;w={'chest':.5,'sh'+S:.5}
        for az,L in((-30,.10),(0,.15),(30,.10)):p=Sh(np.array([az*1.]),np.array([.50]),(.118,.102,.108))[0]+Sh.Y*.010;d=nrm(Sh.X*.6+Sh.Y*.9+Sh.Z*math.sin(az*D2)*.7);q=[p-d*.01,p+d*L*.5,p+d*L*.9+Sh.X*.03,p+d*L*.92+Sh.X*.065-Sh.Y*.02];P.append(spike(q,.013,.012,'metal',edge='gold',n=12,ref=Sh.Z,w=w));P+=bell(q[-1]-Sh.Y*.012,.0125,w=w)
        P+=arm(b,S,claw=.010,spk=0,mat='metal',gemm='gem',flare=.030,rere=False);P+=leg(b,S,mat='metal',gemm='gem',kspike=.0,flare=.030,point=1.35,fil=True)
        # bèo cổ tay
        for off_,mt_,n_ in((.0,'ivory',14),(.012,'lime',12)):
            g=lambda u,v,off_=off_,n_=n_:Fa(u*359.9,.10-.09*v*0-.02+off_*2-.0*v,.018+.050*v**.9+.010*np.sin(u*n_*2*math.pi)*v)-(Fa.x*(.06*v)[...,None] if 0 else Fa.x*0);P.append(plate(g,mt_,'gold',tw=.004,ht=.0016,th=.0022,nu=n_*7,nv=5,sides='b',out=limb_out(Fa),w={'el'+S:1.},back=True,backmat=mt_,name='frill'))
    y=Lv['hip']+.022
    P+=panel(b,-20,20,y,.42,wid=1.05,tip=.20,flare=.12,nf=1.1,amp=.008,off=.030,seed=3,mat='harl',lin='lining',nu=16,uvs=(.35,.55))
    for s_ in(1,-1):
        for j,(a0,a1,y1,tp,mt_) in enumerate(((24,56,.52,.18,'viol'),(50,84,.40,.22,'harl'),(78,112,.30,.24,'viol'))):
            P+=panel(b,min(s_*a0,s_*a1),max(s_*a0,s_*a1),y,y1,wid=1.05,tip=tp,flare=.30,back=.04*j,nf=1.3,amp=.012,seed=2+j,off=.018+.005*(j%2),nu=16,mat=mt_,lin='lining',uvs=(.4,.6))
            am=(a0+a1)/2*s_*D2;Lh=y-y1;rr=float(T.r(np.array([am/D2]),np.array([y-.1]))[0])+.02+.30*Lh*.62;p=A(math.sin(am)*rr*1.02,y1-tp*.5-.012+.0,math.cos(am)*rr*1.0-.04*j*Lh);P+=bell(p,.014,w=lambda v,y=y:b.skirt(v,y))
        P+=panel(b,min(s_*112,s_*180),max(s_*112,s_*180),y,.12,wid=1.2,tip=.26,flare=.40,back=.22,nf=1.8,amp=.018,seed=9,off=.020,nu=26,mat='harl2',lin='lining',shape='slant',side=-s_*1.)
    # ---- mặt nạ hai nửa che kín mặt
    P+=tmask(o=H+A(0,.030,.030),s=1.02,mood=1,w='head')
    # ---- mũ hề ba chóp gắn chuông
    h=Hair(b,f);P.append(h.cap(lambda a:np.interp(a,[0,60,90,180],[.10,.05,-.03,-.06])));M['hair']=pmat('hair','#17121f',0,.5,vcol=False)
    c0=H+A(0,.075,-.012)
    def cap_(u,v):a=u*2*math.pi;e=lerp(math.pi/2,-.42,v);r=A(.106,.112,.122);q=np.stack([np.cos(e)*np.sin(a)*r[0],np.sin(e)*r[1],np.cos(e)*np.cos(a)*r[2]],-1);fr=smooth(.62,1.,v)*np.clip(np.cos(a),0,1)**1.5;q[...,1]+=fr*.052;q[...,2]+=0;return c0+q
    for i in range(8):P.append(plate(lambda u,v,i=i:cap_((i+u)/8,v),'viol' if i%2 else 'maskb','gold',tw=.0045,ht=.002,th=.003,nu=8,nv=14,sides='lrb',out=('c',*c0),w='head',back=False,name='capk'))
    for (x,yy,z),(tx,ty,tz),(ex,ey,ez),mt_ in(((.062,.085,-.01),(.20,.24,-.02),(.30,.10,.02),'viol'),((-.062,.085,-.01),(-.20,.24,-.02),(-.30,.10,.02),'maskb'),((0,.11,-.03),(0,.27,-.14),(0,.13,-.30),'lime')):
        C=cr([H+A(x*.5,yy*.7,z),H+A(x,yy+.03,z),H+A(tx,ty,tz),H+A((tx+ex*1.1)/2*1.12,(ty+ey)/2+.02,(tz+ez)/2),H+A(ex,ey,ez)],22);P.append(tube(C,.066,mt_,raw_=True,k=16,taper=lambda t:np.interp(t,[0,.2,.6,1],[1.05,.92,.48,.10]),w='head'));
        for t in(5,9,13,17):P.append(ring3(.066*np.interp(t/21,[0,.2,.6,1],[1.05,.92,.48,.10])*1.03,.0032,'gold',22,w='head',o=C[t],M=align(nrm(C[t+1]-C[t]))))
        P+=bell(C[-1]-A(0,.014,0),.021)
    # ---- năm mặt nạ bay quanh
    ND={};cs=[('#ff5a4a',1),('#4ab8ff',-1),('#ffc24a',1),('#c060ff',-1),('#4dffb0',1)]
    for i,(c,m) in enumerate(cs):M[f'mk{i}']=pmat(f'mk{i}',c,.2,.25,coat=.6);P+=tmask(s=.86,ma=f'mk{i}',mb='maska' if i%2 else 'maskb',mood=m,w=f'@orb{i}');ND[f'orb{i}']=dict(parent='root',anim='orbit',i=i,n=5,r=.92,y=1.45,sp=.55)
    return P,M,ND
