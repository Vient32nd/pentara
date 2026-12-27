from sculpt import *
from tattoo import *
SEX='F';LIGHT=('#f4ffe8','#5aff8a','#ffc85a');META=dict(c1='#5aff8a',c2='#ffd05a',hh=2.05,naga=1);BODY=dict(uni=1.05,shoulder=1.04,lift=.10)
def scaletex2(out,N=1024,c0='#06201a',c1='#0f6a4a',c2='#9af0a0',edge='#e0c060',n=26,seed=3,Ny=None,ny=None,px=4,py=6):
    """vảy rắn xếp ngói: tối ở gốc, sáng ở mép, điểm vàng, hoa văn thoi dọc lưng"""
    r=np.random.default_rng(seed);Ny=Ny or N;ny=ny or n;C0,C1,C2,E=hexf(c0),hexf(c1),hexf(c2),hexf(edge);Y,X=np.mgrid[0:Ny,0:N].astype(np.float32);u=X/N*n;v=Y/Ny*ny;best=np.full((Ny,N),-9.,np.float32);S=np.zeros((Ny,N),np.float32);Id=np.zeros((Ny,N),np.float32)
    for row in(0,1):
        uu=u+row*.5;vv=v*2+row;iu=np.floor(uu);iv=np.floor(vv/2);fu=uu-iu-.5;fv=(vv/2-iv);d=1-np.hypot(fu*1.9,(fv-.35)*1.25);h=d-fv*.35;k=h>best;best=np.where(k,h,best);S=np.where(k,fv,S);Id=np.where(k,(np.sin(iu*12.9+iv*78.2+row*3.1)*43758.5)%1.,Id)
    t=np.clip(1.15-S*1.35,0,1);im=C0+(C1-C0)*t[...,None];im=im+(C2-C1)*(np.clip(t-.55,0,1)**1.5*1.1)[...,None];pat=.5+.5*np.sin(X/N*2*math.pi*px)*np.sin(Y/Ny*2*math.pi*py);im=im*(.62+.62*pat[...,None]);g=(Id>.90)&(t>.35);im=np.where(g[...,None],im*.35+E*.75,im);im=im*np.clip(.35+best[...,None]*2.6,.25,1.1);cv2.imwrite(out,(np.clip(im,0,1)*255).astype(np.uint8)[:,:,::-1]);return out
def snakehead(o,d,up,s,W,mat='snk',eye='eyes_',open_=.0,tongue=True):
    """đầu rắn nhỏ: sọ dẹt, mắt sáng, lưỡi chẻ, nanh"""
    z=nrm(np.asarray(d,float));y=np.asarray(up,float);y=nrm(y-(y@z)*z);x=np.cross(y,z);M=np.stack([x,y,z],1)
    hd=lambda x,y,z:smin(smin(E_(x,y,z,(0,.004,.0),(.021,.0125,.024)),E_(x,y,z,(0,.001,.030),(.0135,.0085,.022)),.010),E_(abs(x),y,z,(.0125,.010,.008),(.006,.005,.012)),.005)
    P=[sculpt(hd,(-.028,-.016,-.030),(.028,.022,.060),.0036,mat,W,uvs=6.)]
    for k in(1,-1):P.append(ball((k*.0150,.0095,.0145),.0042,eye,W,8))
    if open_:
        jw=lambda x,y,z:E_(x,y,z,(0,-.006,.016),(.0125,.0045,.030));q=[sculpt(jw,(-.018,-.014,-.020),(.018,.004,.052),.0040,mat,W,uvs=6.)];xf(q,rotx(open_),(0,-.004,0));P+=q
        for k in(1,-1):P.append(spike([(k*.0070,-.003,.044),(k*.0072,-.011,.046),(k*.0068,-.020,.043)],.0024,.0020,'ivory',n=5,ref=A(0,0,1),w=W,prof=lambda t:np.interp(t,[0,.2,1],[1,.8,0])))
    if tongue:
        for k in(1,-1):P.append(tube(np.array([[0,-.002,.046],[0,-.003,.062],[k*.0050,-.002,.076]]),.0011,'tongue',n=5,k=4,w=W))
    return xf(P,M*s,o)
def snake(C,r0,W,s=1.,mat='snk',open_=0.,up=A(0,1,0),sway=.0,k=9,taper=None):
    """thân rắn theo đường cong, đầu ở cuối"""
    C=np.asarray(C,float);n=len(C);tp=taper or (lambda t:np.interp(t,[0,.15,.6,.88,1],[.75,1.,.95,.62,.80]));p=tube(C,r0,mat,raw_=True,k=k,taper=tp,w=W);p.uv=np.clip((p.uv-p.uv.min(0))/np.maximum(np.ptp(p.uv,0),1e-6),0,1);p.sway=np.interp(np.arange(len(p.v)),[0,len(p.v)-1],[0,sway]);d=nrm(C[-1]-C[-3]);return [p]+snakehead(C[-1]+d*r0*.6,d,up,s*r0/.0125,W,mat,open_=open_)
def build(b,D):
    f=Face(b,ear=.020,eyeh=.80,browang=.34,tilt=.0070,low=1.08,smile=.10);SK='#cfe0b4';Lv=levels(b);T=b.torso;H=f.H;J=b.j;cy,sy,wy,hy=Lv['chest'],Lv['sh'],Lv['waist'],Lv['hip'];ND={}
    def scl(col,x,y,z,ax,fr,mix,mul):
        # vảy lấp lánh ở thái dương và gò má
        k=np.clip(np.exp(-((ax-.074)/.020)**2-((y-.040)/.060)**2)+.8*np.exp(-((ax-.052)/.016)**2-((y+.016)/.016)**2),0,1)*(z>-.02);u=ax*230;v=y*200;c=np.clip(1.1-1.5*np.hypot((u+(np.floor(v)%2)*.5)%1-.5,(v%1)-.4),0,1);k=k*(.35+.65*c);return col*(1-.72*k[...,None])+np.array([.10,.56,.36])*(k*.72)[...,None]
    P,M=face_parts(f,D,skin=SK,iris='#ffd23a',iris2='#f4ffb0',brow='#1c4a34',line='#08140c',pupil='slit',emit=2.4,lips='#2a7a4a',shad=.6,shadow='#1a7a4a',blush=.06,contour=.44,lipk=.85,fang=.6,fn=scl)
    mats(M,b,D,SK,main='#1c5a44',mainm=.85,mainr=.24,coat=.7,gold='#f0c050',goldr=.17,suit='#16382c',cloth='#e8dcc0',lining='#c89a3a',cape='#0f3a2c',gem='#3aff8a',glow='#8affa0',boot='#1c3a2c',glove=SK,leather='#3a2a14',ivory=dict(c='#fff4dc',rough=.25,coat=.5),tongue=dict(c='#d8203a',rough=.3,coat=.6),eyes_=dict(c='#ffe07a',rough=.2,emit=3.6,ec='#ffc02a'),belly=dict(c='#e8d48a',metal=.25,rough=.30,coat=.6),silk=dict(c='#f0e8d4',rough=.42,sheen=.4))
    M['tailm']=pmat('tailm','#ffffff',.25,.28,tex=scaletex2(D+'/scale.png',Ny=2048,n=34,ny=84,px=4,py=15),coat=.8);M['snk']=pmat('snk','#ffffff',.25,.28,tex=scaletex2(D+'/scale2.png',c0='#0a2a12',c1='#1f8a4a',c2='#c8ffa0',N=256,Ny=1024,n=8,ny=44,px=1,py=6,seed=5),coat=.8)
    # ---- thân người: bỏ hai chân
    p=under(b,glove=False,cuts=[lambda v:Lv['chest']+.040-v[:,1]],extra=lambda y,x,z,k:'bodyskin');c=p.v[p.t].mean(1);kp=c[:,1]>hy-.10;p.t=p.t[kp];p.m=np.asarray(p.m)[kp];P.append(p)
    q,yb,U=bodice(b,'metal','gold',mid='dk2' if 0 else 'cape',top=.050,vneck=.030,gemm='gem',corset=False) if 0 else bodice(b,'metal','gold',mid='cape',top=.050,vneck=.030,gemm='gem',waist=wy+.045);P+=q;P+=neckguard(b,'gold','gold',h=.026,off=.006,fl=.004,gemm='gem')
    # ---- đuôi rắn: uốn chữ S rồi cuộn trên đất
    o=A(0,hy+.02,float(T.b.j['hips'][2]) if hasattr(T,'b') else 0.);K=[(0,hy+.060,.000),(0,hy-.06,.004),(.0,hy-.24,.030),(.012,hy-.46,.075),(.020,.42,.100),(.010,.27,.060),(-.040,.170,-.080),(-.120,.135,-.270),(-.02,.120,-.470),(.240,.108,-.500),(.440,.096,-.330),(.480,.086,-.080),(.360,.074,.130),(.210,.062,.250),(.090,.050,.360),(.120,.040,.470),(.230,.034,.500)];C=cr([A(*q) for q in K],150);tt=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];tt/=tt[-1]
    RX=np.interp(tt,[0,.04,.10,.18,.30,.42,.55,.70,.85,.95,1.],[.150,.176,.186,.165,.142,.128,.112,.090,.060,.032,.008]);hw=float(np.mean([abs(T(np.array([s_*90.]),np.array([hy+.05]),0)[0][0]) for s_ in(1,-1)]));RX=RX*np.interp(tt,[0,.05,.12],[hw/.150*1.02,1.,1.])
    k=26;V=[];UVs=[];tg=np.gradient(C,axis=0);tg/=np.linalg.norm(tg,axis=1,keepdims=True);n0=A(0,0,1.);Ns=[]
    for i in range(150):n0=nrm(n0-(n0@tg[i])*tg[i]);Ns.append(n0)
    Ns=np.array(Ns);Bs=np.cross(tg,Ns);flat=np.interp(tt,[0,.05,.16,1],[.74,.80,.94,.90])
    # đoạn nằm đất: bụng quay xuống
    for i in range(150):
        w_=smooth(.30,.44,tt[i]);d=nrm(Ns[i]*(1-w_)+(A(0,-1,0)-(A(0,-1,0)@tg[i])*tg[i])*w_);Ns[i]=d;Bs[i]=np.cross(tg[i],d)
    a=np.linspace(0,2*math.pi,k+1);V=np.stack([C+RX[:,None]*(np.cos(q)*Ns*flat[:,None]+np.sin(q)*Bs) for q in a],1);V[...,1]=np.maximum(V[...,1],.004);nv=150;I=np.arange(nv-1)[:,None]*(k+1)+np.arange(k)[None];t=np.concatenate([np.stack([I,I+1,I+k+2],-1).reshape(-1,3),np.stack([I,I+k+2,I+k+1],-1).reshape(-1,3)]);v=V.reshape(-1,3);fn_=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);cc=np.repeat(C,k+1,0)[t].mean(1)
    if (fn_*(v[t].mean(1)-cc)).sum()<0:t=t[:,::-1]
    uv=np.stack([np.tile(a/(2*math.pi),nv),np.repeat(tt,k+1)],1);sw=np.repeat(smooth(.45,1.,tt)*.25,k+1);tn=np.repeat(.72+.36*smooth(.0,.35,C[:,1]),k+1)*np.tile(1-.18*np.cos(a),nv);P.append(Part(v,t,'tailm',uv,'hips',sway=sw,tone=tn,name='tail'))
    # vảy bụng vàng xếp lớp
    for i in range(6,140,3):
        j=min(149,i+5);g=lambda u,vv,i=i,j=j:(lambda q,w:np.stack([np.interp(q,np.arange(150),C[:,m])+np.interp(q,np.arange(150),RX)*(np.cos(w)*np.interp(q,np.arange(150),Ns[:,m]*flat)+np.sin(w)*np.interp(q,np.arange(150),Bs[:,m]))+np.interp(q,np.arange(150),Ns[:,m])*(.0035+.0045*vv) for m in range(3)],-1))(lerp(float(i),float(j),vv),(u-.5)*1.42)
        gg=lambda u,vv,g=g:np.maximum(g(u,vv),np.array([-9,.003,-9]));P.append(plate(gg,'belly','gold',tw=.0025 if i<60 else 0,ht=.0008,th=.003,nu=9,nv=3,out=tuple(Ns[(i+j)//2]) if 0 else ('c',*C[(i+j)//2]),w='hips',wall=False,name='belly'))
    for i,z in enumerate((26,40,56)):pass
    for u in(.20,.215,.36,.375,.62,.635):i=int(np.searchsorted(tt,u));P.append(tube(np.array([C[i]+(RX[i]+.006)*(math.cos(q)*Ns[i]*flat[i]+math.sin(q)*Bs[i]) for q in np.linspace(0,2*math.pi,33)])*A(1,1,1),.0062,'gold',raw_=True,k=7,w='hips'))
    # ---- đai hông vàng, vạt lụa ngắn
    y=hy+.050;P+=belt(b,'gold','gold',gemm='gem',h=.040,y=y,off=.020,size=(.030,.036),shape='rhomb')
    for a_,L in((0,.20),(34,.16),(-34,.16),(66,.13),(-66,.13)):P+=tasset(b,a_,y-.004,L=L,wd=17,off=.034,flare=.30,gemm='gem' if a_==0 else None)
    for s_ in(1,-1):P+=panel(b,min(s_*62,s_*150),max(s_*62,s_*150),y-.010,.50,wid=1.10,tip=.16,flare=.26,nf=2.2,amp=.018,seed=5+s_,off=.030,nu=28,mat='silk',lin='lining',tw=.008,shape='slant',side=s_,full=1.46,lam=.085)
    P+=panel(b,150,210,y-.010,.42,wid=1.2,tip=.14,flare=.30,nf=2,amp=.018,seed=11,off=.030,nu=24,mat='cape',lin='lining',tw=.008,full=1.4,back=.10)
    for s_ in(1,-1):P+=chainon(np.array([T(np.array([s_*lerp(12,96,t)]),np.array([y-.020-.070*math.sin(t*math.pi)]),.048)[0] for t in np.linspace(0,1,14)]),.022,.0034,.015,'gold',w='hips')
    # ---- vai, tay: rắn vàng quấn, móng vuốt
    for S in 'LR':
        k_=1 if S=='L' else -1;q,Sh=pauldron(b,[dict(r=(.098,.080,.094),el0=.20,el1=.98,az=70,pt=.22,flare=.05,nv=9,mat='metal',tw=.007,fil=baroque(.5,.50,.38,asp=2.0),fr=.0022)],side=S,tilt=14,off=(-.010,-.002,0));P+=q
        for L_,t0,t1,n_,r_,wn in((b.limbs['ua'+S],.38,.92,2.2,.0085,'sh'+S),(b.limbs['fa'+S],.14,.80,2.6,.0090,'el'+S)):
            tq=np.linspace(0,1,60);C_=L_(tq*360*n_+60,lerp(t1,t0,tq),.006);P+=snake(C_,r_,wn,mat='gold',up=nrm(C_[-1]-(L_.a+L_.d*t0)),k=7,taper=lambda t:np.interp(t,[0,.2,.85,1],[.2,.9,1.,.85]))
        P+=arm(b,S,claw=.030,spk=0,mat='metal',gemm='gem',flare=.010,rere=False,cuff=False,elbow=False,fil=False,glove='metal') if 0 else fingers(b,S,'metal','gold',claw=.030)
        P+=cuffs(b,S,'fa',((.92,.05),),'gold','gold',.008,gemm='gem')
    # ---- mũ miện, khuyên tai
    P+=crown(b,f,n=5,h=.070,r=.106,y=.112,mat='gold',trim='gold',gemm='gem',front=1.7,a=110,kind='spike',tilt=-12,band=.016,wid=.0095)
    for k_ in(1,-1):p=H+A(k_*.0790,-.026,-.004);P.append(ring3(.016,.0026,'gold',22,w='head',o=p+A(0,-.014,0),M=roty(math.pi/2)));P.append(spike([p+A(0,-.030,0),p+A(0,-.052,0),p+A(0,-.082,0)],.0075,.0050,'gem',n=8,ref=A(1,0,0),w='head',prof=lambda t:np.interp(t,[0,.4,1],[.4,1,0])))
    # ---- tóc rắn: ba tầng, mỗi con một đường uốn, đầu ngẩng ra ngoài
    h=Hair(b,f);r=h.rg;M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#0a2a14','#1f7a40','#9af080',streak=.2));P.append(sculpt(lambda x,y,z:E_(x,y,z,(0,.074,-.012),(.0890,.0920,.1010)),(-.10,-.03,-.13),(.10,.18,.10),.0085,'snk','head',H,uvs=5.,tone=.75)) if 0 else P.append(h.cap(LINE['fem'],mat='snk'))
    i=0
    for ring,(nn,e0,azm,L,out_,rise,r_) in enumerate(((9,62,150,.19,.19,.060,.0150),(11,40,160,.30,.19,.030,.0160),(12,16,162,.42,.13,-.14,.0165),(9,-2,120,.50,.08,-.30,.0165))):
        for j in range(nn):
            q=(j-(nn-1)/2)/((nn-1)/2);az=q*azm if ring<2 else 180-(q*azm if ring==3 else q*108)*1.;az=(az+180)%360-180
            if ring>=2 and abs(az)<62:continue
            p,d=h.scalp(az,e0+r.uniform(-4,4));d=nrm(d*A(1,(.50,.40,1,1)[ring],1));l=L*r.uniform(.85,1.18);sd=nrm(np.cross(A(0,1,0),d*A(1,0,1)+1e-6));ph=r.uniform(0,6);amp=.030+.010*r.random();N_=30;tq=np.linspace(0,1,N_);C_=np.array([p-d*.006+d*(out_*math.sin(u*1.5)*1.1)*l/.3*.8+A(0,rise*u**1.2+.030*math.sin(u*math.pi)*(rise<0),0)*l/.3*.8+sd*amp*math.sin(u*7.5+ph)*u**.6+A(0,.022*math.cos(u*6.+ph)*u,0) for u in tq])
            if ring<2 and abs(az)<60:C_=C_+np.array([A(0,.050*u*(1-abs(az)/60),-.060*u) for u in tq])
            C_[-6:]=C_[-6:]+np.array([d*.010*q_**1.3+A(0,.0065*q_,0) for q_ in range(6)]);P+=snake(h.push(C_,.012),r_*r.uniform(.88,1.08),'head',open_=.42 if (i%3==0) else 0.,up=nrm(A(0,1,0)+d*.2),sway=.10,k=8);i+=1
    return P,M,ND
